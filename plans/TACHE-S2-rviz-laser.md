# TACHE-S2 — Soutenance : configuration RViz et présentation des packages

**État : validé et réalisé le 2026-12-22.** Reste la vérification sur le robot (critères de fin).

**Ajustement (2026-12-22, demande de l'utilisateur)** : la position du laser et le Hokuyo sont réalisés par
un autre membre du groupe. S2 ne touche donc **plus à l'URDF**. Les deux fichiers RViz sont conservés.

## Objectif
1. Une configuration RViz de soutenance, prête à ouvrir, avec `odom` comme Fixed Frame.
2. Plus de texte « TODO » dans la description des packages.

Points de la fiche de soutenance concernés :
- **D2** : modèle affiché avec Fixed Frame `odom`, arbre TF visible ;
- **D3** : ellipse visible dans RViz, qui grandit ;
- **D4** (préparation) : `/odometry/filtered` affiché ;
- **Q** : structure du package ;
- **Préparation** : « configuration RViz sauvegardée : modèle, TF, `/odom` et `/odometry/filtered` avec
  covariance affichée ».

## Analyse de l'existant
- `rviz/gopigo3.rviz` : Fixed Frame `base_footprint`, sans réglage de covariance ni vue enregistrée.
  `display.launch.py` l'utilise pour montrer le modèle seul, sans odométrie, donc sans repère `odom`.
- `CMakeLists.txt` installe déjà tout le dossier `rviz/`.
- `package.xml` (×2) et `setup.py` : `TODO: Package description`.
- `README.md` : le chemin de la commande RViz ne contient pas `pilote_GoPiGo3/`.
- `knowledge/stack.md` : indique que le PC n'a pas de workspace, alors que la fiche demande un workspace
  compilé sur le robot **et** sur le poste.

## Étapes
1. **`rviz/soutenance.rviz`** (nouveau) :
   - Fixed Frame `odom` ; vue de dessus (`TopDownOrtho`) ; grille à cases de 0,1 m ;
   - RobotModel sur `/robot_description` (Durability `Transient Local`) ;
   - TF, avec les noms des repères ;
   - Odometry « Odometrie » sur `/odom`, ellipse **violette** ;
   - Odometry « EKF » sur `/odometry/filtered`, ellipse **verte** ;
   - pour les deux : covariance de position affichée (Scale 2,45), covariance d'orientation masquée ;
   - « Odometrie » : historique conservé (`Keep` 100, une ellipse tous les 0,1 m) pour voir la croissance ;
   - « EKF » : dernière ellipse seule (`Keep` 1, tolérances 0). **Ajustement** : avec une tolérance de 0,1 m,
     RViz n'actualiserait pas l'ellipse robot arrêté, et son rétrécissement (D4) serait invisible.
2. **Descriptions** :
   - `gopigo3_description` : « Modèle URDF du GoPiGo3, affichage RViz2 et arbre TF. »
   - `gopigo3_driver` (`package.xml` et `setup.py`) : « Pilotage, odométrie avec covariance et trajectoires
     du GoPiGo3. »
3. **`README.md`**, section « Visualiser » : garder les deux commandes, en indiquant à quoi sert chacune :
   - **Visualisation du modèle seul** (sans robot, avec curseurs), qui ouvre `gopigo3.rviz` :
     `ros2 launch gopigo3_description display.launch.py`
   - **Robot réel** (`bringup` lancé sur le Pi), qui ouvre `soutenance.rviz`, avec le chemin corrigé :
     `rviz2 -d ~/ros2_ws/src/pilote_GoPiGo3/gopigo3_description/rviz/soutenance.rviz`
4. Relecture par `ros2-verificateur`, puis mise à jour des documents.

## Décisions à valider
- **D1 — Deux fichiers RViz** (confirmé par l'utilisateur) : `gopigo3.rviz` pour le modèle seul,
  `soutenance.rviz` pour le robot réel.
- **D2 — Échelle 2,45** : l'ellipse dessinée contient environ 95 % des arrivées possibles, comme sur la
  capture E4. Après 1 m, le demi-axe latéral affiché vaut 2,45 × 7,06 ≈ 17 cm, et non 7 cm.
- **D3 — Orientation masquée** : le cône d'incertitude du cap cacherait l'ellipse.

## Fichiers créés / modifiés
| Fichier | Modification |
|---|---|
| `gopigo3_description/rviz/soutenance.rviz` | nouveau |
| `gopigo3_description/package.xml` | description |
| `gopigo3_driver/package.xml`, `gopigo3_driver/setup.py` | description |
| `README.md` | deux commandes distinguées (modèle seul / robot réel), chemin corrigé |
| `knowledge/stack.md` | workspace compilé aussi sur le PC |
| `knowledge/taches.md` | S2 (état + journal) |

Non modifiés : `gopigo3.urdf.xacro` (partie Hokuyo), `rviz/gopigo3.rviz`, `display.launch.py`,
`CMakeLists.txt`, les nœuds.

## Commandes à lancer par l'utilisateur
PC — compiler :
```bash
cd ~/ros2_wc && source /opt/ros/jazzy/setup.bash && colcon build --symlink-install --packages-select gopigo3_description gopigo3_driver
```
Pi — compiler et lancer le robot :
```bash
cd ~/ros2_ws && colcon build --symlink-install --packages-select gopigo3_description gopigo3_driver && source install/setup.bash && ros2 launch gopigo3_driver bringup.launch.py
```
PC — ouvrir RViz :
```bash
source ~/ros2_wc/install/setup.bash && rviz2 -d ~/ros2_wc/src/pilote_GoPiGo3/gopigo3_description/rviz/soutenance.rviz
```
PC — arbre TF :
```bash
source /opt/ros/jazzy/setup.bash && ros2 run tf2_tools view_frames
```

## Critères de fin
- [ ] RViz s'ouvre sur `odom` : modèle complet, aucune erreur rouge sur RobotModel, TF et Odometrie.
- [ ] Le robot avance dans RViz dans le même sens que le robot réel.
- [ ] Les ellipses violettes grandissent sur 1 m, en travers du trajet.
- [ ] `view_frames` : `odom → base_footprint → base_link → {roues, roue folle, laser}`.
- [ ] `display.launch.py` fonctionne comme avant.

« EKF » reste vide tant que `/odometry/filtered` n'est pas publié : c'est normal.

## Impacts et risques
- **Dépend de S1** : sans les covariances de `/odom`, aucune ellipse ne s'affiche.
- Tant que la partie Hokuyo n'est pas intégrée, le laser reste dessiné au milieu du châssis.
- La fiche écrit `odom → base_link` ; notre arbre passe par `base_footprint` (projection au sol,
  convention courante). L'arbre est complet, mais il faut savoir l'expliquer.
