import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument, IncludeLaunchDescription, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    launch_dir = os.path.join(get_package_share_directory('gopigo3_driver'), 'launch')
    longueur = ParameterValue(LaunchConfiguration('longueur'), value_type=float)

    return LaunchDescription([
        DeclareLaunchArgument('longueur', default_value='1.0'),
        IncludeLaunchDescription(PythonLaunchDescriptionSource(
            os.path.join(launch_dir, 'bringup.launch.py'))),
        # Laisse le driver démarrer : la trajectoire est réglée en temps.
        TimerAction(period=3.0, actions=[
            Node(package='gopigo3_driver', executable='trajectoire', output='screen',
                 parameters=[{'forme': 'ligne', 'longueur': longueur}]),
        ]),
    ])
