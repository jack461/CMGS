---
title: "CMGS — boutons rotatifs et disposition des contrôles"
lang: fr-FR
---

# Pads, sliders, afficheurs et menus

## Les sliders

### Les boutons rotatifs

Dans plusieurs modules, les réglages peuvent être présentés en boutons rotatifs plutôt qu'en sliders : les modules
Readers, Writers, Effects, Controls et Line d'Interstys, Global et Meta-Set d'Espaces, les modules des lecteurs (en mode
édition), Control Sliders et Random States du Game Master. Le choix se fait pour chaque module : dans le menu des
modules (Shift + clic droit), Modules Disposition ▷ Dials or sliders ; dans le menu Actions des modules Readers, Writers
et Effects d'Interstys (Dials or sliders) ; ou dans le menu d'un contrôle : Show sliders (this module) pour un bouton,
Show dials (this module) pour un slider.

Les boutons sont rangés en grille, dans l'ordre des sliders qu'ils remplacent, autant par ligne que la largeur du
module le permet ; les suivants passent à la ligne. Sous chaque bouton, le nom du réglage et, en gras, sa valeur. L'arc
coloré part du minimum, ou du centre quand la plage est symétrique autour de 0 (de −1 à +1 par exemple : l'aiguille est
alors verticale à 0) ; un point sur l'anneau marque la valeur par défaut.

| Geste                                              | Effet                                                                                                   |
|----------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------|
| glisser (bouton gauche, ou Cmd + bouton gauche)    | verticalement, le réglage rapide : toute la plage en 200 unités environ (vers le haut, la valeur augmente) ; horizontalement, le réglage fin, dix fois plus lent (vers la droite, la valeur augmente) |
| Cmd + Shift + clic                                 | la remise à zéro (la même que celle du slider)                                                           |
| Cmd + clic droit                                   | une fenêtre pour taper la valeur                                                                         |
| clic droit                                         | le menu du bouton                                                                                        |
| Alt, la souris sur le bouton                       | le libellé complet du réglage                                                                            |

Le menu d'un bouton propose : taper une valeur ; la remise à zéro ; la taille des boutons du module (Small, Medium,
Large, Very large) ; leur arc (Auto, From the minimum, From the centre, From the default) ; l'espace entre les boutons
et leur position ; les contrôles affichés (voir « La disposition des contrôles ») ; la présentation par défaut (voir
« Les présentations par défaut ») ; le retour aux sliders.

La position et l'espace des boutons. Position of the dials ▷ Spread over the width (par défaut) : les boutons se
partagent toute la largeur du module ; Left, Centre ou Right : les cellules ont une largeur fixe, la grille ne prend que
la largeur de ses boutons et se place à gauche, au centre ou à droite du module. More space ▷ +1, +2, +5, +10, +20 et
Less space ▷ −1, −2, −5, −10, −20 élargissent ou rétrécissent les cellules (4 unités par cran, à partir de la largeur
habituelle) ; depuis Spread over the width, la grille reprend sa dernière position (au centre par défaut). La hauteur
des lignes ne change pas ; quand les boutons débordent sur la ligne suivante, ils restent alignés dans les mêmes
colonnes. Une ligne grisée du menu rappelle l'espace choisi.

Dans le Game Master, le clic droit sur un bouton garde son rôle habituel (choisir le paramètre affiché, le déplacer, le
retirer) ; le menu du bouton s'ouvre alors par Alt + clic droit.

### La disposition des contrôles

Dans les mêmes modules (sauf ceux du Game Master, qui ordonnent leurs paramètres à leur façon), l'utilisateur choisit
l'ordre des contrôles, sliders ou boutons, et ceux qui sont affichés.

Déplacer un contrôle : Cmd + Alt + Shift + glisser. Le contrôle saisi est encadré ; les autres s'écartent à mesure qu'il
avance, comme les icônes du Dock de macOS. Les sliders se déplacent de haut en bas, les boutons dans leur grille.

Afficher ou masquer des contrôles : le clic droit sur un contrôle ouvre son menu. Pour un slider de ces modules, ce clic
n'est donc plus la remise à zéro : Cmd + Shift + clic, ou l'entrée Reset du menu, la font ; Cmd + clic droit ouvre une
fenêtre pour taper la valeur. Le sous-menu Controls shown liste les contrôles de cette partie du module, cochés quand
ils sont affichés : choisir un contrôle l'affiche ou le masque. Le dernier contrôle affiché ne peut pas être masqué
(il donne accès au menu). Show all les affiche tous ; Reset the order (and show all) rend au module l'ordre d'origine
de ses contrôles et les affiche tous.

La largeur des libellés des sliders. Le menu d'un slider propose aussi Wider labels ▷ +1, +2, +5, +10, +20 et Narrower
labels ▷ −1, −2, −5, −10, −20 : les libellés de tous les sliders du module deviennent plus larges ou plus étroits que leur
largeur automatique (celle du plus long libellé du module), de 4 unités par cran ; Width of the labels : auto rend la
largeur automatique. Une ligne grisée du menu rappelle la largeur choisie.

Un contrôle est reconnu par son nom (le libellé sans sa valeur) : un module dont le contenu change (le mode d'un reader,
le type d'un effet) retrouve, pour chaque contenu, l'ordre et les contrôles masqués qu'on lui a donnés. Un module qui a
deux groupes de contrôles (Readers et Writers d'Interstys, avec les profondeurs de leurs entrées de modulation ; Global
d'Espaces, avec les volumes des projecteurs) a deux listes distinctes : on ne déplace pas un contrôle d'un groupe à
l'autre.

Les dispositions et les présentations sont sauvées avec le projet, avec les hauteurs des modules.

### Les présentations par défaut

La présentation d'un module — sliders ou boutons, la taille, l'arc, l'espace et la position des boutons, la largeur des libellés des sliders, l'ordre de ses
contrôles et ceux qui sont masqués — peut servir aux autres modules de sa famille : les modules de même nom, à la lettre
ou au numéro près (Reader A à Reader H forment la famille « Reader »). Le sous-menu Presentation of the "…" modules du
menu d'un contrôle propose :

| Entrée du menu                               | Effet                                                                                                                 |
|----------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| Save this one as their default               | la présentation de ce module devient celle des modules de la famille qui n'en ont pas de propre (jamais modifiée, ou ajoutés ensuite) ; ils la suivent quand elle change |
| Apply this one to all of them                | la présentation est donnée à tous les modules de la famille, même à ceux qui avaient la leur                             |
| This module : back to the default            | le module reprend la présentation par défaut de sa famille, et la suit de nouveau                                        |
| Forget the default                           | la famille n'a plus de présentation par défaut                                                                           |

Un module dont on modifie la présentation garde la sienne : il ne suit plus la présentation par défaut de sa famille.
