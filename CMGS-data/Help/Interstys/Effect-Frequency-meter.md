# Frequency meter

Affiche la hauteur de chaque canal de sa source, de 20 Hz à 10 kHz : la fréquence, la note, l'écart en cents. Vert : juste à 5 cents près ; jaune : jusqu'à 20 ; orange : au-delà. `--` : pas de hauteur nette.

- Cellule 8 : la **source** (clic droit), son premier canal (clic gauche).
- Cellule 10, **A4** : la fréquence du la 4.
- Cellule 11, **Level** : en dessous de ce niveau, rien n'est mesuré.
- Cellule 12, **Clarity** : la clarté minimale. La baisser pour un son trouble, la monter si le bruit donne des notes.
- Cellule 13, **Out** (clic) : *Through*, le son passe ; *Pitch*, la hauteur sort comme commande.
- Cellule 14, **Glide** : le temps pour rejoindre la hauteur suivante, en Pitch.

Cellules 9 à 12 et 14 : clic gauche, taper la valeur ; clic droit, la valeur par défaut. `+` et `-` : la hauteur de l'affichage.

## Piloter un autre module

En **Pitch**, le signal compte en octaves à partir du la 4. Le brancher sur une entrée de modulation, action **Oct**, profondeur 1 : le réglage suit la note entendue.

Une seule note par canal : d'un accord, il donne au mieux une fondamentale commune, souvent très grave.
