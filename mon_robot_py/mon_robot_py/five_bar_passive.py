import math

from mon_robot_py.five_bar import FiveBarParams, forward
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState


def wrap(a):
    return math.atan2(math.sin(a), math.cos(a))


class FiveBarPassive(Node):
    """Lit les angles moteurs sur /joint_states, publie les coudes passifs."""

    def __init__(self):
        super().__init__('five_bar_passive')
        self.p = FiveBarParams()
        self.pub = self.create_publisher(JointState, 'joint_states', 10)
        self.create_subscription(JointState, 'joint_states', self.on_js, 10)

    def on_js(self, msg):
        if 'motor_left' not in msg.name or 'motor_right' not in msg.name:
            return  # nos propres messages (coudes) : on les ignore
        p = self.p
        q1 = msg.position[msg.name.index('motor_left')]
        q2 = msg.position[msg.name.index('motor_right')]
        try:
            u, v = forward(q1, q2, p)
        except ValueError:
            self.get_logger().warn(
                'Angles moteurs incompatibles : le mécanisme ne peut pas se fermer',
                throttle_duration_sec=2.0)
            return
        ax = p.m1[0] + p.l1_left * math.cos(q1)
        ay = p.m1[1] + p.l1_left * math.sin(q1)
        bx = p.m2[0] + p.l1_right * math.cos(q2)
        by = p.m2[1] + p.l1_right * math.sin(q2)
        out = JointState()
        out.header.stamp = msg.header.stamp
        out.name = ['elbow_left', 'elbow_right']
        out.position = [wrap(math.atan2(v - ay, u - ax) - q1),
                        wrap(math.atan2(v - by, u - bx) - q2)]
        self.pub.publish(out)


def main():
    rclpy.init()
    rclpy.spin(FiveBarPassive())
    rclpy.shutdown()
