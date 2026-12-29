# Reader

Un **reader** lit une ligne et envoie le son vers une sortie. Déposer un **fichier son** sur le module prépare la ligne et le reader ; pour l'entendre : cellule 10, clic droit, la sortie **Out**, puis cellule 1, clic gauche.

## Commencer

- Cellule 1, clic gauche : **lecture** ou **pause**.
- Cellule 2 : le **mode**. Cellule 3 : la **ligne** lue.
- Cellule 10 : la **sortie** (clic droit). Cellules 8 et 9 : Mute, Solo.
- Cellules 16 à 23 : le transport. `[=]` : pause ; au milieu, le type de **boucle** (clic droit : tous les types).

## Les boucles

| Type | Ce qu'il fait |
|---|---|
| once | lit une fois, puis s'arrête en fondu |
| repeat | relit toute la ligne |
| catch | joue, puis reste dans la région une fois entré |
| loop | boucle dans la région |
| exit | joue jusqu'au bout de la région, puis s'arrête |
| bounce | va-et-vient dans la région |

**Cross Fade** règle le fondu d'un passage à l'autre.

## Les touches

| Touche | Effet |
|---|---|
| `j` | lecture ou pause |
| `i` | boucle interactive : la région se règle à la souris, dans la forme d'onde |
| `e` | étendue du curseur de longueur de la région : tout, 10 s, 1 s |
| `w` | montrer ou cacher la forme d'onde |
| `+` `-` | sa hauteur |
| `v` | canaux superposés ou séparés |
| `d` | le contenu du reader dans le journal |
| `?` | ouvrir ou fermer cette aide |
