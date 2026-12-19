from launch import LaunchDescription
from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch.substitutions import PathJoinSubstitution


def generate_launch_description():

    config_file = PathJoinSubstitution([
        FindPackageShare('visual_target_tracking'),
        'config',
        'tracking.yaml'
    ])

    return LaunchDescription([

        Node(
            package='visual_target_tracking',
            executable='target_publisher',
            name='target_publisher',
            parameters=[config_file],
            output='screen'
        ),

        Node(
                    package='visual_target_tracking',
                    executable='direction_subscriber',
                    name='direction_subscriber',
                    parameters=[config_file],
                    output='screen'
                ),

    ])