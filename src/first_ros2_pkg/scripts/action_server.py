#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from rclpy.action import ActionServer
from first_ros2_pkg.action import Navigate

class NavigateActionServer(Node):
    def __init__(self):
        super().__init__("action_server_node")
        self._action_server = ActionServer(self, Navigate, 'navigate', self.navigate_callback)
        
    def navigate_callback(self, goal_handle):
        print('Received Goal')
        
        robot_goal_point = [goal_handle.request.goal_point.x,
                            goal_handle.request.goal_point.y,
                            goal_handle.request.goal_point.z]
        
        print("Goal Point: " + str(robot_goal_point))
        
def main(args=None):
    rclpy.init()
    action_server_node = NavigateActionServer()
    print("Action Server Node running...")

    try:
        rclpy.spin(action_server_node)
    except KeyboardInterrupt:
        print("Terminating Node ...")
        action_server_node.destroy_node()
        
if __name__ == "__main__":
    main()