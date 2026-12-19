# pilote_GoPiGo3 — Contrat de travail

Nœud pilote du GoPiGo3 sous ROS 2 Jazzy (fil rouge, étape 1).
Sujet complet : `note/TP1_CFDL_GoPiGo3_sujet_v2.md` (local, non versionné).

## Règles (à respecter à chaque tâche)

1. **Une tâche à la fois.** On avance tâche par tâche, jamais tout en même temps.
2. **Plan + impacts avant de commencer.** Chaque tâche a un plan écrit dans `plans/`,
   limité à cette tâche, **validé par l'utilisateur** avant toute réalisation.
3. **Git : ne pas toucher.** L'utilisateur gère tout (add, commit, push, branches).
4. **Un nœud = un fichier.** Jamais deux nœuds dans le même fichier.
5. **Commandes exécutées manuellement.** Le projet est sur git, pas sur le robot.
   On n'exécute aucune commande ; on les **indique** à l'utilisateur, qui les lance.
6. **Analyser l'existant avant d'agir.** Prendre du recul, lire le code et les
   exemples (`examples/`) concernés avant d'écrire.
7. **Recherche web conseillée** avant réalisation (API ROS 2, conventions).
8. **Relecture + vérification** à la fin de chaque tâche (voir agent `ros2-verificateur`).
9. **Commentaires : strict nécessaire.** Pas de commentaire inutile.
10. **README simple** : décrit le projet et ce qu'il y a à faire, avec liens ;
    pas le contenu des notes ni des exemples.
11. **`note/` et `examples/` ne sont pas versionnés** et ne sont jamais supprimés.
12. **Toujours à jour.** Dès qu'un élément change (code, donnée, décision, ajustement),
    répercuter la modification sur **tous** les fichiers concernés en suivant la
    **carte de propagation** (skill `tache-ros2`, étape 7), pour qu'aucun fichier ne
    reste incohérent.
13. **Rien de superflu.** Réaliser **strictement selon la note** (le sujet du TP) :
    ne rien ajouter qui n'y figure pas (dépendance, option, commande, fichier).

## Méthode par tâche (skill `tache-ros2`)

Analyser l'existant → **présenter la tâche + sa description** (avant tout plan) →
écrire `plans/TACHE-xx.md` (plan + impacts) → **faire valider** → réaliser →
relire/vérifier → propager la mise à jour (carte, étape 7 du skill).

## Stack

- ROS 2 **Jazzy** / Ubuntu 24.04 ; workspace `~/ros2_ws`, build `colcon build --symlink-install`.
- `gopigo3_description` : **ament_cmake** (URDF, launch, rviz).
- `gopigo3_driver` : **ament_python** (nœuds, config, launch).
- Détails : `knowledge/stack.md`, `knowledge/architecture.md`, `knowledge/gopigo3-api.md`.
- **Valeurs du projet** (cotes, paramètres, mesures Q2) centralisées : `knowledge/mesures.md`.
- Patterns ROS 2 (nœud, launch, setup.py, URDF, TF) : `knowledge/ros2-reference.md`.

## Suivi

État des tâches T0→T7 : `knowledge/taches.md`.
