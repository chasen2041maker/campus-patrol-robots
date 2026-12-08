#!/bin/bash
# 在仓库根目录运行：./docker/run.sh
docker build -t patrol:humble docker/
docker run -it --rm \
  --net=host \
  -e DISPLAY="$DISPLAY" \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v "$(pwd)":/ws \
  patrol:humble bash
