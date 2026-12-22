# pilote_GoPiGo3

Nœud pilote du **GoPiGo3** sous **ROS 2 Jazzy** : le robot accepte des consignes sur
`/cmd_vel`, publie son odométrie sur `/odom`, diffuse son arbre TF et son modèle URDF.
On peut le commander, suivre sa pose dans RViz2 et faire parcourir des trajectoires scriptées.

## Packages

- **`gopigo3_description`** (ament_cmake) — modèle URDF/xacro, launch de visualisation, config RViz2, maillages CAO (habillage RViz).
- **`gopigo3_driver`** (ament_python) — nœuds driver / odométrie / trajectoire, paramètres (YAML), launch.

## Architecture

| Nœud | Consomme | Produit |
|------|----------|---------|
| `gopigo3_driver` | `/cmd_vel` | commandes moteurs (SPI) |
| `gopigo3_odometry` | encodeurs (SPI) | `/odom`, `/joint_states`, TF `odom → base_footprint` |
| `trajectoire` | `/odom` | `/cmd_vel` |
| `urg_node` (pilote du Hokuyo) | laser (USB) | `/scan` |
| `mesure_mur` | `/scan` (Hokuyo) | `/position_mur` (x, cap θ sur un mur) |
| `ekf_filter_node` (robot_localization) | `/odom`, `/position_mur` | `/odometry/filtered`, TF `odom → base_footprint` |
| `robot_state_publisher` | `/joint_states`, URDF | `/tf`, `/tf_static` |

Outils d'essai **sur le poste** (TP5) : `enregistre_essai` (journalise `/odom` et
`/odometry/filtered` en CSV) et `trace_essai.py` (trace les courbes, nécessite `matplotlib`).

Déploiement : le workspace et tous les nœuds tournent **sur le Raspberry Pi** ; la
**visualisation** se fait sur un **PC** qui partage le même `ROS_DOMAIN_ID`.

## Lancement

Même ordre et mêmes commandes que le [speech de soutenance](knowledge/soutenance-speech.md).

### Préparation

**Prérequis (une fois, sur le Pi)** :
```bash
sudo apt install ros-jazzy-xacro ros-jazzy-robot-localization ros-jazzy-urg-node
```

**1. Compiler — sur le Pi et sur le PC** (si le workspace ne s'appelle pas `ros2_ws`, adapter les chemins)
```bash
cd ~/ros2_ws && colcon build --symlink-install && source install/setup.bash
```

**2. Ouvrir RViz — sur le PC** (reste ouvert pendant toute la soutenance)
```bash
source ~/ros2_ws/install/setup.bash && rviz2 -d ~/ros2_ws/src/pilote_GoPiGo3/gopigo3_description/rviz/soutenance.rviz
```

**3. Placer le robot** : au sol sur sa marque, face au mur, mètre ruban déplié. Pour D4, mesurer la distance
entre l'axe des roues et le mur, puis la reporter dans `distance_mur`
([`gopigo3.yaml`](gopigo3_driver/config/gopigo3.yaml)).

### Démonstrations

| Temps | Démonstration | Launch (terminal 1) | Trajet |
|---|---|---|---|
| 0:45 – 4:00 | D1 — Pilotage | `d1_pilotage` | 0,5 m, un tour à gauche, un tour à droite |
| 4:00 – 7:30 | D2 — RViz et odométrie | `d2_odometrie` | 1 m |
| 7:30 – 11:00 | D3 — L'ellipse grandit | `d3_covariance` | 1 m |
| 11:00 – 14:15 | D4 — L'ellipse rétrécit | `d4_fusion` | 1 m, face au mur |

- **Terminal 1 (Pi)** : les launch. **Terminal 2 (Pi)** : les commandes de vérification, pendant que le launch tourne.
- **Le robot part tout seul environ 3,5 s après la commande** : dégager le passage.
- **Ne pas lancer `bringup` avant** : chaque launch le démarre lui-même.
- **Entre deux démonstrations** : Ctrl-C, robot sur sa marque, bouton **Reset** dans RViz, puis le launch suivant.

Dans le terminal 2, une seule fois :
```bash
source ~/ros2_ws/install/setup.bash
```

**D1 — Pilotage.** Le robot avance de 0,5 m à 0,1 m/s, fait un tour sur place à gauche, puis un tour à droite, et
s'arrête (environ 40 s en tout).
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d1_pilotage.launch.py
```
Terminal 2 — montrer que le driver est abonné à `/cmd_vel` :
```bash
ros2 topic info /cmd_vel -v
```

**D2 — RViz et odométrie.** Laisser D1 actif pour présenter le modèle et l'arbre TF dans RViz (ou avec
`view_frames`, terminal 2) :
```bash
ros2 run tf2_tools view_frames
```
Puis avancer de 1 m et comparer la distance annoncée au mètre ruban :
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d2_odometrie.launch.py
```

**D3 — L'ellipse grandit.** L'ellipse violette grandit pendant le trajet, surtout sur les côtés.
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d3_covariance.launch.py
```
Terminal 2 — montrer la matrice de covariance :
```bash
ros2 topic echo /odom --once --full-length --field pose.covariance
```

**D4 — L'ellipse rétrécit.** Présenter la configuration de l'EKF
([`ekf_mur.yaml`](gopigo3_driver/config/ekf_mur.yaml)), puis lancer. L'ellipse verte grandit.
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d4_fusion.launch.py
```
Terminal 2 — une fois le robot arrêté, activer la mesure du Hokuyo. L'ellipse verte rétrécit.
```bash
source ~/ros2_ws/install/setup.bash && ros2 param set /mesure_mur actif true
```

**À la fin** : Ctrl-C dans le terminal 1.

### Utilisation hors soutenance

Démarrer le robot sans le faire avancer — terminal 1, sur le Pi (reste actif) :
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver bringup.launch.py
```
Avancer d'une distance choisie — terminal 2 (`forme` : `ligne`, `rotation`, `carre`) :
```bash
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=ligne -p longueur:=1.0
```
Tourner sur place — terminal 2 (`sens` : `1` à gauche, `-1` à droite ; `tours` : nombre de tours) :
```bash
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=rotation -p tours:=1.0 -p sens:=-1
```
Commander directement en vitesse — terminal 2 (Ctrl-C pour arrêter) :
```bash
ros2 topic pub --rate 10 /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.2}}"
```
Vérifier les nœuds actifs (`/gopigo3_driver` et `/gopigo3_odometry`) :
```bash
ros2 node list
```
Voir le modèle seul — sur le PC, sans robot, avec curseurs :
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_description display.launch.py
```

## Dépannage

- **Les roues ne bougent pas** en publiant sur `/cmd_vel` : le **driver doit tourner**
  dans son propre terminal. Vérifier : `ros2 node list` affiche `/gopigo3_driver` et
  `ros2 topic info /cmd_vel -v` indique `Subscription count: 1`. Publier seul ne fait rien.
- Faire `source install/setup.bash` dans **chaque** terminal (sinon `ros2 run` / `ros2 launch`
  ne trouvent pas le package).
- Même `ROS_DOMAIN_ID` dans tous les terminaux : il partitionne le DDS, **même sur une seule machine**.
- Les moteurs sont alimentés par la **batterie**, pas par l'USB du Pi.

## Liens

- Valeurs centralisées du projet (cotes, paramètres, mesures Q2) : [`knowledge/mesures.md`](knowledge/mesures.md)
- Matériel et bibliothèque GoPiGo3 : https://github.com/DexterInd/GoPiGo3
- ROS 2 Jazzy : https://docs.ros.org/en/jazzy

> Le sujet du TP (`note/`) et les exemples (`examples/`) sont présents en local mais non versionnés.
