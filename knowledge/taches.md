# Suivi des tâches

États : ⬜ à faire · 🟡 en cours · ✅ fait · 🔒 bloqué (robot requis)

| Tâche | Objet | Fichiers cibles | Questions | État |
|-------|-------|-----------------|-----------|------|
| **T0** | Workspace & packages : compléter `package.xml` (deps) des deux packages | `*/package.xml` | Q1 | ✅ |
| **T1** | Description URDF + arbre TF | `gopigo3_description/urdf/gopigo3.urdf.xacro`, `launch/display.launch.py`, `rviz/gopigo3.rviz` | Q2–Q7 | ⬜ |
| **T2** | Module cinématique (fonctions pures) | `gopigo3_driver/gopigo3_driver/cinematique.py` | Q8 | ⬜ |
| **T3** | Nœud driver `/cmd_vel` → moteurs | `gopigo3_driver/gopigo3_driver/driver_node.py` + `setup.py` | Q9–Q12 | ⬜ |
| **T4** | Odométrie : `integrer_odometrie` + nœud | `cinematique.py`, `gopigo3_driver/gopigo3_driver/odometry_node.py` + `setup.py` | Q13–Q16 | ⬜ |
| **T5** | Launch bringup + config YAML | `gopigo3_driver/config/gopigo3.yaml`, `launch/bringup.launch.py` | Q17–Q18 | ⬜ |
| **T6** | Nœud trajectoire scriptée | `gopigo3_driver/gopigo3_driver/trajectoire_node.py` + `setup.py` | Q19 | ⬜ |
| **T7** | Étalonnage (rayon, entraxe, carré) | `config/gopigo3.yaml` + compte rendu | Q20–Q24 | 🔒 |

## Notes de dépendances

- T3, T4, T6 dépendent de **T2** (cinématique).
- T5 dépend de T1 (URDF), T3 et T4.
- T7 dépend du **robot réel** : mesures et étalonnage faits par l'utilisateur.

## Journal

- 2026-11-28 — Structure de pilotage mise en place (CLAUDE.md, knowledge/, skill, agents, plans/).
- 2026-11-28 — Ajout de `knowledge/ros2-reference.md` (patterns ROS 2 : nœud, launch, setup.py, URDF, TF).
- 2026-11-28 — T0 réalisée : dépendances ajoutées dans les deux `package.xml` (description en exec_depend, driver en depend).
