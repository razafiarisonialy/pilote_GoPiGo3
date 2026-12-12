# pilote_GoPiGo3

Nœud pilote du **GoPiGo3** sous **ROS 2 Jazzy** : le robot accepte des consignes sur
`/cmd_vel`, publie son odométrie sur `/odom`, diffuse son arbre TF et son modèle URDF.
On peut le commander, suivre sa pose dans RViz2 et faire parcourir des trajectoires scriptées.

## Packages

- **`gopigo3_description`** (ament_cmake) — modèle URDF/xacro, launch de visualisation, config RViz2
- **`gopigo3_driver`** (ament_python) — nœuds driver / odométrie / trajectoire, paramètres (YAML), launch.

## Architecture

| Nœud                    | Consomme              | Produit                                              |
| ----------------------- | --------------------- | ---------------------------------------------------- |
| `gopigo3_driver`        | `/cmd_vel`            | commandes moteurs (SPI)                              |
| `gopigo3_odometry`      | encodeurs (SPI)       | `/odom`, `/joint_states`, TF `odom → base_footprint` |
| `trajectoire`           | `/odom`               | `/cmd_vel`                                           |
| `robot_state_publisher` | `/joint_states`, URDF | `/tf`, `/tf_static`                                  |

Déploiement : le workspace et tous les nœuds tournent **sur le Raspberry Pi** ; la
**visualisation** se fait sur un **PC** qui partage le même `ROS_DOMAIN_ID`.

## Lancement

**Compiler (sur le Pi)**

```bash
sudo apt install ros-jazzy-xacro
cd ~/ros2_ws && colcon build --symlink-install && source install/setup.bash
```

**Démarrer le robot — bringup (sur le Pi)**

```bash
ros2 launch gopigo3_driver bringup.launch.py
```

**Visualiser (sur le PC)**

```bash
rviz2 -d ~/ros2_ws/src/gopigo3_description/rviz/gopigo3.rviz   # Fixed Frame : odom
```

**Commander à la main**

```bash
ros2 topic pub --rate 10 /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.1}}"
```

**Trajectoire scriptée** (`forme` : `ligne`, `rotation` ou `carre`)

```bash
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=carre -p longueur:=0.5 -p sens:=1
```

**Afficher le modèle seul** (URDF + curseurs, sur le PC)

```bash
ros2 launch gopigo3_description display.launch.py
```

## Liens

- Matériel et bibliothèque GoPiGo3 : https://github.com/DexterInd/GoPiGo3
- ROS 2 Jazzy : https://docs.ros.org/en/jazzy

> Le sujet du TP (`note/`) et les exemples (`examples/`) sont présents en local mais non versionnés.
