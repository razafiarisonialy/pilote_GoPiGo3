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

## TP CFDL5 — Localisation sur mur (Hokuyo + fusion EKF)

Sujet : `note/TP_CFDL5_localisation_mur_GoPiGo3 aude_ialy.md`. Plans : `plans/TACHE-08..12`.

| Tâche | Objet | Fichiers cibles | Questions | État |
|-------|-------|-----------------|-----------|------|
| **T8** | Repère `laser` dans l'URDF (x_laser, z) | `gopigo3_description/urdf/gopigo3.urdf.xacro` | Q4–Q5 | ✅ (code ; mesures robot à confirmer) |
| **T9** | Nœud `mesure_mur` → `/position_mur` (x, θ) | `gopigo3_driver/gopigo3_driver/mesure_mur.py` + `setup.py` | Q6–Q9 | ✅ (code ; Ex4–5 à faire sur robot) |
| **T10** | Odométrie prête fusion : `twist.covariance` + TF coupée | `gopigo3_driver/gopigo3_driver/odometry_node.py` | Q10–Q11 | ✅ (code) |
| **T11** | `ekf_mur.yaml` (robot_localization) | `gopigo3_driver/config/ekf_mur.yaml` | Q12–Q14 | ✅ (code ; valeurs à confirmer) |
| **T12** | Scripts d'essai (enregistreur + tracé) | `gopigo3_driver/gopigo3_driver/enregistre_essai.py`, `trace_essai.py` + `setup.py` | Ex8, annexes C–D | ✅ (code) |
| **T13** | Bonus (TP1 Ex3) : habillage meshes CAO Onshape dans l'URDF pour RViz2 | `gopigo3_description/urdf/gopigo3.urdf.xacro`, `meshes/`, `CMakeLists.txt` | TP1 « Pour aller plus loin » | ✅ (rendu RViz confirmé aligné) |

Dépendances TP5 : T9 dépend de T8 (x_laser) ; T11 dépend de T9 et T10 ; T12 dépend de T11.
Expériences (Ex8–9) et questions Q1–Q24 : relevés sur le robot réel (côté utilisateur).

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
- 2026-12-19 — TP5 : plans T8→T12 écrits (`plans/TACHE-08..12`) et validés. Objet : localisation sur mur (Hokuyo), mesure x/θ par ajustement de droite, fusion EKF `robot_localization`.
- 2026-12-19 — TP5/T8 réalisée (code) : repère `laser` déjà présent dans l'URDF → `laser_offset_x` 0,08 et `laser_offset_z` 0,07 (provisoires, à confirmer au mètre ruban, Q4). `mesures.md` mis à jour (source séance 5). Reste côté robot : mesure réelle + vérif RViz (Q5).
- 2026-12-19 — TP5/T8 affinée depuis la CAO Onshape (copie éditable) : plaque supérieure mesurée (centre repère assemblage X−33,4/Y26,1/Z107,8 ; dessus ~110 mm/sol), centre du vice en repère plaque X≈−27/Y≈−37, Hokuyo à droite. Estimation reportée dans l'URDF : `laser_offset_x` 0,05, ajout `laser_offset_y` −0,027, `laser_offset_z` 0,10 (joint origin mis à jour). **Provisoire** : sens avant et hauteur non confirmés (mass-props moteurs bloqué), à vérifier au ruban (Q4). `mesures.md` mis à jour.
- 2026-12-19 — TP5/T9 réalisée (code) : `mesure_mur.py` (annexe A complétée) — `np.polyfit(py,px,1)`, rejet par résidu (`residu_max`), `rho=a/√(1+b²)`, `theta=-atan(b)` (signe à confirmer Ex4/Q8), `x=D-rho-x_laser·cosθ`, message `PoseWithCovarianceStamped` sur `/position_mur` (cov[0]=var_x, cov[35]=var_theta, frame `odom`). Exécutable `mesure_mur` dans `setup.py` ; `python3-numpy` dans `package.xml` ; `architecture.md` mis à jour. `var_x/var_theta` restent 0 (réglés en Ex5).
- 2026-12-19 — TP5/T10 réalisée (code) : `odometry_node.py` remplit `twist.covariance` (idx 0/7/35 = 1e-3 / 1e-4 / 5e-2, valeurs Ex6) ; la TF `odom→base_footprint` se coupe via `publish_tf:=false` (déjà paramétrable). `mesures.md`/`architecture.md` mis à jour.
- 2026-12-19 — TP5/T11 réalisée (code) : `config/ekf_mur.yaml` (annexe B complétée) — `odom0_config` = vitesses (vx,vy,vyaw), `pose0_config` = x+yaw (pas y), `Q_X=5e-4`, `Q_Y=5e-4`, `Q_YAW=0.146`, `S0_YAW=0.01`, `base_link_frame=base_footprint`. Installé via `data_files` existant. Valeurs Q/S0 à confirmer avec relevé CFDL4/Ex5.
- 2026-12-19 — TP5/T12 réalisée (code) : `enregistre_essai.py` (annexe C, exécutable `enregistre_essai`) et `trace_essai.py` (annexe D, script poste matplotlib). TP5 : tout le code livrable est écrit (T8→T12) ; reste les relevés et questions Q1–Q24 sur le robot réel.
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
- 2026-12-22 — T13 (bonus TP1 Ex3) réalisée (code), branche `feat/tp5-rviz-meshes-onshape`. Export STL depuis Onshape via navigateur : corps `gopigo3_chassis.stl` (assemblage **sans les roues motrices** — Hub+Tire masqués ; Coarse, ~9 Mo) et `hokuyo.stl` (~81 Ko), déposés dans `gopigo3_description/meshes/`. URDF : `base_link` visuel = mesh châssis (collision box et cotes inchangées), roues motrices = cylindres (tournent), `caster_link` visuel sphère retiré (roue folle incluse dans le mesh, link/joint conservés), `laser` visuel = mesh Hokuyo. Meshes en **mètres**, déjà alignés (X=longueur, Y=largeur, Z=haut) → échelle 1, pas de rotation ; offsets de pose paramétrés (`base_mesh_xyz/rpy`, `laser_mesh_xyz/rpy`, 1re estimation) à affiner au 1er rendu RViz. `CMakeLists.txt` : `meshes` ajouté à `install(DIRECTORY)`. Arbre TF inchangé. Git géré par l'utilisateur.
- 2026-12-22 — T13 vérifiée (`ros2-verificateur` : aucun point bloquant) puis **rendu RViz confirmé aligné** par l'utilisateur avec les offsets de 1re estimation (`base_mesh_xyz` 0 0 −0,03325, `laser_mesh_xyz` 0 0 0). Propagation `README` (mention « maillages CAO »). T13 ✅.
- 2026-12-22 — T13 : à la demande de l'utilisateur, ancienne version (primitives) conservée dans `urdf/gopigo3_primitives.urdf.xacro` pour pouvoir rebasculer (commentaire croisé dans les deux URDF). `gopigo3.urdf.xacro` reste la version meshes par défaut ; switch = changer le nom de fichier dans `display.launch.py`. `urdf/` déjà installé (pas de changement `CMakeLists`).
- 2026-12-22 — T13 : RViz figé sur le PC à cause du mesh châssis trop lourd (179 k triangles). Mesh **décimé** (regroupement de sommets sur grille 2,5 mm, script stdlib) → **18 142 triangles / 0,91 Mo**, même nom de fichier et **boîte englobante inchangée** (alignement préservé). Aucune modif URDF/launch/CMake. Rebuild + relance → RViz fluide.
- 2026-12-22 — T13 : ajustements après nouveau rendu RViz (captures utilisateur). (1) Châssis décentré en Y (boîte englobante mesh Y[-41;91], centre +25 mm) → roue droite qui dépassait : `base_mesh_xyz` 0 0 −0,03325 → **0 −0,025 −0,03325** (corps centré sur les roues). (2) Hokuyo qui flottait (~23 mm au-dessus de la plaque, dessus plaque = mesh Z max 109,8 mm) et non tourné : `laser_offset_z` 0,10 → **0,077** (posé sur la plaque), rotation `laser_mesh_rpy` 0 0 0 → **0 0 π/2** (mesh visuel seul ; repère `laser` garde x avant). (3) Position avant-droite (cadre rouge) : `laser_offset_x` 0,05 → **0,07**, `laser_offset_y` −0,027 → **−0,03**. Synchronisés dans les 2 URDF (meshes + primitives). Propagation : `mesure_mur.py` `x_laser` 0,08 → **0,07** (cohérence avec l'URDF), `mesures.md` (3 cotes laser). Cotes x/y/z toujours provisoires (Q4) ; centrage Y et rotation = corrections géométriques fermes.
- 2026-12-22 — T13 : correction majeure après analyse des meshes STL (captures RViz : roues décalées, Hokuyo mal placé « renversant le calcul »). Analyse géométrique du mesh châssis : roues détectées (demi-largeur sym. 65,6 mm, bas près du sol) centrées à **X ≈ −47 mm**, plan de symétrie **Y ≈ +25,7 mm** (vérif croisée : `caster_offset_x` −0,065 cohérent avec roue folle arrière). Conclusion : `base_link` était 47 mm **en avant** du vrai axe → odométrie/TF et mesure mur faussées. Corrigé : `base_mesh_xyz` `0 -0.025 -0.03325` → **`0.047 -0.026 -0.03325`** (base_link posé sur l'axe réel ; les cylindres-roues retombent sur les roues du mesh). Répercussion sur la distance axe→Hokuyo : `laser_offset_x` 0,07 → **0,12** (2 URDF) et `mesure_mur.py` `x_laser` → **0,12** ; `mesures.md` à jour. Reste provisoire (position exacte Hokuyo à confirmer au ruban, Q4) ; `base_mesh` X/Y = correction géométrique ferme (axe réel).
- 2026-12-22 — T13 : suite correction axe, `chassis_offset_x` 0,0 → **0,030** (2 URDF) : `base_link` ayant reculé sur l'axe, la boîte-châssis (collision en version meshes, visuel en version primitives) était centrée sur l'axe ; recentrée sur l'enveloppe réelle (centre boîte englobante mesh X≈−17 mm = +30 mm devant l'axe). Relevé par `ros2-verificateur` (relecture : sinon RAS bloquant, cohérence 0,12 et géométrie d'axe validées).
- 2026-12-22 — T13 : calage Hokuyo après rendu RViz (il flottait et débordait). Mesure de l'empreinte de la plaque haute (sommets Z 105–111 mm, ~7800) : en repère base_link **X[−48 ; +76], Y[−50 ; +50] mm** → bord avant plaque = +76 mm (le +91 du mesh était une pièce basse, pas la plaque haute). Le Hokuyo à x=0,12 débordait de 44 mm → flottait. Reposé sur l'avant-droite de la plaque : `laser_offset_x` 0,12 → **0,045**, `laser_offset_y` −0,03 → **−0,02**, `laser_mesh_rpy` π/2 → **−π/2** (fenêtre vers l'avant, demandé). `mesure_mur.py` `x_laser` → **0,045** (2 URDF + nœud + mesures.md synchronisés). z=0,077 inchangé (= dessus de plaque). x_laser provisoire, à confirmer au ruban (Q4).
- 2026-12-22 — T13 : roues du mesh = doublon. Mesure STL : les pneus sont dans `gopigo3_chassis.stl` (centres base_link Y≈±53 mm, Z∈[7;66], touchent le sol) → l'export « Hub+Tire masqués » avait gardé « Include hidden instances » coché. Double roue avec les cylindres URDF (±58,5 mm) qui dépassent. **Décision (validée) : roues qui tournent** → cylindres conservés (valeurs autoritatives gopigo3.py, inchangées), et **ré-export du châssis SANS les roues** (même assemblage/origine, Hub+Tire masqués, « Include hidden instances » DÉCOCHÉ, STL Binary/Meter). URDF non modifié. À réception : re-décimation + revérif boîte englobante (base_mesh_xyz devrait rester valable).
- 2026-12-22 — T13 : roues retirées du mesh (le doc Onshape robot est en lecture seule → ré-export impossible via navigateur). Fait **directement sur le STL existant** : suppression des triangles des deux roues (r<42 mm autour de l'axe X=−47/Z=33,25, dans les bandes Y=78,5±14,5 et −27,7±14,5 mm). `gopigo3_chassis.stl` : 18 142 → 14 039 triangles. Boîte englobante après : X[−125,3;91,1] Y[−23,9;76,1] Z[13,5;109,8] — axe, plan de symétrie (≈25,7) et hauteur inchangés ⇒ `base_mesh_xyz` conservé ; `chassis_width`=0,10 = largeur du corps sans roues ⇒ boîte de collision inchangée. URDF non modifié ; les cylindres (±58,5, r=33,25) sont désormais les seules roues (elles tournent). Original restaurable via git.
- 2026-12-22 — T13 : orientation Hokuyo corrigée (avant/arrière inversés au rendu). La seule asymétrie du mesh `hokuyo.stl` est le connecteur sur +Y (Y max 27,8 mm). À `laser_mesh_rpy`=−π/2 ce +Y pointait vers l'avant → c'était l'arrière (connecteur) qui regardait devant. Demi-tour : `laser_mesh_rpy` −π/2 → **+π/2** (connecteur vers l'arrière, fenêtre de scan vers l'avant). `laser_joint` reste `rpy="0 0 0"` (repère laser inchangé, /scan non affecté).
- 2026-12-22 — S1 (soutenance) : code écrit. `/odom` publie `pose.covariance` et `twist.covariance` (module `covariance.py`, paramètre `bruit` = 1e-4) ; `rclpy.try_shutdown()` dans le driver et l'odométrie. Contrôlé sur PC avec un faux `gopigo3` ; reste la vérification sur le robot (`plans/TACHE-S1-covariance-odom.md`).
- 2026-12-22 — S2 : plan ajusté (laser et Hokuyo confiés à un autre membre du groupe ; deux fichiers RViz conservés). S7 : speech écrit dans `knowledge/soutenance-speech.md`, partie D4 en trame.
- 2026-12-22 — S2 réalisée : `rviz/soutenance.rviz` (Fixed Frame `odom`, `/odom` en violet, `/odometry/filtered` en vert, ellipses à 95 %), descriptions des packages, README (modèle seul / robot réel). Contrôlée sur PC avec une odométrie simulée : chargement sans erreur, abonnements et arbre TF corrects ; aspect à l'écran à vérifier par l'utilisateur.
- 2026-12-22 — S5 réalisée : `demo_ligne.launch.py` (bringup, attente de 3 s, ligne droite) et `d1`, `d2`, `d3` ; `launch` et `launch_ros` déclarés ; README et speech complétés, sans rien enlever (demande de l'utilisateur). Contrôlée sur PC avec un faux `gopigo3` ; reste la vérification sur le robot.
- 2026-12-22 — S7 : fiche d'entraînement aux questions individuelles, `knowledge/soutenance-questions.md` (22 questions, commandes du jury) ; réponses sur la fusion et résultats de mesure à compléter.
