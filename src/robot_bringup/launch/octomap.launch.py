import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    bringup_dir = get_package_share_directory('robot_bringup')

    # 1. Run 2D SLAM (To provide location/TF)
    slam_launch = IncludeLaunchDescription(
        PythonLaunchDescriptionSource(
            os.path.join(bringup_dir, 'launch', 'slam.launch.py')
        )
    )

    # 2. Run OctoMap (To build the 3D Voxels)
    octomap_node = Node(
        package='octomap_server',
        executable='octomap_server_node',
        name='octomap_server',
        output='screen',
        parameters=[{
            'resolution': 0.05, # 5cm blocks (High CPU load!)
            'frame_id': 'map',
            'sensor_model/max_range': 4.0, # Ignore data beyond 4m
        }],
        # Connect OctoMap to your camera's point cloud
        remappings=[
            ('cloud_in', '/camera/depth/points') 
        ]
    )

    return LaunchDescription([
        slam_launch,
        octomap_node
    ])
