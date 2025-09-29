#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, DeclareLaunchArgument
from launch.substitutions import LaunchConfiguration, PathJoinSubstitution
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    # Kendi paketimizin yolunu al (altındaki launch dosyalarını dahil etmek için)
    pid_pkg_share_dir = get_package_share_directory('pid_controller')
    
    # ---  DEFINE PID CONTROLLER NODE (Python) ---
    pid_node = Node(
        package='pid_controller',
        executable='pid_controller_node',
        name='python_pid_controller',
        output='screen',

    )

    # --- 3. RETURN LAUNCH DESCRIPTION ---
    return LaunchDescription([
        pid_node 
    ])