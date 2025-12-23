#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import math

class TurtleFollower(Node):
    def __init__(self):
        super().__init__('turtle_follower')

        # Subscriber to the target turtle (turtle1)
        self.target_pose = None
        self.create_subscription(Pose, '/turtle1/pose', self.target_callback, 10)

        # Subscriber to the explorer turtle
        self.explorer_pose = None
        self.create_subscription(Pose, '/explorer/pose', self.explorer_callback, 10)

        # Publisher to control the explorer turtle
        self.cmd_pub = self.create_publisher(Twist, '/explorer/cmd_vel', 10)

        # Timer loop at 10 Hz
        self.create_timer(0.1, self.control_loop)

        # Controller gains and limits
        self.k_linear = 1.0
        self.k_angular = 4.0
        self.max_linear = 2.0
        self.max_angular = 4.0
        self.stop_distance = 0.1

    def target_callback(self, msg):
        self.target_pose = msg

    def explorer_callback(self, msg):
        self.explorer_pose = msg

    def control_loop(self):
        if self.target_pose is None or self.explorer_pose is None:
            return

        dx = self.target_pose.x - self.explorer_pose.x
        dy = self.target_pose.y - self.explorer_pose.y
        distance = math.sqrt(dx**2 + dy**2)

        angle_to_target = math.atan2(dy, dx)
        angle_error = (angle_to_target - self.explorer_pose.theta + math.pi) % (2 * math.pi) - math.pi

        twist = Twist()

        # Stop if close enough
        if distance < self.stop_distance:
            twist.linear.x = 0.0
            twist.angular.z = 0.0
        else:
            twist.linear.x = min(self.k_linear * distance, self.max_linear)
            twist.angular.z = max(min(self.k_angular * angle_error, self.max_angular), -self.max_angular)

        self.cmd_pub.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleFollower()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
