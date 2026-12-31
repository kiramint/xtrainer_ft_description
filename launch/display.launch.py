from pathlib import Path

from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import DeclareLaunchArgument
from launch.conditions import IfCondition, UnlessCondition
from launch.substitutions import LaunchConfiguration
from launch_ros.actions import Node


def generate_launch_description():
    share = Path(get_package_share_directory("xtrainer_ft_description"))
    model = (share / "urdf" / "xtrainer.urdf").read_text(encoding="utf-8")
    pose = str(share / "config" / "display.yaml")
    gui = LaunchConfiguration("gui")
    return LaunchDescription([
        DeclareLaunchArgument("gui", default_value="true"),
        DeclareLaunchArgument("rviz", default_value="true"),
        Node(package="robot_state_publisher", executable="robot_state_publisher",
             parameters=[{"robot_description": model}]),
        Node(package="joint_state_publisher_gui", executable="joint_state_publisher_gui",
             parameters=[pose], condition=IfCondition(gui)),
        Node(package="joint_state_publisher", executable="joint_state_publisher",
             parameters=[pose], condition=UnlessCondition(gui)),
        Node(package="rviz2", executable="rviz2", condition=IfCondition(LaunchConfiguration("rviz")),
             arguments=["-d", str(share / "rviz" / "display.rviz")]),
    ])
