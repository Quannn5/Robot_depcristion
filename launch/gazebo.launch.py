import os
import re
import xacro
from ament_index_python.packages import get_package_share_directory, get_package_prefix
from launch import LaunchDescription
from launch.actions import IncludeLaunchDescription, SetEnvironmentVariable, TimerAction
from launch.launch_description_sources import PythonLaunchDescriptionSource
from launch_ros.actions import Node

def generate_launch_description():
    package_name = 'robot_1'
    pkg_share = get_package_share_directory(package_name)
    
    xacro_file = os.path.join(pkg_share, 'urdf', 'robot_1.urdf.xacro')
    doc = xacro.parse(open(xacro_file))
    xacro.process_doc(doc)
    robot_desc = doc.toxml()

    robot_desc = re.sub(r'<\?xml.*?\?>', '', robot_desc)
    robot_desc = re.sub(r'', '', robot_desc, flags=re.DOTALL)
    robot_desc = ' '.join(robot_desc.split())
    
    rsp_node = Node(
        package='robot_state_publisher',
        executable='robot_state_publisher',
        parameters=[{'robot_description': robot_desc, 'use_sim_time': True}]
    )

    # Khai báo đường dẫn model của bạn
    install_dir = get_package_prefix(package_name)
    my_model_path = os.path.join(install_dir, 'share')
    
    # Lấy đường dẫn model của TurtleBot 3
    tb3_model_path = os.path.join(get_package_share_directory('turtlebot3_gazebo'), 'models')
    
    # Kết hợp cả 2 đường dẫn để load đầy đủ vật thể
    combined_model_path = tb3_model_path + ':' + my_model_path

    set_gazebo_model_path = SetEnvironmentVariable(
        name='GAZEBO_MODEL_PATH',
        value=combined_model_path
    )

    # Lấy đường dẫn đến file World của TurtleBot 3
    world_file_path = os.path.join(
        get_package_share_directory('turtlebot3_gazebo'),
        'worlds',
        'turtlebot3_world.world'
    )

    # Chạy Gazebo với World đã chỉ định
    gazebo = IncludeLaunchDescription(
        PythonLaunchDescriptionSource([os.path.join(
            get_package_share_directory('gazebo_ros'), 'launch', 'gazebo.launch.py')]),
        launch_arguments={'world': world_file_path}.items()
    )

    spawn_entity = Node(
        package='gazebo_ros', 
        executable='spawn_entity.py',
        arguments=['-topic', 'robot_description', '-entity', 'robot_1'],
        output='screen'
    )

    # Khởi chạy Spawner với độ trễ để Gazebo kịp nạp Controller Manager
    load_joint_state_broadcaster = TimerAction(
        period=4.0,
        actions=[Node(
            package="controller_manager",
            executable="spawner",
            arguments=["joint_state_broadcaster"],
        )]
    )

    load_arm_controller = TimerAction(
        period=5.0,
        actions=[Node(
            package="controller_manager",
            executable="spawner",
            arguments=["arm_controller"],
        )]
    )

    # RViz2
    rviz_config_file = os.path.join(pkg_share, 'rviz', 'quan_robot.rviz')
    rviz_node = Node(
        package='rviz2',
        executable='rviz2',
        parameters=[{'use_sim_time': True}],
        arguments=['-d', rviz_config_file],
        output='screen'
    )

    return LaunchDescription([
        set_gazebo_model_path,
        rsp_node,
        gazebo,
        spawn_entity,
        load_joint_state_broadcaster,
        load_arm_controller,
        rviz_node,
    ])
