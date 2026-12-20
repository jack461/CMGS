---
title: "CMGS — fragment Scène"
lang: fr-FR
---

# La Scène, un module simple de mise en espace (projet)

*Première proposition, 20 décembre 2026, à la demande de l'auteur : un module utilisateur d'Espaces pour une compositrice
qui débute dans la multiphonie. Elle travaillera probablement avec des sons mono ou stéréo, préparés dans d'autres logiciels ou
dans d'autres projets REAPER. L'auteur en approuve l'approche et a choisi le nom du module. Rien n'est réalisé ; les choix
marqués « proposé » restent à confirmer.*

## L'idée en quelques lignes

Le module s'appelle **Scène** : on y fait la mise en scène des sons. On les place et on les déplace comme un metteur en scène
place et déplace des acteurs. On voit la salle d'en haut, les haut-parleurs autour, et jusqu'à huit sons, huit pastilles de couleur. Pour chaque
son, quatre questions, dans l'ordre où on se les pose en écoutant :

1. **Où est-il ?** On tire sa pastille.
2. **Quelle place prend-il ?** Un point, une paire, toute la salle.
3. **Que fait-il ?** Il reste, traverse, tourne, erre…
4. **Quand commence-t-il à bouger ?** Avec le son, en continu, ou à la main.

Une cinquième question concerne l'ensemble : **comment passe-t-on d'une disposition à une autre ?** Ce sont les tableaux.

## Le nom, et les anciennes scènes

Espaces employait déjà le mot « scène » pour tout autre chose : un ensemble de 16 groupes de 16 configurations. L'auteur a donné le mot
au nouveau module, où il dit bien ce que l'on fait. L'ancienne notion s'appelle désormais une **banque** (*bank*) : banque 1,
groupe 2, item 3. Le changement est fait depuis le 20 décembre 2026 :

| Où | Avant | Maintenant |
|-------------------------------|---------------------|-------------------------------------------|
| les manuels | scène, *scene* | banque, *bank* |
| le module et ses menus | `Scenes`, `Scene 1` | `Banks`, `Bank 1` |
| le mot-clé des settings | `scene n` | `bank n` ; `scene n` reste accepté |
| les préréglages | `sgi s g i` | inchangé |

Les anciens fichiers de configuration restent lisibles, et les projets aussi, car un onglet retient le numéro d'un module et non
son nom. Les présentations exportées (`Layout`), elles, citent les noms : `Scenes` y reste accepté.

## Où placer la limite

### Ce qu'elle n'a pas à connaître

Pour obtenir ce résultat aujourd'hui, il faut comprendre les projecteurs, les configurations, les diffusions d'entrée, les
sources spatiales, les lois, les trajectoires et leur mélange, puis faire les envois dans REAPER. Aucun de ces mots ne doit
apparaître dans le module. Ils restent dessous : la Scène règle de vrais projecteurs, que l'on pourra ouvrir plus tard.

### Les règles

| Règle | Conséquence |
|---------------------------|-------------------------------------------------------------|
| Tout tient sur un écran | pas d'onglet à ouvrir, pas de page cachée |
| Tout se fait au clic gauche | le clic droit n'est jamais nécessaire |
| Chaque réglage s'entend aussitôt | pas de bouton « appliquer » |
| Sept réglages continus au plus | trois pour le son, deux pour le geste, deux pour l'ensemble |
| Aucun réglage ne casse le son | des plages sûres, un limiteur toujours en place |
| On revient toujours en arrière | un bouton Annuler, plusieurs niveaux |
| Ce que l'on entend est ce que l'on rendra | voir « Le temps », plus bas |

Les plages sont donc volontairement étroites, au contraire des effets d'Interstys. Les extrêmes restent accessibles dans les
modules d'Espaces.

### Ce qui est écarté de la première version

- la hauteur (les dômes), sauf si sa salle en a un ;
- les matrices, la Sound Brush et la MetaSurface ;
- les traitements du son : elle les fait ailleurs, et la Scène reçoit des sons finis ;
- plus de huit sons à la fois : au-delà, on regroupe plusieurs pistes REAPER en un seul son.

## Le module

```
[On] Scène                           Écoute : Salle | Casque
+----------------------------------------------------------+
|        o 1                                  o 2          |
|                    (3)                                   |
|   o 8                        - - ->                 o 3  |
|            (1)====(1)      (2)                           |
|   o 7                                               o 4  |
|                                                          |
|        o 6                                  o 5          |
+----------------------------------------------------------+
Son       1 Voix | 2 Cloche | 3 Eau | 4 ... | 8 ...
          Niveau      Largeur      Réverb
Geste     Fixe | Traverse | Balance | Tourne
          Approche | Erre | Saute | Envahit
          Durée       Ampleur
Départ    Avec le son | En continu | À la main
Tableaux  1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | Garder
          Passage (s)      Résonance
Annuler | Muet | Seul | Ouvrir
```

Les `o` sont les haut-parleurs, les nombres entre parenthèses les sons. Le son 1 est large : ses deux canaux sont écartés. Le
son 2 se déplace, et l'on voit son chemin.

### Le plan

- Tirer une pastille déplace le son. Cliquer une pastille choisit le son que les réglages concernent.
- Au-delà du cercle des haut-parleurs, le son **s'éloigne** : il faiblit et devient plus réverbéré. La distance n'est donc pas un
  réglage : c'est un endroit.
- Le halo d'une pastille montre le niveau du son, sa taille montre la largeur.
- Chaque haut-parleur s'éclaire selon ce qu'il reçoit : on voit ce que l'on entend, et l'on apprend.

### Les trois réglages du son

| Réglage | De | À |
|--------------|-----------------------------|----------------------------------------------|
| Niveau | silence | 0 dB |
| Largeur | un point | toute la salle |
| Réverb | un son sec | un son noyé dans la réverbération commune |

`Résonance`, en bas du module, règle la durée de cette réverbération, commune à tous les sons.

**La largeur** remplace trois notions d'Espaces (la source, son étendue, la portée de la loi) par une seule :

| Largeur | Ce que l'on entend | Dans Espaces |
|-----------|---------------------------------------|-------------------------------------|
| 0 % | un point, même pour un son stéréo | deux points confondus |
| 50 % | une paire, de part et d'autre de la pastille | deux points écartés |
| 100 % | tous les haut-parleurs | écart et portée au maximum |

La Scène lit toujours deux canaux par son. Un son mono posé sur une piste REAPER arrive identique sur les deux : il suit le même
chemin qu'un son stéréo. **Il n'y a donc pas de choix « mono ou stéréo » à faire.** Une correction de niveau compensera
l'addition de deux canaux identiques au même endroit.

Une limite à dire dès la première séance : un son mono envoyé partout n'enveloppe pas, car l'oreille le place dans le
haut-parleur le plus proche. Pour remplir une salle, il faut des canaux différents : un son stéréo, de la réverbération, ou
plusieurs sons voisins. Si le besoin se confirme, une décorrélation ajoutée à `Largeur` serait la première extension du moteur.

### Les huit gestes

| Geste | Le son… | Ampleur |
|--------------|-------------------------------------------|--------------------------------|
| Fixe | reste où on l'a posé | (sans effet) |
| Traverse | part de sa place, traverse la salle, s'arrête | la longueur du trajet |
| Balance | va et vient autour de sa place | l'écart |
| Tourne | fait le tour du centre | le sens et l'ouverture de l'arc |
| Approche | vient du lointain jusqu'à sa place, ou l'inverse | la distance de départ, et le sens |
| Erre | se promène lentement, au hasard | l'étendue de la promenade |
| Saute | change de place d'un coup, plusieurs fois | la distance des sauts |
| Envahit | part d'un point et gagne toute la salle | la largeur atteinte |

`Durée` est le temps d'un geste entier, de 0,2 s à 5 min. Un geste qui tourne ou qui va et vient recommence ; les autres se font une
fois et s'arrêtent à leur terme. Tirer la pastille pendant un geste déplace tout le geste.

Le chemin est dessiné sur le plan. Pour `Traverse`, on peut tirer son arrivée ; c'est le seul geste qui ait une seconde poignée.

### Les tableaux

Un **tableau** est la photographie des huit sons : place, largeur, réverbération, geste. `Garder` puis une case : le tableau est noté. Un
clic sur une case : tous les sons vont vers ce tableau dans le temps du `Passage` (0 à 60 s). Le niveau n'en fait pas partie
(proposé), car une compositrice règle déjà ses niveaux par les enveloppes de REAPER.

C'est ce qui transforme un outil de placement en outil de forme : la pièce devient une suite de tableaux, avec des sons qui ont
leur vie propre à l'intérieur de chacun.

### Casque et Ouvrir

- **Casque** utilise le module Listener : une réduction stéréo de la salle, captée par deux micros virtuels au centre. Elle permet de
  travailler chez soi. Ce n'est pas du binaural : l'avant et l'arrière s'y distinguent mal. Il faudra le lui dire.
- **Ouvrir** montre, dans l'onglet suivant, le module d'Espaces du son choisi (Space ou Projector). Ce qu'elle a réglé sur la
  Scène s'y retrouve. C'est la porte de sortie vers le reste d'Espaces, sans changer de projet.

### D'une salle à l'autre

Les places sont celles de la salle, et non des numéros de haut-parleurs. Le même projet se joue donc sur quatre haut-parleurs chez
elle, sur huit dans un studio et sur l'acousmonium : on change seulement la disposition en usage (`hppos use`). Pour elle, c'est sans
doute l'argument le plus fort en faveur d'Espaces, par rapport à un panoramique de REAPER.

## Le temps

C'est le vrai sujet, car une compositrice écrit dans le temps. Or aujourd'hui :

- les mouvements d'Espaces tournent librement, à une vitesse donnée : ils ne suivent pas la lecture de REAPER. Deux écoutes du même
  passage peuvent différer, et le rendu final aussi ;
- un mouvement ne sait que recommencer : il ne peut ni se faire une seule fois, ni attendre un son ;
- les 64 curseurs automatisables d'Espaces (`Ctl 1` à `Ctl 64`) ne commandent encore rien.

Trois réponses, de la plus simple à la plus précise :

| Départ | Le geste commence | Se retrouve à l'identique |
|---------------|----------------------------------------|-----------------------------------------|
| Avec le son | quand un son arrive après un silence | oui, si la lecture part avant le son |
| En continu | à l'origine du projet | oui, quel que soit le point de départ |
| À la main | quand on clique la pastille | non : c'est pour chercher |

**Avec le son** est la valeur par défaut proposée. Elle évite d'apprendre l'automation : elle pose un échantillon sur la piste, et
son geste part avec lui. Le déplacer dans REAPER déplace aussi son mouvement. Sa limite : si l'on lance la lecture au milieu d'un
son, le geste commence à cet instant. Un silence est un niveau inférieur à -60 dB pendant 0,3 s (valeurs à essayer).

**En continu**, la position du geste est calculée d'après la position du projet, et non accumulée de bloc en bloc. Les gestes au
hasard (`Erre`, `Saute`) utilisent un hasard calculé de la même façon : même endroit du projet, même errance.

**L'automation de REAPER** vient en plus, pour écrire précisément. Quatre curseurs par son (X, Y, largeur, réverbération) et un pour les
tableaux, soit 33 au total. Quand une piste est en mode Touch ou Write, tirer une pastille pendant la lecture écrit les enveloppes.
On peut alors corriger le geste à la souris dans REAPER, comme un volume.

**La règle qui s'impose au code** : ce qui s'entend doit être calculé dans le fil audio. Un script mSL tourne avec l'affichage, qui
n'avance pas au même rythme que le son pendant un rendu rapide. Le script peut donc régler, mais ne doit pas jouer : les gestes et
les passages entre tableaux appartiennent au moteur d'Espaces.

## Le projet REAPER fourni

La première difficulté d'une débutante ne sera pas Espaces mais les envois multicanaux de REAPER. Un projet modèle les cache :

```
Son 1 ... Son 8    huit pistes stéréo, une couleur chacune
   |  envois déjà faits : canaux 1-2, 3-4 ... 15-16
   v
Scène              la piste d'Espaces
   |
   v
Impression         enregistre le résultat multicanal
```

Elle pose ses sons sur les pistes et lance la lecture. Les couleurs et les noms sont les mêmes sur les pistes et sur le plan ; un
module ne peut pas lire le nom des pistes, donc on renomme un son dans la Scène par un double clic (proposé).

## Ce qui existe, ce qui manque

| Besoin | Ce qui existe | À faire |
|-----------------------|----------------------------------|------------------------------------|
| huit sons placés | projecteurs, sources, mode `Move` | les relier au module |
| gestes | trajectoires, dynamiques, modulateurs | jouer une fois, durée, départ |
| réverbération | Reverb A, un envoi par projecteur | le relier au module |
| le lointain | la loi DBAP affaiblit au-delà de sa portée | un envoi de réverbération qui croît avec la distance |
| casque | Listener A | un bouton |
| salles | 64 dispositions nommées | quelques dispositions usuelles |
| le plan | rien dans les modules utilisateur | un nouvel élément, `plan` |
| automation | 64 curseurs sans effet | 33 curseurs nommés |
| tableaux | préréglages d'un projecteur, sans sa place | l'état des huit sons, le passage |
| annuler | rien dans les modules utilisateur | un historique |

Quatre ajouts principaux sont donc nécessaires dans Espaces, et tous serviront ailleurs :

1. **L'élément `plan`** des modules utilisateur : une vue de dessus, des pastilles que l'on tire, liées à des projecteurs. Tout
   autre module pourra s'en servir.
2. **De nouvelles liaisons** : `bind Space n x`, `y`, `width`, `reach` et `bind Reverb A send n`, à côté de
   `bind Projector n volume`.
3. **Le temps des mouvements** : trois clés du bloc `Space`, par exemple `play Loop|Once`, `duration t` et `start Free|Project|Sound`.
   Les modules Space A à D en profiteront.
4. **Les curseurs nommés**, écrits par `slider_automate`, comme le fait déjà Interstys.

La description du module donnerait à peu près ceci ; les mots nouveaux sont `plan` et les liaisons `Space` :

```
UserModule "Scène"  power On  columns 8
           script "Scene.mSL"  show
    plan   salle    sounds 8
    pad    son      cells "1|2|3|4|5|6|7|8"
    dial   niveau   label "Niveau"
    dial   largeur  label "Largeur"
    dial   envoi    label "Réverb"
    pad    geste    cells "Fixe|Traverse|Balance|..."
    ...
End
```

**Le coût.** Huit projecteurs de deux points sur huit haut-parleurs : une petite charge au regard de ce qu'Espaces calcule déjà. Les
sons silencieux ne coûtent presque rien, les entrées muettes étant ignorées. À mesurer avec l'étape 1.

**Une seule instance.** On pourrait aussi mettre un Espaces sur chaque piste, ce qui supprime les envois. On y perd le plan commun, les
tableaux et la réverbération partagée. Une seule instance est donc proposée.

## Les étapes

| Étape | Contenu | Ce qu'elle peut faire |
|-----------|---------------------------------------------|--------------------------------------|
| 0 | le projet modèle, avec les modules actuels | écouter, répondre aux questions |
| 1 | `plan`, sons, trois réglages, casque, annuler | **placer** |
| 2 | gestes, durée, départ avec le son | **mouvoir** |
| 3 | tableaux, passage | **composer une forme** |
| 4 | automation, gestes en continu | **écrire précisément** |
| 5 | un tutoriel de deux pages, trois sons d'exemple | travailler seule |

Proposition pour la première réunion : les étapes 0 à 2, et **s'arrêter là**. Placer et mouvoir suffisent à une première séance, et
ce qu'elle demandera ensuite vaudra mieux que ce que l'on imagine ici. L'étape 1 est utilisable sans la 2, si le temps manque.

## À demander à la compositrice

1. Sur combien de haut-parleurs travaillera-t-elle, et sur combien la pièce sera-t-elle jouée ? Y a-t-il des haut-parleurs en hauteur ?
2. Travaille-t-elle chez elle au casque, en stéréo, ou dans un studio équipé ?
3. Utilise-t-elle déjà REAPER, et ses enveloppes d'automation ?
4. Ses sons : beaucoup de sons courts, ou quelques longues séquences ? Combien à la fois ?
5. La mise en espace est-elle fixée avec la pièce, ou jouée en concert ? Dans le second cas, les tableaux deviennent prioritaires,
   avec une surface de contrôle.
6. Pense-t-elle l'espace en lieux (« ici, loin, derrière »), en mouvements, ou en masses ? La réponse dira si le plan est la bonne
   porte d'entrée.
7. Peut-elle apporter trois sons et décrire avec ses mots ce qu'ils devraient faire ? C'est l'épreuve la plus utile : la Scène
   doit le permettre en quelques minutes.

## À décider par l'auteur

1. Huit sons, ou quatre ? Quatre rendent l'écran plus clair, huit évitent une limite trop proche.
2. `Avec le son` comme départ par défaut.
3. Le niveau hors des tableaux.
4. Les curseurs nommés : 33 curseurs ajoutés après les 64 `Ctl`, ou les `Ctl` eux-mêmes, avec leurs noms actuels.
5. La langue du module : le français, avec une seconde description en anglais pour la distribution.
