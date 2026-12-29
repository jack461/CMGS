---
title: "Game Master — fragment modules utilisateurs"
lang: fr-FR
---

# Interactions avec l'utilisateur

## Les modules utilisateurs

Depuis décembre 2026, un script peut créer un vrai module, avec des pads, des curseurs et des potentiomètres, qui s'affiche dans un onglet et
s'enregistre avec le projet. Il est plus simple et plus complet que les blocs faits par `gui()`, qui restent utilisables.

Le tutoriel `Tuto-05-Semis.mSL` (dans `Data/CMGS-data/Scripts/Tutorials`) en est un exemple. Déposez-le dans la fenêtre du Game Master, en haut ou avec Alt : le
module **Semis** s'ouvre. Il sème des clips du projet à des instants irréguliers.

| Réglage | Effet |
|------|---------------|
| Départ, Arrêt, Un | commencer, arrêter, jouer un seul clip ; la touche `p` fait comme Départ et Arrêt |
| Densité, Hasard | les clips par seconde ; l'irrégularité des instants |
| Clip, Nombre | le premier numéro ; combien de numéros à partir de lui |
| Volume, Écart | en dB ; le hasard au-dessous de ce volume |
| Vitesse, Dispers. | la vitesse de lecture ; son hasard, en demi-tons |
| Envers, Durée | la part des clips lus à l'envers ; la durée jouée |
| Action | l'aide, les présets, Random |

Le menu Action, les présets (fichiers `CMGS-GMS-Semis-Preset-1.mSL`, dans le dossier Data du projet) et la commande Remove… sont décrits dans le manuel
général (« Les modules utilisateurs et les outils »). Dans le menu Studio, les modules utilisateurs sont sous **User** ; **Tools…** ouvre les outils du
projet (`CMGS-Tool-GMS-Nom.mSL`), car CMGS n'en fournit pas encore pour le Game Master.

Le Game Master n'a pas de réglage à relier directement à un élément (`bind`, dans Espaces) : le script répond aux gestes par ses fonctions, qui
jouent avec `play(...)`. Pour changer ce que fait Semis, changez sa fonction `semer`.

Un module utilisateur demande plus de mémoire que l'ancienne version n'en réservait. Si le journal montre l'erreur 0104, fermez le projet, puis rouvrez-le.
