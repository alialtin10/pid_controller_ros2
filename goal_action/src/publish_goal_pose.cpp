#include <rclcpp/rclcpp.hpp>
#include "interfaces/action/follow_pose.hpp" 
#include <rclcpp_action/rclcpp_action.hpp>
#include <memory>
#include <iostream>

using FollowPose = interfaces::action::FollowPose;
using GoalHandleFollowPose = rclcpp_action::ClientGoalHandle<FollowPose>;

class GoalActionClient : public rclcpp::Node
{
public:
    GoalActionClient()
    : Node("goal_action_client")
    {
        client_ptr_ = rclcpp_action::create_client<FollowPose>(
            this,
            "follow_pose");

        send_next_goal();
    }

private:
    rclcpp_action::Client<FollowPose>::SharedPtr client_ptr_;

    void send_next_goal()
    {
        // Hedefleri kullanıcıdan al
        double x, y, theta;
        std::cout << "Goal x: "; std::cin >> x;
        std::cout << "Goal y: "; std::cin >> y;
        std::cout << "Goal theta: "; std::cin >> theta;

        auto goal_msg = FollowPose::Goal();
        goal_msg.target_pose.position.x = x;
        goal_msg.target_pose.position.y = y;

        goal_msg.target_pose.orientation.z = sin(theta / 2.0);
        goal_msg.target_pose.orientation.w = cos(theta / 2.0);

        if (!client_ptr_->wait_for_action_server(std::chrono::seconds(5))) {
            RCLCPP_ERROR(this->get_logger(), "Dont Find Action Server");
            return;
        }

        auto send_goal_options = rclcpp_action::Client<FollowPose>::SendGoalOptions();
        send_goal_options.result_callback =
            [this](const GoalHandleFollowPose::WrappedResult & result) {
                if(result.code == rclcpp_action::ResultCode::SUCCEEDED && result.result->success) {
                    RCLCPP_INFO(this->get_logger(), "The target was successfully achieved!");
                } else {
                    RCLCPP_WARN(this->get_logger(), "Failure to reach the target!");
                }

                // Yeni hedef al
                send_next_goal();
            };

        client_ptr_->async_send_goal(goal_msg, send_goal_options);
    }
};

int main(int argc, char ** argv)
{
    rclcpp::init(argc, argv);
    rclcpp::spin(std::make_shared<GoalActionClient>());
    rclcpp::shutdown();
    return 0;
}
