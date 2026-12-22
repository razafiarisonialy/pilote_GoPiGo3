# TACHE-S5 — Soutenance : un fichier launch par démonstration

**État : à valider.** Rien n'est réalisé tant que ce plan n'est pas validé (règle 2).

**Validé et réalisé le 2026-12-22**, avec cet ajustement de l'utilisateur : dans les fichiers existants, on
ajoute sans rien enlever. Le speech garde donc ses commandes d'avance, et les launch s'y ajoutent. Reste la
vérification sur le robot.

**Ajustement (2026-12-22, demande de l'utilisateur)** : D1 montre aussi la rotation. `d1_pilotage.launch.py`
n'inclut plus `demo_ligne` : il lance `bringup`, puis enchaîne trois trajectoires, chacune démarrant à la fin de la
précédente : ligne de 0,5 m, un tour à gauche (`sens` = 1), un tour à droite (`sens` = -1). Nœuds inchangés.

## Objectif
Lancer chaque démonstration avec **une seule commande** sur le Pi, pour D1, D2 et D3. D4 est réalisée par un
autre membre du groupe.

Points de la fiche de soutenance concernés :
- **Préparation** : « un fichier launch par étape de démonstration, testé la veille » ;
- **D1** : « le robot avance de façon contrôlée (vitesse et distance définies) et s'arrête proprement » ;
- **Q** : « structure du package : `package.xml`, `setup.py`, fichier(s) launch ».

## Analyse de l'existant
- `bringup.launch.py` lance `robot_state_publisher`, le driver et l'odométrie. Il ne fait pas avancer le robot.
- `trajectoire` est lancé à part, avec ses paramètres en ligne de commande. Il attend le premier `/odom`, roule
  pendant `longueur / vitesse`, affiche un bilan puis s'arrête.
- L'odométrie et la covariance repartent de zéro à chaque lancement : relancer entre deux démonstrations
  suffit donc à repartir d'une ellipse nulle.
- `setup.py` installe déjà tous les `launch/*.launch.py`.
- `package.xml` (×2) : `launch` et `launch_ros` sont utilisés par les launch, mais pas déclarés.

## Fichiers launch
Tous dans `gopigo3_driver/launch/`, à lancer sur le Pi :

| Fichier | Ce qu'il fait |
|---|---|
| `demo_ligne.launch.py` | base commune : `bringup`, attente de 3 s, puis ligne droite ; argument `longueur` (défaut 1,0 m) |
| `d1_pilotage.launch.py` | `demo_ligne` avec `longueur` = 0,5 m |
| `d2_odometrie.launch.py` | `demo_ligne` avec `longueur` = 1,0 m |
| `d3_covariance.launch.py` | `demo_ligne` avec `longueur` = 1,0 m |

À la fin du trajet, `trajectoire` se termine, mais le driver et l'odométrie **restent actifs** : on peut
encore montrer RViz, l'arbre TF et la covariance. Ctrl-C arrête tout.

## Étapes
1. Créer `demo_ligne.launch.py` : inclusion de `bringup.launch.py`, puis `trajectoire` dans un `TimerAction`
   de 3 s, affichage du bilan à l'écran.
2. Créer les trois fichiers `d1`, `d2` et `d3`, qui incluent `demo_ligne` avec leur longueur.
3. `package.xml` (×2) : ajouter `<exec_depend>launch</exec_depend>` et `<exec_depend>launch_ros</exec_depend>`.
4. `README.md` : ajouter les trois commandes de démonstration.
5. `knowledge/soutenance-speech.md` : remplacer les commandes d'avance par ces launch.
6. Relecture par `ros2-verificateur`, puis mise à jour du suivi.

## Décisions à valider
- **D1 — Attente de 3 s avant de rouler** : la trajectoire est réglée en temps. Sans attente, elle pourrait
  démarrer avant que le driver soit prêt, et le robot ferait moins que la distance prévue.
- **D2 — RViz n'est pas dans ces launch** : le Pi n'a pas d'écran. RViz s'ouvre une fois sur le PC pendant
  l'installation et reste ouvert.
- **D3 — D2 et D3 font le même trajet**, dans deux fichiers séparés : la fiche en demande un par étape, et D3
  repart ainsi d'une ellipse nulle.
- **D4 — `launch` et `launch_ros` déclarés** dans les deux `package.xml`.

## Fichiers créés / modifiés
| Fichier | Modification |
|---|---|
| `gopigo3_driver/launch/demo_ligne.launch.py` | nouveau |
| `gopigo3_driver/launch/d1_pilotage.launch.py` | nouveau |
| `gopigo3_driver/launch/d2_odometrie.launch.py` | nouveau |
| `gopigo3_driver/launch/d3_covariance.launch.py` | nouveau |
| `gopigo3_driver/package.xml`, `gopigo3_description/package.xml` | dépendances launch |
| `README.md` | commandes de démonstration |
| `knowledge/stack.md` | dépendances d'exécution |
| `knowledge/soutenance-speech.md` | commandes |
| `knowledge/taches.md` | S5 (état + journal) |

Non modifiés : `bringup.launch.py`, `setup.py`, les nœuds, le YAML.

## Commandes à lancer par l'utilisateur
Pi — compiler (nouveaux fichiers installés) :
```bash
cd ~/ros2_ws && colcon build --symlink-install --packages-select gopigo3_description gopigo3_driver
```
Pi — une démonstration à la fois, robot sur sa marque, Ctrl-C avant la suivante :
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d1_pilotage.launch.py
```
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d2_odometrie.launch.py
```
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d3_covariance.launch.py
```
Entre deux démonstrations : replacer le robot, puis bouton **Reset** dans RViz pour effacer les anciennes
ellipses.

## Résultats attendus
Essayés sur un prototype hors projet, avec un faux robot :

| Launch | Roues à 172 deg/s pendant | Bilan attendu |
|---|---:|---|
| `d1` | 5 s | dx ≈ 0,5 m |
| `d2`, `d3` | 10 s | dx ≈ 1,0 m |

- Le robot démarre environ 3,5 s après la commande.
- Ctrl-C, pendant ou après le trajet : moteurs arrêtés, aucune erreur affichée.

## Critères de fin
- [ ] Chaque launch fait avancer le robot de la distance prévue, puis il s'arrête seul.
- [ ] `/odom` et l'ellipse restent disponibles après l'arrêt.
- [ ] Ctrl-C pendant le trajet arrête les roues, sans message d'erreur.
- [ ] Après relance, la position et l'ellipse repartent de zéro.

## Impacts et risques
- **Le robot roule tout seul 3 s après la commande** : dégager le passage avant d'appuyer sur Entrée, et garder
  la main sur Ctrl-C.
- **Ne pas lancer `bringup` en même temps** : deux drivers et deux odométries tourneraient ensemble.
- Une coupure de la connexion SSH peut laisser des nœuds actifs, comme pendant E4. Vérifier avant la
  soutenance que `ros2 topic info /odom` affiche `Publisher count: 1` une fois le launch lancé.
- D4 : pour rester cohérent, son fichier peut s'appeler `d4_fusion.launch.py` et inclure `demo_ligne`.
