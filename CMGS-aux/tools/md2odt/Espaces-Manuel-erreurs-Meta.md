---
title: "Espaces — erreurs des méta-algorithmes"
lang: fr-FR
---

# Les codes d'erreur

## Les méta-algorithmes

Ces erreurs sont notées dans le journal sous la forme « ERR: 2432 Espaces settings (word n) : Meta, … » pour les blocs
Meta des settings (rien n'est changé), « ERR: 2434 Meta "nom" : … » quand le méta lu ne trouve pas de place, « ERR: 2435
Meta : … » pour l'export, et « ERR: 2437 MetaSurface MSn : … » pour la cible d'une MetaSurface.

| Code      | Sens                                                                                                                           |
|-----------|----------------------------------------------------------------------------------------------------------------------------------------------|
| 2429      | Meta : un nom entre guillemets est attendu (Meta, param, output, preset)                                                                     |
| 2430      | Meta : un mot ou une valeur n'est pas celui attendu (block, link, param, output, preset, End ; LFO, Random, Math ; « > » ; un nombre)       |
| 2431      | Meta : trop de blocs (16), de lignes de paramètres (16), de sorties (8), d'entrées d'un bloc (4) ou de métas lus avant l'image suivante (4) |
| 2432      | Meta : ce n'est pas l'étiquette d'un bloc déclaré avant (block)                                                                              |
| 2433      | Meta : ce n'est pas un réglage du bloc (link, param)                                                                                         |
| 2434      | Meta : aucun méta libre (16 au plus), ou pas assez de blocs libres dans la réserve (64)                                                     |
| 2435      | Meta, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n'a pas pu être écrit |
| 2436      | MetaSurface, clé meta : un numéro de méta (1 à 16) ou un « nom » est attendu                                                                 |
| 2437      | MetaSurface : aucun méta de ce nom ; le bloc Meta « nom » … End doit être lu avant, ou dans les mêmes settings                              |
