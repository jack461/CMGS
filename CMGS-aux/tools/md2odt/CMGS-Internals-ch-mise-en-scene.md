---
title: "CMGS — fragment Scène"
lang: fr-FR
---

# La Scène, un module simple de mise en espace (projet)

*Première proposition, 20 décembre 2026, à la demande de l'auteur : un module utilisateur d'Espaces pour une compositrice
qui débute dans la multiphonie. Elle travaillera probablement avec des sons mono ou stéréo, préparés dans d'autres logiciels ou
dans d'autres projets REAPER. L'auteur en approuve l'approche et a choisi le nom du module ; ses décisions du même jour
(nombre de sons, couleurs, sons stéréo, hauteur, automation) sont intégrées au texte. L'étape 1, « placer », est écrite ;
l'auteur l'a essayée et la garde comme première version. Le soir même, après une réunion avec JFM, s'y ajoutent la rotation et l'écartement
d'une paire, et les tableaux avec leur automation. Les choix marqués « proposé » restent à confirmer.*

## L'idée en quelques lignes

Le module s'appelle **Scène** : on y fait la mise en scène des sons. On les place et on les déplace comme un metteur en scène
place et déplace des acteurs. On voit la salle d'en haut, les haut-parleurs autour. Au départ, **un seul son** est en scène ; on en
ajoute d'autres à mesure, jusqu'à seize, chacun avec sa couleur. Pour chaque son, quatre questions, dans l'ordre où on se les pose
en écoutant :

1. **Où est-il ?** On tire sa pastille.
2. **Quelle place prend-il ?** Un point, plusieurs haut-parleurs, toute la salle.
3. **Que fait-il ?** Il reste, traverse, tourne, erre…
4. **Quand commence-t-il à bouger ?** Avec le son, en continu, ou à la main.

Une cinquième question concerne l'ensemble : **comment passe-t-on d'une disposition à une autre ?** Ce sont les tableaux.

## Le nom, et les anciennes scènes

Espaces employait déjà le mot « scène » pour tout autre chose : un ensemble de 16 groupes de 16 configurations. L'auteur a donné le mot
au nouveau module, où il dit bien ce que l'on fait. L'ancienne notion s'appelle désormais une **banque** (*bank*) : banque 1,
groupe 2, item 3. Le changement est fait depuis le 20 décembre 2026 :

| Où | Avant | Maintenant |
|-------------------------------|---------------------|-------------------------------------------|
| les manuels | scène, *scene* | banque, *bank* |
| le module et ses menus | `Scenes`, `Scene 1` | `Banks`, `Bank 1` |
| le mot-clé des settings | `scene n` | `bank n` ; `scene n` reste accepté |
| les préréglages | `sgi s g i` | inchangé |

Les anciens fichiers de configuration restent lisibles, et les projets aussi, car un onglet retient le numéro d'un module et non
son nom. Les présentations exportées (`Layout`), elles, citent les noms : `Scenes` y reste accepté.

## Où placer la limite

### Ce qu'elle n'a pas à connaître

Pour obtenir ce résultat aujourd'hui, il faut comprendre les projecteurs, les configurations, les diffusions d'entrée, les
sources spatiales, les lois, les trajectoires et leur mélange, puis faire les envois dans REAPER. Aucun de ces mots ne doit
apparaître dans le module. Ils restent dessous : la Scène règle de vrais projecteurs, que l'on pourra ouvrir plus tard.

### Les règles

| Règle | Conséquence |
|---------------------------|-------------------------------------------------------------|
| Tout tient sur un écran | pas d'onglet à ouvrir, pas de page cachée |
| Tout se fait au clic gauche | les menus et les touches existent aussi, mais ne sont jamais nécessaires |
| On commence avec un son | l'écran ne se remplit que de ce que l'on ajoute |
| Le module est actif au départ | on pose un son, on lance la lecture, on entend |
| Chaque réglage s'entend aussitôt | pas de bouton « appliquer » |
| Sept réglages continus au plus | trois pour le son, deux pour le geste, deux pour l'ensemble |
| Aucun réglage ne casse le son | des plages sûres, un limiteur toujours en place |
| On revient toujours en arrière | un bouton Annuler, plusieurs niveaux |
| Ce que l'on entend est ce que l'on rendra | voir « Le temps », plus bas |

Les plages sont donc volontairement étroites, au contraire des effets d'Interstys. Les extrêmes restent accessibles dans les
modules d'Espaces.

### Ce qui est écarté de la première version

- les matrices, la Sound Brush et la MetaSurface ;
- les traitements du son : elle les fait ailleurs, et la Scène reçoit des sons finis ;
- plus de seize sons à la fois : au-delà, on regroupe plusieurs pistes REAPER en un seul son.

## Le module

```
[On] Scène      Annuler | Ouvrir     Écoute : Salle | Casque
+----------------------------------------------------------+
|        o 1                                  o 2          |
|                    (o)3                                  |
|   o 8                        - - ->                 o 3  |
|          (o)1   (+)1       ( )2                          |
|   o 7                                               o 4  |
|                             (+)3                         |
|        o 6                                  o 5          |
+----------------------------------------------------------+
Son       1 Voix | 2 Cloche | 3 Eau
          + Ajouter | Mono | Stéréo | ✓ Couplés
          Mute | Solo | Masquer autres
          Niveau      Spread       Réverb
Geste     Fixe | Traverse | Balance | Tourne
          Approche | Erre | Saute | Envahit
          Durée       Ampleur
Départ    Avec le son | En continu | À la main
Tableaux  1 | 2 | 3 | 4 | 5 | 6 | 7 | 8
          9 | 10 | 11 | 12 | 13 | 14 | 15 | 16
          Passage (s)      Résonance
```

Autour, les haut-parleurs. Les pastilles sont entre parenthèses, suivies du numéro de leur son. Les sons 1 et 3 sont stéréo : `o` est
le canal gauche, `+` le canal droit. Le son 2 est mono ; il se déplace, et l'on voit son chemin.

### Ajouter un son

**Un son est une piste REAPER**, donc deux canaux, et il occupe un projecteur d'Espaces. D'où la limite de seize. Le son *n* reçoit
par défaut les canaux 2*n* − 1 et 2*n*. Son menu (clic droit sur sa pastille ou sa cellule) a deux sous-menus, `Canal G` et `Canal D`, qui
donnent à chacun de ses deux canaux l'une des entrées de la piste ; la même entrée peut servir plusieurs fois (un fichier mono sur les deux
canaux, ou le même son à deux places). Comme son nom et sa couleur, ce choix appartient au son et non aux tableaux. Un script le règle par
`bind Sound n inleft` et `inright`.

| Pour | À la souris | Autrement |
|------------------------|------------------------------|-------------------------------------|
| ajouter un son | la cellule `+ Ajouter` | la touche `a`, ou le menu du plan : « Ajouter un son ici » |
| le choisir | cliquer sa pastille ou sa cellule | |
| le faire sortir | le menu de sa pastille | la touche Backspace |
| le ramener | cliquer sa cellule | le menu de sa cellule |
| le supprimer | le menu de sa pastille ou de sa cellule | la touche Suppr (Del) |

- Le nouveau son arrive devant, au centre. Avec la touche ou le menu, il arrive sous la souris.
- Il reçoit l'une des seize **couleurs** de la palette des haut-parleurs (rouge, orange, jaune…), la même pour sa pastille, sa cellule et
  son chemin. On la change par le menu du son : clic droit sur sa pastille ou sur sa cellule, puis `Couleur`. Seize couleurs ne se
  distinguent pas toutes d'un coup d'œil, surtout pour un daltonien : le numéro reste donc écrit à côté.
- **Faire sortir** un son n'est pas le supprimer : il quitte le plan et ne s'entend plus, son projecteur est rendu à Espaces, mais sa
  cellule reste, avec tous ses réglages. Un clic sur cette cellule le ramène où il était.
- **Supprimer** le son 3 ne change pas le numéro des autres, car chacun est lié à sa piste. Le prochain son ajouté reprend la place
  libre.
- Les sons hors de scène comptent parmi les seize.

Une cellule de son porte deux pastilles. À gauche, la couleur du son. À droite, son état :

| Pastille de droite | Le son est |
|--------------------|------------------------------------------|
| noire | hors de scène |
| jaune | en solo |
| rouge | en mute |
| verte | en scène, sans mute ni solo |
| verte, cerclée de rouge | en scène, mais un autre son, en solo, le fait taire |
- La touche `+` est déjà prise : elle agrandit l'affichage dans tous les plugins de CMGS.

### Un son stéréo : deux pastilles

Un son stéréo montre **deux pastilles de la même couleur** : `o` pour la gauche, `+` pour la droite. Un trait fin les relie.

| La cellule | Tirer une pastille |
|-------------|---------------------------------------------------------------------|
| `✓ Couplés`, allumée | les deux se déplacent ensemble, en gardant leur écart et leur orientation |
| `Couplage`, éteinte | elle seule bouge ; l'autre reste en place |

Les pastilles sont couplées au départ. Alt pendant le geste donne l'autre mode, le temps d'un déplacement : on écarte un canal, puis
l'on reprend la paire. Une petite marque, au milieu du trait, déplace **toujours** les deux, couplées ou non.

Trois gestes changent la forme de la paire sans la déplacer. Ils valent que les pastilles soient couplées ou non :

| Tirer `o` ou `+` avec | Effet |
|-----------------------|---------------------------------------------------------------|
| Cmd (Ctrl sous Windows) | la paire **tourne** autour de son milieu, en gardant son écart |
| Shift | elle s'**écarte** ou se resserre, sans tourner |
| Cmd et Shift | la pastille suit la souris, l'autre lui reste opposée |

La touche `c` couple ou découple le son choisi.

Un son **mono** n'a qu'une pastille pleine. Ce choix doit être fait à la main. Le module pourrait reconnaître deux canaux identiques,
mais un son qui change de nature en cours de route changerait alors sa mise en espace. Il se contentera donc de le **proposer** :
si les deux canaux sont identiques, la cellule `Mono` le signale.

**Dans Espaces**, cela ne demande aucun changement du moteur. Deux points quelconques sont un centre, un écart et une orientation :
exactement les réglages d'une source de deux points (`at`, `size`, `yaw`, et `roll` quand ils ne sont pas à la même hauteur). Ces
valeurs sont recalculées à chaque déplacement d'une pastille seule. Le son mono utilise la source `Mono`.

Conséquence : un geste déplace la paire comme un objet rigide. Pour que les deux canaux vivent chacun leur vie, on en fait deux sons
mono, sur deux pistes.

### Le plan

- Tirer une pastille déplace le son. Cliquer une pastille choisit le son que les réglages concernent ; elle est alors cerclée.
- Au-delà des haut-parleurs, le son **s'éloigne** : il faiblit et devient plus réverbéré. La distance n'est donc pas un
  réglage : c'est un endroit. Plus loin encore, il ne s'entend plus : sa pastille pâlit, et la ligne sous le plan le dit.
- Quand on pousse une pastille vers le bord du plan, **la salle rapetisse** et la pastille reste visible. La salle reprend sa taille dès que
  les sons se rapprochent. On n'a donc jamais à régler un zoom, ni à chercher un son sorti de l'image.
- `Masquer autres` ne montre plus que le son choisi, pour travailler sa place sans gêne. Les autres s'entendent toujours : pour ne plus les
  entendre, c'est `Solo`.
- Le halo d'une pastille montre l'étalement du son (`Spread`), son éclat montre son niveau.
- Chaque haut-parleur s'éclaire selon ce qu'il reçoit : on voit ce que l'on entend, et l'on apprend.

### Les trois réglages du son

| Réglage | De | À |
|--------------|-----------------------------|----------------------------------------------|
| Niveau | silence | 0 dB |
| Spread | le haut-parleur le plus proche | toute la salle |
| Réverb | un son sec | un son noyé dans la réverbération commune |

`Résonance`, en bas du module, règle la durée de cette réverbération, commune à tous les sons.

**Le spread** (d'abord appelé « largeur », renommé par l'auteur le 20 décembre 2026) est l'étalement de chaque pastille sur les haut-parleurs voisins. L'écart entre la gauche et la droite est autre chose :
il se voit, et se tire, sur le plan.

| Spread | Ce que l'on entend |
|-----------|-------------------------------------------------------------------------|
| 0 % | le haut-parleur le plus proche, seul : un mouvement saute de l'un à l'autre |
| 20 % (au départ) | un seul haut-parleur, ou deux quand le son est entre eux ; un mouvement passe de l'un à l'autre sans à-coups |
| 50 % | un secteur de la salle, environ un côté |
| 75 % | la plus grande partie de la salle ; le côté opposé, nettement plus faible |
| 100 % | tous les haut-parleurs, à égalité |

La course a été revue le soir du 20 décembre : 75 % touchait déjà toute la salle, et le dernier quart ne changeait presque plus rien. Les vues Space
montrent maintenant les gains en dB, de leur taille pleine à 0 dB jusqu'à rien à −60 dB, et non plus rapportés au plus fort : un son étalé
n'allume plus tous les haut-parleurs en plein, et un son qui s'éloigne pâlit avant de se taire.

Au centre exact de la salle, tous les haut-parleurs sont à égale distance : le son y est partout, quel que soit son spread.

Une limite à dire dès la première séance : un son mono envoyé partout n'enveloppe pas, car l'oreille le place dans le
haut-parleur le plus proche. Pour remplir une salle, il faut des canaux différents : un son stéréo, de la réverbération, ou
plusieurs sons voisins. Si le besoin se confirme, une décorrélation ajoutée à `Spread` serait la première extension du moteur.

### Les huit gestes

| Geste | Le son… | Ampleur |
|--------------|-------------------------------------------|--------------------------------|
| Fixe | reste où on l'a posé | (sans effet) |
| Traverse | part de sa place, traverse la salle, s'arrête | la longueur du trajet |
| Balance | va et vient autour de sa place | l'écart |
| Tourne | fait le tour du centre | le sens et l'ouverture de l'arc |
| Approche | vient du lointain jusqu'à sa place, ou l'inverse | la distance de départ, et le sens |
| Erre | se promène lentement, au hasard | l'étendue de la promenade |
| Saute | change de place d'un coup, plusieurs fois | la distance des sauts |
| Envahit | part d'un point et gagne toute la salle | le spread atteint |

`Durée` est le temps d'un geste entier, de 0,2 s à 5 min. Un geste qui tourne ou qui va et vient recommence ; les autres se font une
fois et s'arrêtent à leur terme. Tirer la pastille pendant un geste déplace tout le geste.

Le chemin est dessiné sur le plan. Pour `Traverse`, on peut tirer son arrivée ; c'est le seul geste qui ait une seconde poignée.

### Les tableaux

Un **tableau** est un instantané de la scène (un *snapshot*) : quels sons y sont, et pour chacun ses pastilles, son niveau, son spread, sa
réverbération, son mute, son solo ; et la résonance, commune à tous. Il y en a seize. Ni le nom ni la couleur d'un son n'en font partie : ils
appartiennent à sa piste.

| Pour | Faire |
|------------------------------|-------------------------------------------------------------------|
| noter la scène actuelle | cliquer une case vide ; ou le menu d'une case (clic droit), `Remplacer par la scène actuelle` |
| rappeler un tableau | cliquer sa case ; les chiffres `1` à `9`, `0` pour le 10 ; les flèches gauche et droite, pour le précédent et le suivant |
| l'effacer | le menu de sa case |
| revenir en arrière | `z` : la scène d'avant le rappel |

Un point après le numéro (« 3 • ») dit que la scène a changé depuis le rappel du tableau 3. `Passage` (0 à 60 s) est le temps mis pour aller à un
tableau ; à 0, le changement est immédiat, sans clic. Un son absent du nouveau tableau s'éteint sans bouger et reste dans la liste, hors de
scène ; un son qui y entre apparaît à sa place. Pendant un passage, le milieu d'une paire va tout droit, et ses deux pastilles tournent et
s'écartent autour de lui.

Le nombre de sons peut donc changer d'un tableau à l'autre, jusqu'à seize à la fois. Comme une piste peut porter beaucoup de sons
successifs, seize pistes suffisent à des pièces bien plus peuplées. Si ce n'était pas le cas, un tableau pourrait un jour choisir aussi
ses pistes : Espaces reçoit 128 canaux, soit 64 sons stéréo, dont seize en scène et les autres en coulisses.

**Par une courbe d'automation.** Le paramètre `Ctl 61 (Scene : tableau)` du plugin va de 0 à 16 :

| Valeur de la courbe | Effet |
|---------------------|----------------------------------------------------------------------|
| 0 | la scène est libre : la courbe ne commande rien |
| 1 à 16 | ce tableau |
| entre deux nombres | entre les deux tableaux : 2,5 est à mi-chemin du 2 et du 3 |

Une courbe **en marches** (forme de point *Square* dans REAPER) change de tableau à l'instant du point, dans le temps de `Passage`. Une courbe **en
pente** fait le passage elle-même, à la vitesse dessinée. Quand l'enveloppe est en écriture (Touch, Latch, Write), rappeler un tableau à la
souris ou au clavier l'écrit : on peut donc jouer les tableaux en écoutant la pièce, puis corriger la courbe. Le même paramètre s'apprend sur un
contrôleur MIDI. La dernière commande l'emporte : tirer une pastille arrête un passage, et le point suivant de la courbe reprend la main.

C'est ce qui transforme un outil de placement en outil de forme : la pièce devient une suite de tableaux, avec des sons qui ont
leur vie propre à l'intérieur de chacun.

### Casque et Ouvrir

- **Casque** utilise le module Listener : une réduction stéréo de la salle, captée par deux micros virtuels (un couple ORTF). L'auditeur
  est au centre de la salle et regarde vers l'avant ; chaque clic sur `Casque` l'y replace. Elle permet de
  travailler chez soi. Ce n'est pas du binaural : l'avant et l'arrière s'y distinguent mal. Il faudra le lui dire.
- **Ouvrir** montre, dans l'onglet suivant, le module d'Espaces du son choisi (Space ou Projector). Ce qu'elle a réglé sur la
  Scène s'y retrouve. C'est la porte de sortie vers le reste d'Espaces, sans changer de projet.

### D'une salle à l'autre

Les places sont celles de la salle, et non des numéros de haut-parleurs. Le même projet se joue donc sur quatre haut-parleurs chez
elle, sur huit dans un studio et sur l'acousmonium : on change seulement la disposition en usage (`hppos use`). Pour elle, c'est sans
doute l'argument le plus fort en faveur d'Espaces, par rapport à un panoramique de REAPER.

## L'espace : du cercle aux étages

### Plus de haut-parleurs, sur un seul niveau

Passer de 8 à 16 ou 24 haut-parleurs ne change rien pour elle : le plan en montre davantage, les gestes sont les mêmes. Des
haut-parleurs placés **à l'intérieur** du cercle, au milieu du public, ne posent pas de problème non plus. Trois précautions dans le
module :

- **Le spread se règle d'après l'écart entre les haut-parleurs**, et non en mètres. Sinon, le même réglage allumerait deux
  haut-parleurs sur huit, mais cinq sur vingt-quatre. Le module mesure cet écart dans la disposition en usage, et « 20 % » vaut
  toujours un cinquième d'écart : assez peu pour n'entendre qu'un haut-parleur, assez pour passer au suivant sans trou ni saut.
- Les numéros des haut-parleurs disparaissent quand ils se touchent ; la souris les montre.
- Les haut-parleurs sont dessinés plus pâles que les pastilles, qui doivent rester ce que l'on voit d'abord.

### Plusieurs niveaux : ce qui devient difficile

La difficulté n'est pas là où on l'attend. Pour Espaces, rien ne change : ses lois calculent déjà les distances en trois dimensions.
Elle est double :

- **Voir.** Un plan ne montre pas la hauteur, et deux haut-parleurs superposés s'y confondent. Une vue en perspective la montre, mais
  devient trompeuse dès qu'on y tire quelque chose : un déplacement de la souris y correspond à une infinité de déplacements dans la
  salle.
- **Entendre.** L'oreille situe la hauteur beaucoup moins bien que la direction. Elle s'appuie surtout sur les aigus : un son clair se
  place en haut, un son grave n'a guère de hauteur. Un réglage très fin de la hauteur ne servirait donc à rien.

La seconde remarque aide à résoudre la première : il suffit d'offrir **quelques niveaux**, et non une échelle continue précise.

### La proposition : une échelle à côté du plan

Quand la disposition a plusieurs niveaux, et seulement dans ce cas, une bande étroite apparaît à droite du plan. C'est la salle vue
de côté.

```
+-----------------------------------------+  +-------------+
|      o 1                     o 2        |  |-- haut -----|
|                 (o)3                    |  |        (o)3 |
|  o 8                                o 3 |  |             |
|                                         |  |-- milieu ---|
|       (o)1   (+)1        ( )2           |  |  ( )2       |
|  o 7                                o 4 |  |             |
|                         (+)3            |  |        (+)3 |
|      o 6                     o 5        |  |-- sol ------|
+-----------------------------------------+  +-------------+
                                         Hauteur Libre | Dôme
```

- Les mêmes pastilles y sont, avec les mêmes couleurs. On les tire **vers le haut ou vers le bas**, et le plan ne bouge pas.
- Chaque niveau est un trait, où la pastille s'accroche au passage. Entre deux traits, le son est partagé entre les deux niveaux.
- Les niveaux sont trouvés par le module, qui regroupe les haut-parleurs de hauteurs voisines. Un acousmonium, par exemple, se lirait
  en trois ou quatre niveaux.
- Sur le plan, les haut-parleurs du niveau du son choisi sont nets, les autres estompés.
- Un son ajouté arrive au niveau des oreilles. Qui ne touche jamais l'échelle travaille comme dans une salle plane.

**Donc : faut-il plus de commandes ?** Une seule, la hauteur, et ce n'est pas un bouton de plus mais un second dessin, où l'on fait
le même geste. Elle n'apparaît pas dans une salle plane.

**Le placement devient-il moins intuitif ?** Non pour la place au sol, qui ne change pas. La hauteur demande un second geste, séparé. C'est
voulu : deux gestes simples s'apprennent mieux qu'un geste à trois dimensions avec des touches.

### La Scène 2.0 : l'échelle est écrite

*22 décembre 2026.* L'auteur garde la première version sous le nom de **Scène 1.0** (`CMGS-Tool-ESP-Scene.mSL`, inchangée ; étiquette git `scene-1.0`). La hauteur
appartient à la **Scène 2.0** (`CMGS-Tool-ESP-Scene-2.0.mSL`). Le moteur est commun : la clé `levels` de l'élément `plan` choisit la 2.0. Sans elle, les gains de la
1.0 sont les mêmes qu'avant, ce qui a été mesuré. Les deux modules portent le même nom : déposer l'un remplace l'autre, et les sons restent.

| Élément | Réalisation |
|-----------------------|---------------------------------------------------------------------------|
| les niveaux | `sp_Levels` : les hauteurs voisines sont regroupées jusqu'à un écart de 0,8 m (0,15 du cube sans dimensions réelles), six niveaux au plus ; l'Acousmonef 80.4 en a quatre |
| le partage | dans chaque niveau, la loi `Equal` avec les distances au sol ; puis la puissance est partagée entre les deux niveaux voisins de la hauteur |
| Spread | reste dans ces niveaux jusqu'à 75 % ; au-delà, gagne les autres ; à 100 %, tous les haut-parleurs |
| l'échelle | à droite du plan, une colonne par son, pour que les pastilles ne se superposent pas ; un clic sur un niveau, ou les flèches haut et bas, y place le son |
| le plan | les haut-parleurs du niveau bas sont plus grands : deux haut-parleurs superposés se voient tous deux |
| le menu du plan | cercles de 32 et 48 ; deux cercles, de 4 + 4 à 24 + 24 |
| Ouvrir | `Space A` dans le même onglet s'il reste assez de hauteur, sous la Scène ou dans un panneau voisin ; sinon dans un autre onglet ; `Space A` suit ensuite le son choisi, tant qu'on n'y choisit pas un autre projecteur |
| les touches | flèches gauche et droite : le son précédent, le suivant ; `t` et `T` : le tableau suivant, le précédent (dans la 1.0, ce sont les flèches) ; `r` : noter la scène dans le tableau affiché, ou dans la première case vide ; `m` : Mute, `s` : Solo, `h` : masquer le son choisi, ou le réafficher |
| un son masqué | `h`, Shift + clic sur sa cellule, ou son menu : il quitte le plan et l'échelle, on l'entend toujours ; son numéro est entre parenthèses. C'est un état de l'affichage : il est sauvé avec le projet, les tableaux ne le changent pas. Avec `Masquer autres`, le son choisi est affiché même s'il est masqué |
| la largeur de l'échelle | elle glisse en 0,7 s quand le nombre des sons affichés change : le plan se déplace sans sauter |
| une paire découplée | ses deux pastilles sont reliées par des tirets (dans la 1.0 aussi) |
| le projecteur d'un son | rallumé s'il devient `Off` autrement qu'à la main (Scène 1.0 aussi) ; éteint à la main, un clic sur la cellule du son choisi le rallume |
| le rappel d'un tableau | si l'audio s'arrête juste après, le rappel est appliqué tout de suite par `@gfx` ; il ne revient plus par-dessus le suivant quand l'audio reprend (Scène 1.0 aussi) |
| un script | `bind Sound n height`, de 0 à 100 % |

Reste à faire : le geste `Monte`. Les tests sont `Ex-3045` et, pour le mode Dôme, `Ex-3046`.

### Le mode Dôme

Dans un dôme, les haut-parleurs sont sur une demi-sphère, avec souvent l'un d'eux au zénith. Or un dôme vu d'en haut *est* un plan : le
bord est l'horizon, le centre est le zénith. En mode `Dôme`, la hauteur se déduit de la place : plus la pastille est près du
centre, plus le son est haut. **Il n'y a alors plus aucune commande supplémentaire**, et l'échelle se contente de montrer le
résultat.

Le prix : on ne peut plus placer un son au milieu du public, à hauteur d'oreille. C'est pourquoi `Libre` reste le mode de départ ;
`Dôme` est proposé quand la disposition a un haut-parleur près du zénith. Dans une salle à étages aux murs droits, où les niveaux
sont superposés, il a moins de sens.

**Tel qu'il est écrit** *(22 décembre 2026, Scène 2.0)*.

| Élément | Réalisation |
|-----------------------|---------------------------------------------------------------------------|
| le choix | `Libre` et `Dôme`, au-dessus de l'échelle ; la touche `d` ; le menu du plan ; `bind Sound n dome` (0, 1). Il vaut pour toute la scène, il est sauvé avec le projet, `z` l'annule ; les tableaux ne le changent pas |
| la hauteur | 0 au bord des haut-parleurs (leur contour, vu du milieu), 1 au centre. Entre les deux, le profil passe par les niveaux : la distance moyenne au centre de chaque niveau plus étroit que ceux du dessous. Une pastille posée sur un haut-parleur d'un dôme est donc à son niveau. Avec des murs droits, c'est un cône |
| le calcul | dans le moteur (`mesb_Apply`), à chaque bloc : pendant un passage, un son qui traverse la salle passe au-dessus du public |
| l'échelle | elle montre les hauteurs ; on ne les y tire plus |
| retour à `Libre` | les hauteurs restent, rien ne saute. Un tableau noté en `Libre` y retrouve les siennes |
| la proposition | un haut-parleur près du zénith : la ligne sous le plan suggère `Dôme`, la souris sur l'échelle |

### Ce que la hauteur change ailleurs

| Élément | Avec plusieurs niveaux |
|---------------------|----------------------------------------------------------------------|
| Son stéréo | couplés, les deux canaux montent ensemble ; libres, l'un peut être en haut et l'autre en bas |
| Spread | s'étend d'abord dans le niveau du son ; les autres niveaux ne sont gagnés que dans le dernier quart |
| Tourne | reste à la hauteur du son |
| Monte | un neuvième geste, visible seulement dans ce cas : le son monte d'un niveau à l'autre, ou redescend |
| Envahit | gagne aussi les autres niveaux |
| Tableaux | gardent déjà la hauteur |
| Casque | la réduction stéréo ne rend pas la hauteur : il faut l'essayer dans la salle |

La règle de `Spread` est la seule qui demande un réglage nouveau du moteur : un poids pour les distances verticales, propre à
chaque projecteur. Sans lui, élargir un son dans une salle basse l'enverrait aussitôt au plafond.

**D'une salle plane à une salle à étages, et retour.** La hauteur est gardée en proportion, du niveau le plus bas au plus haut, et non
en mètres. Une pièce à étages jouée dans une salle plane y est simplement aplatie, sans perdre ses hauteurs, qui reviendront
dans la bonne salle. Une pièce plane jouée dans un dôme peut passer en mode `Dôme` : elle s'y déploie sans qu'on la récrive.

## Le temps

C'est le vrai sujet, car une compositrice écrit dans le temps. Or aujourd'hui :

- les mouvements d'Espaces tournent librement, à une vitesse donnée : ils ne suivent pas la lecture de REAPER. Deux écoutes du même
  passage peuvent différer, et le rendu final aussi ;
- un mouvement ne sait que recommencer : il ne peut ni se faire une seule fois, ni attendre un son ;
- les 64 curseurs automatisables d'Espaces (`Ctl 1` à `Ctl 64`) ne commandent encore rien. Un plugin JSFX ne peut changer en route ni leur
  nombre ni leurs noms : il faut faire avec ceux-là.

Trois réponses, de la plus simple à la plus précise :

| Départ | Le geste commence | Se retrouve à l'identique |
|---------------|----------------------------------------|-----------------------------------------|
| Avec le son | quand un son arrive après un silence | oui, si la lecture part avant le son |
| En continu | à l'origine du projet | oui, quel que soit le point de départ |
| À la main | quand on clique la pastille | non : c'est pour chercher |

**Avec le son** est la valeur par défaut proposée. Elle évite d'apprendre l'automation : elle pose un échantillon sur la piste, et
son geste part avec lui. Le déplacer dans REAPER déplace aussi son mouvement. Sa limite : si l'on lance la lecture au milieu d'un
son, le geste commence à cet instant. Un silence est un niveau inférieur à -60 dB pendant 0,3 s (valeurs à essayer).

**En continu**, la position du geste est calculée d'après la position du projet, et non accumulée de bloc en bloc. Les gestes au
hasard (`Erre`, `Saute`) utilisent un hasard calculé de la même façon : même endroit du projet, même errance.

**L'automation de REAPER** vient en plus, pour écrire précisément. Elle prend les 64 curseurs existants, avec
une règle fixe que l'on peut retenir. Seul le tableau est fait (voir « Les tableaux ») :

| Curseurs | Rôle |
|------------------------|-------------------------------------------------------------|
| `Ctl` 4*n* − 3 à 4*n* | le son *n*, de 1 à 15 : X, Y, hauteur, spread |
| `Ctl 61` | le tableau *(fait)* |
| `Ctl 62` | la résonance |
| `Ctl 63`, `Ctl 64` | libres |

Le son 3 a donc les curseurs 9 à 12. Comme REAPER n'affiche que « Ctl 9 », le module écrit cette correspondance pour le son choisi. Le
seizième son n'est pas automatisable (proposé) : c'est le prix des deux curseurs d'ensemble. Pour un son stéréo, X et Y sont ceux du
centre de la paire.

Quand la piste est en mode Touch ou Write, tirer une pastille pendant la lecture écrit les enveloppes. On peut alors corriger le
geste à la souris dans REAPER, comme un volume. Un son dont un curseur bouge quitte le passage ou le geste en cours : la dernière
commande l'emporte.

**La règle qui s'impose au code** : ce qui s'entend doit être calculé dans le fil audio. Un script mSL tourne avec l'affichage, qui
n'avance pas au même rythme que le son pendant un rendu rapide. Le script peut donc régler, mais ne doit pas jouer : les gestes et
les passages entre tableaux appartiennent au moteur d'Espaces.

## Le projet REAPER fourni

La première difficulté d'une débutante ne sera pas Espaces mais les envois multicanaux de REAPER. Un projet modèle les cache :

```
Son 1 ... Son 16   seize pistes, une couleur chacune
   |  envois déjà faits : canaux 1-2, 3-4 ... 31-32
   v
Scène              la piste d'Espaces
   |
   v
Impression         enregistre le résultat multicanal
```

La piste d'Espaces a au moins 32 canaux, ou autant que de haut-parleurs s'il y en a plus. Les pistes inutilisées ne coûtent rien ;
on peut les masquer.

Elle pose ses sons sur les pistes et lance la lecture. Les couleurs et les noms sont les mêmes sur les pistes et sur le plan ; un
module ne peut pas lire le nom des pistes, donc on renomme un son dans la Scène par un double clic (proposé).

## Ce qui existe, ce qui manque

| Besoin | Ce qui existe | À faire |
|-----------------------|----------------------------------|------------------------------------|
| seize sons | 16 projecteurs, sources, mode `Move` | un projecteur par son, pris quand le son entre |
| sons stéréo | sources de deux points | le calcul des paires, couplées ou non |
| couleurs | la palette des haut-parleurs, 16 couleurs | les utiliser sur le plan et dans les cellules |
| gestes | trajectoires, dynamiques, modulateurs | jouer une fois, durée, départ |
| réverbération | Reverb A, un envoi par projecteur | le relier au module |
| le lointain | la loi DBAP affaiblit au-delà de sa portée | un envoi de réverbération qui croît avec la distance |
| casque | Listener A | un bouton |
| salles | 64 dispositions nommées | quelques dispositions usuelles |
| étages | positions et lois en 3D | l'échelle, les niveaux, le poids vertical |
| le plan | rien dans les modules utilisateur | un nouvel élément, `plan` |
| automation | 64 curseurs sans effet | les relier, 62 sur 64 |
| tableaux | *(fait)* seize états de la scène, dans le moteur | |
| annuler | rien dans les modules utilisateur | un historique |

Quatre ajouts principaux sont donc nécessaires dans Espaces, et tous serviront ailleurs :

1. *(fait)* **L'élément `plan`** des modules utilisateur : une vue de dessus, son échelle de hauteur s'il y a des étages, des pastilles que l'on
   tire, liées à des projecteurs, ses touches et son menu. Tout autre module pourra s'en servir.
2. *(fait)* **De nouvelles liaisons** : l'objet `Sound`, à côté de `Projector`. `bind Sound 0 level` désigne le son choisi sur le plan,
   `bind Sound 3 level` le son 3. Réglages : `level`, `width`, `reverb`, `decay`, `pass` ; pads : `list`, `options`,
   `tools`, `snaps`.
3. **Le temps des mouvements** : trois clés du bloc `Space`, par exemple `play Loop|Once`, `duration t` et `start Free|Project|Sound`.
   Les modules Space A à D en profiteront.
4. **Les curseurs `Ctl`** : lus par la Scène, et écrits par `slider_automate`, comme le fait déjà Interstys. *(fait pour `Ctl 61`)*

La description du module (`CMGS-data/Scripts/Tools/Espaces/CMGS-Tool-ESP-Scene.mSL`) :

```
UserModule "Scène"  power On  columns 8  show
    plan   salle
    pad    sons     cells "(aucun son)"
                    bind Sound 0 list
    pad    genre    cells "+ Ajouter|Mono|Stéréo|Couplés|..."
                    bind Sound 0 options
    dial   niveau   label "Niveau"   bind Sound 0 level
    dial   spread   label "Spread"   bind Sound 0 width
    ...
    pad    outils   cells "Annuler|Ouvrir|Salle|Casque"
                    bind Sound 0 tools
End
```

Elle n'a pas de script : Espaces fait tout. Les textes sont dans la description, sauf ceux des menus et de la ligne sous le plan. Une version
anglaise demandera donc aussi de traduire ces quelques phrases du code.

**Le coût.** Seize projecteurs de deux points : une charge modeste sur huit haut-parleurs, à mesurer sur quatre-vingts. Les sons
silencieux ne coûtent presque rien, les entrées muettes étant ignorées.

**Les projecteurs.** La Scène prend le projecteur *n* quand le son *n* entre, et le rend quand il sort, comme le font déjà les modules
utilisateur. Avec seize sons, elle occupe tout Espaces. Si un projecteur est déjà employé ailleurs, elle le dit et ne le prend pas.

**Une seule instance.** On pourrait aussi mettre un Espaces sur chaque piste, ce qui supprime les envois. On y perd le plan commun, les
tableaux et la réverbération partagée. Une seule instance est donc proposée.

## Les étapes

| Étape | Contenu | Ce qu'elle peut faire |
|-----------|---------------------------------------------|--------------------------------------|
| 0 | le projet modèle, avec les modules actuels | écouter, répondre aux questions |
| 1 | `plan`, ajouter un son, mono et stéréo, trois réglages, casque, annuler | **placer** |
| 2 | gestes, durée, départ avec le son | **mouvoir** |
| 3 | *(l'échelle et le mode `Dôme` : faits, Scène 2.0)* l'échelle, le mode `Dôme`, le geste `Monte` | **élever** |
| 4 | *(fait)* tableaux, passage, leur automation | **composer une forme** |
| 5 | automation des places, gestes en continu | **écrire précisément** |
| 6 | un tutoriel de deux pages, trois sons d'exemple | travailler seule |

Proposition pour la première réunion : les étapes 0 à 2, et **s'arrêter là**. Placer et mouvoir suffisent à une première séance, et
ce qu'elle demandera ensuite vaudra mieux que ce que l'on imagine ici. L'étape 1 est utilisable sans la 2, si le temps manque.

L'étape 3 dépend de sa salle. Si elle est plane, les tableaux passent avant. Dans tous les cas, la hauteur est **dans les données dès
l'étape 1** (tableaux, projet, curseurs) : l'ajouter plus tard ne cassera aucune pièce commencée.

## L'étape 1, telle qu'elle est écrite

Le code est dans `Espaces-MiseEnScene.jsfx-inc` (préfixe `mes_`). Le test est `Ex-3039`.

| Élément | Réalisation |
|-----------------------|---------------------------------------------------------------------------|
| un son | 16 mots dans `mes_tab` : en scène, stéréo, couplé, les deux pastilles (x, y, hauteur), niveau, spread, réverbération, mute, solo, couleur |
| deux pastilles | `mesb_Apply` : le milieu (mode `Move`), la demi-distance (`size`), la direction (`yaw`, `roll`), la nouvelle source `Stereo` ; un son mono est une paire fermée, 6 dB plus bas : même source et même matrice pour tous |
| spread | la portée de la loi `Equal` (`mesb_Reach`) : 0 à 0 % (le haut-parleur le plus proche seul), un cinquième de l'écart moyen entre haut-parleurs à 20 % (`MES_W0`, `mes_sp`, `MES_WDEF`, la valeur de départ), huit fois la demi-salle à 100 %, une progression géométrique entre les deux ; les scènes sauvées avant le 20 décembre au soir passent de 0 ... 100 à 20 ... 100 % |
| lointain | `mes_Out` : la distance au-delà des haut-parleurs, 30 dB par demi-salle, et plus de réverbération ; silence à deux demi-salles |
| taille de la salle | `mes_z`, de 1 à 2,5 : une fonction de la place de la pastille tirée (`mes_ZofP`), pour qu'elle reste sous la souris |
| matrice du projecteur | le mode `Target` (`tg_Publish`) : aucune configuration n'est créée dans la bibliothèque |
| prendre, rendre | `mes_Frame` compare à chaque image ce qui est voulu et ce qui est pris ; l'état d'avant est gardé, projet compris |
| tableaux | `mes_snp`, 16 états ; `mesb_Block` (`@block`) calcule l'état entendu, l'applique, et `mes_Frame` (`@gfx`) le recopie pour l'affichage |
| annuler | 32 états ; un potentiomètre tourné d'un trait n'en compte qu'un |
| sauvegarde | l'enregistrement `mes1`, le dernier de `@serialize` : la scène, les tableaux, `Passage` |

**Pourquoi les tableaux ne sont pas dans un script.** On avait pensé à une variable du script, un tableau dynamique créé au lancement du module. Deux
raisons ont fait choisir le moteur. Un script tourne avec l'affichage : pendant un rendu rapide, il changerait de tableau trop tard. Et sa
mémoire disparaît avec lui. Dans le moteur, un changement de tableau ne fait que modifier une dizaine de réglages par projecteur, sans charger
aucune configuration ; et l'état est sauvé avec le projet, les présets de REAPER et ses annulations.

La question de l'**état rémanent** reste entière pour les modules utilisateurs qui ont un script. Le chapitre 17 (« Le script attaché au module »)
propose la réponse : un dictionnaire attaché au module, écrit par `umod(`keep, ...)`, relu par `umod(`kept, ...)`, et sauvé avec lui. Rien n'en est
encore écrit.

**Le rendu a été vérifié** sur un projet d'essai de huit canaux : une courbe de `Ctl 61` en marches, puis en pente, puis un passage d'une seconde. Les
niveaux mesurés changent à l'instant de la courbe, dans un rendu quatre fois plus rapide que l'écoute. Une réserve : un projet rendu **dès son
ouverture** (file de rendus) joue ses premiers instants avant que l'affichage d'Espaces ait pris les projecteurs ; une ou deux secondes
de silence au début l'évitent.

Depuis un script, `umod(`set, "Scène", `tableaux, 3)` rappelle le tableau 3, et `-3` y note la scène.

L'auteur l'a essayée le jour même. Ses remarques sont intégrées : `+ Ajouter` en tête des réglages, les mots `Mute` et `Solo`, une seule
cellule `Couplés` avec une coche, la marque au milieu d'une paire, les sons lointains et la salle qui rapetisse, `Masquer autres`.

Trois points à connaître :

- Sans positions de haut-parleurs (`hppos`), le plan propose de les disposer en cercle, de 4 à 24, ou de choisir une disposition nommée.
- `Réverb` met en marche Reverb A, avec le préréglage `Salle`, si elle ne l'était pas ; elle n'est plus arrêtée ensuite.
- Le module ne propose pas encore de passer en mono quand les deux canaux sont identiques.

## Les formats standards comme fond de scène

*Demandé par l'auteur le 20 décembre 2026, après l'essai de l'étape 1 ; rien n'est encore écrit.*

Aujourd'hui, le menu du plan propose des cercles de 4 à 24 haut-parleurs, ou une disposition nommée du projet. Un cercle de 8 a ses
haut-parleurs 1 et 2 de part et d'autre de l'avant, puis tourne dans le sens horaire. Ce n'est aucune des trois octophonies usuelles :

| Disposition | Haut-parleur 1 | Ensuite |
|---------------|--------------------------|---------------------------------------------|
| Cercle de 8 | avant gauche, à -22,5° | sens horaire ; le 2 à +22,5° |
| Octo A | avant gauche, à -45° | sens horaire ; le 2 devant, au centre |
| Octo B | devant, au centre | sens horaire ; le 2 à +45° |
| Octo C | avant gauche, à -22,5° | par paires, gauche puis droite, de l'avant vers l'arrière |

Espaces connaît déjà ces formats, mais comme **sources** (201 à 243, `Formats-standard.mSL`) : un fichier 5.1 que l'on joue ou que l'on
déplace. La Scène en a besoin comme **dispositions de haut-parleurs** (`hppos`). Les positions sont les mêmes ; le programme qui écrit
ce fichier (`espaces_formats.py`) pourrait donc écrire aussi les dispositions.

| Question | Proposition |
|------------------------------|-------------------------------------------------------------|
| Où les choisir | le menu du plan : `Haut-parleurs`, puis les noms usuels (Quadriphonie, 5.1, 7.1, Octo A, B, C), et les cercles |
| Le canal LFE | un haut-parleur `Sub` : hors du plan, hors des lois |
| Plusieurs niveaux (5.1.4, 7.1.4, 22.2) | proposés seulement après l'étape 3, l'échelle de hauteur |
| Le nom du format | écrit sur le plan, dans un coin, pour savoir sur quoi l'on travaille |
| Changer de format en cours de travail | les sons gardent leur place dans la salle ; seuls les haut-parleurs changent |

Dans un format comme le 5.1, les haut-parleurs ne sont pas également espacés et l'arrière reste vide. Or le spread se règle sur l'écart
moyen : il faudra écouter si cela suffit.

## La salle de la pièce

*Indications de JFM, 20 décembre 2026 : le nombre de haut-parleurs dépendra de la salle ; sans doute au moins 24, au plus 48, sur une ou deux
hauteurs.*

| Sujet | Aujourd'hui | À faire |
|-----------------------|--------------------------------------------|---------------------------------------------|
| 24 à 48 haut-parleurs sur un cercle | tout fonctionne ; le spread se règle de lui-même sur leur écart | ajouter 32 et 48 au menu du plan ; leurs numéros, que le plan cesse d'écrire au-delà de 24 |
| deux hauteurs | les sons restent au niveau le plus bas | l'étape 3, réduite à deux niveaux : bas, haut, et entre les deux |
| le calcul | 16 sons stéréo sur 48 haut-parleurs : 1536 gains au plus ; une matrice de 84 sur 84, déjà essayée, en compte 7056 | rien |
| composer avant de connaître la salle | les places sont celles de la salle, non des numéros : on change de disposition sans refaire la pièce | les formats standards, et quelques dispositions de 24 à 48 |

**Conséquence proposée** : faire l'étape 3 (la hauteur) avant l'étape 2 (les gestes). La hauteur est déjà dans les données, tableaux compris : les pièces
commencées maintenant la recevront sans rien perdre.

## À demander à la compositrice

1. Sur combien de haut-parleurs travaillera-t-elle chez elle ? (La pièce : 24 à 48, sur une ou deux hauteurs.)
2. Travaille-t-elle chez elle au casque, en stéréo, ou dans un studio équipé ?
3. Utilise-t-elle déjà REAPER, et ses enveloppes d'automation ?
4. Ses sons : beaucoup de sons courts, ou quelques longues séquences ? Combien à la fois ?
5. La mise en espace est-elle fixée avec la pièce, ou jouée en concert ? Dans le second cas, les tableaux deviennent prioritaires,
   avec une surface de contrôle.
6. Pense-t-elle l'espace en lieux (« ici, loin, derrière »), en mouvements, ou en masses ? La réponse dira si le plan est la bonne
   porte d'entrée.
7. Peut-elle apporter trois sons et décrire avec ses mots ce qu'ils devraient faire ? C'est l'épreuve la plus utile : la Scène
   doit le permettre en quelques minutes.

## Les décisions

**Prises par l'auteur, le 20 décembre 2026**

1. Un seul son au départ ; on en ajoute par une cellule, une touche ou un menu, jusqu'à seize par tableau.
2. Un son est une piste, deux canaux, un projecteur.
3. Chaque son a sa couleur. Un son stéréo a deux pastilles, `o` et `+`, couplées ou libres.
4. Le module est en français, et actif au départ.
5. L'automation utilise les 64 curseurs existants.
6. Un geste commence `Avec le son`, par défaut.
7. Le choix `Mono / Stéréo` est fait à la main ; le module se contente de proposer.
8. *(avec JFM)* Cmd fait tourner une paire, Shift l'écarte ; une touche la couple ; seize tableaux, rappelés au clavier ou par une courbe.

**À prendre**

1. Le niveau dans les tableaux : il y est maintenant, puisqu'un tableau garde toute la scène.
2. La hauteur : l'échelle à côté du plan, `Libre` par défaut, `Dôme` en option.
3. Quinze sons automatisables et deux curseurs d'ensemble, ou seize sons et aucun.
