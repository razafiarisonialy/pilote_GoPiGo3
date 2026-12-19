# TACHE-01 — Description URDF et arbre TF

## Objectif
Écrire le modèle URDF/xacro du GoPiGo3 (Exercice 2, Q2–Q4), un launch de visualisation et
une config RViz2 (Exercice 3, Q5–Q7). Toutes les dimensions en **propriétés xacro** (aucune
valeur en dur dans les balises), **une seule macro** pour les deux roues. Arbre visé :
`base_footprint → base_link → {wheel_left, wheel_right, caster, laser}`.

## Analyse de l'existant
- `gopigo3_description` : ament_cmake, `CMakeLists.txt` minimal (find ament_cmake + lint). **Pas** de `urdf/ launch/ rviz/`. Dépendances OK (T0).
- Conventions : `knowledge/architecture.md` (joints + TF), `knowledge/stack.md` (REP-103/105), `knowledge/ros2-reference.md` (pattern xacro + refs T1).
- `examples/` : scripts moteurs, aucun URDF → non utile ici.
- Pi **sans écran** → la visualisation (jsp_gui + rviz) se fait sur le **PC** (voir décision D3).

## Étapes
1. `urdf/gopigo3.urdf.xacro` : propriétés, links, joints, **macro de roue**, laser.
2. `rviz/gopigo3.rviz` : Fixed Frame `base_footprint` ; Grid, RobotModel (`/robot_description`), TF, Odometry.
3. `launch/display.launch.py` : `robot_state_publisher` + `joint_state_publisher_gui` + `rviz2`.
4. `CMakeLists.txt` : `install(DIRECTORY urdf launch rviz DESTINATION share/${PROJECT_NAME})`.
5. Indiquer à l'utilisateur les commandes de vérification et de lancement.

## Contenu du modèle (spéc de la note)

**Links**
| Link | Géométrie visuelle |
|------|--------------------|
| base_footprint | aucune (repère au sol) |
| base_link | boîte châssis, centrée en (chassis_offset_x, 0, chassis_offset_z) ; même collision |
| wheel_left_link / wheel_right_link | cylindre (r=wheel_radius, L=wheel_width), axe sur y, **via une macro** |
| caster_link | sphère (r=caster_radius) |
| laser | boîte 5×5×7 cm |

**Joints**
| Joint | Type | Parent → enfant | Origine (xyz) | Axe |
|-------|------|-----------------|---------------|-----|
| base_footprint_joint | fixed | base_footprint → base_link | 0, 0, wheel_radius | — |
| wheel_left_joint | continuous | base_link → wheel_left_link | 0, +wheel_separation/2, 0 | 0 1 0 |
| wheel_right_joint | continuous | base_link → wheel_right_link | 0, −wheel_separation/2, 0 | 0 1 0 |
| caster_joint | fixed | base_link → caster_link | caster_offset_x, 0, (D2) | — |
| laser_joint | fixed | base_link → laser | laser_offset_x, 0, laser_offset_z | — |

## Décisions à valider

**D1 — Valeurs de départ des propriétés** (ordres de grandeur du sujet / `gopigo3.py`, **à ajuster par ta mesure réelle, Q2**) :
| Propriété | Valeur de départ |
|-----------|------------------|
| wheel_radius | 0.03325 |
| wheel_separation | 0.117 |
| wheel_width | 0.025 |
| chassis_length / width / height | 0.24 / 0.12 / 0.05 |
| chassis_offset_x / chassis_offset_z | 0.0 / 0.0 (à mesurer) |
| caster_offset_x | à mesurer (p. ex. −0.065) |
| caster_radius | 0.010 |
| laser_offset_x / laser_offset_z | à mesurer plus tard (séance 7) — départ 0.0 / 0.0 |

**D2 — Cote z de la roue folle (Q3)** : l'origine de `base_link` est à hauteur d'axe
(`wheel_radius` au-dessus du sol). Pour que la bille touche le sol :
`z_caster = caster_radius − wheel_radius` → en xacro `${caster_radius - wheel_radius}`.

**D3 — Visualisation avec un Pi sans écran** : `display.launch.py` lance des outils **GUI**
(jsp_gui, rviz2). Options :
- **(A, recommandée)** construire aussi `gopigo3_description` sur le **PC** (package purement
  descriptif, sans SPI) et lancer `display.launch.py` **sur le PC** — conforme à l'intention
  de la note, le plus simple.
- (B) lancer `robot_state_publisher` sur le Pi et `rviz2` sur le PC (sans jsp_gui) — mais alors
  pas de curseurs (Q5 demande justement de les manipuler).
→ je pars sur **(A)** sauf avis contraire.

## Fichiers créés / modifiés
- `gopigo3_description/urdf/gopigo3.urdf.xacro` — nouveau
- `gopigo3_description/rviz/gopigo3.rviz` — nouveau
- `gopigo3_description/launch/display.launch.py` — nouveau
- `gopigo3_description/CMakeLists.txt` — ajout `install(DIRECTORY ...)`
- `knowledge/taches.md` — T1 (état + journal), après réalisation

## Commandes à lancer par l'utilisateur (règle 5 — je n'exécute rien)

Vérifier le modèle sans ROS (PC, `liburdfdom-tools` déjà installé) :
```bash
cd ~/ros2_ws/src/gopigo3_description/urdf
xacro gopigo3.urdf.xacro > /tmp/g.urdf && check_urdf /tmp/g.urdf
```

Visualiser (PC, option A) :
```bash
cd ~/ros2_ws && colcon build --symlink-install && source install/setup.bash
ros2 launch gopigo3_description display.launch.py
ros2 run tf2_tools view_frames            # autre terminal : frames_*.pdf
ros2 run tf2_ros tf2_echo base_footprint laser
```

## Impacts et risques
- Création de trois fichiers + 2 lignes dans `CMakeLists.txt` ; aucun code de nœud, git non touché.
- Les cotes sont des **valeurs de départ** : Q2 (mesure robot) et l'étalonnage (T7) les ajusteront.
- Décision D3 impacte seulement **où** on lance la visualisation, pas le contenu des fichiers.
- Débloque T5 (le bringup réutilise l'URDF) ; indépendant de T2.

## Ajustement (Q2 — mesures CAO Onshape, 2026-12-19)

Cotes mesurées sur la CAO de l'utilisateur et reportées dans `urdf/gopigo3.urdf.xacro` :
| Propriété | Avant (ordre de grandeur) | Après (mesure CAO) |
|-----------|---------------------------|--------------------|
| chassis_length | 0.24 | **0.214** (plaque de base, 214,1 mm) |
| chassis_width  | 0.12 | **0.10** (plaque de base, ~100 mm) |

- `wheel_radius` (0.03325) et `wheel_separation` (0.117) **inchangés** : ils viennent de `gopigo3.py`
  (autoritatif pour la cinématique). La CAO donne un pneu Ø 59,7 mm (r 0.0298) — reconstruction
  approximative, **non retenue**.
- `caster_radius` (0.010) **confirmé** par la CAO (dôme de révolution, base ~20 mm).
- `wheel_width` (0.025), `chassis_height` (0.05), offsets : conservés (non mesurés proprement / dépendants de l'assemblage).
