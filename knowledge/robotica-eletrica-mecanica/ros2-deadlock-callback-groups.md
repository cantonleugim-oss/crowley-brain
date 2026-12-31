---
fontes:
  - https://github.com/ros2/ros2_documentation | 1827f22f463f2e0265e | CC-BY-4.0 | 2026-12-31
---

# ROS 2: deadlock em chamada síncrona dentro de callback

**Pré-requisito:** use um `MultiThreadedExecutor`. Com executor single-thread, a chamada síncrona no callback ainda trava, mesmo com grupos diferentes ou `Reentrant`.

O grupo default de um node é `Mutually Exclusive`. Se tudo usa o mesmo grupo desse tipo, o node age como num `SingleThreadedExecutor`, mesmo com executor multi-thread.

Com o executor multi-thread, o callback que faz a chamada síncrona e o client precisam estar:
- em grupos diferentes (de qualquer tipo), ou
- num grupo `Reentrant`.

Descumprir isso causa deadlock; exemplo típico: chamada síncrona de service num timer callback. Se essa configuração não for possível, use chamadas assíncronas.

Guarde a referência ao grupo criado, senão o executor não chama os callbacks dele.

Termos: deadlock callback group MultiThreadedExecutor synchronous call chamada síncrona MutuallyExclusive Reentrant

## Fontes

- ros2/ros2_documentation `source/ROS-Framework/nodes/Working-with-nodes/Using-callback-groups.rst#L24`: "When running a node in a Multi-Threaded Executor, ROS 2 offers callback"
- ros2/ros2_documentation `source/ROS-Framework/nodes/Working-with-nodes/Using-callback-groups.rst#L182`: "by a Single-Threaded Executor, even if a multi-threaded one is specified!"
- ros2/ros2_documentation `source/ROS-Framework/nodes/Working-with-nodes/Using-callback-groups.rst#L192`: "* different callback groups (of any type), or"
- ros2/ros2_documentation `source/ROS-Framework/nodes/Working-with-nodes/Using-callback-groups.rst#L193`: "* a Reentrant Callback Group."
- ros2/ros2_documentation `source/ROS-Framework/nodes/Working-with-nodes/Using-callback-groups.rst#L200`: "Failing the first point will always cause a deadlock."
- ros2/ros2_documentation `source/ROS-Framework/nodes/Working-with-nodes/Using-callback-groups.rst#L67`: "A reference to the callback group should be retained, otherwise the callback"
