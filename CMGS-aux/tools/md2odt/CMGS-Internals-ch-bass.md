# Le gestionnaire de graves d'Espaces (15 décembre 2026)

## Le besoin

Une installation qui joue des formats du commerce (5.1, 7.1.4, Auro…, voir les sources 201 à 243) ou des
haut-parleurs de petite taille a besoin d'un gestionnaire de graves : les graves de chaque haut-parleur vont aux
caissons, et le LFE des formats aussi. Le plugin MCBM-128 le fait, mais se règle à la main, canal par canal. Espaces
connaît maintenant la position de chaque haut-parleur, son activation et ses caissons (`hppos … Sub`) : il peut régler
le gestionnaire tout seul. MCBM-128 reste un plugin autonome.

## Le traitement

Le gestionnaire est le dernier traitement d'Espaces sur les sorties, dans `@sample` : après les réverbérations
(`rvb_Sample`), avant les modules Limiter et VU meter des sorties (`fm_Sample(1, …)`), puis les points d'écoute
(`lsn_Sample`). Les points d'écoute entendent donc la salle telle qu'elle sonne, caissons compris.

| Sortie | Rôle | Traitement |
|---|---|---|
| `hp_Act` 1 (On), sortie utilisée | haut-parleur | passe-haut ; son signal d'avant le filtre, pondéré, s'ajoute à l'accumulateur de chaque caisson |
| `hp_Act` 2 (Sub), 16 au plus | caisson | son signal (le LFE) × gain LFE, passe-bas LFE facultatif ; + passe-bas(accumulateur) × gain Sub × signe |
| `hp_Act` 0 (Off), sans position, au-delà | — | rien |

Les filtres sont linéaires : filtrer la somme pondérée revient à additionner les signaux filtrés. Les graves sont donc
additionnés par caisson avant **un seul** passe-bas par caisson : N + S filtres au lieu de 2 N (MCBM-128 en a deux par
canal).

## Les filtres

Ceux de MCBM-128 (`mkLop`, `mkHip`), en sections du second ordre (forme directe transposée II), la fréquence bornée à
[10, 0,45 · srate] :

| Ordre | Sections | Q | Signe des graves |
|---|---|---|---|
| LR2 | 2 du premier ordre | — | −1 (la somme reste plate) |
| LR4 | 2 Butterworth | 0,7071 | +1 |
| LR8 | 4 | 0,5412, 1,3066, 0,5412, 1,3066 | +1 |

Le passe-bas du LFE est un LR4 (deux sections Butterworth, 24 dB par octave). Les états : 8 mots par sortie pour le
passe-haut, 8 par caisson pour le passe-bas, 4 par caisson pour le LFE ; ils sont remis à zéro quand la structure des
filtres change (marche, ordre, LFE low-pass), pas pour un simple changement de fréquence ou de gain.

## Les lois

Pour chaque haut-parleur i et chaque caisson j, un poids `w_ij` :

- Nearest : 1 vers le caisson le plus proche, 0 ailleurs ;
- Distance (par défaut) : `w_ij ∝ 1 / max(0,05, d_ij)`, normalisé pour que `Σ_j w_ij² = 1` (puissance constante) ;
  les distances sont celles du cube [−1, 1] de `hp_Cube`, pondérées par `hp_Weights` (les vraies proportions de la
  pièce, `hppos size`), comme pour les lois des projecteurs spatiaux ;
- All : `1 / √S` vers chacun des S caissons.

## Les threads

Le modèle des points d'écoute : `@gfx` (`bm_Gfx`, à chaque passage, fenêtre fermée comprise) reconstruit la
configuration quand `HP_Positions`, `hp_Seq`, `actchout`, `srate` ou les réglages changent (`bm_chg`), dans le tampon
que `@block` n'utilise pas (`bm_cfg`, 2 × `BM_W` mots), puis la publie (`bm_pend`) ; `@block` (`bm_Block`) la prend
(`bm_act`) ; `@sample` (`bm_Sample`) filtre. Un tampon : marche, sections, signe, haut-parleurs, caissons, gains, LFE,
les coefficients (8 … 57), les sorties des caissons (`BM_SO`), puis par haut-parleur sa sortie et ses `BM_NS` poids
(`BM_MO`).

## Les réglages et la sauvegarde

`bm_ed` (`BM_S` = 8 mots) : on, freq, order, law, sub, lfe, lfelp. Le bloc de settings `Bass … End` est lu par `bst_Tb`
(Espaces-Set-Table : zone de travail `bst_w`, zone mise en attente `bst_s`, `bst_rdy`), appliqué par `bm_SetApply` dans
`@gfx` ; erreurs 2527 (valeur) et 2528 (mot). Le record `'bas1'` (en-tête de 4 mots, puis `bm_ed`) est le dernier de
`@serialize` : les projets plus anciens s'arrêtent avant lui. Au départ, et après Clear All, le gestionnaire est
arrêté.

## Le module Bass

Un pad d'une ligne (marche, ordre, loi, passe-bas du LFE, Check, Export, le compte, Action), un texte (l'état ; par
caisson, les haut-parleurs dont le poids le plus fort va vers lui), trois curseurs (coupure, gain Sub, gain LFE). Check
écrit au journal les poids de chaque haut-parleur et ce que `hppos` et les sorties laissent de côté. La partie `Bass`
du module Settings exporte le bloc (`bm_XText`) ; l'export du module donne `Bass-esp-bass-date.mSL` (erreur 2529).
Test : Ex-3027 (lecture du bloc, erreurs).

## Les limiteurs

Les modules Limiter d'Espaces sont liés : un gain commun, celui de la crête la plus forte de leurs canaux. Placé avant
eux, le gestionnaire retire les graves des haut-parleurs (moins limités) et donne aux caissons des sommes cohérentes,
aux crêtes bien plus hautes : un Limiter partagé ferait pomper toute la salle avec les graves. D'où le conseil du
manuel : un module Limiter à part pour les caissons. Placé après, les graves déclencheraient la réduction de tout, et
les sommes des caissons ne seraient pas protégées.

## Plus tard

- L'alignement temporel des caissons (un retard par caisson, d'après les distances à un point d'écoute).
- Une coupure par haut-parleur (les petits et les grands haut-parleurs d'un acousmonium).
- Le chevauchement (overlap) et l'équilibre (balance) de MCBM-128 ont été laissés de côté.
