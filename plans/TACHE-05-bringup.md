# TACHE-05 — Launch bringup + config YAML

## Objectif
Regrouper les paramètres des nœuds dans `config/gopigo3.yaml` et écrire
`launch/bringup.launch.py` (description + driver + odométrie). Installer ces dossiers.
Couvre l'Exercice 8 (Q17–Q18). Le bringup tourne **sur le Pi**.

## Analyse de l'existant
- Nœuds `gopigo3_driver` (T3) et `gopigo3_odometry` (T4) : paramètres déjà déclarés avec défauts.
- `knowledge/ros2-reference.md` : YAML `nom_du_noeud: → ros__parameters:` ; launch + `data_files`.
- `setup.py` : `data_files` n'installe **pas** encore `launch/` ni `config/` → à compléter.
- URDF dans `gopigo3_description` (T1), produit par xacro au lancement.

## Étapes
1. Créer `gopigo3_driver/config/gopigo3.yaml` (clés = noms des nœuds).
2. Créer `gopigo3_driver/launch/bringup.launch.py`.
3. Compléter `setup.py` : installer `launch/` et `config/` dans `share/` (`glob`).
4. Indiquer les commandes (bringup Pi + visualisation PC).

## Contenu

**`config/gopigo3.yaml`**
```yaml
gopigo3_driver:
  ros__parameters:
    wheel_radius: 0.03325
    wheel_separation: 0.117
    max_wheel_speed: 600.0
    cmd_timeout: 0.5
    watchdog_rate: 20.0

gopigo3_odometry:
  ros__parameters:
    wheel_radius: 0.03325
    wheel_separation: 0.117
    rate: 20.0
    odom_frame: odom
    base_frame: base_footprint
    publish_tf: true
```

**`launch/bringup.launch.py`** : `robot_state_publisher` (URDF xacro de `gopigo3_description`)
+ `driver` (name `gopigo3_driver`) + `odometry` (name `gopigo3_odometry`), les deux avec
`parameters=[config/gopigo3.yaml]`.

**`setup.py`** (ajout dans `data_files`, avec `from glob import glob`) :
```python
('share/' + package_name + '/launch', glob('launch/*.launch.py')),
('share/' + package_name + '/config', glob('config/*.yaml')),
```

## Décisions à valider
- **D1** : installer `launch/` et `config/` via `data_files`+`glob` (sinon `ros2 launch` ne les trouve pas).
- **D2** : `name=` explicite dans le launch = clés du YAML (`gopigo3_driver`, `gopigo3_odometry`).
- **D3** : **pas** de `joint_state_publisher_gui` dans le bringup (l'odométrie publie `/joint_states`).

## Fichiers créés / modifiés
- `gopigo3_driver/config/gopigo3.yaml` — nouveau
- `gopigo3_driver/launch/bringup.launch.py` — nouveau
- `gopigo3_driver/setup.py` — `data_files` (launch + config)
- `knowledge/taches.md` — T5 (état + journal), après réalisation

## Commandes à lancer par l'utilisateur (règle 5 — je n'exécute rien)
Sur le Pi (robot sur cale pour les premiers essais) :
```bash
cd ~/ros2_ws && colcon build --symlink-install && source install/setup.bash
ros2 launch gopigo3_driver bringup.launch.py
ros2 topic hz /odom
ros2 param get /gopigo3_odometry wheel_separation
ros2 run rqt_graph rqt_graph
ros2 run tf2_tools view_frames
```
Sur le PC (visualisation) :
```bash
rviz2 -d ~/ros2_ws/src/gopigo3_description/rviz/gopigo3.rviz   # Fixed Frame : odom
```

## Impacts et risques
- Deux fichiers + `data_files` dans `setup.py` ; git non touché.
- Ajouter des fichiers installés impose un `colcon build` (pas seulement le symlink).
- `name=` du launch doit coller aux clés YAML, sinon les paramètres ne s'appliquent pas.
- Dépend de T1 (URDF), T3 (driver), T4 (odométrie). Débloque T6 (trajectoire) et T7 (étalonnage).
- Sur le PC, la visualisation suppose l'accès au fichier `.rviz` (présent dans le dépôt côté PC,
  ou copié) ; le modèle s'affiche sans `robot_state_publisher` local (Q18).
