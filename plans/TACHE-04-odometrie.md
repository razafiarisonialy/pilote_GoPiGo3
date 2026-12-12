# TACHE-04 — Odométrie

## Objectif
Intégrer la pose depuis les encodeurs et la publier : fonction pure `integrer_odometrie`
(Exercice 6, Q13) + nœud `gopigo3_odometry` publiant `/odom`, `/joint_states` et la TF
`odom → base_footprint` (Exercice 7, Q14–Q16). Tourne **sur le Pi**.

## Analyse de l'existant
- `cinematique.py` (T2) : à compléter avec `integrer_odometrie` et réutilise `lacet_vers_quaternion`.
- `knowledge/gopigo3-api.md` : `reset_motor_encoder`, `get_motor_encoder` (degrés entiers).
- `knowledge/ros2-reference.md` : `TransformBroadcaster`, messages, horodatage unique.
- `package.xml` : `nav_msgs`, `sensor_msgs`, `tf2_ros` déjà présents (T0).
- Noms de joints de l'URDF (T1) : `wheel_left_joint`, `wheel_right_joint`.

## Partie A — `integrer_odometrie` (dans `cinematique.py`)
```
integrer_odometrie(x, y, theta, ds_d, ds_g, e) -> (x, y, theta, ds, dtheta)
    ds = (ds_d + ds_g)/2
    dtheta = (ds_d - ds_g)/e
    x += ds*cos(theta + dtheta/2)
    y += ds*sin(theta + dtheta/2)
    theta = atan2(sin(theta+dtheta), cos(theta+dtheta))   # ramené dans ]-pi, pi]
    return x, y, theta, ds, dtheta
```
Vérif Q13 (e=0.117) : `(0,0,0)`+`0.1/0.1` → `(0.1,0,0)` ; `0.0919/-0.0919` → `(0,0,≈π/2)` ; 4 quarts → θ dans ]−π,π].

## Partie B — nœud `gopigo3_odometry` (`odometry_node.py`)
- **Paramètres** : `wheel_radius` 0.03325, `wheel_separation` 0.117, `rate` 20.0,
  `odom_frame` `odom`, `base_frame` `base_footprint`, `publish_tf` `true`.
- **Démarrage** : `reset_motor_encoder` des deux moteurs, lecture initiale mémorisée, pose `(0,0,0)`.
- **À chaque période** (timer `rate`) :
  1. `now = get_clock().now()` (horodatage unique) ;
  2. lecture encodeurs ; `Δsd = r·radians(enc_d − enc_d_prec)`, `Δsg = r·radians(enc_g − enc_g_prec)` ;
     `MOTOR_RIGHT→Δsd`, `MOTOR_LEFT→Δsg` ;
  3. `dt = now − last_time` (mesuré) ;
  4. `integrer_odometrie(...)` ;
  5. publier `/odom`, la TF (si `publish_tf`) et `/joint_states`, **tous avec `now`**.
- **`/odom`** : `frame_id`=odom_frame, `child_frame_id`=base_frame, `pose.pose` (quaternion via
  `lacet_vers_quaternion`), `twist.twist.linear.x`=Δs/dt, `angular.z`=Δθ/dt.
- **`/joint_states`** : noms `wheel_left_joint`, `wheel_right_joint` ; positions `radians(enc_g)`, `radians(enc_d)`.

## Décisions à valider
- **D1** : `Δs_roue = wheel_radius · radians(Δdeg)` ; mapping droite/gauche cohérent avec T3.
- **D2** : `dt` mesuré à l'horloge (si `dt ≤ 0`, twist à 0 pour éviter une division).
- **D3** : `/joint_states` = angle cumulé en rad depuis la remise à zéro (`radians(encodeur)`).

## Fichiers créés / modifiés
- `gopigo3_driver/gopigo3_driver/cinematique.py` — ajout `integrer_odometrie`
- `gopigo3_driver/gopigo3_driver/odometry_node.py` — nouveau
- `gopigo3_driver/setup.py` — ajout exécutable `odometry = gopigo3_driver.odometry_node:main`
- `knowledge/taches.md` — T4 (état + journal), après réalisation

## Commandes à lancer par l'utilisateur (règle 5 — je n'exécute rien)
Vérif Q13 (sans ROS) :
```bash
cd ~/ros2_ws/src/gopigo3_driver/gopigo3_driver
python3 -c "import cinematique as c; print(c.integrer_odometrie(0,0,0, 0.1,0.1, 0.117)); print(c.integrer_odometrie(0,0,0, 0.0919,-0.0919, 0.117))"
```
Sur le Pi (robot sur cale) :
```bash
cd ~/ros2_ws && colcon build --symlink-install && source install/setup.bash
ros2 run gopigo3_driver odometry
ros2 topic hz /odom
ros2 topic echo /odom --once
ros2 run tf2_tools view_frames
```

## Impacts et risques
- Complète `cinematique.py`, ajoute un nœud + une ligne `setup.py` ; git non touché.
- Horodatage **unique** partagé par odom/TF/joint_states (Q15).
- Dépend de T2 (cinématique) et des noms de joints de T1. Débloque T5 (bringup) et T6 (trajectoire).
