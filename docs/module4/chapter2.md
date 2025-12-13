---
sidebar_position: 2
---

# Chapter 2: Capstone: Running the Full VLA Pipeline

This is it. The final chapter where we bring everything together. We will launch our full Vision-Language-Action pipeline, connecting a voice command to a physical action in our simulated robot.

## The Scenario

Our goal is to give a simple, high-level command and have the robot act on it.
- **The Robot**: The Carter robot in the Isaac Sim warehouse.
- **The Command**: We will simulate the voice command "robot, go to the red barrel."
- **The Expected Action**: The robot should begin moving forward.

This seemingly simple task requires our entire pipeline: speech recognition, planning, and robot control.

## System Architecture

Here is the complete data flow for our capstone project:

![VLA Pipeline Diagram](./img/module4/vla_pipeline.png)

1.  The **Whisper Node** translates speech to text and publishes it to `/voice_transcript`.
2.  The **Planner Node** subscribes to `/voice_transcript`, understands the intent, and publishes a simplified command (e.g., "move_forward") to a `/robot_plan` topic.
3.  The **Robot Commander** node subscribes to `/robot_plan` and translates the plan into a low-level `Twist` message for the robot's motors, publishing it to `/cmd_vel`.
4.  **Isaac Sim** receives the `/cmd_vel` message via the ROS 2 Bridge and moves the Carter robot.

This separation of concerns—planning from commanding—is a robust pattern used in real robotic systems.

## Step 1: Create the Robot Commander Node

We need a new node that translates the planner's high-level goal into low-level motor commands.

Create a file named `robot_commander.py` in the `src/ros2_examples/` directory.

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from geometry_msgs.msg import Twist

class RobotCommander(Node):
    """
Translates high-level plans from the planner into low-level
Twist commands for the robot's controller.
"""
    def __init__(self):
        super().__init__('robot_commander')
        # Subscribes to the planner's output
        self.subscription = self.create_subscription(
            String,
            '/robot_plan',
            self.plan_callback,
            10)
        # Publishes motor commands
        self.publisher_ = self.create_publisher(Twist, '/cmd_vel', 10)
        self.get_logger().info('Robot Commander is ready.')

    def plan_callback(self, msg):
        plan_step = msg.data
        self.get_logger().info(f'Executing plan: "{plan_step}"')
        twist_msg = Twist()

        if plan_step == "move_forward":
            twist_msg.linear.x = 0.5  # Move forward at 0.5 m/s
        else:
            twist_msg.linear.x = 0.0  # Stop

        self.publisher_.publish(twist_msg)
```

We also need to slightly modify our `planner_node.py` to publish to this new `/robot_plan` topic instead of just logging to the console.

**Updated `planner_node.py`:**
```python
# ... (imports and __init__ with a new publisher)
class CognitivePlannerNode(Node):
    def __init__(self):
        super().__init__('cognitive_planner_node')
        self.subscription = self.create_subscription(String, '/voice_transcript', self.transcript_callback, 10)
        self.plan_publisher = self.create_publisher(String, '/robot_plan', 10) # New publisher
        self.get_logger().info('Cognitive Planner listening...')

    def transcript_callback(self, msg):
        transcript = msg.data.lower()
        plan_msg = String()

        if "go to" in transcript: # Simplified logic
            self.get_logger().info("Intent: Move. Executing plan.")
            plan_msg.data = "move_forward"
            self.plan_publisher.publish(plan_msg)
        else:
            self.get_logger().warn("Command not understood.")
# ... (rest of the file is the same)
```

## Step 2: Create the Master Launch File

A master launch file will start all our Python nodes at once.

Create a file named `vla_capstone.launch.py` in `src/ros2_examples/`.

```python
from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    """Launches all nodes for the VLA capstone project."""
    return LaunchDescription([
        Node(
            package='your_package_name', # Replace with your package name
            executable='whisper_node.py',
            name='whisper_node'
        ),
        Node(
            package='your_package_name', # Replace with your package name
            executable='planner_node.py',
            name='planner_node'
        ),
        Node(
            package='your_package_name', # Replace with your package name
            executable='robot_commander.py',
            name='robot_commander'
        ),
    ])
```
*Note: For this to work properly, you would need to set up these scripts as entry points in your ROS 2 package's `setup.py` file.*

## Step 3: Run the Full System

1.  **Prepare Isaac Sim**: Launch Isaac Sim, open the `carter_warehouse_navigation.usd` scene, and **enable the ROS 2 Bridge**.
2.  **Prepare your Terminals**:
    - In one terminal, set your `OPENAI_API_KEY` environment variable.
    - Source your ROS 2 installation in all terminals.
3.  **Launch the VLA nodes**: Run the master launch file (you may need to run the nodes in separate terminals if you haven't created a full package).
    - Terminal 1: `python src/ros2_examples/whisper_node.py`
    - Terminal 2: `python src/ros2_examples/planner_node.py`
    - Terminal 3: `python src/ros2_examples/robot_commander.py`

## Step 4: Observe the Result

After a few seconds, you will see a chain reaction:
1.  The **Whisper Node** terminal will log that it's publishing a simulated command.
2.  The **Planner Node** terminal will log that it heard the command and is publishing a plan.
3.  The **Robot Commander** terminal will log that it's executing the plan.
4.  In the **Isaac Sim** window, the Carter robot will begin to move forward!

## Congratulations and Next Steps

You have successfully built and run a complete robotics AI pipeline. You've integrated speech recognition, planning, and control in a high-fidelity simulation environment. This is a huge achievement and the foundation for countless robotics applications.

From here, the possibilities are endless:
- **Use a Real Microphone**: Replace the simulated command in `whisper_node.py` with actual audio capture.
- **Smarter Planning**: Replace the rule-based planner with a call to a true Large Language Model (like GPT-4) to handle more complex commands.
- **Integrate Vision**: Have the planner request information from a perception node to find objects before acting on them.
- **Sim-to-Real**: Take the code you've written and, with minimal changes, deploy it on a physical robot that uses ROS 2.

This is the cutting edge of robotics. Go forth and build amazing things.