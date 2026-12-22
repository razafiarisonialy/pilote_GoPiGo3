import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, RegisterEventHandler, TimerAction
from launch.event_handlers import OnProcessExit
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def trajectoire(**parametres):
    return Node(package='gopigo3_driver', executable='trajectoire', output='screen',
                parameters=[parametres])


def generate_launch_description():
    launch_dir = os.path.join(get_package_share_directory('gopigo3_driver'), 'launch')
    ligne = trajectoire(forme='ligne', longueur=0.5)
    gauche = trajectoire(forme='rotation', tours=1.0, sens=1)
    droite = trajectoire(forme='rotation', tours=1.0, sens=-1)

    return LaunchDescription([
        IncludeLaunchDescription(PythonLaunchDescriptionSource(
            os.path.join(launch_dir, 'bringup.launch.py'))),
        RegisterEventHandler(OnProcessExit(target_action=ligne, on_exit=[gauche])),
        RegisterEventHandler(OnProcessExit(target_action=gauche, on_exit=[droite])),
        # Laisse le driver démarrer : la trajectoire est réglée en temps.
        TimerAction(period=3.0, actions=[ligne]),
    ])
