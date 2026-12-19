# TACHE-E1 — TP ellipse, Partie 1 : le robot sur un rail

## Objectif
Compléter `ellipse_scripts/etape1_rail.py` : `variance_pas_rail()` (Q3) et `propager_rail()` (Q4).
Réponses papier Q3, Q5, Q6 fournies à l'utilisateur pour la fiche de fin de séance.

## Analyse de l'existant
- `ellipse_scripts/etape1_rail.py` (fourni) : deux fonctions lèvent `NotImplementedError`,
  le `__main__` affiche le tableau des pas 1→40 (`BRUIT = 1e-4`, `PAS = 0.10`).
- `etape2_ligne.py` importe `etape1_rail.py` (README) → la Partie 2 en dépend.
- Script Python pur (`math`), hors ROS : pas de `setup.py`, `package.xml`, launch.

## Modèle (rappel du sujet)
- Une roue sur un pas ℓ : `var_roue = bruit × ℓ`.
- `Δs = (Δs_d + Δs_g)/2`, roues indépendantes (règles 1 et 2) :
  `var(Δs) = (var_roue + var_roue)/4 = bruit × ℓ / 2`.
- Ancienne erreur et erreur du pas indépendantes : `σx'² = σx² + var(Δs)`.

## Étapes
1. `variance_pas_rail(bruit, pas)` : `var_roue = bruit * pas` ; renvoyer `(var_roue + var_roue) / 4`.
2. `propager_rail(var_x, bruit, pas)` : renvoyer `var_x + variance_pas_rail(bruit, pas)`.
3. Ne rien toucher d'autre dans le fichier (marqueurs `>>> / <<<` conservés).

## Résultats obtenus (`python3 etape1_rail.py`)

| pas | distance | σx² (cm²) | σx (cm) |
|----:|---------:|----------:|--------:|
| 1  | 0.10 m | 0.050 | 0.224 |
| 2  | 0.20 m | 0.100 | 0.316 |
| 3  | 0.30 m | 0.150 | 0.387 |
| 4  | 0.40 m | 0.200 | 0.447 |
| 5  | 0.50 m | 0.250 | 0.500 |
| 10 | 1.00 m | 0.500 | 0.707 |
| 20 | 2.00 m | 1.000 | 1.000 |
| 40 | 4.00 m | 2.000 | 1.414 |

## Réponses papier (fiche)
- **Q3** : une roue sur 10 cm → `1e-4 × 0,1 = 1e-5 m² = 0,1 cm²` ; ajouté à x → `5e-6 m² = 0,05 cm²`.
- **Q5** : 8 m = 80 pas → `σx² = 4e-4 m² = 4 cm²`, `σx = 2 cm`. Quatre fois plus loin :
  variance ×4, écart-type ×2 seulement (croît en √distance).
- **Q6** : arrêté, `Δs_d = Δs_g = 0` → variance ajoutée nulle, `σx²` inchangé : le bruit
  est proportionnel à la distance parcourue par les roues, pas au temps.

## Fichiers créés / modifiés
- `ellipse_scripts/etape1_rail.py` — compléter Q3 et Q4
- `knowledge/taches.md` — section TP ellipse (E1 : état + journal), après réalisation

## Commandes à lancer par l'utilisateur
```bash
cd ~/ros2_ws/src/pilote_GoPiGo3/ellipse_scripts && python3 etape1_rail.py
```

## Impacts et risques
- Un seul fichier de code modifié ; aucune dépendance ajoutée ; git non touché.
- Débloque la Partie 2 (`etape2_ligne.py` réutilise ces fonctions).
