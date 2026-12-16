import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64


class Doubler(Node):
    def __init__(self):
        super().__init__('doubler')
        self.gain = self.declare_parameter('gain', 2.0).value
        self.pub = self.create_publisher(Float64, 'sortie', 10)
        self.sub = self.create_subscription(Float64, 'entree', self.on_msg, 10)

    def on_msg(self, msg):
        out = Float64()
        out.data = self.gain * msg.data
        self.pub.publish(out)


def main():
    rclpy.init()
    rclpy.spin(Doubler())
    rclpy.shutdown()
