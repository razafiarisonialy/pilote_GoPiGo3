# TACHE-12 — Scripts d'essai : enregistreur + tracé (TP5/T12, Ex8, annexes C et D)

## Objectif
Ajouter les deux outils de la partie 4, fournis **complets** dans les annexes C et D :
- `enregistre_essai.py` : enregistre `/odom` et `/odometry/filtered` dans un CSV ;
- `trace_essai.py` : trace x, y, cap et σ à partir du CSV (matplotlib).

## Analyse de l'existant
Aucun des deux fichiers n'existe. Ils tournent **sur le poste** (pas sur le robot).
Repris tels quels de la note (règle 13 : rien ajouté, rien retiré).

## Réalisation
- `gopigo3_driver/gopigo3_driver/enregistre_essai.py` : nœud (annexe C) souscrivant `/odom`
  et `/odometry/filtered`, écriture CSV. Déclaré comme exécutable (il a un `main(argv)`).
- `gopigo3_driver/trace_essai.py` : script matplotlib pur (annexe D), lancé via
  `python3 trace_essai.py essai.csv`. Placé à la racine du paquet (ce n'est pas un nœud ROS).
  **Décision** : racine du paquet vs dossier `scripts/`, et exécutable console ou simple script.

## Impacts (fichiers créés / modifiés)
| Fichier | Modification |
|---|---|
| `gopigo3_driver/gopigo3_driver/enregistre_essai.py` | **créé** (annexe C) |
| `gopigo3_driver/trace_essai.py` | **créé** (annexe D) |
| `gopigo3_driver/setup.py` | `console_scripts` : `enregistre_essai = gopigo3_driver.enregistre_essai:main` |
| `knowledge/architecture.md` | section « outils d'essai (poste) » |
| `knowledge/taches.md` | TP5/T12 + journal ; clôture TP5 |
| `README.md` | si la liste des nœuds/outils change |

**Non ajouté** : `matplotlib` dans `package.xml` (dépendance poste non ROS ; signalée dans le README).

## Commandes (utilisateur)
```bash
cd ~/ros2_ws && colcon build --symlink-install --packages-select gopigo3_driver && source install/setup.bash
# pendant un essai (poste) :
ros2 run gopigo3_driver enregistre_essai essai_E2.csv
# après l'essai :
python3 ~/ros2_ws/src/gopigo3_driver/trace_essai.py essai_E2.csv
```

## Décisions à valider
- Emplacement de `trace_essai.py` (racine paquet) et absence de console_script pour lui.

## Vérification
Relecture `ros2-verificateur` : fichiers conformes aux annexes, exécutable `enregistre_essai`
déclaré, aucun import manquant.
