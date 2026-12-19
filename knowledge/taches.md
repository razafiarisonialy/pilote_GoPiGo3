# Suivi des tâches

États : ⬜ à faire · 🟡 en cours · ✅ fait · 🔒 bloqué (robot requis)

| Tâche | Objet | Fichiers cibles | Questions | État |
|-------|-------|-----------------|-----------|------|
| **T0** | Workspace & packages : compléter `package.xml` (deps) des deux packages | `*/package.xml` | Q1 | ✅ |
| **T1** | Description URDF + arbre TF | `gopigo3_description/urdf/gopigo3.urdf.xacro`, `launch/display.launch.py`, `rviz/gopigo3.rviz` | Q2–Q7 | ✅ (code) |
| **T2** | Module cinématique (fonctions pures) | `gopigo3_driver/gopigo3_driver/cinematique.py` | Q8 | ✅ |
| **T3** | Nœud driver `/cmd_vel` → moteurs | `gopigo3_driver/gopigo3_driver/driver_node.py` + `setup.py` | Q9–Q12 | ✅ |
| **T4** | Odométrie : `integrer_odometrie` + nœud | `cinematique.py`, `gopigo3_driver/gopigo3_driver/odometry_node.py` + `setup.py` | Q13–Q16 | ✅ |
| **T5** | Launch bringup + config YAML | `gopigo3_driver/config/gopigo3.yaml`, `launch/bringup.launch.py` | Q17–Q18 | ✅ |
| **T6** | Nœud trajectoire scriptée | `gopigo3_driver/gopigo3_driver/trajectoire_node.py` + `setup.py` | Q19 | ✅ |
| **T7** | Étalonnage (rayon, entraxe, carré) | `config/gopigo3.yaml` + compte rendu | Q20–Q24 | ✅ (Q20–Q24 répondues ; entraxe → 0,1156 ; mesures carré réel à compléter) |

## Notes de dépendances

- T3, T4, T6 dépendent de **T2** (cinématique).
- T5 dépend de T1 (URDF), T3 et T4.
- T7 dépend du **robot réel** : mesures et étalonnage faits par l'utilisateur.

## Journal

- 2026-11-28 — Structure de pilotage mise en place (CLAUDE.md, knowledge/, skill, agents, plans/).
- 2026-11-28 — Ajout de `knowledge/ros2-reference.md` (patterns ROS 2 : nœud, launch, setup.py, URDF, TF).
- 2026-11-28 — T0 réalisée : dépendances ajoutées dans les deux `package.xml` (description en exec_depend, driver en depend).
- 2026-12-12 — T1 réalisée (code) : `urdf/gopigo3.urdf.xacro`, `rviz/gopigo3.rviz`, `launch/display.launch.py`, `install(DIRECTORY)` dans `CMakeLists.txt`. Reste côté utilisateur : mesures réelles (Q2) et réponses Q5–Q7.
- 2026-12-12 — T2 réalisée : `cinematique.py` (twist_vers_roues, roues_vers_twist, saturer, lacet_vers_quaternion). `integrer_odometrie` reste pour T4.
- 2026-12-12 — T3 réalisée : `driver_node.py` (/cmd_vel → moteurs, saturation deg/s, watchdog, arrêt+reset_all en finally) ; exécutable `driver` déclaré dans `setup.py`.
- 2026-12-12 — T4 réalisée : `integrer_odometrie` ajoutée à `cinematique.py` ; `odometry_node.py` (/odom + /joint_states + TF odom→base_footprint, horodatage unique) ; exécutable `odometry` dans `setup.py`.
- 2026-12-12 — T5 réalisée : `config/gopigo3.yaml` + `launch/bringup.launch.py` (rsp + driver + odometry) ; `launch/` et `config/` installés via `data_files` dans `setup.py`.
- 2026-12-12 — T6 réalisée : `trajectoire_node.py` (ligne/rotation/carre en boucle ouverte, bilan dx/dy + angle cumulé, arrêt autonome) ; exécutable `trajectoire` dans `setup.py`. Tout le code des nœuds est écrit (T2→T6).
- 2026-12-12 — T7 : fiche méthode d'étalonnage `knowledge/etalonnage-t7.md` (démarche, tableaux Q20–Q24, formules de correction). Mesures et compte rendu à faire sur le robot.
- 2026-12-19 — T1/Q2 : cotes mesurées sur la CAO Onshape reportées dans `urdf/gopigo3.urdf.xacro` — `chassis_length` 0.24→0.214, `chassis_width` 0.12→0.10 (plaque de base). Rayon/entraxe laissés à `gopigo3.py` (CAO plus petite, non retenue) ; `caster_radius` 0.010 confirmé. Voir ajustement dans `plans/TACHE-01-urdf.md`.
- 2026-12-19 — Ajout de `knowledge/mesures.md` : référence centrale des valeurs du projet (tableau Q2 « Votre mesure », paramètres YAML, constantes gopigo3.py). Référencé depuis `CLAUDE.md` et `README.md`.
- 2026-12-19 — Validation **live sur le robot** (`pi@raspi-200`, Ubuntu 24.04/Jazzy) : Q1 `colcon build` OK + `ros2 pkg list` affiche les 2 packages ; T1/Q3–Q4 `check_urdf` parse l'arbre `base_footprint → base_link → {caster, laser, wheel_left/right}` ; Q11 (sur cale) v>0 → les 2 roues avancent, ω>0 → rotation anti-horaire, watchdog « cmd_vel expiré » ~0,5 s après arrêt de la publication.
- 2026-12-19 — T7/Q20–Q21 : étalonnage live. Entraxe mesuré (rotation 2 tours ×2 sens, θodom/θréel = 0,988) → `wheel_separation` 0,117 → **0,1156** dans les 2 sections du YAML. Rayon **laissé à 0,03325** : les 3 mesures de la ligne 1 m étaient trop dispersées (1,00/1,15/1,18) pour un même mouvement (essai 1 ⇒ rayon déjà bon), correction +11 % non retenue. URDF (géométrie physique) et défauts des nœuds inchangés. Tableaux remplis dans `knowledge/etalonnage-t7.md` ; plan `plans/TACHE-07-etalonnage.md`. Reste Q22–Q24 (carré avant/après, synthèse).
- 2026-12-19 — T7/Q22–Q24 : réponses finales. Q22 : l'odométrie est proprioceptive → aveugle à ses propres erreurs (glissement, sol), elle peut annoncer un carré fermé alors que le robot a dérivé ; recalage = capteur extéroceptif (LiDAR + SLAM). Q23 (★) : erreur de cap sur un carré ∝ Δe/e → +5 mm d'entraxe ⇒ ~15°, cas réel ~1,4 mm ⇒ ~4° (cohérent avec θodom/θréel). Q24 : synthèse topics/params/TF des 3 nœuds + 2 limites de l'odométrie (dérive non bornée, proprioceptive). **Réapplication** après un reset git qui avait effacé Q20–Q21 (YAML/etalonnage-t7/mesures revenus à 0,117). Test carré Ex 11 : bilans odométrie relevés (0,117 et 0,1156) ; colonne « Réel » non mesurée au sol, à compléter. Questions Q1–Q24 traitées.
