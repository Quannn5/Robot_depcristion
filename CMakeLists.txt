cmake_minimum_required(VERSION 3.8)

project(robot_1)

find_package(ament_cmake REQUIRED)

install(
  DIRECTORY config meshes rviz urdf worlds src
  DESTINATION share/${PROJECT_NAME}
)

install(
  FILES
    launch/display.launch.py
    launch/gazebo.launch.py
  DESTINATION share/${PROJECT_NAME}/launch
)

install(
  FILES README.md
  DESTINATION share/${PROJECT_NAME}
)
install(PROGRAMS
  src/arm_teleop.py
  DESTINATION lib/${PROJECT_NAME}
)
ament_package()
