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

**Ajustement (fusion de `main`, T7)** : le pilote utilise désormais `wheel_separation` = 0,1156.
Pour toute nouvelle mesure, lancer `odom_cov.py` avec `-p entraxe:=0.1156` (même entraxe que
l'odométrie). Les résultats E1–E4 ci-dessous ont été relevés avec 0,117.

## Prédictions (calculées avec `covariance.py`, bruit 1e-4, b = 0,117)

| Expérience | σx prédit | σy prédit | σθ prédit |
|---|---:|---:|---:|
| E1 : tout droit, 1 m | 0,71 cm | 6,98 cm | 6,93° |
| E2 : arrêt de 30 s après E1 | 0,71 cm | 6,98 cm | 6,93° |
| E3 : 50 cm puis 90° sur place | 0,52 cm | 2,47 cm | 5,33° |
| E4 : trajet en L | 14,45 cm | 7,02 cm | 10,02° |

(`predictions.py` donne « rotation seule » : 0,15 / 0,15 cm / 2,10° ; E3 du sujet commence
par 50 cm, d'où les valeurs ci-dessus.)

## Résultats obtenus (robot réel)

| Expérience | cases 0 / 7 / 35 | σx lu | σy lu | σθ lu |
|---|---|---:|---:|---:|
| E1 : tout droit, ~1 m | 5,225e-5 / 5,535e-3 / 1,525e-2 | 0,72 cm | 7,44 cm | 7,08° |
| E2 : arrêt de 30 s après E1 | identiques à E1 | 0,72 cm | 7,44 cm | 7,08° |
| E3 : ~68 cm puis ~66° sur place | 3,347e-4 / 1,241e-3 / 1,093e-2 | 1,83 cm | 3,52 cm | 5,99° |
| E4 : trajet en L | 3,610e-2 / 3,615e-3 / 4,246e-2 | 19,0 cm | 6,01 cm | 11,81° |

- E1 : σθ² / 1,461e-2 ≈ 1,04 m parcourus ; prédiction recalculée pour 1,04 m :
  σx 0,72 cm, σy 7,44 cm (6,98 × 1,04^1,5), σθ 7,07° → concordance. ρ(y, θ) ≈ +0,87.
- E3 : cap de départ ≠ 0 (pose non remise à zéro) → ellipse inclinée ; comparer ses **axes**.
  Avant rotation : axes 0,58 × 3,92 cm, σθ 5,72° (≈ 0,68 m, prédit 0,58 × 3,91 cm, 5,71°).
  Après rotation : axes 0,60 × 3,92 cm, σθ 5,99° (Δσθ² = 9,8e-4 → rotation ≈ 66°).
  Q31 confirmé : l'ellipse ne tourne pas et ne grossit presque pas ; seul σθ augmente nettement.
- E4 : ellipse 5,9 × 19,0 cm allongée selon x (prédit 4,6 × 15,4 cm) : après le virage, l'erreur
  de cap décale les pas selon x (Q32 confirmé). Valeurs plus grandes que prédit : σθ² (4,25e-2
  contre 3,06e-2) indique un trajet plus long que 1 m + 90° + 1 m (second segment ≈ 1,3 m).
- Capture RViz2 après E4 (livrable) : `ellipse_scripts/rviz_E4_trajet_L.png` (Scale 2,45, vue de dessus).
- Q33 (bruit 4e-4, ~1,09 m) : cases 2,188e-4 / 2,511e-2 / 6,361e-2 → σx 1,48 cm, σy 15,85 cm,
  σθ 14,45°. Prédit pour 1,09 m : 1,48 cm, 15,84 cm, 14,45° → écarts-types ×2 confirmés.
- Incident de mise au point : deux pilotes lancés en même temps (un orphelin après une
  coupure SSH) publiaient sur `/odom` → covariance absurde (σθ² ≈ 6 rad²). Vérifier
  `ros2 topic info /odom` → `Publisher count: 1` avant chaque expérience.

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

## Synthèse (fiche)
- **Q36** : chaque pas ajoute l'erreur des roues, qui ne pèse sur la distance qu'en √d
  (σx = 0,71 cm après 1 m). Une petite erreur de cap dévie **tous les pas suivants sur le
  côté** : l'écart latéral cumule ces décalages et croît en d^1,5 (σy ≈ 7 cm après 1 m, 10 fois
  σx). L'ellipse s'étire donc perpendiculairement au déplacement. Elle ne rétrécit jamais :
  chaque pas **ajoute** une covariance positive (`Σ' = Fp Σ Fpᵀ + Fu Σu Fuᵀ`), aucun terme
  n'en retire ; au mieux, à l'arrêt, elle reste constante (E2).
- **Q37** : il faut une **mesure extérieure** de la pose, indépendante des roues, fusionnée
  par une étape de **correction** (filtre de Kalman étendu) : le gain de Kalman retire de
  l'incertitude, `Σ ← (I − K H) Σ`. Dans le fil rouge, le **LiDAR** (lien `laser` de l'URDF)
  recale le robot sur une carte ou des amers et fait rétrécir l'ellipse à chaque mesure ;
  une IMU n'aiderait que sur le cap. Lien avec Q2 : sans covariance publiée par le pilote,
  l'EKF croirait l'odométrie parfaite et ignorerait le LiDAR.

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
