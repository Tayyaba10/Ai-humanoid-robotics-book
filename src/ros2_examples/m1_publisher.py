import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPublisher(Node):
    """
    A minimal publisher node that publishes a string message to a topic every 0.5 seconds.
    """
    def __init__(self):
        # Initialize the Node with the name 'minimal_publisher'
        super().__init__('minimal_publisher')
        # Create a publisher on the 'topic' topic with a queue size of 10
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        # Create a timer that calls the timer_callback function every 0.5 seconds
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        # Initialize a counter
        self.i = 0

    def timer_callback(self):
        """
        Callback function for the timer. This function is called every 0.5 seconds.
        It creates a string message, publishes it, and logs it to the console.
        """
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        # Publish the message
        self.publisher_.publish(msg)
        # Log the message to the console
        self.get_logger().info('Publishing: "%s"' % msg.data)
        # Increment the counter
        self.i += 1

def main(args=None):
    """
    Main function to initialize and run the ROS 2 node.
    """
    # Initialize the rclpy library
    rclpy.init(args=args)
    # Create an instance of the MinimalPublisher node
    minimal_publisher = MinimalPublisher()
    # Spin the node so the callbacks are called
    rclpy.spin(minimal_publisher)
    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
