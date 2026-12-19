# TACHE-07 — Étalonnage rayon / entraxe (T7, Q20–Q21)

## Objectif
Reporter dans le projet les valeurs **effectives** issues de l'étalonnage sur le robot réel
(Exercices 9 et 10), en séparant bien la **géométrie physique** (URDF, inchangée) des
**paramètres d'odométrie** (YAML, corrigés).

## Mesures réalisées (robot réel, 2026-12-19)

### Exercice 9 — rayon (ligne 1 m, 3 essais)
| Essai | dodom (m) | dréel (m) | dréel/dodom |
|:-:|:-:|:-:|:-:|
| 1 | 0,998 | 1,00 | 1,002 |
| 2 | 0,999 | 1,15 | 1,151 |
| 3 | 0,998 | 1,18 | 1,182 |
| Moyenne | 0,998 | 1,11 | 1,112 |

`r_réel (calcul) = 0,03325 × 1,112 = 0,0370 m`.
**Réserve :** mesures très dispersées (1,00 → 1,18 pour un mouvement identique) → la dispersion
vient de la mesure manuelle, pas du robot. L'essai 1 (ratio 1,00) indique un rayon déjà correct.
Correction de +11 % non fiable → **rayon laissé à 0,03325** (décision ci-dessous).

### Exercice 10 — entraxe (rotation 2 tours, 2 sens)
| Sens | θodom (°) | θréel (°) | θodom/θréel |
|:-:|:-:|:-:|:-:|
| Trigo | 712,2 | 720 | 0,989 |
| Horaire | 711,0 | 720 | 0,988 |
| Moyenne | 711,6 | 720 | 0,988 |

Cap final ≈ 0° d'écart (2 tours exacts) → `θréel = 720°`. Le décalage latéral de 2,25 cm est
une **translation** (pivot non centré), pas une erreur d'angle → hors étalonnage.
`e_réel = 0,117 × 0,988 = 0,1156 m`.

## Décision (à valider)
- **Entraxe** : `wheel_separation` 0,117 → **0,1156 m** (résultat propre, ~−1,2 %).
- **Rayon** : **inchangé 0,03325 m** (mesure dispersée ; essai 1 le confirme ; l'entraxe a été
  mesuré avec ce rayon, donc rester cohérent). Refaire une mesure propre du rayon plus tard si besoin.

## Impacts (fichiers modifiés)
| Fichier | Modification |
|---|---|
| `gopigo3_driver/config/gopigo3.yaml` | `wheel_separation` → 0,1156 dans les **2 sections** (driver + odometry) ; rayon inchangé |
| `knowledge/mesures.md` | section Étalonnage (T7) : valeurs effectives + réserve rayon |
| `knowledge/etalonnage-t7.md` | remplir les tableaux Ex 9 et Ex 10 |
| `knowledge/taches.md` | T7 : statut + entrée de journal |

**Non modifiés (volontairement)** : `urdf/gopigo3.urdf.xacro` (géométrie physique = 117 mm,
pas l'effectif d'odométrie) ; défauts des nœuds (valeur nominale `gopigo3.py`, l'effectif vit
dans le YAML — conforme à la fiche) ; `gopigo3-api.md`, `architecture.md`, `ros2-reference.md`
(constantes firmware et formules génériques inchangées).

## Commandes (utilisateur) après report
```bash
cd ~/ros2_ws && colcon build --symlink-install --packages-select gopigo3_driver
# relancer le bringup, puis vérifier :
ros2 param get /gopigo3_odometry wheel_separation   # -> 0.1156
ros2 param get /gopigo3_driver wheel_separation
```

## Vérification
Relecture par `ros2-verificateur` : cohérence YAML ↔ mesures.md ↔ tables, URDF intact.
