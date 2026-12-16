import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    share = get_package_share_directory('mon_robot_py')
    with open(os.path.join(share, 'urdf', 'five_bar.urdf')) as f:
        urdf = f.read()
    return LaunchDescription([
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': urdf}]),
        Node(package='mon_robot_py', executable='five_bar_node', output='screen'),
        Node(package='rviz2', executable='rviz2'),
    ])
