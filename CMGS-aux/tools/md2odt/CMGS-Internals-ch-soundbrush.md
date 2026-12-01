---
title: "CMGS — fragment Sound Brush"
lang: fr-FR
---

# La Sound Brush d'Espaces

*Conçue le 30 novembre 2026 d'après le dessin de J.-J. Girardot (`JJG-SoundBrush.png`) et sa description, réalisée du
30 novembre au 1er décembre 2026 (les étapes 1 à 5 de la conception, puis les demandes de l'auteur après ses essais). Le
code : `Espaces-SoundBrush.jsfx-inc` (préfixe `sb_`), sur le moteur de la MetaSurface (`Espaces-MetaSurface.jsfx-inc`,
préfixe `ms_`). Le manuel d'Espaces la décrit pour l'utilisateur (chapitre « La Sound Brush »).*

## Principe

Une Sound Brush est une matrice de diffusion (N entrées × P sorties, jusqu'à 128 × 128) que l'on peint. Un pinceau se
déplace au-dessus de ses cases ; chaque case qu'il couvre monte vers une valeur, qui retombe à 0 quand il ne la couvre
plus. La valeur de la case (r, c) est le gain de l'entrée A[r] vers la sortie B[c]. La matrice ainsi peinte devient la
consigne d'un projecteur, comme celle d'une MetaSurface.

Le pinceau est celui de la MetaSurface : il suit la souris ou une trajectoire (A … D, mix, glide, dynamique, placement),
il peut être tenu, enregistré, simulé, mis en pause ; sa rotation, la vitesse de son mouvement, le mix, et (propres à la
Sound Brush) son étalement, son profil, le volume et son décalage peuvent être modulés par des courbes. Seuls changent ce
qu'il couvre (des cases et non des zones de configurations) et ce qu'il produit (des gains case par case et non des
parts de configurations).

## Le dessin d'origine

| Repère | Rôle | Réalisation |
|------|------------------------------|------------------------------|
| C | La matrice : les entrées en lignes, les sorties en colonnes ; chaque case montre sa valeur en couleur. | `sb_Draw` : les cases actives en orange (leur valeur : l'opacité), les cases sous le pinceau teintées, le contour du pinceau (`sb_DrawBrush`). |
| A | La permutation des entrées : les numéros des lignes, à gauche. | `sb_pa`, cellule 4 du pad. |
| B | La permutation des sorties : les numéros des colonnes, en haut. | `sb_pb`, cellule 5. |
| D | Power et Spread : une surface XY à droite de la matrice, la courbe du profil au-dessus. | Les panneaux Power et Brush (`sb_DrawD`) ; aussi dans les MetaSurfaces, en option (`ms_Pan*`). |
| E | Attack, Release, Volume. | Ligne 3 du pad. |
| F | Shape et la vitesse de rotation. | Ligne 2 du pad (Shape, Width, Height, Rotation, Angle). |

## Les données

La bibliothèque. Les entrées SB1 … SB32 sont les entrées 32 … 63 de la bibliothèque du moteur (`MS_NE` = 64 ;
`MS_NLIB` = 32 reste celui des MetaSurfaces ; `SB_E0` = 32). Une entrée de Sound Brush n'a pas de configurations : ses
réglages propres sont dans la place des configurations (`ms_eCf + k`) :

| k | Nom | Contenu |
|------|------------|------------------------------------------|
| 0, 1 | `sb_cRows`, `sb_cCols` | les lignes, les colonnes (0 : Auto, les entrées et les sorties utilisées par Espaces, `channelsinp`, `channelsout`) |
| 2 | `sb_cLaw` | la loi des gains : 0 Raw, 1 Power |
| 3, 4 | `sb_cW`, `sb_cH` | la largeur et la hauteur du pinceau, en cases (0 … 128) |
| 5, 6 | `sb_cAK`, `sb_cBK` | le genre des permutations A et B, pour leur libellé : 0 l'identité, 1 changée, 2 au hasard, 3 inversée, 4 décalée à gauche, 5 décalée à droite, `SB_PKS` + k la permutation enregistrée k |
| 7 | `sb_cVer` | la version des réglages (2 : le pinceau ; une entrée plus ancienne reçoit ses valeurs par défaut, `sb_Upgrade`) |
| 8 … 19 | `sb_cMod` | les modulateurs 3 … 6 (trois valeurs chacun : la courbe + 1, le cycle, la profondeur) |

Les réglages communs gardent leur numéro (`ms_sProj`, `ms_sSpread`, `ms_sPower`, `ms_sShape`, `ms_sOffset`,
`ms_sRot`, `ms_sAngle`, `ms_sVol`, `ms_sLat`, `ms_sAtt`, `ms_sRel`, les trajectoires, les modulateurs 0 … 2, la couleur
du chemin). Spread est ici un facteur (0,1 … 10, 1 par défaut) ; Attack et Release vont de 0 (immédiat) à 60 s.

Les permutations. `sb_pa`, `sb_pb` : `SB_NMAX` (128) valeurs par entrée, une permutation de 1 … 128 dont les n premières
(autant que de lignes ou de colonnes) sont une permutation de 1 … n ; `sb_PermFix` la rétablit quand la taille change
(les numéros encore valides gardent leur ordre, les autres suivent). Les permutations enregistrées sous un nom (`sb_pl` :
64, communes à toutes les Sound Brushes : utilisée, n, le nom, les valeurs).

Les vues. Les vues « Sound Brush A » … « D » sont les vues 4 … 7 du moteur (`MS_NV` = 8, `MS_NVM` = 4, `SB_V0` = 4) ;
leurs emplacements `ms_vw` 8 (`ms_vPan`, les panneaux d'une MetaSurface) et 9 (`ms_vPanH`, les panneaux d'une Sound Brush
cachés) sont nouveaux. Les valeurs des cases de chaque vue (`sb_va`, 128 × 128), les cibles (`sb_tg`), les cases sous le
pinceau (`sb_fl`) et les cases actives (deux listes `sb_l0`, `sb_l1`) sont propres à la vue.

La sauvegarde : les entrées et les vues avec celles des MetaSurfaces (`ms_Serialize`, l'enregistrement `msf3`) ; les
permutations (`sb_Serialize`, l'enregistrement `sbr1`, le dernier de @serialize).

## Le pinceau

La géométrie se compte en cases (`sb_Brush`). Le pinceau a un centre, une largeur W et une hauteur H, un Spread s, une
forme S (cercle 0, carré 1, croix 2, et les formes intermédiaires : `ms_Rho`), un angle (0 : la largeur le long des
colonnes ; dans le sens des aiguilles d'une montre) et une rotation (`ms_ph`, tours par seconde). Ses demi-axes sont
hx = s · W / 2 et hy = s · H / 2. L'Offset écarte son centre de la croix (la souris ou le chemin) de Offset × le plus
grand demi-axe (une demi-case au moins), dans la direction de l'angle (0 : vers le haut) : avec la rotation, le pinceau
tourne autour de la croix. La croix peut sortir de deux cases de la matrice (`SB_MRG`).

Rotation à 0 : la phase de la rotation est versée dans l'angle (`sb_Step`) ; le pinceau ne bouge pas et l'angle est
désormais exact (le trait de la croix au centre horizontal à 90° ou 270°, vertical à 0° ou 180°).

La cible d'une case (`sb_Target`) : le point de la case le plus proche du centre, dans le repère tourné du pinceau, sa
distance au centre rapportée au contour de la forme, r ; un demi-axe nul ne laisse passer que la colonne (ou la ligne)
du centre. Le profil est celui de la MetaSurface : p(r) = (1 − r)^γ, γ = 8^P, P ∈ [−1, 1] (`ms_Prof`).

Seules sont calculées les cases du rectangle qui contient le pinceau et les cases actives : le coût ne dépend pas de la
taille de la matrice.

## Les cases

À chaque passage de @gfx (`sb_Frame` → `sb_Step`, même fenêtre fermée), en mode Play : le pinceau posé, la cible de
chaque case est p(r), sinon 0 ; la valeur va vers sa cible, de 0 à 1 en Attack, de 1 à 0 en Release (linéairement ;
immédiatement après un clic droit, `sb_imm`). En mode Edit, les valeurs ne bougent plus. Le pinceau se pose et se lève
par un clic sur la matrice, la cellule 21, la touche j, le départ et la fin (Once) d'une trajectoire. Il n'y a pas de
fondu global.

## Les gains

Deux lois (Law) :

- Raw : g = V · a, avec V le volume ;
- Power : g = V · a · m / √(Σ a²), m la plus grande valeur de la ligne, la somme sur la ligne : chaque entrée garde la
  puissance de sa case la plus forte, quel que soit le nombre de sorties couvertes.

V est le volume (dB) multiplié par 1 + profondeur × F du modulateur Volume. La matrice du projecteur est composée avec
ses diffusions d'entrée et de sortie, comme le fait `confload` : sortie-diffusion × G × entrée-diffusion (`sb_IndBuild`
met la diffusion d'entrée en listes, `cf_Src` donne celle d'une sortie).

## La publication

Elle est propre à la Sound Brush (la MetaSurface publie des parts de configurations). `sb_Publish` (@gfx) : quand les
valeurs ou les réglages ont changé (et à chaque passage si le volume est modulé), une liste creuse (indice de la matrice,
gain) dans un double tampon (`sb_pk`, `sb_pg`), la durée d'interpolation (Latency, la période des publications au moins ;
5 ms pour un départ immédiat) et un numéro de séquence écrit en dernier ; une liste n'est écrite que quand @block a lu la
précédente. @block (`sb_BlockHook`, dans la boucle des projecteurs, après `ms_BlockHook`) écrit la consigne
(`prx_pcons`, les autres coefficients à 0) et son interpolation. La prise et la libération du projecteur sont celles de
la MetaSurface (`ms_Take` : le mode manuel ; refusée si une autre vue le pilote ; `ms_Release` : sa configuration
rechargée) ; le pinceau posé en Play le prend, quitter Play ou changer de projecteur le rend et lève le pinceau (ce
n'est pas un bypass, à la différence de la MetaSurface).

## Le moteur commun

Communs avec la MetaSurface : le pinceau sur la souris ou tenu (`ms_att`), les trajectoires et leur placement
(`ms_PlMouse`, `ms_PathDraw`), le mouvement (`ms_Motion` ; l'aspect de la surface : colonnes / lignes, pour que les
chemins gardent leur forme), Record (`ms_RecStep`), Simulate, la pause (`ms_pz`, `ms_pzr`), les modulateurs
(`ms_ModStep`), les cellules 22 et 24 à 53 du pad (`ms_Pad47`, `ms_PadCell`, `ms_Drag`), les settings et les exports.

Les modulateurs ont été généralisés (2026-12-01) : `ms_ModQ(j)` donne le premier réglage du modulateur j (0 … 2 : dans
les réglages ; 3 … 6 : à la place des configurations, `ms_sSbMod` = `ms_eCf` − `ms_eSet` + `sb_cMod`), `ms_ModNm(j)` son
nom, `ms_ModN(e)` le nombre de modulateurs de l'entrée (3, ou `MS_NMOD` = 7). Leurs phases (`ms_mph`) sont 7 par vue ;
leurs têtes de lecture dans les modules Curves vont jusqu'à 48 (`CRV_PHN`). Leurs effets : Spread × (1 + d F), Power
+ d F, l'amplitude × (1 + d F), Offset + d F. Le menu de leur courbe ouvre un module Curves dans l'onglet
(`ms_OpenCurves`).

## L'interface

Le module (`show_SoundBrush_Pad`) : le pad, puis la matrice avec les numéros A à gauche et B en haut, à sa droite les
panneaux Power et Brush, et sous la vue une bande d'alerte quand il le faut.

- Le pad : 8 lignes de 8 cellules (`SB_PSIZ` = 64) ; ligne 1 la Sound Brush, le mode, Rows, Cols, A, B, le projecteur,
  Actions ; ligne 2 le pinceau ; ligne 3 le son, l'état, Pause, Clear ; lignes 4 à 7 celles de la MetaSurface (54 :
  Offset) ; ligne 8 les modulateurs 3 … 6. Les cellules de valeurs suivent la règle « Std » (`sb_VRange`, `sb_VDef`,
  `sb_VNm`, `sb_Drag` : glisser ou Cmd + glisser, Cmd + clic droit, Cmd + Shift + clic gauche) ; Rows et Cols se
  glissent de 1 à 128 (logarithmique).
- La matrice : la souris (`sb_Mouse`) ; les numéros glissés l'un sur l'autre s'échangent ; clic droit, le menu de la
  permutation (l'identité, au hasard, inversée, décalée à gauche ou à droite, enregistrée sous un nom, reprise,
  retirée).
- Les panneaux (`sb_DrawD`) : le profil (un glissé vertical : Power) ; le carré Brush, W et H en loi cubique jusqu'à
  `sb_XMax` = min(128, 2 max(N, P)), Shift : Spread ; le curseur à quatre flèches (haut / bas pour Spread).
- Les touches (le module sous la souris) : x Play / Edit (d'Edit à Play, le pinceau posé aussitôt), h tenu, b chemin,
  j posé / levé (le chemin depuis son début), p pause, d les panneaux, e Record.
- La bande d'alerte (`ms_alK`, `ms_AlertH`, `ms_AlertDo`, communes aux deux modules) : le projecteur piloté par une autre
  vue, pas de projecteur, pas de configuration ; effacée par un clic sur elle, la cellule Play / Edit, la touche x, le
  projecteur obtenu.
- Freeze (Actions) : `sb_Freeze` met la matrice telle qu'elle sonne (sans les diffusions du projecteur) dans une
  configuration nouvelle de la bibliothèque, par le Conf Editor (`ce_Adopt`, puis `ce_SaveCur`).

## Les settings et les exports

Un bloc `SoundBrush n …` (`mst_Meta(1)` dans `Espaces-Set-Table`) : les clés des MetaSurfaces sauf zone, aspect,
surface, band, stretch, rule, edge (2456) ; rows, cols, law, width, height, inputs, outputs (2457), modspr, modpow,
modvol, modoff. Lu dans une zone de travail, mis en attente si toute l'analyse réussit (`mst_Stage` ; les drapeaux
`MST_TF` = `ms_sSbMod` + 12), pris par `sb_TbTake` dans `sb_Frame`. Les exports (`ms_ExportK(e, 1)`, `ms_XpEntry`),
le dépôt d'un fichier sur une vue (`ms_DropTarget`). Les erreurs 2455 à 2458 ; le test `Ex-3011`.

## Les étapes

1. La matrice et les permutations (commit df38abf).
2. Le pinceau et le son (f06c590).
3. Le mouvement avec le moteur de la MetaSurface (dd78d15) ; l'Offset (1959364).
4. Les settings, les exports, le dépôt (7bd4ccc).
5. Les demandes de l'auteur du 1er décembre : la règle Std, les modulateurs 3 … 6, l'angle exact, les panneaux, les
   touches, le module Curves depuis le menu (a5f0e55) ; les alertes, les panneaux commutables (ce23bf4) ; Shift left /
   right (fc7d1f7) ; le chapitre du manuel (51c13c9) ; Freeze.

Pistes : Simulate sans son (le pinceau peint sans prendre le projecteur, la vue Space montre les énergies, comme pour la
MetaSurface) ; la surface AKAI APCmini (faders et pads pour la Sound Brush et la MetaSurface).
