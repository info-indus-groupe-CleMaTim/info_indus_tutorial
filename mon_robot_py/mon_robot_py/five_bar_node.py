import math

from geometry_msgs.msg import Point
from mon_robot_py.five_bar import FiveBarParams, forward, inverse
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState


def wrap(a):
    return math.atan2(math.sin(a), math.cos(a))


class FiveBarNode(Node):
    """Reçoit une cible (u, v) en mm sur /target, publie /joint_states."""

    def __init__(self):
        super().__init__('five_bar')
        self.p = FiveBarParams()
        self.q = inverse(30.83, 201.17, self.p)  # pose du CAO
        self.pub = self.create_publisher(JointState, 'joint_states', 10)
        self.create_subscription(Point, 'target', self.on_target, 10)
        self.create_timer(0.05, self.publish)

    def on_target(self, msg):
        try:
            self.q = inverse(msg.x, msg.y, self.p)
        except ValueError as e:
            self.get_logger().warn(f'Cible ({msg.x}, {msg.y}) refusée : {e}')

    def publish(self):
        p = self.p
        q1, q2 = self.q
        u, v = forward(q1, q2, p)
        ax = p.m1[0] + p.l1_left * math.cos(q1)
        ay = p.m1[1] + p.l1_left * math.sin(q1)
        bx = p.m2[0] + p.l1_right * math.cos(q2)
        by = p.m2[1] + p.l1_right * math.sin(q2)
        msg = JointState()
        msg.header.stamp = self.get_clock().now().to_msg()
        msg.name = ['motor_left', 'elbow_left', 'motor_right', 'elbow_right']
        msg.position = [
            q1,
            wrap(math.atan2(v - ay, u - ax) - q1),
            q2,
            wrap(math.atan2(v - by, u - bx) - q2),
        ]
        self.pub.publish(msg)


def main():
    rclpy.init()
    rclpy.spin(FiveBarNode())
    rclpy.shutdown()
