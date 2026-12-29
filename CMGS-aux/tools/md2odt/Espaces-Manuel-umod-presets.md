---
title: "Espaces — fragment présets des modules"
lang: fr-FR
---

# L'API mSL d'Espaces

## Les modules utilisateurs

### Les présets, l'aide et les touches

Un pad qui porte la clé `presets` donne au module des présets : sa dernière case devient le menu Action, décrit dans le manuel général (« Les modules
utilisateurs et les outils »). Les valeurs des éléments qui ont un nom sont sauvées sans aucun script ; celles des éléments liés à un projecteur aussi. Les fichiers
s'appellent `CMGS-ESP-Morphing-Preset-1.mSL`.

Le script peut compléter ce que font ces commandes :

| Appel | Effet |
|----------------------|-----------------|
| ``umod(`onSave, M, f)`` | f rend un `array(...)`, ajouté au préset |
| ``umod(`onLoad, M, f)`` | f est appelée en dernier, avec ces valeurs, ou `$undef` |
| ``umod(`onRandom, M, f)`` | le menu Random : f reçoit la force, de 5 à 95 |
| ``umod(`onHelp, M, f)`` | le menu Help : f écrit l'aide et l'affiche |
| ``umod(`help, M, "x", …)`` | des lignes de l'aide ; ``` `clear ```, ``` `title ```, ``` `show ``` … |
| ``umod(`onKey, M, f)`` | les touches, la souris sur le module ; f rend 0 pour refuser la touche |
| ``umod(`onMemory, M, f)`` | le menu Memory use |
| ``umod(`action, M, "Nom", f)`` | une commande ajoutée en tête du menu (plusieurs : séparées par des barres verticales) |
| ``umod(`preset, M, `load, n)`` | charge le préset n ; ``` `save ``` le sauve ; ``` `busy ``` vaut 1 pendant l'opération |
| ``umod(`reset, M)`` | les valeurs `default` des éléments |
| ``umod(`changed, M)`` | met l'étoile du titre |

```
umod(`onHelp, M, function () (
  umod(`help, M, `clear);
  umod(`help, M, `title, "Mon module");
  umod(`help, M, "Un clic : la cible suivante");
  umod(`help, M, `show);
));
umod(`onKey, M, function (k, ou, a, b, m) (
  (k == '?') ? ( umod(`help, M); 1; ) : 0;
));
```

Un choix fait dans un menu par un clic droit ne met pas l'étoile : appelez ``umod(`changed, M)``. L'outil Morphing montre l'ensemble.

Les erreurs 0905 à 0917 concernent ces opérations.
