#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import TwistStamped, Pose2D
from nav_msgs.msg import Odometry
from rclpy.action import ActionServer
from rclpy.clock import Clock
import time
from interfaces.action import FollowPose

class PIDControllerNode(Node):
    def __init__(self):
        super().__init__('pid_controller_node')

        self.ANGLE_THRESHOLD = 0.1

        # PID param
        self.kp_lin = 1.0
        self.ki_lin = 0.0
        self.kd_lin = 0.2

        self.kp_ang = 2.0
        self.ki_ang = 0.0
        self.kd_ang = 0.3

        # Goal status
        self.goal_x = None
        self.goal_y = None
        self.goal_theta = None

        # PID state
        self.prev_lin_error = 0.0
        self.integral_lin = 0.0

        self.prev_ang_error = 0.0
        self.integral_ang = 0.0

        # Publisher
        self.cmd_pub = self.create_publisher(TwistStamped, '/cmd_vel', 10)

        # Subscribers
        self.odom_sub = self.create_subscription(Odometry, '/odom', self.odom_callback, 10)

        # Robot state
        self.current_x = 0.0
        self.current_y = 0.0
        self.current_yaw = 0.0

        # Action Server
        self._action_server = ActionServer(
            self,
            FollowPose,
            'follow_pose',
            execute_callback=self.execute_callback)

    def odom_callback(self, msg: Odometry):
        self.current_x = msg.pose.pose.position.x
        self.current_y = msg.pose.pose.position.y

        # Quaternion -> Yaw
        q = msg.pose.pose.orientation
        siny_cosp = 2 * (q.w * q.z + q.x * q.y)
        cosy_cosp = 1 - 2 * (q.y * q.y + q.z * q.z)
        self.current_yaw = math.atan2(siny_cosp, cosy_cosp)

    def execute_callback(self, goal_handle):
            goal = goal_handle.request
            # geometry_msgs/Pose içinden erişiyoruz
            x_goal = goal.target_pose.position.x
            y_goal = goal.target_pose.position.y

            # orientation'dan yaw açısını al
            q = goal.target_pose.orientation
            import math
            # Quaternion -> Yaw
            siny_cosp = 2 * (q.w * q.z + q.x * q.y)
            cosy_cosp = 1 - 2 * (q.y * q.y + q.z * q.z)
            theta_goal = math.atan2(siny_cosp, cosy_cosp)
            self.goal_theta = theta_goal
            self.get_logger().info("aasdasd")
            self.get_logger().info(f"Yeni hedef alındı: x={x_goal}, y={y_goal}, theta={theta_goal:.2f}")
            self.get_logger().info("aasdasd")
            rate_hz = 10
            success = False

            while rclpy.ok():
                rclpy.spin_once(self)
                dx = x_goal - self.current_x
                dy = y_goal - self.current_y
                distance = math.sqrt(dx**2 + dy**2)

                # Hedef yön
                target_yaw = math.atan2(dy, dx)
                error_yaw = target_yaw - self.current_yaw
                error_yaw = math.atan2(math.sin(error_yaw), math.cos(error_yaw))

                # Lineer PID
                lin_error = distance
                self.integral_lin += lin_error
                derivative_lin = lin_error - self.prev_lin_error
                v = (self.kp_lin * lin_error +
                self.ki_lin * self.integral_lin +
                self.kd_lin * derivative_lin)
                self.prev_lin_error = lin_error
                    
                #Açısal PID (pozisyona göre)
                self.integral_ang += error_yaw
                derivative_ang = error_yaw - self.prev_ang_error
                w = (self.kp_ang * error_yaw +
                    self.ki_ang * self.integral_ang +
                    self.kd_ang * derivative_ang)
                self.prev_ang_error = error_yaw


                # # PID hesaplama
                # v = self.kp_lin * distance + self.kd_lin * (distance - self.prev_lin_error)
                # w = self.kp_ang * error_yaw + self.kd_ang * (error_yaw - self.prev_ang_error)
                # self.prev_lin_error = distance
                # self.prev_ang_error = error_yaw

                cmd = TwistStamped()
                if distance > 0.2:
                    self.get_logger().info("------------------------")
                    self.get_logger().info("distance>0.2")
                    self.get_logger().info("------------------------")

                    cmd.twist.linear.x = max(min(v, 0.5), -0.5)
                    cmd.twist.angular.z = max(min(w, 1.0), -1.0)
                else:
                    theta_error = self.goal_theta - self.current_yaw
                    theta_error = math.atan2(math.sin(theta_error), math.cos(theta_error))

                    w_theta = 1.5 * theta_error
                    if abs(theta_error) > self.ANGLE_THRESHOLD:
                        self.get_logger().info("------------------------")
                        self.get_logger().info(f"error_yaw : {theta_error} , ThreshHold : {self.ANGLE_THRESHOLD}")
                        self.get_logger().info("------------------------")
                        cmd.twist.linear.x = 0.0
                        cmd.twist.angular.z = max(min(w_theta, 1.0), -1.0)

                    
                    else:
                        self.get_logger().info("------------------------")
                        self.get_logger().info("finish")
                        self.get_logger().info("------------------------")
                        cmd.twist.linear.x = 0.0
                        cmd.twist.angular.z = 0.0
                        self.cmd_pub.publish(cmd)
                        self.prev_lin_error = 0.0
                        self.integral_lin = 0.0
                        self.prev_ang_error = 0.0
                        self.integral_ang = 0.0
                        success = True
                        break

                self.cmd_pub.publish(cmd)
                time.sleep(1.0 / rate_hz)

            goal_handle.succeed()
            result = FollowPose.Result()
            result.success = success
            return result


def main(args=None):
    rclpy.init(args=args)
    node = PIDControllerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
