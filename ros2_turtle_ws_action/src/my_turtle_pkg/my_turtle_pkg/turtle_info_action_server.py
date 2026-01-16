import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import MultiThreadedExecutor
from turtle_interfaces.action import TurtleInfo
from turtlesim.msg import Pose
import math
import time

class TurtleInfoActionServer(Node):
    def __init__(self):
        super().__init__('turtle_info_action_server')
        
        # Use ReentrantCallbackGroup to allow concurrent execution
        self.callback_group = ReentrantCallbackGroup()
        
        self._action_server = ActionServer(
            self,
            TurtleInfo,
            'turtle_info_action',
            self.execute_callback,
            callback_group=self.callback_group
        )

        self.turtle1_pose = None
        self.explorer_pose = None

        self.create_subscription(
            Pose, '/turtle1/pose', self.turtle1_callback, 10,
            callback_group=self.callback_group
        )
        self.create_subscription(
            Pose, '/explorer/pose', self.explorer_callback, 10,
            callback_group=self.callback_group
        )

    def turtle1_callback(self, msg):
        self.turtle1_pose = msg

    def explorer_callback(self, msg):
        self.explorer_pose = msg

    def execute_callback(self, goal_handle):
        self.get_logger().info('Goal accepted, starting periodic feedback...')
        feedback_msg = TurtleInfo.Feedback()

        while rclpy.ok():
            if self.turtle1_pose is None or self.explorer_pose is None:
                self.get_logger().info('Waiting for turtle poses...')
                time.sleep(1.0)
                continue

            # Compute distance
            dx = self.turtle1_pose.x - self.explorer_pose.x
            dy = self.turtle1_pose.y - self.explorer_pose.y
            distance = math.sqrt(dx**2 + dy**2)

            # Fill feedback with all E3 info
            feedback_msg.distance = distance
            feedback_msg.turtle1_x = self.turtle1_pose.x
            feedback_msg.turtle1_y = self.turtle1_pose.y
            feedback_msg.explorer_x = self.explorer_pose.x
            feedback_msg.explorer_y = self.explorer_pose.y
            feedback_msg.turtle1_theta = self.turtle1_pose.theta
            feedback_msg.explorer_theta = self.explorer_pose.theta
            feedback_msg.turtle1_linear_vel = self.turtle1_pose.linear_velocity
            feedback_msg.turtle1_angular_vel = self.turtle1_pose.angular_velocity
            feedback_msg.explorer_linear_vel = self.explorer_pose.linear_velocity
            feedback_msg.explorer_angular_vel = self.explorer_pose.angular_velocity

            goal_handle.publish_feedback(feedback_msg)
            
            self.get_logger().info(
                f'Distance: {distance:.2f} | Explorer vel: {self.explorer_pose.linear_velocity:.2f}'
            )

            # Finish when explorer reaches turtle1 AND stops (velocity near zero)
            explorer_stopped = (abs(self.explorer_pose.linear_velocity) < 0.01 and 
                               abs(self.explorer_pose.angular_velocity) < 0.01)
            
            if distance < 0.5 and explorer_stopped:
                self.get_logger().info('Explorer reached turtle1 and stopped! Action complete.')
                result = TurtleInfo.Result()
                result.distance = distance
                result.turtle1_x = self.turtle1_pose.x
                result.turtle1_y = self.turtle1_pose.y
                result.explorer_x = self.explorer_pose.x
                result.explorer_y = self.explorer_pose.y
                result.turtle1_theta = self.turtle1_pose.theta
                result.explorer_theta = self.explorer_pose.theta
                result.turtle1_linear_vel = self.turtle1_pose.linear_velocity
                result.turtle1_angular_vel = self.turtle1_pose.angular_velocity
                result.explorer_linear_vel = self.explorer_pose.linear_velocity
                result.explorer_angular_vel = self.explorer_pose.angular_velocity
                goal_handle.succeed()
                return result

            time.sleep(1.0)  # Periodic feedback every 1 second

def main(args=None):
    rclpy.init(args=args)
    node = TurtleInfoActionServer()
    executor = MultiThreadedExecutor()
    executor.add_node(node)
    try:
        executor.spin()
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
