import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DrawCircle(Node):
    def __init__(self):
        super().__init__('draw_circle')                       # 节点的名字
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.timer = self.create_timer(0.1, self.on_timer)    # 每 0.1 秒调用一次
        self.get_logger().info('开始画圆')

    def on_timer(self):
        msg = Twist()
        msg.linear.x = 1.0
        msg.angular.z = 1.0
        self.pub.publish(msg)


def main():
    rclpy.init()
    node = DrawCircle()
    rclpy.spin(node)          # 让节点一直运行，直到按 Ctrl+C
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
