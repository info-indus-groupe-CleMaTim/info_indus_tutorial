from geometry_msgs.msg import Point
from mon_robot_py.five_bar import FiveBarParams, inverse
import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64MultiArray


class FiveBarIk(Node):
    """/target (u, v en mm) -> MGI -> consigne des deux moteurs."""

    def __init__(self):
        super().__init__('five_bar_ik')
        self.p = FiveBarParams()
        self.pub = self.create_publisher(
            Float64MultiArray, '/forward_position_controller/commands', 10)
        self.create_subscription(Point, 'target', self.on_target, 10)

    def on_target(self, msg):
        try:
            q1, q2 = inverse(msg.x, msg.y, self.p)
        except ValueError as e:
            self.get_logger().warn(f'Cible ({msg.x}, {msg.y}) refusée : {e}')
            return
        out = Float64MultiArray()
        out.data = [q1, q2]
        self.pub.publish(out)


def main():
    rclpy.init()
    rclpy.spin(FiveBarIk())
    rclpy.shutdown()
