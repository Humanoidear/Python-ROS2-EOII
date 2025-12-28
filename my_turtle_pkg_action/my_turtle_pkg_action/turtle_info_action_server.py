import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer
from my_turtle_pkg_action.action import TurtleInfo
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist
import math

class TurtleInfoActionServer(Node):
    def __init__(self):
        super().__init__('turtle_info_action_server')
        self._action_server = ActionServer(
            self,
            TurtleInfo,
            'turtle_info_action',
            self.execute_callback
        )

        self.turtle1_pose = None
        self.explorer_pose = None

        self.create_subscription(Pose, '/turtle1/pose', self.turtle1_callback, 10)
        self.create_subscription(Pose, '/explorer/pose', self.explorer_callback, 10)

    def turtle1_callback(self, msg):
        self.turtle1_pose = msg

    def explorer_callback(self, msg):
        self.explorer_pose = msg

    def execute_callback(self, goal_handle):
        feedback_msg = TurtleInfo.Feedback()

        rate = self.create_rate(10)
        while rclpy.ok():
            if self.turtle1_pose is None or self.explorer_pose is None:
                rate.sleep()
                continue

            # Compute distance
            dx = self.turtle1_pose.x - self.explorer_pose.x
            dy = self.turtle1_pose.y - self.explorer_pose.y
            distance = math.sqrt(dx**2 + dy**2)

            # Fill feedback
            feedback_msg.distance = distance
            feedback_msg.turtle1_x = self.turtle1_pose.x
            feedback_msg.turtle1_y = self.turtle1_pose.y
            feedback_msg.explorer_x = self.explorer_pose.x
            feedback_msg.explorer_y = self.explorer_pose.y
            feedback_msg.turtle1_theta = self.turtle1_pose.theta
            feedback_msg.explorer_theta = self.explorer_pose.theta
            feedback_msg.turtle1_linear_vel = self.turtle1_pose.linear_velocity
            feedback_msg.turtle1_angular_vel = self.turtle1_pose.angular_velocity
            feedback_msg.explorer_linear_vel = 0.0  # Fill if you compute it
            feedback_msg.explorer_angular_vel = 0.0

            goal_handle.publish_feedback(feedback_msg)

            # Finish when explorer reaches turtle1
            if distance < 0.1:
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
                result.explorer_linear_vel = 0.0
                result.explorer_angular_vel = 0.0
                goal_handle.succeed()
                return result

            rate.sleep()

def main(args=None):
    rclpy.init(args=args)
    node = TurtleInfoActionServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
