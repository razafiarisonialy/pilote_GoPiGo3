# Architecture visée

```
 POSTE                                 RASPBERRY PI DU GOPIGO3
 trajectoire ── /cmd_vel ─────────────▶ gopigo3_driver ──── SPI ───▶ moteurs
                                        gopigo3_odometry ◀── SPI ──── encodeurs
 rviz2 ◀── /odom, /tf ──────────────────┤─▶ /odom, TF odom → base_footprint
                                        └─▶ /joint_states
 rviz2 ◀── /tf, /tf_static ───────────── robot_state_publisher (URDF)
```

## Nœuds (un fichier chacun — règle 4)

| Nœud (name) | Exécutable | Fichier | Consomme | Produit |
|-------------|-----------|---------|----------|---------|
| `gopigo3_driver` | `driver` | `driver_node.py` | `/cmd_vel` | — (commande les moteurs) |
| `gopigo3_odometry` | `odometry` | `odometry_node.py` | encodeurs (SPI) | `/odom`, `/joint_states`, TF `odom→base_footprint` |
| `trajectoire` | `trajectoire` | `trajectoire_node.py` | `/odom` | `/cmd_vel` |
| `urg_node` | `urg_node_driver` (paquet `urg_node`) | — | Hokuyo (USB) | `/scan` — D4 |
| `mesure_mur` | `mesure_mur` | `mesure_mur.py` | `/scan` (Hokuyo) | `/position_mur` (x, cap θ) — TP5 |
| `ekf_filter_node` | (robot_localization) | `config/ekf_mur.yaml` | `/odom` (vitesses), `/position_mur` (x, θ) | `/odometry/filtered`, TF `odom → base_footprint` — TP5 |
| `robot_state_publisher` | (standard) | — | `/joint_states`, URDF | `/tf`, `/tf_static` |

`cinematique.py` n'est **pas** un nœud : fonctions pures (sans ROS ni gopigo3),
réutilisées par le driver, l'odométrie et la trajectoire.
`covariance.py` non plus : fonctions pures (numpy) qui propagent la covariance, utilisées par l'odométrie.

### Fusion sur mur (TP5)

`d4_fusion.launch.py` lance l'ensemble : `demo_ligne`, `urg_node` (Hokuyo → `/scan`), `mesure_mur` (inactif au départ,
activé par `ros2 param set /mesure_mur actif true`) et l'EKF.

En mode fusion, `gopigo3_odometry` tourne avec `publish_tf:=false` (il ne publie plus la TF) :
c'est `ekf_filter_node` qui publie `odom → base_footprint` à partir des vitesses des roues
(`/odom`) et de la mesure du mur (`/position_mur`, x et θ ; y jamais fusionné). Config :
`config/ekf_mur.yaml`.

Outils d'essai (sur le **poste**, hors package ROS exécuté sur le robot) :

| Outil | Exécutable / lancement | Rôle |
|-------|-----------------------|------|
| `enregistre_essai` | `ros2 run gopigo3_driver enregistre_essai <fichier.csv>` | journalise `/odom` + `/odometry/filtered` en CSV |
| `trace_essai.py` | `python3 trace_essai.py <fichier.csv>` | trace x, y, cap et σ (matplotlib, dép. poste) |

## Arbre TF

| Arc | Publié sur | Par |
|-----|-----------|-----|
| `odom → base_footprint` | /tf | `gopigo3_odometry` (mode autonome) **ou** `ekf_filter_node` (mode fusion TP5) |
| `base_footprint → base_link` | /tf_static | robot_state_publisher (joint fixe) |
| `base_link → wheel_{left,right}_link` | /tf | robot_state_publisher (via /joint_states) |
| `base_link → caster_link` | /tf_static | robot_state_publisher (joint fixe) |
| `base_link → laser` | /tf_static | robot_state_publisher (joint fixe) |

## Modèle cinématique différentiel

- `v = r (ωd + ωg) / 2` ; `ω = r (ωd − ωg) / e` (r = rayon roue, e = entraxe).
- Twist : `linear.x = v` (m/s), `angular.z = ω` (rad/s), dans `base_link`.

## Odométrie discrète

- `Δs = (Δsd + Δsg)/2` ; `Δθ = (Δsd − Δsg)/e`.
- `x += Δs·cos(θ + Δθ/2)` ; `y += Δs·sin(θ + Δθ/2)` ; `θ += Δθ`.
- Covariance de la pose : `Σ' = Fp Σ Fpᵀ + Fu Σu Fuᵀ`, `Σu = diag(bruit·|Δsd|, bruit·|Δsg|)`,
  publiée dans `/odom` (`pose.covariance`) ; celle de `(v, ω)` dans `twist.covariance`.
- Quaternion d'une rotation θ autour de z : `(0, 0, sin(θ/2), cos(θ/2))`.
