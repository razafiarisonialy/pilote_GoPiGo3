# TACHE-E4 — TP ellipse, Partie 4 : le nœud odom_cov et RViz2

## Objectif
Compléter `ellipse_scripts/odom_cov.py` : propagation dans `recevoir()` (Q27) et remplissage
de `sortie.pose.covariance` (Q28). Donner les commandes de lancement adaptées au projet
(Pi + PC) et les prédictions des expériences E1 à E4 (Q29 à Q33).
Inclut les réponses de la Partie 0 (Q1, Q2), qui portent sur le nœud pilote.

## Analyse de l'existant
- `odom_cov.py` (fourni) : nœud complet (paramètres `entraxe`, `bruit`, `saut_max` = 0,3 m ;
  abonné `/odom`, publie `/odom_cov`) ; deux blocs lèvent `NotImplementedError`.
  Un seul nœud dans le fichier (règle 4). Lancé en script (`python3 odom_cov.py`), comme le
  sujet : **pas** d'ajout dans `setup.py` (règle 13).
- `covariance.py` (E3, testé) fournit `propager`, `roues_depuis_odom`, `covariance_ros`.
- Nœud pilote : `odometry_node.py` publie `/odom` à 20 Hz (`frame_id` `odom`,
  `child_frame_id` `base_footprint`), **covariance laissée à zéro** ; lancé par
  `ros2 launch gopigo3_driver bringup.launch.py`. Le driver coupe les moteurs si aucun
  `/cmd_vel` depuis 0,5 s (`cmd_timeout`).
- Environnement (`knowledge/stack.md`) : le dépôt et les nœuds tournent sur le **Pi** ; le PC
  ne sert qu'à RViz2. `teleop_twist_keyboard` n'était pas installé sur le Pi (installé depuis par l'utilisateur).

## Étapes
1. `recevoir()` (Q27), dans le bloc `else` :
   ```
   ds_d, ds_g = roues_depuis_odom(self.pose_prec, pose, self.b)
   self.Sigma = propager(self.Sigma, self.pose_prec[2], ds_d, ds_g, self.b, self.bruit)
   ```
2. Q28 : `sortie.pose.covariance = covariance_ros(self.Sigma)`.
3. Ne rien toucher d'autre (marqueurs `>>> / <<<` conservés).
4. `knowledge/stack.md` : où tourne chaque élément du TP ellipse (odom_cov sur le Pi,
   teleop sur le Pi, RViz2 sur le PC).

## Commandes à lancer par l'utilisateur (adaptées : dépôt sur le Pi, RViz2 sur le PC)
Terminal 1 (Pi) — nœud pilote :
```bash
cd ~/ros2_ws && source install/setup.bash && ros2 launch gopigo3_driver bringup.launch.py
```
Terminal 2 (Pi) — propagation :
```bash
source /opt/ros/jazzy/setup.bash && cd ~/ros2_ws/src/pilote_GoPiGo3/ellipse_scripts && python3 odom_cov.py --ros-args -p entraxe:=0.117 -p bruit:=1e-4
```
Terminal 3 (Pi) — téléopération (installée sur le Pi le 2026-12-19 :
`sudo apt install ros-jazzy-teleop-twist-keyboard`) :
```bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
```
Terminal 4 (PC) : `rviz2`, configuré comme dans le sujet (Fixed Frame `odom`, Odometry sur
`/odom_cov`, Covariance → Position, Grid 0,1 m).
Lecture des valeurs : `ros2 topic echo /odom_cov --once --field pose.covariance` (cases 0, 7, 35).

Vigilance : maintenir la touche enfoncée dans teleop (le driver s'arrête après 0,5 s sans
commande) ; descendre la vitesse linéaire de 0,5 vers ~0,1 m/s (touche `x` : −10 % par appui).

## Prédictions (calculées avec `covariance.py`, bruit 1e-4, b = 0,117)

| Expérience | σx prédit | σy prédit | σθ prédit |
|---|---:|---:|---:|
| E1 : tout droit, 1 m | 0,71 cm | 6,98 cm | 6,93° |
| E2 : arrêt de 30 s après E1 | 0,71 cm | 6,98 cm | 6,93° |
| E3 : 50 cm puis 90° sur place | 0,52 cm | 2,47 cm | 5,33° |
| E4 : trajet en L | 14,45 cm | 7,02 cm | 10,02° |

(`predictions.py` donne « rotation seule » : 0,15 / 0,15 cm / 2,10° ; E3 du sujet commence
par 50 cm, d'où les valeurs ci-dessus.)

## Réponses papier (fiche)
- **Q1** : `/odom` à 20 Hz ; 1 m à 10 cm/s = 10 s → environ **200 messages**.
- **Q2** : les 36 cases de `pose.covariance` valent **0** : un filtre de fusion croirait la
  pose parfaitement connue et ignorerait tout autre capteur.
- **Q27** : le cap du **message précédent** (`self.pose_prec[2]`) : les jacobiennes sont
  évaluées avec le cap d'avant le pas, `φ = θ + Δθ/2` en part.
- **Q28** : si le saut dépasse 30 cm, `Σ` est remise à zéro (pas de propagation) : c'est le
  cas quand le nœud pilote redémarre et que l'odométrie revient à (0, 0).
- **Q29 (E1)** : ellipses de plus en plus allongées **en travers** du trajet (selon y) ;
  attendu σx ≈ 0,71 cm, σy ≈ 6,98 cm, σθ ≈ 6,93° ; demi-grand axe (Scale = 1) ≈ 7 cm = σy.
- **Q30 (E2)** : l'ellipse ne change pas (Δs = 0). Si elle grandissait, l'odométrie bougerait
  à l'arrêt (encodeurs qui dérivent, vibration) ou le modèle serait faux.
- **Q31 (E3)** : l'ellipse en (x, y) **ne tourne pas** avec le robot (pas de déplacement,
  Fp = I) et ne grossit presque pas (σx 0,50 → 0,52 cm, σy 2,467 → 2,472 cm, via le bruit
  des roues) ; c'est σθ qui augmente (4,90° → 5,33°).
- **Q32 (E4)** : après le virage, le robot avance selon y ; l'erreur de cap accumulée décale
  maintenant les pas **selon x** (perpendiculaire au pas) : σx passe de 0,7 à ~14,5 cm,
  l'ellipse s'allonge selon x et grossit (axes 4,6 × 15,4 cm).
- **Q33** : bruit ×4 → variances ×4 → écarts-types **×2** : après 1 m, σy ≈ 13,96 cm
  (σx ≈ 1,41 cm, σθ ≈ 13,85°).

## Fichiers créés / modifiés
- `ellipse_scripts/odom_cov.py` — compléter Q27 et Q28
- `knowledge/stack.md` — répartition Pi / PC pour le TP ellipse (teleop sur le Pi)
- `knowledge/taches.md` — E4 (état + journal), après réalisation

## Impacts et risques
- Un seul fichier de code modifié ; aucune dépendance ajoutée au projet ; git non touché.
- Le sujet lance odom_cov « sur le poste » ; ici le dépôt est sur le Pi, donc odom_cov tourne
  sur le Pi (même `ROS_DOMAIN_ID`, le PC voit `/odom_cov`).
- Relancer odom_cov remet Σ à zéro mais pas la pose ; redémarrer le pilote remet les deux
  (saut détecté).
- Robot réel requis pour la vérification (E1 à E4).
