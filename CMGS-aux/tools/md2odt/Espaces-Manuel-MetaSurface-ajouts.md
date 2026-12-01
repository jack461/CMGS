---
title: "Espaces — MetaSurfaces, ajouts du 2026-12-01"
lang: fr-FR
---

# Les MetaSurfaces

## Les panneaux Power et Brush

En option, deux panneaux à droite de la surface règlent le pinceau à la souris : la dernière entrée du menu Actions
(Panels Power and Brush), ou la touche d, les montre ou les cache, pour chaque vue (sauvé avec le projet). Ils
demandent une vue assez large ; la surface se réduit pour leur faire place. Le curseur y prend la forme de quatre
flèches.

- Power : le profil d'énergie du pinceau, du bord au centre et retour ; un glissé vertical le règle (comme la
  cellule 9).
- Brush : un carré dont un point donne la largeur (vers la droite) et la hauteur (vers le haut) du pinceau : la
  largeur vaut Spread × √Stretch, la hauteur Spread / √Stretch. Un glissé règle à la fois Spread (√(largeur × hauteur))
  et Stretch (largeur / hauteur). L'échelle est cubique, fine vers les petits pinceaux ; des traits fins marquent 1/64,
  1/16 et 1/4. Shift + glissé vertical : Spread seul, avec un curseur haut / bas. Clic droit : Stretch 0,25 (haut et
  étroit), 0,5, 1 (rond), 2, 4 (large et bas) ; Spread 15 % (la valeur par défaut).

Les Sound Brushes ont les mêmes panneaux, montrés par défaut (voir « La Sound Brush »).

## Le clavier et les alertes

La souris sur le module :

| Touche | Action |
|------------|------------------------------------------------------|
| x | Play / Edit ; d'Edit à Play, si le son ne revient pas de lui-même (il ne jouait pas avant Edit), il part aussitôt, sans fondu |
| h | Play : le pinceau sur la souris ou tenu ; Edit : le pinceau montré ou caché (comme la cellule 15) |
| b | le pinceau sur la souris ou sur le chemin (comme la cellule 24) |
| j | en Play, départ ou arrêt du son avec un fondu (comme un clic gauche sur la cellule 21) ; sur un chemin, le mouvement repart de son début, comme Restart |
| p | Pause (comme un clic gauche sur la cellule 22) |
| d | les panneaux Power et Brush, montrés ou cachés |
| e | Record : départ ou fin de l'enregistrement du pinceau |

Les alertes. Un projecteur ne peut être piloté que par une vue à la fois. Si une autre vue (une MetaSurface ou une
Sound Brush) pilote déjà le projecteur de la MetaSurface, le son ne part pas, et une bande en bas du module l'annonce en
couleur vive (rouge sur les fonds clairs, orange sur les fonds sombres) : « MetaSurface A : the projector 1 is driven by
Sound Brush B ». La bande dit aussi quand la MetaSurface n'a pas de diffusion ou pas de projecteur. Elle disparaît d'un
clic sur elle, par la cellule Play / Edit, par la touche x, ou dès que la vue obtient le projecteur ; le message est
aussi écrit dans le journal.
