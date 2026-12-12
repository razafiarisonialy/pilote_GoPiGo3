# TACHE-02 — Module de cinématique

## Objectif
Écrire `cinematique.py` : **fonctions pures** (sans ROS ni `gopigo3`) du modèle différentiel,
réutilisées par le driver (T3), l'odométrie (T4) et la trajectoire (T6). Couvre l'Exercice 4 (Q8).

## Analyse de l'existant
- `gopigo3_driver/gopigo3_driver/` contient seulement `__init__.py` → le module est à créer.
- Modèle rappelé dans `knowledge/architecture.md` : `v = r(ωd+ωg)/2`, `ω = r(ωd−ωg)/e`.
- Module **importé** (pas un exécutable) → **aucun** changement dans `setup.py` ni `package.xml`.

## Étapes
1. Créer `gopigo3_driver/gopigo3_driver/cinematique.py` avec les 4 fonctions.
2. Donner à l'utilisateur la vérification Python de Q8.

## Contenu (signatures + formules)

```
twist_vers_roues(v, w, r, e) -> (wd, wg)
    wd = (v + w*e/2) / r
    wg = (v - w*e/2) / r

roues_vers_twist(wd, wg, r, e) -> (v, w)
    v = r*(wd + wg)/2
    w = r*(wd - wg)/e

saturer(wd, wg, w_max) -> (wd, wg)
    m = max(|wd|, |wg|)
    si m > w_max : k = w_max/m ; renvoyer (wd*k, wg*k)
    sinon        : renvoyer (wd, wg) inchangés

lacet_vers_quaternion(theta) -> (qx, qy, qz, qw)
    (0, 0, sin(theta/2), cos(theta/2))
```

- Dérivation (Q8) : de `v = r(ωd+ωg)/2` et `ω = r(ωd−ωg)/e`, on tire
  `ωd+ωg = 2v/r` et `ωd−ωg = ωe/r`, d'où les expressions ci-dessus.
- `integrer_odometrie(...)` **n'est pas** dans ce lot : elle appartient à T4 (Exercice 6).

## Fichiers créés / modifiés
- `gopigo3_driver/gopigo3_driver/cinematique.py` — nouveau
- `knowledge/taches.md` — T2 (état + journal), après réalisation

## Commandes à lancer par l'utilisateur (règle 5 — je n'exécute rien)
Vérification de Q8 dans un interpréteur Python (pas besoin de ROS) :
```bash
cd ~/ros2_ws/src/gopigo3_driver/gopigo3_driver
python3 -c "import cinematique as c; \
print(c.twist_vers_roues(0.1, 0.0, 0.03325, 0.117)); \
print(c.twist_vers_roues(0.0, 1.0, 0.03325, 0.117)); \
print(c.roues_vers_twist(*c.twist_vers_roues(0.1, 0.0, 0.03325, 0.117), 0.03325, 0.117))"
```
Attendu : `(≈3.008, ≈3.008)`, puis `(≈1.759, ≈-1.759)`, puis `(≈0.1, ≈0.0)`.

## Impacts et risques
- Un seul fichier créé ; pas de nœud, pas de dépendance, git non touché.
- Module **pur** (imports : `math` uniquement) → testable hors ROS, réutilisable par T3/T4/T6.
- Débloque T3 (driver) et T4 (odométrie).
