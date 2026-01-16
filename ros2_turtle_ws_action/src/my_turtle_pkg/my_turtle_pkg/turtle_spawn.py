import rclpy
from rclpy.node import Node
from turtlesim.srv import Spawn

class TurtleSpawn(Node):
    def __init__(self):
        super().__init__('turtle_spawn')

        # Parametros para la posicion inicial
        self.declare_parameter('x', 2.0)
        self.declare_parameter('y', 2.0)

        # Crear la tortuga
        self.spawn_turtle()

    def spawn_turtle(self):
        # Cliente para el servicio /spawn
        client = self.create_client(Spawn, 'spawn')

        # Esperar a que el servicio este disponible
        while not client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Esperando servicio /spawn...')

        # Obtener parametros
        x = self.get_parameter('x').value
        y = self.get_parameter('y').value

        # Limitar coordenadas al rango de turtlesim (0 a 11)
        x = max(0.0, min(11.0, x))
        y = max(0.0, min(11.0, y))

        # Preparar peticion
        request = Spawn.Request()
        request.x = x
        request.y = y
        request.name = 'explorer'

        # Llamar al servicio y esperar respuesta
        future = client.call_async(request)
        rclpy.spin_until_future_complete(self, future)

        # Mostrar resultado
        if future.result() is not None:
            self.get_logger().info(f"Tortuga 'explorer' creada en ({x}, {y})")
        else:
            self.get_logger().error('Error al llamar servicio /spawn')

def main(args=None):
    rclpy.init(args=args)
    node = TurtleSpawn()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
