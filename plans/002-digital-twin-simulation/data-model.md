# Data Model / Key Entities for Module 2: The Digital Twin (Gazebo & Unity)

This section defines the core concepts and components essential for understanding and building a digital twin environment using Gazebo and Unity. These entities describe the simulated world, robots, and the data exchanged within the system.

## 1. Gazebo World

-   **Definition**: A self-contained virtual environment for simulation, defined in an `.world` file. It encompasses all static and dynamic elements within the simulation.
-   **Properties**:
    *   **Models**: Robots, objects (e.g., furniture, obstacles).
    *   **Lighting**: Environmental lighting conditions.
    *   **Physics Properties**: Gravity, friction, contact parameters.
    *   **Plugins**: Extend Gazebo's functionality (e.g., for ROS 2 integration, custom sensors).
-   **Relationship**: The foundational environment where robot models operate and interact.

## 2. SDF/URDF Model

-   **Definition**: XML-based file formats used to describe robot and environment models.
    *   **URDF (Unified Robot Description Format)**: Primarily used in ROS to describe the kinematic and dynamic properties of a robot.
    *   **SDF (Simulation Description Format)**: Gazebo's native format, offering more comprehensive descriptions for environments and objects, including dynamic properties and sensor definitions.
-   **Properties**:
    *   **Links**: Rigid bodies (e.g., robot limbs, chassis).
    *   **Joints**: Connections between links, defining degrees of freedom.
    *   **Visual Elements**: Graphical representation of links.
    *   **Collision Elements**: Simplified geometry for physics interactions.
    *   **Inertial Properties**: Mass, inertia, center of mass.
    *   **Plugins**: Can embed Gazebo plugins directly within the model definition.
-   **Relationship**: Defines the physical and visual characteristics of robots and objects within the Gazebo World.

## 3. Simulated Sensor

-   **Definition**: A software plugin attached to a model within Gazebo that emulates the behavior and data output of a real-world sensor (e.g., LiDAR, IMU, depth camera).
-   **Properties**:
    *   **Type**: LiDAR, IMU, Depth Camera, Camera, Contact Sensor, etc.
    *   **Parameters**: Field of view, range, noise characteristics, update rate.
    *   **Output**: Publishes data to ROS 2 topics, matching real sensor message types (e.g., `sensor_msgs/LaserScan`, `sensor_msgs/Image`, `sensor_msgs/Imu`).
-   **Relationship**: Mounted on SDF/URDF Models within a Gazebo World, providing sensory input to ROS 2 control systems.

## 4. Unity Visualization Environment

-   **Definition**: A Unity 3D scene configured to receive and render data from an external simulation (e.g., Gazebo via ROS 2), providing a high-fidelity graphical representation of the digital twin.
-   **Properties**:
    *   **3D Assets**: High-resolution models, textures, lighting for realistic scenes.
    *   **ROS-Unity Bridge**: Communication layer (e.g., ROS-TCP-Connector) to receive robot state and sensor data from ROS 2.
    *   **Rendering**: Advanced graphical effects, camera control for compelling visuals.
-   **Relationship**: Consumes robot state and sensor data from ROS 2 topics (bridged from Gazebo) to provide an enhanced visual experience.