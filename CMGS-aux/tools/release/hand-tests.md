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
