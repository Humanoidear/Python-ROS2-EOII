import rclpy
from rclpy.node import Node
from turtlesim.srv import Spawn

class TurtleSpawn(Node):
    def __init__(self):
        super().__init__('turtle_spawn')

        # Declare parameters for initial position
        self.declare_parameter('x', 2.0)
        self.declare_parameter('y', 2.0)

        # Spawn the turtle
        self.spawn_turtle()

    def spawn_turtle(self):
        # Create client for the /spawn service
        client = self.create_client(Spawn, 'spawn')

        # Wait for service to become available
        while not client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('Waiting for /spawn service...')

        # Retrieve parameters
        x = self.get_parameter('x').value
        y = self.get_parameter('y').value

        # Clamp coordinates to TurtleSim limits (0 < x,y < 11)
        x = max(0.0, min(11.0, x))
        y = max(0.0, min(11.0, y))

        # Prepare request
        request = Spawn.Request()
        request.x = x
        request.y = y
        request.name = 'explorer'

        # Call service asynchronously and wait for response
        future = client.call_async(request)
        rclpy.spin_until_future_complete(self, future)

        if future.result() is not None:
            self.get_logger().info(f"Turtle 'explorer' created at ({x}, {y})")
        else:
            self.get_logger().error('Failed to call /spawn service')

def main(args=None):
    rclpy.init(args=args)
    node = TurtleSpawn()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
