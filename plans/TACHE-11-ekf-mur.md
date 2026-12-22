# TACHE-11 — Fichier ekf_mur.yaml (TP5/T11, Ex7, Q12–Q14)

## Objectif
Compléter le fichier de configuration `ekf_mur.yaml` (squelette annexe B) qui fusionne les
vitesses des roues (`/odom`) et la mesure du mur (`/position_mur`) dans `ekf_node`.

## Analyse de l'existant
Aucun fichier EKF dans `gopigo3_driver/config/`. `setup.py` installe déjà `config/*.yaml`
(`data_files`), donc le nouveau fichier sera installé sans modifier `setup.py`.
`/odom` publie dans `odom` avec `child_frame_id = base_footprint` (nœud d'odométrie), et
`/position_mur` publie `frame_id = odom` (nœud `mesure_mur`, T9).

## Réalisation — fichier `gopigo3_driver/config/ekf_mur.yaml`
Repris de l'annexe B, avec les blancs remplis :

- **`odom0_config`** (vitesses des roues) : `vx`, `vy`, `vyaw` = `true`
  → `[F,F,F, F,F,F,  T,T,F, F,F,T,  F,F,F]`.
- **`pose0_config`** (`/position_mur`) : `x` = `true`, `y` = `false`, `yaw` = `true`
  → `[T,F,F, F,F,T,  F,F,F, F,F,F,  F,F,F]`. On **ne fusionne pas y** : le mur est identique
  sur toute sa longueur, il ne contient aucune information latérale (Q13).
- **`process_noise_covariance`** (dérivé de CFDL4, bruit 10⁻⁴ m²/m/roue, b = 0,117, v = 0,1 m/s) :
  - croissance par mètre : `σx² ≈ (1e-4+1e-4)/4 = 5e-5` m²/m ; `σθ² ≈ 2e-4/0,117² ≈ 1,46e-2` rad²/m ;
  - option `dynamic_process_noise_covariance: true` ⇒ le filtre ajoute `v·Q` par mètre ⇒ `Q = croissance/v` :
    **`Q_X = 5e-4`**, **`Q_YAW ≈ 0,146`** (vs défauts paquet 0,05 et 0,06 — cf. Q12) ;
  - **`Q_Y = 5e-4`** (même ordre que X ; y non mesuré, contraint surtout par `vy=0`) — **décision**.
- **`initial_estimate_covariance`** : **`S0_YAW = 0,01`** rad² (≈ (5,7°)²) pour couvrir l'erreur
  de cap initiale de quelques degrés, au lieu du 1e-9 « certain » (Q14).
- **Repères** : `base_link_frame: base_footprint` (au lieu de `base_link` de l'annexe) pour
  coller au `child_frame_id` de `/odom` du projet ; `world_frame: odom`, `publish_tf: true`
  (l'EKF publie `odom → base_footprint`). **Décision à valider.**

## Impacts (fichiers créés / modifiés)
| Fichier | Modification |
|---|---|
| `gopigo3_driver/config/ekf_mur.yaml` | **créé** (installé via `data_files` glob existant) |
| `knowledge/architecture.md` | `ekf_filter_node`, entrées `/odom` + `/position_mur`, sortie `/odometry/filtered`, TF EKF |
| `knowledge/mesures.md` | section « Fusion (TP5) » : `Q_X/Q_Y/Q_YAW`, `S0_YAW`, covariances |
| `knowledge/taches.md` | TP5/T11 + journal |

**Non ajouté** : `robot_localization` dans `package.xml` (paquet externe apt, lancé à la main) — réserve.

## Commandes (utilisateur)
```bash
sudo apt install ros-jazzy-robot-localization
cd ~/ros2_ws && colcon build --symlink-install --packages-select gopigo3_driver && source install/setup.bash
ros2 run gopigo3_driver odometry --ros-args -p publish_tf:=false
ros2 run gopigo3_driver mesure_mur
ros2 run robot_localization ekf_node --ros-args \
  --params-file install/gopigo3_driver/share/gopigo3_driver/config/ekf_mur.yaml
ros2 run tf2_tools view_frames      # un seul parent par repère
ros2 topic echo /odometry/filtered
```

## Décisions à valider
- `base_footprint` vs `base_link` comme `base_link_frame`.
- Valeurs `Q_Y`, `Q_YAW`, `S0_YAW` (à confirmer avec votre relevé CFDL4 et Ex5).

## Vérification
Relecture `ros2-verificateur` : matrices 15 (config) et 15×15 (covariances) bien dimensionnées,
cohérence des repères avec `/odom` et `/position_mur`.
