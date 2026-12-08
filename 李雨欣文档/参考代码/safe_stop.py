import math

import rclpy
from rclpy.node import Node
from rclpy.qos import qos_profile_sensor_data
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan


class SafeStop(Node):
    def __init__(self):
        super().__init__('safe_stop')
        self.declare_parameter('speed', 0.15)
        self.declare_parameter('stop_distance', 0.4)
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.sub = self.create_subscription(
            LaserScan, '/scan', self.on_scan, qos_profile_sensor_data)

    def on_scan(self, msg):
        front = list(msg.ranges[:15]) + list(msg.ranges[-15:])
        valid = [r for r in front if math.isfinite(r) and r > msg.range_min]
        nearest = min(valid) if valid else float('inf')

        cmd = Twist()
        if nearest > self.get_parameter('stop_distance').value:
            cmd.linear.x = self.get_parameter('speed').value
        self.pub.publish(cmd)


def main():
    rclpy.init()
    node = SafeStop()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
