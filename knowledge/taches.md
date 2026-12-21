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

## TP ellipse (CFDL4) — `ellipse_scripts/`

| Tâche | Objet | Fichiers cibles | Questions | État |
|-------|-------|-----------------|-----------|------|
| **E1** | Partie 1 : le robot sur un rail | `ellipse_scripts/etape1_rail.py` | Q3–Q6 | ✅ |
| **E2** | Partie 2 : le robot qui roule tout droit | `ellipse_scripts/etape2_ligne.py` | Q7–Q15 | ✅ |
| **E3** | Partie 3 : le cas général | `ellipse_scripts/covariance.py` | Q16–Q26 | ✅ |
| **E4** | Partie 4 : nœud odom_cov + RViz2 (et Partie 0) | `ellipse_scripts/odom_cov.py` | Q1–Q2, Q27–Q33, Q36–Q37 | ✅ |
| **E5** | Partie 5 (★) : confronter l'ellipse au ruban | `ellipse_scripts/essais_ruban.csv` | Q34–Q35 | 🔒 (essais robot en cours) |

## Soutenance (fiche étudiants CFDL)

| Tâche | Objet | Fichiers cibles | Points visés | État |
|-------|-------|-----------------|--------------|------|
| **S1** | Covariance dans `/odom` et arrêt propre | `covariance.py`, `odometry_node.py`, `driver_node.py`, `config/gopigo3.yaml` | D1, D3, Q | 🟡 (code écrit ; à vérifier sur le robot) |
| **S2** | Configuration RViz de soutenance, description des packages | `rviz/soutenance.rviz`, `package.xml`, `setup.py`, `README.md` | D2, D3, Q | 🟡 (réalisé ; à vérifier sur le robot) |
| **S3** | Hokuyo : position dans l'URDF et mesure avec covariance | — | D4 | 🟡 (réalisé par un autre membre du groupe) |
| **S4** | EKF `robot_localization` : fusion odométrie + Hokuyo, `/odometry/filtered` | — | D4 | 🟡 (réalisé par un autre membre du groupe) |
| **S5** | Un launch par démonstration (D1 à D3) | `launch/demo_ligne`, `d1_pilotage`, `d2_odometrie`, `d3_covariance` | D1, D2, D3, Q | 🟡 (réalisé ; à vérifier sur le robot) |
| **S7** | Speech de soutenance | `knowledge/soutenance-speech.md` | Q | 🟡 (texte écrit ; mesures et D4 à compléter) |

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
- 2026-12-19 — TP ellipse : scripts fournis copiés dans `ellipse_scripts/` (LISEZMOI.txt → README.md). E1 réalisée : `variance_pas_rail` (Q3) et `propager_rail` (Q4) dans `etape1_rail.py` ; réponses Q3/Q5/Q6 dans `plans/TACHE-E1-rail.md`.
- 2026-12-19 — E1 vérifiée par l'utilisateur (sortie conforme). E2 réalisée : `variance_rotation_pas` (Q8), `pas_trois_formules` (Q10), `pas_matrice` (Q13) dans `etape2_ligne.py` ; réponses papier dans `plans/TACHE-E2-ligne.md`.
- 2026-12-19 — E2 vérifiée par l'utilisateur (sortie conforme, `ellipse_ligne.png` produite) ; matplotlib ajouté dans `knowledge/stack.md` (`python3-matplotlib`).
- 2026-12-19 — E3 réalisée : `jacobiennes` (Q20, Q21, Q22 version exacte), `propager` (Q23), `covariance_ros` (Q24) dans `covariance.py` ; réponses papier dans `plans/TACHE-E3-cas-general.md`. À vérifier : `test_covariance.py` et `predictions.py`.
- 2026-12-19 — E3 vérifiée par l'utilisateur : `test_covariance.py` tous OK (Fu exacte), `predictions.py` conforme au plan.
- 2026-12-19 — E4 réalisée (code) : propagation (Q27) et `pose.covariance` (Q28) dans `odom_cov.py` ; lancement Pi (pilote + odom_cov) / PC (teleop + RViz2) noté dans `knowledge/stack.md` ; prédictions E1–E4 et réponses dans `plans/TACHE-E4-odom-cov.md`. Expériences E1–E4 à faire sur le robot.
- 2026-12-19 — E4 sur robot : E1 relevée (σx 0,72 cm, σy 7,44 cm, σθ 7,08° pour ~1,04 m) conforme au modèle ; E2 : covariance inchangée après l'arrêt ; E3 : rotation sur place → axes inchangés, σθ 5,72→5,99° ; E4 (L) : ellipse 5,9 × 19,0 cm allongée selon x, conforme qualitativement (trajet plus long que prévu). Q33 : σy 15,85 cm pour ~1,09 m (×2 confirmé). Reste : capture RViz2 (livrable), Partie 5 facultative. Piège noté : un pilote orphelin après coupure SSH doublait `/odom`.
- 2026-12-19 — Synthèse Q36–Q37 rédigée dans `plans/TACHE-E4-odom-cov.md`.
- 2026-12-19 — Capture RViz2 après E4 (trajet en L) réalisée par l'utilisateur : ellipses allongées selon y sur le 1er segment, selon x après le virage.
- 2026-12-19 — E5 : plan `plans/TACHE-E5-ruban.md` validé ; 5 essais au ruban à réaliser par l'utilisateur.
- 2026-12-19 — Fusion de `main` (T7 : `wheel_separation` 0,1156) dans `feat/tp-ellipse-odometrie` ; conflit de journal résolu (les deux blocs gardés). TP ellipse : `odom_cov` à lancer avec `entraxe:=0.1156` désormais (notes dans TACHE-E4 et TACHE-E5).
- 2026-12-22 — S1 (soutenance) : code écrit. `/odom` publie `pose.covariance` et `twist.covariance` (module `covariance.py`, paramètre `bruit` = 1e-4) ; `rclpy.try_shutdown()` dans le driver et l'odométrie. Contrôlé sur PC avec un faux `gopigo3` ; reste la vérification sur le robot (`plans/TACHE-S1-covariance-odom.md`).
- 2026-12-22 — S2 : plan ajusté (laser et Hokuyo confiés à un autre membre du groupe ; deux fichiers RViz conservés). S7 : speech écrit dans `knowledge/soutenance-speech.md`, partie D4 en trame.
- 2026-12-22 — S2 réalisée : `rviz/soutenance.rviz` (Fixed Frame `odom`, `/odom` en violet, `/odometry/filtered` en vert, ellipses à 95 %), descriptions des packages, README (modèle seul / robot réel). Contrôlée sur PC avec une odométrie simulée : chargement sans erreur, abonnements et arbre TF corrects ; aspect à l'écran à vérifier par l'utilisateur.
- 2026-12-22 — S5 réalisée : `demo_ligne.launch.py` (bringup, attente de 3 s, ligne droite) et `d1`, `d2`, `d3` ; `launch` et `launch_ros` déclarés ; README et speech complétés, sans rien enlever (demande de l'utilisateur). Contrôlée sur PC avec un faux `gopigo3` ; reste la vérification sur le robot.
- 2026-12-22 — S7 : fiche d'entraînement aux questions individuelles, `knowledge/soutenance-questions.md` (22 questions, commandes du jury) ; réponses sur la fusion et résultats de mesure à compléter.
