# Questions individuelles — fiche d'entraînement

Chacun aura **deux questions**, sur 4 points chacune : « Comment avez-vous fait ? » et « Comment
feriez-vous ? ». L'autre ne peut pas aider (réponse aidée = 0). **Vous devez donc tous les deux connaître
toute la fiche**, y compris la partie de l'autre.

Ces questions sont des exemples probables, pas les vraies. Ce qui est entre **[crochets]** est à compléter.

## La recette pour avoir les 4 points

| Point | Ce qu'il faut dire | Début de phrase |
|---|---|---|
| Clarté | les étapes, dans l'ordre | « D'abord…, ensuite…, enfin… » |
| Justification | pourquoi ce choix | « Nous avons choisi… parce que… » |
| Ancrage | un fichier, une commande ou une valeur du projet | « Dans notre fichier `gopigo3.yaml`… » |
| Recul | une limite, une difficulté ou une vérification | « La limite, c'est que… » |

Viser **une à deux minutes**. Aucune formule n'est demandée. Si vous ne savez pas : dites-le, puis expliquez
comment vous chercheriez.

---

## A. « Comment avez-vous fait ? »

### 1. Comment avez-vous organisé le projet ?
- **Étapes** : deux packages, `gopigo3_description` pour le modèle et `gopigo3_driver` pour les nœuds.
- **Pourquoi** : le modèle sert aussi sur le PC, alors que le driver a besoin du vrai robot.
- **Ancrage** : un nœud par fichier ; un plan écrit avant chaque tâche, dans `plans/`.
- **Recul** : le travail à deux sur git a créé des conflits, que nous avons dû corriger à la main.

### 2. Comment le robot avance-t-il quand on publie sur `/cmd_vel` ?
- **Étapes** : le driver reçoit un `Twist` ; il lit `linear.x` et `angular.z` ; il calcule la vitesse de
  chaque roue ; il l'envoie aux moteurs.
- **Pourquoi** : `/cmd_vel` est le topic standard, donc le clavier ou un autre nœud peut piloter le robot.
- **Ancrage** : `driver_node.py`, et `ros2 topic info /cmd_vel -v` pour voir l'abonné.
- **Recul** : la vitesse des roues est limitée à 600 degrés par seconde, soit environ 0,35 m/s.

### 3. Comment avez-vous sécurisé le robot ?
- **Étapes** : moteurs à zéro au démarrage ; arrêt si aucune commande depuis 0,5 s ; arrêt des moteurs quand on
  quitte avec Ctrl-C.
- **Pourquoi** : la carte garde la dernière consigne. Sans cela, le robot continuerait si le réseau tombait.
- **Ancrage** : paramètre `cmd_timeout` dans `gopigo3.yaml`.
- **Recul** : nous l'avons testé roues dans le vide. Cela ne détecte pas les obstacles.

### 4. Comment avez-vous construit le modèle du robot ?
- **Étapes** : un fichier URDF en xacro, avec un châssis, deux roues, une roue folle et le laser.
- **Pourquoi** : xacro permet de donner des noms aux dimensions, et de décrire les deux roues une seule fois.
- **Ancrage** : `gopigo3.urdf.xacro` ; châssis de 21,4 × 10 cm, mesuré sur un modèle 3D.
- **Recul** : le modèle est simplifié en formes de base. Pour le vérifier : `check_urdf`, puis RViz.

### 5. À quoi sert l'arbre TF et qui le publie ?
- **Étapes** : il dit où se trouve chaque partie : `odom` → `base_footprint` → `base_link` → roues et laser.
- **Pourquoi** : pour utiliser une mesure du laser, il faut savoir où il est placé sur le robot.
- **Ancrage** : `odometry_node.py` publie `odom` → `base_footprint` ; `robot_state_publisher` publie le reste.
- **Recul** : on le contrôle avec `ros2 run tf2_tools view_frames`. Deux nœuds ne doivent pas publier le même lien.

### 6. Comment calculez-vous la position du robot ?
- **Étapes** : lire les encodeurs 20 fois par seconde ; en déduire la distance de chaque roue ; calculer l'avance
  et la rotation ; les ajouter à la position précédente.
- **Pourquoi** : c'est simple, rapide, et aucun autre capteur n'est nécessaire.
- **Ancrage** : `integrer_odometrie` dans `cinematique.py`, publié sur `/odom`.
- **Recul** : les erreurs s'accumulent. Si une roue glisse, l'odométrie ne le voit pas.

### 7. Comment avez-vous étalonné le robot ?
- **Étapes** : deux tours sur place dans chaque sens. L'odométrie annonçait 712° au lieu de 720°. Nous avons
  corrigé l'entraxe : 11,7 → 11,56 cm.
- **Pourquoi** : les roues ne touchent pas le sol exactement à la distance théorique.
- **Ancrage** : `wheel_separation` dans `gopigo3.yaml`.
- **Recul** : pour le rayon, nos mesures étaient trop dispersées (1,00 à 1,18 m), donc nous n'avons pas voulu
  corriger avec des valeurs douteuses. **[Compléter avec les nouvelles mesures.]**

### 8. D'où vient l'ellipse, et pourquoi a-t-elle cette forme ?
- **Étapes** : à chaque pas, nous ajoutons une petite incertitude pour chaque roue, puis nous la propageons à la
  position.
- **Pourquoi cette forme** : une petite erreur de direction décale tout le reste du trajet sur le côté. L'ellipse
  est donc surtout large en travers : après 1 m, 7 cm sur le côté contre 0,7 cm vers l'avant.
- **Ancrage** : `covariance.py`, paramètre `bruit` ; cases 0, 7 et 35 de la covariance dans `/odom`.
- **Recul** : elle ne tient pas compte d'un mauvais réglage du rayon. Nous l'avons comparée à cinq arrivées
  mesurées au sol : **[résultat]**.

### 9. Pourquoi mettre les valeurs dans un fichier YAML ?
- **Étapes** : chaque nœud déclare ses paramètres ; le launch lui donne le fichier `gopigo3.yaml`.
- **Pourquoi** : on change un réglage sans toucher au code.
- **Ancrage** : `ros2 param get /gopigo3_odometry wheel_separation`.
- **Recul** : l'entraxe est écrit deux fois, pour le driver et pour l'odométrie. Il faut modifier les deux.

### 10. Quelle a été votre plus grande difficulté ?
Choisir **une vraie** difficulté et raconter : le symptôme, la recherche, la solution. Exemple vécu :
- **Symptôme** : une ellipse beaucoup trop grande.
- **Recherche** : `ros2 topic info /odom` montrait deux publicateurs.
- **Cause** : un ancien nœud tournait encore après une coupure SSH.
- **Leçon** : nous vérifions maintenant `Publisher count: 1` avant chaque essai.

### 11. Comment fonctionne la fusion avec le Hokuyo ? *(à compléter par B, à connaître par A)*
- **Étapes** : le filtre prédit la position avec les roues, puis la corrige avec le laser.
- **Pourquoi** : les roues sont rapides mais dérivent ; le laser regarde un repère fixe.
- **Ancrage** : package `robot_localization`, sortie `/odometry/filtered`. **[fichier de configuration]**
- **Recul** : si le repère bouge ou est mal mesuré, la correction est fausse. **[difficulté rencontrée]**

---

## B. « Comment feriez-vous ? »

Pour un comportement anormal, toujours la même méthode : **observer → isoler → corriger → vérifier.**

### 12. Le robot ne bouge pas alors qu'on publie sur `/cmd_vel`.
1. Le driver tourne-t-il ? `ros2 node list`
2. Est-il abonné ? `ros2 topic info /cmd_vel -v`
3. Le message arrive-t-il ? `ros2 topic echo /cmd_vel`
4. La batterie est-elle branchée ? Les moteurs ne sont pas alimentés par l'USB.

**Recul** : si tout est bon, tester avec le robot sur cale, pour séparer un problème de code d'un problème matériel.

### 13. Le robot dévie alors qu'on lui demande d'aller tout droit.
1. Refaire l'essai plusieurs fois : dévie-t-il toujours du même côté ?
2. Comparer avec `/odom`. Si l'odométrie voit la déviation, les roues ne tournent pas à la même vitesse. Si elle
   ne la voit pas, chercher un glissement, une roue usée ou la roue folle.
3. Corriger la cause, puis mesurer à nouveau.

**Recul** : notre trajet est réglé en temps, donc le robot ne se corrige pas tout seul. On pourrait utiliser le cap
de `/odom` pour redresser la trajectoire.

### 14. RViz annonce 1 m, mais le robot a fait 1,10 m.
1. Refaire au moins cinq mesures, pour être sûr que l'écart est régulier.
2. S'il est régulier, le rayon de roue est trop petit dans le YAML : l'augmenter d'environ 10 %.
3. Le corriger pour le driver **et** l'odométrie, puis refaire l'essai.

**Recul** : si les mesures sont très dispersées, il faut d'abord améliorer la façon de mesurer.

### 15. Dans RViz, le robot tourne dans le mauvais sens.
1. Commander une petite rotation vers la gauche (`angular.z` positif), robot sur cale.
2. Si le vrai robot tourne bien, l'erreur est dans l'odométrie : roue gauche et roue droite sont sans doute inversées.
3. Corriger dans `odometry_node.py`, puis tester à gauche et à droite.

**Pourquoi** : par convention, x va vers l'avant, y vers la gauche, et une rotation positive va vers la gauche.

### 16. RViz n'affiche pas le robot.
1. Vérifier le Fixed Frame : `odom`.
2. Vérifier que les données arrivent : `ros2 topic hz /odom`.
3. Vérifier l'arbre : `ros2 run tf2_tools view_frames`.
4. Si le PC ne voit aucun topic : même `ROS_DOMAIN_ID` et même réseau que le Pi ?

**Ancrage** : avec WSL, nous avons dû régler le réseau en mode « miroir » pour que le PC voie le robot.

### 17. Les arrivées réelles sortent souvent de l'ellipse.
1. Faire plusieurs trajets identiques et marquer les arrivées au sol.
2. Si elles sont toutes décalées du même côté : c'est un réglage à corriger (rayon, entraxe).
3. Si elles sont dispersées autour de la bonne position : l'ellipse est trop petite, il faut augmenter `bruit`.

**Recul** : avec cinq essais, la dispersion n'est connue qu'à environ 35 % près. Il en faudrait davantage.

### 18. L'ellipse ne rétrécit pas quand le Hokuyo mesure.
1. La mesure arrive-t-elle ? `ros2 topic hz` sur son topic. **[nom du topic]**
2. L'EKF l'utilise-t-il ? Vérifier la configuration et les repères.
3. Sa covariance est-elle trop grande ? Le filtre lui fait alors peu confiance.
4. Le mur donne-t-il la bonne direction ? Un mur sur le côté corrige l'écart latéral, là où l'ellipse est grande.

### 19. Comment vérifier que le robot est répétable ?
1. Marquer le départ et la direction au sol.
2. Lancer dix fois le même trajet, avec la même vitesse et le même sol.
3. Mesurer chaque arrivée, vers l'avant et sur le côté.
4. Calculer la moyenne, pour l'erreur régulière, et l'écart-type, pour la dispersion.

**Ancrage** : `d3_covariance.launch.py` répète exactement le même trajet. **Recul** : la batterie et le sol peuvent
changer le résultat.

### 20. On change les roues pour des plus grandes. Que modifiez-vous ?
1. Le rayon dans `gopigo3.yaml`, pour le driver et l'odométrie.
2. Le rayon dans l'URDF, pour que le modèle soit juste.
3. Refaire l'étalonnage : ligne de 1 m, puis rotation.

**Pourquoi** : sinon, le robot irait plus loin que ce que l'odométrie annonce. Aucun code à changer.

### 21. Comment ajouter un arrêt devant un obstacle ?
1. Créer un nouveau nœud qui lit le scan du Hokuyo.
2. Regarder la distance la plus courte devant le robot.
3. Si elle est trop faible, bloquer la commande avant qu'elle arrive au driver.
4. Tester lentement, avec un carton.

**Pourquoi un nœud séparé** : le driver reste simple, et on peut tester la sécurité seule. **Recul** : le laser ne voit
que ce qui est à sa hauteur.

### 22. Comment obtenir une meilleure position sans le Hokuyo ?
1. Améliorer l'étalonnage et rouler moins vite.
2. Ajouter une centrale inertielle, pour mieux connaître la rotation.
3. La fusionner avec les roues dans l'EKF.

**Pourquoi** : c'est surtout l'erreur de direction qui agrandit l'ellipse. **Recul** : l'ellipse grandirait moins vite,
mais elle grandirait toujours, faute de repère extérieur.

---

## C. Commandes que le jury peut demander

À taper dans un second terminal, pendant qu'un launch tourne. Entraînez-vous à **expliquer le résultat**.

| Commande | Ce qu'elle montre |
|---|---|
| `ros2 node list` | les nœuds actifs |
| `ros2 topic info /cmd_vel -v` | qui publie, qui écoute, et le type du message |
| `ros2 topic hz /odom` | environ 20 messages par seconde |
| `ros2 topic echo /odom --once --full-length --field pose.covariance` | les 36 cases : x en 0, y en 7, angle en 35 |
| `ros2 param get /gopigo3_odometry bruit` | la valeur d'un paramètre |
| `ros2 run tf2_ros tf2_echo odom base_link` | la position du robot en direct |
| `ros2 run tf2_tools view_frames` | l'arbre TF, dans un PDF |

## D. S'entraîner à deux (30 min)

1. L'un joue le jury et choisit une question A, puis une question B.
2. L'autre répond en deux minutes maximum, sans regarder la fiche.
3. Noter ensemble : clarté, justification, ancrage, recul (1 point chacun).
4. Inverser les rôles. **Choisir surtout des questions sur la partie de l'autre.**
