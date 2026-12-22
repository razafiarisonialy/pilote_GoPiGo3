# Speech de soutenance (15 min)

Deux personnes : **A** et **B** (B = Hokuyo), 7 min 30 chacun. Remplacer les lettres par vos prénoms.
Ce qui est entre **[crochets]** est à compléter avec vos mesures. Ne pas lire le texte : le dire avec ses mots.

| Temps | Partie | Qui |
|---|---|---|
| 0:00 – 0:45 | Introduction | A |
| 0:45 – 4:00 | D1 — Pilotage | A |
| 4:00 – 7:30 | D2 — RViz et odométrie | B |
| 7:30 – 11:00 | D3 — L'ellipse grandit | A |
| 11:00 – 14:15 | D4 — L'ellipse rétrécit | B |
| 14:15 – 15:00 | Conclusion | B |

**Avant de commencer** (3 min d'installation) : robot au sol sur sa marque, mètre ruban déplié, `bringup` lancé,
RViz ouvert, commandes déjà tapées dans les terminaux.

**Avec les launch de démonstration** (`d1`, `d2`, `d3`, `d4`) : ne pas lancer `bringup` avant, car chacun le démarre
lui-même. Le robot part environ 3,5 s après la commande. Entre deux : Ctrl-C, robot sur sa marque, puis **Reset**
dans RViz.

- Terminal 1 : les launch. Terminal 2 : les commandes `ros2 topic …`, pendant que le launch tourne.
- Laisser `d1` actif pendant que B présente le modèle et l'arbre TF : sans lui, RViz n'a plus de données.
- Faire Ctrl-C et replacer le robot **juste avant** de lancer `d2`, puis juste avant `d3` et juste avant `d4`.

---

## Introduction — A

> Bonjour. Nous allons vous présenter notre robot GoPiGo3, piloté avec ROS 2.
>
> Notre question est simple : **où est le robot, et à quel point peut-on en être sûr ?**
>
> Nous allons d'abord le faire avancer, puis suivre sa position dans RViz. Ensuite, nous montrerons que
> l'incertitude grandit quand il roule, et comment le Hokuyo permet de la réduire.

## D1 — Pilotage — A

> Notre projet contient deux packages. `gopigo3_description` décrit le robot. `gopigo3_driver` le fait bouger.
> Tout se lance avec un seul fichier launch.
>
> Je lui demande d'avancer de 50 centimètres, à 10 centimètres par seconde, puis de faire un tour à gauche et un
> tour à droite.

**Faire :**
```bash
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=ligne -p longueur:=0.5
```

Ou en une seule commande, si `bringup` n'est **pas** déjà lancé :
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d1_pilotage.launch.py
```

> Il avance, il tourne à gauche, puis à droite, et il s'arrête tout seul.

**Avec `d1`**, les deux tours s'enchaînent seuls (environ 40 s en tout). **Avec `bringup`**, les lancer à la main :
```bash
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=rotation -p tours:=1.0 -p sens:=1
```
```bash
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=rotation -p tours:=1.0 -p sens:=-1
```

> Voici ce qui se passe. Le nœud `trajectoire` publie un message `Twist` sur `/cmd_vel`. Nous utilisons deux
> champs : `linear.x`, la vitesse vers l'avant, et `angular.z`, la vitesse de rotation. Pour la ligne droite, seul
> `linear.x` était utilisé. Pour les tours, seul `angular.z` : positif, le robot tourne à gauche ; négatif, il tourne
> à droite. Les deux roues tournent alors en sens opposé.
>
> Le driver reçoit ce message. Il calcule la vitesse de chaque roue avec le rayon et l'entraxe, puis il
> l'envoie aux moteurs.

**Faire :**
```bash
ros2 topic info /cmd_vel -v
```

> On voit ici que le driver est bien abonné à `/cmd_vel`.
>
> Nous avons aussi ajouté une sécurité : si le driver ne reçoit plus rien pendant une demi-seconde, il coupe
> les moteurs. Si le réseau tombe, le robot ne part pas tout seul.
>
> Je laisse la parole à B.

## D2 — RViz et odométrie — B

> Dans RViz, voici le modèle de notre robot. Le repère fixe est `odom`, c'est-à-dire son point de départ.
>
> Les repères forment un arbre. `odom` est relié à `base_footprint`, le point au sol sous le robot. Puis vient
> `base_link`, le corps du robot, et enfin les roues et le laser.
>
> Le lien entre `odom` et le robot vient de notre nœud d'odométrie. Le reste vient du modèle URDF.

**Faire :** montrer l'arbre TF dans RViz (ou le PDF de `view_frames`), puis avancer de 1 m.
```bash
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=ligne -p longueur:=1.0
```

Ou en une seule commande, si `bringup` n'est **pas** déjà lancé :
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d2_odometrie.launch.py
```

> Le robot avance dans RViz dans le même sens que le vrai robot.
>
> Pour connaître sa position, nous lisons les encodeurs des roues 20 fois par seconde. Nous en déduisons la
> distance parcourue et la rotation, et nous les ajoutons à la position précédente.
>
> Comparons avec le mètre ruban. L'odométrie annonce **[… m]** et nous mesurons **[… m]**, soit un écart de
> **[… cm]**.
>
> Nous avons aussi étalonné l'entraxe : le robot a fait deux tours sur place dans chaque sens, et nous sommes
> passés de 11,7 à 11,56 centimètres.
>
> Je redonne la parole à A.

## D3 — L'ellipse grandit — A

**Faire avant** (B replace le robot pendant que A parle) **:** remettre le robot sur sa marque, relancer `bringup` (tout repart de zéro), puis bouton
**Reset** dans RViz.

Avec `d3_covariance.launch.py`, ne pas relancer `bringup` : Ctrl-C, robot sur sa marque, **Reset**, puis le launch.

> L'odométrie n'est jamais parfaite : une roue peut glisser un peu, et le sol n'est pas régulier. Nous
> calculons donc aussi l'incertitude sur la position. Dans RViz, c'est l'ellipse violette.

**Faire :** avancer de 1 m.
```bash
ros2 run gopigo3_driver trajectoire --ros-args -p forme:=ligne -p longueur:=1.0
```

Ou en une seule commande, si `bringup` n'est **pas** déjà lancé :
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d3_covariance.launch.py
```

> Vous voyez qu'elle grandit pendant que le robot avance. Chaque petit déplacement ajoute un peu d'erreur.
> À l'arrêt, elle ne bouge plus.
>
> Elle est surtout large **sur les côtés**. C'est logique : si le robot part avec une toute petite erreur de
> direction, il s'écarte de plus en plus de sa ligne.
>
> Après 1 mètre, notre calcul donne environ 7 millimètres d'incertitude vers l'avant, et 7 centimètres sur le
> côté : dix fois plus. À l'écran, l'ellipse paraît plus grande, car elle est dessinée pour contenir environ
> 95 % des arrivées possibles.

**Faire :**
```bash
ros2 topic echo /odom --once --full-length --field pose.covariance
```

> Voici la matrice de covariance. La case 0 correspond à x, la case 7 à y et la case 35 à l'angle.
>
> Nous avons comparé ce calcul à la réalité, avec cinq trajets mesurés au sol. La dispersion sur le côté est
> de **[… cm]**, pour 7 centimètres prévus. **[Conclusion : même ordre de grandeur, ou bruit corrigé.]**
>
> Avec les roues seules, cette ellipse ne peut que grandir. Pour la réduire, il faut regarder l'extérieur.
> C'est le rôle du Hokuyo. Je laisse la parole à B.

## D4 — L'ellipse rétrécit — B

*Trame à compléter et à corriger par B, selon ce qui est réellement réalisé.*

> Le Hokuyo est un laser qui mesure la distance des objets autour du robot. Nous avons placé **[un mur / un
> objet]** à **[… m]**, mesuré au mètre ruban. Comme sa position est connue, le robot peut s'en servir pour
> corriger la sienne.
>
> Pour combiner les roues et le laser, nous utilisons un filtre de Kalman, avec le package
> `robot_localization`. Il fait deux choses : il **prédit** la position avec les roues, puis il la **corrige**
> avec le laser. Il fait davantage confiance à la mesure la plus précise.

**Faire :** montrer le fichier de configuration de l'EKF, puis lancer D4 (robot sur sa marque,
face au mur ; avant : Ctrl-C sur `d3`, puis **Reset** dans RViz). Le robot avance de 1 m et l'ellipse verte grandit.
```bash
source ~/ros2_ws/install/setup.bash && ros2 launch gopigo3_driver d4_fusion.launch.py
```

> Dans la configuration, nous prenons **[… des roues]** et **[… du laser]**.
>
> La mesure du laser a sa propre incertitude : **[… cm]**. Nous l'avons choisie parce que **[exemple : robot
> immobile, 100 mesures, écart-type observé]**.

**Faire :** une fois le robot arrêté, activer la mesure du Hokuyo (terminal 2).
```bash
source ~/ros2_ws/install/setup.bash && ros2 param set /mesure_mur actif true
```

> Regardez l'ellipse verte, celle du filtre. Au moment où la mesure du laser arrive, elle rétrécit. Le robot
> sait de nouveau mieux où il est.

## Conclusion — B

> Pour résumer : les roues donnent une position rapide, mais qui dérive. Le laser regarde l'extérieur et
> corrige cette dérive. Ensemble, ils donnent une meilleure position.
>
> La principale difficulté a été **[votre difficulté réelle, par exemple obtenir des mesures au sol
> fiables]**.
>
> Pour aller plus loin, nous pourrions **[exemple : utiliser une carte complète de la pièce]**.
>
> Merci de votre attention. Nous sommes prêts pour vos questions.

---

## Si quelque chose ne marche pas

- **Le robot ne bouge pas** : « Je vérifie que le driver tourne », puis `ros2 node list`.
- **RViz n'affiche rien** : vérifier le Fixed Frame `odom`, puis `ros2 topic hz /odom`.
- **Panne du robot ou du laser** : « Nous avons un enregistrement fait avec notre robot », puis lancer le rosbag.
- **Une partie n'a pas abouti** : le dire simplement, expliquer ce qui bloque et ce que vous feriez ensuite. La
  fiche précise que c'est valorisé.

## À compléter avant la soutenance

- [ ] Distance annoncée et distance au mètre ruban (D2)
- [ ] Dispersion des cinq trajets et conclusion (D3)
- [ ] Toute la partie D4 (B)
- [ ] Votre difficulté principale et la suite possible (conclusion)
- [ ] Une répétition chronométrée avec le robot : 15 min maximum
