# Essais à la main avant une version stable

Ce que les tests automatiques ne voient pas : la souris, l'affichage, le son, l'installation. À faire sur la version
candidate (`release.py rc X.Y`), dans REAPER, en cochant chaque ligne. Une ligne qui échoue : corriger, nouvelle
candidate, recommencer les lignes concernées. Compléter cette liste à chaque fonction nouvelle qui la mérite.

Fait pour la version : (rien encore)

## Installation (un REAPER neuf, séparé : voir CMGS-Internals, « Distribuer CMGS par ReaPack »)

- [ ] ReaPack depuis `https://github.com/jack461/CMGS/raw/main/index.xml` : la version stable proposée par défaut,
      les pré-versions seulement après *Enable pre-releases* ; les quatre paquets installés.
- [ ] À la main depuis l'archive de la Release (`CMGS-X.Y.zip`), d'après le chapitre 4 du manuel.
- [ ] Le lancement automatique du script auxiliaire (§ 4.5.1) : « GMA … started » dans la console.

## Toutes les applications (Game Master, Espaces, Interstys, ScriptMaster, FilePlayer)

- [ ] Ouvrir un projet existant : l'application retrouve son état, l'onglet montré, le dossier du projet.
- [ ] Onglets, panneaux, modules : ajouter, déplacer, retirer ; hauteur d'un module (poignée) ; taille d'affichage 50 à
      200 % ; thèmes et « looks » (anneau).
- [ ] Déposer un script `.mSL` : il s'exécute ; console mSL (une expression, Cmd+V, Cmd+C) ; exporter le journal (`p`).
- [ ] Module Settings : export, puis réimport dans une instance vierge.
- [ ] Enregistrer le projet, quitter REAPER, rouvrir : rien de perdu.

## À l'oreille (liste du 2026-12-22)

Avant de commencer : la carte son branchée directement sur le Mac, sans hub (les coupures USB font des sauts qui ne
viennent pas de CMGS). Du plus important au moins important ; les parties sont indépendantes.

### 1. File Players et Game Master (projet GM-Octo) : le son a changé

- [ ] Les modes Loop : GDepth est maintenant le nombre moyen de grains à la fois, donc un son plus dense et plus fort
      qu'avant. Le niveau convient-il encore dans vos projets ? Les tailles varient entre les deux valeurs de Gsize ;
      le sens et l'inharmonicité sont propres à chaque grain.
- [ ] La vitesse : RateInit (« Rate Initial ») à 0.5, 1 et 2, puis play() avec `rate : la hauteur suit, les deux se
      multiplient. Un ancien projet où RateInit n'est pas à 1 sonne autrement qu'avant : c'est voulu.
- [ ] Le rejeu depuis le Play Log (Play, Loop, un clip alias, un son hold) : le même son que la première fois, tirages
      au hasard compris.
- [ ] Dyn.Rate et Transpose changés pendant un Play : le fondu de fin toujours entendu, à la fin du clip ou de la durée
      demandée.
- [ ] Hold, puis relâché ; un stop pendant le hold ; mute et démute : ni clic, ni son qui reste.
- [ ] Lecture à l'envers : Read Reverse (94), avec et sans le drapeau 0x1000 de FLM2 ; la commande qui inverse un clip en
      cours (fichiers courts seulement).
- [ ] Un fichier trop long pour la mémoire (plus de 4 min en stéréo) : la durée demandée respectée, avec son fondu ;
      relancé, il repart du début. Un clip court verrouillé se répète.
- [ ] Duplicate (menu d'un lecteur ; Play, Loop, un clip alias) : la copie sonne comme l'original. La touche e : un clip en
      cours continue ; sur un lecteur inactif, le dernier clip est rejoué.

### 2. Espaces : les corrections du 2026-12-22

- [ ] Le temps Morph changé pendant un long passage : le passage repart des gains du moment et arrive, sans trou ni saut de
      niveau.
- [ ] Les modes Random, Rand.Delay court (0,2 s) puis long : des changements irréguliers (de 0,5 à 1,5 fois le délai),
      sans clic ; deux projecteurs en Random restent chacun dans leur groupe ; les items vides sont sautés.
- [ ] Une diffusion virtuelle, choisie plusieurs fois : pas toujours la même.
- [ ] Une configuration choisie directement (hors des groupes), le projet enregistré, REAPER quitté puis rouvert : la même
      diffusion.

### 3. Espaces : le reste

- [ ] Reverb A..D : les présets ; la taille changée pendant le son ; On et Off, sans coupure.
- [ ] Le gestionnaire de graves (module Bass) avec un vrai Sub : le raccord à la fréquence de coupure, le niveau du Sub, le
      LFE. (Mesuré, jamais essayé à la main.)
- [ ] Listener au casque, en stéréo : écouter un déplacement de la tête, un changement de paire, le mode Mono.
- [ ] Beaucoup de canaux (48 et plus), plusieurs projecteurs en mouvement : pas de grain dans les passages quand la charge
      monte (l'interpolation devient alors plus grossière).

### 4. Interstys

- [ ] Les recettes Noise-*, surtout Cascade et Crepite : les départs de Crackle et de Logistic corrigés (plus de
      départ trop fort).
- [ ] Les 7 recettes Reverb-* (Salle, Cathedrale, Boite, Gel, Spirale, Respire, Nuage), puis Matrix-Maille.
- [ ] Une ou deux recettes Matrix-* et Shimmer-* déjà connues : le même son qu'avant (leur moteur est partagé avec Espaces
      depuis le 2026-12-02).
- [ ] Les recettes Random-* : Drops, Errance, Pouls, Sauts, Tangage.

## Game Master

- [ ] Le tutoriel GM-Octo : `** GAME MASTER / SESSION OCTO READY **`, Auto-play joue.
- [ ] Glisser-déposer de sons sur des numéros de clips.

## Espaces

- [ ] Une configuration de diffusion (Diffusion-1.mSL) ; projecteurs, matrice, Mute/Solo.
- [ ] Vues Space A..D : les cinq modes de la souris, trajectoires, écoute (Listener) ; vues Edit A..D.
- [ ] Le module utilisateur du tutoriel `Tuto-01-Projecteur-1.mSL` (introduction aux configurations) : il s'ouvre dans l'onglet courant au dépôt du fichier (show), Off au chargement, le bouton On/Off ; le menu du clic droit (sur le titre, la ligne, la matrice ; pas sur le curseur) : Load a configuration, Save as new configuration... « 120 Large », Replace configuration.
- [x] Le tutoriel `CMGS-Tool-ESP-Morphing.mSL` (voir le morphing) : le module « Morphing » s'ouvre au dépôt ; chaque case du pad Cible fait glisser les poids actuels du projecteur 1 (matrice du haut) vers la cible (matrice du bas) dans le temps du curseur ; la valeur sous la souris ; Rendre : la configuration revient ; la ligne sous le module tirée : des cases plus grandes. Les deux matrices côte à côte ; un panneau trop bas : elles s'y logent, cases plus petites. La ligne sous le module tirée vers le haut : le module plus bas que sa hauteur automatique, les cases rétrécissent (2 points au moins) ; double clic : la hauteur automatique. Après réouverture du projet, le pad marche encore (le script relancé).
- [ ] `CMGS-Tool-ESP-Morphing.mSL`, 2026-12-18 : à l'ouverture, les deux matrices, à cases carrées, réparties en largeur, visibles quelle que soit leur taille (2, 10, 84 : sans numéros s'il le faut) ; Off : elles gardent leur taille, vides ; le nombre de canaux de la piste changé : leur taille suit (case Auto:N), On comme Off, sauf une taille fixe choisie au menu (Taille:N) ; la ligne du bas change leur hauteur ; clic droit sur la case Cible, une configuration ou Proj : la matrice Cible la montre aussitôt ; le curseur Temps donne la durée du passage.
- [ ] `Tuto-01-Projecteur-1.mSL`, 2026-12-18 : dans la ligne, un poids en dB (« 1 > 2 -6 ») est accepté et réécrit en dB ; le nombre de canaux de la piste changé : la ligne suit (la matrice par défaut s'étend, une autre garde ses poids ; seuls ceux des canaux de la piste sont écrits). La matrice se voit toujours (48, 84, 128 canaux) : ses cases rétrécissent avec la hauteur comme avec la largeur, sans numéros ni valeurs quand ils ne tiennent plus ; le clic dans une petite case change la bonne case ; la ligne sous le module tirée vers le bas l'agrandit, vers le haut la réduit.
- [ ] Configurations, vue Speakers, 2026-12-18 : le texte « The layout 1 "Acousmonef" (in use) : 80.4 speakers, ... » (numéro, nom, A.B : A haut-parleurs, B Sub), les cases « 1 Acousmonef  80.4 », le titre du menu du clic droit, le menu de la case Speakers ; Edit it in : le module Edit prend le nom de la disposition ; Export : toutes les lignes hppos, les couleurs (hpcolor), relu sans erreur. 64 dispositions au lieu de 8 : le menu de la case Speakers et « Replace the named layout » des modules Edit (kind Speakers) ne montrent que celles qui existent, avec leur numéro ; au-delà de 20, des sous-menus de 16 ; chaque article choisit la bonne disposition.
- [x] Les présets des projecteurs, 2026-12-18. Modules Projector A..H (2 lignes de 10 cases) : la case Preset (clic gauche : le suivant, Shift : le précédent ; clic droit : le menu, charger, Save into, Save as, Rename), la case Save preset (clic gauche : la question, « 12 », « Nappe » ou « 12 Nappe ») ; un numéro déjà pris : Replace, Change ou Cancel ; les autres cases (Morph, Blur, Config, Vol, Source, Outdiff) répondent comme avant, glissés compris. Module Configurations, vue Presets : les cases, le texte, Cmd+clic, le menu du clic droit (Load, Replace it, Copy, Renumber, Rename, Export relu, Delete), la case Save P1 as... ; projet enregistré puis rouvert : les présets et leurs noms. APCmini, page 1 : les présets 0 à 63. Vue Presets : un rond à droite de chaque case, de la couleur de la touche de la page 1 (`color 0` à `color 15` dans `prop` ; MK2 et MK1), lisible sur un thème clair et un thème sombre ; un préset sauvé ou supprimé à l'écran : sa touche s'allume ou s'éteint aussitôt. Clic droit, Color : les 16 couleurs (la sienne cochée) ; le rond et la touche changent, le reste du préset non ; Export et Delete, plus bas dans ce menu, font toujours ce qu'ils disent ; remplacer le préset garde sa couleur.
- [x] Les touches @ et # (projecteur courant), 2026-12-18. Un morphing long, @ : il s'arrête là où il en est (case « Frozen » du module Projector) ; changer une configuration, le volume : encore possible ; @ quand plus rien ne bouge : tout repart. Une MetaSurface puis un Sound Brush qui pilotent le projecteur courant (trajet, rotation, Attack long) : @ les met en pause, la matrice ne bouge plus ; la brosse un peu déplacée : le son suit ; # : la question (« 120 », « Large », « 120 Large »), un numéro pris : Replace, Change, Cancel ; la configuration sauvée, chargée dans un autre projecteur, sonne pareil ; @ rend le mouvement. Les autres projecteurs continuent. Taper @ ou # dans une question ou dans la console ne fige rien ; dans une vue Space, @ reste le choix des niveaux.
- [x] Les fichiers du module Configurations, 2026-12-18 (4 cases sous la première ligne, un trait fin dessous). Glisser un fichier mSL du Finder sur une case : son nom seul ; le pointeur dessus : le nom gardé (`<CMGS>/...`, `<Project>/...` ou le chemin complet) dans les lignes du bas ; un clic : il est chargé et exécuté ; clic droit : Load and run, Forget, Write its path ; plusieurs fichiers glissés ensemble : les cases libres ; un fichier déposé ailleurs dans le module est exécuté comme avant. Le projet enregistré, rouvert : les noms sont là.
- [x] Les couleurs des haut-parleurs (hppos `hpcolor`, 4e composante) dans les vues 3D ; la case Color et la touche k d'Edit A..D.
- [x] La vue Salle (menu de la vue > Room view) dans Space A..D et Edit A..D : proportions de la salle, grille 2 m / 1 m / 50 cm, coordonnées en mètres, les gestes (Move, Alt, points d'Edit, Snap).
- [ ] Les boutons On/Off des modules Projector, Listener, Reverb, VU meter / Limiter, MetaSurface, Sound Brush (3e état Off), Space (Off : le projecteur en Direct, mouvement suspendu).
- [ ] La Scène 1.0 (`CMGS-Tool-ESP-Scene.mSL`) : inchangée, à l'écran comme à l'oreille, sauf les tirets entre les deux canaux d'une paire découplée. La Scène 2.0 (`CMGS-Tool-ESP-Scene-2.0.mSL`, 2026-12-22) : menu du plan, Deux cercles, 8 + 8 ; l'échelle apparaît à droite ; une pastille tirée vers le haut s'accroche aux niveaux, entre deux elle est partagée ; clic sur un niveau, flèches haut et bas ; une paire couplée monte ensemble, Alt un seul canal ; les haut-parleurs du niveau du son nets, les autres pâles ; annuler ; un tableau en bas, un en haut, avec Passage ; cercle de 8 : plus d'échelle ; déposer l'une à la place de l'autre garde les sons. L'échelle : une colonne par son, rien ne se superpose à 2, 4, 8 et 16 sons. « Ouvrir » : Space A dans le même onglet (sous la Scène, puis le panneau voisin), un autre onglet seulement sans place. Ajouter des sons, annuler dans REAPER : leurs projecteurs restent actifs ; Stop all les éteint, un clic sur la cellule du son choisi rallume le sien. Flèches gauche et droite : le son précédent, le suivant (hors de scène : sautés), et Space A suit ; un autre projecteur choisi dans Space A : il ne suit plus, jusqu'à « Ouvrir » ; t, T : les tableaux ; r : le tableau modifié (« 3 • ») est noté, le point disparaît ; aucun tableau affiché : la première case vide. Une paire découplée : des tirets, sur le plan et l'échelle. m : Mute, s : Solo (les cellules suivent ; z annule) ; h, puis h : la paire disparaît du plan et de l'échelle, son numéro entre parenthèses, puis revient ; Shift + clic sur une cellule : de même, sans changer le son choisi ; projet rouvert : les sons masqués le sont encore. Avec Masquer autres : un clic sur la cellule d'un son masqué l'affiche ; Masquer autres arrêté : il est de nouveau masqué. Le mode Dôme (deux cercles, puis une disposition avec un zénith) : Libre | Dôme au-dessus de l'échelle, lisibles ; la touche d ; le menu du plan, coché ; une pastille tirée vers le centre monte dans l'échelle ; tirer dans l'échelle, les flèches haut et bas : sans effet ; un passage d'un bord à l'autre passe par le haut, à l'écran comme à l'oreille ; retour à Libre : rien ne bouge ; z ; projet rouvert : le mode est gardé. Entre deux tableaux qui n'ont pas le même nombre de sons : le plan glisse, sans saut ; une pastille saisie pendant ce temps ne bouge pas seule. Dans la 1.0, les flèches rappellent toujours les tableaux.
- [ ] L'écran Live et sa sauvegarde ; un contrôleur AKAI APCmini si disponible.
- [ ] Sound Brush : les gestes sur la matrice, la matrice tournée (menu de la vue : entrées en haut, sorties à droite), l'aide (?) en colonne, Drive (menu de la case Projector) ; la bande du bas (SB et MS) : clic, saisie de la croix, Cmd+clic glissé, glissé vertical et son menu.
- [ ] Le zoom des vues SB et MS (Cmd + molette, + - =, case 47 Zoom, menu de la vue) ; la case 46 Couleur du SB ; après Clear du SB, plus aucun canal ne joue.

## Interstys

- [ ] Une recette de `CMGS-scripts/Algorithms` et un preset de `Presets` : on entend le résultat.
- [ ] Le tutoriel `CMGS-Tool-INT-Averse.mSL` : le module Grains s'ouvre dans l'onglet ; un fichier son lâché sur chacune des quatre cases : son nom, deux pastilles vertes à droite, le son en grains aussitôt ; lâché à côté : comme avant dans Interstys ; un clic : Off, Play, Solo, Mute, tour à tour (deux grises ; deux vertes ; noire et jaune ; rouge et noire) ; un autre son en Solo : rouge et verte ; Mute et Solo : rouge et jaune ; clic droit : Play, Off, Mute, Solo, Retirer le son ; un fichier mono, un de 16 canaux, un très long (message : seul son début est lu) ; les noms longs coupés avant les pastilles ; chaque curseur s'entend ; Vitesse : hasard négatif, des grains à l'envers ; Réverb : durée (0.1 à 60 s) et mix (0 : son direct seul, 100 : réverbération seule), en Ensemble et en Séparées ; les canaux et Ensemble / Séparées sur une seule ligne, l'avertissement s'efface ; On/Off ; projet enregistré, rouvert : tout revient. Le menu Studio, User ; clic droit sur le module ; Delete a user module.
- [ ] Galets (`CMGS-Tool-INT-Galets.mSL`) : sous chaque case, Taille, Densité, Vitesse, Gain, sur une ligne, ou 2 + 2 dans une fenêtre étroite, lisibles et alignés sous leur case ; chacun n'agit que sur son son ; Niveau, les filtres, la réverb : sur tous ; à côté de Grains 1.0, sans se gêner ; projet rouvert : tout revient.
- [ ] Averse et Galets avec Scramble (2026-12-28) : retirer l'ancien module et son instance, déposer de nouveau le fichier ; en Ensemble, 4 canaux ou plus : le grave, le médium et l'aigu d'un même grain sur des haut-parleurs différents, sans clic toutes les 5 s ; en Séparées, chaque bande reste dans ses canaux.
- [ ] Ressac (`CMGS-Tool-INT-Ressac.mSL`), sur une piste de 4 canaux ou plus : un fichier stéréo lâché sur Son : le son s'installe en 11 à 15 s, sur tous les canaux ; les quatre balances, F0, Q, Attack, Link ; Gelé : les grains continuent ; projet rouvert : tout revient. Un lecteur, cellule du type de boucle : le menu (bounce, Jump / Cross the line end, Free loop, les writers) coche et choisit la bonne ligne.
- [x] Présets de Grains 1.0 (2026-12-28 ; retirer l'ancien module, déposer de nouveau le fichier) : la case Action, en bas à droite, et un clic droit sur le titre : le même menu ; Save sans préset en cours : les numéros ; le titre « Grains Preset 1 » ; une étoile dès qu'un réglage, un pad ou un son change, pas en ouvrant un menu ; Reload ; Save N° sur un numéro déjà pris : confirmation ; Load N° : les seuls numéros qui existent, le bon chargé ; Set identification ; un fichier de préset déposé dans la fenêtre ; projet rouvert : titre et étoile retrouvés.
- [x] Help des modules (2026-12-28 ; déposer de nouveau les trois Grains et Morphing) : menu Action, Help, en tête ; le texte est lisible, le module s'agrandit s'il était trop petit ; un clic gauche ou droit, sur un curseur, une case, un autre module : l'aide disparaît et rien d'autre ne bouge ; les autres entrées du menu (Save, Random, Load N°, Set identification) font toujours ce qu'elles disent.
- [x] Touches des modules, `onKey` (2026-12-28 ; déposer de nouveau Grains 1.0) : la souris sur le module, « ? » affiche l'aide ; une touche refusée (L, U...) fait la même chose qu'avant ; hors du module, « ? » ne fait rien de plus ; dans Morphing (Espaces), Cmd+V sur le module colle toujours une diffusion.
- [x] Présets, Identification ? (2026-12-28 ; relancer REAPER, pour le script auxiliaire 1.13) : menu Action, dernière entrée : la liste s'ouvre aussitôt ; Use it change l'identification, Load N charge le préset ; un fichier copié dans CMGS-data/Presets est montré avec (CMGS).
- [x] £ dans un data, bus réservé (2026-12-28) : dans un projet neuf, déposer les trois Grains, un son dans chacun : on l'entend, réverbération comprise ; « Séparées » puis « Ensemble » ; enregistrer, fermer, rouvrir : même chose.
- [x] Modules utilisateurs dans le Game Master (2026-12-28 ; fermer puis rouvrir le projet d'abord) : déposer `Tuto-05-Semis.mSL` : le
      module s'ouvre ; « Clip » et « Nombre » sur des clips du projet, puis « Un », Départ, Arrêt : on entend les clips, les potentiomètres
      agissent aussitôt ; les touches « p » et « ? » ; menu Action : Save, Load, Random, l'étoile ; le menu Studio : le sous-menu User, les
      autres modules (ajouter, retirer, monter, descendre), Action > Delete a user module ; le projet enregistré, rouvert : les valeurs. Un
      groupe joué par Auto Play pendant ce temps : pas de trou.
- [x] Memory use (2026-12-28 ; déposer de nouveau les trois Grains, un son long dans chacun) : menu Action, Memory use, 10 % dans chaque module : la
      ligne d'aide dit ce qui est lu, le son repart ; le menu : le choix coché, « free now » ; Default rend la longueur ; Mute et Solo gardés (1.0,
      2.0) ; le projet enregistré, rouvert : le choix est là. Dans un module sans cette fonction, l'entrée est grise.
- [ ] Airain (2026-12-29 ; Interstys, Tools…) : à l'oreille :
      1. un son bref ou percussif, puis un son tenu ; les douze corps, dont Dim, Aug, 6/7/9, et Random (d'autres hauteurs à chaque clic ; Save puis Load les redonne) ; Hauteur, Écart, avec Glissé à 0 puis à 2 s ;
      2. Métal de 0 à 100, Vibration ; Résonance à 60 s ; Creux, Brillance ; le Mix ; le niveau, d'un réglage à l'autre ;
      3. clic sur la case Son : l'entrée de la piste, il traite la piste ; un autre clic : le fichier ; clic droit : le menu ; Off : la résonance s'éteint seule ;
      4. Save, Load, Random, Reset defaults (le son gardé, l'étoile ; aussi dans Averse, Galets, Ressac), Help ; le projet enregistré, rouvert ; 2, 8 et 64 canaux (la charge du processeur) ; avec Averse en même temps ;
      5. (1.2) la sortie d'« accord » enregistrée dans une ligne reste centrée sur zéro ; des grains de cette ligne réinjectés dans « entree » à
         -40, puis -27 dB : plus de très basses fréquences qui s'emballent.
- [ ] Fréquencemètre (2026-12-29 ; un effet, type « Frequency meter ») : la source, une voix ou un instrument seul : la note, les cents, lisibles, avec
      1, 2, 8 et 64 canaux, dans un panneau étroit ; + et - ; un silence, un bruit : « -- » ; A4, Level, Clarity au clavier, clic droit : le défaut ; Out : Pitch
      vers la fréquence d'un filtre (Oct, profondeur 1, 440 Hz) : il suit la voix ; Glide ; le projet rouvert.
- [ ] L'aide par « ? » (2026-12-29 ; Interstys, étape 1) : ? sur Line, Reader, Writer, Effect (Filter, Frequency meter, Scramble) : le texte lisible, en thème
      clair et sombre, avec un zoom de 150 % ; les réglages du module pendant que l'aide est ouverte ; la molette, le bord tiré, le double clic, la croix ;
      un panneau étroit, un panneau plein ; ? dans la Console en tapant : pas d'aide ; un .md corrigé, l'aide rouverte : le nouveau texte.
- [ ] La page d'accueil (2026-12-29 ; Interstys) : un Interstys neuf : elle s'affiche ; le clic droit dessus ouvre le menu ; un autre onglet : elle suit ; un module
      affiché : elle disparaît ; sa croix ; ? sur un panneau vide : elle revient ; un projet qui a des modules : elle n'apparaît pas, même un instant.
- [ ] « Remove… » unique (2026-12-29 ; déposer de nouveau Averse et Galets) : menu Studio, Action, « Remove a user module… », et le menu Action du module :
      1. Averse joue, « The screen only » : le son continue ; Remove a user module… : Averse sous « Without a screen » ; Averse déposé de nouveau : son écran, sur On ;
      2. l'écran seul, le projet enregistré, rouvert : Averse est toujours sous « Without a screen » ; l'y choisir : le son se tait ;
      3. « The screen and its sound », coché : tout part, Galets continue ; 4. Espaces, Morphing : « Remove it », le projecteur est rendu.
- [x] CMGS Tools (2026-12-29 ; relancer REAPER, pour le script auxiliaire 1.14 ; un projet neuf, une piste de 8 canaux) :
      1. Interstys, menu Studio, Tools… : Averse, Galets, Ressac, Squelette, sans préfixe ; en choisir un l'ouvre dans l'onglet ;
      2. un son (mono, puis stéréo) dans chacun ; les quatre jouent ensemble (Memory use à 10 %) ; Help ne parle plus de « Grains » ;
      3. Save, Load, Random dans Squelette et Averse ; le fichier s'appelle `CMGS-INT-Averse-Preset-1.mSL` ;
      4. le projet enregistré, rouvert : les modules, les sons et les réglages sont là ;
      5. une copie de Squelette nommée `CMGS-Tool-INT-Essai.mSL` dans le dossier Data du projet : « Essai (project) » dans le menu ;
      6. Espaces, Tools… : Morphing, Scene, Scene-2.0 s'ouvrent et marchent ;
      7. Game Master et ScriptMaster, Tools… : « no tool for … » ; « Delete a user module » et « Clear All » du menu Action marchent toujours ;
      8. Interstys, Averse et Ressac jouent ; Tools…, Remove, Averse : le menu dit ce qui part ; le fermer sans choisir : rien ne change ;
         « Remove it » : Averse se tait, Ressac continue, Patch ne montre plus Averse, son onglet reste utilisable ; Averse choisi de nouveau
         dans Tools… : il marche, ses présets sont toujours là ;
      9. enregistrer après un retrait, fermer, rouvrir : l'outil retiré ne revient pas ;
      10. (corrigé le 2026-12-29) Averse et Galets jouent, puis Off ; dans Galets, « Canaux par bande » 1, 2, 1, « Séparées », pendant le jeu et à
         l'arrêt, plusieurs fois : une fois la réverbération éteinte, le VU-mètre, effacé d'un clic, reste à -60 (un signal constant de -54 dB restait).
- [x] Modules utilisateurs dans ScriptMaster (2026-12-28) : déposer `Tuto-04-Pulsation.mSL` : le module s'ouvre ; Départ : les pas s'allument l'un après l'autre ; Tempo, Hasard, Pas agissent aussitôt ; Arrêt ; les touches « p » et « ? » ; menu Action : Help, Save, Load, Random, Identification ? ; enregistrer, fermer, rouvrir : le module est là, à l'arrêt, avec ses valeurs (Tempo, Hasard, Pas), même sans Save ; menu Studio, Action, Delete a user module.
- [x] Patch et modules utilisateurs (2026-12-28 ; déposer de nouveau les trois Grains) : module Patch, choisir un effet ou un lecteur de Grains : le titre « Patch : Grains 1 », la première case « Grains 1 » (tous les modules : « Patch : All » ; sinon « Patch ») ; un clic ouvre le module dans l'onglet ; menu Action, « Open the user module » : de même ; la souris sur une boîte : le nom du module dans le texte ; un effet qui n'est à aucun module : « Patch ». Le module Grains s'appelle « Grains 1 » : déposé dans un projet qui a l'ancien « Grains », il prend sa place, le même son. Après Save ou Load, le titre : « Grains 1 : Preset 3 ».
- [x] Random (2026-12-28 ; déposer de nouveau Grains 1.0) : menu Action, Random, 5 % : les curseurs bougent à peine ; 95 % : partout ; le son suit ; l'étoile ; Reload rend le préset ; Set identification, juste dessous, fonctionne toujours, avec ou sans préset existant. Les mêmes essais dans Grains 2.0 et 3.0. Morphing (Espaces) : Diagonale, puis Random 20 % : quelques lignes de la matrice Cible changent de sortie, le projecteur y va ; encore Random : cela s'ajoute ; un clic sur Diagonale : intacte ; Save après Random, une autre cible, Load : la même matrice ; Silence : un message ; module Off : un message.
- [x] Présets, étape 2 (2026-12-28 ; déposer de nouveau les fichiers). Grains 1.0 et 2.0 : Mute, Solo, Retirer le son, choisis au clic droit, mettent l'étoile. Grains 2.0 : la case Action, les potentiomètres des quatre sons repris. Grains 3.0 : la case Action à droite de Gelé ; un préset Gelé avec le même son reste gelé, avec un autre son se remet en écriture. Espaces, Morphing (Tuto-02) : la case Action au bout du pad Cible ; Save sur Hasard, une autre cible, Load : le même tirage, sans passer par une autre cible ; la taille fixe et Auto, la configuration de la case Cible ; module Off : le message ; un choix au clic droit (taille, configuration) met l'étoile.
- [x] Effet Scramble (2026-12-28) : la ligne du pad (First, Count, Period, Time : menus et valeurs tapées ; Count : All, en tête du menu, ou Shift + clic, remet First à 1 ; le nombre choisi est coché et le bon ; Running / Paused) ; l'ordre courant suit ; à l'écoute, sur plusieurs canaux, des échanges sans clic ; Pause ; Bypass, Off et le bouton On/Off : retour en fondu à l'ordre normal ; projet rouvert : les réglages reviennent.
- [ ] Le graphe Patch ; export d'un patch et d'une session, puis réimport.

## Les documents, à la première version stable (1.0)

- [ ] Retirer la phrase « La première version stable, la 1.0, est en préparation… » du manuel général (§ 4.2.1, FR
      et EN), du README (FR et EN) et de la page jack461.github.io ; la page Releases contient bien l'archive.

## ScriptMaster, FilePlayer

- [ ] ScriptMaster : éditer et lancer un script, le débogueur.
- [ ] FilePlayer : lecture d'un fichier son, piloté par le Game Master.
