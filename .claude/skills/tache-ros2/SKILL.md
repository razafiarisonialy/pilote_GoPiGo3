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

## 3. Présenter la tâche (avant tout plan)
- Afficher à l'utilisateur **le titre et la description** de la tâche d'après la note :
  objectif, questions du sujet couvertes, fichiers cibles. **Ne pas écrire le plan** à ce stade.
- Enchaîner sur le plan seulement une fois la tâche présentée.

## 4. Plan + impacts → faire valider (règle 2 et 5)
- Écrire `plans/TACHE-xx-<nom>.md` : objectif, étapes, **fichiers créés/modifiés**,
  commandes que l'utilisateur devra lancer, risques. Limité à **cette** tâche.
- **Attendre la validation** de l'utilisateur avant de réaliser.

## 5. Réaliser
- Un nœud = un fichier (règle 4). Commentaires au strict nécessaire (règle 9).
- **Ne lancer aucune commande** : les indiquer à l'utilisateur (règle 5).

## 6. Relire / vérifier (règle 8)
- Relecture par l'agent `ros2-verificateur` : cohérence avec la spéc, conventions
  REP-103/105, un nœud par fichier, exécutables déclarés dans `setup.py`.

## 7. Propager la mise à jour (règle 12 — carte de propagation)

Après **toute** modification ou tout ajustement, parcourir cette carte et mettre à jour
les fichiers liés. Rien ne doit rester incohérent après la tâche.

| Si ça change… | Mettre à jour |
|---------------|---------------|
| Tâche terminée / avancée | `knowledge/taches.md` (état + journal) ; `README.md` si la liste change |
| Nouveau nœud / exécutable | `setup.py` (`console_scripts`) ; `package.xml` (deps) ; `launch/` ; `knowledge/architecture.md` |
| Nouveau fichier de données (urdf, rviz, yaml, launch) | `setup.py` `data_files` **ou** `CMakeLists.txt` `install(DIRECTORY)` |
| Paramètre / valeur (rayon, entraxe, défaut…) | code du nœud ; `config/gopigo3.yaml` ; `knowledge/gopigo3-api.md` ; `knowledge/architecture.md` |
| Topic / frame / nom de joint | nœuds concernés ; URDF ; `knowledge/architecture.md` |
| Environnement / déploiement | `knowledge/stack.md` ; plans concernés |
| Décision / ajustement d'un plan | `plans/TACHE-xx.md` + les lignes ci-dessus qui s'appliquent |

Vérifier ensuite la cohérence avec l'agent `ros2-verificateur`.
