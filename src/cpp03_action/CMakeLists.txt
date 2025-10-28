cmake_minimum_required(VERSION 3.8)
project(cpp03_action)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(base_interfaces_demo REQUIRED)
find_package(rclcpp_action REQUIRED)


# add 3 cmd
add_executable(cpp03_action_server src/cpp03_action_server.cpp)
ament_target_dependencies(cpp03_action_server rclcpp rclcpp_action base_interfaces_demo)
add_executable(cpp03_action_client src/cpp03_action_client.cpp)
ament_target_dependencies(cpp03_action_client rclcpp rclcpp_action base_interfaces_demo)

install(TARGETS
  cpp03_action_server
  cpp03_action_client
  DESTINATION lib/${PROJECT_NAME}


  )
if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # comment the line when a copyright and license is added to all source files
  set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # comment the line when this package is in a git repo and when
  # a copyright and license is added to all source files
  set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()
