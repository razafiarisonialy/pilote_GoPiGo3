import os

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.substitutions import Command
from launch_ros.actions import Node
from launch_ros.parameter_descriptions import ParameterValue


def generate_launch_description():
    share = get_package_share_directory('gopigo3_description')
    urdf = os.path.join(share, 'urdf', 'gopigo3.urdf.xacro')
    rviz = os.path.join(share, 'rviz', 'gopigo3.rviz')
    description = ParameterValue(Command(['xacro ', urdf]), value_type=str)

    return LaunchDescription([
        Node(package='robot_state_publisher', executable='robot_state_publisher',
             parameters=[{'robot_description': description}]),
        Node(package='joint_state_publisher_gui', executable='joint_state_publisher_gui'),
        Node(package='rviz2', executable='rviz2', arguments=['-d', rviz]),
    ])
