from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, OpaqueFunction
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node

def launch_setup(context, *args, **kwargs):
    # Obtener argumentos del launch
    x = float(LaunchConfiguration('x').perform(context))
    y = float(LaunchConfiguration('y').perform(context))

    # Limitar coordenadas al rango de turtlesim (0 a 11)
    x = max(0.0, min(11.0, x))
    y = max(0.0, min(11.0, y))

    return [
        # Nodo para crear la tortuga explorer
        Node(
            package='my_turtle_pkg',
            executable='turtle_spawn',
            name='turtle_spawn',
            output='screen',
            parameters=[{'x': x, 'y': y}]
        ),
        # Nodo seguidor (explorer sigue a turtle1)
        Node(
            package='my_turtle_pkg',
            executable='turtle_follower',
            name='turtle_follower',
            output='screen'
        ),
        # Servidor de informacion
        Node(
            package='my_turtle_pkg',
            executable='turtle_info_server',
            name='turtle_info_server',
            output='screen'
        ),
        # Cliente de informacion
        Node(
            package='my_turtle_pkg',
            executable='turtle_info_client',
            name='turtle_info_client',
            output='screen'
        )
    ]

def generate_launch_description():
    return LaunchDescription([
        # Parametro x para posicion inicial de explorer
        DeclareLaunchArgument('x', default_value='2.0', description='Posicion X inicial de explorer'),
        # Parametro y para posicion inicial de explorer
        DeclareLaunchArgument('y', default_value='2.0', description='Posicion Y inicial de explorer'),
        OpaqueFunction(function=launch_setup)
    ])
