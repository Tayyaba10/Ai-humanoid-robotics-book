import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalSubscriber(Node):
    """
    A minimal subscriber node that subscribes to a string message on a topic and logs it to the console.
    """
    def __init__(self):
        # Initialize the Node with the name 'minimal_subscriber'
        super().__init__('minimal_subscriber')
        # Create a subscription to the 'topic' topic with a queue size of 10
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        """
        Callback function for the subscription. This function is called whenever a message is received.
        It logs the received message to the console.
        """
        self.get_logger().info('I heard: "%s"' % msg.data)

def main(args=None):
    """
    Main function to initialize and run the ROS 2 node.
    """
    # Initialize the rclpy library
    rclpy.init(args=args)
    # Create an instance of the MinimalSubscriber node
    minimal_subscriber = MinimalSubscriber()
    # Spin the node so the callbacks are called
    rclpy.spin(minimal_subscriber)
    # Destroy the node explicitly
    # (optional - otherwise it will be done automatically
    # when the garbage collector destroys the node object)
    minimal_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
