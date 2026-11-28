# pilote_GoPiGo3

Nœud pilote du **GoPiGo3** sous **ROS 2 Jazzy** : description URDF, commande
`/cmd_vel`, odométrie `/odom` + TF, et étalonnage (rayon de roue, entraxe).
TP1 CFDL — Master IAR.

## Packages

- **`gopigo3_description`** (ament_cmake) — modèle URDF, launch de visualisation, config RViz2.
- **`gopigo3_driver`** (ament_python) — nœuds driver / odométrie / trajectoire, paramètres, launch.

## À réaliser

| Tâche | Objet |
|-------|-------|
| T0 | Workspace et packages |
| T1 | Description URDF et arbre TF |
| T2 | Module de cinématique (fonctions pures) |
| T3 | Nœud driver (`/cmd_vel` → moteurs) |
| T4 | Nœud odométrie (encodeurs → `/odom`, TF, `/joint_states`) |
| T5 | Launch `bringup` + configuration YAML |
| T6 | Nœud trajectoire scriptée |
| T7 | Étalonnage (rayon, entraxe, test du carré) |

Suivi détaillé : `knowledge/taches.md`.

## Liens

- Matériel et bibliothèque GoPiGo3 : https://github.com/DexterInd/GoPiGo3
- ROS 2 Jazzy : https://docs.ros.org/en/jazzy

> Le sujet du TP (`note/`) et les exemples (`examples/`) sont présents en local
> mais non versionnés.
