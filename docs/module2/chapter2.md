---
sidebar_position: 2
---

# Chapter 2: Building and Spawning Your First Robot

In the last chapter, we learned about the concepts of simulation and robot descriptions. Now, it's time to put that theory into practice. Our goal is to create a simple robot using the Unified Robot Description Format (URDF) and then spawn it into our Gazebo world using a ROS 2 launch file.

## Step 1: Create a Basic URDF

Let's start with the simplest possible robot: a single, floating box. This will help us understand the core components of a URDF.

Create a file named `simple_box.urdf` in the `src/ros2_examples/` directory.

```xml
<?xml version="1.0"?>
<robot name="simple_box">

  <!-- Define the link -->
  <link name="base_link">
    <visual>
      <geometry>
        <box size="0.5 0.5 0.5" />
      </geometry>
      <material name="blue">
        <color rgba="0.0 0.0 0.8 1.0"/>
      </material>
    </visual>
    <collision>
      <geometry>
        <box size="0.5 0.5 0.5" />
      </geometry>
    </collision>
    <inertial>
        <mass value="1.0" />
        <inertia ixx="0.04" ixy="0.0" ixz="0.0" iyy="0.04" iyz="0.0" izz="0.04" />
    </inertial>
  </link>

</robot>
```

### URDF Breakdown:

- **`<robot name="...">`**: The root element of the file.
- **`<link name="...">`**: The fundamental building block of a robot. It's a rigid body.
- **`<visual>`**: Defines how the link looks.
    - **`<geometry>`**: The shape of the link (e.g., `<box>`, `<cylinder>`, `<sphere>`).
    - **`<material>`**: The color and texture of the link.
- **`<collision>`**: Defines the physical boundary of the link for the physics engine. It's often the same as the visual geometry, but can be simplified for performance.
- **`<inertial>`**: Defines the dynamic properties of the link, like its mass and inertia. This is crucial for realistic physics simulation.

## Step 2: Create the Launch File

A ROS 2 launch file automates the process of starting multiple nodes. We'll create one to start Gazebo and spawn our robot.

Create a file named `spawn_box.launch.py` in the `src/ros2_examples/` directory.

```python
import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    # This is a conceptual path. In a real package, you'd use
    # get_package_share_directory('your_package_name')
    # to find your assets.
    project_root = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))

    # Path to the Gazebo launch file
    gazebo_launch_file = os.path.join(
        get_package_share_directory('ros_gz_sim'), 'launch', 'gz_sim.launch.py'
    )

    # Path to your world file
    world_file = os.path.join(
        project_root, 'simulation_assets', 'gazebo', 'worlds', 'my_world.world'
    )

    # Path to your robot's URDF file
    urdf_file = os.path.join(
        project_root, 'src', 'ros2_examples', 'simple_box.urdf'
    )

    # 1. Launch Gazebo with your world
    launch_gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(gazebo_launch_file),
        launch_arguments={'gz_args': f'-r {world_file}'}.items(),
    )

    # 2. Spawn the robot from the URDF file
    spawn_robot = Node(
        package='ros_gz_sim',
        executable='create',
        arguments=[
            '-file', urdf_file,
            '-name', 'simple_box_robot',
            '-x', '1.0',  # Spawn at x=1 meter
            '-y', '1.0',  # Spawn at y=1 meter
            '-z', '1.0'   # Spawn 1 meter above the ground
        ],
        output='screen',
    )

    return LaunchDescription([
        launch_gazebo,
        spawn_robot
    ])
```

## Step 3: Run the Simulation

Now, let's bring our robot to life in the simulation.

1.  Make sure you have sourced your ROS 2 environment: `source /opt/ros/humble/setup.bash`
2.  Run the launch file from the root of your project directory (`D:\book`):
    ```bash
    ros2 launch src/ros2_examples/spawn_box.launch.py
    ```

## Step 4: Verify in Gazebo

Gazebo should launch, and you will see the ground plane and the obstacle box from `my_world.world`. After a few moments, you should also see your blue `simple_box` robot appear at the position specified in the launch file.

![Gazebo with Box Robot](./img/module2/gazebo_box_spawn.png)

## Troubleshooting

- **File Not Found Error**: If the launch fails with a "file not found" error, double-check the paths in `spawn_box.launch.py`. The paths must be correct relative to where you run the `ros2 launch` command.
- **XML Error in URDF**: If the robot doesn't spawn, check the terminal for parsing errors. Ensure your URDF has correctly matched tags and syntax.
- **Gazebo Crashes**: Ensure your graphics drivers are up to date. Gazebo can be resource-intensive.

## Next Steps

You have successfully created a robot from a URDF file and spawned it into a simulation! This is a fundamental skill in robotics. In the next module, we will explore how to add an "AI brain" to our robot to give it perception and intelligence.