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

> Dans **chaque** terminal : `source ~/ros2_ws/install/setup.bash`.
> Un nœud lancé (`bringup`, `driver`…) **reste actif** dans son terminal ; utilise un **autre**
> terminal pour commander ou vérifier.

**Prérequis (une fois, sur le Pi)** : `sudo apt install ros-jazzy-xacro ros-jazzy-robot-localization ros-jazzy-urg-node`

**1. Compiler (sur le Pi)**
```bash
cd ~/ros2_ws && colcon build --symlink-install && source install/setup.bash
```

**2. Démarrer le robot — terminal A, sur le Pi (reste actif)**
```bash
source ~/ros2_ws/install/setup.bash
ros2 launch gopigo3_driver bringup.launch.py        # ou : ros2 run gopigo3_driver driver
```

**3. Commander — terminal B, sur le Pi**
```bash
source ~/ros2_ws/install/setup.bash
ros2 topic pub --rate 10 /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.2}}"
```
Trajectoire scriptée (`forme` : `ligne`, `rotation`, `carre`) :
```bash
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=carre -p longueur:=0.5 -p sens:=1
```

**4. Vérifier le branchement — autre terminal**
```bash
ros2 node list                  # /gopigo3_driver (et /gopigo3_odometry avec le bringup)
ros2 topic info /cmd_vel -v      # Subscription count: 1
```

**5. Visualiser — sur le PC**

Compiler aussi le workspace sur le PC (étape 1). S'il ne s'appelle pas `ros2_ws`, adapter les chemins.

Robot réel (le bringup tourne sur le Pi) — pose, TF et ellipses d'incertitude :
```bash
rviz2 -d ~/ros2_ws/src/pilote_GoPiGo3/gopigo3_description/rviz/soutenance.rviz
```
Visualisation du modèle seul (sans robot, avec curseurs) — ouvre `gopigo3.rviz` :
```bash
ros2 launch gopigo3_description display.launch.py
```

**6. Démonstrations de soutenance — sur le Pi**

Chaque launch démarre le robot (bringup compris) et le fait avancer en ligne droite **3 s après** : dégager le
passage et ne pas lancer le bringup en même temps. Ctrl-C avant de passer au suivant.
Entre deux : replacer le robot sur sa marque, puis bouton **Reset** dans RViz.

D1, pilotage (0,5 m) :
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d1_pilotage.launch.py
```
D2, RViz et odométrie (1 m) :
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d2_odometrie.launch.py
```
D3, l'ellipse grandit (1 m) :
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d3_covariance.launch.py
```
D4, l'ellipse rétrécit (1 m, robot face au mur à `distance_mur`, réglée dans `gopigo3.yaml`) :
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d4_fusion.launch.py
```
Une fois le robot arrêté, activer la mesure du Hokuyo dans un autre terminal :
```bash
source ~/ros2_ws/install/setup.bash && ros2 param set /mesure_mur actif true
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
