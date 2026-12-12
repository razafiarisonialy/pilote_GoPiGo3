# TACHE-03 — Nœud driver

## Objectif
Écrire le nœud `gopigo3_driver` (exécutable `driver`) : `/cmd_vel` → moteurs via la lib
`gopigo3`, avec saturation et watchdog. Déclarer l'exécutable dans `setup.py`. Couvre
l'Exercice 5 (Q9–Q12). Tourne **sur le Pi** (accès SPI).

## Analyse de l'existant
- `cinematique.py` (T2) fournit `twist_vers_roues` et `saturer`.
- `knowledge/gopigo3-api.md` : `GoPiGo3()`, `MOTOR_LEFT/RIGHT`, `set_motor_dps`, `reset_all`.
- `knowledge/ros2-reference.md` : nœud rclpy, paramètres, `setup.py console_scripts`.
- `setup.py` : `console_scripts` vide → à compléter.

## Étapes
1. Créer `gopigo3_driver/gopigo3_driver/driver_node.py`.
2. Ajouter l'exécutable dans `setup.py` : `driver = gopigo3_driver.driver_node:main`.
3. Indiquer les commandes (build + essais sur cale).

## Conception du nœud (spéc de la note)

- **Paramètres** (déclarés avec défauts) : `wheel_radius` 0.03325, `wheel_separation` 0.117,
  `max_wheel_speed` 600.0 (deg/s), `cmd_timeout` 0.5 (s), `watchdog_rate` 20.0 (Hz).
- **Ouverture** : `gpg = gopigo3.GoPiGo3()` ; **moteurs arrêtés au démarrage** (`set_motor_dps(…, 0)`).
- **Abonnement** `cmd_vel` → callback :
  1. `wd, wg = twist_vers_roues(v, w, r, e)` (rad/s) ;
  2. conversion en deg/s (`math.degrees`) ;
  3. `dps_d, dps_g = saturer(dps_d, dps_g, max_wheel_speed)` (même unité, deg/s) ;
  4. `set_motor_dps(MOTOR_RIGHT, dps_d)`, `set_motor_dps(MOTOR_LEFT, dps_g)` ;
  5. mémoriser l'instant de la commande, `en_mouvement = (dps ≠ 0)`.
- **Watchdog** (timer `watchdog_rate`) : si `en_mouvement` et `now − last_cmd > cmd_timeout`
  → `get_logger().warn(...)`, arrêt des deux moteurs, `en_mouvement = False`.
- **Arrêt** : `main` dans `try/finally` ; dans `finally` : arrêt moteurs puis `reset_all()`.

## Décisions à valider

- **D1 — unités/saturation** : `saturer` s'applique **en deg/s** (après conversion), cohérent
  avec `max_wheel_speed` (deg/s) et `set_motor_dps` (deg/s).
- **D2 — correspondance roues** : `twist_vers_roues` renvoie `(ωd, ωg)` = (droite, gauche)
  → `ωd → MOTOR_RIGHT`, `ωg → MOTOR_LEFT`. Vérifie Q11 (ω>0 ⇒ sens trigonométrique).
- **D3 — `import gopigo3`** en tête de fichier : la lib n'existe que sur le Pi ; on n'exécute rien ici.

## Fichiers créés / modifiés
- `gopigo3_driver/gopigo3_driver/driver_node.py` — nouveau
- `gopigo3_driver/setup.py` — ajout de l'exécutable `driver`
- `knowledge/taches.md` — T3 (état + journal), après réalisation

## Commandes à lancer par l'utilisateur (règle 5 — je n'exécute rien)
Robot **sur cale, roues dans le vide** ; terminal prêt pour Ctrl-C (Attention du sujet).
```bash
# Pi : rebuild (nouvel exécutable) puis lancement
cd ~/ros2_ws && colcon build --symlink-install && source install/setup.bash
ros2 run gopigo3_driver driver

# Autre terminal : essais (Q11)
ros2 topic pub --rate 10 /cmd_vel geometry_msgs/msg/Twist "{linear: {x: 0.1}}"
ros2 topic pub --once /cmd_vel geometry_msgs/msg/Twist "{angular: {z: 1.0}}"
```

## Impacts et risques
- Un fichier nœud + une ligne dans `setup.py` ; git non touché.
- Sécurité : moteurs à 0 au démarrage, watchdog, arrêt + `reset_all()` en `finally`.
- Dépend de `cinematique.py` (T2). Débloque les essais de T4/T5.
