# Quickstart Guide for Module 1: The Robotic Nervous System (ROS 2)

This quickstart guide provides an expedited path to get a basic ROS 2 publisher-subscriber system running, as covered in Module 1.

## Prerequisites

1.  **Operating System**: Ubuntu 22.04 LTS (Jammy Jellyfish) recommended.
2.  **ROS 2 Distribution**: Humble Hawksbill installed according to the official ROS 2 documentation.
    *   Ensure your ROS 2 environment is sourced: `source /opt/ros/humble/setup.bash`
3.  **Python 3**: Python 3.x is installed (usually default on Ubuntu).
4.  **Colcon**: ROS 2 build tool installed.

## 1. Create a ROS 2 Workspace

A ROS 2 workspace is a directory where you can develop and build your ROS 2 packages.

```bash
mkdir -p ~/ros2_ws/src
cd ~/ros2_ws
colcon build
```

## 2. Create a Simple Python ROS 2 Package

Navigate into the `src` directory of your workspace and create a new Python package:

```bash
cd ~/ros2_ws/src
ros2 pkg create --build-type ament_python my_ros2_package --dependencies rclpy std_msgs
```

## 3. Implement a Publisher Node

Inside `~/ros2_ws/src/my_ros2_package/my_ros2_package/`, create a file named `publisher_node.py` with the following content:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalPublisher(Node):
    def __init__(self):
        super().__init__('minimal_publisher')
        self.publisher_ = self.create_publisher(String, 'topic', 10)
        timer_period = 0.5  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.i = 0

    def timer_callback(self):
        msg = String()
        msg.data = 'Hello World: %d' % self.i
        self.publisher_.publish(msg)
        self.get_logger().info('Publishing: "%s"' % msg.data)
        self.i += 1

def main(args=None):
    rclpy.init(args=args)
    minimal_publisher = MinimalPublisher()
    rclpy.spin(minimal_publisher)
    minimal_publisher.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## 4. Implement a Subscriber Node

Inside `~/ros2_ws/src/my_ros2_package/my_ros2_package/`, create a file named `subscriber_node.py` with the following content:

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class MinimalSubscriber(Node):
    def __init__(self):
        super().__init__('minimal_subscriber')
        self.subscription = self.create_subscription(
            String,
            'topic',
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        self.get_logger().info('I heard: "%s"' % msg.data)

def main(args=None):
    rclpy.init(args=args)
    minimal_subscriber = MinimalSubscriber()
    rclpy.spin(minimal_subscriber)
    minimal_subscriber.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## 5. Update `setup.py`

Edit `~/ros2_ws/src/my_ros2_package/setup.py` to include the executable nodes:

```python
from setuptools import setup
import os
from glob import glob

package_name = 'my_ros2_package'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    data_files=[
        ('share/' + package_name, ['package.xml']),
        (os.path.join('share', package_name, 'launch'), glob('launch/*.py')),
    ],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='your_name',
    maintainer_email='your_email@example.com',
    description='A minimal ROS 2 package',
    license='Apache License 2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'publisher = my_ros2_package.publisher_node:main',
            'subscriber = my_ros2_package.subscriber_node:main',
        ],
    },
)
```

## 6. Build the Package

From the root of your workspace (`~/ros2_ws`):

```bash
colcon build --packages-select my_ros2_package
```

## 7. Run the Nodes

First, source your workspace to make the new executables available:

```bash
source install/setup.bash
```

Now, open two separate terminals.

**Terminal 1 (Publisher):**

```bash
ros2 run my_ros2_package publisher
```

**Terminal 2 (Subscriber):**

```bash
ros2 run my_ros2_package subscriber
```

You should see messages being published by the publisher and received by the subscriber.
