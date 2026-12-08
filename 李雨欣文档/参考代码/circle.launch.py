from launch import LaunchDescription
from launch_ros.actions import Node


def generate_launch_description():
    return LaunchDescription([
        Node(package='turtlesim', executable='turtlesim_node'),
        Node(
            package='patrol_learn',
            executable='draw_circle',
            parameters=[{'speed': 1.5, 'turn': 0.8}],
        ),
        Node(package='patrol_learn', executable='watch_pose'),
    ])
