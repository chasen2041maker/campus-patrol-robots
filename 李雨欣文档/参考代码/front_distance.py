import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import LaserScan


class FrontDistance(Node):
    def __init__(self):
        super().__init__('front_distance')
        self.sub = self.create_subscription(
            LaserScan, '/scan', self.on_scan, qos_profile_sensor_data)
        self.count = 0

    def on_scan(self, msg):
        # 正前方左右各 15 度
        front = list(msg.ranges[:15]) + list(msg.ranges[-15:])
        valid = [r for r in front if math.isfinite(r) and r > msg.range_min]
        self.count += 1
        if self.count % 5 != 0:
            return
        if valid:
            self.get_logger().info(f'前方最近 {min(valid):.2f} 米')
        else:
            self.get_logger().info('前方没有障碍物')


def main():
    rclpy.init()
    node = FrontDistance()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
