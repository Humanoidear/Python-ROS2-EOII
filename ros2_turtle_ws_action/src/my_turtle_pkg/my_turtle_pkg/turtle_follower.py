#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
import math

class TurtleFollower(Node):
    def __init__(self):
        super().__init__('turtle_follower')

        # Posicion de turtle1 (la tortuga objetivo)
        self.target_pose = None
        self.create_subscription(Pose, '/turtle1/pose', self.target_callback, 10)

        # Posicion de explorer (la tortuga que sigue)
        self.explorer_pose = None
        self.create_subscription(Pose, '/explorer/pose', self.explorer_callback, 10)

        # Publicador para mover a explorer
        self.cmd_pub = self.create_publisher(Twist, '/explorer/cmd_vel', 10)

        # Bucle de control cada 0.1 segundos
        self.create_timer(0.1, self.control_loop)

        # Ganancias del controlador
        self.k_linear = 1.0
        self.k_angular = 4.0
        self.max_linear = 2.0
        self.max_angular = 4.0
        self.stop_distance = 0.1

    def target_callback(self, msg):
        # Guarda la posicion de turtle1
        self.target_pose = msg

    def explorer_callback(self, msg):
        # Guarda la posicion de explorer
        self.explorer_pose = msg

    def control_loop(self):
        # Si no hay datos, no hacer nada
        if self.target_pose is None or self.explorer_pose is None:
            return

        # Calcular distancia entre las tortugas
        dx = self.target_pose.x - self.explorer_pose.x
        dy = self.target_pose.y - self.explorer_pose.y
        distance = math.sqrt(dx**2 + dy**2)

        # Calcular angulo hacia turtle1
        angle_to_target = math.atan2(dy, dx)
        angle_error = (angle_to_target - self.explorer_pose.theta + math.pi) % (2 * math.pi) - math.pi

        twist = Twist()

        # Si esta cerca, detenerse
        if distance < self.stop_distance:
            twist.linear.x = 0.0
            twist.angular.z = 0.0
        else:
            # Moverse hacia turtle1
            twist.linear.x = min(self.k_linear * distance, self.max_linear)
            twist.angular.z = max(min(self.k_angular * angle_error, self.max_angular), -self.max_angular)

        # Publicar velocidad
        self.cmd_pub.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = TurtleFollower()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
