---
title: "CMGS — fragment GUI : titres et cadres des modules"
lang: fr-FR
---

# Les modules communs

## GUI

### Les titres et les cadres des modules

Les deux dernières colonnes du pad règlent le titre et le cadre de tous les modules de l'application :

| Cellule | Réglage |
|----------------------------|------------------------------------------------------------------------------|
| Title | la taille des titres (100 à 250 %) : la bande du titre grandit, le contenu du module descend |
| Title: frame, accent, text | la couleur des titres : celle du cadre du module, l'accent du thème (rendu lisible sur le fond) ou celle des textes |
| Title: Std, Bold, Italic, Bold italic | le style des titres (une police sans italique les laisse droits) |
| Title font | la police des titres : Std (celle de l'application) ou l'une des polices de la liste ; le clic droit ouvre la liste |
| Module frame | le cadre des modules : Auto (selon le thème et le style : aucun cadre en Soft), None (aucun), Rect, Round |
| M. radius | le rayon des coins d'un cadre Round (0 à 20 unités) |
| M. thick | l'épaisseur du cadre (1 à 4 unités, vers l'intérieur du module) |
| M. color | la couleur du cadre : celle du thème (Border), l'accent du thème (Accent), celle des textes (Text) ou grise (Grey) |
| M. light | éclaircit (1 à 80 %) ou assombrit (−80 à −1 %) le cadre, et le rend plus opaque ; 0 : sa couleur telle quelle |

La cinquième cellule de la colonne des titres est vide. Les valeurs de départ sont celles de l'application : Interstys
a des titres plus grands que les autres plug-ins.

La liste des polices compte 16 noms au plus. Celle d'usine propose Helvetica, Helvetica Neue, Arial, Verdana, Trebuchet
MS, Gill Sans, Optima, Avenir Next, Futura, Geneva, Georgia, Times New Roman, Palatino, Baskerville, Courier New et
Monaco ; la clé `fontlist` la remplace par d'autres polices du système (§ 8.7.9). La liste est enregistrée avec le
projet, mais ne fait pas partie du défaut de l'utilisateur.
