# docker

一条命令起一个装好 ROS 2 Humble、Nav2、slam_toolbox、MCAP 插件的环境。

## 用法

在仓库根目录运行：

```
chmod +x docker/run.sh
./docker/run.sh
```

第一次会构建镜像，要下载几个 G，等一会儿。之后进到容器里，仓库挂载在 `/ws`。

容器里：

```
cd /ws/ros2_ws
colcon build --symlink-install
source install/setup.bash
```

## 说明

- 从零开始的同学不需要用这个，直接按教程在 WSL2 或 Ubuntu 里装就行。这个是给想在别的电脑上快速复现环境的人用的。
- 图形界面：Linux 上先运行 `xhost +local:docker`；WSL2 通常直接可用；Mac 上窗口转发比较麻烦，建议只在容器里跑节点和回放。
- 和真机联调时用原生 Ubuntu，不要用容器。
- 这两个文件没有实际构建过。第一次用时如果某个包名装不上，去掉那一行或者查一下现在的包名。
- 详细说明见 `李勇文档/03_跟踪器节点与Docker.md` 第 5 节。
