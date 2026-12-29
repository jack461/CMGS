# Writer

Un **writer** enregistre une source dans une ligne, en boucle. Il remplace l'ancien contenu, ou s'y ajoute (overdub). Avec un reader en mode Delay, il donne un écho.

## Commencer

- Cellule 3 : la **ligne** écrite. Cellule 10, clic droit : la **source**. Sans l'une ou l'autre, le writer reste sur Created.
- Cellule 1, clic gauche : **écriture** ou **pause**.
- Cellule 2, clic gauche : le **mode** suivant (X-fade, Sum, W-Mix).
- Cellule 8 : le **sens** de l'écriture (pas en W-Mix).

## Overdub

La part de l'ancien son gardée à chaque tour, de -150 à 150 %.

- **0 %** : le nouveau son remplace l'ancien.
- **X-fade** : plus on garde l'ancien, moins le nouveau entre ; à 100 %, le contenu est figé.
- **Sum** : le nouveau s'ajoute toujours en entier.
- Une valeur négative inverse la polarité à chaque tour.

## Les touches

| Touche | Effet |
|---|---|
| `w` | montrer ou cacher la forme d'onde |
| `+` `-` | sa hauteur |
| `v` | canaux superposés ou séparés |
| `d` | le contenu du writer dans le journal |
| `?` | ouvrir ou fermer cette aide |
