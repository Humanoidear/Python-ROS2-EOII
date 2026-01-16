# ROS2 Turtle Workspaces

Este repositorio contiene dos workspaces de ROS2 para el control de tortugas en turtlesim.

---

### ros2_turtle_ws (Service-based)

```
ros2_turtle_ws/
└── src/
    └── my_turtle_pkg/
        ├── package.xml                 # Metadatos y dependencias
        ├── setup.py                    # Entry points y data_files
        ├── setup.cfg                   # Configuración de instalación
        ├── resource/
        │   └── my_turtle_pkg           # Marcador ament (archivo vacío)
        └── my_turtle_pkg/
            ├── __init__.py             # Archivo vacío
            ├── turtle_spawn.py         # Spawner de tortuga explorer
            ├── turtle_follower.py      # Explorer sigue a turtle1
            ├── turtle_info_server.py   # Servidor de servicio
            └── turtle_info_client.py   # Cliente de servicio
```

### ros2_turtle_ws_action (Action-based)

```
ros2_turtle_ws_action/
└── src/
    ├── turtle_interfaces/              # Paquete CMake para interfaces
    │   ├── CMakeLists.txt              # Configuración de build
    │   ├── package.xml                 # Metadatos y dependencias rosidl
    │   └── action/
    │       └── TurtleInfo.action       # Definición de la acción
    │
    └── my_turtle_pkg/
        ├── package.xml                 # Metadatos y dependencias
        ├── setup.py                    # Entry points y data_files
        ├── setup.cfg                   # Configuración de instalación
        ├── resource/
        │   └── my_turtle_pkg           # Marcador ament (archivo vacío)
        └── my_turtle_pkg/
            ├── __init__.py             # Archivo vacío
            ├── turtle_spawn.py         # Spawner de tortuga explorer
            ├── turtle_follower.py      # Explorer sigue a turtle1
            └── turtle_info_action_server.py  # Action Server
```

---

## Workspace

### Compilar

```bash
cd ~/ros2_turtle_ws
source /opt/ros/humble/setup.bash
rm -rf build/ install/ log/
colcon build --symlink-install
source install/setup.bash
```

### Ejecutar

Abrir **4 terminales**, en cada una ejecutar primero:
```bash
cd ~/ros2_turtle_ws
source /opt/ros/humble/setup.bash
source install/setup.bash
```

| Terminal | Comando | Descripción |
|----------|---------|-------------|
| 1 | `ros2 run turtlesim turtlesim_node` | Inicia turtlesim |
| 2 | `ros2 run my_turtle_pkg turtle_spawn` | Spawner tortuga explorer |
| 3 | `ros2 run my_turtle_pkg turtle_follower` | Explorer sigue a turtle1 |
| 4 | `ros2 run my_turtle_pkg turtle_info_server` | Servidor de información |

### Consultar información (en otra terminal):
```bash
ros2 run my_turtle_pkg turtle_info_client
```

### Mover turtle1 manualmente:
```bash
ros2 run turtlesim turtle_teleop_key
```

---

## Workspace Action

### Compilar

```bash
cd ~/ros2_turtle_ws_action
source /opt/ros/humble/setup.bash
rm -rf build/ install/ log/
colcon build --symlink-install
source install/setup.bash
```

### Ejecutar

Abrir **5 terminales**, en cada una ejecutar primero:
```bash
cd ~/ros2_turtle_ws_action
source /opt/ros/humble/setup.bash
source install/setup.bash
```

| Terminal | Comando | Descripción |
|----------|---------|-------------|
| 1 | `ros2 run turtlesim turtlesim_node` | Inicia turtlesim |
| 2 | `ros2 run my_turtle_pkg turtle_spawn` | Spawner tortuga explorer |
| 3 | `ros2 run my_turtle_pkg turtle_info_action_server` | Action Server |
| 4 | `ros2 action send_goal /turtle_info_action turtle_interfaces/action/TurtleInfo "{}" --feedback` | Enviar goal y ver feedback |
| 5 | `ros2 run my_turtle_pkg turtle_follower` | Explorer sigue a turtle1 |

### Comportamiento del Action Server:
- **Goal aceptado**: Comienza a enviar feedback periódico (cada 1 segundo)
- **Feedback**: Distancia, posiciones, ángulos y velocidades de ambas tortugas
- **Completado**: Cuando explorer alcanza a turtle1 (distancia < 0.5) y se detiene (velocidad ≈ 0)

---

## Nodos Disponibles

### my_turtle_pkg (ambos workspaces)

| Nodo | Descripción |
|------|-------------|
| `turtle_spawn` | Spawn de tortuga "explorer" en posición aleatoria |
| `turtle_follower` | Hace que explorer siga a turtle1 |
| `turtle_info_server` | (Normal) Servicio que retorna info de tortugas |
| `turtle_info_client` | (Normal) Cliente del servicio de información |
| `turtle_info_action_server` | (Action) Action server con feedback periódico |

---

## TurtleInfo.action

```
# Goal
---
# Result
float32 distance
float32 turtle1_x
float32 turtle1_y
float32 explorer_x
float32 explorer_y
float32 turtle1_theta
float32 explorer_theta
float32 turtle1_linear_vel
float32 turtle1_angular_vel
float32 explorer_linear_vel
float32 explorer_angular_vel
---
# Feedback
float32 distance
float32 turtle1_x
float32 turtle1_y
float32 explorer_x
float32 explorer_y
float32 turtle1_theta
float32 explorer_theta
float32 turtle1_linear_vel
float32 turtle1_angular_vel
float32 explorer_linear_vel
float32 explorer_angular_vel
```
