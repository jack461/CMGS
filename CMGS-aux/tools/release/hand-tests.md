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
- [ ] Le module utilisateur du tutoriel `Tuto-01-Projecteur-1.mSL`.
- [ ] L'écran Live et sa sauvegarde ; un contrôleur AKAI APCmini si disponible.

## Interstys

- [ ] Une recette de `CMGS-scripts/Algorithms` et un preset de `Presets` : on entend le résultat.
- [ ] Le graphe Patch ; export d'un patch et d'une session, puis réimport.

## Les documents, à la première version stable (1.0)

- [ ] Retirer la phrase « La première version stable, la 1.0, est en préparation… » du manuel général (§ 4.2.1, FR
      et EN), du README (FR et EN) et de la page jack461.github.io ; la page Releases contient bien l'archive.

## ScriptMaster, FilePlayer

- [ ] ScriptMaster : éditer et lancer un script, le débogueur.
- [ ] FilePlayer : lecture d'un fichier son, piloté par le Game Master.
