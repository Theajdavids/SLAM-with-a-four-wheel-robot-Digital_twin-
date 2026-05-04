import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    bringup_dir = get_package_share_directory('robot_bringup')

    # 1. Start your Hardware (Camera + Lidar + TF)
    robot_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(bringup_dir, 'launch', 'robot_app.launch.py')
        )
    )

    # 2. Configure SLAM
    slam_config = os.path.join(bringup_dir, 'config', 'mapper_params_online_async.yaml')

    # 3. Start SLAM Toolbox
    slam_launch = Node(
        package='slam_toolbox',
        executable='async_slam_toolbox_node',
        name='slam_toolbox',
        output='screen',
        parameters=[slam_config]
    )

    return LaunchDescription([
        robot_launch,
        slam_launch
    ])
