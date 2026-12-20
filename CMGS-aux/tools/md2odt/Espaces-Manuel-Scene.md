---
title: "Espaces — fragment tutoriel Scène"
lang: fr-FR
---

# Présentation

## Tutoriel : mettre des sons en scène

Les pages précédentes décrivent ce que fait Espaces : passer d'une matrice à une autre. On peut aussi commencer par l'autre bout, en oubliant les matrices :
voir la salle d'en haut, y poser des sons, et les déplacer à la souris. C'est ce que fait le module **Scène**. Il suffit pour débuter, et tout ce qu'on y
place se retrouve ensuite dans les autres modules d'Espaces.

Il vous faut un ou deux sons, et une installation de huit haut-parleurs, ou un casque.

### Préparer la piste

1. Créez une piste dans REAPER, nommez-la « Scène » et donnez-lui **8 canaux** (fenêtre de routage de la piste), même si vous travaillez au casque.
2. Envoyez ses sorties vers vos huit haut-parleurs. Au casque, gardez la sortie habituelle.
3. Posez un son stéréo sur cette piste, et ajoutez-lui l'effet **Espaces**.
4. Dans le dossier de REAPER, allez dans « Data > CMGS-data > Scripts » et déposez le fichier « Scene.mSL » dans la fenêtre du plugin.

Le module « Scène » s'ouvre dans l'onglet courant. Il est déjà en marche, et votre son est en scène : lancez la lecture, vous l'entendez devant vous.

### Le plan

Le plan montre la salle vue d'en haut, l'avant en haut de l'image. Les petits carrés sont les haut-parleurs. Ils s'éclairent selon ce qu'ils reçoivent du son
choisi : vous voyez ce que vous entendez.

Vos haut-parleurs ne sont pas disposés ainsi ? Faites un clic droit sur un endroit vide du plan, puis « Haut-parleurs en cercle » et leur nombre. « Dispositions »
propose celles qui portent un nom dans votre projet (voir « Les formats usuels »). Si le plan demande « Où sont les haut-parleurs ? », cliquez-le : c'est le
même menu.

![Le plan de la Scène (schéma). Le son 1, stéréo, est le son choisi ; le son 2 est mono.](images/Espaces-Scene-plan.png){width=15cm}

Le haut-parleur 1 du plan doit être le haut-parleur 1 de la salle. Vérifiez-le maintenant : cliquez `Mono`, mettez `Spread` à 0 %, posez la
pastille sur un haut-parleur, puis sur le suivant, et écoutez d'où vient le son. Cliquez ensuite `Stéréo`.

### Écouter au casque

Cliquez la cellule `Casque`. Les canaux 1 et 2 de la piste deviennent une réduction stéréo de la salle, entendue par un auditeur placé au centre et tourné
vers l'avant. La gauche et la droite y sont nettes, la distance aussi. L'avant et l'arrière s'y distinguent mal : ne jugez pas un son placé derrière sans
l'avoir écouté dans une salle. `Salle` rend les haut-parleurs.

### Placer, éloigner

Tirez la pastille pendant la lecture. Promenez-la le long des haut-parleurs, puis à travers la salle.

Poussez-la ensuite **au-delà** des haut-parleurs : le son faiblit et se fond dans la réverbération. Il s'éloigne. Plus loin encore, il ne s'entend plus, et la
ligne sous le plan vous le dit. La salle rapetisse pour que la pastille reste visible ; elle reprend sa taille quand le son revient.

Au centre exact, tous les haut-parleurs sont à la même distance : le son vient de partout, donc de nulle part. Pour placer un son, restez près des
haut-parleurs.

### Les quatre réglages

| Réglage | Ce qu'il fait |
|------------------|-------------------------------------------------------------------------|
| `Niveau` | le volume du son, du silence à 0 dB |
| `Spread` | l'étalement du son sur les haut-parleurs : 0 %, le plus proche seul ; 20 % (au départ), un seul, ou deux s'il est entre eux, avec des passages sans à-coups ; 50 %, un côté de la salle ; 100 %, tous |
| `Réverb` | la part du son envoyée dans la réverbération |
| `Résonance` | la durée de cette réverbération, en secondes ; elle est commune à tous les sons |

Essayez le spread sur un son bref et clair, puis sur un son long et grave. À 0 %, on situe le premier avec précision ; le second paraît
large quand même, car l'oreille localise mal les graves.

### Un son stéréo a deux pastilles

La pastille `o` est le canal gauche, `+` le canal droit. Elles se déplacent ensemble tant que la cellule `✓ Couplés` est allumée ; éteinte, elle devient
`Couplage`.

- Pour les écarter, tenez **Alt** pendant que vous tirez l'une d'elles : elle seule bouge.
- Pour les rendre indépendantes, cliquez `✓ Couplés` : la cellule devient `Couplage`. La petite marque, entre les deux, les déplace encore ensemble.
- Pour faire **tourner** la paire, tirez `o` ou `+` avec **Cmd** (Ctrl sous Windows). Pour l'**écarter** ou la resserrer, tirez avec **Shift**. Son
  milieu ne bouge pas. Avec les deux touches, la pastille suit la souris et l'autre lui reste opposée.
- La touche `c` couple ou découple les pastilles.
- Si votre fichier est un son mono, cliquez `Mono` : il n'a plus qu'une pastille, et ses deux canaux sont mélangés.

Une paire serrée est un objet que l'on place. Une paire très ouverte, un canal devant, l'autre derrière, devient un espace dans lequel on se trouve.

### Ajouter un deuxième son

Chaque son est une piste de REAPER, qui arrive sur deux canaux d'Espaces :

| Son | Canaux d'Espaces |
|---------|----------------------|
| 1 | 1 et 2 |
| 2 | 3 et 4 |
| 3 | 5 et 6 |
| *n* | 2*n* − 1 et 2*n*, jusqu'au son 16 |

Ce sont les canaux par défaut. Le menu du son, par un clic droit sur sa pastille ou sa cellule, a deux sous-menus, `Canal G` et `Canal D` : chacun donne
à ce canal l'une des entrées de la piste, au choix. La même entrée peut servir deux fois ; un fichier mono sur l'entrée 5, par exemple, prend l'entrée 5
pour ses deux canaux.

1. Créez une deuxième piste avec votre second son. Retirez son envoi vers le Master, pour ne pas l'entendre deux fois.
2. Envoyez-la vers la piste « Scène », des canaux 1/2 vers les canaux **3/4**.
3. Dans le module, cliquez `+ Ajouter` : le son arrive devant. Ou bien appuyez sur la touche `a`, la souris sur le plan : il arrive sous la souris.

Chaque son a sa couleur, la même sur le plan et dans sa cellule. Un clic droit sur sa pastille ouvre son menu : `Renommer...`, `Couleur`, et le reste. Au-delà de
quatre sons, il faut plus de 8 canaux à la piste : deux par son, et toujours au moins autant que de haut-parleurs.

### Écouter un son parmi les autres

`Mute` fait taire le son choisi ; `Solo` fait taire les autres. `Masquer autres` ne montre que lui sur le plan, sans rien changer à ce que l'on entend.

Dans la cellule d'un son, la pastille de gauche est sa couleur, celle de droite son état :

| Pastille de droite | Le son |
|-------------------------|---------------------------------------------|
| verte | est en scène |
| verte, cerclée de rouge | est en scène, mais un autre, en solo, le fait taire |
| rouge | est en mute |
| jaune | est en solo |
| noire | est hors de scène |

### Faire sortir, supprimer, annuler

| Geste, la souris sur le plan | Effet |
|----------------------------------|-------------------------------------------------------------|
| Retour arrière | le son choisi sort de scène ; sa cellule et ses réglages restent, et un clic sur la cellule le ramène où il était |
| Suppr (fn et Retour arrière sur un petit clavier de Mac) | le son est supprimé |
| `z`, ou la cellule `Annuler` | revient en arrière, jusqu'à 32 fois |

Ces commandes sont aussi dans le menu du son. La Scène est sauvée avec le projet REAPER.

### Garder des tableaux

Un **tableau** est un instantané de toute la scène : les sons présents, leurs places, leurs réglages. Vous pouvez en garder seize.

1. Placez vos sons, puis cliquez la case `1` : la scène y est notée.
2. Déplacez tout, puis cliquez la case `2`.
3. Cliquez `1`, puis `2` : vous passez d'une scène à l'autre. Réglez `Passage` à 4 s et recommencez : les sons vont d'une place à l'autre.

| Pour | Faire |
|----------------------------|------------------------------------------------------------|
| rappeler un tableau | un clic sur sa case, ou son chiffre au clavier (`0` pour le 10) |
| aller au suivant, au précédent | les flèches droite et gauche |
| remplacer un tableau, l'effacer | un clic droit sur sa case |

Un point après le numéro (« 2 • ») dit que la scène a changé depuis. Le nom et la couleur d'un son ne font pas partie des tableaux.

**Dans le temps de la pièce.** Sur la piste « Scène », affichez l'enveloppe du paramètre `Ctl 61 (Scene : tableau)`. Ses valeurs sont les numéros des
tableaux ; 0 ne commande rien. Donnez aux points la forme *Square* : le tableau change à l'instant du point, dans le temps de `Passage`. Avec une pente
entre deux points, c'est la courbe qui fait le passage ; elle traverse alors les tableaux intermédiaires.

Vous pouvez aussi jouer les tableaux en écoutant : mettez l'enveloppe en écriture (Touch ou Write), lancez la lecture, et rappelez-les au clavier.

### Trois exercices

1. **Le dialogue.** Deux sons mono, l'un devant à gauche, l'autre derrière à droite, `Spread` à 0 %. Écoutez. Passez les deux à 50 %, puis rapprochez-les :
   à partir de quand ne sont-ils plus deux ?
2. **Le lointain.** Un son au fond de la salle, presque inaudible. Pendant la lecture, ramenez-le lentement jusqu'à vous, puis recommencez avec `Résonance` à 6 s.
3. **L'enveloppe.** Un son stéréo long, les deux pastilles très écartées, `Spread` à 40 %. Ajoutez un son bref et sec, à 0 %, que vous placez par-dessus. Le premier
   fait le lieu, le second y fait l'événement.

### Si l'on n'entend rien

| Vérifiez | Remède |
|-----------------------------------|------------------------------------------------------------|
| le bouton avant le titre du module | il doit être allumé |
| la ligne sous le plan | elle dit si le son est trop loin, hors de scène, ou si ses canaux manquent |
| la cellule du son | verte, elle est bonne ; cerclée de rouge, un autre son est en solo |
| le nombre de canaux de la piste | deux par son, et autant que de haut-parleurs |
| l'envoi de la piste du son | vers les canaux de son numéro : 3/4 pour le son 2 |
| `Salle` ou `Casque` | en `Casque`, seules les sorties 1 et 2 sonnent |

### Et ensuite

La Scène place les sons et passe d'un tableau à l'autre ; elle ne dessine pas encore de trajets. Pour aller plus loin, choisissez un son et cliquez `Ouvrir` : Espaces
montre, dans un autre onglet, le module Space A du projecteur qui porte ce son, avec sa source, sa loi et ses trajectoires (voir « Les projecteurs spatiaux »).
Le son 1 est porté par le projecteur 1, le son 2 par le projecteur 2, et ainsi de suite. Quand vous arrêtez la Scène avec le bouton placé avant son titre, les
projecteurs retrouvent ce qu'ils faisaient avant elle.
