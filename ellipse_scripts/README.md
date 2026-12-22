# CDFL - TP « Voir grandir l'ellipse de l'odometrie »

Ordre de travail (les numeros Qxx renvoient aux questions du sujet) :

| Partie | Fichier | A completer | Puis |
|---|---|---|---|
| 1 | `etape1_rail.py` | Q3, Q4 | `python3 etape1_rail.py` |
| 2 | `etape2_ligne.py` | Q8, Q10, Q13 | `python3 etape2_ligne.py` (necessite `etape1_rail.py` complete ; produit `ellipse_ligne.png`) |
| 3 | `covariance.py` | Q20, Q21 (Q22 facultative), Q23, Q24 | `python3 test_covariance.py` (tous les tests doivent passer), puis `python3 predictions.py` |
| 4 | `odom_cov.py` | Q27, Q28 | ROS 2 source, votre noeud pilote lance, puis la commande ci-dessous |
| 5 | `essais_ruban.csv` | remplir | `python3 analyse_ruban.py essais_ruban.csv` |

Partie 4 :

```bash
python3 odom_cov.py --ros-args -p entraxe:=0.117 -p bruit:=1e-4
```

(simulation TurtleBot3 : `-p entraxe:=0.287 -p use_sim_time:=true`)

Fichiers fournis a ne pas modifier : `simulation.py`, `test_covariance.py`,
`predictions.py`, `analyse_ruban.py`.

Tant qu'une fonction n'est pas ecrite, le script s'arrete sur
« NotImplementedError: Qxx : a completer » : c'est normal, completez la question Qxx.
