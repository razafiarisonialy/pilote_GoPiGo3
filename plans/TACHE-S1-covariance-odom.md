# TACHE-S1 — Soutenance : covariance dans /odom et arrêt propre

**État : validé et codé le 2026-12-22.** Reste la vérification sur le robot (critères de fin).

## Objectif
1. `gopigo3_odometry` publie `/odom` avec `pose.covariance` et `twist.covariance` remplies.
2. Ctrl-C arrête le driver et l'odométrie sans message d'erreur.

Points de la fiche de soutenance concernés :
- **D3** : « la covariance est renseignée dans `/odom` (matrice non nulle, symétrique, indices corrects) » ;
- **D1** : « le robot s'arrête proprement » ;
- **Q** : « bruits déclarés en paramètres ROS 2 » ;
- **D4** (préparation) : l'EKF a besoin de la covariance de la vitesse.

## Analyse de l'existant
- `odometry_node.py` : les 36 cases de `pose.covariance` et de `twist.covariance` valent 0.
- `ellipse_scripts/covariance.py` : `propager` et `covariance_ros` sont écrites et testées (E3), mais
  hors package. Le nœud `odom_cov` les utilise pour publier `/odom_cov`.
- `odometry_node.py` dispose déjà de `ds_d` et `ds_g` (encodeurs) : `roues_depuis_odom` est inutile ici.
- `driver_node.py` et `odometry_node.py` finissent par `rclpy.shutdown()`. Après Ctrl-C, le contexte est
  déjà fermé, d'où `RCLError: rcl_shutdown already called`. `odom_cov.py` utilise déjà
  `rclpy.try_shutdown()` ; `trajectoire_node.py` est protégé par `if rclpy.ok()`.

## Modèle
Pose (inchangé, E3) : `Σ' = Fp Σ Fpᵀ + Fu Σu Fuᵀ`, `Σu = diag(bruit·|Δs_d|, bruit·|Δs_g|)`.

Vitesse : `v = (Δs_d + Δs_g) / (2·dt)` et `ω = (Δs_d − Δs_g) / (e·dt)`, donc
```
J = (1/dt) · [[1/2, 1/2], [1/e, −1/e]]
Σ_vitesse = J Σu Jᵀ
```

| Matrice | Cases remplies | Autres cases de la diagonale |
|---|---|---|
| `pose.covariance` (x, y, lacet) | 0, 7, 35 et les croisées 1, 6, 5, 30, 11, 31 | `1e-6` (z, roulis, tangage) |
| `twist.covariance` (vx, ωz) | 0, 35 et les croisées 5, 30 | `1e-6` (vy, vz, ωx, ωy) |

À l'arrêt, `Σu = 0` : la variance de vx et ωz est maintenue à `1e-6` au minimum, car une variance nulle
annoncerait à l'EKF une mesure parfaite.

## Étapes
1. **`gopigo3_driver/gopigo3_driver/covariance.py`** (nouveau, fonctions pures, pas un nœud) :
   - `jacobiennes`, `propager`, `covariance_ros` reprises de `ellipse_scripts/covariance.py` ;
   - `covariance_vitesse(ds_d, ds_g, e, dt, bruit)` : renvoie les 36 cases de `twist.covariance`.
2. **`odometry_node.py`** :
   - paramètre `bruit` (défaut `1e-4` m) et `self.Sigma = np.zeros((3, 3))` au démarrage ;
   - dans `cb`, propager **avant** `integrer_odometrie`, donc avec le cap d'avant le pas :
     `self.Sigma = propager(self.Sigma, self.theta, ds_d, ds_g, self.e, self.bruit)` ;
   - `odom.pose.covariance = covariance_ros(self.Sigma)` ;
   - si `dt > 0`, `odom.twist.covariance = covariance_vitesse(...)`.
3. **`config/gopigo3.yaml`** : `bruit: 0.0001` dans la section `gopigo3_odometry`.
4. **`package.xml`** : `<depend>python3-numpy</depend>`.
5. **`driver_node.py` et `odometry_node.py`** : `rclpy.shutdown()` → `rclpy.try_shutdown()` dans `main`.
6. Relecture par `ros2-verificateur`, puis mise à jour des documents.

`setup.py` ne change pas : aucun nouvel exécutable, et le module est trouvé par `find_packages`.

## Décisions à valider
- **D1 — Calcul dans le nœud d'odométrie**, pas dans un nœud à part : la fiche demande la covariance dans
  `/odom`, et ce nœud a les distances de roue exactes.
- **D2 — Copie des trois fonctions** dans le package. `ellipse_scripts/` est un livrable de TP lancé hors
  package : il reste intact. Contrepartie : ces fonctions existent en deux endroits.
- **D3 — `bruit` = 1e-4**, valeur du TP. Les essais au ruban (E5) la confirmeront ou la corrigeront ; il
  suffira alors de changer le YAML.

## Fichiers créés / modifiés
| Fichier | Modification |
|---|---|
| `gopigo3_driver/gopigo3_driver/covariance.py` | nouveau |
| `gopigo3_driver/gopigo3_driver/odometry_node.py` | covariances, paramètre `bruit`, arrêt |
| `gopigo3_driver/gopigo3_driver/driver_node.py` | arrêt (1 ligne) |
| `gopigo3_driver/config/gopigo3.yaml` | `bruit` |
| `gopigo3_driver/package.xml` | dépendance `python3-numpy` |
| `knowledge/architecture.md` | module `covariance.py`, covariances de `/odom` |
| `knowledge/mesures.md` | paramètre `bruit` et sa justification |
| `knowledge/stack.md` | numpy dans les dépendances de `gopigo3_driver` |
| `knowledge/taches.md` | section Soutenance, S1 (état + journal) |

Non modifiés : `ellipse_scripts/`, URDF, RViz (S2), launch (S5), `trajectoire_node.py`.

## Commandes à lancer par l'utilisateur
Une fois le code récupéré sur le Pi.

Terminal 1 (Pi) — compiler et lancer :
```bash
cd ~/ros2_ws && colcon build --symlink-install --packages-select gopigo3_driver && source install/setup.bash && ros2 launch gopigo3_driver bringup.launch.py
```
Terminal 2 (Pi) — un seul nœud doit publier `/odom` (`Publisher count: 1`) :
```bash
ros2 topic info /odom
```
Avancer de 1 m, robot au sol :
```bash
source ~/ros2_ws/install/setup.bash && ros2 run gopigo3_driver trajectoire --ros-args -p forme:=ligne -p longueur:=1.0
```
Lire les covariances à l'arrivée :
```bash
ros2 topic echo /odom --once --full-length --field pose.covariance
```
```bash
ros2 topic echo /odom --once --full-length --field twist.covariance
```
Terminer par Ctrl-C dans le terminal 1.

## Résultats attendus
Calculés avec `bruit` = 1e-4, entraxe 0,1156, départ à (0, 0, 0) :

| Situation | Case 0 | Case 7 | Case 35 | σx | σy | σθ |
|---|---:|---:|---:|---:|---:|---:|
| Tout droit, 50 cm | 2,500e-5 | 6,236e-4 | 7,483e-3 | 0,50 cm | 2,50 cm | 4,96° |
| Tout droit, 1 m | 5,000e-5 | 4,989e-3 | 1,497e-2 | 0,71 cm | 7,06 cm | 7,01° |
| 1 m puis 90° sur place | 5,227e-5 | 4,991e-3 | 1,633e-2 | 0,72 cm | 7,06 cm | 7,32° |
| 1 m puis arrêt de 30 s | 5,000e-5 | 4,989e-3 | 1,497e-2 | 0,71 cm | 7,06 cm | 7,01° |

- Vitesse à 0,1 m/s et 20 Hz : case 0 ≈ 1,0e-4 (σv ≈ 1 cm/s), case 35 ≈ 3,0e-2 (σω ≈ 0,17 rad/s).
- Vitesse à l'arrêt : cases 0 et 35 = `1e-6`.
- Ctrl-C : roues arrêtées, pas de `RCLError`.

## Critères de fin
- [ ] `pose.covariance` : non nulle après déplacement, symétrique, cases 0, 7 et 35 proches du tableau.
- [ ] Covariance de la pose inchangée à l'arrêt.
- [ ] `twist.covariance` : jamais nulle sur la diagonale.
- [ ] `ros2 param get /gopigo3_odometry bruit` renvoie `0.0001`.
- [ ] Ctrl-C sans erreur, pour le driver et l'odométrie.

## Impacts et risques
- `/odom` garde son topic, sa pose et sa fréquence : la trajectoire et `odom_cov` fonctionnent comme avant.
- La distance réellement parcourue varie d'un essai à l'autre : comparer avec la distance lue dans `/odom`.
- La covariance repart de zéro à chaque redémarrage de l'odométrie, comme la pose.
- L'ellipse ne tient pas compte d'une erreur de rayon ou d'entraxe (biais) : l'écart de 4,5 cm de l'essai E5
  relève de l'étalonnage (S6), pas de cette tâche.
- **Git, avant tout commit depuis ce PC** : 32 fichiers y ont des fins de ligne Windows, dont
  `gopigo3.yaml`. Ce réglage évite de les enregistrer ainsi (à lancer par l'utilisateur) :
```bash
git config core.autocrlf input
```
