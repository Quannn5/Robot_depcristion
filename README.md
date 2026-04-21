# robot_1

ROS 2 Humble description package for the `robot_1` model.

## Requirements

- Ubuntu 22.04
- ROS 2 Humble
- `gazebo_ros`
- `robot_state_publisher`
- `joint_state_publisher_gui`
- `rviz2`
- `teleop_twist_keyboard`

Install missing packages if needed:

```bash
sudo apt update
sudo apt install \
  ros-humble-gazebo-ros-pkgs \
  ros-humble-joint-state-publisher-gui \
  ros-humble-robot-state-publisher \
  ros-humble-rviz2 \
  ros-humble-teleop-twist-keyboard
```

## Build

```bash
cd ~/robot_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select robot_1
source install/setup.bash
```

## Run

Show robot in RViz:

```bash
ros2 launch robot_1 display.launch.py
```

Show robot in Gazebo and RViz:

```bash
ros2 launch robot_1 gazebo.launch.py
```

Drive the robot from the keyboard in another terminal:

```bash
cd ~/robot_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```

The robot now subscribes to `/cmd_vel` and publishes:

- `/odom`
- `/joint_states`
- `/scan`
- `/camera/camera_sensor/image_raw`
- `/camera/camera_sensor/camera_info`

Run with full GUI explicitly enabled:

```bash
ros2 launch robot_1 gazebo.launch.py use_gazebo_gui:=true enable_rviz:=true use_joint_state_gui:=true
```

The default Gazebo launch now starts a lighter setup for faster startup:

- custom world with a predefined camera
- robot spawned at `z=0.20`
- `rviz2` disabled by default
- `joint_state_publisher_gui` disabled by default

If the current machine has GUI/runtime issues, you can temporarily disable RViz or the joint GUI:

```bash
ros2 launch robot_1 gazebo.launch.py enable_rviz:=false use_joint_state_gui:=false
```

## Package structure

- `urdf/`: robot URDF exported from SolidWorks
- `meshes/`: STL meshes for links
- `launch/`: ROS 2 launch files
- `rviz/`: RViz configuration used by the launch file
- `config/`: joint name list

## Current scope

This package currently converts the original ROS 1 description package to ROS 2 Humble so the robot model can be visualized in RViz and spawned in Gazebo.

The following assignment items still need dedicated implementation if you want full grading coverage:

- joint control node for the arm
- physics/control plugins that match the robot kinematics required in class
- Markdown

# robot_1
ROS 2 Humble description package for the robot_1 model.

## Requirements
* Ubuntu 22.04
* ROS 2 Humble
* gazebo_ros
* robot_state_publisher
* joint_state_publisher_gui
* rviz2
* teleop_twist_keyboard

Install missing packages if needed:
```bash
sudo apt update
sudo apt install \
  ros-humble-gazebo-ros-pkgs \
  ros-humble-joint-state-publisher-gui \
  ros-humble-robot-state-publisher \
  ros-humble-rviz2 \
  ros-humble-teleop-twist-keyboard \
  ros-humble-ros2-control \
  ros-humble-gazebo-ros2-control
```
Build
```Bash

cd ~/robot_ws
source /opt/ros/humble/setup.bash
colcon build --packages-select robot_1
source install/setup.bash
```
Run

Show robot in RViz:
```Bash

ros2 launch robot_1 display.launch.py
```
Show robot in Gazebo and RViz:
```Bash

ros2 launch robot_1 gazebo.launch.py
```
Drive the robot from the keyboard in another terminal:
```Bash

cd ~/robot_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```
The robot now subscribes to /cmd_vel and publishes:
```bash
    /odom

    /joint_states

    /scan

    /camera/camera_sensor/image_raw

    /camera/camera_sensor/camera_info
```
Run with full GUI explicitly enabled:
```Bash

ros2 launch robot_1 gazebo.launch.py use_gazebo_gui:=true enable_rviz:=true use_joint_state_gui:=true
```
The default Gazebo launch now starts a lighter setup for faster startup:

    custom world with a predefined camera

    robot spawned at z=0.20

    rviz2 disabled by default

    joint_state_publisher_gui disabled by default

If the current machine has GUI/runtime issues, you can temporarily disable RViz or the joint GUI:
```Bash

ros2 launch robot_1 gazebo.launch.py enable_rviz:=false use_joint_state_gui:=false
```
Package structure
```bash
    urdf/: robot URDF exported from SolidWorks and adapted for ROS 2.

    meshes/: STL meshes for links.

    launch/: ROS 2 launch files.

    rviz/: RViz configuration used by the launch file.

    config/: joint name list and ros2_control configurations.
```
Current Scope & Features

This package successfully converts the original ROS 1 description to ROS 2 Humble. The robot model is fully functional in Gazebo simulation and RViz visualization with the following implemented features:

    Omni-directional mobility: Controlled via /cmd_vel.

    Sensors Integration: Active Lidar (/scan) and Camera plugins.

    Manipulator Control: 2-DOF arm integrated with ros2_control (using joint_state_broadcaster and arm_controller).
