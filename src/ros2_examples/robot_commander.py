import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist

class RobotCommander(Node):
    def __init__(self):
        super().__init__('robot_commander')
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = Twist()
        # Move forward
        msg.linear.x = 0.5
        msg.angular.z = 0.0

        # After a few seconds, make it turn
        if self.i % 10 == 0 and self.i != 0:
            self.get_logger().info('Turning...')
            msg.angular.z = 0.5 # Turn left
            msg.linear.x = 0.0

        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing cmd_vel: linear.x={msg.linear.x:.2f}, angular.z={msg.angular.z:.2f}')
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    robot_commander = RobotCommander()
    rclpy.spin(robot_commander)
    robot_commander.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()