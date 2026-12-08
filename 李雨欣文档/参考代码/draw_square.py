import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DrawSquare(Node):
    def __init__(self):
        super().__init__('draw_square')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.dt = 0.05
        self.t = 0.0
        self.timer = self.create_timer(self.dt, self.on_timer)

    def on_timer(self):
        msg = Twist()
        phase = self.t % 3.0             # 每 3 秒一个循环
        if phase < 2.0:
            msg.linear.x = 1.0           # 直走 2 秒
        else:
            msg.angular.z = 1.5708       # 转 1 秒
        self.pub.publish(msg)
        self.t += self.dt


def main():
    rclpy.init()
    node = DrawSquare()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
