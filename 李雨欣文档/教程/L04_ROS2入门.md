# 第 4 课：ROS 2 入门

目标：理解节点、话题、消息；能自己写节点；能在仿真里开小车、看激光雷达、录包和回放。
用时：四周，每周 8 到 10 小时。
前提：Linux、Git、Python 都过关了。

这一课的命令按 Ubuntu 22.04 加 ROS 2 Humble 写。机器人如果装的是别的版本，把命令里的 `humble` 换成那个版本的名字。

## ROS 2 是什么

ROS 2 不是操作系统，是一套让机器人身上各个程序互相传消息的工具。

一台机器人上同时跑着很多程序：读激光雷达的、建地图的、规划路线的、控制电机的。它们各管各的事，但要互相传数据。ROS 2 规定了传数据的办法，还提供了一大批现成的程序。

四个最基本的词：

| 词 | 意思 | 比方 |
|---|---|---|
| 节点（node） | 一个正在运行的程序，只做一件事 | 一个部门 |
| 话题（topic） | 一条有名字的数据通道 | 一个微信群 |
| 消息（message） | 话题里传的一条数据，有固定格式 | 群里的一条消息 |
| 发布和订阅 | 节点往话题里发数据叫发布，从话题里收数据叫订阅 | 在群里发言、看群消息 |

激光雷达节点往 `/scan` 这个话题发布数据，导航节点订阅 `/scan`。两个节点互相不认识，只认话题。这样换一个牌子的激光雷达，只要它也往 `/scan` 发同样格式的消息，导航节点一行都不用改。

---

## 第 5 周：装好，看懂基本概念

### 安装

国内用"鱼香 ROS"的一键安装最省事：

```
$ wget http://fishros.com/install -O fishros && . fishros
```

它会出菜单让你选，依次选：

1. 一键安装 ROS。
2. 更换系统源再安装（选"是"）。
3. 版本选 `humble`。
4. 类型选桌面版（desktop）。

等十几到三十分钟。菜单的编号可能随版本变化，看文字选。

装完后**关掉终端重新打开**，检查：

```
$ ros2 --help
$ echo $ROS_DISTRO
humble
```

如果提示找不到 `ros2`，手动把这一行加到 `~/.bashrc` 的最后，再重开终端：

```
source /opt/ros/humble/setup.bash
```

这就是第 1 课讲的 `source`：ROS 2 的命令要先 `source` 这个文件才能用，写进 `.bashrc` 就不用每次手敲了。

再装几样后面要用的工具：

```
$ sudo apt install python3-colcon-common-extensions ros-humble-rqt* ros-humble-tf2-tools
```

### 小乌龟

小乌龟是 ROS 2 自带的练习程序。需要开两个终端（Windows Terminal 里点加号开新标签页）。

终端一：

```
$ ros2 run turtlesim turtlesim_node
```

你会看到：弹出一个蓝色窗口，中间有一只乌龟。

如果没有窗口弹出来：到 PowerShell 里运行 `wsl --update`，然后 `wsl --shutdown`，再重开 Ubuntu。

终端二：

```
$ ros2 run turtlesim turtle_teleop_key
```

鼠标点一下终端二让它处于激活状态，按方向键，乌龟就会动。

`ros2 run 包名 程序名` 是运行一个节点。现在有两个节点在跑：一个画乌龟，一个读键盘。

### 用命令看系统里有什么

开终端三：

```
$ ros2 node list
/teleop_turtle
/turtlesim
```

```
$ ros2 topic list
/parameter_events
/rosout
/turtle1/cmd_vel
/turtle1/color_sensor
/turtle1/pose
```

重点看两个：`/turtle1/cmd_vel` 是速度指令，`/turtle1/pose` 是乌龟的位置。

```
$ ros2 topic info /turtle1/cmd_vel
Type: geometry_msgs/msg/Twist
Publisher count: 1
Subscription count: 1
```

有一个发布者（键盘节点），一个订阅者（乌龟节点）。消息类型是 `geometry_msgs/msg/Twist`。

```
$ ros2 interface show geometry_msgs/msg/Twist
Vector3  linear
        float64 x
        float64 y
        float64 z
Vector3  angular
        float64 x
        float64 y
        float64 z
```

`Twist` 是速度消息，以后控制真机器人也用它。对地面上的小车只有两个数有用：

- `linear.x`：前进速度，米每秒。
- `angular.z`：转向速度，弧度每秒，正数是向左转。

看话题里正在传的数据：

```
$ ros2 topic echo /turtle1/pose
```

屏幕上不停地刷乌龟的 x、y、theta（朝向）。去终端二按方向键，这里的数字会变。按 `Ctrl + C` 停止。

```
$ ros2 topic hz /turtle1/pose
average rate: 62.5
```

每秒发 62 次左右。

不写程序，直接从命令行发一条消息：

```
$ ros2 topic pub --rate 1 /turtle1/cmd_vel geometry_msgs/msg/Twist "{linear: {x: 2.0}, angular: {z: 1.8}}"
```

乌龟开始画圆。`Ctrl + C` 停止。注意冒号后面都有空格。

画出节点和话题的关系图：

```
$ rqt_graph
```

你会看到：两个椭圆（节点）之间有一个箭头，箭头上写着话题名。

### 这一周的过关标准

不看资料，画出小乌龟例子的图：哪个节点通过哪个话题给哪个节点发什么消息。并且能说出 `linear.x` 和 `angular.z` 各是什么意思。

这一周用到的命令：

| 命令 | 用处 |
|---|---|
| `ros2 run 包 程序` | 运行一个节点 |
| `ros2 node list` | 现在有哪些节点 |
| `ros2 topic list` | 现在有哪些话题 |
| `ros2 topic info 话题` | 话题的消息类型，几个发布者几个订阅者 |
| `ros2 topic echo 话题` | 看话题里的数据 |
| `ros2 topic hz 话题` | 看发送频率 |
| `ros2 interface show 类型` | 看消息的格式 |
| `ros2 topic pub ...` | 从命令行发消息 |
| `rqt_graph` | 画节点关系图 |

---

## 第 6 周：写自己的节点

### 建功能包

ROS 2 的代码以"功能包"为单位组织，功能包放在"工作空间"的 `src` 文件夹里。项目仓库里已经有工作空间了。

```
$ cd ~/campus-patrol-robots/ros2_ws/src
$ ros2 pkg create --build-type ament_python patrol_learn --dependencies rclpy geometry_msgs turtlesim sensor_msgs
```

你会看到它建了一个 `patrol_learn` 文件夹：

```
patrol_learn/
├── package.xml          这个包的说明：名字、依赖哪些包
├── setup.py             安装配置：告诉 ROS 2 这个包里有哪些可运行的程序
├── setup.cfg
├── resource/
├── test/
└── patrol_learn/        你的 Python 代码放这里（和包同名）
    └── __init__.py
```

### 第一个节点：让乌龟画圆

新建 `patrol_learn/patrol_learn/draw_circle.py`：

```python
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DrawCircle(Node):
    def __init__(self):
        super().__init__('draw_circle')                       # 节点的名字
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.on_timer)    # 每 0.1 秒调用一次
        self.get_logger().info('开始画圆')

    def on_timer(self):
        msg = Twist()
        msg.linear.x = 1.0
        msg.angular.z = 1.0
        self.pub.publish(msg)


def main():
    rclpy.init()
    node = DrawCircle()
    rclpy.spin(node)          # 让节点一直运行，直到按 Ctrl+C
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
```

逐段解释：

- `class DrawCircle(Node)`：节点是一个类，从 `Node` 继承（第 3 课第 6 天讲过继承）。
- `create_publisher(消息类型, 话题名, 10)`：声明"我要往这个话题发这种消息"。最后的 10 是缓冲区大小，先照写。
- `create_timer(间隔秒数, 函数)`：每隔一段时间调用一次这个函数。
- `on_timer`：每次被调用时，造一条速度消息发出去。
- `rclpy.spin(node)`：节点开始工作。没有这一行，定时器不会触发。
- `self.get_logger().info(...)`：ROS 2 里的 `print`，会带上时间和节点名。

### 登记这个程序

打开 `patrol_learn/setup.py`，找到 `entry_points`，改成：

```python
    entry_points={
        'console_scripts': [
            'draw_circle = patrol_learn.draw_circle:main',
        ],
    },
```

格式是 `'运行时用的名字 = 包名.文件名:函数名'`。以后每加一个节点，就在这里加一行。

### 编译和运行

```
$ cd ~/campus-patrol-robots/ros2_ws
$ colcon build --symlink-install
$ source install/setup.bash
```

- `colcon build` 必须在 `ros2_ws` 这一层运行，不能在 `src` 里。
- `--symlink-install` 的作用：以后改 Python 代码不用重新编译。但新加了节点、改了 `setup.py` 之后还是要重新编译。
- `source install/setup.bash` 让终端认识你的包。**每开一个新终端都要做一次。** 嫌麻烦就把这一行加到 `~/.bashrc`：

  ```
  source ~/campus-patrol-robots/ros2_ws/install/setup.bash
  ```

终端一运行乌龟，终端二：

```
$ ros2 run patrol_learn draw_circle
[INFO] [1700000000.123] [draw_circle]: 开始画圆
```

乌龟开始画圆。

### 第二个节点：订阅乌龟的位置

新建 `patrol_learn/patrol_learn/watch_pose.py`：

```python
import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose


class WatchPose(Node):
    def __init__(self):
        super().__init__('watch_pose')
        self.sub = self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)
        self.count = 0

    def on_pose(self, msg):
        self.count += 1
        if self.count % 30 == 0:          # 每收到 30 条才打印一次，不然刷屏
            self.get_logger().info(f'x={msg.x:.2f} y={msg.y:.2f} theta={msg.theta:.2f}')


def main():
    rclpy.init()
    node = WatchPose()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

- `create_subscription(消息类型, 话题名, 回调函数, 10)`：声明"这个话题每来一条消息，就调用这个函数"。
- `on_pose(self, msg)`：`msg` 就是收到的那条消息。

在 `setup.py` 里加一行 `'watch_pose = patrol_learn.watch_pose:main',`，重新 `colcon build --symlink-install`，然后 `ros2 run patrol_learn watch_pose`。

这种"来一条消息就调一次函数"的写法叫回调。ROS 2 的节点基本都是这样：不是你去问数据来了没有，而是数据来了系统通知你。

### 练习：让乌龟画正方形

写 `draw_square.py`。思路：用一个定时器，记录已经过了多少时间；前 2 秒直走，接下来 1 秒原地左转 90 度，然后重复。

提示：转 90 度是 1.57 弧度。如果转向速度是 1.57 弧度每秒，转 1 秒就是 90 度。

<details>
<summary>参考答案</summary>

```python
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DrawSquare(Node):
    def __init__(self):
        super().__init__('draw_square')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.dt = 0.05
        self.t = 0.0
        self.timer = self.create_timer(self.dt, self.on_timer)

    def on_timer(self):
        msg = Twist()
        phase = self.t % 3.0             # 每 3 秒一个循环
        if phase < 2.0:
            msg.linear.x = 1.0           # 直走 2 秒
        else:
            msg.angular.z = 1.5708       # 转 1 秒
        self.pub.publish(msg)
        self.t += self.dt


def main():
    rclpy.init()
    node = DrawSquare()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

你会发现正方形画得不太方，转几圈后越来越歪。原因是这里只按时间发指令，没有看乌龟实际转了多少。这叫"开环控制"。想画得准，就要订阅 `/turtle1/pose`，看着实际角度来决定什么时候停止转向，这叫"闭环控制"。有余力可以试试。

</details>

### 这一周的过关标准

自己写的节点能让乌龟画一个正方形。录一段屏幕，放进笔记。把 `patrol_learn` 包提交到仓库。

---

## 第 7 周：参数、启动文件、坐标变换

### 参数

参数是节点的"设置项"，不改代码就能改。

把 `draw_circle.py` 改成用参数控制速度：

```python
    def __init__(self):
        super().__init__('draw_circle')
        self.declare_parameter('speed', 1.0)          # 声明参数和默认值
        self.declare_parameter('turn', 1.0)
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.on_timer)

    def on_timer(self):
        msg = Twist()
        msg.linear.x = self.get_parameter('speed').value      # 每次都读最新的值
        msg.angular.z = self.get_parameter('turn').value
        self.pub.publish(msg)
```

启动时指定参数：

```
$ ros2 run patrol_learn draw_circle --ros-args -p speed:=2.0 -p turn:=0.5
```

运行中查看和修改：

```
$ ros2 param list
$ ros2 param get /draw_circle speed
$ ros2 param set /draw_circle speed 0.5
```

改完乌龟的圆立刻变小。后面调导航就是在调几十个这样的参数。

### 启动文件

每次开三四个终端太麻烦。启动文件可以一条命令启动一批节点。

```
$ cd ~/campus-patrol-robots/ros2_ws/src/patrol_learn
$ mkdir launch
```

新建 `launch/circle.launch.py`：

```python
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(package='turtlesim', executable='turtlesim_node'),
        Node(
            package='patrol_learn',
            executable='draw_circle',
            parameters=[{'speed': 1.5, 'turn': 0.8}],
        ),
        Node(package='patrol_learn', executable='watch_pose'),
    ])
```

还要告诉安装程序把 `launch` 文件夹带上。打开 `setup.py`，在最上面加两行：

```python
import os
from glob import glob
```

在 `data_files` 的列表里加一行：

```python
        (os.path.join('share', package_name, 'launch'), glob('launch/*.launch.py')),
```

重新编译，运行：

```
$ cd ~/campus-patrol-robots/ros2_ws
$ colcon build --symlink-install
$ source install/setup.bash
$ ros2 launch patrol_learn circle.launch.py
```

三个节点一起启动。`Ctrl + C` 一起关掉。

### 坐标变换（tf）

机器人身上每个部件都有自己的坐标系：车身一个，激光雷达一个，相机一个。激光雷达说"前方 2 米有障碍"，是相对它自己说的。要知道障碍在地图上的哪里，就要一级一级换算：雷达到车身，车身到地图。

ROS 2 里专门管这件事的工具叫 tf。每个坐标系叫一个 frame。几个以后天天见的名字：

| 坐标系 | 是什么 |
|---|---|
| `map` | 地图。固定不动 |
| `odom` | 里程计的起点。机器人开机时的位置 |
| `base_link` 或 `base_footprint` | 机器人车身 |
| `base_scan`、`laser` 之类 | 激光雷达 |

它们连成一条链：`map → odom → base_link → 激光雷达`。

坐标轴的规定：x 朝前，y 朝左，z 朝上。角度逆时针为正。

这一节先知道概念，下周开了仿真小车再实际看。更完整的解释在 `知识点/K01_机器人基础概念.md`。

### RViz2

RViz2 是机器人世界的"显示器"，能把话题里的数据画出来：地图、激光点、机器人模型、路径。它只负责显示，不产生任何数据。

```
$ rviz2
```

先打开看一眼界面：左边是显示项列表，左下角 Add 按钮用来添加显示项，最上面 Fixed Frame 选择以哪个坐标系为基准。下周配合仿真小车使用。

### 这一周的过关标准

写一个启动文件，一次启动乌龟、画正方形节点和位置监视节点，并且正方形的边长可以用参数改。

---

## 第 8 周：仿真小车和录包

### 装 TurtleBot3 仿真

TurtleBot3 是一款常用的教学小车，有完整的仿真。

```
$ sudo apt install ros-humble-turtlebot3* ros-humble-gazebo-ros-pkgs
$ echo 'export TURTLEBOT3_MODEL=burger' >> ~/.bashrc
$ echo 'export GAZEBO_MODEL_PATH=$GAZEBO_MODEL_PATH:/opt/ros/humble/share/turtlebot3_gazebo/models' >> ~/.bashrc
$ source ~/.bashrc
```

Gazebo 是仿真软件：它模拟出一个有物理规律的世界，里面的小车有轮子、有激光雷达，对 ROS 2 来说和真车一样。

第一次先单独打开一次 Gazebo，让它完成初始化：

```
$ gazebo
```

第一次启动可能要等一两分钟。看到空的三维世界后关掉它。

### 开小车

终端一：

```
$ ros2 launch turtlebot3_gazebo turtlebot3_world.launch.py
```

你会看到：Gazebo 里有一个六边形的场地，里面有几根柱子和一台小车。

终端二：

```
$ ros2 run turtlebot3_teleop teleop_keyboard
```

按屏幕提示用 `w` `a` `s` `d` `x` 控制：`w` 加速前进，`x` 后退，`a` `d` 转向，`s` 停车。每按一下是加一点速度，不是按住才走。

Gazebo 很卡的话：电脑没有独立显卡时会这样。先忍着用，或者把 Gazebo 窗口缩小。实在不行再考虑装双系统。

### 看看这台车有哪些话题

```
$ ros2 topic list
```

重点：

| 话题 | 类型 | 内容 |
|---|---|---|
| `/cmd_vel` | `geometry_msgs/msg/Twist` | 速度指令，你发给车的 |
| `/scan` | `sensor_msgs/msg/LaserScan` | 激光雷达数据 |
| `/odom` | `nav_msgs/msg/Odometry` | 里程计：车根据轮子转了多少圈算出的自己的位置 |
| `/tf` | | 坐标变换 |

和乌龟对比：乌龟的速度话题叫 `/turtle1/cmd_vel`，小车的叫 `/cmd_vel`，消息类型一样。把你画正方形的节点里的话题名改一下，小车也能走正方形。

### 在 RViz2 里看激光雷达

终端三：

```
$ rviz2
```

1. 左上角 Fixed Frame 改成 `odom`。
2. 点左下角 Add，选 `LaserScan`，确定。
3. 展开左边的 LaserScan，Topic 选 `/scan`。
4. 如果没有点显示出来：展开 Topic 下面的 Reliability Policy，改成 `Best Effort`。
5. 再 Add 一个 `TF`，能看到各个坐标系的小箭头。
6. 再 Add 一个 `RobotModel`，Description Topic 选 `/robot_description`。

你会看到：一圈红点，形状和 Gazebo 里的墙和柱子对应。用键盘开车，点会跟着变。

把 Size 调到 0.03 左右，点看得更清楚。

### 看坐标变换

```
$ ros2 run tf2_tools view_frames
```

几秒后在当前文件夹生成一个 PDF，里面是坐标系的树状图。在 VS Code 里打开它。

```
$ ros2 run tf2_ros tf2_echo odom base_footprint
```

屏幕上不停打印车身相对于起点的位置和朝向。开车时看它变化。

### 激光雷达消息的格式

```
$ ros2 interface show sensor_msgs/msg/LaserScan
```

重要的几项：

| 字段 | 意思 |
|---|---|
| `ranges` | 一个数组，每个数是一个方向上到障碍物的距离，米 |
| `angle_min` | 数组第一个数对应的角度，弧度 |
| `angle_increment` | 相邻两个数之间差多少角度 |
| `range_min`、`range_max` | 有效距离范围 |

这台小车的激光雷达转一圈 360 个数，每度一个。`ranges[0]` 是正前方，`ranges[90]` 是正左方，`ranges[180]` 是正后方，`ranges[270]` 是正右方。

没有照到东西的方向，数值是 `inf`（无穷大）。

### 写节点：前方最近的障碍物有多远

新建 `patrol_learn/patrol_learn/front_distance.py`：

```python
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan


class FrontDistance(Node):
    def __init__(self):
        super().__init__('front_distance')
        self.sub = self.create_subscription(
            LaserScan, '/scan', self.on_scan, qos_profile_sensor_data)
        self.count = 0

    def on_scan(self, msg):
        # 正前方左右各 15 度
        front = list(msg.ranges[:15]) + list(msg.ranges[-15:])
        valid = [r for r in front if math.isfinite(r) and r > msg.range_min]
        self.count += 1
        if self.count % 5 != 0:
            return
        if valid:
            self.get_logger().info(f'前方最近 {min(valid):.2f} 米')
        else:
            self.get_logger().info('前方没有障碍物')


def main():
    rclpy.init()
    node = FrontDistance()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

两个要注意的地方：

1. `qos_profile_sensor_data`：订阅传感器话题时要用这个设置，不然可能一条消息都收不到，而且不报错。原因是传感器为了快，采用"发出去不管对方收没收到"的方式，订阅的一方要用同样的方式才对得上。**以后订阅激光雷达、相机、点云都这样写。**
2. `math.isfinite(r)`：把 `inf` 过滤掉。

登记到 `setup.py`，编译，运行，然后开着车靠近墙，看数字变小。

### 录包和回放

录包是把话题里的数据原样存到文件里，以后可以原样放出来。做实验全靠它：现场只管录，回来慢慢分析；同一段数据可以反复用来测不同版本的算法。

装 MCAP 格式的插件（本项目统一用这个格式）：

```
$ sudo apt install ros-humble-rosbag2-storage-mcap
```

录：

```
$ cd ~/campus-patrol-robots/data
$ ros2 bag record -s mcap -o test_run01 /scan /odom /tf /tf_static /cmd_vel
```

开着车转 30 秒，然后在录包的终端按 `Ctrl + C`。

看录了什么：

```
$ ros2 bag info test_run01
```

你会看到：时长、每个话题录了多少条消息。

回放：

1. **关掉 Gazebo 和键盘控制**（只留 RViz2）。
2. 运行你的 `front_distance` 节点。
3. 另开终端：

   ```
   $ ros2 bag play test_run01
   ```

你会看到：没有仿真在跑，但 RViz2 里的激光点在动，你的节点照样打印距离。对节点来说，数据是来自真传感器、仿真还是录包，没有区别。

常用选项：`--loop` 循环播放，`--rate 0.5` 半速播放。

### 这一周的过关标准

1. 录一段 30 秒的包。
2. 关掉仿真，只靠回放让 `front_distance` 节点打印出距离。
3. 把节点代码提交到仓库（录包不提交，`data/` 已经被忽略了）。

### 练习

1. 改 `front_distance`：除了前方，再算出左方和右方的最近距离，一起打印。
2. 写 `safe_stop` 节点：订阅 `/scan`，发布 `/cmd_vel`。让车一直以 0.15 米每秒直走，前方 0.4 米内有障碍就停下。这是你的第一个"会看路"的程序。

<details>
<summary>练习 2 参考答案</summary>

```python
import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan


class SafeStop(Node):
    def __init__(self):
        super().__init__('safe_stop')
        self.declare_parameter('speed', 0.15)
        self.declare_parameter('stop_distance', 0.4)
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.sub = self.create_subscription(
            LaserScan, '/scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, msg):
        front = list(msg.ranges[:15]) + list(msg.ranges[-15:])
        valid = [r for r in front if math.isfinite(r) and r > msg.range_min]
        nearest = min(valid) if valid else float('inf')

        cmd = Twist()
        if nearest > self.get_parameter('stop_distance').value:
            cmd.linear.x = self.get_parameter('speed').value
        self.pub.publish(cmd)


def main():
    rclpy.init()
    node = SafeStop()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
```

</details>

---

## 常见问题

| 现象 | 原因和办法 |
|---|---|
| `ros2: command not found` | 没有 `source /opt/ros/humble/setup.bash`。加到 `~/.bashrc` 并重开终端 |
| `Package 'patrol_learn' not found` | 没有 `source install/setup.bash`，或者没编译 |
| `No executable found` | `setup.py` 的 `entry_points` 里没登记，或者登记后没重新编译 |
| `colcon build` 报一堆错 | 是不是在 `src` 里面运行的？要在 `ros2_ws` 那一层 |
| 改了代码没生效 | 编译时没加 `--symlink-install`，或者新加了文件没重新编译 |
| 节点收不到 `/scan` | 订阅时没用 `qos_profile_sensor_data` |
| RViz2 里看不到激光点 | Fixed Frame 选错了，或者 Reliability Policy 要改成 Best Effort |
| `ros2 topic list` 里看到别人的话题 | 和别人在同一个网络里。在 `~/.bashrc` 里加 `export ROS_DOMAIN_ID=一个 1 到 100 的数字`，和别人不一样就行 |
| Gazebo 打开是黑的或闪退 | 先 `wsl --update`；还不行就记下报错来问 |
| Gazebo 里没有小车 | 检查 `echo $TURTLEBOT3_MODEL` 是不是 `burger` |

排查问题的固定顺序：

1. `ros2 node list`：节点在不在？
2. `ros2 topic list`：话题在不在？
3. `ros2 topic info 话题`：有没有发布者和订阅者？
4. `ros2 topic hz 话题`：有没有数据在发？
5. `ros2 topic echo 话题`：数据对不对？

九成的问题走完这五步就能定位。

---

## 学完之后应该能回答

- 节点、话题、消息分别是什么？
- 发布者和订阅者互相知道对方是谁吗？
- `Twist` 消息里对小车有用的是哪两个数？
- `colcon build` 之后为什么要 `source`？
- 订阅激光雷达话题时要注意什么？
- 录包有什么用？回放时节点能分辨数据是录的还是实时的吗？
- `map`、`odom`、`base_link` 分别是什么坐标系？
