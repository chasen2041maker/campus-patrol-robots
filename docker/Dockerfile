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
