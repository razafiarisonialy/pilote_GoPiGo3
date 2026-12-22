# TACHE-10 — Odométrie des roues prête pour la fusion (TP5/T10, Ex6, Q10–Q11)

## Objectif
Préparer `/odom` pour `ekf_node` : déclarer la covariance des **vitesses** des roues et
laisser l'EKF publier la TF `odom → base_footprint` (le nœud d'odométrie ne la publie plus
pendant la fusion). Couvre l'Exercice 6.

## Analyse de l'existant
`odometry_node.py` publie déjà `/odom` avec `twist.twist.linear.x` et `twist.twist.angular.z`
(les **vitesses** demandées par Ex6 sont donc présentes), et possède **déjà** un paramètre
`publish_tf` (défaut `True`). Manque : le remplissage de `twist.covariance`.

## Réalisation
Dans `odometry_node.py`, après avoir rempli le twist (bloc `if dt > 0:`), ajouter les trois
termes imposés par Ex6 (matrice 6×6 à plat, indices 0 / 7 / 35) :
```python
odom.twist.covariance[0]  = 1e-3   # var(vx)   (m/s)^2
odom.twist.covariance[7]  = 1e-4   # var(vy)   (m/s)^2
odom.twist.covariance[35] = 5e-2   # var(vyaw) (rad/s)^2
```
**TF** : aucun changement de code — `publish_tf` existe. Pendant la fusion, lancer l'odométrie
avec `-p publish_tf:=false` (c'est l'EKF qui publiera `odom → base_footprint`).

`pose.covariance` : **laissée à 0** car l'EKF ne fusionnera que les vitesses
(`odom0_config` = vitesses, cf. T11) → la pose de `/odom` n'est pas une entrée du filtre.

## Impacts (fichiers modifiés)
| Fichier | Modification |
|---|---|
| `gopigo3_driver/gopigo3_driver/odometry_node.py` | 3 lignes `twist.covariance[0/7/35]` |
| `knowledge/mesures.md` | note : covariance des vitesses `/odom` (var vx/vy/vyaw) |
| `knowledge/architecture.md` | préciser que la TF `odom→base_footprint` est coupée en mode fusion (EKF) |
| `knowledge/taches.md` | TP5/T10 + journal |

**Non modifié** : la logique d'odométrie, le défaut `publish_tf: true` (usage autonome conservé).

## Commandes (utilisateur)
```bash
cd ~/ros2_ws && colcon build --symlink-install --packages-select gopigo3_driver && source install/setup.bash
ros2 run gopigo3_driver odometry --ros-args -p publish_tf:=false
ros2 topic echo /odom --field twist.covariance    # indices 0,7,35 non nuls
```

## Décisions à valider
- Garder `pose.covariance` à 0 (pose non fusionnée) — recommandé.
- Valeurs de covariance des vitesses : fixées par le sujet (Ex6), reprises telles quelles.

## Vérification
Relecture `ros2-verificateur` : indices corrects (0, 7, 35), aucune régression du twist/pose,
TF toujours contrôlée par `publish_tf`.
