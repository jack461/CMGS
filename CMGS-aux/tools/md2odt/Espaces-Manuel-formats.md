---
title: "Espaces — fragment formats"
lang: fr-FR
---

# Les projecteurs spatiaux

## Les formats usuels

### Lire le nom d'un format

Un format dit combien il y a de haut-parleurs, où ils sont, et dans quel ordre le fichier range leurs canaux. Son nom les compte :

| Nom | Ce qu'il compte | Exemple |
|----------------|-------------------------------------------------|-------------------------------------------|
| deux nombres | à hauteur d'oreille . graves (LFE) | 5.1 : cinq haut-parleurs et un canal LFE |
| trois nombres | à hauteur d'oreille . graves . en hauteur | 7.1.4 : sept, un canal LFE, et quatre en hauteur |
| des « + » | en hauteur + à hauteur d'oreille + en bas ; les LFE ne sont pas comptés | 4+5+1 : quatre, cinq, et un près du sol |
| Auro | tous ensemble . graves | Auro 10.1 : dix haut-parleurs, dont cinq en hauteur, et un canal LFE |

Le canal **LFE** (*Low Frequency Effects*, les effets de graves) n'est pas la somme des graves des autres canaux. C'est un canal à part, pour quelques
effets ; il n'a pas de place dans la salle et va aux caissons.

### Les canaux et leurs places

Les normes désignent les canaux par des abréviations anglaises. Voici leur place : l'azimut est compté depuis l'avant, positif vers la
droite ; l'élévation, depuis l'horizon. Pour une paire (L / R), le canal gauche a l'azimut négatif.

| Canal | Sens | Azimut | Élévation |
|---------------|--------------------------------------|---------------------|-------------|
| L / R | gauche, droite (*left, right*) | ±30° ; ±45° en 4.0 | 0° |
| C | centre | 0° | 0° |
| Lw / Rw | avant élargi (*wide*) | ±60° | 0° |
| Ls / Rs | arrière d'un 5.1 (*surround*) | ±110° ; ±135° en 4.0 | 0° |
| Lss / Rss | côtés d'un 7.1 (*side surround*) | ±90° | 0° |
| Lrs / Rrs | arrière d'un 7.1 (*rear surround*) | ±135° | 0° |
| Cs | centre arrière | 180° | 0° |
| Ltf / Rtf | en hauteur, devant (*top front*) | ±45° (Atmos) ; ±30° (4+5+0, 4+5+1) | 45° ; 30° |
| Ltm / Rtm | en hauteur, au milieu (*top middle*) | ±90° | 60° |
| Ltr / Rtr | en hauteur, derrière (*top rear*) | ±135° | 45° |
| Ltb / Rtb | en hauteur, derrière (*top back*) | ±110° | 30° |
| HL / HR, HC | en hauteur, devant (Auro) | ±30°, 0° | 30° |
| HLs / HRs | en hauteur, derrière (Auro) | ±110° | 30° |
| T | au-dessus de la tête (*top*), la « voix de Dieu » d'Auro | | 90° |
| Bfc | près du sol, devant (*bottom front center*) | 0° | −30° |

Le 22.2 a ses propres noms. À hauteur d'oreille : FL / FR (±60°), FLc / FRc (±30°), FC (0°), SiL / SiR (±90°), BL / BR (±135°) et BC (180°).
« Tp » devant un nom veut dire en hauteur, à 30° : TpFL et TpFR sont à ±45°, TpC est au-dessus de la tête. « Bt » veut dire en bas, à −30° : BtFC
devant, BtFL et BtFR à ±45°.

### Les formats à un seul niveau

![Les formats à un seul niveau, vus d'en haut ; l'auditeur est au centre et regarde vers l'avant. Les nombres sont ceux des canaux du fichier.](images/Espaces-formats-plans.png){width=11.5cm}

- **2.0, la stéréo.** Deux haut-parleurs à ±30°, qui forment avec l'auditeur un triangle équilatéral. Le **2.1** y ajoute un canal LFE, le **3.0**
  un haut-parleur au centre.
- **4.0, la quadriphonie.** Quatre haut-parleurs aux coins d'un carré, sans centre. C'est un format des années 1970, encore courant en musique
  électroacoustique : tous ses côtés se valent.
- **5.1.** Le format du DVD, de la télévision et d'une grande partie du cinéma. Il est fait pour un écran : trois haut-parleurs sur 60° devant, et
  deux pour l'ambiance, un peu en arrière des oreilles. Entre ces deux-là, il reste 140° sans haut-parleur : un son que l'on fait passer
  derrière l'auditeur y perd sa place. Le **5.0** est le même, sans canal LFE.
- **6.1.** Le 5.1, avec un haut-parleur au centre de l'arrière, pour remplir ce vide.
- **7.1.** Les sons d'ambiance ont quatre haut-parleurs : deux sur les côtés, deux derrière. On le trouve au cinéma et sur le Blu-ray. Un mouvement autour de
  l'auditeur y est bien plus régulier qu'en 5.1.

### Les formats à plusieurs niveaux

- **Dolby Atmos : 5.1.2, 5.1.4, 7.1.2, 7.1.4, 9.1.6.** Un 5.1 ou un 7.1, avec deux, quatre ou six haut-parleurs au plafond ; le 9.1.6 élargit aussi l'avant
  (Lw, Rw). Un mixage Atmos ne contient pas un canal par haut-parleur : il a un fond fixe (le *bed*, en 7.1.2 au plus) et des objets que le lecteur
  place selon la salle. Un fichier en 7.1.4 ou en 9.1.6 est un **rendu** de ce mixage ; c'est lui qu'Espaces peut lire.
- **Auro-3D : Auro 9.1, 10.1, 11.1, 13.1.** Une seconde couche au-dessus de la première, à 30° : plus basse que le plafond d'Atmos, elle prolonge vers le haut
  ce que l'on entend devant et derrière. À partir de 10.1, un haut-parleur est au-dessus de la tête.
- **ITU-R BS.2051 : 4+5+0, 4+5+1.** Les dispositions normalisées pour la radio et la télévision. Le 4+5+0 est un 5.1 surmonté de quatre haut-parleurs à 30° ;
  le 4+5+1 en ajoute un près du sol, devant.
- **22.2.** Le format de la télévision japonaise NHK, pour l'image en ultra haute définition : dix haut-parleurs à hauteur d'oreille, neuf en hauteur, trois en bas et
  deux canaux LFE.

![Quelques formats à plusieurs niveaux, vus d'en haut. Plus un haut-parleur est haut, plus il est dessiné près du centre ; le cercle pointillé est à 30°. Ceux du bas sont dessinés hors du cercle.](images/Espaces-formats-hauteur.png){width=13.5cm}

### Les octophonies

![Les trois octophonies d'Espaces, et le cercle de huit haut-parleurs que propose le module Scène.](images/Espaces-formats-octo.png){width=15cm}

Huit haut-parleurs en cercle, tous les 45° : la disposition la plus courante en musique électroacoustique. Aucune norme n'en fixe les numéros, et chaque
studio a les siens. Les noms A, B et C sont donc ceux d'Espaces.

- **Octo A** et **Octo B** ont un haut-parleur devant, au centre. Seul le numéro de départ change : 1 est à l'avant gauche en A, devant en B.
- **Octo C** n'a pas de centre : quatre paires, gauche puis droite, de l'avant vers l'arrière. Une pièce stéréo s'y lit telle quelle sur les canaux 1 et 2.
- Le **cercle de 8** de la Scène a les places d'Octo C, numérotées dans le sens des aiguilles d'une montre.

Entre deux dispositions qui ont les mêmes places, il suffit de permuter les canaux, sans perte, par une simple diffusion (`conf`) :

| Fichier | Salle | Diffusion |
|------------------------|---------|----------------------------------------------------------|
| Octo A | Octo B | `1 > 8 ; 2 > 1 ; 3 > 2 ; 4 > 3 ; 5 > 4 ; 6 > 5 ; 7 > 6 ; 8 > 7` |
| Octo B | Octo A | `1 > 2 ; 2 > 3 ; 3 > 4 ; 4 > 5 ; 5 > 6 ; 6 > 7 ; 7 > 8 ; 8 > 1` |
| Octo C | cercle de 8 | `1 > 1 ; 2 > 2 ; 3 > 8 ; 4 > 3 ; 5 > 7 ; 6 > 4 ; 7 > 6 ; 8 > 5` |

D'Octo A ou B vers Octo C, aucune permutation ne suffit, car les places sont décalées de 22,5° : il faut passer par une source (241 à 243) et une loi de
projection, comme pour tout autre format.

### Un format comme disposition de haut-parleurs

Les sources 201 à 243 servent à **lire** un fichier. Si c'est votre salle qui est dans l'un de ces formats, il faut le dire à Espaces par une disposition
(mot-clé `hppos`). Déposez ces lignes dans la fenêtre, dans un fichier `.mSL` ; elles définissent une disposition nommée et la mettent en usage :

```
settings(data(
    hppos "Octo A" frame -1 1
        1 < -0.7071  0.7071 0,    2 <  0  1 0,
        3 <  0.7071  0.7071 0,    4 <  1  0 0,
        5 <  0.7071 -0.7071 0,    6 <  0 -1 0,
        7 < -0.7071 -0.7071 0,    8 < -1  0 0 ;
    hppos use "Octo A" ;
));
```

Pour un haut-parleur à hauteur d'oreille, d'azimut *a*, on écrit x = sin *a*, y = cos *a* et z = 0. Un caisson de graves porte le mot `Sub` ; il reçoit le canal LFE
et reste hors des lois de projection :

```
settings(data(
    hppos "5.1" frame -1 1
        1 < -0.5 0.866 0,   2 < 0.5 0.866 0,   3 < 0 1 0,
        4 < 0.3 0.9 -0.5 Sub,
        5 < -0.9397 -0.342 0,   6 < 0.9397 -0.342 0 ;
    hppos use "5.1" ;
));
```

Plusieurs dispositions peuvent rester dans le projet. On passe de l'une à l'autre par `hppos use`, par la cellule Speakers du module Configurations, ou par le menu
du plan de la Scène (« Dispositions »).
