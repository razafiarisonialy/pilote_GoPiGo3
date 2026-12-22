# Mesures et valeurs du projet

Référence **centrale** des valeurs importantes du GoPiGo3 : cotes du modèle, paramètres
cinématiques, réglages des nœuds. But : les repérer d'un coup d'œil et savoir **où** chacune
est utilisée. Toute modification d'une valeur se répercute ici **et** dans les fichiers listés
(voir carte de propagation, skill `tache-ros2`).

## Priorité des sources

1. **`gopigo3.py`** (firmware Dexter) — *autoritatif* pour la cinématique (rayon, entraxe) ;
   voir [gopigo3-api.md](gopigo3-api.md).
2. **Mesure CAO** (Onshape, Q2) — châssis et roue folle.
3. **Ordres de grandeur du sujet** — pour le reste, à affiner.
4. **Étalonnage T7** — ajuste le rayon/entraxe *effectifs* ; voir [etalonnage-t7.md](etalonnage-t7.md).

## Dimensions du modèle URDF (Q2)

Reportées dans [`urdf/gopigo3.urdf.xacro`](../gopigo3_description/urdf/gopigo3.urdf.xacro)
(propriétés xacro). « Votre mesure » = valeur retenue dans le projet.

| Grandeur (propriété xacro) | Ordre de grandeur (sujet) | **Votre mesure** | Source |
|---|---|---|---|
| Rayon de roue `wheel_radius` | 0,03325 m (gopigo3.py) | **0,03325 m** | gopigo3.py (CAO ≈ 0,0298, non retenue) |
| Entraxe `wheel_separation` | 0,117 m (gopigo3.py) | **0,117 m** | gopigo3.py |
| Largeur de roue `wheel_width` | ≈ 0,025 m | **0,025 m** | estimation |
| Châssis longueur `chassis_length` | ≈ 0,24 m | **0,214 m** | CAO (plaque de base, 214,1 mm) |
| Châssis largeur `chassis_width` | ≈ 0,12 m | **0,100 m** | CAO (plaque de base, ~100 mm) |
| Châssis hauteur `chassis_height` | ≈ 0,05 m | **0,05 m** | estimation (plaque seule = 4 mm) |
| Décalage châssis `chassis_offset_x` | à mesurer | **0,030 m** (vers l'avant) | mesh CAO `gopigo3_chassis.stl` (centre de la boîte englobante par rapport à l'axe des roues) |
| Décalage châssis `chassis_offset_z` | à mesurer | **0,0 m** | centré |
| Roue folle `caster_offset_x` | à mesurer | **0,090 m** (devant l'axe, côté batterie) | mesh CAO `gopigo3_chassis.stl` ; avant du robot = côté batterie (confirmé sur le robot avec `d1`) |
| Rayon bille `caster_radius` | ≈ 0,010 m | **0,010 m** | CAO (dôme, base ~20 mm) |
| Laser `laser_offset_x` (avant) | à mesurer (Q4) | **0,045 m** *(provisoire)* | Hokuyo posé sur l'avant de la plaque haute (bord à +76 mm/axe) ; **= `x_laser` du nœud** |
| Laser `laser_offset_y` (latéral) | à mesurer (Q4) | **−0,02 m** *(provisoire, à droite)* | sur la plaque haute (Y∈[−50;+50] mm) |
| Laser `laser_offset_z` (hauteur) | à mesurer (Q4) | **0,077 m** *(posé sur la plaque, mesh Z max 109,8 mm)* | calage rendu RViz (meshes) |

> Rappel : le rayon et l'entraxe **ne** viennent **pas** de la CAO (reconstruction approximative :
> pneu Ø 59,7 mm) mais de `gopigo3.py`, car le firmware pilote les moteurs avec ces valeurs.

## Paramètres cinématiques et driver

Dans [`config/gopigo3.yaml`](../gopigo3_driver/config/gopigo3.yaml) (lus par les nœuds).

| Paramètre | Valeur | Nœud(s) | Rôle |
|---|---|---|---|
| `wheel_radius` | 0,03325 m | driver, odometry | conversion roue ↔ twist |
| `wheel_separation` | 0,1156 m (étalonné ; nominal 0,117) | driver, odometry | idem (rotation) |
| `max_wheel_speed` | 600,0 deg/s | driver | saturation des consignes roue |
| `cmd_timeout` | 0,5 s | driver | watchdog `/cmd_vel` (arrêt si plus de consigne) |
| `watchdog_rate` | 20,0 Hz | driver | fréquence de vérification du watchdog |
| `bruit` | 1e-4 m | odometry | variance de l'erreur d'une roue par mètre parcouru (valeur du TP ellipse, à confronter aux essais au ruban E5) |
| `rate` | 20,0 Hz | odometry | fréquence de publication `/odom` + TF |
| `odom_frame` / `base_frame` | `odom` / `base_footprint` | odometry | repères de la TF d'odométrie |
| `publish_tf` | `true` | odometry | diffuse `odom → base_footprint` ; avec `bringup`, c'est l'argument de launch `publish_tf` qui décide (`false` dans D4) |

## Constantes firmware (`gopigo3.py`)

| Constante | Valeur | → SI |
|---|---|---|
| `WHEEL_DIAMETER` | 66,5 mm | rayon 0,03325 m |
| `WHEEL_BASE_WIDTH` | 117 mm | entraxe 0,117 m |

## Étalonnage (T7)

Valeurs **effectives** mesurées sur le robot réel (2026-12-19) et reportées dans
`config/gopigo3.yaml`. Démarche et tableaux détaillés : [etalonnage-t7.md](etalonnage-t7.md).

| Paramètre | Nominal (gopigo3.py) | Effectif (étalonné) | Méthode / réserve |
|---|---|---|---|
| `wheel_radius` | 0,03325 m | **0,03325 m** (inchangé) | ligne 1 m ×3 : mesures trop dispersées (essai 1 ⇒ rayon déjà bon), +11 % non retenu |
| `wheel_separation` | 0,117 m | **0,1156 m** | rotation 2 tours ×2 sens : θodom/θréel = 0,988 → e·0,988 |

## Fusion sur mur (TP5)

Valeurs du nœud `mesure_mur`, de la covariance `/odom` et de `config/ekf_mur.yaml`.
Détails et justifications : plans `TACHE-09..11`, sujet `note/TP_CFDL5_localisation_mur_GoPiGo3`.

| Grandeur | Valeur | Où | Origine / réserve |
|---|---|---|---|
| Covariance twist `/odom` : var(vx), var(vy), var(vyaw) | 1e-3, 1e-4, 5e-2 | `odometry_node.py` (idx 0, 7, 35) | imposée par le sujet (Ex6) |
| `var_x`, `var_theta` (mesure mur) | **0,0** *(à régler Ex5)* | `config/gopigo3.yaml` (section `mesure_mur`) | σ² mesuré robot immobile, 30 s |
| `distance_mur` | **2,50 m** *(à mesurer sur place)* | `config/gopigo3.yaml` (section `mesure_mur`) | axe des roues → mur, au départ, au mètre ruban |
| `x_laser` | **0,045 m** *(provisoire)* | `config/gopigo3.yaml` (section `mesure_mur`) | = `laser_offset_x` de l'URDF |
| `actif` | **false** | `config/gopigo3.yaml` (section `mesure_mur`) | activé à la main pendant D4 ; vaut `true` si le nœud est lancé sans le YAML |
| `serial_port`, `laser_frame_id` | `/dev/ttyACM0`, `laser` | `config/gopigo3.yaml` (section `urg_node`) | port USB du Hokuyo (à vérifier sur le Pi), repère de l'URDF |
| `Q_X`, `Q_Y`, `Q_YAW` (bruit process EKF) | 5e-4, 5e-4, **0,146** | `config/ekf_mur.yaml` | CFDL4 (10⁻⁴ m²/m/roue, b=0,117, v=0,1 ; dynamic → Q=croissance/v). Q_Y = choix |
| `S0_YAW` (σ² cap initial) | **0,01** rad² (≈(5,7°)²) | `config/ekf_mur.yaml` | erreur de cap initiale de quelques degrés (Q14) |
| Repère EKF `base_link_frame` | `base_footprint` | `config/ekf_mur.yaml` | = `child_frame_id` de `/odom` du projet |

> Le mur donne **x** et **θ**, jamais **y** (surface uniforme) : `pose0_config` fusionne x et yaw,
> pas y. `odom0_config` fusionne les **vitesses** des roues (vx, vy, vyaw).
