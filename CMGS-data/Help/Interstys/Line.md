# Line

Une **ligne** est une mémoire audio de 1 à 128 canaux : les writers y enregistrent, les readers la lisent.

## Remplir une ligne

- Déposer un **fichier son** sur le module : la ligne est créée, ou remplacée si sa durée ou ses canaux diffèrent.
- Ou régler **Line size** (Shift : des secondes entières) et le nombre de canaux (cellule 4), puis Action, **Create**.
- Une ligne ne change pas de taille : la supprimer (**Delete**), puis la recréer. **Clear** remet son contenu à zéro.

## Le fichier

| Souris | Sur la case du fichier |
|---|---|
| Clic gauche | le chemin complet, pendant 20 s |
| Clic droit | relire le fichier, oublier son nom, écrire son chemin dans le journal |

## Les touches

| Touche | Effet |
|---|---|
| `w` | montrer ou cacher la forme d'onde |
| `+` `-` | sa hauteur |
| `v` | canaux superposés ou séparés |
| `d` | le contenu de la ligne dans le journal |
| `?` | ouvrir ou fermer cette aide |
