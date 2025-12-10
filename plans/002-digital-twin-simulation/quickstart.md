# Quickstart Guide for Module 2: The Digital Twin (Gazebo & Unity)

This quickstart guide provides an expedited path to get a basic Gazebo simulation running with a humanoid robot, and to visualize it in Unity, as covered in Module 2.

## Prerequisites

1.  **Operating System**: Ubuntu 22.04 LTS (Jammy Jellyfish) recommended for ROS 2 and Gazebo. Unity can run on Windows, macOS, or Linux.
2.  **ROS 2 Distribution**: Humble Hawksbill installed.
    *   Ensure your ROS 2 environment is sourced: `source /opt/ros/humble/setup.bash`
3.  **Gazebo**: Install Gazebo Garden (or Fortress if preferred) compatible with ROS 2 Humble.
4.  **Unity**: Install Unity Hub and a Unity Editor version (e.g., 2022.3 LTS) compatible with Unity Robotics Hub packages.
5.  **ROS-Gazebo Bridge**: Install `ros_gz_bridge`.
    ```bash
    sudo apt install ros-humble-ros-gz
    ```
6.  **Unity Robotics Hub**: Set up a Unity project with the `ROS-TCP-Connector` and `Unity-Robotics-Hub` assets.

## 1. Launch a Basic Gazebo World with a Humanoid Robot

Create a simple Gazebo world file (e.g., `my_robot_world.world`) and a launch file to spawn a humanoid robot model (e.g., `simple_humanoid.urdf` from Module 1).

A minimal launch command might look like:

```bash
ros2 launch ros_gz_sim_demos gz_sim_imu.launch.py # Example, assuming you have a launch file that loads a robot
```
Or, more generically:
```bash
ros2 launch gazebo_ros_pkgs gazebo_ros2_control_demo.launch.py # If using gazebo_ros2_control
# You would have a custom launch file that loads your world and robot model
```
Assuming you have a `my_robot_world.world` and `my_humanoid.urdf` (or similar SDF):
```bash
# Example: Using a custom launch file to load your world and model
# For a full example, refer to the detailed chapter content.
# This is a placeholder for your specific launch command.
ros2 launch my_robot_pkg display_my_robot.launch.py world:=my_robot_world.world robot_description:=my_humanoid.urdf
```
The Gazebo GUI should appear with your humanoid robot in the simulated world.

## 2. Verify ROS 2 Communication from Gazebo

While Gazebo is running, open a new terminal and source your ROS 2 environment. Verify that sensor data (e.g., IMU, LiDAR if configured) is being published:

```bash
ros2 topic list
ros2 topic echo /imu # or /scan, /camera/depth/image_raw etc.
```

## 3. Set Up Unity Visualization

1.  **Open your Unity Project**.
2.  **Ensure `ROS-TCP-Connector` is running** within Unity, usually by adding the `ROSConnection` prefab to your scene.
3.  **Configure your robot model in Unity** to receive joint states and TF transformations from ROS 2. This typically involves adding scripts from `Unity-Robotics-Hub` to control the robot's joints based on received ROS 2 messages.
4.  **Run the Unity scene**.

## 4. Connect Gazebo and Unity

1.  Start your Gazebo simulation as in step 1.
2.  Run any necessary ROS 2 nodes to publish robot state from Gazebo (e.g., `robot_state_publisher` for URDF/TF).
3.  Launch your Unity scene.
4.  Observe the robot in Unity mirroring the movements and state of the robot in Gazebo.

This quickstart provides a high-level overview. The detailed chapter will provide explicit file examples and commands.
