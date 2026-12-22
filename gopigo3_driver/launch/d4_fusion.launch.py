import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node


def generate_launch_description():
    drv_share = get_package_share_directory('gopigo3_driver')
    params = os.path.join(drv_share, 'config', 'gopigo3.yaml')
    ekf = os.path.join(drv_share, 'config', 'ekf_mur.yaml')

    return LaunchDescription([
        # L'EKF publie odom -> base_footprint à la place de l'odométrie.
        IncludeLaunchDescription(
            PythonLaunchDescriptionSource(
                os.path.join(drv_share, 'launch', 'demo_ligne.launch.py')),
            launch_arguments={'longueur': '1.0', 'publish_tf': 'false'}.items()),
        Node(package='urg_node', executable='urg_node_driver',
             name='urg_node', parameters=[params]),
        Node(package='gopigo3_driver', executable='mesure_mur',
             name='mesure_mur', parameters=[params]),
        Node(package='robot_localization', executable='ekf_node',
             name='ekf_filter_node', parameters=[ekf]),
    ])
