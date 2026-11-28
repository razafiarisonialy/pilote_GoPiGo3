# TACHE-00 — Workspace & packages

## Objectif
Compléter les dépendances des deux `package.xml` conformément à la spécification de la
Partie 0 du sujet (Q1), pour que les dépendances réelles soient déclarées. Vérifier
ensuite que les packages sont reconnus.

Couvre Q1 (partie code). La partie rédigée de Q1 (pourquoi ament_cmake sans C++, pourquoi
deux packages) est déjà expliquée dans `knowledge/stack.md` → à reporter dans le compte rendu.

## Analyse de l'existant
- `gopigo3_description/package.xml` : seulement `buildtool_depend` ament_cmake + lint. **Manque** les dépendances d'exécution.
- `gopigo3_driver/package.xml` : seulement `<depend>rclpy</depend>`. **Manque** messages, tf2, etc.
- `setup.py`, `CMakeLists.txt`, `setup.cfg` : conformes au squelette, **rien à changer pour T0**
  (les `console_scripts` et `install(DIRECTORY ...)` seront ajoutés aux tâches qui créent les fichiers).
- La lib Python `gopigo3` n'est **pas** un package ROS (installée sur le robot) → absente de la spéc, donc non ajoutée ici.

## Étapes
1. `gopigo3_description/package.xml` : ajouter les dépendances d'exécution de la spéc.
2. `gopigo3_driver/package.xml` : ajouter les dépendances de la spéc.
3. Indiquer à l'utilisateur les commandes de build et de vérification (celles du sujet).

## Fichiers créés / modifiés
- `gopigo3_description/package.xml` — ajout :
  ```xml
  <exec_depend>xacro</exec_depend>
  <exec_depend>robot_state_publisher</exec_depend>
  <exec_depend>joint_state_publisher_gui</exec_depend>
  <exec_depend>rviz2</exec_depend>
  ```
- `gopigo3_driver/package.xml` — ajout (en plus de `rclpy` déjà présent), tous en `<depend>`
  comme `ros2 pkg create --dependencies` du rappel du sujet :
  ```xml
  <depend>geometry_msgs</depend>
  <depend>nav_msgs</depend>
  <depend>sensor_msgs</depend>
  <depend>tf2_ros</depend>
  <depend>robot_state_publisher</depend>
  <depend>xacro</depend>
  <depend>gopigo3_description</depend>
  ```
- `knowledge/taches.md` — T0 → ✅ + entrée de journal (fait).

## Environnement réel
- **Projet = workspace `~/ros2_ws` sur le Pi** (Ubuntu Server 24.04, ros-base) : compilation et nœuds sur le Pi.
- **PC** : ROS 2 + rviz2 pour la **visualisation seule**, pas de workspace. Voit les topics du Pi via `ROS_DOMAIN_ID`.
- `rviz2` / `joint_state_publisher_gui` restent déclarés dans `description` (spéc Q1) mais ne sont pas requis sur le Pi (`exec_depend`, sans effet sur `colcon build`).

## Commandes à lancer par l'utilisateur (règle 5 — je n'exécute rien)
Tout se passe **sur le Pi** (commandes du sujet). Le PC n'a rien à faire pour T0.

```bash
sudo apt install ros-jazzy-xacro          # une seule fois (rappel du sujet)
cd ~/ros2_ws
colcon build --symlink-install
source install/setup.bash
ros2 pkg list | grep gopigo3              # doit lister les deux packages
```

## Impacts et risques
- Modifs **limitées aux deux `package.xml`** (dépendances de la spéc) ; aucun code de nœud touché, git non touché.
- `description` en `<exec_depend>` (le sujet dit « dépendances d'exécution ») ; `driver` en `<depend>` (rappel `ros2 pkg create --dependencies`).
- `rviz2` / `joint_state_publisher_gui` déclarés dans `description` mais ne servent qu'à la visualisation (PC) — pas sur le Pi.
- Rien ne bloque la suite : T1 et T2 peuvent démarrer après T0.
