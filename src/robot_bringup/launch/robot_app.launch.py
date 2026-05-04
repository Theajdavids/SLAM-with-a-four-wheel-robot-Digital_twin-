import os
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription
from launch.launch_description_sources import AnyLaunchDescriptionSource
from launch_ros.actions import Node
from ament_index_python.packages import get_package_share_directory

def generate_launch_description():
    
    # 1. Locate the existing launch files
    astra_pkg = get_package_share_directory('astra_camera')
    lidar_pkg = get_package_share_directory('sllidar_ros2')

    # 2. Camera Launch
    astra_launch = IncludeLaunchDescription(
        AnyLaunchDescriptionSource(
            os.path.join(astra_pkg, 'launch', 'astra_pro.launch.xml')
        )
    )

    # 3.LiDAR Launch
    lidar_launch = IncludeLaunchDescription(
        AnyLaunchDescriptionSource(
        os.path.join(lidar_pkg, 'launch', 'sllidar_a1_launch.py')        ),
        launch_arguments={
            'serial_port': '/dev/ttyUSB0',
            'serial_baudrate': '115200',
            'frame_id': 'laser',
        }.items()
    )

    # 4. Transform
    # Z = -0.1 means Lidar is 10cm BELOW camera. Adjust this value!
    tf_node = Node(
            package='tf2_ros',
            executable='static_transform_publisher',
            # arguments=[X, Y, Z, Yaw, Pitch, Roll, Parent, Child]
            arguments=['0', '0', '-0.1', '0', '0', '0', 'camera_link', 'laser']
        )

    return LaunchDescription([
        astra_launch,
        lidar_launch,
        tf_node
    ])