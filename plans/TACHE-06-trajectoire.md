# TACHE-06 — Trajectoire scriptée

## Objectif
Nœud `trajectoire` (exécutable `trajectoire`) : parcours en boucle ouverte (ligne / rotation /
carré) via `/cmd_vel`, bilan odométrique à la fin, puis arrêt autonome. Couvre Q19. Sert à T7.

## Analyse de l'existant
- `/odom` publié par `gopigo3_odometry` (T4) ; `/cmd_vel` consommé par `gopigo3_driver` (T3).
- Lancé pendant que le **bringup** (T5) tourne, sur le Pi.
- `knowledge/ros2-reference.md` : nœud rclpy, abonnement/publication, timer.

## Étapes
1. Créer `gopigo3_driver/gopigo3_driver/trajectoire_node.py`.
2. Ajouter l'exécutable `trajectoire` dans `setup.py`.
3. Indiquer les commandes (bringup + lancement de la trajectoire).

## Conception du nœud

- **Paramètres** : `forme` (`ligne`), `longueur` 0.5, `vitesse` 0.10, `vitesse_ang` 0.5,
  `sens` 1, `tours` 2.0, `rate` 20.0.
- **Abonnement** `odom`, **publication** `cmd_vel`.
- **Segments** `(v, ω, durée)`, chacun suivi d'une **pause** `(0, 0, 0.5)` :
  - `ligne` : `(vitesse, 0, longueur/vitesse)` ;
  - `rotation` : `(0, sens·vitesse_ang, tours·2π/vitesse_ang)` ;
  - `carre` : 4×[ `(vitesse, 0, longueur/vitesse)`, pause, `(0, sens·vitesse_ang, (π/2)/vitesse_ang)`, pause ].
- **Départ** : au **premier** `/odom` → mémorise `(x0, y0, θ0)`, `prev_yaw=θ0`, `angle_cumule=0`,
  construit les segments, démarre le chrono.
- **Timer `rate`** : publie la commande du segment courant ; quand `écoulé ≥ durée`, segment suivant ;
  à la fin : publie une commande nulle, affiche le bilan, **arrête le nœud** (`rclpy.shutdown`).
- **À chaque `/odom`** (après départ) : `yaw = 2·atan2(qz, qw)` ; `angle_cumule += atan2(sin(yaw−prev_yaw), cos(yaw−prev_yaw))` ; `prev_yaw = yaw` ; mémorise `(x, y)`.

## Décisions à valider
- **D1 — angle cumulé (Q19)** : accumulation des écarts de lacet entre lectures `/odom` successives
  (pas de repliement) → p. ex. 720° pour 2 tours.
- **D2 — bilan (dx, dy) dans le repère de départ** :
  `dx = cos(θ0)(x−x0) + sin(θ0)(y−y0)`, `dy = −sin(θ0)(x−x0) + cos(θ0)(y−y0)`.
- **D3 — fin autonome** : commande nulle puis `rclpy.shutdown()` (garde `if fini: return` dans le timer).
- **D4 — lacet inline** dans le nœud (`2·atan2(qz, qw)`), sans ajouter de fonction à `cinematique.py`
  (hors spéc de la note).

## Fichiers créés / modifiés
- `gopigo3_driver/gopigo3_driver/trajectoire_node.py` — nouveau
- `gopigo3_driver/setup.py` — ajout exécutable `trajectoire = gopigo3_driver.trajectoire_node:main`
- `knowledge/taches.md` — T6 (état + journal), après réalisation

## Commandes à lancer par l'utilisateur (règle 5 — je n'exécute rien)
Bringup en route (T5), robot au sol et point de départ marqué (Attention du sujet) :
```bash
cd ~/ros2_ws && colcon build --symlink-install && source install/setup.bash
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=carre -p longueur:=0.5 -p sens:=1
```
Durée attendue d'un carré 0,5 m à 0,1 m/s et 0,5 rad/s, pauses comprises (Q19) :
`4·(0.5/0.1) + 4·((π/2)/0.5) + 8·0.5 ≈ 36,6 s`.

## Impacts et risques
- Un fichier nœud + une ligne `setup.py` ; git non touché.
- Boucle **ouverte** : pas d'asservissement ; la précision dépend de l'étalonnage (T7).
- Dépend de T3 (driver) et T4 (odométrie) en marche. Prépare directement T7.
