---
fontes:
  - https://github.com/ros2/ros2_documentation | 1827f22f463f2e0265e | CC-BY-4.0 | 2026-12-31
---

# ROS 2: QoS incompatível impede a conexão

A compatibilidade segue o modelo "Request vs Offered": a subscription pede o mínimo aceitável e o publisher oferece o máximo. Publisher `Best effort` com subscription `Reliable` não conecta. Publisher `Volatile` com subscription `Transient local` também não. Para um tópico "latched", visível a quem assina depois, os dois lados precisam usar `Transient Local`. Em `Deadline`, publisher em default com subscription exigindo um valor é incompatível. Sem conexão, nenhuma mensagem passa. Verificação: trate os eventos de QoS incompatível (`Offered incompatible QoS`, `Requested incompatible QoS`) e confira todas as políticas que afetam compatibilidade, não só `reliability`.

Termos: QoS compatibility compatibilidade reliability durability transient local latched deadline publisher subscription

## Fontes

- ros2/ros2_documentation `source/ROS-Framework/interfaces/topics/About-Quality-of-Service-Settings.rst#L153`: "Connections are only made if every policy of the requested QoS profile is not more stringent than that of the offered QoS profile."
- ros2/ros2_documentation `source/ROS-Framework/interfaces/topics/About-Quality-of-Service-Settings.rst#L207`: "both the publisher and subscriber must agree to use 'Transient Local'."
- ros2/ros2_documentation `source/ROS-Framework/interfaces/topics/About-Quality-of-Service-Settings.rst#L291`: "When connections are not made, no messages will be passed between the publisher and subscription."
- ros2/ros2_documentation `source/ROS-Framework/interfaces/topics/About-Quality-of-Service-Settings.rst#L320`: "The publisher has encountered a subscription on the same topic that is requesting a QoS profile"
