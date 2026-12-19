# T7 — Étalonnage (fiche méthode)

Travail **sur le robot réel** (Partie 4, Q20–Q24). Aucun code à écrire : on mesure, on calcule,
on met à jour `gopigo3_driver/config/gopigo3.yaml`, on remplit les tableaux pour le compte rendu.

## Préparation (Attention du sujet)
- Relancer le **bringup** (donc l'odométrie) **avant chaque série** de mesures.
- Marquer la position de départ au sol : ruban le long de l'axe des roues + un repère de direction.
- Garder la **même vitesse** pour tous les essais ; faire **au moins 2 essais** par configuration.
- Le sol, la charge de la batterie et le patinage au démarrage influencent les mesures.

> `wheel_radius` et `wheel_separation` doivent être corrigés dans les **deux** nœuds du YAML
> (`gopigo3_driver` et `gopigo3_odometry`).

## Exercice 9 — Rayon de roue (Q20)
Lancer trois fois :
```bash
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=ligne -p longueur:=1.0
```
Relever `dodom` (dx affiché par le nœud) et mesurer `dréel` au mètre ruban.

| Essai | dodom (m) | dréel (m) | dréel/dodom |
|:-:|:-:|:-:|:-:|
| 1 | 0,998 | 1,00 | 1,002 |
| 2 | 0,999 | 1,15 | 1,151 |
| 3 | 0,998 | 1,18 | 1,182 |
| Moyenne | 0,998 | 1,11 | 1,112 |

**Résultat (2026-12-19) :** `r_réel (calcul) = 0,03325 × 1,112 = 0,0370 m`, mais mesures trop
**dispersées** (1,00 → 1,18 pour un mouvement identique → erreur de mesure, pas le robot ;
l'essai 1 au ratio 1,00 indique un rayon déjà correct). Correction +11 % **non retenue** →
`wheel_radius` **laissé à 0,03325**. À refaire proprement (règle au sol, ±1 cm) si besoin.

**Correction :** `r_réel = r · (dréel / dodom)`. Reporter dans le YAML (`wheel_radius`).
**Q20 :** comparer `dréel` à `dodom` (et non à la longueur commandée de 1 m), car l'odométrie
et la mesure portent sur le **même** mouvement des roues.

## Exercice 10 — Entraxe (Q21)
Après relance du bringup **avec le rayon corrigé** :
```bash
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=rotation -p tours:=2.0 -p sens:=1
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=rotation -p tours:=2.0 -p sens:=-1
```
Relever `θodom` (angle cumulé affiché) et mesurer `θréel` (2 tours + écart final au rapporteur).

| Sens | θodom (°) | θréel (°) | θodom/θréel |
|:-:|:-:|:-:|:-:|
| Trigonométrique | 712,2 | 720 | 0,989 |
| Horaire | 711,0 | 720 | 0,988 |
| Moyenne | 711,6 | 720 | 0,988 |

**Résultat (2026-12-19) :** cap final ≈ 0° d'écart (2 tours exacts) → `θréel = 720°` ; le décalage
latéral de 2,25 cm est une **translation** (pivot non centré), pas une erreur d'angle.
`e_réel = 0,117 × 0,988 = 0,1156 m` → reporté dans `wheel_separation` (2 sections du YAML).

**Correction :** `e_réel = e · (θodom / θréel)`. Mettre à jour le YAML (`wheel_separation`).
**Q21 :** étalonner le **rayon avant l'entraxe**, car `θodom` dépend des distances de roue,
donc du rayon ; un rayon faux fausserait l'étalonnage de l'entraxe.

## Exercice 11 — Test du carré (Q22–Q23)
Carré de 0,5 m, dans les deux sens, avec les paramètres d'origine **puis** étalonnés :
```bash
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=carre -p longueur:=0.5 -p sens:=1
```
Mesurer l'écart position finale réelle / départ (Δx, Δy dans le repère de départ) et l'erreur de cap.

| Paramètres | Sens | Odométrie : dx, dy, θ | Réel : Δx, Δy, Δθ |
|:-:|:-:|:-:|:-:|
| gopigo3.py | Trigo | | |
| gopigo3.py | Horaire | | |
| Étalonnés | Trigo | | |
| Étalonnés | Horaire | | |

**Q22 :** l'odométrie annonce un carré presque fermé même si le robot réel ne revient pas au
départ, car elle **intègre les mêmes erreurs** que celles qui font dévier le robot (elle ne les
« voit » pas). Pour détecter cette erreur, il faut un **capteur extéroceptif** (LiDAR + SLAM,
suite du fil rouge).
**Q23 (★ facultatif) :** si l'entraxe du YAML dépasse de 5 mm l'entraxe réel, prédire par le
calcul l'erreur de cap réelle à la fin d'un carré (sens trigo) et comparer aux mesures.

## Synthèse (Q24)
Pour chacun des trois nœuds (`gopigo3_driver`, `gopigo3_odometry`, `trajectoire`) : topics
consommés/produits, paramètres, part de l'arbre TF. Puis les **deux limites** de l'odométrie
obtenue et le nœud du fil rouge qui y répondra.

## À rendre
Compte rendu (réponses, arbre TF `view_frames`, graphe `rqt_graph`, tableaux remplis) +
archive de `~/ros2_ws/src` avec le **YAML étalonné**.
