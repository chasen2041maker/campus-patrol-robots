import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose


class WatchPose(Node):
    def __init__(self):
        super().__init__('watch_pose')
        self.sub = self.create_subscription(Pose, '/turtle1/pose', self.on_pose, 10)
        self.count = 0

    def on_pose(self, msg):
        self.count += 1
        if self.count % 30 == 0:          # 每收到 30 条才打印一次，不然刷屏
            self.get_logger().info(f'x={msg.x:.2f} y={msg.y:.2f} theta={msg.theta:.2f}')


def main():
    rclpy.init()
    node = WatchPose()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
