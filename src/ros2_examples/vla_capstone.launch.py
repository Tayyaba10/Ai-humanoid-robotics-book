from launch import LaunchDescription
from launch_ros.actions import Node

def generate_launch_description():
    return LaunchDescription([
        Node(
            package='my_vla_pkg', # Replace with your actual package name
            executable='whisper_node',
            name='whisper_node',
            output='screen'
        ),
        Node(
            package='my_vla_pkg', # Replace with your actual package name
            executable='planner_node',
            name='planner_node',
            output='screen'
        ),
        # Add other nodes from your simulation environment, perception, navigation, etc.
        # For example, if you were using the Gazebo launch from Module 2:
        # IncludeLaunchDescription(
        #     PythonLaunchDescriptionSource([os.path.join(
        #         get_package_share_directory('my_robot_pkg'), 'launch', 'spawn_humanoid.launch.py'
        #     )])
        # )
    ])
