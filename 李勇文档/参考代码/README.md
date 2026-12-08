# 参考代码

文档里出现的代码骨架和配置，单独放成文件，方便直接拿去改。

| 文件 | 来自 | 放到哪里用 |
|---|---|---|
| `cloud_utils.py` | 02 专题二 | `patrol_tracker_py` 包里 |
| `markers.py` | 02 专题六 | 同上 |
| `TrackedObject.msg`、`TrackedObjectArray.msg` | 02 专题五 | `ros2_ws/src/patrol_msgs/msg/` |
| `tracker_node.py` | 03 第 3 节 | `patrol_tracker_py` 包里 |
| `tracker.yaml` | 03 第 3 节 | 包的 `config/` |
| `pyproject.toml` | 03 第 1 节 | `basics/` |
| `Dockerfile`、`run.sh` | 03 第 5 节 | 已经放了一份在仓库的 `docker/` 里 |
| `tests.yml` | 03 第 6 节 | `.github/workflows/`。等 `basics` 做成可安装的包之后再放进去，否则持续集成会一直报错 |
| `bag_io.py` | 04 第 3 节 | `patrol_eval` 包里 |
| `extract_tables.py` | 04 第 4 节 | 同上 |
| `record.sh` | 04 第 9 节 | `scripts/`，话题名到货后改 |

状态：

- 这些是按 ROS 2 Humble 的接口写的骨架，做过 Python 语法检查，没有在实际环境里运行过。
- `tracker_node.py` 调用的 `remove_ground`、`cluster_points`、`MultiTracker` 的名字和参数是假设的，要按搬进 `basics` 的实际代码改。跟踪器的 `step` 要加一个 `dt` 参数，轨迹对象要有 `id`、`x`、`y`、`vx`、`vy`、`misses` 这几个属性。
- `markers.py` 里读的是轨迹对象的 `id`、`x`、`y`。
- 话题名、坐标系名都是占位的，按实际数据包改。
