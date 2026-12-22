# TACHE-13 — Maillages CAO (Onshape) dans l'URDF pour RViz2

## Objectif
Remplacer les primitives géométriques de l'URDF par les maillages 3D issus
d'Onshape, pour une visualisation réaliste du GoPiGo3 (corps + Hokuyo) dans RViz2.
Rattachement : point « Pour aller plus loin » de l'Exercice 3 du TP1
(« Remplacez les primitives géométriques de l'URDF par les maillages STL…
attention à l'échelle et à l'orientation de leur repère »). Tâche **facultative**
(hors livrable noté). Branche : `feat/tp5-rviz-meshes-onshape`.

Sources Onshape (fournies par l'utilisateur, connecté) :
- Robot : https://cad.onshape.com/documents/0807671cfbd602335664fd28/w/1ec3d0a4adde954e9a74be10/e/ebc89ad608df764ccedd5a22
- Hokuyo : https://cad.onshape.com/documents/e766ec8dde288ef2db1c3194/w/9045467d70f6aa6c73237b6c/e/f07a954d85519d708a1a6aad

Format retenu : **STL** (couleurs données côté URDF via `<material>`).
Récupération : **export tenté via le navigateur intégré** (repli : export manuel
par l'utilisateur si l'export/téléchargement échoue).

## Analyse de l'existant
- `urdf/gopigo3.urdf.xacro` : links `base_link` (box châssis), `wheel_left/right`
  (cylinder), `caster` (sphere), `laser` (box). Les cotes (propriétés xacro) sont
  issues de la CAO (Q2) et validées — **on ne touche pas aux cotes**, on remplace
  seulement les `<geometry>` visuelles.
- `CMakeLists.txt` : `install(DIRECTORY urdf launch rviz DESTINATION share/...)`.
  Il faut y ajouter `meshes`.
- `launch/display.launch.py` + `rviz/gopigo3.rviz` : RobotModel sur
  `/robot_description` → aucun changement nécessaire (les meshes apparaissent seuls).
- REP-103/105 : x avant, y gauche, z haut, unités **mètres**. Onshape exporte
  souvent en **mm** → `scale="0.001 0.001 0.001"` probable + repère pièce à recadrer
  via `origin xyz/rpy` dans chaque `<visual>`.

## Étapes
1. **Export STL via navigateur** : ouvrir les deux documents Onshape, exporter en
   STL (unités mètres si possible, sinon mm → corriger par `scale`), récupérer les
   fichiers. Téléchargement = action soumise à confirmation ; je t'indique chaque
   fichier (nom, taille) avant.
   - Repli si échec : je te donne la marche à suivre pour exporter à la main.
2. Créer `gopigo3_description/meshes/` et y placer les STL (noms : `base_link.stl`,
   `wheel.stl` si réutilisable gauche/droite, `hokuyo.stl`).
3. URDF : remplacer les `<geometry>` **visuelles** par `<mesh filename="package://
   gopigo3_description/meshes/<fichier>.stl" scale="…"/>`, avec `origin`/`rpy` pour
   recaler chaque pièce sur son repère de link. **Collisions conservées en
   primitives** (box/cylinder) : plus légères et suffisantes.
4. Couleurs : `<material>` par link (gris châssis, roues sombres, Hokuyo distinct).
5. `CMakeLists.txt` : ajouter `meshes` à `install(DIRECTORY …)`.
6. Vérifier échelle/orientation dans RViz2 (côté utilisateur) et ajuster scale/rpy.

## Fichiers créés / modifiés
- `gopigo3_description/meshes/*.stl` — **créés** (export Onshape).
- `gopigo3_description/urdf/gopigo3.urdf.xacro` — **modifié** (geometry visuelles →
  mesh ; materials ; collisions inchangées ; cotes inchangées).
- `gopigo3_description/CMakeLists.txt` — **modifié** (`meshes` dans install).
- `plans/TACHE-13-meshes-onshape.md` — ce plan.
- Propagation : `knowledge/taches.md` (T13 + journal) et `README.md` (mention
  « maillages CAO » dans la description de `gopigo3_description`) mis à jour.
  `knowledge/architecture.md` **inchangé** : les meshes ne modifient ni les nœuds,
  ni les topics, ni l'arbre TF (schéma de flux non concerné).

## Commandes à lancer par l'utilisateur
```bash
git switch -c feat/tp5-rviz-meshes-onshape     # création de la branche (Claude n'y touche pas)

cd ~/ros2_ws
colcon build --symlink-install --packages-select gopigo3_description
source install/setup.bash
check_urdf <(xacro src/.../gopigo3_description/urdf/gopigo3.urdf.xacro)   # parse OK ?
ros2 launch gopigo3_description display.launch.py                         # contrôle visuel RViz2
```

## Impacts et risques
- **Échelle** : si STL en mm, oublier `scale 0.001` donne un robot géant. À vérifier.
- **Orientation/origine** : le repère d'une pièce Onshape ne coïncide pas forcément
  avec le repère du link (roue tournée, châssis décentré) → ajuster `origin`/`rpy`.
- **Cotes URDF inchangées** : les meshes sont un habillage visuel ; les dimensions
  physiques (rayon, entraxe, position laser) restent celles mesurées (Q2/Q4).
- **Taille des fichiers** : un assemblage complet peut être lourd ; viser des STL
  raisonnables. Les STL sont du binaire (données CAO de l'utilisateur).
- **Export navigateur incertain** : si Onshape bloque l'export/téléchargement
  automatique, repli sur export manuel — le reste du plan ne change pas.
- Aucun changement sur les nœuds, launch, rviz, ni sur la logique TP5.

## Ajustements en cours de réalisation (2026-12-22)
- **Approche hybride** retenue (validée) : l'assemblage Onshape « cuit » les roues
  motrices dans le corps, et elles sont noyées dans les sous-assemblages
  `Drive Motor Assembly` (parts `Hub` + `Tire`). Pour garder des roues qui **tournent**
  dans RViz sans isoler une roue (fragile) :
  - `base_link` = mesh du **châssis sans les roues motrices** (export avec `Hub`+`Tire`
    des deux côtés masqués, « Include hidden instances » décoché).
  - roues motrices = **cylindres** (visuels + joints continuous) conservés.
  - roue folle = restée **dans le mesh du châssis** ; `caster_link` conservé pour la TF
    mais sans visuel (sphère retirée).
  - `laser` = mesh `hokuyo.stl`.
- Export STL : **Binary, Meter, Download**. Châssis en résolution **Coarse**
  (179 584 triangles, ~9 Mo) ; Hokuyo en Medium (~81 Ko). Fichier intermédiaire
  `gopigo3_body.stl` (assemblage complet, 28 Mo) **non** retenu.
- **Décimation châssis** (RViz figé sur PC avec 179 k triangles) : regroupement de
  sommets sur grille 2,5 mm (script stdlib) → **18 142 triangles / 0,91 Mo**, même nom
  de fichier, boîte englobante identique ⇒ alignement et offsets inchangés.
- Boîtes englobantes vérifiées : meshes déjà orientés (X long., Y larg., Z haut),
  échelle 1 ⇒ `*_rpy = 0 0 0`. Reste à caler les `*_xyz` au 1er rendu RViz
  (origine Onshape ≠ origine `base_link` = axe des roues).
- Nommage meshes : `gopigo3_chassis.stl`, `hokuyo.stl`.
- **Fichier de secours primitives** : l'ancienne version (box/cylindres/sphère) est
  conservée telle quelle dans `urdf/gopigo3_primitives.urdf.xacro` (commentaire croisé
  dans les deux fichiers). `gopigo3.urdf.xacro` reste la version meshes par défaut
  (utilisée par `display.launch.py`). `urdf/` déjà installé → pas de changement
  `CMakeLists`. **Pour rebasculer sur les primitives** : remplacer `'gopigo3.urdf.xacro'`
  par `'gopigo3_primitives.urdf.xacro'` dans `launch/display.launch.py`, rebuild, relancer.

## Ajustements 1er rendu RViz (2026-12-22) — à valider avant réalisation

Constats (boîtes englobantes des meshes, en mm) :
- Châssis : X[-125,3 ; 91,1] Y[-41,2 ; 91,3] Z[6,9 ; 109,8]. **Centre Y = +25 mm** →
  le corps est décalé de 25 mm vers la gauche / roues (cylindres y=±58,5 symétriques)
  ⇒ roue droite qui dépasse, roue gauche noyée. `base_mesh_xyz` ne décale que Z.
- Hokuyo : X[-25 ; 25] Y[-25 ; 27,8] Z[0 ; 70], base à Z=0, « fenêtre » côté +Y.
  Posé à `laser_offset_z`=0,10 ⇒ base à 133 mm/sol alors que dessus plaque = 109,8 mm
  ⇒ flotte de ~23 mm ; et non tourné.
- Incohérence : `mesure_mur.py` `x_laser`=0,08 ≠ URDF `laser_offset_x`=0,05.

Corrections proposées :
1. **Centrer le châssis** : `base_mesh_xyz` `0 0 -0.03325` → `0 -0.025 -0.03325`
   (corrige la roue qui dépasse).
2. **Poser le Hokuyo à plat sur la plaque** : `laser_offset_z` 0,10 → **0,077**
   (base mesh à 109,8 mm/sol = dessus plaque).
3. **Avancer au cadre rouge (avant-droite)** : `laser_offset_x` 0,05 → **0,07**,
   `laser_offset_y` −0,027 → **−0,03** (à confirmer visuellement).
4. **Tourner le Hokuyo de π/2** : `laser_mesh_rpy` `0 0 0` → `0 0 ${pi/2}`
   (rotation du **mesh visuel** seulement ; le repère `laser` garde x vers l'avant
   pour ne pas changer la convention d'angle de TP5 — signe à confirmer au rendu).
5. **Ancienne URDF (`gopigo3_primitives`)** : synchroniser `laser_offset_x/y/z`
   (mêmes valeurs). Le châssis-boîte est plus bas que la plaque mesh ⇒ le laser-boîte
   restera un peu au-dessus (artefact du gabarit grossier, acceptable). Pas d'autre
   erreur structurelle détectée.
6. **Propagation** : `mesure_mur.py` `x_laser` 0,08 → **0,07** ; `knowledge/mesures.md`
   (3 cotes laser) ; `knowledge/taches.md` (journal). `architecture.md` inchangé.

Valeurs x/y/z laser toujours **provisoires** (habillage + estimation CAO), à confirmer
au ruban (Q4). Rotation et centrage Y sont, eux, des corrections géométriques fermes.

## Correction d'axe des roues (2026-12-22, suite rendu RViz)
Analyse du mesh châssis STL : roues détectées (demi-largeur sym. 65,6 mm, X∈[−79;−15])
→ **axe à X≈−47 mm**, plan de symétrie **Y≈+25,7 mm** (vérif croisée `caster_offset_x`).
`base_link` était 47 mm en avant du vrai axe ⇒ odométrie/TF/mesure mur faussées.
- `base_mesh_xyz` → **`0.047 -0.026 -0.03325`** (base_link sur l'axe réel).
- `laser_offset_x` 0,07 → **0,12** (distance axe→Hokuyo), + `mesure_mur.py` `x_laser` 0,12.
- `chassis_offset_x` 0,0 → **0,030** (recentre la boîte-châssis sur l'enveloppe réelle).
Trace autoritative : journal `knowledge/taches.md` (2026-12-22). `x_laser` à confirmer au ruban (Q4).

## Roues : doublon mesh / cylindres (2026-12-22, suite rendu RViz)
Constat (mesure STL `gopigo3_chassis.stl`) : **les roues motrices sont présentes dans
le mesh** — pneus centrés à base_link Y ≈ **±53 mm** (voie 106 mm), Z∈[7;66] mm (touchent
presque le sol). L'export « Hub+Tire masqués » a donc **inclus les roues cachées**
(« Include hidden instances » resté coché). Résultat : double roue avec les cylindres
de l'URDF (à ±58,5 mm = `wheel_separation/2`), qui dépassent de ~5,5 mm.

Décision utilisateur (validée) : **roues qui tournent** → garder les cylindres comme
roues (valeurs autoritatives `wheel_separation`=0,117 / `wheel_radius`=0,03325, issues de
`gopigo3.py`, pas de la CAO — on n'y touche pas) et **ré-exporter le mesh du châssis
SANS les roues**. L'URDF n'est pas modifié (habillage uniquement).

À refaire côté Onshape (même assemblage, **même origine** sinon les `base_mesh_xyz`
sont à recaler) :
- masquer **Hub + Tire des deux côtés** (roues motrices) ; garder la roue folle ;
- export **STL Binary, Meter**, Coarse/Medium ;
- **décocher « Include hidden instances »** (point clé : c'est ce qui avait réintégré
  les roues) ;
- même nom `gopigo3_chassis.stl`. Je re-décime (~18 k tris) et je revérifie la boîte
  englobante : `base_mesh_xyz` (axe X=−47, symétrie Y, Z) doit rester valable ; seule
  la largeur de la boîte de collision (`chassis_size_y`) sera éventuellement resserrée.
