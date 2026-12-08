#!/bin/bash
# 两台车同时巡检。用法：./run_dual.sh 方案前缀 结果前缀
# 例如：./run_dual.sh plan_terrain out_terrain_run01
# 会读 plan_terrain_wheel.csv 和 plan_terrain_track.csv
# 出生位置要和仿真里两台车实际的位置一致
ros2 run patrol_bringup patrol "$1"_wheel.csv "$2"_wheel.csv 0.0 0.5 0.0 --ros-args -r __ns:=/robot1 &
ros2 run patrol_bringup patrol "$1"_track.csv "$2"_track.csv 0.0 -0.5 0.0 --ros-args -r __ns:=/robot2 &
wait
