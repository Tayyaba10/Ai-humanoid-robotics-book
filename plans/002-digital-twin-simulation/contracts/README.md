# API Contracts for Module 2: The Digital Twin (Gazebo & Unity)

This directory would typically contain formal API contracts (e.g., OpenAPI schemas, GraphQL schemas) if this feature involved developing external-facing APIs.

For Module 2, the "contracts" are primarily defined by the communication interfaces between ROS 2, Gazebo, and Unity. These include:

1.  **ROS 2 Message Types**: Standard and custom ROS 2 message types used for publishing sensor data (e.g., `sensor_msgs/LaserScan`, `sensor_msgs/Image`, `sensor_msgs/Imu`, `nav_msgs/Odometry`), robot joint states (`sensor_msgs/JointState`), and commands (e.g., `geometry_msgs/Twist`).
2.  **ROS 2 Service Definitions**: For request/response interactions (e.g., spawning models in Gazebo).
3.  **ROS 2 Action Specifications**: For long-running tasks (e.g., navigation goals).
4.  **Gazebo SDF/URDF Structure**: The XML schema and elements defining models and their properties within Gazebo.
5.  **ROS-Unity Bridge Message Formats**: The specific message formats and protocols used by the `ROS-TCP-Connector` and `Unity-Robotics-Hub` to transfer data between ROS 2 and Unity.

Therefore, no formal API contract files (like OpenAPI schemas) are generated here, as the focus is on teaching the integration of existing robotics middleware and simulation platforms rather than designing new external APIs. The "contracts" are inherent in the chosen frameworks' communication protocols.