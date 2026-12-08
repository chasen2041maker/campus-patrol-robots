# ROS 2 功能包

学到阶段 3 再开始往这里放东西。计划有三个包：

| 包 | 内容 | 谁主做 |
|---|---|---|
| `patrol_bringup` | 启动文件、地图、Nav2 参数、巡检脚本 | 学生 |
| `patrol_tracker` | C++ 跟踪器包成的节点，接在激光雷达后面 | 校外合作者 |
| `patrol_eval` | 读录包、算指标、出结果表 | 两人一起 |

## 编译

```
cd ros2_ws
colcon build
source install/setup.bash
```

`build/`、`install/`、`log/` 三个文件夹是编译生成的，不进 Git。
