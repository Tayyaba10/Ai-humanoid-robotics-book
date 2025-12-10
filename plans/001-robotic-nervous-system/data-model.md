# Data Model / Key Entities for Module 1: The Robotic Nervous System (ROS 2)

This section defines the core concepts and components of the ROS 2 system that are central to this module. These are not data models in a traditional database or API sense, but rather the fundamental building blocks and information structures within a ROS 2 application.

## 1. ROS 2 Node

-   **Definition**: A single, modular process in the ROS 2 graph that performs a specific computation. Nodes are designed to be responsible for a single, well-defined purpose.
-   **Properties**:
    *   **Name**: Unique identifier within the ROS 2 graph.
    *   **Functionality**: Performs a specific task (e.g., reading sensor data, processing data, controlling actuators).
    *   **Communication**: Interacts with other nodes via topics, services, or actions.

## 2. ROS 2 Topic

-   **Definition**: A named bus over which nodes exchange data streams. It represents a stream of messages.
-   **Properties**:
    *   **Name**: Unique identifier for the data stream.
    *   **Message Type**: Defines the structure and data types of the messages being exchanged (e.g., `std_msgs/String`, `sensor_msgs/Image`).
    *   **Publisher**: One or more nodes that send messages to the topic.
    *   **Subscriber**: One or more nodes that receive messages from the topic.
-   **Relationship**: Nodes publish to and subscribe from topics.

## 3. URDF Model (Unified Robot Description Format)

-   **Definition**: An XML format file used to describe the physical structure (kinematics and dynamics) of a robot.
-   **Properties**:
    *   **Links**: Rigid bodies of the robot (e.g., base, arm segments, wheels).
    *   **Joints**: Connect links and define their relative motion (e.g., revolute, prismatic).
    *   **Visual Elements**: Define the visual appearance (geometry, color, texture).
    *   **Collision Elements**: Define the collision geometry for physics simulation.
    *   **Inertial Properties**: Define mass, center of mass, and inertia tensor for physics simulation.
-   **Relationship**: Describes the physical robot that ROS 2 nodes might control or interact with in simulation.

## 4. ROS 2 Package

-   **Definition**: A self-contained directory that groups together related ROS 2 code (nodes), configuration files, launch files, and URDF models. It is the fundamental unit for organizing ROS 2 software.
-   **Properties**:
    *   **Name**: Unique identifier for the package.
    *   **`package.xml`**: Manifest file describing the package (name, version, maintainer, dependencies).
    *   **`CMakeLists.txt`**: Build configuration file (for C++ packages) or `setup.py` (for Python packages).
    *   **Contents**: Source code, launch files, message/service/action definitions, configuration files, URDF models.
-   **Relationship**: Contains Nodes, potentially defines custom Message Types for Topics, and can include URDF Models.