# TACHE-E3 — TP ellipse, Partie 3 : le cas général

## Objectif
Compléter `ellipse_scripts/covariance.py` : `jacobiennes()` (Q20, Q21, Q22 ★),
`propager()` (Q23), `covariance_ros()` (Q24). Puis l'utilisateur lance
`test_covariance.py` (Q25) et `predictions.py` (Q26).
Réponses papier Q16 à Q19 et Q23 à Q25 fournies pour la fiche.

## Analyse de l'existant
- `covariance.py` (fourni, **à rendre**) : `modele()` et `roues_depuis_odom()` sont fournis ;
  `jacobiennes`, `propager`, `covariance_ros` lèvent `NotImplementedError`.
  `c = cos(phi)`, `s = sin(phi)` avec `phi = theta + dth/2` sont déjà calculés.
- `test_covariance.py` (non modifié) : formes, dérivées numériques (Fu exacte si écart < 1e-6,
  simplifiée acceptée si < 5e-3), arrêt, rotation sur place, marche arrière, ligne droite 1 m,
  caps 90° et 30°, `roues_depuis_odom`, indices de `covariance_ros`.
- `predictions.py` (non modifié) et `odom_cov.py` (Partie 4) importent `covariance.py`.
- Imports déjà présents : `math`, `numpy as np`. Rien à ajouter.

## Modèle (rappel du sujet)
`x' = x + Δs cosφ`, `y' = y + Δs sinφ`, `θ' = θ + Δθ`, `φ = θ + Δθ/2`.
`Σ' = Fp Σ Fpᵀ + Fu Σu Fuᵀ`, `Σu = diag(bruit|Δs_d|, bruit|Δs_g|)`.

## Étapes
1. `jacobiennes` (Q20, Q21 + Q22 ★, version exacte) :
   ```
   Fp = [[1, 0, -ds*s],
         [0, 1,  ds*c],
         [0, 0,  1   ]]
   k = ds / (2*b)
   Fu = [[c/2 - k*s, c/2 + k*s],
         [s/2 + k*c, s/2 - k*c],
         [1/b,       -1/b     ]]
   ```
   (sans Q22 : `k = 0`, version simplifiée du cours.)
2. `propager` (Q23) : `Fp, Fu = jacobiennes(theta, ds_d, ds_g, b)` ;
   `Sigma_u = np.diag([bruit*abs(ds_d), bruit*abs(ds_g)])` ;
   renvoyer `Fp @ Sigma @ Fp.T + Fu @ Sigma_u @ Fu.T`.
3. `covariance_ros` (Q24) : `C = np.diag([0, 0, petite, petite, petite, 0])` ;
   `i = [0, 1, 5]` ; `C[np.ix_(i, i)] = Sigma` ; renvoyer `C.flatten().tolist()`.
4. Ne rien toucher d'autre (marqueurs `>>> / <<<` conservés).

**Choix à valider :** Q22 est facultative. Je propose la **version exacte** (le test l'annonce
comme telle) ; la version simplifiée passe aussi les tests (écart Fu ≈ 3,7e-3 < 5e-3).

## Résultats obtenus
- `python3 test_covariance.py` → 16 lignes `[OK]`, puis `TOUS LES TESTS PASSENT`.
  Écart max Fp 5,3e-10 ; Fu (version exacte) 2,1e-10.
  1 m au cap 0 : σx = 0,707 cm ; σy = 6,979 cm ; σθ = 6,926°. Cap 30 : axes 0,71 et 6,98 cm.
- `python3 predictions.py` (bruit 1e-4, entraxe 0,117) :

| Situation | σx | σy | σθ | axes (1σ) |
|---|---:|---:|---:|---|
| Tout droit, 25 cm | 0.35 cm | 0.87 cm | 3.46° | 0.35 × 0.87 cm |
| Tout droit, 50 cm | 0.50 cm | 2.47 cm | 4.90° | 0.50 × 2.47 cm |
| Tout droit, 1 m | 0.71 cm | 6.98 cm | 6.93° | 0.71 × 6.98 cm |
| Rotation 90° sur place | 0.15 cm | 0.15 cm | 2.10° | 0.09 × 0.19 cm |
| Trajet en L | 14.45 cm | 7.02 cm | 10.02° | 4.56 × 15.40 cm |

## Réponses papier (fiche)
- **Q16** : cap 90°, pas 10 cm, δθ = 0,01 rad. Décalage perpendiculaire au pas :
  selon x `−Δs sinθ δθ = −0,1 × 1 × 0,01 = −1 mm` ; selon y `+Δs cosθ δθ = 0`
  (au second ordre, −0,005 mm). Dessin : le pas part vers le haut, penche vers la gauche (x < 0).
- **Q17** :
  `e_x' = e_x − Δs sinθ e_θ + (cosθ/2)(n_d + n_g)`
  `e_y' = e_y + Δs cosθ e_θ + (sinθ/2)(n_d + n_g)`
  `e_θ' = e_θ + (n_d − n_g)/b`
  Pour θ = 0 : `e_y' = e_y + Δs e_θ` (étape 2) et `e_x' = e_x + (n_d + n_g)/2` (étape 1).
- **Q18** : `Fp = [[1, 0, −Δs sinθ], [0, 1, Δs cosθ], [0, 0, 1]]`,
  `Fu = [[cosθ/2, cosθ/2], [sinθ/2, sinθ/2], [1/b, −1/b]]`. Pour θ = 0, le bloc (y, θ) de Fp
  est exactement `A = [[1, a], [0, 1]]` de la partie 2.
- **Q19** : θ = 0, `Σu = 1e-5 I`. Case x : `(1/4 + 1/4) × 1e-5 = 5e-6 m²` (0,05 cm²) = variance
  du pas de l'étape 1. Case θ : `(1/b² + 1/b²) × 1e-5 = 1,461e-3 rad²` = q_θ de l'étape 2.
- **Q23** : valeur absolue car une variance est toujours positive ; en marche arrière
  Δs < 0 et l'erreur des roues grandit quand même avec la distance parcourue.
- **Q24** : σx² en case 0, σy² en case 7, σθ² en case 35 (σxy : 1 et 6 ; σxθ : 5 et 30 ;
  σyθ : 11 et 31).
- **Q25** : « à l'arrêt » → Q6, le bruit dépend de la distance, pas du temps ;
  « rotation sur place » → Δs = 0, Fp = I : l'erreur de position n'est pas transportée,
  seule σθ grandit ; « cap 90 » → σx et σy s'échangent : l'ellipse tourne avec le cap et
  reste allongée en travers du trajet ; « cap 30 » → mêmes axes qu'au cap 0 : la taille de
  l'ellipse ne dépend pas de la direction, seulement de la distance.
- **Q26** : recopier les valeurs de `predictions.py` dans le tableau de la partie 4
  (lignes E1 = 1 m, E3, E4 ; E2 = mêmes valeurs que E1).

## Fichiers créés / modifiés
- `ellipse_scripts/covariance.py` — compléter Q20 à Q24
- `knowledge/taches.md` — E3 (état + journal), après réalisation

## Commandes à lancer par l'utilisateur
```bash
cd ~/ros2_ws/src/pilote_GoPiGo3/ellipse_scripts && python3 test_covariance.py
```
```bash
cd ~/ros2_ws/src/pilote_GoPiGo3/ellipse_scripts && python3 predictions.py
```

## Impacts et risques
- Un seul fichier de code modifié ; aucune dépendance ajoutée ; git non touché.
- `covariance.py` est le livrable à rendre et sert au nœud `odom_cov.py` (Partie 4).
