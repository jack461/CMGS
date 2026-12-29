# Touches du clavier dans CMGS

*Fichier produit par `CMGS-aux/tools/keys_table.py` : ne pas le modifier à la main, relancer le script.*

Pour chaque plugin, les touches testées par le code `@gfx`, par niveau dans l'ordre où les niveaux voient la touche pendant une trame. « Modif. » : les modificateurs testés sur la même ligne (vide : non testés, la touche agit avec ou sans modificateur ; « none » : sans modificateur). L'action est le début du code exécuté. Les bibliothèques partagées (mSL_Dbg_Memory…) apparaissent dans chaque plugin qui les inclut.

## Conflits

### GamePlayer

**Commandes masquées au-dessus de certains modules (le module, qui passe avant, utilise la même touche : c'est la règle, mais à éviter pour les commandes importantes)** (20)

- `$` : commandes d'onglet (GamePlayer.jsfx-inc:19102), pas au-dessus de : Processes Manager : $ envoie la commande au script auxiliaire (cases 9, 10)
- `Backspace` : commandes d'onglet (GamePlayer.jsfx-inc:19127), pas au-dessus de : ?, GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), Processes Manager : le drapeau choisi et sa valeur (cases 9, 10)
- `Shift+Down` : largeur des colonnes (GamePlayer.jsfx-inc:27642), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (GamePlayer.jsfx-inc:27611), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (GamePlayer.jsfx-inc:27583), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:799), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (GamePlayer.jsfx-inc:27642), pas au-dessus de : mémoire (débogueur)
- `Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:800), pas au-dessus de : ?
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de Banks : `g`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de Clips selection : `a` `c` `d` `e` `f` `g` `h` `i` `j` `k` `l` `m` `q` `r` `s` `t` `u` `v` `w` `x` `y` `z`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) : `f` `k` `r` `u`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de GUI : l'aperçu de la palette montré ou caché : `v`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de LED interactive : `x`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de Play control : `a` `c` `g` `r` `s`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de Play log : `a` `c` `d` `e` `f` `g` `h` `i` `j` `k` `l` `m` `q` `r` `s` `t` `u` `v` `w` `x` `y` `z`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) : `a` `c` `d` `e` `f` `x` `z`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de Units : `a` `c` `d` `e` `f` `g` `h` `i` `j` `k` `l` `m` `q` `r` `s` `t` `u` `v` `w` `z`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de log système / log utilisateur : `j` `k` `l` `m` `t` `v` `z`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de mémoire (débogueur) : `c` `g` `j` `k` `l` `m` `x`
- pad Studio : jeu au clavier (aussi au survol du pad) (GamePlayer.jsfx-inc), pas au-dessus de paramètres dynamiques : `a` `c` `f` `i` `m` `q` `r` `s` `t` `v` `x` `z`

### FilePlayer

**Commandes masquées au-dessus de certains modules (le module, qui passe avant, utilise la même touche : c'est la règle, mais à éviter pour les commandes importantes)** (14)

- `Shift+Down` : largeur des colonnes (mSL_Panes.jsfx-inc:1078), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (mSL_Panes.jsfx-inc:1047), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (mSL_Panes.jsfx-inc:1019), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:799), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (mSL_Panes.jsfx-inc:1078), pas au-dessus de : mémoire (débogueur)
- `Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:800), pas au-dessus de : ?
- `c` : commandes système (mSL_System_Keys.jsfx-inc:28), pas au-dessus de : Processes Manager : le drapeau choisi et sa valeur (cases 9, 10), mémoire (débogueur)
- `g` : commandes système (mSL_System_Keys.jsfx-inc:24), pas au-dessus de : mémoire (débogueur)
- `k` : commandes système (mSL_System_Keys.jsfx-inc:25), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), log système, mémoire (débogueur)
- `l` : commandes système (mSL_System_Keys.jsfx-inc:29), pas au-dessus de : log système, mémoire (débogueur)
- `m` : commandes système (mSL_System_Keys.jsfx-inc:26), pas au-dessus de : log système, mémoire (débogueur)
- `r` : commandes système (mSL_System_Keys.jsfx-inc:30), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer)
- `s` : commandes système (mSL_System_Keys.jsfx-inc:37), pas au-dessus de : File Player Status
- `t` : commandes système (mSL_System_Keys.jsfx-inc:35), pas au-dessus de : log système

### ScriptMaster

**Commandes masquées au-dessus de certains modules (le module, qui passe avant, utilise la même touche : c'est la règle, mais à éviter pour les commandes importantes)** (13)

- `Shift+Down` : largeur des colonnes (mSL_Panes.jsfx-inc:1078), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (mSL_Panes.jsfx-inc:1047), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (mSL_Panes.jsfx-inc:1019), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:799), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (mSL_Panes.jsfx-inc:1078), pas au-dessus de : mémoire (débogueur)
- `Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:800), pas au-dessus de : ?
- `c` : commandes système (mSL_System_Keys.jsfx-inc:28), pas au-dessus de : Processes Manager : le drapeau choisi et sa valeur (cases 9, 10), mémoire (débogueur)
- `g` : commandes système (mSL_System_Keys.jsfx-inc:24), pas au-dessus de : mémoire (débogueur)
- `k` : commandes système (mSL_System_Keys.jsfx-inc:25), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), log système, mémoire (débogueur)
- `l` : commandes système (mSL_System_Keys.jsfx-inc:29), pas au-dessus de : log système, mémoire (débogueur)
- `m` : commandes système (mSL_System_Keys.jsfx-inc:26), pas au-dessus de : log système, mémoire (débogueur)
- `r` : commandes système (mSL_System_Keys.jsfx-inc:30), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer)
- `t` : commandes système (mSL_System_Keys.jsfx-inc:35), pas au-dessus de : log système

### Espaces

**Commandes masquées au-dessus de certains modules (le module, qui passe avant, utilise la même touche : c'est la règle, mais à éviter pour les commandes importantes)** (17)

- `@` : commandes d'Espaces (Espaces.jsfx-inc:7234), pas au-dessus de : Space A ... D (la vue)
- `Shift+Down` : largeur des colonnes (mSL_Panes.jsfx-inc:1078), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (mSL_Panes.jsfx-inc:1047), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (mSL_Panes.jsfx-inc:1019), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:799), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (mSL_Panes.jsfx-inc:1078), pas au-dessus de : mémoire (débogueur)
- `Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:800), pas au-dessus de : ?
- `c` : commandes système (mSL_System_Keys.jsfx-inc:28), pas au-dessus de : ?, Processes Manager : le drapeau choisi et sa valeur (cases 9, 10), Space A ... D (la vue), mémoire (débogueur)
- `g` : commandes système (mSL_System_Keys.jsfx-inc:24), pas au-dessus de : mémoire (débogueur)
- `k` : commandes système (mSL_System_Keys.jsfx-inc:25), pas au-dessus de : Edit A ... D (éditeurs de points), GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), log système, mémoire (débogueur)
- `l` : commandes système (mSL_System_Keys.jsfx-inc:29), pas au-dessus de : Conf Editor (éditeur de configurations), Edit A ... D (éditeurs de points), Space A ... D (la vue), log système, mémoire (débogueur), écran Live : boîte sous la souris
- `l` : écran Live : commandes (Espaces.jsfx-inc:7199), pas au-dessus de : écran Live : boîte sous la souris
- `m` : commandes système (mSL_System_Keys.jsfx-inc:26), pas au-dessus de : ?, Edit A ... D (éditeurs de points), MetaSurface A ... D, Sound Brush A ... D, Space A ... D (la vue), log système, mémoire (débogueur)
- `o` : commandes système (mSL_System_Keys.jsfx-inc:36), pas au-dessus de : ?, Edit A ... D (éditeurs de points)
- `r` : commandes système (mSL_System_Keys.jsfx-inc:30), pas au-dessus de : ?, GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), MetaSurface A ... D, Sound Brush A ... D
- `s` : commandes système (mSL_System_Keys.jsfx-inc:37), pas au-dessus de : ?, MetaSurface A ... D, Sound Brush A ... D
- `t` : commandes système (mSL_System_Keys.jsfx-inc:35), pas au-dessus de : ?, Conf Editor (éditeur de configurations), log système

### Interstys

**Commandes masquées au-dessus de certains modules (le module, qui passe avant, utilise la même touche : c'est la règle, mais à éviter pour les commandes importantes)** (13)

- `Shift+Down` : largeur des colonnes (Interstys.jsfx-inc:30270), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (Interstys.jsfx-inc:30239), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (Interstys.jsfx-inc:30211), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:799), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (Interstys.jsfx-inc:30270), pas au-dessus de : mémoire (débogueur)
- `Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:800), pas au-dessus de : ?
- `c` : commandes système (mSL_System_Keys.jsfx-inc:28), pas au-dessus de : Processes Manager : le drapeau choisi et sa valeur (cases 9, 10), mémoire (débogueur)
- `g` : commandes système (mSL_System_Keys.jsfx-inc:24), pas au-dessus de : mémoire (débogueur)
- `k` : commandes système (mSL_System_Keys.jsfx-inc:25), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), log système, mémoire (débogueur)
- `l` : commandes système (mSL_System_Keys.jsfx-inc:29), pas au-dessus de : log système, mémoire (débogueur)
- `m` : commandes système (mSL_System_Keys.jsfx-inc:26), pas au-dessus de : log système, mémoire (débogueur)
- `r` : commandes système (mSL_System_Keys.jsfx-inc:30), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer)
- `t` : commandes système (mSL_System_Keys.jsfx-inc:35), pas au-dessus de : log système

## Commandes des plugins : comparaison

Les commandes du plugin (do_Plugin_Keys : Tab, affichages) et les commandes système (do_System_Keys, communes à FilePlayer, ScriptMaster, Espaces et Interstys). Majuscules pour les affichages, minuscules pour les commandes. GamePlayer : ses commandes de concert sont au niveau de l'onglet, et ses raccourcis sont définis par l'utilisateur.

| Touche | FilePlayer | ScriptMaster | Espaces | Interstys |
|---|---|---|---|---|
| `#` |  |  | frz_SaveAsk(slprjcur) |  |
| `@` |  |  | frz_Toggle() : GM_key_take('#') ? frz_SaveAsk(slpr |  |
| `c` | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; |
| `g` | gc_run(2); | gc_run(2); | gc_run(2); | gc_run(2); |
| `k` | mSL_kill_all_thread(); | mSL_kill_all_thread(); | mSL_kill_all_thread(); | mSL_kill_all_thread(); |
| `l` | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) /  | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) /  | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) /  | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) /  |
| `m` | mem_walk(0); mem_show(); | mem_walk(0); mem_show(); | mem_walk(0); mem_show(); | mem_walk(0); mem_show(); |
| `n` | mem_walk(8); mem_show(); | mem_walk(8); mem_show(); | mem_walk(8); mem_show(); | mem_walk(8); mem_show(); |
| `o` | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test =  | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test =  | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test =  | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test =  |
| `r` | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNon | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNon | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNon | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNon |
| `s` | mSL_run_test = 0; | mSL_run_test = 0; | mSL_run_test = 0; | mSL_run_test = 0; |
| `t` | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = |
| `Tab` | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui_jtab_step(uix_jG_menuscr, -1); 1 |
| `U` |  |  |  | gui_show_UI = gui_show_UI ? 0 : 1; |

## GamePlayer

Ordre : Cmd + - + = 0 (taille d'affichage) → module sous la souris (puis ses pads) → panneau → commandes d'onglet (do_Generic_Commands) → raccourcis de l'utilisateur (do_Plugin_Keys) → pad Studio, s'il est affiché (do_StudioPadKeyboard) ; pendant l'apprentissage d'un raccourci, la touche va d'abord à celui-ci.

| Touche | Modif. | Niveau | Module | Action | Source |
|---|---|---|---|---|---|
| `+` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `-` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK - 1); 1 | ui-lib-JJ-GUI.jsfx-inc:128 |
| `0` |  | début de trame | taille d'affichage (GM_Size_Keys) | (ui_jzoom_set(ui_jzoomDef); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:130 |
| `=` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `Backspace` |  | module | ? (jg_Def) | 40 | mSL_GUI.jsfx-inc:441 |
| `Tab` |  | module | ? (jg_Def) | 35 : (k === 11) ? 1 : (k === 12) ? 100 : (k === 13) ? 2 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 1… | mSL_GUI.jsfx-inc:442 |
| `Enter` |  | module | ? (jg_Def) | 2 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:442 |
| `Esc` |  | module | ? (jg_Def) | 1 : (k === 28) ? 10 | mSL_GUI.jsfx-inc:444 |
| `Space` |  | module | ? (jg_Def) | ui_jg_mframeD : (k === 33) ? ui_jg_mradiusD : (k === 34) ? ui_jg_mthickD : (k === 35) ? ui_jg_mcolD | mSL_GUI.jsfx-inc:446 |
| `Enter` |  | module | ? (jg_EnumCur) | jg_Var() : jg_Get(k); ) | mSL_GUI.jsfx-inc:1449 |
| `Enter` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The variation (the cells of the pads)\|%sStd : filled with their color\|%sFaded : their col… | mSL_GUI.jsfx-inc:1464 |
| `Esc` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The tabs bar\|%sAs the style (Classic : shown ; Soft : when the mouse comes near the top)\|… | mSL_GUI.jsfx-inc:1485 |
| `Space` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The frame of the modules\|%sAuto : as the theme and the style (Soft : none)\|%sNone\|%sRect… | mSL_GUI.jsfx-inc:1481 |
| `Enter` |  | module | ? (jg_EnumN) | 4 : (k === 20) ? JG_NFAM : (k === 27) ? 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 … | mSL_GUI.jsfx-inc:1448 |
| `Esc` |  | module | ? (jg_EnumN) | 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1448 |
| `Space` |  | module | ? (jg_EnumN) | 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1448 |
| `Backspace` |  | module | ? (jg_FlName0) | "Futura" : (k === 9) ? "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Tab` |  | module | ? (jg_FlName0) | "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Enter` |  | module | ? (jg_FlName0) | "Baskerville" : (k === 14) ? "Courier New" : "Monaco"; | mSL_GUI.jsfx-inc:211 |
| `Backspace` |  | module | ? (jg_Get) | ui_jpad_fade : (k === 9) ? floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:383 |
| `Tab` |  | module | ? (jg_Get) | floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:383 |
| `Enter` |  | module | ? (jg_Get) | ui_jvariant | mSL_GUI.jsfx-inc:384 |
| `Esc` |  | module | ? (jg_Get) | ui_jg_tabs | mSL_GUI.jsfx-inc:388 |
| `Space` |  | module | ? (jg_Get) | ui_jg_mframe : (k === 33) ? ui_jg_mradius : (k === 34) ? ui_jg_mthick : (k === 35) ? ui_jg_mcol | mSL_GUI.jsfx-inc:390 |
| `Backspace` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|30\|40\|50\|60\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1497 |
| `Tab` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|25\|35\|50\|65\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1498 |
| `Backspace` |  | module | ? (jg_RoleName) | "Information" : (k === 9) ? "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:472 |
| `Tab` |  | module | ? (jg_RoleName) | "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:472 |
| `Enter` |  | module | ? (jg_RoleName) | "Off" | mSL_GUI.jsfx-inc:473 |
| `Space` |  | module | ? (jg_RoleName) | "User 1" : (k === 33) ? "User 2" : (k === 34) ? "User 3" : (k === 35) ? "User 4" : (k === 36) ? "User 5" : (k … | mSL_GUI.jsfx-inc:474 |
| `Backspace` |  | module | ? (jg_RoleSym) | jg_kRInfo | mSL_GUI.jsfx-inc:465 |
| `Tab` |  | module | ? (jg_RoleSym) | jg_kREmpty : (k === 10) ? jg_kRAlert : (k === 11) ? jg_kRMute : (k === 12) ? jg_kRSolo : (k === 13) ? jg_kROff… | mSL_GUI.jsfx-inc:466 |
| `Enter` |  | module | ? (jg_RoleSym) | jg_kROff : -1; | mSL_GUI.jsfx-inc:466 |
| `Backspace` |  | module | ? (jg_Set) | ui_jpad_fade = max(0, min(80, v)) | mSL_GUI.jsfx-inc:404 |
| `Tab` |  | module | ? (jg_Set) | ui_jpad_selmix = max(0, min(80, v)) / 100 | mSL_GUI.jsfx-inc:405 |
| `Enter` |  | module | ? (jg_Set) | ui_jvariant = max(-1, min(3, v)) | mSL_GUI.jsfx-inc:409 |
| `Esc` |  | module | ? (jg_Set) | ui_jg_tabs = max(0, min(2, v)) | mSL_GUI.jsfx-inc:423 |
| `Space` |  | module | ? (jg_Set) | ui_jg_mframe = max(0, min(3, v)) | mSL_GUI.jsfx-inc:428 |
| `Backspace` |  | module | ? (jg_ThemeName) | "Dark Red" : (k === 9) ? "Light Amber" | mSL_GUI.jsfx-inc:533 |
| `Tab` |  | module | ? (jg_ThemeName) | "Light Amber" | mSL_GUI.jsfx-inc:533 |
| `Space` |  | module | ? (ui_jas_mtypes) | "\|<" : "\|"); (cur === k) ? strcat(#ui_jas_m, "!"); strcat(#ui_jas_m, ui_jas_cname(k, #ui_jas_t)); k += 1;) | mSL_ui_Pads.jsfx-inc:1046 |
| `Backspace` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Enter` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Backspace` |  | module | ? (uix_jp_measure) | (k = 10); d = uix_jp_dist(t[8 * k], uix_jp_bgc); (d < uix_jp_mBg) ? (uix_jp_mBg = d; uix_jp_mBgR = k;); k += 1… | ui-lib-JJ-GUI.jsfx-inc:1548 |
| `Backspace` |  | module | ? (uix_jrole_name) | "Information" : (k === 9) ? "Empty" : (k === 10) ? "Alert" | mSL_ui_Pads.jsfx-inc:713 |
| `Tab` |  | module | ? (uix_jrole_name) | "Empty" : (k === 10) ? "Alert" | mSL_ui_Pads.jsfx-inc:713 |
| `Enter` |  | module | ? (uix_jrole_name) | "Off" : "Role"; | mSL_ui_Pads.jsfx-inc:714 |
| `g` |  | module | Banks (doBanksInteract) | GM_key_take('g'); | GamePlayer.jsfx-inc:23438 |
| `g` |  | module | Banks (doBanksInteract) | BnkGrpLock(); | GamePlayer.jsfx-inc:23439 |
| `Ctrl+C` |  | module | Clips selection (show_Clips_Selection) | i = curB; loop(100,  // ^C | GamePlayer.jsfx-inc:22116 |
| `Enter` |  | module | Clips selection (show_Clips_Selection) | GvPlayCl3 = cellAlt;  // Enter : play (not Space : play / stop in REAPER) | GamePlayer.jsfx-inc:22001 |
| `Enter` |  | module | Clips selection (show_Clips_Selection) | GvPlayCl3 = cellAlt;  // Enter : play (not Space : play / stop in REAPER) | GamePlayer.jsfx-inc:22051 |
| `Ctrl+Z` |  | module | Clips selection (show_Clips_Selection) | (gmem[clInfStart+xcell] < -10000) ? ( | GamePlayer.jsfx-inc:22124 |
| `!` |  | module | Clips selection (show_Clips_Selection) | gmem[clClAlias+xcell] = 0;  // remove the alias and clear the entry | GamePlayer.jsfx-inc:22018 |
| `%` |  | module | Clips selection (show_Clips_Selection) | showClNbrs = (showClNbrs - 1 + showStates) % showStates ; | GamePlayer.jsfx-inc:22084 |
| `+` |  | module | Clips selection (show_Clips_Selection) | (gmem[clInfStart+xcell] < -10000) ? (  // validate/unvalidate all entries | GamePlayer.jsfx-inc:22071 |
| `/` |  | module | Clips selection (show_Clips_Selection) | i = curB; loop(100,  // clear all entries | GamePlayer.jsfx-inc:22063 |
| `0..9` |  | module | Clips selection (show_Clips_Selection) | GM_key_take(zzch);  // play clip with partial 1 | GamePlayer.jsfx-inc:22005 |
| `0..9` |  | module | Clips selection (show_Clips_Selection) | GM_key_take(zzch);  // play clip with partial 0 - 9 | GamePlayer.jsfx-inc:22055 |
| `:` |  | module | Clips selection (show_Clips_Selection) | gmem[clInfStart+xcell] = 0;  // clear the entry | GamePlayer.jsfx-inc:22013 |
| `=` |  | module | Clips selection (show_Clips_Selection) | (gmem[clInfStart+xcell] < -10000) ? (  // (un)validate the entry | GamePlayer.jsfx-inc:22024 |
| `A..Z` |  | module | Clips selection (show_Clips_Selection) | GM_key_take(zzch);  // play clip with partial 10 - N | GamePlayer.jsfx-inc:22059 |
| `a..z` |  | module | Clips selection (show_Clips_Selection) | GM_key_take(zzch);  // play clip with partial 10 - N | GamePlayer.jsfx-inc:22009 |
| `0xA0` |  | module | Clips selection (show_Clips_Selection) | GvPlayCl3 = cellAlt;  // alt+' '  => play | GamePlayer.jsfx-inc:22095 |
| `Up` | none | module | Clips selection (show_Clips_Selection) | slBankset = (slBankset + 1) % 10; | GamePlayer.jsfx-inc:21881 |
| `Up` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB + (cellAlt + 100 - 10) % 100; | GamePlayer.jsfx-inc:22040 |
| `Up` |  | module | Clips selection (show_Clips_Selection) | showClNbrs = (showClNbrs + 1) % showStates ; | GamePlayer.jsfx-inc:22087 |
| `Up` |  | module | Clips selection (show_Clips_Selection) | slBankset = (slBankset + 1) % 10; | GamePlayer.jsfx-inc:22108 |
| `Down` | none | module | Clips selection (show_Clips_Selection) | slBankset = (slBankset + 10 - 1) % 10; | GamePlayer.jsfx-inc:21878 |
| `Down` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB + (cellAlt + 10) % 100; | GamePlayer.jsfx-inc:22037 |
| `Down` |  | module | Clips selection (show_Clips_Selection) | showClNbrs = (showClNbrs - 1 + showStates) % showStates ; | GamePlayer.jsfx-inc:22084 |
| `Down` |  | module | Clips selection (show_Clips_Selection) | slBankset = (slBankset + 10 - 1) % 10; | GamePlayer.jsfx-inc:22105 |
| `Home` | none | module | Clips selection (show_Clips_Selection) | slBankset = slGroupNum = 0; | GamePlayer.jsfx-inc:21884 |
| `Home` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB; | GamePlayer.jsfx-inc:22043 |
| `Left` | none | module | Clips selection (show_Clips_Selection) | slGroupNum = (slGroupNum + 10 - 1) % 10; | GamePlayer.jsfx-inc:21875 |
| `Left` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB + (cellAlt + 100 - 1) % 100; | GamePlayer.jsfx-inc:22034 |
| `Left` |  | module | Clips selection (show_Clips_Selection) | slGroupNum = (slGroupNum + 10 - 1) % 10; | GamePlayer.jsfx-inc:22102 |
| `Right` | none | module | Clips selection (show_Clips_Selection) | slGroupNum = (slGroupNum + 1) % 10; | GamePlayer.jsfx-inc:21872 |
| `Right` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB + (cellAlt + 1) % 100; | GamePlayer.jsfx-inc:22031 |
| `Right` |  | module | Clips selection (show_Clips_Selection) | slGroupNum = (slGroupNum + 1) % 10; | GamePlayer.jsfx-inc:22099 |
| `Backspace` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `b` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `f` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(1) : GM_key_take('b') ? jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `k` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `r` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `u` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgUndo() : GM_key_take('r') ? jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `v` |  | module | GUI : l'aperçu de la palette montré ou caché (show_GUI_Pad) | jg_prev = !jg_prev; ui_GFXdoNow \|= 1; | mSL_GUI.jsfx-inc:2160 |
| `Up` | none | module | Generator (show_Generator) | unitbkl[2] = upla = (upla + readerCount - 8) % readerCount; | GamePlayer.jsfx-inc:20616 |
| `Down` | none | module | Generator (show_Generator) | unitbkl[2] = upla = (upla + 8) % readerCount; | GamePlayer.jsfx-inc:20610 |
| `Left` | none | module | Generator (show_Generator) | unitbkl[0] = (unitbkl[0] - 1 + 4) % 4; | GamePlayer.jsfx-inc:20602 |
| `Left` | none | module | Generator (show_Generator) | unitbkl[2] = upla = (upla + readerCount - 1) % readerCount; | GamePlayer.jsfx-inc:20613 |
| `Right` | none | module | Generator (show_Generator) | unitbkl[0] = (unitbkl[0] + 1) % 4; | GamePlayer.jsfx-inc:20599 |
| `Right` | none | module | Generator (show_Generator) | unitbkl[2] = upla = (upla + 1) % readerCount; | GamePlayer.jsfx-inc:20607 |
| `x` |  | module | LED interactive (show_jled) | led[ui_jled_status] = led[ui_jled_status] > 0.5 ? 0 : 1; | mSL_ui_Pads.jsfx-inc:118 |
| `*` |  | module | Play control (show_Play_Control) | // very slow stop all... | GamePlayer.jsfx-inc:26409 |
| `a` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypAnyClip | GamePlayer.jsfx-inc:26406 |
| `b` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypBank | GamePlayer.jsfx-inc:26405 |
| `c` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypClip | GamePlayer.jsfx-inc:26400 |
| `g` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypGroup | GamePlayer.jsfx-inc:26404 |
| `p` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypPartial | GamePlayer.jsfx-inc:26403 |
| `r` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypRange | GamePlayer.jsfx-inc:26402 |
| `s` |  | module | Play control (show_Play_Control) | GvPlayTyp = 0 | GamePlayer.jsfx-inc:26401 |
| `Left` |  | module | Play control (show_Play_Control) | GvPlayTyp = (GvPlayTyp + menuActModeCnt - 1) % menuActModeCnt | GamePlayer.jsfx-inc:26407 |
| `Right` |  | module | Play control (show_Play_Control) | GvPlayTyp = (GvPlayTyp + 1) % menuActModeCnt | GamePlayer.jsfx-inc:26408 |
| `0..9` |  | module | Play log (show_PlayLog) | // goto marker "n" | GamePlayer.jsfx-inc:24617 |
| `:` |  | module | Play log (show_PlayLog) | ivs = (jmc === 0x00) ? 10 : (jmc === 0x04) ? 60 : (jmc === 0x10) ? 300 : (jmc === 0x14) ? 1800 : 0.0001; | GamePlayer.jsfx-inc:24116 |
| `=` |  | module | Play log (show_PlayLog) | ivs = (jmc === 0x00) ? 1 : (jmc === 0x04) ? 0.1 : (jmc === 0x10) ? 0.01 : (jmc === 0x14) ? 0.001 : 0.0001; | GamePlayer.jsfx-inc:24112 |
| `a` |  | module | Play log (show_PlayLog) | parSet(p_GvAutoMd, ! paramValues[p_GvAutoMd]); | GamePlayer.jsfx-inc:24559 |
| `b` |  | module | Play log (show_PlayLog) | // unmask | GamePlayer.jsfx-inc:24135 |
| `c` |  | module | Play log (show_PlayLog) | // copy | GamePlayer.jsfx-inc:24120 |
| `d` |  | module | Play log (show_PlayLog) | // duplicate | GamePlayer.jsfx-inc:24124 |
| `e` |  | module | Play log (show_PlayLog) | playSkipSlnc = ! playSkipSlnc ; | GamePlayer.jsfx-inc:24614 |
| `f` |  | module | Play log (show_PlayLog) | (lppLoop1 === zzent) ? ( lppLoop1 = - 1; ) : | GamePlayer.jsfx-inc:24159 |
| `g` |  | module | Play log (show_PlayLog) | recOptMarkReplay = ! recOptMarkReplay ; | GamePlayer.jsfx-inc:24579 |
| `h` |  | module | Play log (show_PlayLog) | setRModeStop(); | GamePlayer.jsfx-inc:24599 |
| `i` |  | module | Play log (show_PlayLog) | // invert read direction | GamePlayer.jsfx-inc:24582 |
| `j` |  | module | Play log (show_PlayLog) | playJmpLoop = ! playJmpLoop ; | GamePlayer.jsfx-inc:24573 |
| `k` |  | module | Play log (show_PlayLog) | playAndLock ? SchedAddTask(5, 2, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:24565 |
| `l` |  | module | Play log (show_PlayLog) | playRepeatMd = ! playRepeatMd ; | GamePlayer.jsfx-inc:24576 |
| `m` |  | module | Play log (show_PlayLog) | replayUnMute = ! replayUnMute; | GamePlayer.jsfx-inc:24603 |
| `n` |  | module | Play log (show_PlayLog) | // toggle active/inactive... | GamePlayer.jsfx-inc:24141 |
| `o` |  | module | Play log (show_PlayLog) | recOptLockSnds = ! recOptLockSnds; | GamePlayer.jsfx-inc:24606 |
| `p` |  | module | Play log (show_PlayLog) | setPModeSwitch(); | GamePlayer.jsfx-inc:24552 |
| `q` |  | module | Play log (show_PlayLog) | playReeval = 1; | GamePlayer.jsfx-inc:24555 |
| `r` |  | module | Play log (show_PlayLog) | setRModeSwitch(); | GamePlayer.jsfx-inc:24562 |
| `s` |  | module | Play log (show_PlayLog) | playModeStep = ! playModeStep ; | GamePlayer.jsfx-inc:24592 |
| `t` |  | module | Play log (show_PlayLog) | recOptRecReplay = ! recOptRecReplay ; | GamePlayer.jsfx-inc:24596 |
| `u` |  | module | Play log (show_PlayLog) | playAndUnLock = ! playAndUnLock ; | GamePlayer.jsfx-inc:24569 |
| `v` |  | module | Play log (show_PlayLog) | // paste ? | GamePlayer.jsfx-inc:24177 |
| `w` |  | module | Play log (show_PlayLog) | // various play speed | GamePlayer.jsfx-inc:24587 |
| `x` |  | module | Play log (show_PlayLog) | // delete | GamePlayer.jsfx-inc:24151 |
| `y` |  | module | Play log (show_PlayLog) | da[lppEFlgs] &= -1 ~ lppEFlgInact; | GamePlayer.jsfx-inc:24164 |
| `z` |  | module | Play log (show_PlayLog) | parSet(p_GvAutoMd, 0); | GamePlayer.jsfx-inc:24609 |
| `Up` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? 10 : (jmc === 0x04) ? 60 : (jmc === 0x10) ? 300 : (jmc === 0x14) ? 1800 : 0; | GamePlayer.jsfx-inc:24106 |
| `Up` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? 10 : (jmc === 0x04) ? 60 : (jmc === 0x10) ? 300 : (jmc === 0x14) ? 1800 : 0; | GamePlayer.jsfx-inc:24628 |
| `Down` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? -10 : (jmc === 0x04) ? -60 : (jmc === 0x10) ? -300 : (jmc === 0x14) ? -1800 : 0; | GamePlayer.jsfx-inc:24109 |
| `Down` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? -10 : (jmc === 0x04) ? -60 : (jmc === 0x10) ? -300 : (jmc === 0x14) ? -1800 : 0; | GamePlayer.jsfx-inc:24631 |
| `Left` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? -1 : (jmc === 0x04) ? -0.1 : (jmc === 0x10) ? -0.01 : (jmc === 0x14) ? -0.001 : 0; | GamePlayer.jsfx-inc:24100 |
| `Left` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? -1 : (jmc === 0x04) ? -0.1 : (jmc === 0x10) ? -0.01 : (jmc === 0x14) ? -0.001 : 0; | GamePlayer.jsfx-inc:24622 |
| `Right` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? 1 : (jmc === 0x04) ? 0.1 : (jmc === 0x10) ? 0.01 : (jmc === 0x14) ? 0.001 : 0; | GamePlayer.jsfx-inc:24103 |
| `Right` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? 1 : (jmc === 0x04) ? 0.1 : (jmc === 0x10) ? 0.01 : (jmc === 0x14) ? 0.001 : 0; | GamePlayer.jsfx-inc:24625 |
| `$` |  | module | Processes Manager : $ envoie la commande au script auxiliaire (cases 9, 10) (shw_ProcHostKey) | gm_AuxSend(jmc)) | GamePlayer.jsfx-inc:19812 |
| `Backspace` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | (v !== 0\|v) ? (v = 0\|v) : (v = (padSettingC7fmt === 0) ? v >> 4 : 0\|(v / 10));  // backspace | mSL_show_Utilities.jsfx-inc:506 |
| `+` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + 1; | mSL_show_Utilities.jsfx-inc:502 |
| `-` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + u - 1; | mSL_show_Utilities.jsfx-inc:503 |
| `0..9` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - '0'; | mSL_show_Utilities.jsfx-inc:496 |
| `0..9` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 10 + ch - '0'; | mSL_show_Utilities.jsfx-inc:497 |
| `=` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + 1; | mSL_show_Utilities.jsfx-inc:502 |
| `A..F` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - 'A' + 10; | mSL_show_Utilities.jsfx-inc:499 |
| `X` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | padSettingC7fmt = (padSettingC7fmt === 0); | mSL_show_Utilities.jsfx-inc:501 |
| `Z` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = 0; | mSL_show_Utilities.jsfx-inc:500 |
| `_` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + u - 1; | mSL_show_Utilities.jsfx-inc:503 |
| `a..f` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - 'a' + 10; | mSL_show_Utilities.jsfx-inc:498 |
| `x` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | padSettingC7fmt = (padSettingC7fmt === 0); | mSL_show_Utilities.jsfx-inc:501 |
| `z` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = 0; | mSL_show_Utilities.jsfx-inc:500 |
| `Up` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | Settings_F_Sel = (Settings_F_Sel - 1 + FlagsCount) % FlagsCount; | mSL_show_Utilities.jsfx-inc:512 |
| `Down` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | Settings_F_Sel = (Settings_F_Sel + 1) % FlagsCount; | mSL_show_Utilities.jsfx-inc:511 |
| `Left` | none | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = (padSettingC7fmt === 0) ? v << 4 : v * 10; | mSL_show_Utilities.jsfx-inc:504 |
| `Right` | none | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = (padSettingC7fmt === 0) ? v >> 4 : (v / 10); | mSL_show_Utilities.jsfx-inc:505 |
| `+` |  | module | Sensors (show_Sensors) | MIDI_Sens_mode += 1; | GamePlayer.jsfx-inc:20972 |
| `-` |  | module | Sensors (show_Sensors) | MIDI_Sens_mode += MIDI_States_siz - 1; | GamePlayer.jsfx-inc:20975 |
| `0..9` |  | module | Sensors (show_Sensors) | GM_key_take(zzch); | GamePlayer.jsfx-inc:20978 |
| `2` |  | module | Sensors (show_Sensors) | setSensorSize(zzch) | GamePlayer.jsfx-inc:21035 |
| `3` |  | module | Sensors (show_Sensors) | setSensorSize(zzch) | GamePlayer.jsfx-inc:21035 |
| `=` |  | module | Sensors (show_Sensors) | MIDI_Sens_mode += MIDI_States_siz - 1; | GamePlayer.jsfx-inc:20975 |
| `_` |  | module | Sensors (show_Sensors) | MIDI_Sens_mode += 1; | GamePlayer.jsfx-inc:20972 |
| `!` |  | module | Units (show_Units) | SchedAddTask(5, 9, -1, -1, 2.5, 0, 0); | GamePlayer.jsfx-inc:22809 |
| `E` |  | module | Units (show_Units) | gmem[Un+RCB_State_Changed] \|= i_M_Rst; | GamePlayer.jsfx-inc:22784 |
| `E` |  | module | Units (show_Units) | gmem[Un+RCB_Cl_Flgs] = 1;  // also Lock entry (the key is already taken) | GamePlayer.jsfx-inc:22787 |
| `a` |  | module | Units (show_Units) | BplayerA[2] = rd; | GamePlayer.jsfx-inc:22768 |
| `b` |  | module | Units (show_Units) | BplayerB[2] = rd; | GamePlayer.jsfx-inc:22772 |
| `c` |  | module | Units (show_Units) | BplayerC[2] = rd; | GamePlayer.jsfx-inc:22776 |
| `d` |  | module | Units (show_Units) | BplayerD[2] = rd; | GamePlayer.jsfx-inc:22780 |
| `e` |  | module | Units (show_Units) | gmem[Un+RCB_State_Changed] \|= i_M_Rst; | GamePlayer.jsfx-inc:22784 |
| `f` |  | module | Units (show_Units) | SchedAddTask(5, 8, -1, -1, 1, 0, 0); | GamePlayer.jsfx-inc:22793 |
| `g` |  | module | Units (show_Units) | parSet(p_GvAutoMd, ! paramValues[p_GvAutoMd]); | GamePlayer.jsfx-inc:22765 |
| `h` |  | module | Units (show_Units) | SchedAddTask(5, 8, -1, -1, 0.20, 0, 0); | GamePlayer.jsfx-inc:22796 |
| `i` |  | module | Units (show_Units) | SchedAddTask(5, 9, -1, -1, 3.5, 0, 0); | GamePlayer.jsfx-inc:22812 |
| `j` |  | module | Units (show_Units) | Kbtp = cmdClMdBase + GvPlayTypGrLoop; | GamePlayer.jsfx-inc:22834 |
| `k` |  | module | Units (show_Units) | SchedAddTask(5, 7, rd, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22799 |
| `l` |  | module | Units (show_Units) | SchedAddTask(5, 1\|ActFlg1, 1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22762 |
| `m` |  | module | Units (show_Units) | SchedAddTask(5, 6, rd, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22744 |
| `n` |  | module | Units (show_Units) | lmode = ! lmode ; | GamePlayer.jsfx-inc:22815 |
| `o` |  | module | Units (show_Units) | SchedAddTask(5, 9, -1, -1, 5, 0, 0); | GamePlayer.jsfx-inc:22821 |
| `p` |  | module | Units (show_Units) | SchedAddTask(5, 9, -1, -1, 8, 0, 0); | GamePlayer.jsfx-inc:22824 |
| `q` |  | module | Units (show_Units) | qmode = ! qmode ; | GamePlayer.jsfx-inc:22818 |
| `r` |  | module | Units (show_Units) | SchedAddTask(5, 2, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22827 |
| `s` |  | module | Units (show_Units) | SchedAddTask(5, 5\|ActFlg1, rd, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22748 |
| `t` |  | module | Units (show_Units) | SchedAddTask(5, 3, rd, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22802 |
| `u` |  | module | Units (show_Units) | SchedAddTask(5, 1, 1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22759 |
| `v` |  | module | Units (show_Units) | gDispPlay = rd; | GamePlayer.jsfx-inc:22806 |
| `w` |  | module | Units (show_Units) | SchedAddTask(5, 2, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22831 |
| `z` |  | module | Units (show_Units) | SchedAddTask(5, 1\|ActFlg1, 3, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22756 |
| `Ctrl+C` |  | module | log système / log utilisateur (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | GamePlayer.jsfx-inc:21174 |
| `Enter` |  | module | log système / log utilisateur (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | GamePlayer.jsfx-inc:21154 |
| `1` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 1; | GamePlayer.jsfx-inc:21166 |
| `2` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 2; | GamePlayer.jsfx-inc:21167 |
| `3` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 3; | GamePlayer.jsfx-inc:21168 |
| `4` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 4; | GamePlayer.jsfx-inc:21169 |
| `5` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 5; | GamePlayer.jsfx-inc:21170 |
| `6` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 6; | GamePlayer.jsfx-inc:21171 |
| `7` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 7; | GamePlayer.jsfx-inc:21172 |
| `8` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 8; | GamePlayer.jsfx-inc:21173 |
| `P` |  | module | log système / log utilisateur (show_SysLog) | sysout(SysLogBox, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | GamePlayer.jsfx-inc:21176 |
| `j` |  | module | log système / log utilisateur (show_SysLog) | box[7] = (box[7]+1) % box[2]; | GamePlayer.jsfx-inc:21159 |
| `k` |  | module | log système / log utilisateur (show_SysLog) | box[7] = max(0, box[7]-1); | GamePlayer.jsfx-inc:21158 |
| `l` |  | module | log système / log utilisateur (show_SysLog) | box[6] = max(0, box[6]-1); | GamePlayer.jsfx-inc:21156 |
| `m` |  | module | log système / log utilisateur (show_SysLog) | box[6] = min(20, box[6]+1); | GamePlayer.jsfx-inc:21155 |
| `p` |  | module | log système / log utilisateur (show_SysLog) | sysout(SysLogBox); | GamePlayer.jsfx-inc:21175 |
| `t` |  | module | log système / log utilisateur (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | GamePlayer.jsfx-inc:21160 |
| `v` |  | module | log système / log utilisateur (show_SysLog) | ShowConfig(); | GamePlayer.jsfx-inc:21161 |
| `z` |  | module | log système / log utilisateur (show_SysLog) | box[7] = 0; | GamePlayer.jsfx-inc:21157 |
| `Up` |  | module | log système / log utilisateur (show_SysLog) | box[7] = max(0, box[7]-10); | GamePlayer.jsfx-inc:21162 |
| `Down` |  | module | log système / log utilisateur (show_SysLog) | box[7] = (box[7]+10) % box[2]; | GamePlayer.jsfx-inc:21163 |
| `Left` | none | module | log système / log utilisateur (show_SysLog) | box[7] = 0; | GamePlayer.jsfx-inc:21164 |
| `Right` | none | module | log système / log utilisateur (show_SysLog) | box[7] = (box[7]+100) % box[2]; | GamePlayer.jsfx-inc:21165 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1692 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1691 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1690 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1688 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1689 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1688 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:251 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:302 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:247 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:298 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[7] + knb * u_ms_y; | mSL_Dbg_Memory.jsfx-inc:257 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[16]; | mSL_Dbg_Memory.jsfx-inc:308 |
| `g` |  | module | mémoire (débogueur) (show_Memory) | membox[16] = memoryBoxAdd; | mSL_Dbg_Memory.jsfx-inc:311 |
| `j` |  | module | mémoire (débogueur) (show_Memory) | act = 3; | mSL_Dbg_Memory.jsfx-inc:266 |
| `k` |  | module | mémoire (débogueur) (show_Memory) | act = 4; | mSL_Dbg_Memory.jsfx-inc:269 |
| `l` |  | module | mémoire (débogueur) (show_Memory) | act = 2; | mSL_Dbg_Memory.jsfx-inc:263 |
| `m` |  | module | mémoire (débogueur) (show_Memory) | act = 1; | mSL_Dbg_Memory.jsfx-inc:260 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 4; | mSL_Dbg_Memory.jsfx-inc:254 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 8; | mSL_Dbg_Memory.jsfx-inc:305 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:223 |
| `Up` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 256; | mSL_Dbg_Memory.jsfx-inc:241 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:286 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:226 |
| `Down` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 256; | mSL_Dbg_Memory.jsfx-inc:244 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:289 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:229 |
| `Left` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 32; | mSL_Dbg_Memory.jsfx-inc:235 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:292 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:232 |
| `Right` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 32; | mSL_Dbg_Memory.jsfx-inc:238 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:295 |
| `+` |  | module | pad Studio (show_Studio_Play_Pad) | padStGFact += max(0.1, padStGFact * 0.1); | GamePlayer.jsfx-inc:26172 |
| `-` |  | module | pad Studio (show_Studio_Play_Pad) | padStGFact = max(0, padStGFact - padStGFact * 0.1); | GamePlayer.jsfx-inc:26175 |
| `=` |  | module | pad Studio (show_Studio_Play_Pad) | padStGFact = 2; | GamePlayer.jsfx-inc:26178 |
| `+` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell + 1)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:25004 |
| `+` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = (currCpMode + 1) % 3; | GamePlayer.jsfx-inc:25064 |
| `-` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell - 1 + padDynPrstSizT)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:25007 |
| `:` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell - 1 + padDynPrstSizT)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:25007 |
| `=` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell + 1)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:25004 |
| `=` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = (currCpMode + 1) % 3; | GamePlayer.jsfx-inc:25064 |
| `A` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 2, 0) | GamePlayer.jsfx-inc:24834 |
| `E` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 10, 0) | GamePlayer.jsfx-inc:24836 |
| `I` |  | module | paramètres dynamiques (show_Dyn_pars) | interType = 1; | GamePlayer.jsfx-inc:24840 |
| `R` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 25, 0) | GamePlayer.jsfx-inc:24837 |
| `T` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 50, 0) | GamePlayer.jsfx-inc:24838 |
| `X` |  | module | paramètres dynamiques (show_Dyn_pars) | interType = 2; | GamePlayer.jsfx-inc:24847 |
| `Y` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 75, 0) | GamePlayer.jsfx-inc:24839 |
| `Z` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 5, 0) | GamePlayer.jsfx-inc:24835 |
| `_` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell - 1 + padDynPrstSizT)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:25007 |
| `a` |  | module | paramètres dynamiques (show_Dyn_pars) | (currVal && (currDPars < 0)) ? (  // abend edit | GamePlayer.jsfx-inc:25046 |
| `a` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = 0; | GamePlayer.jsfx-inc:25055 |
| `c` |  | module | paramètres dynamiques (show_Dyn_pars) | // copy current currpad | GamePlayer.jsfx-inc:24979 |
| `c` |  | module | paramètres dynamiques (show_Dyn_pars) | // copy if valid | GamePlayer.jsfx-inc:25015 |
| `c` |  | module | paramètres dynamiques (show_Dyn_pars) | // copy to "65" | GamePlayer.jsfx-inc:25370 |
| `f` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_set_par(currpad, p_Dyn_Flgs1, mSL_Dyn_Flg1_def); | GamePlayer.jsfx-inc:25072 |
| `f` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_set_par(currpad, p_Dyn_Flgs2, mSL_Dyn_Flg2_def); | GamePlayer.jsfx-inc:25080 |
| `f` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_And_Mask = mSL_Dyn_Mask_def; | GamePlayer.jsfx-inc:25088 |
| `f` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_Or_Mask = mSL_Dyn_Mask_def; | GamePlayer.jsfx-inc:25096 |
| `i` |  | module | paramètres dynamiques (show_Dyn_pars) | (currVal && (currDPars < 0)) ? (  // install in clip and save right now | GamePlayer.jsfx-inc:25037 |
| `m` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = 2; | GamePlayer.jsfx-inc:25061 |
| `p` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  65; | GamePlayer.jsfx-inc:24992 |
| `p` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = 1; | GamePlayer.jsfx-inc:25058 |
| `q` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  66; | GamePlayer.jsfx-inc:24995 |
| `r` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  67; | GamePlayer.jsfx-inc:24998 |
| `s` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  68; | GamePlayer.jsfx-inc:25001 |
| `s` |  | module | paramètres dynamiques (show_Dyn_pars) | (currVal && (currDPars < 0)) ? (  // save right now | GamePlayer.jsfx-inc:25029 |
| `t` |  | module | paramètres dynamiques (show_Dyn_pars) | // alternate "show mode" | GamePlayer.jsfx-inc:25109 |
| `v` |  | module | paramètres dynamiques (show_Dyn_pars) | // paste to currpad | GamePlayer.jsfx-inc:24984 |
| `v` |  | module | paramètres dynamiques (show_Dyn_pars) | // paste to clip if valid | GamePlayer.jsfx-inc:25022 |
| `v` |  | module | paramètres dynamiques (show_Dyn_pars) | // paste "65" | GamePlayer.jsfx-inc:25378 |
| `x` |  | module | paramètres dynamiques (show_Dyn_pars) | // alternate "show mode" | GamePlayer.jsfx-inc:25101 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  0; | GamePlayer.jsfx-inc:24989 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_set_par(currpad, p_Dyn_Flgs1, 0); | GamePlayer.jsfx-inc:25069 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_set_par(currpad, p_Dyn_Flgs2, 0); | GamePlayer.jsfx-inc:25077 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_And_Mask = 0; | GamePlayer.jsfx-inc:25085 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_Or_Mask = 0; | GamePlayer.jsfx-inc:25093 |
| `Left` |  | module | paramètres dynamiques (show_Dyn_pars) | iKPar = (iKPar + paramDynCnt - 1) % paramDynCnt; | GamePlayer.jsfx-inc:25283 |
| `Right` |  | module | paramètres dynamiques (show_Dyn_pars) | iKPar = (iKPar + 1) % paramDynCnt; | GamePlayer.jsfx-inc:25284 |
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | GamePlayer.jsfx-inc:27642 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | GamePlayer.jsfx-inc:27642 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | GamePlayer.jsfx-inc:27611 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | GamePlayer.jsfx-inc:27583 |
| `Backspace` |  | onglet | commandes d'onglet (do_Generic_Commands) | flagStopOne += 1; | GamePlayer.jsfx-inc:19127 |
| `"` |  | onglet | commandes d'onglet (do_Generic_Commands) | parSet(p_GvAutoMd, 0); | GamePlayer.jsfx-inc:19122 |
| `#` |  | onglet | commandes d'onglet (do_Generic_Commands) | ui_GFXdoNow \|= 1; ui_GFXReason = 38; | GamePlayer.jsfx-inc:19088 |
| `$` |  | onglet | commandes d'onglet (do_Generic_Commands) | setRModeRec(); | GamePlayer.jsfx-inc:19102 |
| `&` |  | onglet | commandes d'onglet (do_Generic_Commands) | setPlayMark(-1, psKPlaying, recOptMarkReplay ? psKReplaying : 0, 0); | GamePlayer.jsfx-inc:19098 |
| `'` |  | onglet | commandes d'onglet (do_Generic_Commands) | setRModeSwitch(); | GamePlayer.jsfx-inc:19109 |
| `;` |  | onglet | commandes d'onglet (do_Generic_Commands) | DynParamsReset(); | GamePlayer.jsfx-inc:19106 |
| `<` |  | onglet | commandes d'onglet (do_Generic_Commands) | switchAuto(); ui_GFXdoNow \|= 1; ui_GFXReason = 38; | GamePlayer.jsfx-inc:19081 |
| `>` |  | onglet | commandes d'onglet (do_Generic_Commands) | ui_GFXdoNow \|= 1; parSet(p_GvAutoMd, 0); | GamePlayer.jsfx-inc:19084 |
| `@` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 11\|ActFlg1, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:19092 |
| `\|` |  | onglet | commandes d'onglet (do_Generic_Commands) | // '\|' : switch to previous tabulation | GamePlayer.jsfx-inc:19143 |
| `}` |  | onglet | commandes d'onglet (do_Generic_Commands) | // switch tabulations | GamePlayer.jsfx-inc:19151 |
| `~` |  | onglet | commandes d'onglet (do_Generic_Commands) | // '~' : switch to next tabulation | GamePlayer.jsfx-inc:19147 |
| `Del` |  | onglet | commandes d'onglet (do_Generic_Commands) | studPrefDispPanes = 1 + (studPrefDispPanes % 4) ; | GamePlayer.jsfx-inc:19130 |
| `0x80` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 1\|ActFlg1, 1, -1, -1, 0, 0);  // ù '☒' ou F17 | GamePlayer.jsfx-inc:19078 |
| `0x90` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 1\|ActFlg1, 1, -1, -1, 0, 0);  // ù '☒' ou F17 | GamePlayer.jsfx-inc:19078 |
| `à` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 11\|ActFlg1, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:19092 |
| `0xF9` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 1\|ActFlg1, 1, -1, -1, 0, 0);  // ù '☒' ou F17 | GamePlayer.jsfx-inc:19078 |
| `0x42A` |  | onglet | commandes d'onglet (do_Generic_Commands) | // '~' : switch to next tabulation | GamePlayer.jsfx-inc:19147 |
| `Del` |  | onglet | commandes d'onglet (do_Generic_Commands) | // clearCmd(); | GamePlayer.jsfx-inc:19073 |
| `End` |  | onglet | commandes d'onglet (do_Generic_Commands) | Kbtp = cmdClMdBase + GvPlayTypGrLoop; | GamePlayer.jsfx-inc:19119 |
| `F10` |  | onglet | commandes d'onglet (do_Generic_Commands) | // switch tabulations | GamePlayer.jsfx-inc:19151 |
| `F11` |  | onglet | commandes d'onglet (do_Generic_Commands) | uix_switch += 1; | GamePlayer.jsfx-inc:19135 |
| `F12` |  | onglet | commandes d'onglet (do_Generic_Commands) | studPrefDispPanes = 1 + (studPrefDispPanes % 4) ; | GamePlayer.jsfx-inc:19130 |
| `Tab` | Shift | plugin | onglet suivant / précédent (GM_Tab_Keys) | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui-lib-JJ-GUI.jsfx-inc:799 |
| `Tab` |  | plugin | onglet suivant / précédent (GM_Tab_Keys) | (ui_jtab_step(uix_jG_menuscr, 1); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:800 |
| `a` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 0 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26006 |
| `c` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispClip; | GamePlayer.jsfx-inc:26027 |
| `d` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 10 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26016 |
| `e` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 2 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26008 |
| `f` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 11 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26017 |
| `g` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 12 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26018 |
| `h` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 13 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26019 |
| `i` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 7 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26013 |
| `j` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 14 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26020 |
| `k` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 15 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26021 |
| `l` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispRng; | GamePlayer.jsfx-inc:26025 |
| `m` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispErr; | GamePlayer.jsfx-inc:26026 |
| `q` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 8 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26014 |
| `r` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 3 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26009 |
| `s` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 9 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26015 |
| `t` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 4 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26010 |
| `u` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 6 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26012 |
| `v` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispGrp; | GamePlayer.jsfx-inc:26023 |
| `w` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispPar; | GamePlayer.jsfx-inc:26022 |
| `x` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispGBk; | GamePlayer.jsfx-inc:26024 |
| `y` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 5 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26011 |
| `z` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 1 \| FLdoForcePlay; | GamePlayer.jsfx-inc:26007 |

## FilePlayer

Ordre : Cmd + - + = 0 (taille d'affichage) → module sous la souris → panneau → commandes du plugin (do_Plugin_Keys) → commandes système (do_System_Keys).

| Touche | Modif. | Niveau | Module | Action | Source |
|---|---|---|---|---|---|
| `+` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `-` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK - 1); 1 | ui-lib-JJ-GUI.jsfx-inc:128 |
| `0` |  | début de trame | taille d'affichage (GM_Size_Keys) | (ui_jzoom_set(ui_jzoomDef); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:130 |
| `=` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `Backspace` |  | module | ? (jg_Def) | 40 | mSL_GUI.jsfx-inc:441 |
| `Tab` |  | module | ? (jg_Def) | 35 : (k === 11) ? 1 : (k === 12) ? 100 : (k === 13) ? 2 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 1… | mSL_GUI.jsfx-inc:442 |
| `Enter` |  | module | ? (jg_Def) | 2 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:442 |
| `Esc` |  | module | ? (jg_Def) | 1 : (k === 28) ? 10 | mSL_GUI.jsfx-inc:444 |
| `Space` |  | module | ? (jg_Def) | ui_jg_mframeD : (k === 33) ? ui_jg_mradiusD : (k === 34) ? ui_jg_mthickD : (k === 35) ? ui_jg_mcolD | mSL_GUI.jsfx-inc:446 |
| `Enter` |  | module | ? (jg_EnumCur) | jg_Var() : jg_Get(k); ) | mSL_GUI.jsfx-inc:1449 |
| `Enter` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The variation (the cells of the pads)\|%sStd : filled with their color\|%sFaded : their col… | mSL_GUI.jsfx-inc:1464 |
| `Esc` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The tabs bar\|%sAs the style (Classic : shown ; Soft : when the mouse comes near the top)\|… | mSL_GUI.jsfx-inc:1485 |
| `Space` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The frame of the modules\|%sAuto : as the theme and the style (Soft : none)\|%sNone\|%sRect… | mSL_GUI.jsfx-inc:1481 |
| `Enter` |  | module | ? (jg_EnumN) | 4 : (k === 20) ? JG_NFAM : (k === 27) ? 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 … | mSL_GUI.jsfx-inc:1448 |
| `Esc` |  | module | ? (jg_EnumN) | 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1448 |
| `Space` |  | module | ? (jg_EnumN) | 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1448 |
| `Backspace` |  | module | ? (jg_FlName0) | "Futura" : (k === 9) ? "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Tab` |  | module | ? (jg_FlName0) | "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Enter` |  | module | ? (jg_FlName0) | "Baskerville" : (k === 14) ? "Courier New" : "Monaco"; | mSL_GUI.jsfx-inc:211 |
| `Backspace` |  | module | ? (jg_Get) | ui_jpad_fade : (k === 9) ? floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:383 |
| `Tab` |  | module | ? (jg_Get) | floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:383 |
| `Enter` |  | module | ? (jg_Get) | ui_jvariant | mSL_GUI.jsfx-inc:384 |
| `Esc` |  | module | ? (jg_Get) | ui_jg_tabs | mSL_GUI.jsfx-inc:388 |
| `Space` |  | module | ? (jg_Get) | ui_jg_mframe : (k === 33) ? ui_jg_mradius : (k === 34) ? ui_jg_mthick : (k === 35) ? ui_jg_mcol | mSL_GUI.jsfx-inc:390 |
| `Backspace` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|30\|40\|50\|60\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1497 |
| `Tab` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|25\|35\|50\|65\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1498 |
| `Backspace` |  | module | ? (jg_RoleName) | "Information" : (k === 9) ? "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:472 |
| `Tab` |  | module | ? (jg_RoleName) | "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:472 |
| `Enter` |  | module | ? (jg_RoleName) | "Off" | mSL_GUI.jsfx-inc:473 |
| `Space` |  | module | ? (jg_RoleName) | "User 1" : (k === 33) ? "User 2" : (k === 34) ? "User 3" : (k === 35) ? "User 4" : (k === 36) ? "User 5" : (k … | mSL_GUI.jsfx-inc:474 |
| `Backspace` |  | module | ? (jg_RoleSym) | jg_kRInfo | mSL_GUI.jsfx-inc:465 |
| `Tab` |  | module | ? (jg_RoleSym) | jg_kREmpty : (k === 10) ? jg_kRAlert : (k === 11) ? jg_kRMute : (k === 12) ? jg_kRSolo : (k === 13) ? jg_kROff… | mSL_GUI.jsfx-inc:466 |
| `Enter` |  | module | ? (jg_RoleSym) | jg_kROff : -1; | mSL_GUI.jsfx-inc:466 |
| `Backspace` |  | module | ? (jg_Set) | ui_jpad_fade = max(0, min(80, v)) | mSL_GUI.jsfx-inc:404 |
| `Tab` |  | module | ? (jg_Set) | ui_jpad_selmix = max(0, min(80, v)) / 100 | mSL_GUI.jsfx-inc:405 |
| `Enter` |  | module | ? (jg_Set) | ui_jvariant = max(-1, min(3, v)) | mSL_GUI.jsfx-inc:409 |
| `Esc` |  | module | ? (jg_Set) | ui_jg_tabs = max(0, min(2, v)) | mSL_GUI.jsfx-inc:423 |
| `Space` |  | module | ? (jg_Set) | ui_jg_mframe = max(0, min(3, v)) | mSL_GUI.jsfx-inc:428 |
| `Backspace` |  | module | ? (jg_ThemeName) | "Dark Red" : (k === 9) ? "Light Amber" | mSL_GUI.jsfx-inc:533 |
| `Tab` |  | module | ? (jg_ThemeName) | "Light Amber" | mSL_GUI.jsfx-inc:533 |
| `Backspace` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Enter` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Backspace` |  | module | ? (uix_jp_measure) | (k = 10); d = uix_jp_dist(t[8 * k], uix_jp_bgc); (d < uix_jp_mBg) ? (uix_jp_mBg = d; uix_jp_mBgR = k;); k += 1… | ui-lib-JJ-GUI.jsfx-inc:1548 |
| `+` |  | module | File Player Status (do_local_Control) | gfx_col_width = min(560, gfx_col_width + 10) ; | FilePlayer.jsfx-inc:7457 |
| `-` |  | module | File Player Status (do_local_Control) | gfx_col_width = max(260, gfx_col_width - 10) ; | FilePlayer.jsfx-inc:7458 |
| `=` |  | module | File Player Status (do_local_Control) | gfx_col_width = gfx_col_def_width ; | FilePlayer.jsfx-inc:7459 |
| `A` |  | module | File Player Status (do_local_Control) | info_config(0, 4, 5, 6, 7, 8, 1, 2, 3, 9, 10, 11); | FilePlayer.jsfx-inc:7455 |
| `Z` |  | module | File Player Status (do_local_Control) | info_config(0, 1, 2, 3); | FilePlayer.jsfx-inc:7456 |
| `a` |  | module | File Player Status (do_local_Control) | nbligMax = min(glIsizCnt, nbligMax+1) ; | FilePlayer.jsfx-inc:7460 |
| `s` |  | module | File Player Status (do_local_Control) | nbligMax = max(1, nbligMax-1); memset(glIsizTab, 0, glIsizCnt); | FilePlayer.jsfx-inc:7461 |
| `Backspace` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `b` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `f` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(1) : GM_key_take('b') ? jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `k` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `r` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `u` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgUndo() : GM_key_take('r') ? jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `v` |  | module | GUI : l'aperçu de la palette montré ou caché (show_GUI_Pad) | jg_prev = !jg_prev; ui_GFXdoNow \|= 1; | mSL_GUI.jsfx-inc:2160 |
| `Backspace` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | (v !== 0\|v) ? (v = 0\|v) : (v = (padSettingC7fmt === 0) ? v >> 4 : 0\|(v / 10));  // backspace | mSL_show_Utilities.jsfx-inc:506 |
| `+` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + 1; | mSL_show_Utilities.jsfx-inc:502 |
| `-` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + u - 1; | mSL_show_Utilities.jsfx-inc:503 |
| `0..9` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - '0'; | mSL_show_Utilities.jsfx-inc:496 |
| `0..9` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 10 + ch - '0'; | mSL_show_Utilities.jsfx-inc:497 |
| `=` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + 1; | mSL_show_Utilities.jsfx-inc:502 |
| `A..F` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - 'A' + 10; | mSL_show_Utilities.jsfx-inc:499 |
| `X` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | padSettingC7fmt = (padSettingC7fmt === 0); | mSL_show_Utilities.jsfx-inc:501 |
| `Z` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = 0; | mSL_show_Utilities.jsfx-inc:500 |
| `_` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + u - 1; | mSL_show_Utilities.jsfx-inc:503 |
| `a..f` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - 'a' + 10; | mSL_show_Utilities.jsfx-inc:498 |
| `x` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | padSettingC7fmt = (padSettingC7fmt === 0); | mSL_show_Utilities.jsfx-inc:501 |
| `z` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = 0; | mSL_show_Utilities.jsfx-inc:500 |
| `Up` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | Settings_F_Sel = (Settings_F_Sel - 1 + FlagsCount) % FlagsCount; | mSL_show_Utilities.jsfx-inc:512 |
| `Down` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | Settings_F_Sel = (Settings_F_Sel + 1) % FlagsCount; | mSL_show_Utilities.jsfx-inc:511 |
| `Left` | none | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = (padSettingC7fmt === 0) ? v << 4 : v * 10; | mSL_show_Utilities.jsfx-inc:504 |
| `Right` | none | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = (padSettingC7fmt === 0) ? v >> 4 : (v / 10); | mSL_show_Utilities.jsfx-inc:505 |
| `Ctrl+C` |  | module | log système (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | FilePlayer.jsfx-inc:7667 |
| `Enter` |  | module | log système (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | FilePlayer.jsfx-inc:7647 |
| `1` |  | module | log système (show_SysLog) | box[5] = 1; | FilePlayer.jsfx-inc:7659 |
| `2` |  | module | log système (show_SysLog) | box[5] = 2; | FilePlayer.jsfx-inc:7660 |
| `3` |  | module | log système (show_SysLog) | box[5] = 3; | FilePlayer.jsfx-inc:7661 |
| `4` |  | module | log système (show_SysLog) | box[5] = 4; | FilePlayer.jsfx-inc:7662 |
| `5` |  | module | log système (show_SysLog) | box[5] = 5; | FilePlayer.jsfx-inc:7663 |
| `6` |  | module | log système (show_SysLog) | box[5] = 6; | FilePlayer.jsfx-inc:7664 |
| `7` |  | module | log système (show_SysLog) | box[5] = 7; | FilePlayer.jsfx-inc:7665 |
| `8` |  | module | log système (show_SysLog) | box[5] = 8; | FilePlayer.jsfx-inc:7666 |
| `P` |  | module | log système (show_SysLog) | sysout(box, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | FilePlayer.jsfx-inc:7669 |
| `j` |  | module | log système (show_SysLog) | box[7] = (box[7]+1) % box[2]; | FilePlayer.jsfx-inc:7652 |
| `k` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-1); | FilePlayer.jsfx-inc:7651 |
| `l` |  | module | log système (show_SysLog) | box[6] = max(0, box[6]-1); | FilePlayer.jsfx-inc:7649 |
| `m` |  | module | log système (show_SysLog) | box[6] = min(20, box[6]+1); | FilePlayer.jsfx-inc:7648 |
| `p` |  | module | log système (show_SysLog) | sysout(box);  // log in a text file (see mSL_show_Utilities) | FilePlayer.jsfx-inc:7668 |
| `t` |  | module | log système (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | FilePlayer.jsfx-inc:7653 |
| `z` |  | module | log système (show_SysLog) | box[7] = 0; | FilePlayer.jsfx-inc:7650 |
| `Up` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-10); | FilePlayer.jsfx-inc:7655 |
| `Down` |  | module | log système (show_SysLog) | box[7] = (box[7]+10) % box[2]; | FilePlayer.jsfx-inc:7656 |
| `Left` | none | module | log système (show_SysLog) | box[7] = 0; | FilePlayer.jsfx-inc:7657 |
| `Right` | none | module | log système (show_SysLog) | box[7] = (box[7]+100) % box[2]; | FilePlayer.jsfx-inc:7658 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1692 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1691 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1690 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1688 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1689 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1688 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:251 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:302 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:247 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:298 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[7] + knb * u_ms_y; | mSL_Dbg_Memory.jsfx-inc:257 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[16]; | mSL_Dbg_Memory.jsfx-inc:308 |
| `g` |  | module | mémoire (débogueur) (show_Memory) | membox[16] = memoryBoxAdd; | mSL_Dbg_Memory.jsfx-inc:311 |
| `j` |  | module | mémoire (débogueur) (show_Memory) | act = 3; | mSL_Dbg_Memory.jsfx-inc:266 |
| `k` |  | module | mémoire (débogueur) (show_Memory) | act = 4; | mSL_Dbg_Memory.jsfx-inc:269 |
| `l` |  | module | mémoire (débogueur) (show_Memory) | act = 2; | mSL_Dbg_Memory.jsfx-inc:263 |
| `m` |  | module | mémoire (débogueur) (show_Memory) | act = 1; | mSL_Dbg_Memory.jsfx-inc:260 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 4; | mSL_Dbg_Memory.jsfx-inc:254 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 8; | mSL_Dbg_Memory.jsfx-inc:305 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:223 |
| `Up` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 256; | mSL_Dbg_Memory.jsfx-inc:241 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:286 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:226 |
| `Down` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 256; | mSL_Dbg_Memory.jsfx-inc:244 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:289 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:229 |
| `Left` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 32; | mSL_Dbg_Memory.jsfx-inc:235 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:292 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:232 |
| `Right` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 32; | mSL_Dbg_Memory.jsfx-inc:238 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:295 |
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:1078 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:1078 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:1047 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:1019 |
| `Tab` | Shift | plugin | onglet suivant / précédent (GM_Tab_Keys) | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui-lib-JJ-GUI.jsfx-inc:799 |
| `Tab` |  | plugin | onglet suivant / précédent (GM_Tab_Keys) | (ui_jtab_step(uix_jG_menuscr, 1); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:800 |
| `c` |  | système | commandes système (do_System_Keys) | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_System_Keys.jsfx-inc:28 |
| `g` |  | système | commandes système (do_System_Keys) | gc_run(2); | mSL_System_Keys.jsfx-inc:24 |
| `k` |  | système | commandes système (do_System_Keys) | mSL_kill_all_thread(); | mSL_System_Keys.jsfx-inc:25 |
| `l` |  | système | commandes système (do_System_Keys) | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) / 10; | mSL_System_Keys.jsfx-inc:29 |
| `m` |  | système | commandes système (do_System_Keys) | mem_walk(0); mem_show(); | mSL_System_Keys.jsfx-inc:26 |
| `n` |  | système | commandes système (do_System_Keys) | mem_walk(8); mem_show(); | mSL_System_Keys.jsfx-inc:27 |
| `o` |  | système | commandes système (do_System_Keys) | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test = 1; mSL_run_max = 1); | mSL_System_Keys.jsfx-inc:36 |
| `r` |  | système | commandes système (do_System_Keys) | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNone) ? ( | mSL_System_Keys.jsfx-inc:30 |
| `s` |  | système | commandes système (do_System_Keys) | mSL_run_test = 0; | mSL_System_Keys.jsfx-inc:37 |
| `t` |  | système | commandes système (do_System_Keys) | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = 25; | mSL_System_Keys.jsfx-inc:35 |

## ScriptMaster

Ordre : Cmd + - + = 0 (taille d'affichage) → module sous la souris → panneau → commandes du plugin (do_Plugin_Keys) → commandes système (do_System_Keys).

| Touche | Modif. | Niveau | Module | Action | Source |
|---|---|---|---|---|---|
| `+` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `-` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK - 1); 1 | ui-lib-JJ-GUI.jsfx-inc:128 |
| `0` |  | début de trame | taille d'affichage (GM_Size_Keys) | (ui_jzoom_set(ui_jzoomDef); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:130 |
| `=` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `Backspace` |  | module | ? (jg_Def) | 40 | mSL_GUI.jsfx-inc:441 |
| `Tab` |  | module | ? (jg_Def) | 35 : (k === 11) ? 1 : (k === 12) ? 100 : (k === 13) ? 2 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 1… | mSL_GUI.jsfx-inc:442 |
| `Enter` |  | module | ? (jg_Def) | 2 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:442 |
| `Esc` |  | module | ? (jg_Def) | 1 : (k === 28) ? 10 | mSL_GUI.jsfx-inc:444 |
| `Space` |  | module | ? (jg_Def) | ui_jg_mframeD : (k === 33) ? ui_jg_mradiusD : (k === 34) ? ui_jg_mthickD : (k === 35) ? ui_jg_mcolD | mSL_GUI.jsfx-inc:446 |
| `Enter` |  | module | ? (jg_EnumCur) | jg_Var() : jg_Get(k); ) | mSL_GUI.jsfx-inc:1449 |
| `Enter` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The variation (the cells of the pads)\|%sStd : filled with their color\|%sFaded : their col… | mSL_GUI.jsfx-inc:1464 |
| `Esc` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The tabs bar\|%sAs the style (Classic : shown ; Soft : when the mouse comes near the top)\|… | mSL_GUI.jsfx-inc:1485 |
| `Space` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The frame of the modules\|%sAuto : as the theme and the style (Soft : none)\|%sNone\|%sRect… | mSL_GUI.jsfx-inc:1481 |
| `Enter` |  | module | ? (jg_EnumN) | 4 : (k === 20) ? JG_NFAM : (k === 27) ? 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 … | mSL_GUI.jsfx-inc:1448 |
| `Esc` |  | module | ? (jg_EnumN) | 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1448 |
| `Space` |  | module | ? (jg_EnumN) | 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1448 |
| `Backspace` |  | module | ? (jg_FlName0) | "Futura" : (k === 9) ? "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Tab` |  | module | ? (jg_FlName0) | "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Enter` |  | module | ? (jg_FlName0) | "Baskerville" : (k === 14) ? "Courier New" : "Monaco"; | mSL_GUI.jsfx-inc:211 |
| `Backspace` |  | module | ? (jg_Get) | ui_jpad_fade : (k === 9) ? floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:383 |
| `Tab` |  | module | ? (jg_Get) | floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:383 |
| `Enter` |  | module | ? (jg_Get) | ui_jvariant | mSL_GUI.jsfx-inc:384 |
| `Esc` |  | module | ? (jg_Get) | ui_jg_tabs | mSL_GUI.jsfx-inc:388 |
| `Space` |  | module | ? (jg_Get) | ui_jg_mframe : (k === 33) ? ui_jg_mradius : (k === 34) ? ui_jg_mthick : (k === 35) ? ui_jg_mcol | mSL_GUI.jsfx-inc:390 |
| `Backspace` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|30\|40\|50\|60\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1497 |
| `Tab` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|25\|35\|50\|65\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1498 |
| `Backspace` |  | module | ? (jg_RoleName) | "Information" : (k === 9) ? "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:472 |
| `Tab` |  | module | ? (jg_RoleName) | "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:472 |
| `Enter` |  | module | ? (jg_RoleName) | "Off" | mSL_GUI.jsfx-inc:473 |
| `Space` |  | module | ? (jg_RoleName) | "User 1" : (k === 33) ? "User 2" : (k === 34) ? "User 3" : (k === 35) ? "User 4" : (k === 36) ? "User 5" : (k … | mSL_GUI.jsfx-inc:474 |
| `Backspace` |  | module | ? (jg_RoleSym) | jg_kRInfo | mSL_GUI.jsfx-inc:465 |
| `Tab` |  | module | ? (jg_RoleSym) | jg_kREmpty : (k === 10) ? jg_kRAlert : (k === 11) ? jg_kRMute : (k === 12) ? jg_kRSolo : (k === 13) ? jg_kROff… | mSL_GUI.jsfx-inc:466 |
| `Enter` |  | module | ? (jg_RoleSym) | jg_kROff : -1; | mSL_GUI.jsfx-inc:466 |
| `Backspace` |  | module | ? (jg_Set) | ui_jpad_fade = max(0, min(80, v)) | mSL_GUI.jsfx-inc:404 |
| `Tab` |  | module | ? (jg_Set) | ui_jpad_selmix = max(0, min(80, v)) / 100 | mSL_GUI.jsfx-inc:405 |
| `Enter` |  | module | ? (jg_Set) | ui_jvariant = max(-1, min(3, v)) | mSL_GUI.jsfx-inc:409 |
| `Esc` |  | module | ? (jg_Set) | ui_jg_tabs = max(0, min(2, v)) | mSL_GUI.jsfx-inc:423 |
| `Space` |  | module | ? (jg_Set) | ui_jg_mframe = max(0, min(3, v)) | mSL_GUI.jsfx-inc:428 |
| `Backspace` |  | module | ? (jg_ThemeName) | "Dark Red" : (k === 9) ? "Light Amber" | mSL_GUI.jsfx-inc:533 |
| `Tab` |  | module | ? (jg_ThemeName) | "Light Amber" | mSL_GUI.jsfx-inc:533 |
| `Backspace` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Enter` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Backspace` |  | module | ? (uix_jp_measure) | (k = 10); d = uix_jp_dist(t[8 * k], uix_jp_bgc); (d < uix_jp_mBg) ? (uix_jp_mBg = d; uix_jp_mBgR = k;); k += 1… | ui-lib-JJ-GUI.jsfx-inc:1548 |
| `Backspace` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `b` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `f` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(1) : GM_key_take('b') ? jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `k` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `r` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `u` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgUndo() : GM_key_take('r') ? jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `v` |  | module | GUI : l'aperçu de la palette montré ou caché (show_GUI_Pad) | jg_prev = !jg_prev; ui_GFXdoNow \|= 1; | mSL_GUI.jsfx-inc:2160 |
| `Backspace` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | (v !== 0\|v) ? (v = 0\|v) : (v = (padSettingC7fmt === 0) ? v >> 4 : 0\|(v / 10));  // backspace | mSL_show_Utilities.jsfx-inc:506 |
| `+` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + 1; | mSL_show_Utilities.jsfx-inc:502 |
| `-` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + u - 1; | mSL_show_Utilities.jsfx-inc:503 |
| `0..9` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - '0'; | mSL_show_Utilities.jsfx-inc:496 |
| `0..9` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 10 + ch - '0'; | mSL_show_Utilities.jsfx-inc:497 |
| `=` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + 1; | mSL_show_Utilities.jsfx-inc:502 |
| `A..F` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - 'A' + 10; | mSL_show_Utilities.jsfx-inc:499 |
| `X` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | padSettingC7fmt = (padSettingC7fmt === 0); | mSL_show_Utilities.jsfx-inc:501 |
| `Z` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = 0; | mSL_show_Utilities.jsfx-inc:500 |
| `_` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + u - 1; | mSL_show_Utilities.jsfx-inc:503 |
| `a..f` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - 'a' + 10; | mSL_show_Utilities.jsfx-inc:498 |
| `x` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | padSettingC7fmt = (padSettingC7fmt === 0); | mSL_show_Utilities.jsfx-inc:501 |
| `z` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = 0; | mSL_show_Utilities.jsfx-inc:500 |
| `Up` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | Settings_F_Sel = (Settings_F_Sel - 1 + FlagsCount) % FlagsCount; | mSL_show_Utilities.jsfx-inc:512 |
| `Down` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | Settings_F_Sel = (Settings_F_Sel + 1) % FlagsCount; | mSL_show_Utilities.jsfx-inc:511 |
| `Left` | none | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = (padSettingC7fmt === 0) ? v << 4 : v * 10; | mSL_show_Utilities.jsfx-inc:504 |
| `Right` | none | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = (padSettingC7fmt === 0) ? v >> 4 : (v / 10); | mSL_show_Utilities.jsfx-inc:505 |
| `Ctrl+C` |  | module | log système (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | ScriptMaster.jsfx-inc:2779 |
| `Enter` |  | module | log système (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | ScriptMaster.jsfx-inc:2759 |
| `1` |  | module | log système (show_SysLog) | box[5] = 1; | ScriptMaster.jsfx-inc:2771 |
| `2` |  | module | log système (show_SysLog) | box[5] = 2; | ScriptMaster.jsfx-inc:2772 |
| `3` |  | module | log système (show_SysLog) | box[5] = 3; | ScriptMaster.jsfx-inc:2773 |
| `4` |  | module | log système (show_SysLog) | box[5] = 4; | ScriptMaster.jsfx-inc:2774 |
| `5` |  | module | log système (show_SysLog) | box[5] = 5; | ScriptMaster.jsfx-inc:2775 |
| `6` |  | module | log système (show_SysLog) | box[5] = 6; | ScriptMaster.jsfx-inc:2776 |
| `7` |  | module | log système (show_SysLog) | box[5] = 7; | ScriptMaster.jsfx-inc:2777 |
| `8` |  | module | log système (show_SysLog) | box[5] = 8; | ScriptMaster.jsfx-inc:2778 |
| `P` |  | module | log système (show_SysLog) | sysout(box, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | ScriptMaster.jsfx-inc:2781 |
| `j` |  | module | log système (show_SysLog) | box[7] = (box[7]+1) % box[2]; | ScriptMaster.jsfx-inc:2764 |
| `k` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-1); | ScriptMaster.jsfx-inc:2763 |
| `l` |  | module | log système (show_SysLog) | box[6] = max(0, box[6]-1); | ScriptMaster.jsfx-inc:2761 |
| `m` |  | module | log système (show_SysLog) | box[6] = min(20, box[6]+1); | ScriptMaster.jsfx-inc:2760 |
| `p` |  | module | log système (show_SysLog) | sysout(box);  // log in a text file (see mSL_show_Utilities) | ScriptMaster.jsfx-inc:2780 |
| `t` |  | module | log système (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | ScriptMaster.jsfx-inc:2765 |
| `z` |  | module | log système (show_SysLog) | box[7] = 0; | ScriptMaster.jsfx-inc:2762 |
| `Up` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-10); | ScriptMaster.jsfx-inc:2767 |
| `Down` |  | module | log système (show_SysLog) | box[7] = (box[7]+10) % box[2]; | ScriptMaster.jsfx-inc:2768 |
| `Left` | none | module | log système (show_SysLog) | box[7] = 0; | ScriptMaster.jsfx-inc:2769 |
| `Right` | none | module | log système (show_SysLog) | box[7] = (box[7]+100) % box[2]; | ScriptMaster.jsfx-inc:2770 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1692 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1691 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1690 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1688 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1689 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1688 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:251 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:302 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:247 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:298 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[7] + knb * u_ms_y; | mSL_Dbg_Memory.jsfx-inc:257 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[16]; | mSL_Dbg_Memory.jsfx-inc:308 |
| `g` |  | module | mémoire (débogueur) (show_Memory) | membox[16] = memoryBoxAdd; | mSL_Dbg_Memory.jsfx-inc:311 |
| `j` |  | module | mémoire (débogueur) (show_Memory) | act = 3; | mSL_Dbg_Memory.jsfx-inc:266 |
| `k` |  | module | mémoire (débogueur) (show_Memory) | act = 4; | mSL_Dbg_Memory.jsfx-inc:269 |
| `l` |  | module | mémoire (débogueur) (show_Memory) | act = 2; | mSL_Dbg_Memory.jsfx-inc:263 |
| `m` |  | module | mémoire (débogueur) (show_Memory) | act = 1; | mSL_Dbg_Memory.jsfx-inc:260 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 4; | mSL_Dbg_Memory.jsfx-inc:254 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 8; | mSL_Dbg_Memory.jsfx-inc:305 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:223 |
| `Up` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 256; | mSL_Dbg_Memory.jsfx-inc:241 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:286 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:226 |
| `Down` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 256; | mSL_Dbg_Memory.jsfx-inc:244 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:289 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:229 |
| `Left` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 32; | mSL_Dbg_Memory.jsfx-inc:235 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:292 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:232 |
| `Right` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 32; | mSL_Dbg_Memory.jsfx-inc:238 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:295 |
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:1078 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:1078 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:1047 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:1019 |
| `Tab` | Shift | plugin | onglet suivant / précédent (GM_Tab_Keys) | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui-lib-JJ-GUI.jsfx-inc:799 |
| `Tab` |  | plugin | onglet suivant / précédent (GM_Tab_Keys) | (ui_jtab_step(uix_jG_menuscr, 1); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:800 |
| `c` |  | système | commandes système (do_System_Keys) | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_System_Keys.jsfx-inc:28 |
| `g` |  | système | commandes système (do_System_Keys) | gc_run(2); | mSL_System_Keys.jsfx-inc:24 |
| `k` |  | système | commandes système (do_System_Keys) | mSL_kill_all_thread(); | mSL_System_Keys.jsfx-inc:25 |
| `l` |  | système | commandes système (do_System_Keys) | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) / 10; | mSL_System_Keys.jsfx-inc:29 |
| `m` |  | système | commandes système (do_System_Keys) | mem_walk(0); mem_show(); | mSL_System_Keys.jsfx-inc:26 |
| `n` |  | système | commandes système (do_System_Keys) | mem_walk(8); mem_show(); | mSL_System_Keys.jsfx-inc:27 |
| `o` |  | système | commandes système (do_System_Keys) | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test = 1; mSL_run_max = 1); | mSL_System_Keys.jsfx-inc:36 |
| `r` |  | système | commandes système (do_System_Keys) | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNone) ? ( | mSL_System_Keys.jsfx-inc:30 |
| `s` |  | système | commandes système (do_System_Keys) | mSL_run_test = 0; | mSL_System_Keys.jsfx-inc:37 |
| `t` |  | système | commandes système (do_System_Keys) | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = 25; | mSL_System_Keys.jsfx-inc:35 |

## Espaces

Ordre : Cmd + - + = 0 (taille d'affichage) → module sous la souris (écran Live : la boîte sous la souris) → panneau → écran Live (do_live_actions) → commandes du plugin (do_Plugin_Keys) → commandes système (do_System_Keys).

| Touche | Modif. | Niveau | Module | Action | Source |
|---|---|---|---|---|---|
| `+` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `-` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK - 1); 1 | ui-lib-JJ-GUI.jsfx-inc:128 |
| `0` |  | début de trame | taille d'affichage (GM_Size_Keys) | (ui_jzoom_set(ui_jzoomDef); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:130 |
| `=` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `Ctrl+C..Ctrl+E` |  | module | ? (ce_OpsDo) | ce_Normalize(k - 3) | Espaces-ConfEditor.jsfx-inc:1260 |
| `Backspace` |  | module | ? (jg_Def) | 40 | mSL_GUI.jsfx-inc:441 |
| `Tab` |  | module | ? (jg_Def) | 35 : (k === 11) ? 1 : (k === 12) ? 100 : (k === 13) ? 2 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 1… | mSL_GUI.jsfx-inc:442 |
| `Enter` |  | module | ? (jg_Def) | 2 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:442 |
| `Esc` |  | module | ? (jg_Def) | 1 : (k === 28) ? 10 | mSL_GUI.jsfx-inc:444 |
| `Space` |  | module | ? (jg_Def) | ui_jg_mframeD : (k === 33) ? ui_jg_mradiusD : (k === 34) ? ui_jg_mthickD : (k === 35) ? ui_jg_mcolD | mSL_GUI.jsfx-inc:446 |
| `Enter` |  | module | ? (jg_EnumCur) | jg_Var() : jg_Get(k); ) | mSL_GUI.jsfx-inc:1449 |
| `Enter` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The variation (the cells of the pads)\|%sStd : filled with their color\|%sFaded : their col… | mSL_GUI.jsfx-inc:1464 |
| `Esc` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The tabs bar\|%sAs the style (Classic : shown ; Soft : when the mouse comes near the top)\|… | mSL_GUI.jsfx-inc:1485 |
| `Space` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The frame of the modules\|%sAuto : as the theme and the style (Soft : none)\|%sNone\|%sRect… | mSL_GUI.jsfx-inc:1481 |
| `Enter` |  | module | ? (jg_EnumN) | 4 : (k === 20) ? JG_NFAM : (k === 27) ? 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 … | mSL_GUI.jsfx-inc:1448 |
| `Esc` |  | module | ? (jg_EnumN) | 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1448 |
| `Space` |  | module | ? (jg_EnumN) | 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1448 |
| `Backspace` |  | module | ? (jg_FlName0) | "Futura" : (k === 9) ? "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Tab` |  | module | ? (jg_FlName0) | "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Enter` |  | module | ? (jg_FlName0) | "Baskerville" : (k === 14) ? "Courier New" : "Monaco"; | mSL_GUI.jsfx-inc:211 |
| `Backspace` |  | module | ? (jg_Get) | ui_jpad_fade : (k === 9) ? floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:383 |
| `Tab` |  | module | ? (jg_Get) | floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:383 |
| `Enter` |  | module | ? (jg_Get) | ui_jvariant | mSL_GUI.jsfx-inc:384 |
| `Esc` |  | module | ? (jg_Get) | ui_jg_tabs | mSL_GUI.jsfx-inc:388 |
| `Space` |  | module | ? (jg_Get) | ui_jg_mframe : (k === 33) ? ui_jg_mradius : (k === 34) ? ui_jg_mthick : (k === 35) ? ui_jg_mcol | mSL_GUI.jsfx-inc:390 |
| `Backspace` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|30\|40\|50\|60\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1497 |
| `Tab` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|25\|35\|50\|65\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1498 |
| `Backspace` |  | module | ? (jg_RoleName) | "Information" : (k === 9) ? "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:472 |
| `Tab` |  | module | ? (jg_RoleName) | "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:472 |
| `Enter` |  | module | ? (jg_RoleName) | "Off" | mSL_GUI.jsfx-inc:473 |
| `Space` |  | module | ? (jg_RoleName) | "User 1" : (k === 33) ? "User 2" : (k === 34) ? "User 3" : (k === 35) ? "User 4" : (k === 36) ? "User 5" : (k … | mSL_GUI.jsfx-inc:474 |
| `Backspace` |  | module | ? (jg_RoleSym) | jg_kRInfo | mSL_GUI.jsfx-inc:465 |
| `Tab` |  | module | ? (jg_RoleSym) | jg_kREmpty : (k === 10) ? jg_kRAlert : (k === 11) ? jg_kRMute : (k === 12) ? jg_kRSolo : (k === 13) ? jg_kROff… | mSL_GUI.jsfx-inc:466 |
| `Enter` |  | module | ? (jg_RoleSym) | jg_kROff : -1; | mSL_GUI.jsfx-inc:466 |
| `Backspace` |  | module | ? (jg_Set) | ui_jpad_fade = max(0, min(80, v)) | mSL_GUI.jsfx-inc:404 |
| `Tab` |  | module | ? (jg_Set) | ui_jpad_selmix = max(0, min(80, v)) / 100 | mSL_GUI.jsfx-inc:405 |
| `Enter` |  | module | ? (jg_Set) | ui_jvariant = max(-1, min(3, v)) | mSL_GUI.jsfx-inc:409 |
| `Esc` |  | module | ? (jg_Set) | ui_jg_tabs = max(0, min(2, v)) | mSL_GUI.jsfx-inc:423 |
| `Space` |  | module | ? (jg_Set) | ui_jg_mframe = max(0, min(3, v)) | mSL_GUI.jsfx-inc:428 |
| `Backspace` |  | module | ? (jg_ThemeName) | "Dark Red" : (k === 9) ? "Light Amber" | mSL_GUI.jsfx-inc:533 |
| `Tab` |  | module | ? (jg_ThemeName) | "Light Amber" | mSL_GUI.jsfx-inc:533 |
| `Ctrl+C..Ctrl+F` |  | module | ? (ma_ECell) | // the cells of values (the rule Std : the drags, a value typed : ma_EDrag) : Cmd + Shift + left, the default … | Espaces-Algo.jsfx-inc:1023 |
| `Ctrl+C..Ctrl+F` |  | module | ? (ma_EDrag) | v = (k === 6) ? ma_Val(L, L[6]) : L[k]; | Espaces-Algo.jsfx-inc:748 |
| `Backspace` |  | module | ? (mes_Keys) | mes_Leave(mes_cur) | Espaces-MiseEnScene.jsfx-inc:1247 |
| `0..9` |  | module | ? (mes_Keys) | mes_SnRecall((k === '0') ? 10 : k - '0') | Espaces-MiseEnScene.jsfx-inc:1268 |
| `0` |  | module | ? (mes_Keys) | 10 : k - '0') | Espaces-MiseEnScene.jsfx-inc:1268 |
| `T` |  | module | ? (mes_Keys) | mes_SnStep(-1) | Espaces-MiseEnScene.jsfx-inc:1253 |
| `c` |  | module | ? (mes_Keys) | mes_Couple(mes_cur) | Espaces-MiseEnScene.jsfx-inc:1250 |
| `d` |  | module | ? (mes_Keys) | mes_SetDome(!mes_dome) | Espaces-MiseEnScene.jsfx-inc:1264 |
| `h` |  | module | ? (mes_Keys) | mes_Hide(mes_cur) | Espaces-MiseEnScene.jsfx-inc:1255 |
| `m` |  | module | ? (mes_Keys) | mes_Flip(mes_cur, mes_fMu); GM_key_take('s') ? mes_Flip(mes_cur, mes_fSo); GM_key_take('h') ? mes_Hide(mes_cur… | Espaces-MiseEnScene.jsfx-inc:1255 |
| `r` |  | module | ? (mes_Keys) | mes_SnKeep(); GM_key_take('t') ? mes_SnStep(1); GM_key_take('T') ? mes_SnStep(-1) | Espaces-MiseEnScene.jsfx-inc:1253 |
| `s` |  | module | ? (mes_Keys) | mes_Flip(mes_cur, mes_fSo); GM_key_take('h') ? mes_Hide(mes_cur) | Espaces-MiseEnScene.jsfx-inc:1255 |
| `t` |  | module | ? (mes_Keys) | mes_SnStep(1); GM_key_take('T') ? mes_SnStep(-1) | Espaces-MiseEnScene.jsfx-inc:1253 |
| `z` |  | module | ? (mes_Keys) | mes_Undo() | Espaces-MiseEnScene.jsfx-inc:1249 |
| `Up` |  | module | ? (mes_Keys) | !mes_Dm() ? mes_HStep(mes_cur, 1); ); GM_key_take('down') ? ( !mes_Dm() ? mes_HStep(mes_cur, -1); | Espaces-MiseEnScene.jsfx-inc:1265 |
| `Del` |  | module | ? (mes_Keys) | mes_Delete(mes_cur) | Espaces-MiseEnScene.jsfx-inc:1248 |
| `Down` |  | module | ? (mes_Keys) | !mes_Dm() ? mes_HStep(mes_cur, -1); | Espaces-MiseEnScene.jsfx-inc:1265 |
| `Left` |  | module | ? (mes_Keys) | mes_lv ? mes_CurStep(-1) : mes_SnStep(-1); | Espaces-MiseEnScene.jsfx-inc:1259 |
| `Right` |  | module | ? (mes_Keys) | mes_lv ? mes_CurStep(1) : mes_SnStep(1); | Espaces-MiseEnScene.jsfx-inc:1258 |
| `+` |  | module | ? (ms_ZoomKeys) | ms_ZoomSet(v, ms_ZoomGet(v) * 1.25); 1 | Espaces-MetaSurface.jsfx-inc:546 |
| `-` |  | module | ? (ms_ZoomKeys) | ms_ZoomSet(v, ms_ZoomGet(v) / 1.25); 1 | Espaces-MetaSurface.jsfx-inc:547 |
| `=` |  | module | ? (ms_ZoomKeys) | (ms_ZoomSet(v, 1); 1) : 0; | Espaces-MetaSurface.jsfx-inc:548 |
| `Backspace` |  | module | ? (show_Banks_Pad) | scn_Set(hk, 0); ui_GFXdoNow \|= 4;  // (Backspace : the item under the mouse emptied) | Espaces-Banks.jsfx-inc:552 |
| `m` |  | module | ? (show_Projector_Pad) | sx_StatTog(p - 1, prx__statmute); ui_GFXdoNow \|= 4; | Espaces-Projectors.jsfx-inc:775 |
| `o` |  | module | ? (show_Projector_Pad) | prv_PwToggle(p); ui_GFXdoNow \|= 4; | Espaces-Projectors.jsfx-inc:777 |
| `s` |  | module | ? (show_Projector_Pad) | sx_StatTog(p - 1, prx__statsolo); ui_GFXdoNow \|= 4; | Espaces-Projectors.jsfx-inc:776 |
| `Backspace` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Enter` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Backspace` |  | module | ? (uix_jp_measure) | (k = 10); d = uix_jp_dist(t[8 * k], uix_jp_bgc); (d < uix_jp_mBg) ? (uix_jp_mBg = d; uix_jp_mBgR = k;); k += 1… | ui-lib-JJ-GUI.jsfx-inc:1548 |
| `Backspace` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_RRemove(); ui_GFXdoNow \|= 4;  // (2026-12-08 : Backspace, Remove from the ring) | Espaces-ConfEditor.jsfx-inc:2671 |
| `+` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_Keep(); ce_Set(ce_row, ce_col, ce_Wt(ce_row, ce_col) + 1); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2668 |
| `-` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | (ce_Wt(ce_row, ce_col) > 0) ? (ce_Keep(); ce_Set(ce_row, ce_col, ce_Wt(ce_row, ce_col) - 1);); ui_GFXdoNow \|=… | Espaces-ConfEditor.jsfx-inc:2669 |
| `<` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_mode = !ce_mode; ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2664 |
| `=` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_Keep(); ce_Set(ce_row, ce_col, ce_Wt(ce_row, ce_col) + 1); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2668 |
| `>` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_pres = (ce_pres + 1) % 6; ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2663 |
| `V` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_SetView3(s3d_ViewNext(ce_ViewK3(), -1)); ui_GFXdoNow \|= 4;  // (2026-12-03 : the previous view) | Espaces-ConfEditor.jsfx-inc:2662 |
| `a` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_mode = !ce_mode; ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2664 |
| `e` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | (ce_Wt(ce_row, ce_col) > 0) ? (ce_Keep(); ce_Set(ce_row, ce_col, 0);); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2670 |
| `l` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_Level3(); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2660 |
| `t` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_opt = ce_opt ~ ce_oTilt; ui_GFXdoNow \|= 4;  // (2026-12-08 : the matrix tilted) | Espaces-ConfEditor.jsfx-inc:2666 |
| `v` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_SetView3(s3d_ViewNext(ce_ViewK3(), 1)); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2661 |
| `v` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_opt = ce_opt ~ ce_oNo3D; ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2665 |
| `z` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_Undo(); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2667 |
| `Up` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | 3 : GM_key_take('down') ? 4 : 0; | Espaces-ConfEditor.jsfx-inc:2674 |
| `Del` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | (ce_Wt(ce_row, ce_col) > 0) ? (ce_Keep(); ce_Set(ce_row, ce_col, 0);); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2670 |
| `Down` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | 4 : 0; | Espaces-ConfEditor.jsfx-inc:2674 |
| `Left` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | 1 : GM_key_take('rght') ? 2 : GM_key_take('up') ? 3 : GM_key_take('down') ? 4 : 0; | Espaces-ConfEditor.jsfx-inc:2674 |
| `Right` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | 2 : GM_key_take('up') ? 3 : GM_key_take('down') ? 4 : 0; | Espaces-ConfEditor.jsfx-inc:2674 |
| `Ctrl+A` | Cmd | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | i = 0; loop(b[crv_fN], crv_selF[i] = 1; i += 1;); | mSL_Curves.jsfx-inc:1563 |
| `a` | Cmd | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | i = 0; loop(b[crv_fN], crv_selF[i] = 1; i += 1;); | mSL_Curves.jsfx-inc:1563 |
| `d` |  | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | crv_Dump(k) | mSL_Curves.jsfx-inc:1560 |
| `h` |  | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | crv_SetSus(b, k, -2) | mSL_Curves.jsfx-inc:1561 |
| `z` |  | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | crv_Undo(k); crv_SelClear(); ui_GFXdoNow \|= 4; | mSL_Curves.jsfx-inc:1562 |
| `Ctrl+A` | Cmd | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_SelOp(e, 0); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3600 |
| `Ctrl+E` | Cmd | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_SelOp(e, 1); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3601 |
| `Backspace` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_DelSelK(e); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3616 |
| `<` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | st[ed_sMode] = (st[ed_sMode] + 1) % 3; ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3609 |
| `>` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_GridStep(e, 1); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3610 |
| `?` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_hlp[e] = (ed_hlp[e] + 1) % 3; ui_GFXdoNow \|= 4;  // (2026-12-16 : the help) | Espaces-Edit.jsfx-inc:3606 |
| `V` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | !st[ed_sLock] ? ed_GoView(e, ed_ViewNext(st[ed_sView], -1)); ui_GFXdoNow \|= 4;  // (2026-12-03 : the previous… | Espaces-Edit.jsfx-inc:3603 |
| `a` | Cmd | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_SelOp(e, 0); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3600 |
| `b` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Sel1(e, (cur <= 0) ? n - 1 : cur - 1); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3614 |
| `d` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | st[ed_sShow] = (st[ed_sShow] + 2) % 3; ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3613 |
| `e` | Cmd | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_SelOp(e, 1); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3601 |
| `f` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Sel1(e, (cur + 1) % n); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3615 |
| `k` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_ColApply(e, st[ed_sColor]); ui_GFXdoNow \|= 4;  // (2026-12-16, the user : k as kolor) | Espaces-Edit.jsfx-inc:3612 |
| `l` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Level(e); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3604 |
| `m` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | st[ed_sMode] = 1; ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3607 |
| `o` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | st[ed_sMode] = 0; ui_GFXdoNow \|= 4;  // (2026-12-16, the user : o, p, m side by side) | Espaces-Edit.jsfx-inc:3605 |
| `p` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | st[ed_sMode] = 2; ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3608 |
| `v` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | !st[ed_sLock] ? ed_GoView(e, ed_ViewNext(st[ed_sView], 1)); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3602 |
| `z` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Undo(e); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3611 |
| `Up` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Sel1(e, 0); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3620 |
| `Del` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_DelSelK(e); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3616 |
| `Down` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Sel1(e, n - 1); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3621 |
| `Left` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Sel1(e, (cur <= 0) ? n - 1 : cur - 1); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3618 |
| `Right` |  | module | Edit A ... D (éditeurs de points) (show_Edit_Pad) | ed_Sel1(e, (cur + 1) % n); ui_GFXdoNow \|= 4; | Espaces-Edit.jsfx-inc:3619 |
| `Backspace` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `b` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `f` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(1) : GM_key_take('b') ? jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `k` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `r` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `u` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgUndo() : GM_key_take('r') ? jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `v` |  | module | GUI : l'aperçu de la palette montré ou caché (show_GUI_Pad) | jg_prev = !jg_prev; ui_GFXdoNow \|= 1; | mSL_GUI.jsfx-inc:2160 |
| `?` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_hlp[v] = (ms_hlp[v] + 1) % 3; ui_GFXdoNow \|= 4;  // (2026-12-14, the user : the help) | Espaces-MetaSurface.jsfx-inc:4603 |
| `b` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_PadCell(v, 24, ui_jpad_ev_lmc) | Espaces-MetaSurface.jsfx-inc:4595 |
| `d` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | vw[ms_vPan] = !vw[ms_vPan]; ui_GFXdoNow \|= 4;  // (2026-12-01 : d the panels Power and Brush) | Espaces-MetaSurface.jsfx-inc:4598 |
| `e` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_RecToggle(v, e) | Espaces-MetaSurface.jsfx-inc:4587 |
| `h` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_PadCell(v, 15, ui_jpad_ev_lmc) | Espaces-MetaSurface.jsfx-inc:4594 |
| `j` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_OnOff(v, e, 1) | Espaces-MetaSurface.jsfx-inc:4596 |
| `m` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_PrjStatKey(v, e, prx__statmute) | Espaces-MetaSurface.jsfx-inc:4601 |
| `p` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_PadCell(v, 22, ui_jpad_ev_lmc)  // (2026-12-01, the user : p the pause, as a left clic on the cell Pause) | Espaces-MetaSurface.jsfx-inc:4597 |
| `r` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_RotKey(v, e) | Espaces-MetaSurface.jsfx-inc:4600 |
| `s` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | ms_PrjStatKey(v, e, prx__statsolo) | Espaces-MetaSurface.jsfx-inc:4602 |
| `x` |  | module | MetaSurface A ... D (show_MetaSurface_Pad) | // (2026-12-01, the user) Edit -> Play by the key : the sound on at once (as j), unless it comes back by | Espaces-MetaSurface.jsfx-inc:4588 |
| `Backspace` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | (v !== 0\|v) ? (v = 0\|v) : (v = (padSettingC7fmt === 0) ? v >> 4 : 0\|(v / 10));  // backspace | mSL_show_Utilities.jsfx-inc:506 |
| `+` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + 1; | mSL_show_Utilities.jsfx-inc:502 |
| `-` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + u - 1; | mSL_show_Utilities.jsfx-inc:503 |
| `0..9` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - '0'; | mSL_show_Utilities.jsfx-inc:496 |
| `0..9` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 10 + ch - '0'; | mSL_show_Utilities.jsfx-inc:497 |
| `=` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + 1; | mSL_show_Utilities.jsfx-inc:502 |
| `A..F` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - 'A' + 10; | mSL_show_Utilities.jsfx-inc:499 |
| `X` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | padSettingC7fmt = (padSettingC7fmt === 0); | mSL_show_Utilities.jsfx-inc:501 |
| `Z` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = 0; | mSL_show_Utilities.jsfx-inc:500 |
| `_` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + u - 1; | mSL_show_Utilities.jsfx-inc:503 |
| `a..f` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - 'a' + 10; | mSL_show_Utilities.jsfx-inc:498 |
| `x` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | padSettingC7fmt = (padSettingC7fmt === 0); | mSL_show_Utilities.jsfx-inc:501 |
| `z` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = 0; | mSL_show_Utilities.jsfx-inc:500 |
| `Up` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | Settings_F_Sel = (Settings_F_Sel - 1 + FlagsCount) % FlagsCount; | mSL_show_Utilities.jsfx-inc:512 |
| `Down` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | Settings_F_Sel = (Settings_F_Sel + 1) % FlagsCount; | mSL_show_Utilities.jsfx-inc:511 |
| `Left` | none | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = (padSettingC7fmt === 0) ? v << 4 : v * 10; | mSL_show_Utilities.jsfx-inc:504 |
| `Right` | none | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = (padSettingC7fmt === 0) ? v >> 4 : (v / 10); | mSL_show_Utilities.jsfx-inc:505 |
| `a` |  | module | Scène (le plan, sous la souris) (mes_Mouse) | mes_Add(x, y, 1) | Espaces-MiseEnScene.jsfx-inc:1239 |
| `?` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | sb_hlp[j] = (sb_hlp[j] + 1) % 3; ui_GFXdoNow \|= 4; | Espaces-SoundBrush.jsfx-inc:1704 |
| `b` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | sb_PadCell(v, 24, ui_jpad_ev_lmc) | Espaces-SoundBrush.jsfx-inc:1695 |
| `d` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | vw[ms_vPanH] = !vw[ms_vPanH]; ui_GFXdoNow \|= 4;  // (2026-12-01 : d the panels Power and Brush) | Espaces-SoundBrush.jsfx-inc:1698 |
| `e` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | ms_RecToggle(v, e) | Espaces-SoundBrush.jsfx-inc:1688 |
| `h` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | sb_PadCell(v, 23, ui_jpad_ev_lmc)  // (2026-12-14 : cell 23) | Espaces-SoundBrush.jsfx-inc:1694 |
| `j` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | sb_OnOff(v, e, 1) | Espaces-SoundBrush.jsfx-inc:1696 |
| `m` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | ms_PrjStatKey(v, e, prx__statmute) | Espaces-SoundBrush.jsfx-inc:1702 |
| `p` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | sb_PadCell(v, 22, ui_jpad_ev_lmc)  // (2026-12-01, the user : p the pause, as a left clic on the cell Pause) | Espaces-SoundBrush.jsfx-inc:1697 |
| `r` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | ms_RotKey(v, e) | Espaces-SoundBrush.jsfx-inc:1701 |
| `s` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | ms_PrjStatKey(v, e, prx__statsolo) | Espaces-SoundBrush.jsfx-inc:1703 |
| `x` |  | module | Sound Brush A ... D (show_SoundBrush_Pad) | // (2026-12-01, the user) Edit -> Play by the key : the brush down at once (as j : no silence) | Espaces-SoundBrush.jsfx-inc:1689 |
| `Backspace` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 4; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3031 |
| `Enter` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 1; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3028 |
| `Space` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_RoomKey(); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2990 |
| `<` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_MStep(1); ui_GFXdoNow \|= 4;  // (2026-12-07 : Path, Trajectory, Sources, Head ; 2026-12-09 : Room first) | Espaces-Space3D.jsfx-inc:2987 |
| `>` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_PresSet((s3d_PresCur() + 1) % 6); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2991 |
| `?` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_hlpSide = (sx_hlpSide + 1) % 3; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3032 |
| `@` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_LvSet(v, sx_LvMode(v) + 1); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3019 |
| `A` |  | module | Space A ... D (la vue) (show_Space_Pad) | 0 : GM_key_take_in('B') ? 1 : GM_key_take_in('C') ? 2 : GM_key_take_in('D') ? 3 | Espaces-Space3D.jsfx-inc:3047 |
| `B` |  | module | Space A ... D (la vue) (show_Space_Pad) | 1 : GM_key_take_in('C') ? 2 : GM_key_take_in('D') ? 3 | Espaces-Space3D.jsfx-inc:3047 |
| `C` |  | module | Space A ... D (la vue) (show_Space_Pad) | 2 : GM_key_take_in('D') ? 3 | Espaces-Space3D.jsfx-inc:3047 |
| `D` |  | module | Space A ... D (la vue) (show_Space_Pad) | 3 | Espaces-Space3D.jsfx-inc:3047 |
| `E` |  | module | Space A ... D (la vue) (show_Space_Pad) | 4 : GM_key_take_in('F') ? 5 : GM_key_take_in('G') ? 6 : GM_key_take_in('H') ? 7 : -1; | Espaces-Space3D.jsfx-inc:3048 |
| `F` |  | module | Space A ... D (la vue) (show_Space_Pad) | 5 : GM_key_take_in('G') ? 6 : GM_key_take_in('H') ? 7 : -1; | Espaces-Space3D.jsfx-inc:3048 |
| `G` |  | module | Space A ... D (la vue) (show_Space_Pad) | 6 : GM_key_take_in('H') ? 7 : -1; | Espaces-Space3D.jsfx-inc:3048 |
| `H` |  | module | Space A ... D (la vue) (show_Space_Pad) | 7 : -1; | Espaces-Space3D.jsfx-inc:3048 |
| `I` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 6; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3037 |
| `J` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 3; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3030 |
| `L` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oLevels; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3004 |
| `N` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oInfos; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3005 |
| `O` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oHideSpk; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3003 |
| `P` |  | module | Space A ... D (la vue) (show_Space_Pad) | (s3d_mtarget === 2) ? (i = sx_plc; sx_MSet(0); sx_pFoc = max(0, min(SP_NT - 1, i));) : | Espaces-Space3D.jsfx-inc:3052 |
| `R` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_RoomKey(); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2990 |
| `S` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oHideSrc; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2999 |
| `T` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_pFoc = -1; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3056 |
| `V` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_StepView(-1); ui_GFXdoNow \|= 4;  // (2026-12-03 : Shift + v, the previous view) | Espaces-Space3D.jsfx-inc:3008 |
| `X` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_tmask = sx_tmask ? 0 : sx_ChainBits(); ui_GFXdoNow \|= 4;  // (2026-12-07) | Espaces-Space3D.jsfx-inc:2996 |
| `Z` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_homeRq = 1; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3024 |
| `a` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_anim = !sx_anim; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3013 |
| `b` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_selD = -1; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2985 |
| `c` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_panx = s3d_pany = 0; s3d_ViewGo(s3d_camId, s3d_az, s3d_el, s3d_Dist3D, s3d_roll); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3016 |
| `d` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oGains; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3002 |
| `e` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oEdTrj; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3020 |
| `f` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_selD = 1; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2986 |
| `h` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_style = !s3d_style; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2983 |
| `i` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 5; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3036 |
| `j` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 2; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3029 |
| `l` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_level(); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3012 |
| `m` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_OpSet(pk, (sx_OpMode(pk) === 2) ? 0 : 2); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3015 |
| `p` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oHidePth; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2994 |
| `v` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_StepView(1); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3007 |
| `w` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oClamp; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3006 |
| `x` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oTraj; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2993 |
| `z` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_xflat = !s3d_xflat; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3023 |
| `Up` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_pany -= 0.02 * h; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3040 |
| `End` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_ViewGo(s3d_camId, s3d_az, s3d_el, s3d_Dist3D, s3d_roll); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3043 |
| `Down` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_pany += 0.02 * h; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3041 |
| `Home` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_panx = s3d_pany = 0; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3042 |
| `Left` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_panx -= 0.02 * w; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3038 |
| `Right` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_panx += 0.02 * w; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3039 |
| `Ctrl+C` |  | module | log système (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | Espaces.jsfx-inc:7678 |
| `Enter` |  | module | log système (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | Espaces.jsfx-inc:7658 |
| `1` |  | module | log système (show_SysLog) | box[5] = 1; | Espaces.jsfx-inc:7670 |
| `2` |  | module | log système (show_SysLog) | box[5] = 2; | Espaces.jsfx-inc:7671 |
| `3` |  | module | log système (show_SysLog) | box[5] = 3; | Espaces.jsfx-inc:7672 |
| `4` |  | module | log système (show_SysLog) | box[5] = 4; | Espaces.jsfx-inc:7673 |
| `5` |  | module | log système (show_SysLog) | box[5] = 5; | Espaces.jsfx-inc:7674 |
| `6` |  | module | log système (show_SysLog) | box[5] = 6; | Espaces.jsfx-inc:7675 |
| `7` |  | module | log système (show_SysLog) | box[5] = 7; | Espaces.jsfx-inc:7676 |
| `8` |  | module | log système (show_SysLog) | box[5] = 8; | Espaces.jsfx-inc:7677 |
| `P` |  | module | log système (show_SysLog) | sysout(box, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | Espaces.jsfx-inc:7680 |
| `j` |  | module | log système (show_SysLog) | box[7] = (box[7]+1) % box[2]; | Espaces.jsfx-inc:7663 |
| `k` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-1); | Espaces.jsfx-inc:7662 |
| `l` |  | module | log système (show_SysLog) | box[6] = max(0, box[6]-1); | Espaces.jsfx-inc:7660 |
| `m` |  | module | log système (show_SysLog) | box[6] = min(20, box[6]+1); | Espaces.jsfx-inc:7659 |
| `p` |  | module | log système (show_SysLog) | sysout(box);  // log in a text file (see mSL_show_Utilities) | Espaces.jsfx-inc:7679 |
| `t` |  | module | log système (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | Espaces.jsfx-inc:7664 |
| `z` |  | module | log système (show_SysLog) | box[7] = 0; | Espaces.jsfx-inc:7661 |
| `Up` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-10); | Espaces.jsfx-inc:7666 |
| `Down` |  | module | log système (show_SysLog) | box[7] = (box[7]+10) % box[2]; | Espaces.jsfx-inc:7667 |
| `Left` | none | module | log système (show_SysLog) | box[7] = 0; | Espaces.jsfx-inc:7668 |
| `Right` | none | module | log système (show_SysLog) | box[7] = (box[7]+100) % box[2]; | Espaces.jsfx-inc:7669 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1692 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1691 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1690 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1688 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1689 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1688 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:251 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:302 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:247 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:298 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[7] + knb * u_ms_y; | mSL_Dbg_Memory.jsfx-inc:257 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[16]; | mSL_Dbg_Memory.jsfx-inc:308 |
| `g` |  | module | mémoire (débogueur) (show_Memory) | membox[16] = memoryBoxAdd; | mSL_Dbg_Memory.jsfx-inc:311 |
| `j` |  | module | mémoire (débogueur) (show_Memory) | act = 3; | mSL_Dbg_Memory.jsfx-inc:266 |
| `k` |  | module | mémoire (débogueur) (show_Memory) | act = 4; | mSL_Dbg_Memory.jsfx-inc:269 |
| `l` |  | module | mémoire (débogueur) (show_Memory) | act = 2; | mSL_Dbg_Memory.jsfx-inc:263 |
| `m` |  | module | mémoire (débogueur) (show_Memory) | act = 1; | mSL_Dbg_Memory.jsfx-inc:260 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 4; | mSL_Dbg_Memory.jsfx-inc:254 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 8; | mSL_Dbg_Memory.jsfx-inc:305 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:223 |
| `Up` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 256; | mSL_Dbg_Memory.jsfx-inc:241 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:286 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:226 |
| `Down` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 256; | mSL_Dbg_Memory.jsfx-inc:244 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:289 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:229 |
| `Left` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 32; | mSL_Dbg_Memory.jsfx-inc:235 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:292 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:232 |
| `Right` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 32; | mSL_Dbg_Memory.jsfx-inc:238 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:295 |
| `$` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_opt = s3d_opt ~ s3d_oLevels; | Espaces.jsfx-inc:8126 |
| `%` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_opt = s3d_opt ~ s3d_oGains; | Espaces.jsfx-inc:8129 |
| `,` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_ViewStop(5); s3d_dist = min(12, s3d_dist * 1.02); | Espaces.jsfx-inc:8112 |
| `/` |  | module | écran Live : boîte sous la souris (mouse_hover) | sx_lbg = !sx_lbg; | Espaces.jsfx-inc:8132 |
| `:` |  | module | écran Live : boîte sous la souris (mouse_hover) | HP_Dr_updsize(mh_cur_box, max(10, floor(mh_cur_box[bx_sfact]  * 0.96))); | Espaces.jsfx-inc:8104 |
| `;` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_ViewStop(5); s3d_dist = max(1.8, s3d_dist * 0.98); | Espaces.jsfx-inc:8109 |
| `=` |  | module | écran Live : boîte sous la souris (mouse_hover) | HP_Dr_updsize(mh_cur_box, max(mh_cur_box[bx_sfact] + 1, ceil(mh_cur_box[bx_sfact]  * 1.04))); | Espaces.jsfx-inc:8101 |
| `>` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_PresSet((s3d_PresCur() + 1) % 6); | Espaces.jsfx-inc:8123 |
| `?` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_camId = 5; sx_SetView((sx_view + 1) % 4); | Espaces.jsfx-inc:8115 |
| `l` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_basis(); s3d_LevelStart(5);  // (2026-12-09, the user : l, until then a, in all the 3D views) | Espaces.jsfx-inc:8119 |
| `Up` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_el += 0.05; | Espaces.jsfx-inc:8139 |
| `Down` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_el -= 0.05; | Espaces.jsfx-inc:8142 |
| `Home` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_camId = 5; sx_GoView(sx_view, s3d_Dist3D); | Espaces.jsfx-inc:8135 |
| `Left` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_az -= 0.05; | Espaces.jsfx-inc:8145 |
| `Right` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_az += 0.05; | Espaces.jsfx-inc:8148 |
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:1078 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:1078 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:1047 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:1019 |
| `-` |  | onglet | écran Live : commandes (do_live_actions) | check_graph = 1 - check_graph; | Espaces.jsfx-inc:7214 |
| `.` |  | onglet | écran Live : commandes (do_live_actions) | mk_display_box(1, "*", 1, -1, 180); | Espaces.jsfx-inc:7217 |
| `C` |  | onglet | écran Live : commandes (do_live_actions) | coloriterate = coloriterate ? 0: 1; | Espaces.jsfx-inc:7162 |
| `a` |  | onglet | écran Live : commandes (do_live_actions) | wrefresh = 1; | Espaces.jsfx-inc:7155 |
| `b` |  | onglet | écran Live : commandes (do_live_actions) | perform_action(7, 0, actpars); | Espaces.jsfx-inc:7193 |
| `c` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1; | Espaces.jsfx-inc:7158 |
| `g` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1; | Espaces.jsfx-inc:7150 |
| `i` |  | onglet | écran Live : commandes (do_live_actions) | HP_Box_Show(-1); | Espaces.jsfx-inc:7211 |
| `j` |  | onglet | écran Live : commandes (do_live_actions) | HP_ViewN = (HP_ViewN + 1) % 4; | Espaces.jsfx-inc:7206 |
| `k` |  | onglet | écran Live : commandes (do_live_actions) | statkeyd = statkeyd ? 0 : 1; | Espaces.jsfx-inc:7178 |
| `l` |  | onglet | écran Live : commandes (do_live_actions) | // Clear non permanent boxes | Espaces.jsfx-inc:7199 |
| `m` |  | onglet | écran Live : commandes (do_live_actions) | show_mouse = 1 - show_mouse; | Espaces.jsfx-inc:7171 |
| `p` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1; | Espaces.jsfx-inc:7189 |
| `r` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = 1; | Espaces.jsfx-inc:7174 |
| `t` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1; | Espaces.jsfx-inc:7181 |
| `u` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1;  // next tabulation (Tab, Shift + Tab : see do_Plugin_Keys) | Espaces.jsfx-inc:7185 |
| `v` |  | onglet | écran Live : commandes (do_live_actions) | show_used = 1 - show_used; | Espaces.jsfx-inc:7168 |
| `w` |  | onglet | écran Live : commandes (do_live_actions) | perform_action(8, 0, actpars); | Espaces.jsfx-inc:7203 |
| `x` |  | onglet | écran Live : commandes (do_live_actions) | wrefresh = 3; | Espaces.jsfx-inc:7165 |
| `z` |  | onglet | écran Live : commandes (do_live_actions) | perform_action(10, 0, actpars); | Espaces.jsfx-inc:7196 |
| `#` |  | plugin | commandes d'Espaces (do_Plugin_Keys) | frz_SaveAsk(slprjcur) | Espaces.jsfx-inc:7234 |
| `@` |  | plugin | commandes d'Espaces (do_Plugin_Keys) | frz_Toggle() : GM_key_take('#') ? frz_SaveAsk(slprjcur) | Espaces.jsfx-inc:7234 |
| `Tab` | Shift | plugin | onglet suivant / précédent (GM_Tab_Keys) | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui-lib-JJ-GUI.jsfx-inc:799 |
| `Tab` |  | plugin | onglet suivant / précédent (GM_Tab_Keys) | (ui_jtab_step(uix_jG_menuscr, 1); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:800 |
| `c` |  | système | commandes système (do_System_Keys) | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_System_Keys.jsfx-inc:28 |
| `g` |  | système | commandes système (do_System_Keys) | gc_run(2); | mSL_System_Keys.jsfx-inc:24 |
| `k` |  | système | commandes système (do_System_Keys) | mSL_kill_all_thread(); | mSL_System_Keys.jsfx-inc:25 |
| `l` |  | système | commandes système (do_System_Keys) | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) / 10; | mSL_System_Keys.jsfx-inc:29 |
| `m` |  | système | commandes système (do_System_Keys) | mem_walk(0); mem_show(); | mSL_System_Keys.jsfx-inc:26 |
| `n` |  | système | commandes système (do_System_Keys) | mem_walk(8); mem_show(); | mSL_System_Keys.jsfx-inc:27 |
| `o` |  | système | commandes système (do_System_Keys) | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test = 1; mSL_run_max = 1); | mSL_System_Keys.jsfx-inc:36 |
| `r` |  | système | commandes système (do_System_Keys) | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNone) ? ( | mSL_System_Keys.jsfx-inc:30 |
| `s` |  | système | commandes système (do_System_Keys) | mSL_run_test = 0; | mSL_System_Keys.jsfx-inc:37 |
| `t` |  | système | commandes système (do_System_Keys) | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = 25; | mSL_System_Keys.jsfx-inc:35 |

## Interstys

Ordre : Cmd + - + = 0 (taille d'affichage) → module sous la souris (puis ses pads) → panneau → commandes d'onglet (do_Generic_Commands) → commandes du plugin (do_Plugin_Keys) → commandes système (do_System_Keys).

| Touche | Modif. | Niveau | Module | Action | Source |
|---|---|---|---|---|---|
| `+` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `-` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK - 1); 1 | ui-lib-JJ-GUI.jsfx-inc:128 |
| `0` |  | début de trame | taille d'affichage (GM_Size_Keys) | (ui_jzoom_set(ui_jzoomDef); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:130 |
| `=` |  | début de trame | taille d'affichage (GM_Size_Keys) | ui_jzoom_set(ui_jzoomK + 1); 1 | ui-lib-JJ-GUI.jsfx-inc:129 |
| `Backspace` |  | module | ? (jg_Def) | 40 | mSL_GUI.jsfx-inc:441 |
| `Tab` |  | module | ? (jg_Def) | 35 : (k === 11) ? 1 : (k === 12) ? 100 : (k === 13) ? 2 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 1… | mSL_GUI.jsfx-inc:442 |
| `Enter` |  | module | ? (jg_Def) | 2 : (k === 14) ? 100 : (k === 15) ? 100 : (k === 16) ? 100 | mSL_GUI.jsfx-inc:442 |
| `Esc` |  | module | ? (jg_Def) | 1 : (k === 28) ? 10 | mSL_GUI.jsfx-inc:444 |
| `Space` |  | module | ? (jg_Def) | ui_jg_mframeD : (k === 33) ? ui_jg_mradiusD : (k === 34) ? ui_jg_mthickD : (k === 35) ? ui_jg_mcolD | mSL_GUI.jsfx-inc:446 |
| `Enter` |  | module | ? (jg_EnumCur) | jg_Var() : jg_Get(k); ) | mSL_GUI.jsfx-inc:1449 |
| `Enter` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The variation (the cells of the pads)\|%sStd : filled with their color\|%sFaded : their col… | mSL_GUI.jsfx-inc:1464 |
| `Esc` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The tabs bar\|%sAs the style (Classic : shown ; Soft : when the mouse comes near the top)\|… | mSL_GUI.jsfx-inc:1485 |
| `Space` |  | module | ? (jg_EnumMenu) | sprintf(#jg_mnu, "#The frame of the modules\|%sAuto : as the theme and the style (Soft : none)\|%sNone\|%sRect… | mSL_GUI.jsfx-inc:1481 |
| `Enter` |  | module | ? (jg_EnumN) | 4 : (k === 20) ? JG_NFAM : (k === 27) ? 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 … | mSL_GUI.jsfx-inc:1448 |
| `Esc` |  | module | ? (jg_EnumN) | 3 : (k === 30) ? 3 : (k === 31) ? 4 : (k === 32) ? 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1448 |
| `Space` |  | module | ? (jg_EnumN) | 4 : (k === 35) ? 4 : (k === 37) ? 1 + jg_fnN : 2; ) | mSL_GUI.jsfx-inc:1448 |
| `Backspace` |  | module | ? (jg_FlName0) | "Futura" : (k === 9) ? "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Tab` |  | module | ? (jg_FlName0) | "Geneva" : (k === 10) ? "Georgia" : (k === 11) ? "Times New Roman" | mSL_GUI.jsfx-inc:210 |
| `Enter` |  | module | ? (jg_FlName0) | "Baskerville" : (k === 14) ? "Courier New" : "Monaco"; | mSL_GUI.jsfx-inc:211 |
| `Backspace` |  | module | ? (jg_Get) | ui_jpad_fade : (k === 9) ? floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:383 |
| `Tab` |  | module | ? (jg_Get) | floor(ui_jpad_selmix * 100 + 0.5) | mSL_GUI.jsfx-inc:383 |
| `Enter` |  | module | ? (jg_Get) | ui_jvariant | mSL_GUI.jsfx-inc:384 |
| `Esc` |  | module | ? (jg_Get) | ui_jg_tabs | mSL_GUI.jsfx-inc:388 |
| `Space` |  | module | ? (jg_Get) | ui_jg_mframe : (k === 33) ? ui_jg_mradius : (k === 34) ? ui_jg_mthick : (k === 35) ? ui_jg_mcol | mSL_GUI.jsfx-inc:390 |
| `Backspace` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|30\|40\|50\|60\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1497 |
| `Tab` |  | module | ? (jg_Range) | jg_lo = 0; jg_hi = 80; strcpy(#jg_vl, "0\|10\|20\|25\|35\|50\|65\|80"); jg_vn = 8; | mSL_GUI.jsfx-inc:1498 |
| `Backspace` |  | module | ? (jg_RoleName) | "Information" : (k === 9) ? "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:472 |
| `Tab` |  | module | ? (jg_RoleName) | "Empty" : (k === 10) ? "Alert" | mSL_GUI.jsfx-inc:472 |
| `Enter` |  | module | ? (jg_RoleName) | "Off" | mSL_GUI.jsfx-inc:473 |
| `Space` |  | module | ? (jg_RoleName) | "User 1" : (k === 33) ? "User 2" : (k === 34) ? "User 3" : (k === 35) ? "User 4" : (k === 36) ? "User 5" : (k … | mSL_GUI.jsfx-inc:474 |
| `Backspace` |  | module | ? (jg_RoleSym) | jg_kRInfo | mSL_GUI.jsfx-inc:465 |
| `Tab` |  | module | ? (jg_RoleSym) | jg_kREmpty : (k === 10) ? jg_kRAlert : (k === 11) ? jg_kRMute : (k === 12) ? jg_kRSolo : (k === 13) ? jg_kROff… | mSL_GUI.jsfx-inc:466 |
| `Enter` |  | module | ? (jg_RoleSym) | jg_kROff : -1; | mSL_GUI.jsfx-inc:466 |
| `Backspace` |  | module | ? (jg_Set) | ui_jpad_fade = max(0, min(80, v)) | mSL_GUI.jsfx-inc:404 |
| `Tab` |  | module | ? (jg_Set) | ui_jpad_selmix = max(0, min(80, v)) / 100 | mSL_GUI.jsfx-inc:405 |
| `Enter` |  | module | ? (jg_Set) | ui_jvariant = max(-1, min(3, v)) | mSL_GUI.jsfx-inc:409 |
| `Esc` |  | module | ? (jg_Set) | ui_jg_tabs = max(0, min(2, v)) | mSL_GUI.jsfx-inc:423 |
| `Space` |  | module | ? (jg_Set) | ui_jg_mframe = max(0, min(3, v)) | mSL_GUI.jsfx-inc:428 |
| `Backspace` |  | module | ? (jg_ThemeName) | "Dark Red" : (k === 9) ? "Light Amber" | mSL_GUI.jsfx-inc:533 |
| `Tab` |  | module | ? (jg_ThemeName) | "Light Amber" | mSL_GUI.jsfx-inc:533 |
| `Backspace` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Enter` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Backspace` |  | module | ? (uix_jp_measure) | (k = 10); d = uix_jp_dist(t[8 * k], uix_jp_bgc); (d < uix_jp_mBg) ? (uix_jp_mBg = d; uix_jp_mBgR = k;); k += 1… | ui-lib-JJ-GUI.jsfx-inc:1548 |
| `Ctrl+A` | Cmd | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | i = 0; loop(b[crv_fN], crv_selF[i] = 1; i += 1;); | mSL_Curves.jsfx-inc:1563 |
| `a` | Cmd | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | i = 0; loop(b[crv_fN], crv_selF[i] = 1; i += 1;); | mSL_Curves.jsfx-inc:1563 |
| `d` |  | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | crv_Dump(k) | mSL_Curves.jsfx-inc:1560 |
| `h` |  | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | crv_SetSus(b, k, -2) | mSL_Curves.jsfx-inc:1561 |
| `z` |  | module | Curves (éditeurs de courbes : A ... D, Interstys A ... H) (crv_Editor) | crv_Undo(k); crv_SelClear(); ui_GFXdoNow \|= 4; | mSL_Curves.jsfx-inc:1562 |
| `d` |  | module | Effect (show_Effect_Pad) | GM_Dump(fx, its_Efx_BlkSize, sprintf(#, "Effect %d", fxn+1)) | Interstys.jsfx-inc:25690 |
| `+` |  | module | Effect : hauteur du graphique (VU meter, Limiter) (its_FxGraph_Keys) | hp[0] = max(its_FxGraphHMin, min(its_FxGraphHMax, h + its_FxGraphHStep)); | Interstys.jsfx-inc:25601 |
| `-` |  | module | Effect : hauteur du graphique (VU meter, Limiter) (its_FxGraph_Keys) | hp[0] = max(its_FxGraphHMin, min(its_FxGraphHMax, min(h, hs) - its_FxGraphHStep)); | Interstys.jsfx-inc:25604 |
| `=` |  | module | Effect : hauteur du graphique (VU meter, Limiter) (its_FxGraph_Keys) | hp[0] = max(its_FxGraphHMin, min(its_FxGraphHMax, h + its_FxGraphHStep)); | Interstys.jsfx-inc:25601 |
| `Backspace` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `b` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `f` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(1) : GM_key_take('b') ? jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `k` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `r` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `u` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgUndo() : GM_key_take('r') ? jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `v` |  | module | GUI : l'aperçu de la palette montré ou caché (show_GUI_Pad) | jg_prev = !jg_prev; ui_GFXdoNow \|= 1; | mSL_GUI.jsfx-inc:2160 |
| `d` |  | module | Line (show_Line_Pad) | GM_Dump(lcbl, its_Lin_BlkSize, sprintf(#, "Line %d", lnr+1)) | Interstys.jsfx-inc:23526 |
| `Backspace` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | (v !== 0\|v) ? (v = 0\|v) : (v = (padSettingC7fmt === 0) ? v >> 4 : 0\|(v / 10));  // backspace | mSL_show_Utilities.jsfx-inc:506 |
| `+` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + 1; | mSL_show_Utilities.jsfx-inc:502 |
| `-` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + u - 1; | mSL_show_Utilities.jsfx-inc:503 |
| `0..9` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - '0'; | mSL_show_Utilities.jsfx-inc:496 |
| `0..9` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 10 + ch - '0'; | mSL_show_Utilities.jsfx-inc:497 |
| `=` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + 1; | mSL_show_Utilities.jsfx-inc:502 |
| `A..F` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - 'A' + 10; | mSL_show_Utilities.jsfx-inc:499 |
| `X` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | padSettingC7fmt = (padSettingC7fmt === 0); | mSL_show_Utilities.jsfx-inc:501 |
| `Z` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = 0; | mSL_show_Utilities.jsfx-inc:500 |
| `_` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = v + u - 1; | mSL_show_Utilities.jsfx-inc:503 |
| `a..f` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | GM_key_take(ch); v = v * 16 + ch - 'a' + 10; | mSL_show_Utilities.jsfx-inc:498 |
| `x` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | padSettingC7fmt = (padSettingC7fmt === 0); | mSL_show_Utilities.jsfx-inc:501 |
| `z` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = 0; | mSL_show_Utilities.jsfx-inc:500 |
| `Up` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | Settings_F_Sel = (Settings_F_Sel - 1 + FlagsCount) % FlagsCount; | mSL_show_Utilities.jsfx-inc:512 |
| `Down` |  | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | Settings_F_Sel = (Settings_F_Sel + 1) % FlagsCount; | mSL_show_Utilities.jsfx-inc:511 |
| `Left` | none | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = (padSettingC7fmt === 0) ? v << 4 : v * 10; | mSL_show_Utilities.jsfx-inc:504 |
| `Right` | none | module | Processes Manager : le drapeau choisi et sa valeur (cases 9, 10) (shw_Proc_FlagKey) | v = (padSettingC7fmt === 0) ? v >> 4 : (v / 10); | mSL_show_Utilities.jsfx-inc:505 |
| `d` |  | module | Reader (show_Reader_Pad) | GM_Dump(rcbl, its_Rdr_BlkSize, sprintf(#, "Reader %d", rdr+1)) | Interstys.jsfx-inc:22484 |
| `e` |  | module | Reader (show_Reader_Pad) | RDBL[6] = (RDBL[6] + 1) % 3;  // 'e' (extent, étendue) : the length shown of the region, Full / 10 s / 1 s | Interstys.jsfx-inc:23149 |
| `i` |  | module | Reader (show_Reader_Pad) | RDBL[10] = RDBL[10] ~ its_WaveInter; ui_GFXdoNow \|= 4; | Interstys.jsfx-inc:22487 |
| `j` |  | module | Reader (show_Reader_Pad) | Rd_Set_Status(rdr, -1);  // 'j' (joue) : toggle run/pause state | Interstys.jsfx-inc:23146 |
| `d` |  | module | Writer (show_Writer_Pad) | GM_Dump(wcbl, its_Wrt_BlkSize, sprintf(#, "Writer %d", wrt+1)) | Interstys.jsfx-inc:26039 |
| `+` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | hp[0] = min(its_WaveHMax, h + its_WaveHStep); | Interstys.jsfx-inc:1722 |
| `-` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | hp[0] = max(its_WaveHMin, h - its_WaveHStep); | Interstys.jsfx-inc:1726 |
| `=` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | hp[0] = min(its_WaveHMax, h + its_WaveHStep); | Interstys.jsfx-inc:1722 |
| `v` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | fp[0] = fp[0] ~ its_WaveOver; | Interstys.jsfx-inc:1730 |
| `w` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | fp[0] = fp[0] ~ its_WaveHide; | Interstys.jsfx-inc:1719 |
| `Ctrl+C` |  | module | log système (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | Interstys.jsfx-inc:21241 |
| `Enter` |  | module | log système (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | Interstys.jsfx-inc:21221 |
| `1` |  | module | log système (show_SysLog) | box[5] = 1; | Interstys.jsfx-inc:21233 |
| `2` |  | module | log système (show_SysLog) | box[5] = 2; | Interstys.jsfx-inc:21234 |
| `3` |  | module | log système (show_SysLog) | box[5] = 3; | Interstys.jsfx-inc:21235 |
| `4` |  | module | log système (show_SysLog) | box[5] = 4; | Interstys.jsfx-inc:21236 |
| `5` |  | module | log système (show_SysLog) | box[5] = 5; | Interstys.jsfx-inc:21237 |
| `6` |  | module | log système (show_SysLog) | box[5] = 6; | Interstys.jsfx-inc:21238 |
| `7` |  | module | log système (show_SysLog) | box[5] = 7; | Interstys.jsfx-inc:21239 |
| `8` |  | module | log système (show_SysLog) | box[5] = 8; | Interstys.jsfx-inc:21240 |
| `P` |  | module | log système (show_SysLog) | sysout(box, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | Interstys.jsfx-inc:21243 |
| `j` |  | module | log système (show_SysLog) | box[7] = (box[7]+1) % box[2]; | Interstys.jsfx-inc:21226 |
| `k` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-1); | Interstys.jsfx-inc:21225 |
| `l` |  | module | log système (show_SysLog) | box[6] = max(0, box[6]-1); | Interstys.jsfx-inc:21223 |
| `m` |  | module | log système (show_SysLog) | box[6] = min(20, box[6]+1); | Interstys.jsfx-inc:21222 |
| `p` |  | module | log système (show_SysLog) | sysout(box);  // log in a text file (see mSL_show_Utilities) | Interstys.jsfx-inc:21242 |
| `t` |  | module | log système (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | Interstys.jsfx-inc:21227 |
| `z` |  | module | log système (show_SysLog) | box[7] = 0; | Interstys.jsfx-inc:21224 |
| `Up` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-10); | Interstys.jsfx-inc:21229 |
| `Down` |  | module | log système (show_SysLog) | box[7] = (box[7]+10) % box[2]; | Interstys.jsfx-inc:21230 |
| `Left` | none | module | log système (show_SysLog) | box[7] = 0; | Interstys.jsfx-inc:21231 |
| `Right` | none | module | log système (show_SysLog) | box[7] = (box[7]+100) % box[2]; | Interstys.jsfx-inc:21232 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1692 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1691 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1690 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1688 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1689 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1688 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:251 |
| `:` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 1; | mSL_Dbg_Memory.jsfx-inc:302 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:247 |
| `=` |  | module | mémoire (débogueur) (show_Memory) | // set this location as relative zero | mSL_Dbg_Memory.jsfx-inc:298 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[7] + knb * u_ms_y; | mSL_Dbg_Memory.jsfx-inc:257 |
| `c` |  | module | mémoire (débogueur) (show_Memory) | memoryBoxAdd = membox[16]; | mSL_Dbg_Memory.jsfx-inc:308 |
| `g` |  | module | mémoire (débogueur) (show_Memory) | membox[16] = memoryBoxAdd; | mSL_Dbg_Memory.jsfx-inc:311 |
| `j` |  | module | mémoire (débogueur) (show_Memory) | act = 3; | mSL_Dbg_Memory.jsfx-inc:266 |
| `k` |  | module | mémoire (débogueur) (show_Memory) | act = 4; | mSL_Dbg_Memory.jsfx-inc:269 |
| `l` |  | module | mémoire (débogueur) (show_Memory) | act = 2; | mSL_Dbg_Memory.jsfx-inc:263 |
| `m` |  | module | mémoire (débogueur) (show_Memory) | act = 1; | mSL_Dbg_Memory.jsfx-inc:260 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 4; | mSL_Dbg_Memory.jsfx-inc:254 |
| `x` |  | module | mémoire (débogueur) (show_Memory) | membox[14] = membox[14] ~ 8; | mSL_Dbg_Memory.jsfx-inc:305 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:223 |
| `Up` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 256; | mSL_Dbg_Memory.jsfx-inc:241 |
| `Up` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb; | mSL_Dbg_Memory.jsfx-inc:286 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:226 |
| `Down` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 256; | mSL_Dbg_Memory.jsfx-inc:244 |
| `Down` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb; | mSL_Dbg_Memory.jsfx-inc:289 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:229 |
| `Left` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - knb * 32; | mSL_Dbg_Memory.jsfx-inc:235 |
| `Left` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] - 1; | mSL_Dbg_Memory.jsfx-inc:292 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:232 |
| `Right` | Shift | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + knb * 32; | mSL_Dbg_Memory.jsfx-inc:238 |
| `Right` | none | module | mémoire (débogueur) (show_Memory) | membox[7] = membox[7] + 1; | mSL_Dbg_Memory.jsfx-inc:295 |
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | Interstys.jsfx-inc:30270 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | Interstys.jsfx-inc:30270 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | Interstys.jsfx-inc:30239 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | Interstys.jsfx-inc:30211 |
| `U` |  | plugin | commandes d'Interstys (do_Plugin_Keys) | gui_show_UI = gui_show_UI ? 0 : 1; | Interstys.jsfx-inc:20568 |
| `Tab` | Shift | plugin | onglet suivant / précédent (GM_Tab_Keys) | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui-lib-JJ-GUI.jsfx-inc:799 |
| `Tab` |  | plugin | onglet suivant / précédent (GM_Tab_Keys) | (ui_jtab_step(uix_jG_menuscr, 1); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:800 |
| `c` |  | système | commandes système (do_System_Keys) | mSL_Dyn_RecycleF = mSL_Dyn_RecycleF ? 0 : 1; | mSL_System_Keys.jsfx-inc:28 |
| `g` |  | système | commandes système (do_System_Keys) | gc_run(2); | mSL_System_Keys.jsfx-inc:24 |
| `k` |  | système | commandes système (do_System_Keys) | mSL_kill_all_thread(); | mSL_System_Keys.jsfx-inc:25 |
| `l` |  | système | commandes système (do_System_Keys) | mm_show_limit = ((mm_show_limit * 10 + 1) % 20) / 10; | mSL_System_Keys.jsfx-inc:29 |
| `m` |  | système | commandes système (do_System_Keys) | mem_walk(0); mem_show(); | mSL_System_Keys.jsfx-inc:26 |
| `n` |  | système | commandes système (do_System_Keys) | mem_walk(8); mem_show(); | mSL_System_Keys.jsfx-inc:27 |
| `o` |  | système | commandes système (do_System_Keys) | mSL_run_once = mSL_run_once ? 0 : (mSL_run_test = 1; mSL_run_max = 1); | mSL_System_Keys.jsfx-inc:36 |
| `r` |  | système | commandes système (do_System_Keys) | ((ent = SchedDetachHead(SchedSuspPts)) != SchedNone) ? ( | mSL_System_Keys.jsfx-inc:30 |
| `s` |  | système | commandes système (do_System_Keys) | mSL_run_test = 0; | mSL_System_Keys.jsfx-inc:37 |
| `t` |  | système | commandes système (do_System_Keys) | mSL_run_test = mSL_run_test ? 0 : 1; mSL_run_max = 25; | mSL_System_Keys.jsfx-inc:35 |

## Éditeurs de nombres

Appelés par les modules avec la touche qu'ils ont reçue (hors analyse des conflits).

| Fonction | Fichier | Touches |
|---|---|---|
| updtBNumber | Espaces.jsfx-inc | `0..9` `%` `z` `+` `=` `:` `/` `;` `.` `,` `?` `$` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` `Home` |
| updtBNumber | FilePlayer.jsfx-inc | `0..9` `%` `z` `+` `=` `:` `/` `;` `.` `,` `?` `$` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` `Home` |
| updtNumber | GamePlayer.jsfx-inc | `0..9` `%` `Home` `+` `=` `:` `/` `;` `.` `,` `?` `_` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` |
| updtBNumber | GamePlayer.jsfx-inc | `0..9` `%` `z` `+` `=` `:` `/` `-` `;` `.` `,` `?` `$` `_` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` `Home` |
| updClipNumber | GamePlayer.jsfx-inc | `0..9` `(` `)` `%` `Home` `+` `=` `:` `/` `-` `;` `,` `.` `?` `_` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` |
| updPlMdNumber | GamePlayer.jsfx-inc | `0..9` `%` `z` `Home` `+` `=` `:` `/` `-` `;` `.` `,` `?` `_` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` |
| updSpMdNumber | GamePlayer.jsfx-inc | `0..9` `%` `z` `Home` `+` `=` `:` `/` `-` `_` `n` `p` `b` `Right` `Left` `,` `;` `?` `.` `Down` `Up` `PgDn` `PgUp` |
| updGrBkNumber | GamePlayer.jsfx-inc | `0..9` `%` `Home` `+` `=` `:` `/` `-` `_` `Down` `Up` `n` `p` `b` `Right` `Left` |
| updGroupNumber | GamePlayer.jsfx-inc | `0..9` `%` `Home` `+` `=` `:` `/` `-` `Down` `PgDn` `Up` `PgUp` `n` `p` `b` `Right` `Left` |
| updGroupBnkNumber | GamePlayer.jsfx-inc | `n` `+` `=` `p` `:` `/` `-` `Right` `Left` `Up` `PgUp` `Down` `PgDn` |
| updPartNumber | GamePlayer.jsfx-inc | `0..9` `%` `Home` `+` `=` `_` `:` `/` `-` `Up` `PgUp` `Down` `PgDn` `n` `p` `b` `Right` `Left` |
| updStudPadKey | GamePlayer.jsfx-inc | `'` `(` `)` `>` `,` |
| updHPSel | GamePlayer.jsfx-inc | `0..9` `%` `+` `=` `:` `/` `d` `m` `.` `?` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` `Home` |
| updtBNumber | ScriptMaster_Utilities.jsfx-inc | `0..9` `%` `z` `+` `=` `:` `/` `;` `.` `,` `?` `$` `n` `p` `b` `Right` `Left` `Down` `Up` `PgDn` `PgUp` `Home` |
| mcon_Key | mSL_Console.jsfx-inc | `Backspace` `Del` `Left` `Right` `Home` `End` `Up` `Down` `Enter` `Ctrl+V` `Ctrl+E` `Ctrl+C` `Esc` |
