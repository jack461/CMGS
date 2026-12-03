---
title: "CMGS — fragment qualité audio"
lang: fr-FR
---

# La qualité audio : temps réel et rendu (projet)

*Conception du 3 décembre 2026, à la demande de l'auteur, après les mesures de la réverbération d'Espaces : « réfléchir à
un indicateur global : qualité audio un peu moindre pour un travail temps réel, avec un pourcentage de dégradation que
l'on pourrait régler, et qualité audio maximale pour un rendu que l'on ne fait pas en temps réel ». Choix de l'auteur :
Espaces d'abord, un réglage manuel seulement (pas de mode automatique), cette conception avant le code. Rien n'est encore
réalisé.*

## Principe

En temps réel, chaque bloc audio doit être calculé avant le suivant : à 512 échantillons et 48 kHz, en moins de 10,7 ms.
Un plugin JSFX est calculé sur un seul cœur, avec les autres plugins de sa piste. Quand il dépasse ce temps, REAPER
compte un « RT Xrun » et le son se casse (on l'entend comme une distorsion). Un rendu hors temps réel n'a pas cette
limite : il prend le temps qu'il faut.

Le réglage de qualité permet de travailler en temps réel avec des réglages lourds (une réverbération de 128 lignes, de
nombreux projecteurs) en acceptant des économies peu audibles, puis de rendre le projet avec la qualité maximale :

- **Maximum** : tout est calculé au mieux ; c'est le mode du rendu ;
- **Temps réel, économie N %** (N de 0 à 100) : chaque module traduit N en paliers fixes de ses propres économies.

L'économie doit rester **proche de l'inaudible** : ce qu'on entend en composant doit ressembler au rendu. Les paliers
vont donc des économies les moins audibles (la précision d'une interpolation) aux plus audibles (le nombre de lignes
d'une réverbération), et N ne fait que choisir jusqu'où l'on va.

## Ce que l'on sait mesurer

Depuis le 3 décembre 2026, Espaces mesure le coût de son audio en part d'un cœur (le temps de calcul sur la durée du
bloc). Le pourcentage affiché par REAPER porte au contraire sur tous les cœurs de la machine : avec 8 cœurs, 12,5 % y
correspondent à un cœur entier.

- **Le module Global** : une ligne de texte donne les parts des entrées, des projecteurs, des réverbérations, des
  sorties et de @block, leur total et son pic ; le menu Actions écrit cette trace dans le log (« CPU -> log »), remet
  les pics à zéro, ou profile les réverbérations pendant 2 s (« Profile the reverbs ») : les réglages, l'entrée, les
  lignes, la matrice, les écritures et sorties.
- **Les modules Reverb A … D** : une ligne de texte donne la part de chaque réverbération et son pic ; au-delà de 60 %
  d'un cœur, elle prévient et le log le signale.

Ces mesures ont appris trois choses :

1. **La part d'un cœur, pas le total de REAPER, est la vraie limite.** Le reste d'Espaces prend sa part du même cœur
   (environ 5 % en charge) ; au-delà d'environ 90 % du bloc, le son se casse.
2. **Un cœur peu chargé tourne au ralenti.** macOS baisse la fréquence d'un cœur peu utilisé : réverbération éteinte,
   les projecteurs coûtent 12,9 % au lieu de 3,3 %. Une charge qui arrive d'un coup tombe sur un cœur lent pendant
   environ un bloc (tout y coûte 1,5 fois plus). Espaces fait donc chauffer le processeur pendant 4 blocs avant de
   démarrer une réverbération (une attente active de 15, 30, 45 puis 60 % du bloc).
3. **Un rendu lourd peut être plus lent que le temps réel** (23 s pour 19 s de son à 128 lignes). C'est justement le
   cas où l'on veut la qualité maximale.

## Pourquoi pas de mode automatique

Un JSFX ne sait pas si REAPER fait un rendu hors temps réel : aucune variable ne le dit. On ne pourrait que comparer
l'avancée du son à celle de l'horloge (time_precise) : un rendu plus rapide que le temps réel se repère, un rendu plus
lent non. Le mode automatique se tromperait donc précisément sur les projets lourds. Le réglage reste manuel, et
visible : une cellule colorée tant que l'on est en mode économie, pour ne pas oublier de repasser en Maximum avant un
rendu.

## Le réglage

- **Où** : dans le module Global d'Espaces, une cellule « Quality » : « Quality : Max » ou « Quality : RT 40 % » ; clic
  gauche : Maximum ↔ Temps réel (la dernière économie choisie) ; clic droit : un menu (Maximum, Temps réel 20, 40, 60,
  80, 100 %, une valeur tapée) ; Cmd + glisser : la valeur (la règle « Std » des cellules). En mode Temps réel, la
  cellule a le rôle Alerte (orange) : elle se voit.
- **Sauvé** avec le projet (dans l'enregistrement de Global) et dans les presets de session.
- **mSL** : une clé des settings (`quality max|rt N`) et un mot de call (`` call(`quality, N) `` : -1 Maximum, 0 … 100
  Temps réel), pour basculer depuis un script (par exemple avant un rendu lancé par un script).
- **Le log** : chaque changement de mode y est écrit, avec l'économie et ce qu'elle change.

## Les économies d'Espaces

Chaque économie a un seuil : elle s'applique quand N l'atteint. Les seuils ci-dessous sont une première proposition, à
régler à l'écoute ; les gains viennent des profils du 3 décembre (réverbération Salle, 128 lignes, 10 canaux).

| Seuil | Module | Économie | Gain attendu | Audibilité |
|---|---|---|---|---|
| 1 % | Réverbérations | lignes lues sans interpolation quand il n'y a pas de wow (délais arrondis) | environ 15 % des lignes | nulle |
| 1 % | Réverbérations | le wow calculé tous les 64 échantillons (au lieu de 16) | faible | nulle |
| 20 % | Projecteurs | les gains de la matrice mis à jour tous les 4 échantillons (interpolés entre) | à mesurer | nulle |
| 20 % | Sources spatiales | les points d'une trajectoire calculés tous les 8 échantillons | à mesurer | très faible |
| 40 % | Réverbérations | 4 réflexions précoces par canal au lieu de 8 | environ la moitié de l'entrée | faible (moins dense au début) |
| 60 % | Réverbérations | un étage de diffusion en moins | environ 20 % de l'entrée | faible |
| 80 % | Réverbérations | les lignes limitées à 64 | environ la moitié des lignes, de la matrice, des écritures | faible (rendus 64 / 128 « très similaires ») |
| 100 % | Réverbérations | les lignes limitées à 32 | encore la moitié | audible |

Les économies qui changent la disposition d'une réverbération (ses lignes, ses étages) lui donnent une nouvelle zone de
travail : elle redémarre (sa queue est perdue). Elles ne s'appliquent donc qu'au changement de mode ou d'économie, jamais
en cours de lecture d'elles-mêmes. Les autres s'appliquent au bloc suivant, sans coupure.

Le réglage des modules ne change pas : une réverbération réglée sur 128 lignes reste « 128 lines » dans son pad, et sa
ligne de texte dit ce qui tourne réellement (« 64 lines (quality RT 80 %) »). En revenant en Maximum, elle retrouve ses
128 lignes.

## Le rendu

Le déroulement conseillé : composer en Temps réel, avec l'économie la plus faible qui ne casse pas le son (la ligne CPU
de Global aide à la choisir) ; avant le rendu, passer en Maximum (la cellule redevient neutre) ; rendre ; revenir en
Temps réel. Le manuel d'Espaces le dira, et la cellule orange le rappelle.

## Les autres applications (plus tard)

Le même principe vaudra pour Interstys (le suréchantillonnage de la saturation, la densité des grains, les lignes de
Matrix, Shimmer et Reverb, la précision des lectures fractionnaires), le Game Master et le FilePlayer (la qualité de
l'interpolation des lecteurs). Un réglage commun pourra alors passer par la mémoire partagée (une case de
mSL_gmem_map), basculé d'un seul endroit pour toutes les applications, chacune gardant sa propre table de seuils.

## Les étapes proposées

1. Le réglage : la cellule Quality de Global, la sauvegarde, la clé des settings et le mot de call, le log.
2. Les économies des réverbérations (le moteur mSL_FDN reçoit l'économie dans son contexte, FDN_CxQ ; Interstys lui
   passe 0 en attendant l'étape 5).
3. Les économies des projecteurs et des sources spatiales, après les avoir mesurées (des profils comme celui des
   réverbérations).
4. Le manuel d'Espaces (le réglage, le tableau des seuils, le rendu) et un test Ex-30xx.
5. Plus tard : les autres applications, et le réglage commun en mémoire partagée.

## Questions ouvertes

- Les seuils : faut-il les montrer à l'utilisateur (un tableau dans le manuel) ou seulement les effets du mode choisi ?
- Une économie automatique de secours : quand la ligne CPU dépasse 90 % pendant une seconde, passer d'un palier (avec un
  message dans le log) ? Ce serait une adaptation à la charge, que l'on a écartée pour la qualité, mais elle éviterait
  le son cassé en concert.
- Les presets de session : faut-il y sauver le mode, ou le laisser propre au projet ouvert ?
