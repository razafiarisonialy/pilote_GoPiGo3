# Stack technique

## Environnement

- **Robot** : GoPiGo3 (Raspberry Pi, Ubuntu 24.04, ROS 2 Jazzy `ros-base`). Bus **SPI** vers la carte.
- **Poste** : Ubuntu 24.04 + ROS 2 Jazzy `desktop`.
- Poste et robot partagent le même `ROS_DOMAIN_ID` (numéro du robot) → découverte automatique.
- Le **driver ne tourne que sur le robot** (accès SPI). L'odométrie aussi.

## Workspace

```
~/ros2_ws/
├── src/
│   ├── gopigo3_description/
│   └── gopigo3_driver/
├── build/   install/   log/      # générés, non versionnés
```

- Build **toujours depuis la racine** : `colcon build --symlink-install`.
- `source install/setup.bash` dans **chaque** terminal.
- `--symlink-install` : modifier un .py / launch / urdf ne demande pas de recompiler ;
  ajouter un exécutable ou un fichier installé demande un nouveau `colcon build`.

## Packages

| Package | Type | Contient | Dépendances d'exécution |
|---------|------|----------|-------------------------|
| `gopigo3_description` | ament_cmake | `urdf/ launch/ rviz/` installés dans `share/` | xacro, robot_state_publisher, joint_state_publisher_gui, rviz2 |
| `gopigo3_driver` | ament_python | nœuds, `launch/ config/` dans `share/gopigo3_driver/` | rclpy, geometry_msgs, nav_msgs, sensor_msgs, tf2_ros, robot_state_publisher, xacro, gopigo3_description |

- ament_cmake pour la description : on y **installe des dossiers de données** (URDF/rviz),
  pas de code ; `install(DIRECTORY ... DESTINATION share/${PROJECT_NAME})` avant `ament_package()`.
- Description et driver **séparés** : la description (modèle) sert poste + robot et n'a pas
  besoin du matériel ; le driver dépend du SPI et ne tourne que sur le robot.

## Conventions (REP-103 / REP-105)

- Repère : **x avant, y gauche, z haut**, unités **SI** (m, rad, s).
- Arbre visé : `odom → base_footprint → base_link → {roues, roue folle, laser}`.
- `odom → base_footprint` publié par l'odométrie ; le reste par `robot_state_publisher`.

> Patterns de code ROS 2 (nœud, launch, `setup.py`, URDF/xacro, TF) : `ros2-reference.md`.

## Outils à installer (poste)

```
sudo apt install ros-jazzy-xacro ros-jazzy-joint-state-publisher-gui liburdfdom-tools
```

Vérification URDF sans lancer ROS :
```
xacro gopigo3.urdf.xacro > /tmp/g.urdf && check_urdf /tmp/g.urdf
```

Inspection : `ros2 run tf2_tools view_frames`, `ros2 run rqt_graph rqt_graph`,
`ros2 topic hz /odom`, `ros2 param get <noeud> <param>`.
