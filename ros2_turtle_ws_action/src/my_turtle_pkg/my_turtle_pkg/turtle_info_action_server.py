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
        
        # Grupo de callbacks para ejecucion concurrente
        self.callback_group = ReentrantCallbackGroup()
        
        # Crear el servidor de accion
        self._action_server = ActionServer(
            self,
            TurtleInfo,
            'turtle_info_action',
            self.execute_callback,
            callback_group=self.callback_group
        )

        # Variables para guardar posiciones
        self.turtle1_pose = None
        self.explorer_pose = None

        # Suscripcion a la posicion de turtle1
        self.create_subscription(
            Pose, '/turtle1/pose', self.turtle1_callback, 10,
            callback_group=self.callback_group
        )
        # Suscripcion a la posicion de explorer
        self.create_subscription(
            Pose, '/explorer/pose', self.explorer_callback, 10,
            callback_group=self.callback_group
        )

    def turtle1_callback(self, msg):
        # Guarda la posicion de turtle1
        self.turtle1_pose = msg

    def explorer_callback(self, msg):
        # Guarda la posicion de explorer
        self.explorer_pose = msg

    def execute_callback(self, goal_handle):
        # Se acepto el goal, empieza el feedback
        self.get_logger().info('Goal aceptado, enviando feedback periodico...')
        feedback_msg = TurtleInfo.Feedback()

        while rclpy.ok():
            # Esperar a tener datos de ambas tortugas
            if self.turtle1_pose is None or self.explorer_pose is None:
                self.get_logger().info('Esperando posiciones de tortugas...')
                time.sleep(1.0)
                continue

            # Calcular distancia entre tortugas
            dx = self.turtle1_pose.x - self.explorer_pose.x
            dy = self.turtle1_pose.y - self.explorer_pose.y
            distance = math.sqrt(dx**2 + dy**2)

            # Llenar mensaje de feedback con toda la info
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

            # Publicar feedback
            goal_handle.publish_feedback(feedback_msg)
            
            # Mostrar info en consola
            self.get_logger().info(
                f'Distancia: {distance:.2f} | Velocidad explorer: {self.explorer_pose.linear_velocity:.2f}'
            )

            # Verificar si explorer llego a turtle1 y se detuvo
            explorer_stopped = (abs(self.explorer_pose.linear_velocity) < 0.01 and 
                               abs(self.explorer_pose.angular_velocity) < 0.01)
            
            # Si esta cerca y detenido, terminar accion
            if distance < 0.5 and explorer_stopped:
                self.get_logger().info('Explorer llego a turtle1 y se detuvo. Accion completada.')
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

            # Esperar 1 segundo antes del siguiente feedback
            time.sleep(1.0)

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
