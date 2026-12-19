# TACHE-E5 — TP ellipse, Partie 5 (★ facultative) : confronter l'ellipse à la réalité

## Objectif
Vérifier si la taille de l'ellipse est réaliste : cinq trajets d'environ 1 m, arrivée estimée
(`/odom`) contre arrivée réelle (mètre ruban), puis `analyse_ruban.py`. Couvre Q34 et Q35.

## Analyse de l'existant
- `ellipse_scripts/essais_ruban.csv` : 5 lignes vides, colonnes `essai, x_odom, y_odom, x_reel,
  y_reel` (mètres, repère de départ : x en avant, y à gauche).
- `ellipse_scripts/analyse_ruban.py` (fourni, non modifié) : erreurs réel − odométrie, biais,
  écart-type `s_y`, σy prédit par `covariance.py` pour la distance moyenne, rapport `s_y/σy` et
  `bruit` qui expliquerait la dispersion (`bruit × rapport²`).
- Pas de code à écrire. Le pilote est lancé par `bringup.launch.py` ; redémarrer le pilote remet
  l'odométrie à zéro. Rayon / entraxe non encore étalonnés (T7) : un biais est possible.

## Étapes (utilisateur, sur le robot)
1. Marquer au sol le départ (centre de l'essieu) et la direction (ruban adhésif).
2. Pour chaque essai (×5) :
   - vérifier un seul pilote (`ros2 topic info /odom --no-daemon` → `Publisher count: 1`) ;
   - redémarrer le pilote (odométrie à zéro) ; placer le robot sur la marque ;
   - avancer ~1 m à 0,10 m/s (touche `i`), s'arrêter ;
   - relever `x_odom`, `y_odom` ;
   - mesurer au ruban `x_reel`, `y_reel` du centre de l'essieu dans le repère de départ.
3. M'envoyer les 5 relevés ; je remplis `essais_ruban.csv`.
4. Lancer `analyse_ruban.py` ; je rédige Q34 et Q35 à partir de la sortie.

## Fichiers créés / modifiés
- `ellipse_scripts/essais_ruban.csv` — les 5 relevés (données fournies par l'utilisateur)
- `plans/TACHE-E5-ruban.md` — résultats obtenus + réponses Q34, Q35
- `knowledge/taches.md` — E5 (état + journal)

## Commandes à lancer par l'utilisateur
Relancer le pilote avant chaque essai (Terminal 1) :
```bash
cd ~/ros2_ws && source install/setup.bash && ros2 launch gopigo3_driver bringup.launch.py
```
Arrivée estimée, après l'arrêt :
```bash
ros2 topic echo /odom nav_msgs/msg/Odometry --once --field pose.pose.position --no-daemon
```
Analyse :
```bash
cd ~/ros2_ws/src/pilote_GoPiGo3/ellipse_scripts && python3 analyse_ruban.py essais_ruban.csv
```

**Ajustement (fusion de `main`, T7)** : l'odométrie du pilote passe à `wheel_separation` =
0,1156 (rayon inchangé). Essais 1–2 relevés avec 0,117, essais 3–5 avec 0,1156 après rebuild.
Effet sur σy prédit ≈ 1 % (σy ∝ 1/b) : négligeable devant l'incertitude de 5 essais (~35 %).
Analyse avec l'entraxe étalonné :
```bash
cd ~/ros2_ws/src/pilote_GoPiGo3/ellipse_scripts && python3 analyse_ruban.py essais_ruban.csv 1e-4 0.1156
```

## Attendu
- σy prédit ≈ 7 cm pour 1 m (bruit 1e-4) ; σx ≈ 0,7 cm.
- Ellipse compatible si `s_y` est du même ordre que σy ; avec 5 essais, un écart-type n'est
  connu qu'à ~35 % près.

## Impacts et risques
- Aucun code modifié ; seul le CSV de données change. Git non touché.
- Mesure au ruban : précision ~0,5 cm, du même ordre que σx → `s_x` peu significatif.
- Biais (moyenne des erreurs ≠ 0) possible tant que T7 n'est pas fait : c'est l'écart-type qui
  sert à Q34.
