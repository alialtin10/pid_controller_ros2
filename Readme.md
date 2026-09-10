# PID Controller ROS 2

## Description

The `pid_controller` ROS 2 package provides PID-based motion control for differential drive robots like TurtleBot3.  
It allows the user to send a goal position (`x`, `y`, `theta`) and moves the robot to that position using a PID control algorithm.  

- Supports Python and C++ nodes.
- Works on both simulation (Gazebo) and real robots.
- Action-based goal sending and feedback are included.

---

## Demo / Video

[![Robot PID Control Demo](https://img.youtube.com/vi/Pda97KnRFqM/0.jpg)](https://youtu.be/Pda97KnRFqM)

Watch on YouTube: https://youtu.be/Pda97KnRFqM

This video demonstrates the robot moving to a target pose using the PID controller and reporting success once the goal is reached.

---

## Features

- PID-based linear and angular velocity control
- Receives goal position (`x`, `y`, `theta`)
- Action client-server integration
- Works with both Python and C++ nodes
- Easy integration with ROS 2 and launch files

---

## What is PID?

PID (Proportional-Integral-Derivative) is one of the most commonly used control algorithms in robotics and industrial systems.  
The goal is to **minimize the error between the desired value and the current value** of a system.

- **P (Proportional)**: Response proportional to the current error. Larger error → stronger correction.
- **I (Integral)**: Accounts for accumulated error over time. Corrects continuous small errors.
- **D (Derivative)**: Responds to the rate of change of the error. Stabilizes sudden changes.

Formula:  
\[
u(t) = K_p e(t) + K_i \int e(t) dt + K_d \frac{de(t)}{dt}
\]

---

## Usage

1. Launch the robot simulation or real robot with the launch file:
```bash
ros2 launch sim_bringup turtlebot3_pid_sim.launch.py
```
2. Run the action file that will send the target location:
```bash
ros2 run goal_action publish_goal_pose
```
3. Run the PID controller
```bash
ros2 launch pid_controller PID_sim.launch.py 
```

#  Future Plans and Development Roadmap 

### Simulation Environment Enhancement 

Custom World Creation: A complex simulation world (.world file) for Gazebo or Ignition will be designed, including obstacles, ramps, and various surface textures. This will allow the PID controller to be tested in more challenging scenarios.

### Custom Robot Integration

Own URDF/XACRO Model: In addition to or as an alternative to the TurtleBot3, our own robot model's URDF/XACRO definitions will be created and integrated, featuring custom sensor configurations and kinematic properties.

### Obstacle Avoidance Capability

Scan Data Acquisition: Lidar (Scan) data will be received and processed via ROS 2 to provide the robot with environmental awareness.

Bug2 Algorithm Implementation: The Bug2 algorithm will be implemented and integrated with the existing PID controller to enable basic obstacle avoidance (Path Planning) when the robot is moving toward a goal.