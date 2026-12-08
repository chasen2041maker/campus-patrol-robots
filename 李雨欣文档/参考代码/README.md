# 参考代码

教程里出现的完整代码，放在这里备查。

**先自己照着教程敲，敲完跑不通再来这里对照。** 直接复制这些文件学不到东西。对照的办法：`diff 你的文件 这里的文件`，或者在 VS Code 里选中两个文件，右键"将已选项进行比较"。

| 文件 | 来自哪一课 | 放到哪里用 |
|---|---|---|
| `draw_circle.py` | 第 4 课第 6 周 | `ros2_ws/src/patrol_learn/patrol_learn/` |
| `watch_pose.py` | 第 4 课第 6 周 | 同上 |
| `draw_square.py` | 第 4 课第 6 周练习 | 同上 |
| `circle.launch.py` | 第 4 课第 7 周 | `ros2_ws/src/patrol_learn/launch/` |
| `front_distance.py` | 第 4 课第 8 周 | `ros2_ws/src/patrol_learn/patrol_learn/` |
| `safe_stop.py` | 第 4 课第 8 周练习 | 同上 |
| `patrol.py` | 第 5 课第 12 周，含第 6 课的修改（出生位置从命令行传入） | `ros2_ws/src/patrol_bringup/patrol_bringup/` |
| `score_bag.py` | 第 5 课第 13 周 | 同上 |
| `allocation.py` | 第 6 课第 14 周 | 同上 |
| `test_allocation.py` | 第 6 课第 14 周 | `ros2_ws/src/patrol_bringup/test/` |
| `run_dual.sh` | 第 6 课第 15 周 | 任意位置，`chmod +x` 后运行 |
| `front_distance.cpp` | 第 8 课第七次 | `ros2_ws/src/patrol_cpp/src/` |
| `points_sim.csv` | 第 5 课 | `ros2_ws/src/patrol_bringup/config/` |
| `points_10.csv` | 第 6 课 | 同上 |

注意：

- 放进功能包之后，要在 `setup.py` 的 `entry_points` 里登记，然后重新 `colcon build`。教程里有写。
- 两个 CSV 里的坐标是示例。要换成你在自己地图上用 `Publish Point` 点出来的坐标，否则点可能落在墙里。
- `allocation.py` 和 `test_allocation.py` 不依赖 ROS 2，实际运行过，测试通过。其余依赖 ROS 2 的文件只做过语法检查，没有在真实环境里运行过。发现问题就改，并把这里的文件也更新。
- `allocation.py` 里两台机器人的出发位置和速度是示例值，要改成和你的仿真或真机一致。
