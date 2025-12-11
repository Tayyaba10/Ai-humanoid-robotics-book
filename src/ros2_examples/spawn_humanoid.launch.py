import os
from ament_index_python.packages import get_package_share_directory
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    # Get the path to the current package's share directory
    # (assuming this launch file is part of a ROS 2 package)
    # This needs to be adapted to the actual package where world/model are
    # For now, let's assume they are in a package named 'digital_twin_description'
    digital_twin_description_share = get_package_share_directory('digital_twin_description')

    # Path to your custom Gazebo world file
    world_file_path = os.path.join(
        digital_twin_description_share,
        'worlds',
        'humanoid_robot.world'
    )

    # Path to your robot model (SDF)
    robot_model_path = os.path.join(
        digital_twin_description_share,
        'models',
        'humanoid_robot',
        'model.sdf'
    )

    # Launch Gazebo simulation
    gazebo_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([os.path.join(
            get_package_share_directory('ros_gz_sim'), 'launch', 'gz_sim.launch.py'
        )]),
        launch_arguments={'gz_args': [' -r -s ', world_file_path]}.items(),
    )

    # Spawn robot entity in Gazebo
    spawn_entity = Node(
        package='ros_gz_sim',
        executable='create',
        output='screen',
        arguments=['-name', 'humanoid_robot',
                   '-file', robot_model_path,
                   '-x', '0',
                   '-y', '0',
                   '-z', '0.5']
    )

    return LaunchDescription([
        gazebo_launch,
        spawn_entity
    ])
