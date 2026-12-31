---
fontes:
  - https://github.com/moveit/moveit2_tutorials | 28b2499216bc4707ffd | BSD-3-Clause | 2026-12-31
---

# MoveIt Servo: comandos pela interface ROS

Pela interface ROS, o Servo recebe `control_msgs::msg::JointJog`, `geometry_msgs::msg::TwistStamped` ou `geometry_msgs::msg::PoseStamped`, nos tópicos definidos por parâmetros. Comandos twist e pose exigem `header.frame_id` sempre preenchido. O tipo de comando é escolhido pelo service `ServoCommandType` (`/<node_name>/switch_command_type`). A saída pode ser `trajectory_msgs::msg::JointTrajectory` ou `std_msgs::msg::Float64MultiArray`, conforme `command_out_type`. Para pausar, use `<node_name>/pause_servo` (`std_srvs::srv::SetBool`). O status sai em `/<node_name>/status`. Com kernel realtime, a thread principal do `ServoNode` tenta configurar `SCHED_FIFO` com prioridade 40.

Termos: MoveIt Servo teleoperation teleoperação twist pose JointJog switch_command_type frame_id realtime

## Fontes

- moveit/moveit2_tutorials `doc/examples/realtime_servo/realtime_servo_tutorial.rst#L376`: "Twist and Pose commands require that the ``header.frame_id`` is always specified."
- moveit/moveit2_tutorials `doc/examples/realtime_servo/realtime_servo_tutorial.rst#L380`: "The command type can be selected using the ``ServoCommandType`` service"
- moveit/moveit2_tutorials `doc/examples/realtime_servo/realtime_servo_tutorial.rst#L377`: "The output from ``ServoNode`` (the ROS interface) can either be ``trajectory_msgs::msg::JointTrajectory``"
- moveit/moveit2_tutorials `doc/examples/realtime_servo/realtime_servo_tutorial.rst#L408`: "Similarly, servoing can be paused using the pause service ``<node_name>/pause_servo``"
- moveit/moveit2_tutorials `doc/examples/realtime_servo/realtime_servo_tutorial.rst#L410`: "When using the ROS interface, the status of Servo is available on the topic ``/<node_name>/status``"
- moveit/moveit2_tutorials `doc/examples/realtime_servo/realtime_servo_tutorial.rst#L94`: "the main thread of ``ServoNode`` automatically attempts to configure ``SCHED_FIFO`` with a priority of ``40``."
