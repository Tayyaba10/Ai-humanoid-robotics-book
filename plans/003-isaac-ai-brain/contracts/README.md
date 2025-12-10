# API Contracts for Module 3: The AI-Robot Brain (NVIDIA Isaac)

This directory would typically contain formal API contracts (e.g., OpenAPI schemas, GraphQL schemas) if this feature involved developing external-facing APIs.

For Module 3, the "contracts" are primarily defined by the communication interfaces within the NVIDIA Isaac ecosystem and ROS 2:

1.  **ROS 2 Message Types**: Standard and custom ROS 2 message types used for publishing sensor data, robot states, commands, and perception/navigation outputs.
2.  **Isaac ROS API**: The specific interfaces, topics, and services exposed by Isaac ROS packages for VSLAM, Nav2, and other perception tasks.
3.  **Isaac Sim Python API**: The Python APIs for interacting with and controlling the Isaac Sim environment, robots, and sensors programmatically.
4.  **Isaac Gym API**: The Python APIs for defining reinforcement learning environments, observation spaces, action spaces, and reward functions within Isaac Gym.
5.  **Sim-to-Real Deployment Formats**: The formats and protocols used for exporting and deploying trained AI models to edge hardware (e.g., ONNX, TensorRT).

Therefore, no formal API contract files (like OpenAPI schemas) are generated here, as the focus is on teaching the integration of existing NVIDIA Isaac platforms and ROS 2 for AI-robotics development, rather than designing new external APIs. The "contracts" are inherent in the chosen frameworks' communication protocols and APIs.