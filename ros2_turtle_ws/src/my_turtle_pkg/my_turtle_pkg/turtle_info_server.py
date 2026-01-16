# Servidor de informacion de tortugas
import rclpy
from rclpy.node import Node
from turtlesim.msg import Pose
from example_interfaces.srv import Trigger
import math

class TurtleInfoServer(Node):
    def __init__(self):
        super().__init__('turtle_info_server')
        # Suscripcion a la posicion de turtle1
        self.sub_turtle1 = self.create_subscription(Pose, 'turtle1/pose', self.turtle1_callback, 10)
        # Suscripcion a la posicion de explorer
        self.sub_explorer = self.create_subscription(Pose, 'explorer/pose', self.explorer_callback, 10)
        # Variables para guardar posiciones
        self.pose_turtle1 = None
        self.pose_explorer = None
        # Crear el servicio
        self.srv = self.create_service(Trigger, 'turtle_info', self.handle_info)

    def turtle1_callback(self, msg):
        # Guarda la posicion de turtle1
        self.pose_turtle1 = msg

    def explorer_callback(self, msg):
        # Guarda la posicion de explorer
        self.pose_explorer = msg

    def handle_info(self, request, response):
        # Si no hay datos, retornar error
        if self.pose_turtle1 is None or self.pose_explorer is None:
            response.success = False
            response.message = "No hay datos disponibles"
            return response
        # Calcular distancia entre tortugas
        dx = self.pose_turtle1.x - self.pose_explorer.x
        dy = self.pose_turtle1.y - self.pose_explorer.y
        distance = math.sqrt(dx**2 + dy**2)
        # Preparar respuesta con toda la info
        response.success = True
        response.message = (
            f"Turtle1 -> x: {self.pose_turtle1.x:.2f}, y: {self.pose_turtle1.y:.2f}, theta: {self.pose_turtle1.theta:.2f}\n"
            f"Explorer -> x: {self.pose_explorer.x:.2f}, y: {self.pose_explorer.y:.2f}, theta: {self.pose_explorer.theta:.2f}\n"
            f"Distancia Euclidiana: {distance:.2f}\n"
            f"Velocidades -> Linear: {self.pose_explorer.linear_velocity:.2f}, Angular: {self.pose_explorer.angular_velocity:.2f}"
        )
        return response

def main(args=None):
    rclpy.init(args=args)
    node = TurtleInfoServer()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
