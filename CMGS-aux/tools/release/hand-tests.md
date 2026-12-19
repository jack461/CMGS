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

## Game Master

- [ ] Le tutoriel GM-Octo : `** GAME MASTER / SESSION OCTO READY **`, Auto-play joue.
- [ ] Glisser-déposer de sons sur des numéros de clips.

## Espaces

- [ ] Une configuration de diffusion (Diffusion-1.mSL) ; projecteurs, matrice, Mute/Solo.
- [ ] Vues Space A..D : les cinq modes de la souris, trajectoires, écoute (Listener) ; vues Edit A..D.
- [ ] Le module utilisateur du tutoriel `Tuto-01-Projecteur-1.mSL` (introduction aux configurations) : il s'ouvre dans l'onglet courant au dépôt du fichier (show), Off au chargement, le bouton On/Off ; le menu du clic droit (sur le titre, la ligne, la matrice ; pas sur le curseur) : Load a configuration, Save as new configuration... « 120 Large », Replace configuration.
- [x] Le tutoriel `Tuto-02-Morphing.mSL` (voir le morphing) : le module « Morphing » s'ouvre au dépôt ; chaque case du pad Cible fait glisser les poids actuels du projecteur 1 (matrice du haut) vers la cible (matrice du bas) dans le temps du curseur ; la valeur sous la souris ; Rendre : la configuration revient ; la ligne sous le module tirée : des cases plus grandes. Les deux matrices côte à côte ; un panneau trop bas : elles s'y logent, cases plus petites. La ligne sous le module tirée vers le haut : le module plus bas que sa hauteur automatique, les cases rétrécissent (2 points au moins) ; double clic : la hauteur automatique. Après réouverture du projet, le pad marche encore (le script relancé).
- [ ] `Tuto-02-Morphing.mSL`, 2026-12-18 : à l'ouverture, les deux matrices, à cases carrées, réparties en largeur, visibles quelle que soit leur taille (2, 10, 84 : sans numéros s'il le faut) ; Off : elles gardent leur taille, vides ; le nombre de canaux de la piste changé : leur taille suit (case Auto:N), On comme Off, sauf une taille fixe choisie au menu (Taille:N) ; la ligne du bas change leur hauteur ; clic droit sur la case Cible, une configuration ou Proj : la matrice Cible la montre aussitôt ; le curseur Temps donne la durée du passage.
- [ ] Game Master et File Players, 2026-12-19 (recompiler les deux, ou relancer REAPER) : les modes Loop à l'oreille (GDepth grains à la fois, donc plus denses et plus forts ; tailles entre les deux valeurs de Gsize ; sens et inharmonicité propres à chaque grain) ; le rejeu depuis le Play Log (Play, Loop, un clip alias, un son hold) ; un hold, un stop pendant le hold ; mute et démute. La commande Duplicate du menu d'un lecteur (Play, Loop, un clip alias) ; un fichier trop long pour la mémoire (plus de 4 min en stéréo) : la durée demandée respectée, avec son fondu ; verrouillé puis déverrouillé ; relancé. Dyn.Rate et Transpose changés pendant un Play : le fondu de fin toujours entendu, à la fin du clip ou de la durée demandée ; Read Reverse (94) avec et sans le drapeau 0x1000 de FLM2 ; la touche e sur un clip en cours : il continue, sur un lecteur inactif : le dernier clip est rejoué.
- [ ] `Tuto-01-Projecteur-1.mSL`, 2026-12-18 : dans la ligne, un poids en dB (« 1 > 2 -6 ») est accepté et réécrit en dB ; le nombre de canaux de la piste changé : la ligne suit (la matrice par défaut s'étend, une autre garde ses poids ; seuls ceux des canaux de la piste sont écrits). La matrice se voit toujours (48, 84, 128 canaux) : ses cases rétrécissent avec la hauteur comme avec la largeur, sans numéros ni valeurs quand ils ne tiennent plus ; le clic dans une petite case change la bonne case ; la ligne sous le module tirée vers le bas l'agrandit, vers le haut la réduit.
- [ ] Configurations, vue Speakers, 2026-12-18 : le texte « The layout 1 "Acousmonef" (in use) : 80.4 speakers, ... » (numéro, nom, A.B : A haut-parleurs, B Sub), les cases « 1 Acousmonef  80.4 », le titre du menu du clic droit, le menu de la case Speakers ; Edit it in : le module Edit prend le nom de la disposition ; Export : toutes les lignes hppos, les couleurs (hpcolor), relu sans erreur. 64 dispositions au lieu de 8 : le menu de la case Speakers et « Replace the named layout » des modules Edit (kind Speakers) ne montrent que celles qui existent, avec leur numéro ; au-delà de 20, des sous-menus de 16 ; chaque article choisit la bonne disposition.
- [x] Les présets des projecteurs, 2026-12-18. Modules Projector A..H (2 lignes de 10 cases) : la case Preset (clic gauche : le suivant, Shift : le précédent ; clic droit : le menu, charger, Save into, Save as, Rename), la case Save preset (clic gauche : la question, « 12 », « Nappe » ou « 12 Nappe ») ; un numéro déjà pris : Replace, Change ou Cancel ; les autres cases (Morph, Blur, Config, Vol, Source, Outdiff) répondent comme avant, glissés compris. Module Configurations, vue Presets : les cases, le texte, Cmd+clic, le menu du clic droit (Load, Replace it, Copy, Renumber, Rename, Export relu, Delete), la case Save P1 as... ; projet enregistré puis rouvert : les présets et leurs noms. APCmini, page 1 : les présets 0 à 63. Vue Presets : un rond à droite de chaque case, de la couleur de la touche de la page 1 (`color 0` à `color 15` dans `prop` ; MK2 et MK1), lisible sur un thème clair et un thème sombre ; un préset sauvé ou supprimé à l'écran : sa touche s'allume ou s'éteint aussitôt. Clic droit, Color : les 16 couleurs (la sienne cochée) ; le rond et la touche changent, le reste du préset non ; Export et Delete, plus bas dans ce menu, font toujours ce qu'ils disent ; remplacer le préset garde sa couleur.
- [x] Les touches @ et # (projecteur courant), 2026-12-18. Un morphing long, @ : il s'arrête là où il en est (case « Frozen » du module Projector) ; changer une configuration, le volume : encore possible ; @ quand plus rien ne bouge : tout repart. Une MetaSurface puis un Sound Brush qui pilotent le projecteur courant (trajet, rotation, Attack long) : @ les met en pause, la matrice ne bouge plus ; la brosse un peu déplacée : le son suit ; # : la question (« 120 », « Large », « 120 Large »), un numéro pris : Replace, Change, Cancel ; la configuration sauvée, chargée dans un autre projecteur, sonne pareil ; @ rend le mouvement. Les autres projecteurs continuent. Taper @ ou # dans une question ou dans la console ne fige rien ; dans une vue Space, @ reste le choix des niveaux.
- [x] Les fichiers du module Configurations, 2026-12-18 (4 cases sous la première ligne, un trait fin dessous). Glisser un fichier mSL du Finder sur une case : son nom seul ; le pointeur dessus : le nom gardé (`<CMGS>/...`, `<Project>/...` ou le chemin complet) dans les lignes du bas ; un clic : il est chargé et exécuté ; clic droit : Load and run, Forget, Write its path ; plusieurs fichiers glissés ensemble : les cases libres ; un fichier déposé ailleurs dans le module est exécuté comme avant. Le projet enregistré, rouvert : les noms sont là.
- [x] Les couleurs des haut-parleurs (hppos `hpcolor`, 4e composante) dans les vues 3D ; la case Color et la touche k d'Edit A..D.
- [x] La vue Salle (menu de la vue > Room view) dans Space A..D et Edit A..D : proportions de la salle, grille 2 m / 1 m / 50 cm, coordonnées en mètres, les gestes (Move, Alt, points d'Edit, Snap).
- [ ] Les boutons On/Off des modules Projector, Listener, Reverb, VU meter / Limiter, MetaSurface, Sound Brush (3e état Off), Space (Off : le projecteur en Direct, mouvement suspendu).
- [ ] L'écran Live et sa sauvegarde ; un contrôleur AKAI APCmini si disponible.
- [ ] Sound Brush : les gestes sur la matrice, la matrice tournée (menu de la vue : entrées en haut, sorties à droite), l'aide (?) en colonne, Drive (menu de la case Projector) ; la bande du bas (SB et MS) : clic, saisie de la croix, Cmd+clic glissé, glissé vertical et son menu.
- [ ] Le zoom des vues SB et MS (Cmd + molette, + - =, case 47 Zoom, menu de la vue) ; la case 46 Couleur du SB ; après Clear du SB, plus aucun canal ne joue.

## Interstys

- [ ] Une recette de `CMGS-scripts/Algorithms` et un preset de `Presets` : on entend le résultat.
- [ ] Le graphe Patch ; export d'un patch et d'une session, puis réimport.

## Les documents, à la première version stable (1.0)

- [ ] Retirer la phrase « La première version stable, la 1.0, est en préparation… » du manuel général (§ 4.2.1, FR
      et EN), du README (FR et EN) et de la page jack461.github.io ; la page Releases contient bien l'archive.

## ScriptMaster, FilePlayer

- [ ] ScriptMaster : éditer et lancer un script, le débogueur.
- [ ] FilePlayer : lecture d'un fichier son, piloté par le Game Master.
