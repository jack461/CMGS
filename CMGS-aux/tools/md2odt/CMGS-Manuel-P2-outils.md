---
title: "CMGS — fragment Modules utilisateurs et outils"
lang: fr-FR
---

# Les modules communs

## Les modules utilisateurs et les outils

Un **module utilisateur** est un module fait par un script : des pads, des curseurs, des potentiomètres, et les fonctions qui leur répondent.
Il s'affiche, se déplace et s'enregistre avec le projet comme les autres. Il en existe dans le Game Master, Espaces, Interstys et
ScriptMaster ; le FilePlayer n'en a pas.

Un **outil** (*CMGS Tool*) est un module utilisateur prêt à l'emploi : on l'ouvre, on lui donne un son, on joue. Il est inutile de connaître
mSL, ni de câbler quoi que ce soit.

### Ouvrir un outil

Dans le menu Studio (clic droit sur un panneau ou sur la barre des onglets), choisissez **Tools…**, puis un nom. Le module s'ouvre dans l'onglet
courant.

| Application | Outil | Ce qu'il fait |
|-----|-----|---------------|
| Interstys | Averse | quatre sons en une pluie de grains, en trois bandes de fréquences, avec une réverbération |
| Interstys | Galets | comme Averse, mais chaque son a sa taille, sa densité, sa vitesse et son gain |
| Interstys | Ressac | un seul son, lu en va-et-vient, séparé en quatre bandes et dispersé en grains |
| Interstys | Airain | un son fait sonner quatre résonateurs accordés : corde, cloche, plaque, accord |
| Interstys | Squelette | un exemple à copier, pour écrire son propre outil |
| Espaces | Morphing | le passage d'une diffusion à une autre, vu case par case |
| Espaces | Scene | placer et déplacer des sons sur un plan |
| Espaces | Scene-2.0 | la même chose, avec la hauteur |

La liste réunit les outils de CMGS et ceux du dossier `Data` du projet, notés « (project) ». Pour ajouter le vôtre, mettez-y son fichier, nommé
`CMGS-Tool-INT-Nom.mSL` (`INT` Interstys, `ESP` Espaces, `GMS` Game Master, `SCM` ScriptMaster). La liste demande que le script auxiliaire
tourne. On peut aussi déposer le fichier de l'outil dans la fenêtre du plugin.

Deux tutoriels montrent un module simple : `Tuto-04-Pulsation.mSL` (ScriptMaster) et `Tuto-05-Semis.mSL` (Game Master).

### Le menu Action

Un module qui a des présets porte une case **Action**. Un clic droit sur son titre ouvre le même menu.

| Commande | Effet |
|------|---------------|
| Help | l'aide du module ; la touche `?` fait de même dans les outils |
| Save, Save N° | sauver les réglages dans le préset en cours, ou dans un autre |
| Reload, Load N° | relire le préset en cours, ou un autre |
| Random | changer les réglages au hasard, de 5 % (à peine) à 95 % (tout) |
| Reset defaults | revenir aux réglages du départ ; les sons sont gardés |
| Memory use | la part de la mémoire que prend le module, de 2 à 50 % |
| Identification ? | choisir la famille de présets, ou en charger un |
| Remove… | retirer le module |

Selon le module, certaines commandes sont grisées, et d'autres peuvent s'ajouter en tête. Une étoile dans le titre dit que quelque chose a changé
depuis le dernier préset sauvé ou chargé.

**Les présets** sont des fichiers du dossier `Data` du projet, un par numéro, de 1 à 32 : `CMGS-INT-Averse-Preset-3.mSL`. « Preset » est
l'identification ; changez-la pour ranger à part les présets d'une pièce. Un préset qui n'est pas dans le projet est cherché dans
`REAPER/Data/CMGS-data/Presets` : mettez-y ceux qui doivent servir partout. Pour charger un préset, on peut aussi déposer son fichier.

Les valeurs des réglages sont enregistrées avec le projet : à la réouverture, le module est tel qu'on l'avait laissé, préset sauvé ou non.

**Memory use** sert quand plusieurs outils sont ouverts ensemble : une part plus petite laisse de la place aux autres ; un son trop long
n'est alors lu qu'en partie.

### Retirer un module

La commande **Remove…** (ou, dans le menu Studio, **Action**, puis **Remove a user module…**) nomme ce que le module utilise et demande :

- **l'écran seul** : le son continue ; ouvrir de nouveau l'outil lui rend son écran ;
- **l'écran et son son** : tout ce que l'outil avait créé est retiré.

Les présets et les fichiers son ne sont jamais effacés.

### Écrire un module

La description d'un module et l'opération `umod` sont expliquées dans le manuel d'Espaces (« L'API mSL d'Espaces ») ; elles sont les mêmes
dans les quatre applications, sauf les liens (`bind`), propres à Espaces. Le plus simple est de partir de l'outil Squelette, ou d'un tutoriel.
