---
title: "CMGS — fragment Idées"
lang: fr-FR
---

# Les idées en cours (29 décembre 2026)

*Une vue d'ensemble, pour relire et choisir. Chaque idée est dite en peu de mots, avec le chapitre qui la détaille quand il existe. Rien
n'est décidé ici, sauf mention contraire.*

## Ce qui vient d'être écrit

*Depuis le 22 décembre. Ce qui n'est pas encore écouté ou essayé à la main est noté.*

| Quoi | Où | État |
|---------|------|-----|
| Les modules utilisateurs dans Interstys, ScriptMaster et le Game Master | « Les modules utilisateurs » | essayé |
| Présets, Random, Help, touches, Memory use, Reset defaults, ressources réservées | le même | essayé |
| Les outils : Averse, Galets, Ressac ; le menu Tools… ; Remove… | « CMGS Tools » | essayé |
| Airain, les résonateurs accordés | « CMGS Tools » | mesuré, à écouter |
| L'effet Scramble | manuel d'Interstys | à essayer à la main |
| Le fréquencemètre et sa sortie Pitch | manuel d'Interstys | mesuré, à essayer |
| Le type de boucle `bounce` | manuel d'Interstys | écrit pour Ressac |
| Le mode Dôme de la Scène 2.0 | « La Scène » | à essayer |
| L'aide « ? » et la page d'accueil d'Interstys | « L'aide d'un module » | la touche est essayée |

## Interstys

- **Airain suit un son.** Un réglage « Suivre » : le fréquencemètre écoute l'entrée, et la hauteur du premier résonateur le suit, avec un
  glissé. L'instrument joué accorde lui-même la cloche. La sortie Pitch et le glissé existent ; il reste à choisir ce que l'on fait quand
  aucune hauteur n'est nette (garder la dernière), et la plage permise.
- **Le fréquencemètre, étape 3 : les partiels d'un accord.** Aujourd'hui, une seule note par canal. Montrer plusieurs partiels permettrait
  d'accorder les quatre résonateurs d'Airain sur un son, et non sur une liste d'accords : prendre l'empreinte d'une cloche.
- **Les présets livrés.** Une dizaine par outil, dont deux extrêmes, dans `CMGS-data/Presets`. Ils sont la vraie démonstration. Ils ne
  peuvent pas citer de sons, sauf s'ils sont livrés avec eux.
- **Une composition de grains réinjectés.** L'essai de l'auteur (les grains d'une sortie, réinjectés dans Airain) mérite peut-être un outil : une
  boucle dont le niveau est tenu.

## Les outils et leurs briques

*Détaillés dans « CMGS Tools ».*

- **L'élément `sound`** : une case de son avec sa source, au choix un fichier, l'entrée de la piste ou la sortie d'un autre outil. La brique
  la plus utile : chaque outil la refait à la main.
- **La surface de présets** : se promener entre des présets posés sur un plan. Le poids d'un préset peut mêler les valeurs, ou devenir la
  probabilité qu'un grain le suive.
- **``umod(`onRemove …)``** : un outil retiré arrête ses propres scripts.
- **La mise à jour d'un outil** déjà ouvert, sans perdre ses réglages.
- **Des essais automatiques** pour tout outil : le silence quand il est sur Off, la composante continue, ce qui passe sous 20 Hz.
- **Un outil par application** : la Scène et Morphing existent dans Espaces ; il reste le Game Master et ScriptMaster.

## L'aide

- L'étape 2 (les modules utilisateurs), puis les autres applications, puis l'anglais.
- Les notes d'un patch, écrites par le compositeur et gardées avec le projet.
- Une erreur du journal expliquée par un clic.

## Espaces

- **La Scène** : le geste Monte (élever un son en le tirant), les décisions laissées à la compositrice.
- **La convergence** des modules utilisateurs et des méta-algorithmes, après la version 1.0.
- **Les courbes, chemins et trajectoires** : un chemin indépendant, que plusieurs modules partagent (chapitre « Courbes, chemins et trajectoires »).
- **L'API mSL** : ce que les scripts ne peuvent pas encore lire ou régler.

## Des chantiers plus grands

| Chantier | Chapitre | Quand |
|---|---|---|
| FiFTyz, le plugin spectral, avec les apports de PaulXStretch | « FiFTyz » | après la 1.0 |
| Les quatorze opérations du FilePlayer | « Les nouvelles opérations du FilePlayer » | après la 1.0 |
| Du patch au méta, dans Interstys | « Du patch au méta » | après la 1.0 |
| Les surfaces de contrôle, dont les Launchpad | « Les surfaces de contrôle » | à étudier |
| Plusieurs instances d'une application | « La communication entre plug-ins » | à étudier |
| Une webcam comme capteur | (aucun) | une idée |

## Avant la version 1.0 (11 février 2027)

Le rangement des outils, le squelette et la liste d'essais sont faits. Restent, au choix de l'auteur :

1. l'aide dans les cinq applications, au moins une page d'accueil et les modules principaux ;
2. quelques présets livrés ;
3. l'écoute d'Airain, de Ressac et des présets d'Interstys ;
4. la relecture des manuels ;
5. la première version stable, et ses conditions (chapitre « Versions stables et expérimentales »).

## Ce qu'il serait utile de trancher

1. Quels outils ajouter en premier, et pour quelle application ?
2. Le contrat d'un outil : quelles promesses sont obligatoires ?
3. La brique `sound` avant ou après la 1.0 ?
4. L'aide : toutes les applications avant la 1.0, ou Interstys et Espaces d'abord ?
5. Les présets livrés : avec des sons, ou sans ?
