---
title: "CMGS — fragment data"
lang: fr-FR
---

# Le langage en détail

## La syntaxe de data

### Une variable dans un data : £ nom

Une directive `data` ne contient que des constantes. Dans les tables données à `settings`, `£ nom` est remplacé par la valeur d'une variable externe,
un nombre, une chaîne ou un symbole, lue à chaque exécution :

```
ext monbus = 48;
settings(data(
  Effect 3  type Mixer  out Bus £ monbus:0
));
```

Les variables `ext` sont communes à tous les scripts d'un plugin : choisissez un nom propre à votre script. Une variable qui n'existe pas donne
l'erreur 0914.
