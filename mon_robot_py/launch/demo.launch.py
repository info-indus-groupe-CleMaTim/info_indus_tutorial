from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('gain', default_value='2.0'),
        Node(
            package='mon_robot_py',
            executable='doubler',
            output='screen',
            parameters=[{'gain': LaunchConfiguration('gain')}],
        ),
    ])
