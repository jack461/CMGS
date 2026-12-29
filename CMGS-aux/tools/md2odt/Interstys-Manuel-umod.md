---
title: "Interstys — fragment outils"
lang: fr-FR
---

# Les outils et les modules utilisateurs

Un **outil** est un module prêt à jouer, fait par un script : il crée ses lignes, ses readers et ses effets, et ne montre que les réglages utiles.
Dans le menu Studio (clic droit sur un panneau), choisissez **Tools…**, puis l'outil ; déposez un fichier son sur sa case : on l'entend aussitôt.
Plusieurs outils peuvent jouer ensemble. Le menu Action, les présets et la commande Remove… sont communs à toute la suite : voir « Les modules utilisateurs et
les outils », dans le manuel général.

## Averse

Quatre sons en grains, dans une même pluie, séparés en trois bandes de fréquences, puis une réverbération. L'outil par lequel commencer.

- **Les quatre cases** : un son chacune. Clic : Off, Play, Solo, Mute, tour à tour ; clic droit : le menu, dont Retirer le son.
- **Les pastilles** : deux vertes, Play ; deux grises, Off ; une jaune, Solo ; une rouge, Mute ; une rouge et une verte : muet, car un autre son
  est Solo.
- **Taille, Densité, Vitesse** : la durée des grains, leur nombre par seconde, leur vitesse de lecture, donc leur hauteur. Le hasard de la vitesse, en
  dessous de 0 : un grain sur deux est lu à l'envers.
- **Grave / médium, Médium / aigu** : les fréquences qui séparent les bandes.
- **Canaux par bande** : chaque grain sort sur un canal tiré au hasard. **Ensemble** : les trois bandes sur les mêmes canaux ; **Séparées** : les
  unes après les autres (trois fois plus de canaux).

## Galets

Comme Averse, mais chaque son a, sous sa case, sa taille, sa densité, sa vitesse et son gain. Les curseurs restent communs aux quatre sons.

## Ressac

Un seul son, lu en va-et-vient, séparé en quatre bandes. Chaque bande est enregistrée sans fin dans une ligne courte, d'où des grains sont tirés
au hasard sur tous les canaux de la piste. Le son s'installe peu à peu, en 11 à 15 secondes.

- **Taille, Densité, Vitesse, Volume** : la moyenne en haut, sa **balance** en dessous, de -1 (plus dans les graves) à 1 (plus dans les aigus).
- **F0** : la fréquence du milieu ; les autres coupures sont à F0 / 2,5 et F0 x 2,5. **Q** : leur résonance ; attention au niveau.
- **Attack** : l'enveloppe des grains, de l'attaque franche à la longue montée.
- **Link** : le lien entre la vitesse des grains et celle de la lecture du fichier.
- **Gelé** : plus rien ne s'écrit ; les grains viennent de ce que les lignes contiennent.

## Airain

Un son fait sonner quatre résonateurs accordés : une corde, une cloche, une plaque, un accord. Les sons brefs, les chocs et les grains conviennent le mieux.

- **Son** : un clic passe du fichier à l'entrée de la piste, et retour ; Airain devient alors un effet.
- **Les douze cases du corps** : l'accord des quatre résonateurs. **Dim**, **Aug** : des tierces mineures, majeures ; **6/7/9** : une tierce majeure sous la
  note, la note, sa septième mineure, sa neuvième ; **Random** : quatre hauteurs au hasard, d'autres à chaque clic.
- **Hauteur, Écart** : la note, et l'accord resserré (sous 1) ou étiré.
- **Résonance** : sa durée. **Brillance, Creux** : les aigus, les graves, qui s'éteignent plus vite.
- **Métal** : les canaux se mêlent, la note se dédouble, jusqu'à la plaque.
- **Vibration** : les canaux battent entre eux. **Glissé** : le temps pour rejoindre une nouvelle hauteur.
- **Mix, Volume** : la part de la résonance ; le niveau, tenu par un limiteur.

Au-dessus de 1000 Hz, la note est approchée.

## Dans le module Patch

Une instance pilotée par un outil porte son nom dans le graphe ; un clic l'ouvre. Modifier à la main l'instance d'un outil est possible, mais ce que
l'on y ajoute peut être perdu quand l'outil est mis à jour.

## Écrire son propre outil

Copiez l'outil **Squelette**, commenté, sous le nom `CMGS-Tool-INT-MonNom.mSL`, dans le dossier Data du projet : il apparaît alors dans la liste. La description
d'un module et l'opération `umod` sont dans le manuel d'Espaces ; Interstys n'a pas de lien direct (`bind`) entre un élément et un réglage : le script
les relie. Il peut appeler :

| Appel | Ce qu'il rend |
|---|---|
| ``call(`param, instance, nom)`` | la valeur d'un paramètre de l'instance ; `$undef` si elle n'existe pas |
| ``call(`file, instance, ligne)`` | le fichier son d'une ligne |
| ``call(`chan, instance, ligne)`` | ses canaux (1 pour un son mono) |
| ``call(`maxlen, instance, ligne)`` | les secondes lues d'un fichier trop long ; 0 : tout |
| ``call(`status, instance, reader)`` | 1 s'il joue, plus 2 s'il est Mute, plus 4 s'il est Solo |
| ``call(`freq, instance, effet, canal)`` | la fréquence mesurée par un fréquencemètre |
| ``get(`resource, "Nom", `bus, k)`` | le bus de rang k réservé à ce module ; toujours le même ensuite |
| ``umod(`instance, M, `nom, `own)`` | déclare l'instance du module : Patch la nomme, Remove… la retire avec lui |

Un geste ``` `drop ``` reçoit un fichier déposé sur un élément. Dans un bloc `Line`, `file ""` retire le fichier ; `maxlen s` et `maxmem p` limitent la
lecture à s secondes, ou à p % de la mémoire des lignes. Une valeur de `settings` peut venir d'une variable externe : `£ nom`.
