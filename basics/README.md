# basics

纯 Python 的基础算法，不依赖 ROS 2，装好 Python 就能跑。学习阶段 2 用它练手，后面用它给实验打分。

## 计划放进来的文件

从 highway-sim-eval 复制过来，原仓库保持不变。

| 文件 | 内容 | 原位置 |
|---|---|---|
| `fake_lidar.py` | 假激光雷达，生成练习用的点云 | `sim/fake_lidar.py` |
| `perception.py` | 去地面、DBSCAN 聚类、画框 | `ads/perception.py` |
| `tracking.py` | 卡尔曼滤波、匹配、多目标跟踪 | `ads/tracking.py` |
| `metrics.py` | 检测和跟踪的打分 | `evaluation/metrics.py` |
| `tests/` | 对应的测试 | `tests/` |
| `cpp/` | C++ 版跟踪器 | `cpp/` |

复制后要做的事：

1. 把文件开头的导入路径改成本仓库的。
2. 跑一遍测试，全绿再提交。
3. 在本文件里记下是从原仓库哪一次提交复制的。

## 怎么运行

```
cd basics
python -m pytest -q
```
