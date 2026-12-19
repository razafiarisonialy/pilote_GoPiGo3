# TACHE-E2 — TP ellipse, Partie 2 : le robot qui roule tout droit

## Objectif
Compléter `ellipse_scripts/etape2_ligne.py` : `variance_rotation_pas()` (Q8),
`pas_trois_formules()` (Q10), `pas_matrice()` (Q13).
Réponses papier Q7, Q8, Q9, Q11, Q12, Q13, Q15 fournies pour la fiche ; Q14 après exécution.

## Analyse de l'existant
- `etape2_ligne.py` (fourni) : trois fonctions lèvent `NotImplementedError` ; le `__main__`
  affiche le tableau des 10 premiers pas, compare formules et matrices, puis (si `pas_matrice`
  est faite) l'influence du pas et la figure `ellipse_ligne.png` (Monte Carlo de `simulation.py`).
- Dépend de `etape1_rail.propager_rail` (E1, fait) et de `simulation.py` (fourni, non modifié).
- Imports déjà présents : `math`, `numpy as np`, `matplotlib`. Rien à ajouter.
- Pour Q15 : l'odométrie du pilote publie à 20 Hz (`config/gopigo3.yaml`, `rate: 20.0`).

## Modèle (rappel du sujet)
- `Δθ = (Δs_d − Δs_g)/b`, roues indépendantes de variance `bruit × ℓ` :
  `q_θ = (bruit·ℓ + bruit·ℓ)/b² = 2·bruit·ℓ/b²`.
- Trois formules (valeurs d'avant le pas) :
  `σy'² = σy² + a²σθ² + 2a·σyθ`, `σyθ' = σyθ + a·σθ²`, `σθ'² = σθ² + q_θ`.
- Matrices : `A = [[1, a], [0, 1]]`, `Q = [[0, 0], [0, q_θ]]`, `Σ' = A Σ Aᵀ + Q`.

## Étapes
1. `variance_rotation_pas(bruit, pas, b)` : `var_roue = bruit * pas` ; renvoyer `(var_roue + var_roue) / b**2`.
2. `pas_trois_formules(var_y, cov_yt, var_t, a, q_theta)` : calculer `n_var_y`, `n_cov_yt`,
   `n_var_t` avec les seules valeurs d'entrée, renvoyer `(n_var_y, n_cov_yt, n_var_t)`.
3. `pas_matrice(Sigma, a, q_theta)` : `A = np.array([[1.0, a], [0.0, 1.0]])`,
   `Q = np.array([[0.0, 0.0], [0.0, q_theta]])`, renvoyer `A @ Sigma @ A.T + Q`.
4. Ne rien toucher d'autre (marqueurs `>>> / <<<` conservés).

## Résultats obtenus (`python3 etape2_ligne.py`)
- `q_theta = 0.001461 rad2 (ecart-type 2.19 deg par pas)`.

| pas | σy² (cm²) | σyθ (cm·rad) | σθ² (rad²) | σy (cm) | σθ (deg) | ρ | écart matrice |
|----:|----------:|-------------:|-----------:|--------:|---------:|--:|--------------:|
| 1  | 0.0000  | 0.00000 | 0.001461 | 0.000 | 2.19 | nan  | 0.0e+00 |
| 2  | 0.1461  | 0.01461 | 0.002922 | 0.382 | 3.10 | 0.71 | 3.4e-21 |
| 3  | 0.7305  | 0.04383 | 0.004383 | 0.855 | 3.79 | 0.77 | 6.8e-20 |
| 4  | 2.0454  | 0.08766 | 0.005844 | 1.430 | 4.38 | 0.80 | 1.4e-19 |
| 5  | 4.3831  | 0.14610 | 0.007305 | 2.094 | 4.90 | 0.82 | 2.2e-19 |
| 10 | 41.6393 | 0.65746 | 0.014610 | 6.453 | 6.93 | 0.84 | 8.7e-19 |

- σy après 1 m : pas 10 cm → 6.45 cm ; 1 cm → 6.93 cm ; 1 mm → 6.97 cm.

| d (m) | σy calculé (cm) | σy simulé (cm) |
|------:|----------------:|---------------:|
| 0.25 | 0.87 | 0.89 |
| 0.50 | 2.46 | 2.50 |
| 0.75 | 4.53 | 4.54 |
| 1.00 | 6.97 | 6.96 |

- Figure : `ellipse_scripts/ellipse_ligne.png`.

## Réponses papier (fiche)
- **Q7** : pas 10 cm. θ = 5° : `Δs sinθ = 0,872 cm`, `Δs θ = 0,873 cm` (écart 0,1 %).
  θ = 30° : `5,000 cm` contre `5,236 cm` (écart 4,7 %). Erreur relative ≈ θ²/6 :
  raisonnable jusqu'à ~15° (1 %), donc tant que le robot va à peu près tout droit.
- **Q8** : `q_θ = 2 × 1e-4 × 0,1 / 0,117² = 1,461e-3 rad²`, écart-type `0,0382 rad ≈ 2,19°`.
- **Q9** : après le pas 1, σy² **est nul** : `y' = y + Δs·θ` utilise le cap d'avant le pas,
  connu exactement ; l'erreur du pas 1 ne touche que θ. Pas 1 : `σy² = 0`, `σyθ = 0`,
  `σθ² = q_θ = 1,461e-3 rad²`. Pas 2 : `σy² = a²q_θ = 1,461e-5 m² (0,146 cm²)`,
  `σyθ = a·q_θ = 1,461e-4 m·rad`, `σθ² = 2q_θ = 2,922e-3 rad²`.
- **Q11** (★) : avec σθ² déjà mis à jour, on compte `q_θ` du pas en cours dans y et σyθ :
  σy² et σyθ sont surestimés, l'ellipse **grossit** trop.
- **Q12** : après 1 m, `σy ≈ 6,45 cm` contre `σx ≈ 0,71 cm` (étape 1) : ~9 fois plus.
  `ρ ≈ +0,84` : positive, un cap dévié vers la gauche (θ > 0) entraîne un écart y > 0.
- **Q13** : écart matrice ≈ 0 : `A Σ Aᵀ + Q` développé donne exactement les trois formules ;
  seul l'arrondi flottant diffère.
- **Q14** : oui, les ellipses enveloppent l'essentiel des nuages gris ; σy calculé et simulé
  concordent à moins de 0,4 mm près (0,87/0,89 ; 2,46/2,50 ; 4,53/4,54 ; 6,97/6,96 cm).
  Quelques points sortent aux extrémités à 1 m : le vrai nuage se courbe en « banane »
  (x recule quand y grandit), ce que le modèle linéarisé ne représente pas.
  Ellipse allongée en travers : une petite erreur de cap décale chaque pas suivant
  latéralement, donc σy croît en d^1,5 alors que σx (erreur des roues seule) croît en √d.
- **Q15** : un pas plus court rapproche le calcul du mouvement continu (limite
  `σy² = 2·bruit·L³/(3b²)`, soit ≈ 6,98 cm à 1 m). Le nœud de la partie 4 propage à chaque
  message `/odom` : 20 Hz à 10 cm/s → pas de 5 mm, donc le cas proche de **1 mm**.

## Fichiers créés / modifiés
- `ellipse_scripts/etape2_ligne.py` — compléter Q8, Q10, Q13
- `knowledge/taches.md` — E2 (état + journal), après réalisation

## Commandes à lancer par l'utilisateur
```bash
cd ~/ros2_ws/src/pilote_GoPiGo3/ellipse_scripts && python3 etape2_ligne.py
```
Produit `ellipse_scripts/ellipse_ligne.png` (Q14).

## Impacts et risques
- Un seul fichier de code modifié ; aucune dépendance ajoutée ; git non touché.
- `ellipse_ligne.png` est un fichier généré dans `ellipse_scripts/` : à commiter ou non (ton choix).
- Valeurs simulées (Monte Carlo) approchées : seul l'ordre de grandeur est prévu ici.
