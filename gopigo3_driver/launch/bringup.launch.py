import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.substitutions import Command, LaunchConfiguration
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    desc_share = get_package_share_directory('gopigo3_description')
    drv_share = get_package_share_directory('gopigo3_driver')
    urdf = os.path.join(desc_share, 'urdf', 'gopigo3.urdf.xacro')
    params = os.path.join(drv_share, 'config', 'gopigo3.yaml')
    description = ParameterValue(Command(['xacro ', urdf]), value_type=str)
    publish_tf = ParameterValue(LaunchConfiguration('publish_tf'), value_type=bool)

    return LaunchDescription([
        DeclareLaunchArgument('publish_tf', default_value='true'),
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': description}]),
        Node(package='gopigo3_driver', executable='driver',
             name='gopigo3_driver', parameters=[params]),
        Node(package='gopigo3_driver', executable='odometry',
             name='gopigo3_odometry',
             parameters=[params, {'publish_tf': publish_tf}]),
    ])
