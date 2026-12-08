#!/bin/bash
# 用法：./record.sh real corridor-crossing 03
NAME="$(date +%F)_$1_$2_$3"
mkdir -p ~/campus-patrol-robots/data/"$(date +%F)"
cd ~/campus-patrol-robots/data/"$(date +%F)" || exit 1
ros2 bag record -s mcap -o "$NAME" \
  /points /imu /odom /tf /tf_static /cmd_vel /camera/color/image_raw/compressed /camera/color/camera_info
echo "录完了。现在填写 $NAME.yaml"
