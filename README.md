# ROS2 Turtle Workspaces

Sistema de seguimiento de tortugas en TurtleSim con dos implementaciones:
- **ros2_turtle_ws**: Basado en servicios (E1-E5)
- **ros2_turtle_ws_action**: Basado en acciones (E6)

---

## Requisitos Cumplidos

| Requisito | Descripción | Archivo |
|-----------|-------------|---------|
| E1 | Generación de tortuga "explorer" en (2.0, 2.0) | `turtle_spawn.py` |
| E2 | Sistema de seguimiento con control proporcional | `turtle_follower.py` |
| E3 | Servicio de información (posición, orientación, velocidades, distancia) | `turtle_info_server.py` |
| E4 | Cliente que consulta cada segundo | `turtle_info_client.py` |
| E5 | Launch file con parámetros x, y validados | `turtle_system_launch.py` |
| E6 | Action Server con feedback periódico | `turtle_info_action_server.py` |

---

## Estructura Mínima de Archivos

### ros2_turtle_ws (Service-based: E1-E5)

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
            ├── turtle_spawn.py         # E1: Spawner de tortuga explorer
            ├── turtle_follower.py      # E2: Explorer sigue a turtle1
            ├── turtle_info_server.py   # E3: Servidor de servicio
            ├── turtle_info_client.py   # E4: Cliente de servicio
            └── launch/
                └── turtle_system_launch.py  # E5: Launch file parametrizado
```

### ros2_turtle_ws_action (Action-based: E6)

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
            ├── turtle_spawn.py         # E1: Spawner de tortuga explorer
            ├── turtle_follower.py      # E2: Explorer sigue a turtle1
            ├── turtle_info_action_server.py  # E6: Action Server
            └── launch/
                └── turtle_system_launch.py  # E5: Launch file parametrizado
```

---

## Workspace Normal (E1-E5)

### Compilar

```bash
cd ~/ros2_turtle_ws
source /opt/ros/humble/setup.bash
rm -rf build/ install/ log/
colcon build --symlink-install
source install/setup.bash
```

### Ejecutar con Launch (recomendado)

```bash
# Terminal 1: Iniciar turtlesim
ros2 run turtlesim turtlesim_node

# Terminal 2: Lanzar todo el sistema (posición por defecto x=2.0, y=2.0)
ros2 launch my_turtle_pkg turtle_system_launch.py

# Terminal 2 alternativo: Con posición personalizada
ros2 launch my_turtle_pkg turtle_system_launch.py x:=5.0 y:=8.0

# Terminal 3: Mover turtle1 con teclado
ros2 run turtlesim turtle_teleop_key
```

### Ejecutar manualmente (4 terminales)

```bash
cd ~/ros2_turtle_ws && source install/setup.bash
```

| Terminal | Comando | Descripción |
|----------|---------|-------------|
| 1 | `ros2 run turtlesim turtlesim_node` | Inicia turtlesim |
| 2 | `ros2 run my_turtle_pkg turtle_spawn` | E1: Spawner tortuga explorer |
| 3 | `ros2 run my_turtle_pkg turtle_follower` | E2: Explorer sigue a turtle1 |
| 4 | `ros2 run my_turtle_pkg turtle_info_server` | E3: Servidor de información |
| 5 | `ros2 run my_turtle_pkg turtle_info_client` | E4: Cliente (consulta cada 1s) |
| 6 | `ros2 run turtlesim turtle_teleop_key` | Mover turtle1 con teclado |

---

## Workspace Action (E6)

### Compilar

```bash
cd ~/ros2_turtle_ws_action
source /opt/ros/humble/setup.bash
rm -rf build/ install/ log/
colcon build --symlink-install
source install/setup.bash
```

### Ejecutar con Launch (recomendado)

```bash
# Terminal 1: Iniciar turtlesim
ros2 run turtlesim turtlesim_node

# Terminal 2: Lanzar sistema (spawn + follower + action server)
ros2 launch my_turtle_pkg turtle_system_launch.py

# Terminal 3: Enviar goal al action server
ros2 action send_goal /turtle_info_action turtle_interfaces/action/TurtleInfo "{}" --feedback

# Terminal 4: Mover turtle1 con teclado
ros2 run turtlesim turtle_teleop_key
```

### Ejecutar manualmente (5 terminales)

```bash
cd ~/ros2_turtle_ws_action && source install/setup.bash
```

| Terminal | Comando | Descripción |
|----------|---------|-------------|
| 1 | `ros2 run turtlesim turtlesim_node` | Inicia turtlesim |
| 2 | `ros2 run my_turtle_pkg turtle_spawn` | E1: Spawner tortuga explorer |
| 3 | `ros2 run my_turtle_pkg turtle_follower` | E2: Explorer sigue a turtle1 |
| 4 | `ros2 run my_turtle_pkg turtle_info_action_server` | E6: Action Server |
| 5 | `ros2 action send_goal /turtle_info_action turtle_interfaces/action/TurtleInfo "{}" --feedback` | Enviar goal |
| 6 | `ros2 run turtlesim turtle_teleop_key` | Mover turtle1 con teclado |

### Comportamiento del Action Server (E6):
- **Goal aceptado**: Comienza a enviar feedback periódico (cada 1 segundo)
- **Feedback**: Distancia, posiciones (x,y), orientaciones (theta) y velocidades de ambas tortugas
- **Completado**: Cuando explorer alcanza a turtle1 (distancia < 0.5) y se detiene (velocidad ≈ 0)

---

## Definición TurtleInfo.action

```
# Goal (vacío - solo inicia el monitoreo)
---
# Result (cuando explorer alcanza turtle1 y se detiene)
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
# Feedback (enviado cada segundo)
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
