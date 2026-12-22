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
| Décalage châssis `chassis_offset_x` | à mesurer | **0,0 m** | centré |
| Décalage châssis `chassis_offset_z` | à mesurer | **0,0 m** | centré |
| Roue folle `caster_offset_x` | à mesurer | **−0,065 m** | URDF (position exacte = assemblage) |
| Rayon bille `caster_radius` | ≈ 0,010 m | **0,010 m** | CAO (dôme, base ~20 mm) |
| Laser `laser_offset_x` | à mesurer (plus tard) | **0,0 m** | séance 7 |
| Laser `laser_offset_z` | à mesurer (plus tard) | **0,0 m** | séance 7 |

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
| `publish_tf` | `true` | odometry | diffuse `odom → base_footprint` |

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
