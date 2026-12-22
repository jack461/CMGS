---
title: "CMGS-Internals — chapitre L'API mSL d'Espaces"
lang: fr-FR
---

# L'API mSL d'Espaces : ce qu'il faudrait ajouter (projet)

Relevé du 22 décembre 2026, à la demande de l'auteur : décrire ce qu'un script peut commander dans Espaces, puis ce
qu'il faudrait ajouter pour qu'un script tire le meilleur parti de ses fonctions. Ce qui existe est décrit pour
l'utilisateur dans le chapitre « L'API mSL d'Espaces » du manuel d'Espaces, écrit le même jour ; ce chapitre-ci en
rappelle l'essentiel, note les manques et les incohérences trouvés en l'écrivant, et propose des ajouts. Les opérations
utiles à tous les plugins (chaînes, fichiers, script auxiliaire, transport, communication) sont au chapitre précédent.
Rien n'est réalisé ; les noms sont provisoires.

## Ce qui existe

| Opération                      | Code                                                      | Remarques                                                     |
|----------------------------|----------------------------------------|----------------------------------|
| ``settings`` (``table``, ``D3_config``) | opcode 118 → ``Set_Table`` : ``lay_Settings``, ``jg_Settings``, ``d3_Settings`` (Espaces-Set-Table) ; ``D3_config`` : opcode 138, ``mSL_138`` | écrit tout ; ne lit rien |
| ``call(`target …)``            | ``tg_Take``, ``tg_Publish``, ``tg_BlockHook``, ``tg_Release`` (Espaces.jsfx-inc) | la matrice d'un projecteur conduite par un script ; erreur 0903 |
| ``call(`cpu …)``, ``call(`palette …)``, ``call(`hpcolor …)`` | ``mSL_call_ops`` (Espaces.jsfx-inc)              | lectures et couleurs                                          |
| ``trajectory``                 | opcode 142, ``tro_OpTraj`` (Espaces-Set-Table)            | erreurs 2452 à 2454                                           |
| ``curve``                      | opcode 141, ``crv_OpCurve`` (mSL_Curves)                  | commun avec Interstys                                         |
| ``umod``                       | opcode 144, ``umd_Op`` (mSL_UserModules) ; les crochets de l'hôte ``umd_Host…`` (Espaces.jsfx-inc) | la seule voie de lecture des réglages d'un projecteur |
| paquets d'actions              | ``perform_actionlist``, ``perform_action`` (Espaces-Actions) | l'opération 12 appelle une fonction ``ext`` ; ``action(…)`` est vide (``Simple_Action``) |

``settings`` a deux écritures : un bloc ``data``, ou les mots en arguments (copiés dans ``mSL_stArgs``, 1024 au plus ;
la ponctuation ``` `: ```, ``` `; ```, ``` `> ``` … codée comme dans un bloc ``data``). Les tests Ex-3003, Ex-3004,
Ex-3007, Ex-3008, Ex-3011, Ex-3013 et Ex-3036 se servent de la seconde.

## Les constats

1. **settings écrit, mais ne lit pas.** Un script ne connaît l'état d'Espaces que par un module utilisateur dont un
   élément est lié à un réglage (``umod(`get …)`` sur ``bind Projector n status``…) : il faut un module, même caché,
   pour lire le volume d'un projecteur. La position d'une source spatiale, le niveau d'une réverbération, la place d'un
   point d'écoute, l'état d'une MetaSurface ne se lisent pas du tout.
2. **settings est fait pour décrire, non pour conduire.** Chaque appel analyse ses mots, met ses blocs en attente
   (``spt_Stage``, ``rvt_Stage``…), les applique à l'image suivante et écrit une ligne au journal pour chaque bloc
   (« Space : projector 3 : 1 settings read », sans condition de ``verbose``). Un script qui fait bouger une source par
   ``settings(`Space, 3, `at, x, y, z, `End)`` vingt fois par seconde remplit le journal, et chaque bloc lu remet à
   zéro le glissement en cours (``sp_glOn``).
3. **get(`JSFX …) ne vaut rien dans Espaces.** Espaces inclut mSL_FR_Vars_Access, la table des variables du
   FilePlayer : les noms qu'elle connaît (``#clDirectory``, ``clClDurations``…) n'existent pas dans Espaces, ou n'y
   veulent pas dire la même chose.
4. **Espaces n'a pas de paramètre.** Sa plage (512 à 639, ``parBase_DIF``) est vide (``paramCount = 0``) : ``get(`pval,
   512)`` lit un mot de gmem que personne n'écrit, et ``set(`pval …)`` n'a rien à écrire. Les 64 curseurs génériques
   Ctl 1 à Ctl 64 ne commandent rien (sauf Ctl 61, les tableaux de la Scène), et un script ne peut ni les lire ni les
   écrire.
5. **Pas d'événements.** Un script ne peut pas attendre qu'un morphing s'achève, qu'un projecteur change d'état, qu'une
   cible soit atteinte, qu'un tableau de la Scène soit rappelé, qu'un curseur Ctl bouge, ni que la lecture démarre :
   il doit surveiller en boucle (``wait`` puis ``umod(`get …)``). Seuls les modules utilisateurs ont leurs événements
   (les gestes, ``` `power ```, ``` `channels ```).
6. **action(…) est vide.** Les opérations internes (l'horloge, l'onglet, le chronomètre…) ne passent que par les
   paquets d'actions, donc par l'APCmini.
7. **La forme en arguments de settings a deux trous.** Pas de parenthèses (``` `( ``` commence un bloc ``data``) : un
   préset ``prop n ( … )`` ne s'écrit pas avec des valeurs calculées. Et un nombre de mots variable (une source de N
   points) demande un appel par élément. Un bloc construit par le script (``malloc`` ou ``array``, rempli de mots) passe
   probablement le test de bloc ``data`` de l'opcode 118 (le type, la taille et la marque de fin de tout bloc
   dynamique) : ``settings(b)`` lirait alors une suite de mots calculée, de longueur quelconque ; ce n'est ni testé ni
   documenté.
8. **La Scène ne se pilote pas.** Ses réglages se lisent et s'écrivent par ``bind Sound n …`` et ``umod``, et ses
   tableaux se rappellent (``snaps``) ; mais la place d'un son sur le plan, la plus importante, ne s'écrit ni ne se lit
   depuis un script.
9. **Les configurations et les haut-parleurs ne se lisent pas.** Les gains d'une configuration se lisent seulement par
   une matrice de module utilisateur liée à elle (``umod(`bind …, `config, c)`` puis ``umod(`get …)``) ; les positions
   des haut-parleurs ne se lisent pas, alors qu'un script qui calcule une diffusion à partir de la géométrie (les
   haut-parleurs les plus proches d'un point, un cercle, une couronne) en a besoin. Une configuration calculée doit être
   réécrite en texte (``conf n : 1 > …``) mot à mot.
10. **Les documents.** La forme en arguments de ``settings`` n'est pas décrite dans le manuel général (seulement
    ``settings(data( … ))``) ; la rubrique Layout non plus (seulement dans le kit IA et, depuis ce jour, dans le manuel
    d'Espaces) ; le manuel d'Espaces (« Les mots-clés ») donne 1024 points au plus pour une trajectoire, le code en
    accepte 4096 (``SP_MAXTRJ``, depuis le 25 novembre 2026).

## Projet : lire et régler par get et set

Les primitives ``get`` et ``set`` existent dans tous les plugins et acceptent un mot-clé en premier argument
(``mSL_get`` d'Espaces, Espaces.jsfx-inc). Elles recevraient les mots des settings : un objet, son numéro, un réglage.

```
get(`Projector, 3, `volume)        // -6
set(`Projector, 3, `volume, -12)   // la valeur précédente
get(`Space, 3, `at)                // array(x, y, z)
set(`Space, 3, `at, 0.5, 1, 0)
get(`Reverb, `A, `Decay)
get(`Listener, `B, `yaw)
get(`hppos, 12)                    // array(x, y, z)
```

| Objet                         | Réglages proposés                                                                       | Dans le code                                 |
|--------------------------|----------------------------------------------------|------------------------|
| ``Projector n``               | ``status``, ``mode``, ``volume``, ``morph``, ``blur``, ``delay``, ``config``, ``sgi`` (un bloc banque, groupe, item), ``moving`` (1 pendant un morphing) | ``umd_HostGet`` / ``umd_HostSet`` (déjà écrits pour les modules utilisateurs : ``prv_Get``, ``prv_Value``, ``prv_Request``, ``prv_SetVal``) |
| ``Space n``                   | les clés du bloc Space (``mode``, ``at``, ``mix``, ``speed``, ``anim``, ``size``, ``yaw`` …), et ``pos`` (la position actuelle de la source, en mouvement : lecture seule) | ``spt_s`` et l'état ``st[sp_f…]`` (Espaces-Spatial) |
| ``Reverb X``, ``Listener X``, ``Bass`` | les clés de leurs blocs                                                         | ``rvt_s``, ``lst_s``, ``bst_s`` et leurs moteurs |
| ``MetaSurface n``, ``SoundBrush n`` | ``mix``, ``dyn``, la place du pinceau                                             | Espaces-MetaSurface, Espaces-SoundBrush       |
| ``hppos n``                   | la position, l'activation, ``Sub``, la couleur ; ``hppos`` seul : le nombre de haut-parleurs, ``frame``, ``size`` | ``hp_*``, ``hpl_*`` |
| ``Sound n``                   | les réglages de la Scène (``level``, ``width`` …) et ``at`` : la place du son sur le plan | ``mes_Get``, ``mes_Set`` (Espaces-MiseEnScene) |

Le principe : ``set`` règle sans analyse de texte, sans ligne de journal (sauf à ``verbose`` 3), et sans remettre à zéro
ce que le réglage ne touche pas ; il passe par le même chemin que les gestes de l'utilisateur (les requêtes des
projecteurs ``prv_r…`` entendues dans ``@block``, l'état des projecteurs spatiaux), si bien que l'affichage et la
sauvegarde suivent. ``get`` d'un réglage inconnu rend ``$undef`` ; ``set`` d'une valeur hors de sa plage la ramène dans
la plage (comme un curseur), et une erreur d'objet ou de réglage arrête le processus (codes à réserver). Les noms sont
ceux des settings : un script qui sait écrire un bloc Space sait le lire.

``set(`Space, n, `at, x, y, z [, t])`` : avec t, la source glisse vers ce point en t secondes (le glissement vers
une trajectoire, ``glide``, sert de modèle). C'est la commande d'un mouvement continu calculé par un script, à quelques dizaines de
pas par seconde, sans remplir le journal.

## Projet : les événements d'Espaces

Un script s'abonne à des événements d'Espaces ; une fonction est appelée, dans un processus à elle, comme pour les
modules utilisateurs (``umd_Call`` : l'événement ev, une table de clés et de valeurs).

```
call(`watch, `morph, 3, function (ev) (
  print(sprintf(0, "P%d arrivé", ev[`proj]));
));
```

| Événement                 | Quand                                                                  | ev                                 |
|-------------------|------------------------------------------------|----------------------|
| ``` `morph ```            | un morphing (ou une cible de ``` `target ```) s'achève                 | ``proj``, ``config``               |
| ``` `status ```           | un projecteur change d'état (Active, Mute, Solo, Off)                  | ``proj``, ``val``                  |
| ``` `config ```           | un projecteur charge une configuration (banque, groupe, item)          | ``proj``, ``config``, ``sgi``      |
| ``` `ctl ```              | un curseur Ctl change (l'automation de REAPER, un contrôleur MIDI)     | ``n``, ``val``                     |
| ``` `tableau ```          | un tableau de la Scène est rappelé                                     | ``n``                              |
| ``` `play ```             | la lecture démarre ou s'arrête                                         | ``val`` (``play_state``)           |
| ``` `channels ```         | le nombre de canaux de la piste change                                 | ``val``, ``cell`` (comme ``umod``) |

``call(`watch, e, n, f)`` : n limite à un projecteur ou un curseur (0 : tous) ; f = 0 retire l'abonnement. Les
événements naissent dans ``@block`` (la fin d'un morphing, ``play_state``, les curseurs) : ``@block`` les note dans un
anneau (comme ``live_post`` pour les boîtes de l'écran Live), ``@gfx`` les distribue aux fonctions. Comme pour les
modules utilisateurs, les fonctions ne sont pas sauvées : le script qui s'abonne est relancé avec le projet (le profil,
ou le script d'un module).

## Projet : les curseurs Ctl et les paramètres

Les curseurs Ctl 1 à Ctl 64 sont la seule entrée d'Espaces que REAPER automatise et qu'un contrôleur MIDI apprend
(Learn). Propositions :

- ``get(`Ctl, n)``, ``set(`Ctl, n, v)`` : lire et écrire le curseur n (``set`` le fait par ``sliderchange``, et
  ``slider_automate`` pendant un enregistrement d'automation, comme le fait déjà le rappel d'un tableau pour Ctl 61) ;
- l'événement ``` `ctl ``` ci-dessus ;
- Espaces publie ses curseurs dans sa plage de paramètres (512 à 575 : Ctl 1 à 64) : un script d'un autre plugin les lit
  par ``get(`pval, 512 + n - 1)`` ;
- une liaison sans script, dans les settings : ``Ctl n > Projector p volume -60 0`` (le curseur, de −1 à 1, parcourt la
  plage donnée) ; et ``bind Ctl n`` pour un élément de module utilisateur. C'est le « Learn » d'Espaces, pour les
  enveloppes de REAPER.

## Projet : les configurations et les haut-parleurs par le calcul

- ``config(`get, c)`` : les gains de la configuration c (un bloc, lignes × colonnes, ``array(lignes, colonnes)`` en
  tête ou par ``size``) ; ``config(`set, c, m, lignes, colonnes [, "nom"])`` : une configuration définie par une
  matrice (``cf_NewW``, ``cf_Build``, ``cf_Replace`` : le chemin des diffusions des modules utilisateurs), sans passer
  par le texte ; ``config(`list)`` :
  les numéros définis ; ``config(`name, c)``.
- ``get(`hppos, n)`` (voir plus haut) et ``hppos(`near, x, y, z, k)`` : les k haut-parleurs les plus proches d'un point,
  pour qu'un script calcule une diffusion à partir de la salle.

## Projet : settings

- Documenter la forme en arguments dans le manuel général (« Le langage en détail »), avec ses deux limites, et la
  rubrique Layout dans la partie commune (« Settings »).
- Tester et documenter ``settings(b)`` pour un bloc de mots construit par le script (constat 7) : la forme générale,
  sans limite de nombre de mots, et le moyen d'écrire une source ou une configuration de taille calculée.
- Un préset sans parenthèses : ``prop n Active Manual sgi 1 1 1 ;`` (fini par « ; » ou le mot-clé suivant), pour la
  forme en arguments.
- Les lignes du journal des blocs (« … settings read », « read from settings ») à ``verbose`` 2 et plus : un script se
  rend silencieux par ``ext verbose; verbose = 1;``.
- ``settings(`dump, `Space, 3)`` : le texte des settings d'un objet (ce qu'écrit « Settings -> log »), rendu dans une
  chaîne : un script garde un état dans une variable ou un fichier (voir ``file(`write …)`` au chapitre précédent), et
  le rétablit par ``settings``.

## Projet : actions et Scène

- ``action(n [, x])`` exécute l'opération interne n (``perform_action`` : 1 à 12) ; ``action(`packet, n)`` un paquet
  d'actions ; ``action(`key, k)`` une touche de l'APCmini, comme si elle était pressée.
- La Scène : ``get(`Sound, k, `at)``, ``set(`Sound, k, `at, x, y [, t])`` (la place d'un son, dans les unités du plan),
  ``scene(`add, x, y)``, ``scene(`remove, k)``, ``scene(`snap, k)`` (noter le tableau k), ``scene(`recall, k [, t])``.
  La Scène est faite pour le débutant, qui travaille à la souris ; ces opérations servent les scripts qui la préparent
  (une scène de départ) ou qui la font bouger pendant une pièce.

## Les priorités proposées

1. ``get`` et ``set`` pour ``Projector`` et ``Space`` : ils réutilisent les crochets des modules utilisateurs et l'état
   des projecteurs spatiaux, et donnent aussitôt la lecture d'état et le mouvement continu ; avec eux, les lignes du
   journal des blocs sous ``verbose``.
2. Les événements (``morph``, ``status``, ``config``, ``play``) : la fin des boucles de surveillance.
3. Les curseurs Ctl (``get``, ``set``, l'événement, la publication en paramètres), puis leur liaison dans les settings.
4. ``config`` et ``hppos`` en lecture : les diffusions calculées à partir de la salle.
5. ``settings(b)``, ``prop`` sans parenthèses, ``settings(`dump …)``.
6. La Scène et ``action``.

Chaque étape a ses tests (Ex-30NN), ses codes d'erreur, sa section dans le chapitre « L'API mSL d'Espaces » du manuel,
et sa place dans le kit IA (CMGS-docs/AI-Kit), qui doit rester exact.

## Les questions pour l'auteur

1. ``get`` et ``set`` avec le vocabulaire des settings, ou une opération propre (``esp(…)``, ``proj(…)``) ?
2. Les événements : des fonctions appelées (comme les modules utilisateurs), ou des messages envoyés à un processus
   nommé (``event(`wait)``) ?
3. Les curseurs Ctl : une liaison par les settings (``Ctl n > …``), ou seulement par les scripts et les modules
   utilisateurs ?
4. Un script peut-il déplacer les sons de la Scène, ou la Scène reste-t-elle à la souris seule ?
5. Faut-il retirer de ``get(`JSFX …)`` la table du FilePlayer dans Espaces, ou lui donner une table à elle (et
   lesquelles de ses variables) ?
