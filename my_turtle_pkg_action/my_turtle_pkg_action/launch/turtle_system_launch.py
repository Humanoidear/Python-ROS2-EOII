from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def launch_setup(context, *args, **kwargs):
    # Get launch arguments
    x = float(LaunchConfiguration('x').perform(context))
    y = float(LaunchConfiguration('y').perform(context))

    # Clamp coordinates to TurtleSim limits
    x = max(0.0, min(11.0, x))
    y = max(0.0, min(11.0, y))

    return [
        Node(
            package='my_turtle_pkg',
            executable='turtle_spawn',
            name='turtle_spawn',
            output='screen',
            parameters=[{'x': x, 'y': y}]
        ),
        Node(
            package='my_turtle_pkg',
            executable='turtle_follower',
            name='turtle_follower',
            output='screen'
        ),
        Node(
            package='my_turtle_pkg',
            executable='turtle_info_server',
            name='turtle_info_server',
            output='screen'
        ),
        Node(
            package='my_turtle_pkg',
            executable='turtle_info_client',
            name='turtle_info_client',
            output='screen'
        )
    ]

def generate_launch_description():
    return LaunchDescription([
        DeclareLaunchArgument('x', default_value='2.0', description='Initial X position of explorer'),
        DeclareLaunchArgument('y', default_value='2.0', description='Initial Y position of explorer'),
        OpaqueFunction(function=launch_setup)
    ])
