# Stack technique

## Environnement

- **Robot (Pi)** : GoPiGo3, Raspberry Pi, **Ubuntu Server 24.04** (sans écran), ROS 2 Jazzy **`ros-base`**. Bus **SPI** vers la carte.
  **Le workspace `~/ros2_ws` (le projet) vit ici** : compilation et exécution de **tous** les nœuds sur le Pi.
- **PC de visualisation** : ROS 2 installé (avec `rviz2`), **pour la visualisation seulement**. Workspace compilé aussi sur le PC (demandé par la fiche de soutenance) ; les nœuds du robot ne s'y lancent pas. Son nom peut différer (`~/ros2_wc` sur le PC actuel).
- `ROS_DOMAIN_ID` **identique et déjà configuré** sur les deux → le PC voit sur le réseau les topics publiés par le Pi
  (`/robot_description`, `/odom`, `/tf`, `/tf_static`).
- RViz affiche le modèle **sans** que le PC lance de `robot_state_publisher` : c'est le Pi qui publie `/robot_description` et la TF (cf. Q18).
- Le **driver, l'odométrie et la trajectoire tournent sur le Pi** (bibliothèque `gopigo3` et bus SPI présents seulement là).

## Workspace

```
~/ros2_ws/
├── src/pilote_GoPiGo3/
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
| `gopigo3_driver` | ament_python | nœuds, `launch/ config/` dans `share/gopigo3_driver/` | rclpy, geometry_msgs, nav_msgs, sensor_msgs, tf2_ros, robot_state_publisher, xacro, gopigo3_description, python3-numpy, robot_localization, urg_node |

Les deux packages dépendent aussi de `launch` et `launch_ros` (fichiers launch).

- ament_cmake pour la description : on y **installe des dossiers de données** (URDF/rviz),
  pas de code ; `install(DIRECTORY ... DESTINATION share/${PROJECT_NAME})` avant `ament_package()`.
- Description et driver **séparés** : la description (modèle) sert poste + robot et n'a pas
  besoin du matériel ; le driver dépend du SPI et ne tourne que sur le robot.

## Conventions (REP-103 / REP-105)

- Repère : **x avant, y gauche, z haut**, unités **SI** (m, rad, s).
- Arbre visé : `odom → base_footprint → base_link → {roues, roue folle, laser}`.
- `odom → base_footprint` publié par l'odométrie (ou par l'EKF en mode fusion) ; le reste par `robot_state_publisher`.

> Patterns de code ROS 2 (nœud, launch, `setup.py`, URDF/xacro, TF) : `ros2-reference.md`.

## Outils à installer (poste)

```
sudo apt install ros-jazzy-xacro ros-jazzy-joint-state-publisher-gui liburdfdom-tools
```

TP ellipse (`ellipse_scripts/`, exécutés sur le Pi) : numpy est déjà présent, matplotlib à installer :
```
sudo apt install python3-matplotlib
```
Partie 4 : nœud pilote, `odom_cov.py` et `teleop_twist_keyboard` sur le **Pi**
(teleop installé : `sudo apt install ros-jazzy-teleop-twist-keyboard`) ; `rviz2` sur le **PC**.
PC sous **WSL2** : la découverte DDS exige le réseau en mode miroir (`.wslconfig` →
`networkingMode=mirrored`, fichier nommé exactement `.wslconfig`) et `ROS_DOMAIN_ID=200` comme
sur le Pi. Si le daemon ROS ne répond plus (`Connection timed out`) : `pkill -f _ros2_daemon` et
`ros2 topic list --no-daemon --spin-time 5`.

Vérification URDF sans lancer ROS :
```
xacro gopigo3.urdf.xacro > /tmp/g.urdf && check_urdf /tmp/g.urdf
```

Inspection : `ros2 run tf2_tools view_frames`, `ros2 run rqt_graph rqt_graph`,
`ros2 topic hz /odom`, `ros2 param get <noeud> <param>`.
