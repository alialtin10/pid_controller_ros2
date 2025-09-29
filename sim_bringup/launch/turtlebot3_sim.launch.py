#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, ExecuteProcess
from launch.substitutions import PathJoinSubstitution
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node # ros2_control için gerekli

# TurtleBot3'ün kontrolcü yapılandırma YAML dosyasını bulun (Waffle/Burger modeline göre değişir)
# Varsayılan TurtleBot3 kurulumu genellikle bu dosyayı içerir.
def get_turtlebot_control_config(model):
    pkg_share_dir = get_package_share_directory('turtlebot3_gazebo')
    # Genellikle turtlebot3_gazebo/config/turtlebot3_<model>.yaml gibi bir yapıdadır.
    # Lütfen kendi kurulumunuzdaki doğru yolu kontrol edin. Varsayılan olarak:
    return os.path.join(pkg_share_dir, 'config', model + '.yaml')

def generate_launch_description():
    
    # Genellikle kullandığınız model: burger, waffle veya waffle_pi
    # Lütfen terminalinizde 'export TURTLEBOT3_MODEL' ile ayarladığınız modelle eşleştiğinden emin olun!
    robot_model = os.environ.get('TURTLEBOT3_MODEL', 'waffle') 

    # 1. Gazebo'yu Başlat
    turtlebot3_gazebo_share_dir = get_package_share_directory('turtlebot3_gazebo')
    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            PathJoinSubstitution([turtlebot3_gazebo_share_dir, 'launch', 'empty_world.launch.py'])
        )
    )


    # 2. KONTROLCÜLERİ YÜKLE VE BAŞLAT
    # Diferansiyel sürücü kontrolcüsünü (Diff Drive Controller) başlat
    load_diff_drive_controller = ExecuteProcess(
        cmd=['ros2', 'control', 'load_controller', '--set-state', 'active',
             'diff_drive_controller'],
        output='screen',
    )

    return LaunchDescription([
        gazebo_launch,
        load_diff_drive_controller,
    ])