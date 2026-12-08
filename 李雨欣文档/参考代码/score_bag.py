import math
import sys

import rosbag2_py
from rclpy.serialization import deserialize_message
from rosidl_runtime_py.utilities import get_message


def read_bag(path, storage='mcap'):
    """一条一条读出包里的消息：话题名、消息、时间（纳秒）。"""
    reader = rosbag2_py.SequentialReader()
    reader.open(
        rosbag2_py.StorageOptions(uri=path, storage_id=storage),
        rosbag2_py.ConverterOptions('', ''),
    )
    types = {t.name: t.type for t in reader.get_all_topics_and_types()}
    while reader.has_next():
        topic, data, t = reader.read_next()
        yield topic, deserialize_message(data, get_message(types[topic])), t


def score(path):
    length = 0.0
    last_xy = None
    t_first_move = None
    t_last_move = None
    min_range = float('inf')

    for topic, msg, t in read_bag(path):
        if topic == '/odom':
            x = msg.pose.pose.position.x
            y = msg.pose.pose.position.y
            if last_xy is not None:
                length += math.hypot(x - last_xy[0], y - last_xy[1])
            last_xy = (x, y)

            v = abs(msg.twist.twist.linear.x)
            w = abs(msg.twist.twist.angular.z)
            if v > 0.01 or w > 0.01:
                if t_first_move is None:
                    t_first_move = t
                t_last_move = t

        elif topic == '/scan':
            for r in msg.ranges:
                if math.isfinite(r) and r > msg.range_min:
                    min_range = min(min_range, r)

    seconds = 0.0
    if t_first_move is not None:
        seconds = (t_last_move - t_first_move) / 1e9
    return {'seconds': seconds, 'length_m': length, 'min_range_m': min_range}


def main():
    if len(sys.argv) < 2:
        print('用法: score_bag 录包文件夹')
        return
    for path in sys.argv[1:]:
        s = score(path)
        print(f'{path}: 用时 {s["seconds"]:.1f} 秒, '
              f'路程 {s["length_m"]:.2f} 米, '
              f'最小距离 {s["min_range_m"]:.2f} 米')
