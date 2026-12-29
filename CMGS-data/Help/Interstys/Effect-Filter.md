# Filter

Filtre une source.

- Cellule 8 : la **source** (clic droit), son premier canal (clic gauche).
- Cellule 9 : le **mode** : passe-bas, passe-haut, passe-bande, réjecteur.
- Cellule 10 : la **pente** : 1, 2, 4 ou 8 étages.

**Cutoff** est la fréquence de coupure, **Resonance** le facteur Q. Tous deux se modulent en octaves.

## Points de départ

- Un son qui s'ouvre : passe-bas, Cutoff vers 300 Hz, un LFO lent sur Cutoff, profondeur 3.
- Une note tirée d'un bruit : passe-bande, Resonance vers 200. Baisser d'abord le volume.
- Un filtre qui suit une voix : un effet Frequency meter réglé sur Pitch, branché sur Cutoff (action Oct, profondeur 1), Cutoff à 440 Hz.
