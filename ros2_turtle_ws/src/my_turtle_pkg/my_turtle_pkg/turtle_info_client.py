# Cliente de informacion de tortugas
import rclpy
from rclpy.node import Node
from example_interfaces.srv import Trigger
import time

class TurtleInfoClient(Node):
    def __init__(self):
        super().__init__('turtle_info_client')
        # Crear cliente del servicio
        self.cli = self.create_client(Trigger, 'turtle_info')
        # Esperar a que el servicio este disponible
        while not self.cli.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Esperando el servicio turtle_info...')

    def query_info(self):
        # Hacer peticion al servicio
        from example_interfaces.srv import Trigger
        req = Trigger.Request()
        future = self.cli.call_async(req)
        return future

def main(args=None):
    rclpy.init(args=args)
    node = TurtleInfoClient()
    # Bucle para consultar info cada segundo
    while rclpy.ok():
        future = node.query_info()
        rclpy.spin_until_future_complete(node, future)
        # Mostrar resultado
        if future.result().success:
            print(future.result().message)
        else:
            print("Servicio no disponible")
        time.sleep(1)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
