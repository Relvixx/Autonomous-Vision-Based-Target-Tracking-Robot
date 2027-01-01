from launch import LaunchDescription
from launch.actions import ExecuteProcess
from launch.substitutions import PathJoinSubstitution

from launch_ros.actions import Node
from launch_ros.substitutions import FindPackageShare
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():

    package_share = FindPackageShare("visual_target_tracking")

    world_path = PathJoinSubstitution([
        package_share,
        "worlds",
        "first_world.sdf"
    ])

    bridge_config = PathJoinSubstitution([
        package_share,
        "config",
        "bridge.yaml"
    ])

    tracking_config = PathJoinSubstitution([
        package_share,
        "config",
        "tracking.yaml"
    ])

    # Start Gazebo
    gazebo = ExecuteProcess(
        cmd=["gz", "sim", "-r", world_path],
        output="screen"
    )

    # Start ROS-Gazebo Bridge
    bridge = Node(
        package="ros_gz_bridge",
        executable="parameter_bridge",
        name="ros_gz_bridge",
        parameters=[{
            "config_file": ParameterValue(
                bridge_config,
                value_type=str
            )
        }],
        output="screen"
    )

    # Start camera_subscriber
    camera = Node(
        package='visual_target_tracking',
        executable='camera_subscriber',
        name='camera_subscriber',
        parameters=[tracking_config],
        output='screen'
    )

    # Start direction_subscriber
    direction = Node(
        package='visual_target_tracking',
        executable='direction_subscriber',
        name='direction_subscriber',
        parameters=[tracking_config],
        output='screen'
    )

    return LaunchDescription([
        gazebo,
        bridge,
        camera,
        direction
    ])