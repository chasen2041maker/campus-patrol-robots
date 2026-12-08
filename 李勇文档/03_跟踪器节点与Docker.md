# 跟踪器节点与 Docker

目标：回放一个带行人的 3D 激光雷达数据包，RViz2 里点云上叠着带编号的框，人走动时编号不变；环境用 Docker 一条命令起。

顺序：先用 Python 把整条链路跑通，再把耗时的部分换成 C++。

## 1. 搬 basics

按 `basics/README.md` 的清单复制文件，改导入路径，跑到测试全绿。

为了让 ROS 2 节点能直接导入，把 `basics` 做成一个可安装的 Python 包。在 `basics/` 下加 `pyproject.toml`：

```toml
[project]
name = "patrol-basics"
version = "0.1.0"
requires-python = ">=3.10"
dependencies = ["numpy", "scipy", "scikit-learn"]

[build-system]
requires = ["setuptools"]
build-backend = "setuptools.build_meta"

[tool.setuptools]
packages = ["patrol_basics"]
```

把算法文件放进 `basics/patrol_basics/`，然后 `pip install -e basics`。节点里 `from patrol_basics.perception import remove_ground` 就行。

在 ROS 2 自带的 Python 环境里，NumPy、SciPy、scikit-learn 优先用 `apt` 装（`python3-numpy`、`python3-scipy`、`python3-sklearn`），不要用 `pip` 升级，避免和系统包冲突。

## 2. 找开发用的数据包

真机数据到手之前，用公开的 3D 激光雷达数据包开发。要求：

| 要求 | 原因 |
|---|---|
| 有行人 | 要跟踪的对象 |
| 带 tf 或里程计 | 要把点云转到固定坐标系 |
| 室外人行道或校园场景优先 | 和目标场景接近 |
| 激光雷达线数和安装高度已知 | 去地面的门槛要用 |
| 是 ROS 2 的包，或者能转换 | ROS 1 的 `.bag` 要先转 |

拿到包先做三件事：`ros2 bag info` 看话题和时长；回放并在 RViz2 里看点云；`ros2 topic echo 点云话题 --once --no-arr` 看字段和坐标系名。把这些记进笔记。

## 3. Python 版节点

包名 `patrol_tracker_py`，`ament_python`。

下面的骨架调用了 `patrol_basics` 里的函数。函数名和参数以你搬过来的实际代码为准，这里按"去地面返回留下的点、聚类返回每个点的堆号、跟踪器每帧接收一组检测位置"来写。

```python
import time

import numpy as np
import rclpy
from rclpy.duration import Duration
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from rclpy.time import Time
from sensor_msgs.msg import PointCloud2
from sensor_msgs_py import point_cloud2
from tf2_ros import Buffer, TransformException, TransformListener
from tf2_sensor_msgs.tf2_sensor_msgs import do_transform_cloud
from visualization_msgs.msg import MarkerArray

from patrol_basics.perception import cluster_points, remove_ground
from patrol_basics.tracking import MultiTracker
from patrol_msgs.msg import TrackedObject, TrackedObjectArray

from .markers import make_markers          # 见 02_ROS2快速入门 专题六


class TrackerNode(Node):
    def __init__(self):
        super().__init__('patrol_tracker')

        p = self.declare_parameter
        p('cloud_topic', '/points')
        p('fixed_frame', 'odom')
        p('base_frame', 'base_link')
        p('ground_z', -0.05)            # 在车身坐标系里，高于这个值才算非地面
        p('max_z', 2.2)                 # 高于这个值的点不要（天花板、树冠）
        p('max_range', 15.0)            # 只处理这个距离以内的点
        p('self_radius', 0.5)           # 这个半径内的点是车身自己，去掉
        p('eps', 0.35)
        p('min_samples', 8)
        p('min_size', 0.15)             # 框的边长范围，筛出像人的
        p('max_size', 1.2)
        p('gate', 1.0)
        p('max_misses', 8)

        self.tf_buffer = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)

        self.tracker = MultiTracker(
            gate_m=self.get_parameter('gate').value,
            max_misses=self.get_parameter('max_misses').value,
        )
        self.last_t = None

        self.sub = self.create_subscription(
            PointCloud2, self.get_parameter('cloud_topic').value,
            self.on_cloud, qos_profile_sensor_data)
        self.pub_tracks = self.create_publisher(TrackedObjectArray, 'tracks', 10)
        self.pub_markers = self.create_publisher(MarkerArray, 'track_markers', 10)

    def g(self, name):
        return self.get_parameter(name).value

    def lookup(self, target, source, stamp):
        try:
            return self.tf_buffer.lookup_transform(
                target, source, Time.from_msg(stamp), timeout=Duration(seconds=0.1))
        except TransformException as e:
            self.get_logger().warn(f'tf {source}->{target}: {e}', throttle_duration_sec=2.0)
            return None

    def on_cloud(self, msg):
        t_start = time.perf_counter()

        # 1. 转到车身坐标系：去地面、裁范围都在这里做，门槛的含义最直观
        tf_base = self.lookup(self.g('base_frame'), msg.header.frame_id, msg.header.stamp)
        if tf_base is None:
            return
        cloud_base = do_transform_cloud(msg, tf_base)
        pts = point_cloud2.read_points_numpy(
            cloud_base, field_names=('x', 'y', 'z'), skip_nans=True)
        pts = np.asarray(pts, dtype=np.float64).reshape(-1, 3)

        r = np.hypot(pts[:, 0], pts[:, 1])
        keep = (r > self.g('self_radius')) & (r < self.g('max_range')) & (pts[:, 2] < self.g('max_z'))
        pts = pts[keep]

        # 2. 去地面
        pts = remove_ground(pts, self.g('ground_z'))
        if isinstance(pts, tuple):          # 有的实现同时返回掩码
            pts = pts[0]

        # 3. 聚类，每堆算中心和大小，筛出像人的
        dets = []
        if len(pts) >= self.g('min_samples'):
            labels = cluster_points(pts, eps=self.g('eps'), min_samples=self.g('min_samples'))
            for k in set(labels.tolist()) - {-1}:
                c = pts[labels == k]
                lo, hi = c[:, :2].min(axis=0), c[:, :2].max(axis=0)
                size = hi - lo
                if self.g('min_size') <= size.max() <= self.g('max_size'):
                    dets.append((lo + hi) / 2.0)

        # 4. 把检测中心从车身坐标系转到固定坐标系
        tf_fixed = self.lookup(self.g('fixed_frame'), self.g('base_frame'), msg.header.stamp)
        if tf_fixed is None:
            return
        dets_fixed = self.to_fixed(np.array(dets).reshape(-1, 2), tf_fixed)

        # 5. 时间步长
        t = Time.from_msg(msg.header.stamp).nanoseconds * 1e-9
        dt = 0.1 if self.last_t is None else t - self.last_t
        self.last_t = t
        if dt <= 0.0 or dt > 1.0:
            self.get_logger().warn(f'时间间隔异常 {dt:.3f} 秒，重置跟踪器')
            self.tracker = MultiTracker(gate_m=self.g('gate'), max_misses=self.g('max_misses'))
            return

        # 6. 跟踪
        tracks = self.tracker.step(dets_fixed, dt)

        # 7. 发布
        out = TrackedObjectArray()
        out.header.stamp = msg.header.stamp
        out.header.frame_id = self.g('fixed_frame')
        for tr in tracks:
            o = TrackedObject()
            o.id = int(tr.id)
            o.position.x, o.position.y = float(tr.x), float(tr.y)
            o.velocity.x, o.velocity.y = float(tr.vx), float(tr.vy)
            o.misses = int(tr.misses)
            out.objects.append(o)
        self.pub_tracks.publish(out)
        self.pub_markers.publish(make_markers(out.header, tracks))

        ms = (time.perf_counter() - t_start) * 1000.0
        self.get_logger().info(
            f'{len(pts)} 点 {len(dets)} 检测 {len(tracks)} 目标 {ms:.0f} ms',
            throttle_duration_sec=1.0)

    @staticmethod
    def to_fixed(xy, tf):
        """二维点按变换平移加绕 z 轴旋转。"""
        if len(xy) == 0:
            return xy
        q = tf.transform.rotation
        yaw = 2.0 * np.arctan2(q.z, q.w)
        c, s = np.cos(yaw), np.sin(yaw)
        tx, ty = tf.transform.translation.x, tf.transform.translation.y
        return np.column_stack((tx + c * xy[:, 0] - s * xy[:, 1],
                                ty + s * xy[:, 0] + c * xy[:, 1]))


def main():
    rclpy.init()
    node = TrackerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

### 相对原来的代码要改的地方

| 原来 | 现在 | 原因 |
|---|---|---|
| 去地面的门槛是激光雷达坐标系里的 z | 先转到车身坐标系，门槛是离地高度 | 两台车的激光雷达安装高度不同，门槛写成离地高度才能共用 |
| 跟踪器每步固定 0.1 秒 | `step` 多接一个 `dt` 参数 | 真实帧间隔不固定 |
| 检测位置直接进跟踪器 | 先转到 `odom` | 车在动 |
| 场景里只有车 | 加按大小筛选 | 墙、柱子、树都会聚成一堆 |
| 没有 | 去掉车身自己和远处的点 | 激光雷达会扫到自己的车架；远处点太稀，聚类不可靠 |

`to_fixed` 只取了绕 z 轴的旋转，假设车身基本水平。履带车上坡时这个假设不成立，记作已知局限。

### 运行

```
ros2 bag play 数据包 --clock --loop
ros2 run patrol_tracker_py tracker --ros-args -p use_sim_time:=True -p cloud_topic:=/实际话题名 -p base_frame:=实际车身坐标系
rviz2
```

RViz2 里：Fixed Frame 设为 `odom`，加 `PointCloud2`（Reliability 改 Best Effort）和 `MarkerArray`（话题 `/track_markers`）。

### 调参顺序

一次只调一段，每段确认了再往后走。可以临时把中间结果也发成点云来看。

1. **裁范围和去地面。** 只发布去地面后的点云，在 RViz2 里看：地面是否去干净，人的小腿有没有被切掉太多。
2. **聚类。** 把每一堆染成不同颜色发布出来。看：一个人是否被切成两堆（`eps` 太小），两个并排的人是否粘成一堆（`eps` 太大），远处的人是否因为点太稀被当成噪声。
3. **大小筛选。** 墙和柱子应该被筛掉，人留下。
4. **跟踪。** 看编号稳不稳。两人交错而过时编号有没有互换；人被柱子挡一下后编号有没有变。

远近的点密度差别大，固定的 `eps` 很难兼顾。常见的改进是让 `eps` 随距离增大，或者先把点云投到地面栅格上再找连通区域。先用固定值，把问题记下来，等有了评测再改。

### 把参数存成文件

`config/tracker.yaml`：

```yaml
patrol_tracker:
  ros__parameters:
    cloud_topic: /points
    fixed_frame: odom
    base_frame: base_link
    ground_z: -0.05
    eps: 0.35
    min_samples: 8
    gate: 1.0
    max_misses: 8
```

启动时 `--ros-args --params-file config/tracker.yaml`。两台车各一份。每次实验把用的参数文件和代码提交号一起记进测试报告。

## 4. 换成 C++

先量。上面节点每秒打印一次单帧耗时。如果稳定小于帧间隔的一半（10 赫兹的激光雷达就是 50 毫秒），先不用换。

超了再换，按耗时从大到小：

1. 点云转换和裁剪。
2. 聚类。
3. 跟踪（本身很快，但已经有现成的 C++ 版）。

C++ 包 `patrol_tracker`，`ament_cmake`，依赖 `rclcpp`、`sensor_msgs`、`tf2_ros`、`tf2_sensor_msgs`、`visualization_msgs`、`patrol_msgs`，点云处理用 PCL（`pcl_conversions`、`pcl_ros`）。

| 步骤 | C++ 里用什么 |
|---|---|
| 消息转点云 | `pcl::fromROSMsg` |
| 裁范围 | `pcl::PassThrough` 或 `pcl::CropBox` |
| 降采样（新增，能大幅减少点数） | `pcl::VoxelGrid`，格子边长 5 到 10 厘米 |
| 聚类 | `pcl::EuclideanClusterExtraction`，参数和 DBSCAN 的 `eps`、`min_samples` 对应 |
| 跟踪 | 已有的 C++ 跟踪器，`step` 加上 `dt` |

验证 C++ 版和 Python 版一致：同一个数据包，两个版本各跑一遍，把输出的 `tracks` 话题录下来，比较每帧的目标个数和位置。这和之前"C++ 跟踪器逐帧对 Python 答案"是同一个做法。

## 5. Docker 环境

`docker/Dockerfile`：

```dockerfile
FROM osrf/ros:humble-desktop

RUN apt-get update && apt-get install -y --no-install-recommends \
    ros-humble-navigation2 \
    ros-humble-nav2-bringup \
    ros-humble-slam-toolbox \
    ros-humble-rosbag2-storage-mcap \
    ros-humble-pointcloud-to-laserscan \
    ros-humble-tf2-sensor-msgs \
    ros-humble-pcl-ros \
    python3-colcon-common-extensions \
    python3-pip python3-numpy python3-scipy python3-sklearn python3-pytest \
 && rm -rf /var/lib/apt/lists/*

RUN pip3 install --no-cache-dir duckdb pyarrow mcap mcap-ros2-support

WORKDIR /ws
RUN echo "source /opt/ros/humble/setup.bash" >> /root/.bashrc \
 && echo "[ -f /ws/ros2_ws/install/setup.bash ] && source /ws/ros2_ws/install/setup.bash" >> /root/.bashrc
```

`docker/run.sh`：

```bash
#!/bin/bash
# 在仓库根目录运行：./docker/run.sh
docker build -t patrol:humble docker/
docker run -it --rm \
  --net=host \
  -e DISPLAY="$DISPLAY" \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v "$(pwd)":/ws \
  patrol:humble bash
```

进容器后：

```
pip3 install -e basics
cd ros2_ws && colcon build --symlink-install && source install/setup.bash
```

说明：

- 仓库挂载进容器，代码在宿主机上改，容器里编译运行。`build/`、`install/` 已在 `.gitignore` 里。
- 图形界面：Linux 宿主机上先运行 `xhost +local:docker`。WSL2 里装了 WSLg 通常直接可用。Mac 上窗口转发比较麻烦，建议容器里只跑节点和回放，可视化用网页端的工具连过去看，或者用带远程桌面的镜像。
- `--net=host` 在 Linux 上让容器和宿主机、机器人在同一个 ROS 2 网络里。Mac 和 Windows 的 Docker 不完全支持，和真机联调时用原生 Ubuntu。
- Orin 是 arm64。这个基础镜像有 arm64 版本，但在 Orin 上要用显卡的话得换成厂家提供的基础镜像，到货后再处理。
- 镜像里的包版本以构建当天为准。做正式实验前把镜像打上日期标签存好，保证以后能复现。

## 6. 持续集成

`.github/workflows/tests.yml`：

```yaml
name: tests
on: [push, pull_request]

jobs:
  basics:
    runs-on: ubuntu-22.04
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-python@v5
        with:
          python-version: "3.10"
      - run: pip install -e basics pytest
      - run: python -m pytest -q basics
```

先只测不依赖 ROS 2 的部分。等 ROS 2 包稳定了，再加一个在 `ros:humble` 容器里跑 `colcon build` 和 `colcon test` 的任务。

## 做完的标志

- [ ] `basics` 可安装，测试全绿，持续集成是绿的
- [ ] 回放数据包时，RViz2 里点云上有带编号的框
- [ ] 单帧耗时有记录
- [ ] 参数在 YAML 文件里，不改代码就能调
- [ ] 一台没装过 ROS 2 的电脑，克隆仓库后用 `docker/run.sh` 能复现上面的结果
- [ ] 已知局限记在文档里：点云畸变、上坡、远处点稀、固定 `eps`
