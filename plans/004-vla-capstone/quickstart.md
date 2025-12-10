# Quickstart Guide for Module 4: Vision-Language-Action (VLA) Capstone

This quickstart guide provides an expedited path to getting started with a basic Voice-to-Action pipeline, demonstrating the core VLA concepts.

## Prerequisites

1.  **Operating System**: Ubuntu 22.04 LTS recommended.
2.  **ROS 2 Distribution**: Humble Hawksbill installed.
    *   Ensure your ROS 2 environment is sourced: `source /opt/ros/humble/setup.bash`
3.  **Python 3**: Python 3.x is installed.
4.  **OpenAI API Key**: Obtained from OpenAI and set as an environment variable (`OPENAI_API_KEY`).
    ```bash
    export OPENAI_API_KEY="your_openai_api_key_here"
    ```
5.  **Microphone**: Configured and working on your system.
6.  **Simulation Environment**: Gazebo/Unity or Isaac Sim set up (from previous modules).
7.  **ROS 2 Packages**: Basic perception, navigation, and manipulation stacks installed/available (from previous modules or standard ROS 2).

## 1. Set Up OpenAI Whisper Integration Node

Create a ROS 2 Python package (e.g., `vla_voice_node`) that integrates with the OpenAI Whisper API.

Example `whisper_node.py` (simplified conceptual):

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
import openai
import os
import sounddevice as sd
import numpy as np
import wavio # for saving audio to WAV

class WhisperNode(Node):
    def __init__(self):
        super().__init__('whisper_node')
        self.publisher_ = self.create_publisher(String, '/voice_transcript', 10)
        self.openai_api_key = os.getenv("OPENAI_API_KEY")
        if not self.openai_api_key:
            self.get_logger().error("OPENAI_API_KEY environment variable not set.")
            return

        openai.api_key = self.openai_api_key
        self.is_recording = False
        self.audio_data = []

        # Start listening in a non-blocking way
        self.get_logger().info("Listening for voice commands...")
        # This part would typically be more sophisticated, e.g., trigger on voice activity
        # For quickstart, let's just simulate listening and processing
        # This needs actual audio capture logic, which is complex for a quickstart
        self.create_timer(5.0, self.simulate_voice_command) # Simulate a command every 5 seconds

    def simulate_voice_command(self):
        # In a real scenario, this would capture live audio.
        # Here, we simulate a transcribed command for demonstration.
        simulated_text = "robot pick up the red cube"
        msg = String()
        msg.data = simulated_text
        self.publisher_.publish(msg)
        self.get_logger().info(f'Simulated publishing: "{simulated_text}"')

    # Real audio recording and Whisper API call would go here
    def process_audio_and_transcribe(self, audio_chunk):
        # This is a conceptual placeholder
        # save audio_chunk to a temporary WAV file
        # call openai.Audio.transcribe()
        # publish result
        pass

def main(args=None):
    rclpy.init(args=args)
    whisper_node = WhisperNode()
    rclpy.spin(whisper_node)
    whisper_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## 2. Implement a Basic Cognitive Planner Node

Create a ROS 2 Python package (e.g., `vla_planner_node`) that subscribes to `/voice_transcript` and publishes action goals.

Example `planner_node.py` (simplified conceptual):

```python
import rclpy
from rclpy.node import Node
from std_msgs.msg import String
# Assuming action message types from previous modules
# from my_robot_actions.action import NavigateToPose, PickObject, PlaceObject

class CognitivePlannerNode(Node):
    def __init__(self):
        super().__init__('cognitive_planner_node')
        self.subscription = self.create_subscription(
            String,
            '/voice_transcript',
            self.transcript_callback,
            10)
        # Publishers for action goals (conceptual)
        # self.nav_action_client = ActionClient(self, NavigateToPose, '/navigate_to_pose')
        # self.pick_action_client = ActionClient(self, PickObject, '/pick_object')
        # self.place_action_client = ActionClient(self, PlaceObject, '/place_object')
        self.get_logger().info('Cognitive Planner listening for transcripts...')

    def transcript_callback(self, msg):
        transcript = msg.data.lower()
        self.get_logger().info(f'Received transcript: "{transcript}"')

        action_plan = []
        if "pick up" in transcript and "red cube" in transcript:
            self.get_logger().info("Intent: Pick up red cube")
            action_plan.append({"step": 1, "action_type": "navigate", "parameters": {"target_object": "red cube"}})
            action_plan.append({"step": 2, "action_type": "pick", "parameters": {"object": "red cube"}})
        elif "go to" in transcript and "kitchen" in transcript:
            self.get_logger().info("Intent: Go to kitchen")
            action_plan.append({"step": 1, "action_type": "navigate", "parameters": {"target_location": "kitchen"}})
        else:
            self.get_logger().warn("Command not understood.")

        if action_plan:
            self.get_logger().info(f"Generated Action Plan: {action_plan}")
            # In a real scenario, this would dispatch actual action goals
            # self.nav_action_client.send_goal(NavigateToPose.Goal(target_location=action_plan[0]['parameters']['target_location']))
            # etc.

def main(args=None):
    rclpy.init(args=args)
    planner_node = CognitivePlannerNode()
    rclpy.spin(planner_node)
    planner_node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
```

## 3. Launch and Test (Conceptual)

1.  **Launch your Simulation Environment**: Start Gazebo/Unity or Isaac Sim with your humanoid robot.
2.  **Run ROS 2 Nodes**:
    *   In one terminal: `ros2 run vla_voice_node whisper_node`
    *   In another terminal: `ros2 run vla_planner_node planner_node`
3.  **Monitor**: Use `ros2 topic echo /voice_transcript` and monitor the planner's output.
4.  **Interact**: Speak commands (or use the simulated commands in the quickstart code).

This quickstart provides a high-level overview with conceptual code. The detailed chapter will provide explicit setup instructions, complete code examples, and commands for a fully integrated system.
