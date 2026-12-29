---
title: "CMGS — fragment Aide"
lang: fr-FR
---

# L'aide d'un module : la touche « ? » (29 décembre 2026)

*Demande de l'auteur : généraliser le « ? » des modules utilisateurs à tous les modules ; un texte lu dans un fichier, affiché sous le
module, qui s'agrandit vers le bas. L'étape 1 est écrite dans Interstys et essayée par l'auteur ; la page d'accueil est écrite.*

## Le principe

La souris sur un module, la touche « ? » ouvre son aide juste en dessous, dans le même panneau. Les modules suivants descendent. Le
module reste utilisable pendant qu'on lit : c'est l'avantage sur une aide qui le recouvre. De nouveau « ? », la souris sur le module ou sur
son aide, ou un clic sur la croix : l'aide se ferme.

Quand la place manque, le texte défile. Le bord du bas se tire à la souris : cette hauteur n'est pas encore gardée avec le projet.

## Les fichiers

Un texte par module, dans `CMGS-data/Help/<Application>/`, relu à chaque ouverture : on le corrige sans recompiler.

- **Le nom** : celui du module, sans la lettre ni le numéro de la vue, un tiret à la place des espaces. « Reader A » : `Reader.md` ;
  « Main Infos » : `Main-Infos.md`.
- **Un second nom**, donné par l'application, est lu d'abord : dans Interstys, le type de l'effet. Un filtre montre `Effect-Filter.md`, puis `Effect.md` ; un type
  sans texte montre `Effect.md` seul.
- **En anglais** : `<nom>-EN.md`, s'il existe, quand la Console est réglée sur l'anglais (« ? en »).

## Le texte : une part de Markdown

L'idée du Markdown est de l'auteur. Le fichier se lit tel quel, s'écrit partout, et peut servir ailleurs (ce recueil, une page web).

| Écriture | Effet |
|---|---|
| `#`, `##`, `###` | les titres |
| des lignes qui se suivent | un paragraphe |
| `-` en tête de ligne | une liste |
| des barres verticales | un tableau ; la première ligne en gras |
| deux étoiles, une étoile | gras, italique |
| des apostrophes inversées | un nom, une touche |
| `---` | un trait |
| `<!--` en tête de ligne | un commentaire, ignoré |

## Le moteur

`mSL_Help.jsfx-inc` (préfixe `hlp_`), inclus après la Console, tant que `make_array` donne encore de la mémoire statique. L'application écrit
deux fonctions, `hlp_HostName(m)` (le nom du module `m`, ou 0) et `hlp_HostSub(m, s)` (le second nom), et donne son dossier dans `#hlp_app`. Ses
panneaux appellent :

| Appel | Quand |
|---|---|
| `hlp_Before(m)` | avant le module : la place de l'aide est retirée du panneau |
| `hlp_After(m)` | après le module : la touche, l'affichage |
| `hlp_Empty(pn)` | après les modules du panneau `pn` : la page d'accueil |

Huit textes sont gardés en mémoire, de 24 000 caractères au plus. La mise en page n'est refaite que si la largeur ou la taille
des caractères change.

Deux pièges rencontrés : `file_avail` ne dit pas la fin d'un fichier texte (la lecture s'arrête après 40 lignes vides de suite) ; `file_text` ne prend
qu'un argument.

## La page d'accueil

Quand une application s'ouvre et qu'aucun de ses onglets n'a de module, elle montre `Welcome.md` : comment afficher un module, entendre
un premier son, ouvrir un outil, trouver de l'aide. La page disparaît dès qu'un module est affiché, ou par sa croix ; « ? » sur un panneau
vide la rappelle.

## Les étapes

1. **Interstys** : le moteur, sept textes, la page d'accueil. Fait.
2. **Les modules utilisateurs et les outils** : écrite dans Interstys (29 décembre 2026). L'aide de `onHelp` s'affiche dans le même panneau, sous
   le module, au lieu de le recouvrir ; ``umod(`help, M)`` l'ouvre, et la ferme si elle est ouverte. Aucun outil n'est à changer. Les couleurs
   données par le script n'y servent pas. Dans les autres applications, elle recouvre encore le module, jusqu'à l'étape 3. Test Ex-1080. Un
   outil pourrait aussi donner un fichier `.md` à côté de son script.
3. **Espaces, ScriptMaster, FilePlayer, le Game Master**, chacun avec sa page d'accueil. Dans Espaces, « ? » montre déjà les touches des modules Space, Edit, MetaSurface et Sound Brush :
   cette aide deviendrait la première partie de la nouvelle.
4. **Les autres textes**, l'anglais, les fichiers à ajouter au paquet de ReaPack.

## Des idées pour la suite

*À discuter.*

- **Les notes d'un patch** : un texte du compositeur, gardé avec le projet, montré de la même façon : ce que fait ce patch, ce qu'il
  faut régler avant le concert.
- **Une erreur expliquée** : un clic sur un code d'erreur du journal ouvrirait son explication, que la Console sait déjà donner (« ? 2773 »).
- **Des liens** : d'une aide à une autre, ou au chapitre du manuel.
- **Une seule source** : le manuel et l'aide disent en partie la même chose. L'aide doit rester courte (un écran) ; le manuel explique.
- **La vérification** : un petit programme comparerait les touches citées dans les aides à celles du code (`CMGS-Keys.md`), car un manuel
  s'est déjà trompé.

## Les questions pour l'auteur

1. La hauteur choisie à la souris doit-elle être gardée avec le projet ?
2. L'aide doit-elle rester ouverte quand on change d'onglet, et au projet suivant ?
3. Les textes : faut-il un ton plus bref encore, ou des exemples ?
4. Une aide pour chaque type d'effet, ou une seule par famille ?
