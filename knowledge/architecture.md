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
| `robot_state_publisher` | (standard) | — | `/joint_states`, URDF | `/tf`, `/tf_static` |

`cinematique.py` n'est **pas** un nœud : fonctions pures (sans ROS ni gopigo3),
réutilisées par le driver, l'odométrie et la trajectoire.
`covariance.py` non plus : fonctions pures (numpy) qui propagent la covariance, utilisées par l'odométrie.

## Arbre TF

| Arc | Publié sur | Par |
|-----|-----------|-----|
| `odom → base_footprint` | /tf | `gopigo3_odometry` |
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
