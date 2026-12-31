---
fontes:
  - https://github.com/ros2/ros2_documentation | 1827f22f463f2e0265e | CC-BY-4.0 | 2026-12-31
---

# ROS 2: EventsCBGExecutor e os Events Executors

A partir do Lyrical Luth existe o `rclcpp::executors::EventsCBGExecutor`, que usa uma fila FIFO de eventos em vez de wait sets, suporta várias fontes de tempo ROS e multithreading, e pode substituir diretamente o `MultiThreadedExecutor`. Não o confunda com o `EventsExecutor`, que fica no namespace `experimental` em rclcpp e rclpy, com API que ainda pode mudar. Limite: não há teto para o número de eventos na fila do CBG; se o processo ficar sobrecarregado, ela pode crescer sem limite. Com mais de uma thread, o paralelismo real depende dos callback groups.

Termos: EventsCBGExecutor EventsExecutor executor Lyrical events queue fila de eventos experimental CPU

## Fontes

- ros2/ros2_documentation `source/ROS-Framework/client-libraries/About-Executors/About-Executors.rst#L161`: "Available in Lyrical Luth onward, the `EventsCBGExecutor"
- ros2/ros2_documentation `source/ROS-Framework/client-libraries/About-Executors/About-Executors.rst#L166`: "Therefore, the executor can also act as a drop-in replacement for the ``MultiThreadedExecutor``"
- ros2/ros2_documentation `source/ROS-Framework/client-libraries/About-Executors/About-Executors.rst#L151`: "The ``EventsExecutor`` lives in the ``experimental`` namespace in both rclcpp and rclpy"
- ros2/ros2_documentation `source/ROS-Framework/client-libraries/About-Executors/About-Executors.rst#L169`: "Note: Currently, there is no limit to the number of events that can be added to the queue."
- ros2/ros2_documentation `source/ROS-Framework/client-libraries/About-Executors/About-Executors.rst#L190`: "the actual parallelism depends on the callback groups when using the CBG Executor with more than one thread."
