---
name: tache-ros2
description: Méthode imposée pour toute tâche du projet pilote_GoPiGo3 (ROS 2). Analyser l'existant, écrire un plan + impacts validé avant de coder, réaliser une seule tâche, relire, puis mettre à jour tous les fichiers concernés. Déclencher à chaque tâche de réalisation (URDF, nœud, launch, config, étalonnage).
---

# Méthode par tâche — pilote_GoPiGo3

Appliquer **à chaque tâche**. Ne jamais sauter l'étape de validation.

## 1. Analyser l'existant (règle 6)
- Lire le sujet concerné (`note/TP1_CFDL_GoPiGo3_sujet_v2.md`) et `knowledge/`.
- Lire le code déjà écrit et les exemples utiles (`examples/`).
- Prendre du recul : quelles dépendances, quels fichiers déjà en place.

## 2. Rechercher si besoin (règle 7)
- Recherche web pour l'API ROS 2 / conventions quand un point n'est pas certain
  (xacro, tf2_ros, messages, launch).

## 3. Plan + impacts → faire valider (règle 2 et 5)
- Écrire `plans/TACHE-xx-<nom>.md` : objectif, étapes, **fichiers créés/modifiés**,
  commandes que l'utilisateur devra lancer, risques. Limité à **cette** tâche.
- **Attendre la validation** de l'utilisateur avant de réaliser.

## 4. Réaliser
- Un nœud = un fichier (règle 4). Commentaires au strict nécessaire (règle 9).
- **Ne lancer aucune commande** : les indiquer à l'utilisateur (règle 5).

## 5. Relire / vérifier (règle 8)
- Relecture par l'agent `ros2-verificateur` : cohérence avec la spéc, conventions
  REP-103/105, un nœud par fichier, exécutables déclarés dans `setup.py`.

## 6. Mettre à jour le projet (règle « toujours à jour »)
- Répercuter la modification sur **tous** les fichiers concernés : `knowledge/taches.md`
  (état + journal), `knowledge/*` si une donnée change (API, archi), `README.md`,
  `setup.py`, `package.xml`. Rien ne doit rester incohérent après la tâche.
