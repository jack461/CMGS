# Touches du clavier dans CMGS

*Fichier produit par `CMGS-aux/tools/keys_table.py` : ne pas le modifier à la main, relancer le script.*

Pour chaque plugin, les touches testées par le code `@gfx`, par niveau dans l'ordre où les niveaux voient la touche pendant une trame. « Modif. » : les modificateurs testés sur la même ligne (vide : non testés, la touche agit avec ou sans modificateur ; « none » : sans modificateur). L'action est le début du code exécuté. Les bibliothèques partagées (mSL_Dbg_Memory…) apparaissent dans chaque plugin qui les inclut.

## Conflits

### GamePlayer

**Commandes masquées au-dessus de certains modules (le module, qui passe avant, utilise la même touche : c'est la règle, mais à éviter pour les commandes importantes)** (20)

- `$` : commandes d'onglet (GamePlayer.jsfx-inc:18965), pas au-dessus de : Processes Manager : $ envoie la commande au script auxiliaire (cases 9, 10)
- `Backspace` : commandes d'onglet (GamePlayer.jsfx-inc:18990), pas au-dessus de : ?, GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), Processes Manager : le drapeau choisi et sa valeur (cases 9, 10)
- `Shift+Down` : largeur des colonnes (GamePlayer.jsfx-inc:27513), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (GamePlayer.jsfx-inc:27482), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (GamePlayer.jsfx-inc:27454), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:799), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (GamePlayer.jsfx-inc:27513), pas au-dessus de : mémoire (débogueur)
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

- `Shift+Down` : largeur des colonnes (mSL_Panes.jsfx-inc:1073), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (mSL_Panes.jsfx-inc:1042), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (mSL_Panes.jsfx-inc:1014), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:799), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (mSL_Panes.jsfx-inc:1073), pas au-dessus de : mémoire (débogueur)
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

- `Shift+Down` : largeur des colonnes (mSL_Panes.jsfx-inc:1073), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (mSL_Panes.jsfx-inc:1042), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (mSL_Panes.jsfx-inc:1014), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:799), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (mSL_Panes.jsfx-inc:1073), pas au-dessus de : mémoire (débogueur)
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

- `@` : commandes d'Espaces (Espaces.jsfx-inc:7162), pas au-dessus de : Space A ... D (la vue)
- `Shift+Down` : largeur des colonnes (mSL_Panes.jsfx-inc:1073), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (mSL_Panes.jsfx-inc:1042), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (mSL_Panes.jsfx-inc:1014), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:799), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (mSL_Panes.jsfx-inc:1073), pas au-dessus de : mémoire (débogueur)
- `Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:800), pas au-dessus de : ?
- `c` : commandes système (mSL_System_Keys.jsfx-inc:28), pas au-dessus de : Processes Manager : le drapeau choisi et sa valeur (cases 9, 10), Space A ... D (la vue), mémoire (débogueur)
- `g` : commandes système (mSL_System_Keys.jsfx-inc:24), pas au-dessus de : mémoire (débogueur)
- `k` : commandes système (mSL_System_Keys.jsfx-inc:25), pas au-dessus de : Edit A ... D (éditeurs de points), GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), log système, mémoire (débogueur)
- `l` : commandes système (mSL_System_Keys.jsfx-inc:29), pas au-dessus de : Conf Editor (éditeur de configurations), Edit A ... D (éditeurs de points), Space A ... D (la vue), log système, mémoire (débogueur), écran Live : boîte sous la souris
- `l` : écran Live : commandes (Espaces.jsfx-inc:7127), pas au-dessus de : écran Live : boîte sous la souris
- `m` : commandes système (mSL_System_Keys.jsfx-inc:26), pas au-dessus de : ?, Edit A ... D (éditeurs de points), MetaSurface A ... D, Sound Brush A ... D, Space A ... D (la vue), log système, mémoire (débogueur)
- `o` : commandes système (mSL_System_Keys.jsfx-inc:36), pas au-dessus de : ?, Edit A ... D (éditeurs de points)
- `r` : commandes système (mSL_System_Keys.jsfx-inc:30), pas au-dessus de : GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer), MetaSurface A ... D, Sound Brush A ... D
- `s` : commandes système (mSL_System_Keys.jsfx-inc:37), pas au-dessus de : ?, MetaSurface A ... D, Sound Brush A ... D
- `t` : commandes système (mSL_System_Keys.jsfx-inc:35), pas au-dessus de : Conf Editor (éditeur de configurations), log système

### Interstys

**Commandes masquées au-dessus de certains modules (le module, qui passe avant, utilise la même touche : c'est la règle, mais à éviter pour les commandes importantes)** (13)

- `Shift+Down` : largeur des colonnes (Interstys.jsfx-inc:29417), pas au-dessus de : mémoire (débogueur)
- `Shift+Left` : largeur des colonnes (Interstys.jsfx-inc:29386), pas au-dessus de : mémoire (débogueur)
- `Shift+Right` : largeur des colonnes (Interstys.jsfx-inc:29358), pas au-dessus de : mémoire (débogueur)
- `Shift+Tab` : onglet suivant / précédent (ui-lib-JJ-GUI.jsfx-inc:799), pas au-dessus de : ?
- `Shift+Up` : largeur des colonnes (Interstys.jsfx-inc:29417), pas au-dessus de : mémoire (débogueur)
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
| `Space` |  | module | ? (ui_jas_mtypes) | "\|<" : "\|"); (cur === k) ? strcat(#ui_jas_m, "!"); strcat(#ui_jas_m, ui_jas_cname(k, #ui_jas_t)); k += 1;) | mSL_ui_Pads.jsfx-inc:1043 |
| `Backspace` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Enter` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Backspace` |  | module | ? (uix_jp_measure) | (k = 10); d = uix_jp_dist(t[8 * k], uix_jp_bgc); (d < uix_jp_mBg) ? (uix_jp_mBg = d; uix_jp_mBgR = k;); k += 1… | ui-lib-JJ-GUI.jsfx-inc:1548 |
| `Backspace` |  | module | ? (uix_jrole_name) | "Information" : (k === 9) ? "Empty" : (k === 10) ? "Alert" | mSL_ui_Pads.jsfx-inc:713 |
| `Tab` |  | module | ? (uix_jrole_name) | "Empty" : (k === 10) ? "Alert" | mSL_ui_Pads.jsfx-inc:713 |
| `Enter` |  | module | ? (uix_jrole_name) | "Off" : "Role"; | mSL_ui_Pads.jsfx-inc:714 |
| `g` |  | module | Banks (doBanksInteract) | GM_key_take('g'); | GamePlayer.jsfx-inc:23313 |
| `g` |  | module | Banks (doBanksInteract) | BnkGrpLock(); | GamePlayer.jsfx-inc:23314 |
| `Ctrl+C` |  | module | Clips selection (show_Clips_Selection) | i = curB; loop(100,  // ^C | GamePlayer.jsfx-inc:21991 |
| `Enter` |  | module | Clips selection (show_Clips_Selection) | GvPlayCl3 = cellAlt;  // Enter : play (not Space : play / stop in REAPER) | GamePlayer.jsfx-inc:21876 |
| `Enter` |  | module | Clips selection (show_Clips_Selection) | GvPlayCl3 = cellAlt;  // Enter : play (not Space : play / stop in REAPER) | GamePlayer.jsfx-inc:21926 |
| `Ctrl+Z` |  | module | Clips selection (show_Clips_Selection) | (gmem[clInfStart+xcell] < -10000) ? ( | GamePlayer.jsfx-inc:21999 |
| `!` |  | module | Clips selection (show_Clips_Selection) | gmem[clClAlias+xcell] = 0;  // remove the alias and clear the entry | GamePlayer.jsfx-inc:21893 |
| `%` |  | module | Clips selection (show_Clips_Selection) | showClNbrs = (showClNbrs - 1 + showStates) % showStates ; | GamePlayer.jsfx-inc:21959 |
| `+` |  | module | Clips selection (show_Clips_Selection) | (gmem[clInfStart+xcell] < -10000) ? (  // validate/unvalidate all entries | GamePlayer.jsfx-inc:21946 |
| `/` |  | module | Clips selection (show_Clips_Selection) | i = curB; loop(100,  // clear all entries | GamePlayer.jsfx-inc:21938 |
| `0..9` |  | module | Clips selection (show_Clips_Selection) | GM_key_take(zzch);  // play clip with partial 1 | GamePlayer.jsfx-inc:21880 |
| `0..9` |  | module | Clips selection (show_Clips_Selection) | GM_key_take(zzch);  // play clip with partial 0 - 9 | GamePlayer.jsfx-inc:21930 |
| `:` |  | module | Clips selection (show_Clips_Selection) | gmem[clInfStart+xcell] = 0;  // clear the entry | GamePlayer.jsfx-inc:21888 |
| `=` |  | module | Clips selection (show_Clips_Selection) | (gmem[clInfStart+xcell] < -10000) ? (  // (un)validate the entry | GamePlayer.jsfx-inc:21899 |
| `A..Z` |  | module | Clips selection (show_Clips_Selection) | GM_key_take(zzch);  // play clip with partial 10 - N | GamePlayer.jsfx-inc:21934 |
| `a..z` |  | module | Clips selection (show_Clips_Selection) | GM_key_take(zzch);  // play clip with partial 10 - N | GamePlayer.jsfx-inc:21884 |
| `0xA0` |  | module | Clips selection (show_Clips_Selection) | GvPlayCl3 = cellAlt;  // alt+' '  => play | GamePlayer.jsfx-inc:21970 |
| `Up` | none | module | Clips selection (show_Clips_Selection) | slBankset = (slBankset + 1) % 10; | GamePlayer.jsfx-inc:21756 |
| `Up` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB + (cellAlt + 100 - 10) % 100; | GamePlayer.jsfx-inc:21915 |
| `Up` |  | module | Clips selection (show_Clips_Selection) | showClNbrs = (showClNbrs + 1) % showStates ; | GamePlayer.jsfx-inc:21962 |
| `Up` |  | module | Clips selection (show_Clips_Selection) | slBankset = (slBankset + 1) % 10; | GamePlayer.jsfx-inc:21983 |
| `Down` | none | module | Clips selection (show_Clips_Selection) | slBankset = (slBankset + 10 - 1) % 10; | GamePlayer.jsfx-inc:21753 |
| `Down` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB + (cellAlt + 10) % 100; | GamePlayer.jsfx-inc:21912 |
| `Down` |  | module | Clips selection (show_Clips_Selection) | showClNbrs = (showClNbrs - 1 + showStates) % showStates ; | GamePlayer.jsfx-inc:21959 |
| `Down` |  | module | Clips selection (show_Clips_Selection) | slBankset = (slBankset + 10 - 1) % 10; | GamePlayer.jsfx-inc:21980 |
| `Home` | none | module | Clips selection (show_Clips_Selection) | slBankset = slGroupNum = 0; | GamePlayer.jsfx-inc:21759 |
| `Home` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB; | GamePlayer.jsfx-inc:21918 |
| `Left` | none | module | Clips selection (show_Clips_Selection) | slGroupNum = (slGroupNum + 10 - 1) % 10; | GamePlayer.jsfx-inc:21750 |
| `Left` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB + (cellAlt + 100 - 1) % 100; | GamePlayer.jsfx-inc:21909 |
| `Left` |  | module | Clips selection (show_Clips_Selection) | slGroupNum = (slGroupNum + 10 - 1) % 10; | GamePlayer.jsfx-inc:21977 |
| `Right` | none | module | Clips selection (show_Clips_Selection) | slGroupNum = (slGroupNum + 1) % 10; | GamePlayer.jsfx-inc:21747 |
| `Right` |  | module | Clips selection (show_Clips_Selection) | cellAlt = curB + (cellAlt + 1) % 100; | GamePlayer.jsfx-inc:21906 |
| `Right` |  | module | Clips selection (show_Clips_Selection) | slGroupNum = (slGroupNum + 1) % 10; | GamePlayer.jsfx-inc:21974 |
| `Backspace` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `b` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `f` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(1) : GM_key_take('b') ? jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `k` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `r` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `u` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgUndo() : GM_key_take('r') ? jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `v` |  | module | GUI : l'aperçu de la palette montré ou caché (show_GUI_Pad) | jg_prev = !jg_prev; ui_GFXdoNow \|= 1; | mSL_GUI.jsfx-inc:2160 |
| `Up` | none | module | Generator (show_Generator) | unitbkl[2] = upla = (upla + readerCount - 8) % readerCount; | GamePlayer.jsfx-inc:20481 |
| `Down` | none | module | Generator (show_Generator) | unitbkl[2] = upla = (upla + 8) % readerCount; | GamePlayer.jsfx-inc:20475 |
| `Left` | none | module | Generator (show_Generator) | unitbkl[0] = (unitbkl[0] - 1 + 4) % 4; | GamePlayer.jsfx-inc:20467 |
| `Left` | none | module | Generator (show_Generator) | unitbkl[2] = upla = (upla + readerCount - 1) % readerCount; | GamePlayer.jsfx-inc:20478 |
| `Right` | none | module | Generator (show_Generator) | unitbkl[0] = (unitbkl[0] + 1) % 4; | GamePlayer.jsfx-inc:20464 |
| `Right` | none | module | Generator (show_Generator) | unitbkl[2] = upla = (upla + 1) % readerCount; | GamePlayer.jsfx-inc:20472 |
| `x` |  | module | LED interactive (show_jled) | led[ui_jled_status] = led[ui_jled_status] > 0.5 ? 0 : 1; | mSL_ui_Pads.jsfx-inc:118 |
| `*` |  | module | Play control (show_Play_Control) | // very slow stop all... | GamePlayer.jsfx-inc:26284 |
| `a` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypAnyClip | GamePlayer.jsfx-inc:26281 |
| `b` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypBank | GamePlayer.jsfx-inc:26280 |
| `c` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypClip | GamePlayer.jsfx-inc:26275 |
| `g` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypGroup | GamePlayer.jsfx-inc:26279 |
| `p` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypPartial | GamePlayer.jsfx-inc:26278 |
| `r` |  | module | Play control (show_Play_Control) | GvPlayTyp = GvPlayTypRange | GamePlayer.jsfx-inc:26277 |
| `s` |  | module | Play control (show_Play_Control) | GvPlayTyp = 0 | GamePlayer.jsfx-inc:26276 |
| `Left` |  | module | Play control (show_Play_Control) | GvPlayTyp = (GvPlayTyp + menuActModeCnt - 1) % menuActModeCnt | GamePlayer.jsfx-inc:26282 |
| `Right` |  | module | Play control (show_Play_Control) | GvPlayTyp = (GvPlayTyp + 1) % menuActModeCnt | GamePlayer.jsfx-inc:26283 |
| `0..9` |  | module | Play log (show_PlayLog) | // goto marker "n" | GamePlayer.jsfx-inc:24492 |
| `:` |  | module | Play log (show_PlayLog) | ivs = (jmc === 0x00) ? 10 : (jmc === 0x04) ? 60 : (jmc === 0x10) ? 300 : (jmc === 0x14) ? 1800 : 0.0001; | GamePlayer.jsfx-inc:23991 |
| `=` |  | module | Play log (show_PlayLog) | ivs = (jmc === 0x00) ? 1 : (jmc === 0x04) ? 0.1 : (jmc === 0x10) ? 0.01 : (jmc === 0x14) ? 0.001 : 0.0001; | GamePlayer.jsfx-inc:23987 |
| `a` |  | module | Play log (show_PlayLog) | parSet(p_GvAutoMd, ! paramValues[p_GvAutoMd]); | GamePlayer.jsfx-inc:24434 |
| `b` |  | module | Play log (show_PlayLog) | // unmask | GamePlayer.jsfx-inc:24010 |
| `c` |  | module | Play log (show_PlayLog) | // copy | GamePlayer.jsfx-inc:23995 |
| `d` |  | module | Play log (show_PlayLog) | // duplicate | GamePlayer.jsfx-inc:23999 |
| `e` |  | module | Play log (show_PlayLog) | playSkipSlnc = ! playSkipSlnc ; | GamePlayer.jsfx-inc:24489 |
| `f` |  | module | Play log (show_PlayLog) | (lppLoop1 === zzent) ? ( lppLoop1 = - 1; ) : | GamePlayer.jsfx-inc:24034 |
| `g` |  | module | Play log (show_PlayLog) | recOptMarkReplay = ! recOptMarkReplay ; | GamePlayer.jsfx-inc:24454 |
| `h` |  | module | Play log (show_PlayLog) | setRModeStop(); | GamePlayer.jsfx-inc:24474 |
| `i` |  | module | Play log (show_PlayLog) | // invert read direction | GamePlayer.jsfx-inc:24457 |
| `j` |  | module | Play log (show_PlayLog) | playJmpLoop = ! playJmpLoop ; | GamePlayer.jsfx-inc:24448 |
| `k` |  | module | Play log (show_PlayLog) | playAndLock ? SchedAddTask(5, 2, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:24440 |
| `l` |  | module | Play log (show_PlayLog) | playRepeatMd = ! playRepeatMd ; | GamePlayer.jsfx-inc:24451 |
| `m` |  | module | Play log (show_PlayLog) | replayUnMute = ! replayUnMute; | GamePlayer.jsfx-inc:24478 |
| `n` |  | module | Play log (show_PlayLog) | // toggle active/inactive... | GamePlayer.jsfx-inc:24016 |
| `o` |  | module | Play log (show_PlayLog) | recOptLockSnds = ! recOptLockSnds; | GamePlayer.jsfx-inc:24481 |
| `p` |  | module | Play log (show_PlayLog) | setPModeSwitch(); | GamePlayer.jsfx-inc:24427 |
| `q` |  | module | Play log (show_PlayLog) | playReeval = 1; | GamePlayer.jsfx-inc:24430 |
| `r` |  | module | Play log (show_PlayLog) | setRModeSwitch(); | GamePlayer.jsfx-inc:24437 |
| `s` |  | module | Play log (show_PlayLog) | playModeStep = ! playModeStep ; | GamePlayer.jsfx-inc:24467 |
| `t` |  | module | Play log (show_PlayLog) | recOptRecReplay = ! recOptRecReplay ; | GamePlayer.jsfx-inc:24471 |
| `u` |  | module | Play log (show_PlayLog) | playAndUnLock = ! playAndUnLock ; | GamePlayer.jsfx-inc:24444 |
| `v` |  | module | Play log (show_PlayLog) | // paste ? | GamePlayer.jsfx-inc:24052 |
| `w` |  | module | Play log (show_PlayLog) | // various play speed | GamePlayer.jsfx-inc:24462 |
| `x` |  | module | Play log (show_PlayLog) | // delete | GamePlayer.jsfx-inc:24026 |
| `y` |  | module | Play log (show_PlayLog) | da[lppEFlgs] &= -1 ~ lppEFlgInact; | GamePlayer.jsfx-inc:24039 |
| `z` |  | module | Play log (show_PlayLog) | parSet(p_GvAutoMd, 0); | GamePlayer.jsfx-inc:24484 |
| `Up` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? 10 : (jmc === 0x04) ? 60 : (jmc === 0x10) ? 300 : (jmc === 0x14) ? 1800 : 0; | GamePlayer.jsfx-inc:23981 |
| `Up` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? 10 : (jmc === 0x04) ? 60 : (jmc === 0x10) ? 300 : (jmc === 0x14) ? 1800 : 0; | GamePlayer.jsfx-inc:24503 |
| `Down` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? -10 : (jmc === 0x04) ? -60 : (jmc === 0x10) ? -300 : (jmc === 0x14) ? -1800 : 0; | GamePlayer.jsfx-inc:23984 |
| `Down` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? -10 : (jmc === 0x04) ? -60 : (jmc === 0x10) ? -300 : (jmc === 0x14) ? -1800 : 0; | GamePlayer.jsfx-inc:24506 |
| `Left` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? -1 : (jmc === 0x04) ? -0.1 : (jmc === 0x10) ? -0.01 : (jmc === 0x14) ? -0.001 : 0; | GamePlayer.jsfx-inc:23975 |
| `Left` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? -1 : (jmc === 0x04) ? -0.1 : (jmc === 0x10) ? -0.01 : (jmc === 0x14) ? -0.001 : 0; | GamePlayer.jsfx-inc:24497 |
| `Right` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? 1 : (jmc === 0x04) ? 0.1 : (jmc === 0x10) ? 0.01 : (jmc === 0x14) ? 0.001 : 0; | GamePlayer.jsfx-inc:23978 |
| `Right` |  | module | Play log (show_PlayLog) | inc = (jmc === 0x00) ? 1 : (jmc === 0x04) ? 0.1 : (jmc === 0x10) ? 0.01 : (jmc === 0x14) ? 0.001 : 0; | GamePlayer.jsfx-inc:24500 |
| `$` |  | module | Processes Manager : $ envoie la commande au script auxiliaire (cases 9, 10) (shw_ProcHostKey) | gm_AuxSend(jmc)) | GamePlayer.jsfx-inc:19677 |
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
| `+` |  | module | Sensors (show_Sensors) | MIDI_Sens_mode += 1; | GamePlayer.jsfx-inc:20847 |
| `-` |  | module | Sensors (show_Sensors) | MIDI_Sens_mode += MIDI_States_siz - 1; | GamePlayer.jsfx-inc:20850 |
| `0..9` |  | module | Sensors (show_Sensors) | GM_key_take(zzch); | GamePlayer.jsfx-inc:20853 |
| `2` |  | module | Sensors (show_Sensors) | setSensorSize(zzch) | GamePlayer.jsfx-inc:20910 |
| `3` |  | module | Sensors (show_Sensors) | setSensorSize(zzch) | GamePlayer.jsfx-inc:20910 |
| `=` |  | module | Sensors (show_Sensors) | MIDI_Sens_mode += MIDI_States_siz - 1; | GamePlayer.jsfx-inc:20850 |
| `_` |  | module | Sensors (show_Sensors) | MIDI_Sens_mode += 1; | GamePlayer.jsfx-inc:20847 |
| `!` |  | module | Units (show_Units) | SchedAddTask(5, 9, -1, -1, 2.5, 0, 0); | GamePlayer.jsfx-inc:22684 |
| `E` |  | module | Units (show_Units) | gmem[Un+RCB_State_Changed] \|= i_M_Rst; | GamePlayer.jsfx-inc:22659 |
| `E` |  | module | Units (show_Units) | gmem[Un+RCB_Cl_Flgs] = 1;  // also Lock entry (the key is already taken) | GamePlayer.jsfx-inc:22662 |
| `a` |  | module | Units (show_Units) | BplayerA[2] = rd; | GamePlayer.jsfx-inc:22643 |
| `b` |  | module | Units (show_Units) | BplayerB[2] = rd; | GamePlayer.jsfx-inc:22647 |
| `c` |  | module | Units (show_Units) | BplayerC[2] = rd; | GamePlayer.jsfx-inc:22651 |
| `d` |  | module | Units (show_Units) | BplayerD[2] = rd; | GamePlayer.jsfx-inc:22655 |
| `e` |  | module | Units (show_Units) | gmem[Un+RCB_State_Changed] \|= i_M_Rst; | GamePlayer.jsfx-inc:22659 |
| `f` |  | module | Units (show_Units) | SchedAddTask(5, 8, -1, -1, 1, 0, 0); | GamePlayer.jsfx-inc:22668 |
| `g` |  | module | Units (show_Units) | parSet(p_GvAutoMd, ! paramValues[p_GvAutoMd]); | GamePlayer.jsfx-inc:22640 |
| `h` |  | module | Units (show_Units) | SchedAddTask(5, 8, -1, -1, 0.20, 0, 0); | GamePlayer.jsfx-inc:22671 |
| `i` |  | module | Units (show_Units) | SchedAddTask(5, 9, -1, -1, 3.5, 0, 0); | GamePlayer.jsfx-inc:22687 |
| `j` |  | module | Units (show_Units) | Kbtp = cmdClMdBase + GvPlayTypGrLoop; | GamePlayer.jsfx-inc:22709 |
| `k` |  | module | Units (show_Units) | SchedAddTask(5, 7, rd, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22674 |
| `l` |  | module | Units (show_Units) | SchedAddTask(5, 1\|ActFlg1, 1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22637 |
| `m` |  | module | Units (show_Units) | SchedAddTask(5, 6, rd, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22619 |
| `n` |  | module | Units (show_Units) | lmode = ! lmode ; | GamePlayer.jsfx-inc:22690 |
| `o` |  | module | Units (show_Units) | SchedAddTask(5, 9, -1, -1, 5, 0, 0); | GamePlayer.jsfx-inc:22696 |
| `p` |  | module | Units (show_Units) | SchedAddTask(5, 9, -1, -1, 8, 0, 0); | GamePlayer.jsfx-inc:22699 |
| `q` |  | module | Units (show_Units) | qmode = ! qmode ; | GamePlayer.jsfx-inc:22693 |
| `r` |  | module | Units (show_Units) | SchedAddTask(5, 2, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22702 |
| `s` |  | module | Units (show_Units) | SchedAddTask(5, 5\|ActFlg1, rd, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22623 |
| `t` |  | module | Units (show_Units) | SchedAddTask(5, 3, rd, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22677 |
| `u` |  | module | Units (show_Units) | SchedAddTask(5, 1, 1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22634 |
| `v` |  | module | Units (show_Units) | gDispPlay = rd; | GamePlayer.jsfx-inc:22681 |
| `w` |  | module | Units (show_Units) | SchedAddTask(5, 2, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22706 |
| `z` |  | module | Units (show_Units) | SchedAddTask(5, 1\|ActFlg1, 3, -1, 0, 0, 0); | GamePlayer.jsfx-inc:22631 |
| `Ctrl+C` |  | module | log système / log utilisateur (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | GamePlayer.jsfx-inc:21049 |
| `Enter` |  | module | log système / log utilisateur (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | GamePlayer.jsfx-inc:21029 |
| `1` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 1; | GamePlayer.jsfx-inc:21041 |
| `2` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 2; | GamePlayer.jsfx-inc:21042 |
| `3` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 3; | GamePlayer.jsfx-inc:21043 |
| `4` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 4; | GamePlayer.jsfx-inc:21044 |
| `5` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 5; | GamePlayer.jsfx-inc:21045 |
| `6` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 6; | GamePlayer.jsfx-inc:21046 |
| `7` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 7; | GamePlayer.jsfx-inc:21047 |
| `8` |  | module | log système / log utilisateur (show_SysLog) | box[5] = 8; | GamePlayer.jsfx-inc:21048 |
| `P` |  | module | log système / log utilisateur (show_SysLog) | sysout(SysLogBox, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | GamePlayer.jsfx-inc:21051 |
| `j` |  | module | log système / log utilisateur (show_SysLog) | box[7] = (box[7]+1) % box[2]; | GamePlayer.jsfx-inc:21034 |
| `k` |  | module | log système / log utilisateur (show_SysLog) | box[7] = max(0, box[7]-1); | GamePlayer.jsfx-inc:21033 |
| `l` |  | module | log système / log utilisateur (show_SysLog) | box[6] = max(0, box[6]-1); | GamePlayer.jsfx-inc:21031 |
| `m` |  | module | log système / log utilisateur (show_SysLog) | box[6] = min(20, box[6]+1); | GamePlayer.jsfx-inc:21030 |
| `p` |  | module | log système / log utilisateur (show_SysLog) | sysout(SysLogBox); | GamePlayer.jsfx-inc:21050 |
| `t` |  | module | log système / log utilisateur (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | GamePlayer.jsfx-inc:21035 |
| `v` |  | module | log système / log utilisateur (show_SysLog) | ShowConfig(); | GamePlayer.jsfx-inc:21036 |
| `z` |  | module | log système / log utilisateur (show_SysLog) | box[7] = 0; | GamePlayer.jsfx-inc:21032 |
| `Up` |  | module | log système / log utilisateur (show_SysLog) | box[7] = max(0, box[7]-10); | GamePlayer.jsfx-inc:21037 |
| `Down` |  | module | log système / log utilisateur (show_SysLog) | box[7] = (box[7]+10) % box[2]; | GamePlayer.jsfx-inc:21038 |
| `Left` | none | module | log système / log utilisateur (show_SysLog) | box[7] = 0; | GamePlayer.jsfx-inc:21039 |
| `Right` | none | module | log système / log utilisateur (show_SysLog) | box[7] = (box[7]+100) % box[2]; | GamePlayer.jsfx-inc:21040 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1690 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1689 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1688 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1686 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1687 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1686 |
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
| `+` |  | module | pad Studio (show_Studio_Play_Pad) | padStGFact += max(0.1, padStGFact * 0.1); | GamePlayer.jsfx-inc:26047 |
| `-` |  | module | pad Studio (show_Studio_Play_Pad) | padStGFact = max(0, padStGFact - padStGFact * 0.1); | GamePlayer.jsfx-inc:26050 |
| `=` |  | module | pad Studio (show_Studio_Play_Pad) | padStGFact = 2; | GamePlayer.jsfx-inc:26053 |
| `+` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell + 1)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:24879 |
| `+` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = (currCpMode + 1) % 3; | GamePlayer.jsfx-inc:24939 |
| `-` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell - 1 + padDynPrstSizT)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:24882 |
| `:` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell - 1 + padDynPrstSizT)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:24882 |
| `=` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell + 1)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:24879 |
| `=` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = (currCpMode + 1) % 3; | GamePlayer.jsfx-inc:24939 |
| `A` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 2, 0) | GamePlayer.jsfx-inc:24709 |
| `E` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 10, 0) | GamePlayer.jsfx-inc:24711 |
| `I` |  | module | paramètres dynamiques (show_Dyn_pars) | interType = 1; | GamePlayer.jsfx-inc:24715 |
| `R` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 25, 0) | GamePlayer.jsfx-inc:24712 |
| `T` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 50, 0) | GamePlayer.jsfx-inc:24713 |
| `X` |  | module | paramètres dynamiques (show_Dyn_pars) | interType = 2; | GamePlayer.jsfx-inc:24722 |
| `Y` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 75, 0) | GamePlayer.jsfx-inc:24714 |
| `Z` |  | module | paramètres dynamiques (show_Dyn_pars) | DynParamModulate(0, 5, 0) | GamePlayer.jsfx-inc:24710 |
| `_` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell = (max(0, currcell - 1 + padDynPrstSizT)) % (padDynPrstSizT); | GamePlayer.jsfx-inc:24882 |
| `a` |  | module | paramètres dynamiques (show_Dyn_pars) | (currVal && (currDPars < 0)) ? (  // abend edit | GamePlayer.jsfx-inc:24921 |
| `a` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = 0; | GamePlayer.jsfx-inc:24930 |
| `c` |  | module | paramètres dynamiques (show_Dyn_pars) | // copy current currpad | GamePlayer.jsfx-inc:24854 |
| `c` |  | module | paramètres dynamiques (show_Dyn_pars) | // copy if valid | GamePlayer.jsfx-inc:24890 |
| `c` |  | module | paramètres dynamiques (show_Dyn_pars) | // copy to "65" | GamePlayer.jsfx-inc:25245 |
| `f` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_set_par(currpad, p_Dyn_Flgs1, mSL_Dyn_Flg1_def); | GamePlayer.jsfx-inc:24947 |
| `f` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_set_par(currpad, p_Dyn_Flgs2, mSL_Dyn_Flg2_def); | GamePlayer.jsfx-inc:24955 |
| `f` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_And_Mask = mSL_Dyn_Mask_def; | GamePlayer.jsfx-inc:24963 |
| `f` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_Or_Mask = mSL_Dyn_Mask_def; | GamePlayer.jsfx-inc:24971 |
| `i` |  | module | paramètres dynamiques (show_Dyn_pars) | (currVal && (currDPars < 0)) ? (  // install in clip and save right now | GamePlayer.jsfx-inc:24912 |
| `m` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = 2; | GamePlayer.jsfx-inc:24936 |
| `p` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  65; | GamePlayer.jsfx-inc:24867 |
| `p` |  | module | paramètres dynamiques (show_Dyn_pars) | currCpMode = 1; | GamePlayer.jsfx-inc:24933 |
| `q` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  66; | GamePlayer.jsfx-inc:24870 |
| `r` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  67; | GamePlayer.jsfx-inc:24873 |
| `s` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  68; | GamePlayer.jsfx-inc:24876 |
| `s` |  | module | paramètres dynamiques (show_Dyn_pars) | (currVal && (currDPars < 0)) ? (  // save right now | GamePlayer.jsfx-inc:24904 |
| `t` |  | module | paramètres dynamiques (show_Dyn_pars) | // alternate "show mode" | GamePlayer.jsfx-inc:24984 |
| `v` |  | module | paramètres dynamiques (show_Dyn_pars) | // paste to currpad | GamePlayer.jsfx-inc:24859 |
| `v` |  | module | paramètres dynamiques (show_Dyn_pars) | // paste to clip if valid | GamePlayer.jsfx-inc:24897 |
| `v` |  | module | paramètres dynamiques (show_Dyn_pars) | // paste "65" | GamePlayer.jsfx-inc:25253 |
| `x` |  | module | paramètres dynamiques (show_Dyn_pars) | // alternate "show mode" | GamePlayer.jsfx-inc:24976 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | currcell =  0; | GamePlayer.jsfx-inc:24864 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_set_par(currpad, p_Dyn_Flgs1, 0); | GamePlayer.jsfx-inc:24944 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_set_par(currpad, p_Dyn_Flgs2, 0); | GamePlayer.jsfx-inc:24952 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_And_Mask = 0; | GamePlayer.jsfx-inc:24960 |
| `z` |  | module | paramètres dynamiques (show_Dyn_pars) | dyn_Or_Mask = 0; | GamePlayer.jsfx-inc:24968 |
| `Left` |  | module | paramètres dynamiques (show_Dyn_pars) | iKPar = (iKPar + paramDynCnt - 1) % paramDynCnt; | GamePlayer.jsfx-inc:25158 |
| `Right` |  | module | paramètres dynamiques (show_Dyn_pars) | iKPar = (iKPar + 1) % paramDynCnt; | GamePlayer.jsfx-inc:25159 |
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | GamePlayer.jsfx-inc:27513 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | GamePlayer.jsfx-inc:27513 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | GamePlayer.jsfx-inc:27482 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | GamePlayer.jsfx-inc:27454 |
| `Backspace` |  | onglet | commandes d'onglet (do_Generic_Commands) | flagStopOne += 1; | GamePlayer.jsfx-inc:18990 |
| `"` |  | onglet | commandes d'onglet (do_Generic_Commands) | parSet(p_GvAutoMd, 0); | GamePlayer.jsfx-inc:18985 |
| `#` |  | onglet | commandes d'onglet (do_Generic_Commands) | ui_GFXdoNow \|= 1; ui_GFXReason = 38; | GamePlayer.jsfx-inc:18951 |
| `$` |  | onglet | commandes d'onglet (do_Generic_Commands) | setRModeRec(); | GamePlayer.jsfx-inc:18965 |
| `&` |  | onglet | commandes d'onglet (do_Generic_Commands) | setPlayMark(-1, psKPlaying, recOptMarkReplay ? psKReplaying : 0, 0); | GamePlayer.jsfx-inc:18961 |
| `'` |  | onglet | commandes d'onglet (do_Generic_Commands) | setRModeSwitch(); | GamePlayer.jsfx-inc:18972 |
| `;` |  | onglet | commandes d'onglet (do_Generic_Commands) | DynParamsReset(); | GamePlayer.jsfx-inc:18969 |
| `<` |  | onglet | commandes d'onglet (do_Generic_Commands) | switchAuto(); ui_GFXdoNow \|= 1; ui_GFXReason = 38; | GamePlayer.jsfx-inc:18944 |
| `>` |  | onglet | commandes d'onglet (do_Generic_Commands) | ui_GFXdoNow \|= 1; parSet(p_GvAutoMd, 0); | GamePlayer.jsfx-inc:18947 |
| `@` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 11\|ActFlg1, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:18955 |
| `\|` |  | onglet | commandes d'onglet (do_Generic_Commands) | // '\|' : switch to previous tabulation | GamePlayer.jsfx-inc:19006 |
| `}` |  | onglet | commandes d'onglet (do_Generic_Commands) | // switch tabulations | GamePlayer.jsfx-inc:19014 |
| `~` |  | onglet | commandes d'onglet (do_Generic_Commands) | // '~' : switch to next tabulation | GamePlayer.jsfx-inc:19010 |
| `Del` |  | onglet | commandes d'onglet (do_Generic_Commands) | studPrefDispPanes = 1 + (studPrefDispPanes % 4) ; | GamePlayer.jsfx-inc:18993 |
| `0x80` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 1\|ActFlg1, 1, -1, -1, 0, 0);  // ù '☒' ou F17 | GamePlayer.jsfx-inc:18941 |
| `0x90` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 1\|ActFlg1, 1, -1, -1, 0, 0);  // ù '☒' ou F17 | GamePlayer.jsfx-inc:18941 |
| `à` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 11\|ActFlg1, -1, -1, 0, 0, 0); | GamePlayer.jsfx-inc:18955 |
| `0xF9` |  | onglet | commandes d'onglet (do_Generic_Commands) | SchedAddTask(5, 1\|ActFlg1, 1, -1, -1, 0, 0);  // ù '☒' ou F17 | GamePlayer.jsfx-inc:18941 |
| `0x42A` |  | onglet | commandes d'onglet (do_Generic_Commands) | // '~' : switch to next tabulation | GamePlayer.jsfx-inc:19010 |
| `Del` |  | onglet | commandes d'onglet (do_Generic_Commands) | // clearCmd(); | GamePlayer.jsfx-inc:18936 |
| `End` |  | onglet | commandes d'onglet (do_Generic_Commands) | Kbtp = cmdClMdBase + GvPlayTypGrLoop; | GamePlayer.jsfx-inc:18982 |
| `F10` |  | onglet | commandes d'onglet (do_Generic_Commands) | // switch tabulations | GamePlayer.jsfx-inc:19014 |
| `F11` |  | onglet | commandes d'onglet (do_Generic_Commands) | uix_switch += 1; | GamePlayer.jsfx-inc:18998 |
| `F12` |  | onglet | commandes d'onglet (do_Generic_Commands) | studPrefDispPanes = 1 + (studPrefDispPanes % 4) ; | GamePlayer.jsfx-inc:18993 |
| `Tab` | Shift | plugin | onglet suivant / précédent (GM_Tab_Keys) | ui_jtab_step(uix_jG_menuscr, -1); 1 | ui-lib-JJ-GUI.jsfx-inc:799 |
| `Tab` |  | plugin | onglet suivant / précédent (GM_Tab_Keys) | (ui_jtab_step(uix_jG_menuscr, 1); 1) : 0; | ui-lib-JJ-GUI.jsfx-inc:800 |
| `a` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 0 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25881 |
| `c` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispClip; | GamePlayer.jsfx-inc:25902 |
| `d` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 10 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25891 |
| `e` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 2 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25883 |
| `f` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 11 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25892 |
| `g` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 12 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25893 |
| `h` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 13 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25894 |
| `i` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 7 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25888 |
| `j` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 14 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25895 |
| `k` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 15 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25896 |
| `l` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispRng; | GamePlayer.jsfx-inc:25900 |
| `m` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispErr; | GamePlayer.jsfx-inc:25901 |
| `q` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 8 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25889 |
| `r` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 3 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25884 |
| `s` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 9 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25890 |
| `t` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 4 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25885 |
| `u` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 6 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25887 |
| `v` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispGrp; | GamePlayer.jsfx-inc:25898 |
| `w` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispPar; | GamePlayer.jsfx-inc:25897 |
| `x` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | StdnumLastM = lastTime; StdnumUnchkd = padStDispGBk; | GamePlayer.jsfx-inc:25899 |
| `y` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 5 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25886 |
| `z` |  | pad Studio | pad Studio : jeu au clavier (aussi au survol du pad) (do_StudioPadKeyboard) | Kbtp = cmdPadBase + 1 \| FLdoForcePlay; | GamePlayer.jsfx-inc:25882 |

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
| `+` |  | module | File Player Status (do_local_Control) | gfx_col_width = min(560, gfx_col_width + 10) ; | FilePlayer.jsfx-inc:7337 |
| `-` |  | module | File Player Status (do_local_Control) | gfx_col_width = max(260, gfx_col_width - 10) ; | FilePlayer.jsfx-inc:7338 |
| `=` |  | module | File Player Status (do_local_Control) | gfx_col_width = gfx_col_def_width ; | FilePlayer.jsfx-inc:7339 |
| `A` |  | module | File Player Status (do_local_Control) | info_config(0, 4, 5, 6, 7, 8, 1, 2, 3, 9, 10, 11); | FilePlayer.jsfx-inc:7335 |
| `Z` |  | module | File Player Status (do_local_Control) | info_config(0, 1, 2, 3); | FilePlayer.jsfx-inc:7336 |
| `a` |  | module | File Player Status (do_local_Control) | nbligMax = min(glIsizCnt, nbligMax+1) ; | FilePlayer.jsfx-inc:7340 |
| `s` |  | module | File Player Status (do_local_Control) | nbligMax = max(1, nbligMax-1); memset(glIsizTab, 0, glIsizCnt); | FilePlayer.jsfx-inc:7341 |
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
| `Ctrl+C` |  | module | log système (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | FilePlayer.jsfx-inc:7547 |
| `Enter` |  | module | log système (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | FilePlayer.jsfx-inc:7527 |
| `1` |  | module | log système (show_SysLog) | box[5] = 1; | FilePlayer.jsfx-inc:7539 |
| `2` |  | module | log système (show_SysLog) | box[5] = 2; | FilePlayer.jsfx-inc:7540 |
| `3` |  | module | log système (show_SysLog) | box[5] = 3; | FilePlayer.jsfx-inc:7541 |
| `4` |  | module | log système (show_SysLog) | box[5] = 4; | FilePlayer.jsfx-inc:7542 |
| `5` |  | module | log système (show_SysLog) | box[5] = 5; | FilePlayer.jsfx-inc:7543 |
| `6` |  | module | log système (show_SysLog) | box[5] = 6; | FilePlayer.jsfx-inc:7544 |
| `7` |  | module | log système (show_SysLog) | box[5] = 7; | FilePlayer.jsfx-inc:7545 |
| `8` |  | module | log système (show_SysLog) | box[5] = 8; | FilePlayer.jsfx-inc:7546 |
| `P` |  | module | log système (show_SysLog) | sysout(box, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | FilePlayer.jsfx-inc:7549 |
| `j` |  | module | log système (show_SysLog) | box[7] = (box[7]+1) % box[2]; | FilePlayer.jsfx-inc:7532 |
| `k` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-1); | FilePlayer.jsfx-inc:7531 |
| `l` |  | module | log système (show_SysLog) | box[6] = max(0, box[6]-1); | FilePlayer.jsfx-inc:7529 |
| `m` |  | module | log système (show_SysLog) | box[6] = min(20, box[6]+1); | FilePlayer.jsfx-inc:7528 |
| `p` |  | module | log système (show_SysLog) | sysout(box);  // log in a text file (see mSL_show_Utilities) | FilePlayer.jsfx-inc:7548 |
| `t` |  | module | log système (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | FilePlayer.jsfx-inc:7533 |
| `z` |  | module | log système (show_SysLog) | box[7] = 0; | FilePlayer.jsfx-inc:7530 |
| `Up` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-10); | FilePlayer.jsfx-inc:7535 |
| `Down` |  | module | log système (show_SysLog) | box[7] = (box[7]+10) % box[2]; | FilePlayer.jsfx-inc:7536 |
| `Left` | none | module | log système (show_SysLog) | box[7] = 0; | FilePlayer.jsfx-inc:7537 |
| `Right` | none | module | log système (show_SysLog) | box[7] = (box[7]+100) % box[2]; | FilePlayer.jsfx-inc:7538 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1690 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1689 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1688 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1686 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1687 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1686 |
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
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:1073 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:1073 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:1042 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:1014 |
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
| `Ctrl+C` |  | module | log système (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | ScriptMaster.jsfx-inc:2734 |
| `Enter` |  | module | log système (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | ScriptMaster.jsfx-inc:2714 |
| `1` |  | module | log système (show_SysLog) | box[5] = 1; | ScriptMaster.jsfx-inc:2726 |
| `2` |  | module | log système (show_SysLog) | box[5] = 2; | ScriptMaster.jsfx-inc:2727 |
| `3` |  | module | log système (show_SysLog) | box[5] = 3; | ScriptMaster.jsfx-inc:2728 |
| `4` |  | module | log système (show_SysLog) | box[5] = 4; | ScriptMaster.jsfx-inc:2729 |
| `5` |  | module | log système (show_SysLog) | box[5] = 5; | ScriptMaster.jsfx-inc:2730 |
| `6` |  | module | log système (show_SysLog) | box[5] = 6; | ScriptMaster.jsfx-inc:2731 |
| `7` |  | module | log système (show_SysLog) | box[5] = 7; | ScriptMaster.jsfx-inc:2732 |
| `8` |  | module | log système (show_SysLog) | box[5] = 8; | ScriptMaster.jsfx-inc:2733 |
| `P` |  | module | log système (show_SysLog) | sysout(box, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | ScriptMaster.jsfx-inc:2736 |
| `j` |  | module | log système (show_SysLog) | box[7] = (box[7]+1) % box[2]; | ScriptMaster.jsfx-inc:2719 |
| `k` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-1); | ScriptMaster.jsfx-inc:2718 |
| `l` |  | module | log système (show_SysLog) | box[6] = max(0, box[6]-1); | ScriptMaster.jsfx-inc:2716 |
| `m` |  | module | log système (show_SysLog) | box[6] = min(20, box[6]+1); | ScriptMaster.jsfx-inc:2715 |
| `p` |  | module | log système (show_SysLog) | sysout(box);  // log in a text file (see mSL_show_Utilities) | ScriptMaster.jsfx-inc:2735 |
| `t` |  | module | log système (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | ScriptMaster.jsfx-inc:2720 |
| `z` |  | module | log système (show_SysLog) | box[7] = 0; | ScriptMaster.jsfx-inc:2717 |
| `Up` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-10); | ScriptMaster.jsfx-inc:2722 |
| `Down` |  | module | log système (show_SysLog) | box[7] = (box[7]+10) % box[2]; | ScriptMaster.jsfx-inc:2723 |
| `Left` | none | module | log système (show_SysLog) | box[7] = 0; | ScriptMaster.jsfx-inc:2724 |
| `Right` | none | module | log système (show_SysLog) | box[7] = (box[7]+100) % box[2]; | ScriptMaster.jsfx-inc:2725 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1690 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1689 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1688 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1686 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1687 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1686 |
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
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:1073 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:1073 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:1042 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:1014 |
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
| `Ctrl+C..Ctrl+E` |  | module | ? (ce_OpsDo) | ce_Normalize(k - 3) | Espaces-ConfEditor.jsfx-inc:1259 |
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
| `+` |  | module | ? (ms_ZoomKeys) | ms_ZoomSet(v, ms_ZoomGet(v) * 1.25); 1 | Espaces-MetaSurface.jsfx-inc:546 |
| `-` |  | module | ? (ms_ZoomKeys) | ms_ZoomSet(v, ms_ZoomGet(v) / 1.25); 1 | Espaces-MetaSurface.jsfx-inc:547 |
| `=` |  | module | ? (ms_ZoomKeys) | (ms_ZoomSet(v, 1); 1) : 0; | Espaces-MetaSurface.jsfx-inc:548 |
| `m` |  | module | ? (show_Projector_Pad) | sx_StatTog(p - 1, prx__statmute); ui_GFXdoNow \|= 4; | Espaces-Projectors.jsfx-inc:775 |
| `o` |  | module | ? (show_Projector_Pad) | prv_PwToggle(p); ui_GFXdoNow \|= 4; | Espaces-Projectors.jsfx-inc:777 |
| `s` |  | module | ? (show_Projector_Pad) | sx_StatTog(p - 1, prx__statsolo); ui_GFXdoNow \|= 4; | Espaces-Projectors.jsfx-inc:776 |
| `Backspace` |  | module | ? (show_Scenes_Pad) | scn_Set(hk, 0); ui_GFXdoNow \|= 4;  // (Backspace : the item under the mouse emptied) | Espaces-Scenes.jsfx-inc:550 |
| `Backspace` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Enter` |  | module | ? (uix_jp_make) | uix_jp_lch(c) : uix_jp_role(4); uix_jp_modes(t + JP_UB, k, 0); k += 1;)  // (13 Off : the text of the theme) | ui-lib-JJ-GUI.jsfx-inc:1601 |
| `Backspace` |  | module | ? (uix_jp_measure) | (k = 10); d = uix_jp_dist(t[8 * k], uix_jp_bgc); (d < uix_jp_mBg) ? (uix_jp_mBg = d; uix_jp_mBgR = k;); k += 1… | ui-lib-JJ-GUI.jsfx-inc:1548 |
| `Backspace` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_RRemove(); ui_GFXdoNow \|= 4;  // (2026-12-08 : Backspace, Remove from the ring) | Espaces-ConfEditor.jsfx-inc:2670 |
| `+` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_Keep(); ce_Set(ce_row, ce_col, ce_Wt(ce_row, ce_col) + 1); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2667 |
| `-` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | (ce_Wt(ce_row, ce_col) > 0) ? (ce_Keep(); ce_Set(ce_row, ce_col, ce_Wt(ce_row, ce_col) - 1);); ui_GFXdoNow \|=… | Espaces-ConfEditor.jsfx-inc:2668 |
| `<` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_mode = !ce_mode; ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2663 |
| `=` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_Keep(); ce_Set(ce_row, ce_col, ce_Wt(ce_row, ce_col) + 1); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2667 |
| `>` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_pres = (ce_pres + 1) % 6; ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2662 |
| `V` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_SetView3(s3d_ViewNext(ce_ViewK3(), -1)); ui_GFXdoNow \|= 4;  // (2026-12-03 : the previous view) | Espaces-ConfEditor.jsfx-inc:2661 |
| `a` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_mode = !ce_mode; ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2663 |
| `e` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | (ce_Wt(ce_row, ce_col) > 0) ? (ce_Keep(); ce_Set(ce_row, ce_col, 0);); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2669 |
| `l` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_Level3(); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2659 |
| `t` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_opt = ce_opt ~ ce_oTilt; ui_GFXdoNow \|= 4;  // (2026-12-08 : the matrix tilted) | Espaces-ConfEditor.jsfx-inc:2665 |
| `v` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_SetView3(s3d_ViewNext(ce_ViewK3(), 1)); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2660 |
| `v` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_opt = ce_opt ~ ce_oNo3D; ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2664 |
| `z` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | ce_Undo(); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2666 |
| `Up` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | 3 : GM_key_take('down') ? 4 : 0; | Espaces-ConfEditor.jsfx-inc:2673 |
| `Del` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | (ce_Wt(ce_row, ce_col) > 0) ? (ce_Keep(); ce_Set(ce_row, ce_col, 0);); ui_GFXdoNow \|= 4; | Espaces-ConfEditor.jsfx-inc:2669 |
| `Down` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | 4 : 0; | Espaces-ConfEditor.jsfx-inc:2673 |
| `Left` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | 1 : GM_key_take('rght') ? 2 : GM_key_take('up') ? 3 : GM_key_take('down') ? 4 : 0; | Espaces-ConfEditor.jsfx-inc:2673 |
| `Right` |  | module | Conf Editor (éditeur de configurations) (show_ConfEditor_Pad) | 2 : GM_key_take('up') ? 3 : GM_key_take('down') ? 4 : 0; | Espaces-ConfEditor.jsfx-inc:2673 |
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
| `Backspace` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 4; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3028 |
| `Enter` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 1; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3025 |
| `Space` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_RoomKey(); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2987 |
| `<` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_MStep(1); ui_GFXdoNow \|= 4;  // (2026-12-07 : Path, Trajectory, Sources, Head ; 2026-12-09 : Room first) | Espaces-Space3D.jsfx-inc:2984 |
| `>` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_PresSet((s3d_PresCur() + 1) % 6); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2988 |
| `?` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_hlpSide = (sx_hlpSide + 1) % 3; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3029 |
| `@` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_LvSet(v, sx_LvMode(v) + 1); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3016 |
| `A` |  | module | Space A ... D (la vue) (show_Space_Pad) | 0 : GM_key_take_in('B') ? 1 : GM_key_take_in('C') ? 2 : GM_key_take_in('D') ? 3 | Espaces-Space3D.jsfx-inc:3044 |
| `B` |  | module | Space A ... D (la vue) (show_Space_Pad) | 1 : GM_key_take_in('C') ? 2 : GM_key_take_in('D') ? 3 | Espaces-Space3D.jsfx-inc:3044 |
| `C` |  | module | Space A ... D (la vue) (show_Space_Pad) | 2 : GM_key_take_in('D') ? 3 | Espaces-Space3D.jsfx-inc:3044 |
| `D` |  | module | Space A ... D (la vue) (show_Space_Pad) | 3 | Espaces-Space3D.jsfx-inc:3044 |
| `E` |  | module | Space A ... D (la vue) (show_Space_Pad) | 4 : GM_key_take_in('F') ? 5 : GM_key_take_in('G') ? 6 : GM_key_take_in('H') ? 7 : -1; | Espaces-Space3D.jsfx-inc:3045 |
| `F` |  | module | Space A ... D (la vue) (show_Space_Pad) | 5 : GM_key_take_in('G') ? 6 : GM_key_take_in('H') ? 7 : -1; | Espaces-Space3D.jsfx-inc:3045 |
| `G` |  | module | Space A ... D (la vue) (show_Space_Pad) | 6 : GM_key_take_in('H') ? 7 : -1; | Espaces-Space3D.jsfx-inc:3045 |
| `H` |  | module | Space A ... D (la vue) (show_Space_Pad) | 7 : -1; | Espaces-Space3D.jsfx-inc:3045 |
| `I` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 6; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3034 |
| `J` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 3; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3027 |
| `L` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oLevels; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3001 |
| `N` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oInfos; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3002 |
| `O` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oHideSpk; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3000 |
| `P` |  | module | Space A ... D (la vue) (show_Space_Pad) | (s3d_mtarget === 2) ? (i = sx_plc; sx_MSet(0); sx_pFoc = max(0, min(SP_NT - 1, i));) : | Espaces-Space3D.jsfx-inc:3049 |
| `R` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_RoomKey(); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2987 |
| `S` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oHideSrc; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2996 |
| `T` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_pFoc = -1; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3053 |
| `V` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_StepView(-1); ui_GFXdoNow \|= 4;  // (2026-12-03 : Shift + v, the previous view) | Espaces-Space3D.jsfx-inc:3005 |
| `X` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_tmask = sx_tmask ? 0 : sx_ChainBits(); ui_GFXdoNow \|= 4;  // (2026-12-07) | Espaces-Space3D.jsfx-inc:2993 |
| `Z` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_homeRq = 1; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3021 |
| `a` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_anim = !sx_anim; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3010 |
| `b` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_selD = -1; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2982 |
| `c` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_panx = s3d_pany = 0; s3d_ViewGo(s3d_camId, s3d_az, s3d_el, s3d_Dist3D, s3d_roll); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3013 |
| `d` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oGains; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2999 |
| `e` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oEdTrj; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3017 |
| `f` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_selD = 1; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2983 |
| `h` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_style = !s3d_style; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2980 |
| `i` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 5; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3033 |
| `j` |  | module | Space A ... D (la vue) (show_Space_Pad) | lsn_ringRq = 2; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3026 |
| `l` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_level(); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3009 |
| `m` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_OpSet(pk, (sx_OpMode(pk) === 2) ? 0 : 2); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3012 |
| `p` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oHidePth; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2991 |
| `v` |  | module | Space A ... D (la vue) (show_Space_Pad) | sx_StepView(1); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3004 |
| `w` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oClamp; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3003 |
| `x` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_opt = s3d_opt ~ s3d_oTraj; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:2990 |
| `z` |  | module | Space A ... D (la vue) (show_Space_Pad) | s3d_xflat = !s3d_xflat; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3020 |
| `Up` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_pany -= 0.02 * h; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3037 |
| `End` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_ViewGo(s3d_camId, s3d_az, s3d_el, s3d_Dist3D, s3d_roll); ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3040 |
| `Down` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_pany += 0.02 * h; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3038 |
| `Home` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_panx = s3d_pany = 0; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3039 |
| `Left` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_panx -= 0.02 * w; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3035 |
| `Right` | none | module | Space A ... D (la vue) (show_Space_Pad) | s3d_panx += 0.02 * w; ui_GFXdoNow \|= 4; | Espaces-Space3D.jsfx-inc:3036 |
| `Ctrl+C` |  | module | log système (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | Espaces.jsfx-inc:7606 |
| `Enter` |  | module | log système (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | Espaces.jsfx-inc:7586 |
| `1` |  | module | log système (show_SysLog) | box[5] = 1; | Espaces.jsfx-inc:7598 |
| `2` |  | module | log système (show_SysLog) | box[5] = 2; | Espaces.jsfx-inc:7599 |
| `3` |  | module | log système (show_SysLog) | box[5] = 3; | Espaces.jsfx-inc:7600 |
| `4` |  | module | log système (show_SysLog) | box[5] = 4; | Espaces.jsfx-inc:7601 |
| `5` |  | module | log système (show_SysLog) | box[5] = 5; | Espaces.jsfx-inc:7602 |
| `6` |  | module | log système (show_SysLog) | box[5] = 6; | Espaces.jsfx-inc:7603 |
| `7` |  | module | log système (show_SysLog) | box[5] = 7; | Espaces.jsfx-inc:7604 |
| `8` |  | module | log système (show_SysLog) | box[5] = 8; | Espaces.jsfx-inc:7605 |
| `P` |  | module | log système (show_SysLog) | sysout(box, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | Espaces.jsfx-inc:7608 |
| `j` |  | module | log système (show_SysLog) | box[7] = (box[7]+1) % box[2]; | Espaces.jsfx-inc:7591 |
| `k` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-1); | Espaces.jsfx-inc:7590 |
| `l` |  | module | log système (show_SysLog) | box[6] = max(0, box[6]-1); | Espaces.jsfx-inc:7588 |
| `m` |  | module | log système (show_SysLog) | box[6] = min(20, box[6]+1); | Espaces.jsfx-inc:7587 |
| `p` |  | module | log système (show_SysLog) | sysout(box);  // log in a text file (see mSL_show_Utilities) | Espaces.jsfx-inc:7607 |
| `t` |  | module | log système (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | Espaces.jsfx-inc:7592 |
| `z` |  | module | log système (show_SysLog) | box[7] = 0; | Espaces.jsfx-inc:7589 |
| `Up` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-10); | Espaces.jsfx-inc:7594 |
| `Down` |  | module | log système (show_SysLog) | box[7] = (box[7]+10) % box[2]; | Espaces.jsfx-inc:7595 |
| `Left` | none | module | log système (show_SysLog) | box[7] = 0; | Espaces.jsfx-inc:7596 |
| `Right` | none | module | log système (show_SysLog) | box[7] = (box[7]+100) % box[2]; | Espaces.jsfx-inc:7597 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1690 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1689 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1688 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1686 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1687 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1686 |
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
| `$` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_opt = s3d_opt ~ s3d_oLevels; | Espaces.jsfx-inc:8046 |
| `%` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_opt = s3d_opt ~ s3d_oGains; | Espaces.jsfx-inc:8049 |
| `,` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_ViewStop(5); s3d_dist = min(12, s3d_dist * 1.02); | Espaces.jsfx-inc:8032 |
| `/` |  | module | écran Live : boîte sous la souris (mouse_hover) | sx_lbg = !sx_lbg; | Espaces.jsfx-inc:8052 |
| `:` |  | module | écran Live : boîte sous la souris (mouse_hover) | HP_Dr_updsize(mh_cur_box, max(10, floor(mh_cur_box[bx_sfact]  * 0.96))); | Espaces.jsfx-inc:8024 |
| `;` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_ViewStop(5); s3d_dist = max(1.8, s3d_dist * 0.98); | Espaces.jsfx-inc:8029 |
| `=` |  | module | écran Live : boîte sous la souris (mouse_hover) | HP_Dr_updsize(mh_cur_box, max(mh_cur_box[bx_sfact] + 1, ceil(mh_cur_box[bx_sfact]  * 1.04))); | Espaces.jsfx-inc:8021 |
| `>` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_PresSet((s3d_PresCur() + 1) % 6); | Espaces.jsfx-inc:8043 |
| `?` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_camId = 5; sx_SetView((sx_view + 1) % 4); | Espaces.jsfx-inc:8035 |
| `l` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_basis(); s3d_LevelStart(5);  // (2026-12-09, the user : l, until then a, in all the 3D views) | Espaces.jsfx-inc:8039 |
| `Up` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_el += 0.05; | Espaces.jsfx-inc:8059 |
| `Down` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_el -= 0.05; | Espaces.jsfx-inc:8062 |
| `Home` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_camId = 5; sx_GoView(sx_view, s3d_Dist3D); | Espaces.jsfx-inc:8055 |
| `Left` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_az -= 0.05; | Espaces.jsfx-inc:8065 |
| `Right` |  | module | écran Live : boîte sous la souris (mouse_hover) | s3d_az += 0.05; | Espaces.jsfx-inc:8068 |
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:1073 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | mSL_Panes.jsfx-inc:1073 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:1042 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | mSL_Panes.jsfx-inc:1014 |
| `-` |  | onglet | écran Live : commandes (do_live_actions) | check_graph = 1 - check_graph; | Espaces.jsfx-inc:7142 |
| `.` |  | onglet | écran Live : commandes (do_live_actions) | mk_display_box(1, "*", 1, -1, 180); | Espaces.jsfx-inc:7145 |
| `C` |  | onglet | écran Live : commandes (do_live_actions) | coloriterate = coloriterate ? 0: 1; | Espaces.jsfx-inc:7090 |
| `a` |  | onglet | écran Live : commandes (do_live_actions) | wrefresh = 1; | Espaces.jsfx-inc:7083 |
| `b` |  | onglet | écran Live : commandes (do_live_actions) | perform_action(7, 0, actpars); | Espaces.jsfx-inc:7121 |
| `c` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1; | Espaces.jsfx-inc:7086 |
| `g` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1; | Espaces.jsfx-inc:7078 |
| `i` |  | onglet | écran Live : commandes (do_live_actions) | HP_Box_Show(-1); | Espaces.jsfx-inc:7139 |
| `j` |  | onglet | écran Live : commandes (do_live_actions) | HP_ViewN = (HP_ViewN + 1) % 4; | Espaces.jsfx-inc:7134 |
| `k` |  | onglet | écran Live : commandes (do_live_actions) | statkeyd = statkeyd ? 0 : 1; | Espaces.jsfx-inc:7106 |
| `l` |  | onglet | écran Live : commandes (do_live_actions) | // Clear non permanent boxes | Espaces.jsfx-inc:7127 |
| `m` |  | onglet | écran Live : commandes (do_live_actions) | show_mouse = 1 - show_mouse; | Espaces.jsfx-inc:7099 |
| `p` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1; | Espaces.jsfx-inc:7117 |
| `r` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = 1; | Espaces.jsfx-inc:7102 |
| `t` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1; | Espaces.jsfx-inc:7109 |
| `u` |  | onglet | écran Live : commandes (do_live_actions) | actpars[0] = -1;  // next tabulation (Tab, Shift + Tab : see do_Plugin_Keys) | Espaces.jsfx-inc:7113 |
| `v` |  | onglet | écran Live : commandes (do_live_actions) | show_used = 1 - show_used; | Espaces.jsfx-inc:7096 |
| `w` |  | onglet | écran Live : commandes (do_live_actions) | perform_action(8, 0, actpars); | Espaces.jsfx-inc:7131 |
| `x` |  | onglet | écran Live : commandes (do_live_actions) | wrefresh = 3; | Espaces.jsfx-inc:7093 |
| `z` |  | onglet | écran Live : commandes (do_live_actions) | perform_action(10, 0, actpars); | Espaces.jsfx-inc:7124 |
| `#` |  | plugin | commandes d'Espaces (do_Plugin_Keys) | frz_SaveAsk(slprjcur) | Espaces.jsfx-inc:7162 |
| `@` |  | plugin | commandes d'Espaces (do_Plugin_Keys) | frz_Toggle() : GM_key_take('#') ? frz_SaveAsk(slprjcur) | Espaces.jsfx-inc:7162 |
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
| `d` |  | module | Effect (show_Effect_Pad) | GM_Dump(fx, its_Efx_BlkSize, sprintf(#, "Effect %d", fxn+1)) | Interstys.jsfx-inc:24870 |
| `+` |  | module | Effect : hauteur du graphique (VU meter, Limiter) (its_FxGraph_Keys) | hp[0] = max(its_FxGraphHMin, min(its_FxGraphHMax, h + its_FxGraphHStep)); | Interstys.jsfx-inc:24781 |
| `-` |  | module | Effect : hauteur du graphique (VU meter, Limiter) (its_FxGraph_Keys) | hp[0] = max(its_FxGraphHMin, min(its_FxGraphHMax, min(h, hs) - its_FxGraphHStep)); | Interstys.jsfx-inc:24784 |
| `=` |  | module | Effect : hauteur du graphique (VU meter, Limiter) (its_FxGraph_Keys) | hp[0] = max(its_FxGraphHMin, min(its_FxGraphHMax, h + its_FxGraphHStep)); | Interstys.jsfx-inc:24781 |
| `Backspace` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `b` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `f` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgStep(1) : GM_key_take('b') ? jg_RgStep(-1) : GM_key_take('k') ? jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `k` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgSave() | mSL_GUI.jsfx-inc:706 |
| `r` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `u` |  | module | GUI : l'anneau des aspects (f, b suivant, précédent ; k garder ; u réafficher ; r remplacer ; Backspace supprimer) (jg_RgKeys) | jg_RgUndo() : GM_key_take('r') ? jg_RgReplace() : GM_key_take(8) ? jg_RgSuppress() | mSL_GUI.jsfx-inc:707 |
| `v` |  | module | GUI : l'aperçu de la palette montré ou caché (show_GUI_Pad) | jg_prev = !jg_prev; ui_GFXdoNow \|= 1; | mSL_GUI.jsfx-inc:2160 |
| `d` |  | module | Line (show_Line_Pad) | GM_Dump(lcbl, its_Lin_BlkSize, sprintf(#, "Line %d", lnr+1)) | Interstys.jsfx-inc:22867 |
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
| `d` |  | module | Reader (show_Reader_Pad) | GM_Dump(rcbl, its_Rdr_BlkSize, sprintf(#, "Reader %d", rdr+1)) | Interstys.jsfx-inc:21825 |
| `e` |  | module | Reader (show_Reader_Pad) | RDBL[6] = (RDBL[6] + 1) % 3;  // 'e' (extent, étendue) : the length shown of the region, Full / 10 s / 1 s | Interstys.jsfx-inc:22490 |
| `i` |  | module | Reader (show_Reader_Pad) | RDBL[10] = RDBL[10] ~ its_WaveInter; ui_GFXdoNow \|= 4; | Interstys.jsfx-inc:21828 |
| `j` |  | module | Reader (show_Reader_Pad) | Rd_Set_Status(rdr, -1);  // 'j' (joue) : toggle run/pause state | Interstys.jsfx-inc:22487 |
| `d` |  | module | Writer (show_Writer_Pad) | GM_Dump(wcbl, its_Wrt_BlkSize, sprintf(#, "Writer %d", wrt+1)) | Interstys.jsfx-inc:25219 |
| `+` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | hp[0] = min(its_WaveHMax, h + its_WaveHStep); | Interstys.jsfx-inc:1704 |
| `-` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | hp[0] = max(its_WaveHMin, h - its_WaveHStep); | Interstys.jsfx-inc:1708 |
| `=` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | hp[0] = min(its_WaveHMax, h + its_WaveHStep); | Interstys.jsfx-inc:1704 |
| `v` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | fp[0] = fp[0] ~ its_WaveOver; | Interstys.jsfx-inc:1712 |
| `w` |  | module | forme d'onde (Line, Reader, Writer) (its_Wave_Keys) | fp[0] = fp[0] ~ its_WaveHide; | Interstys.jsfx-inc:1701 |
| `Ctrl+C` |  | module | log système (show_SysLog) | lsel_CopySel(lst)  // (2026-12-07) Cmd+C : the lines selected, into the clipboard | Interstys.jsfx-inc:20582 |
| `Enter` |  | module | log système (show_SysLog) | mSL_log(box, " ");  // Enter : a blank line (not Space : play / stop in REAPER) | Interstys.jsfx-inc:20562 |
| `1` |  | module | log système (show_SysLog) | box[5] = 1; | Interstys.jsfx-inc:20574 |
| `2` |  | module | log système (show_SysLog) | box[5] = 2; | Interstys.jsfx-inc:20575 |
| `3` |  | module | log système (show_SysLog) | box[5] = 3; | Interstys.jsfx-inc:20576 |
| `4` |  | module | log système (show_SysLog) | box[5] = 4; | Interstys.jsfx-inc:20577 |
| `5` |  | module | log système (show_SysLog) | box[5] = 5; | Interstys.jsfx-inc:20578 |
| `6` |  | module | log système (show_SysLog) | box[5] = 6; | Interstys.jsfx-inc:20579 |
| `7` |  | module | log système (show_SysLog) | box[5] = 7; | Interstys.jsfx-inc:20580 |
| `8` |  | module | log système (show_SysLog) | box[5] = 8; | Interstys.jsfx-inc:20581 |
| `P` |  | module | log système (show_SysLog) | sysout(box, 31);  // the log in the console of CMGS-auxiliary.eel, to copy it | Interstys.jsfx-inc:20584 |
| `j` |  | module | log système (show_SysLog) | box[7] = (box[7]+1) % box[2]; | Interstys.jsfx-inc:20567 |
| `k` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-1); | Interstys.jsfx-inc:20566 |
| `l` |  | module | log système (show_SysLog) | box[6] = max(0, box[6]-1); | Interstys.jsfx-inc:20564 |
| `m` |  | module | log système (show_SysLog) | box[6] = min(20, box[6]+1); | Interstys.jsfx-inc:20563 |
| `p` |  | module | log système (show_SysLog) | sysout(box);  // log in a text file (see mSL_show_Utilities) | Interstys.jsfx-inc:20583 |
| `t` |  | module | log système (show_SysLog) | nowTime(); mSL_log(SysLogBox, #nowis); | Interstys.jsfx-inc:20568 |
| `z` |  | module | log système (show_SysLog) | box[7] = 0; | Interstys.jsfx-inc:20565 |
| `Up` |  | module | log système (show_SysLog) | box[7] = max(0, box[7]-10); | Interstys.jsfx-inc:20570 |
| `Down` |  | module | log système (show_SysLog) | box[7] = (box[7]+10) % box[2]; | Interstys.jsfx-inc:20571 |
| `Left` | none | module | log système (show_SysLog) | box[7] = 0; | Interstys.jsfx-inc:20572 |
| `Right` | none | module | log système (show_SysLog) | box[7] = (box[7]+100) % box[2]; | Interstys.jsfx-inc:20573 |
| `Ctrl+C` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | lsel_CopySel(mcon_lsel)  // (2026-12-07) Cmd+C : Copy the lines selected | mSL_Console.jsfx-inc:1690 |
| `Ctrl+E` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_ExecAsk()  // (2026-12-08) Cmd+E : the clipboard run at once | mSL_Console.jsfx-inc:1689 |
| `Ctrl+V` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | mcon_foc = 1; mcon_PasteAsk();  // (2026-12-07) Cmd+V : Paste | mSL_Console.jsfx-inc:1688 |
| `+` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1686 |
| `-` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, max(hmin, hneed - 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1687 |
| `=` |  | module | mSL Console (la ligne de saisie n'a pas le clavier) (show_Console) | ui_jheight_set(blockId, min(1200, max(hmin, hneed) + 40)); ui_GFXdoNow \|= 4; | mSL_Console.jsfx-inc:1686 |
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
| `Up` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | Interstys.jsfx-inc:29417 |
| `Down` | Shift | panneau | largeur des colonnes (genericItemsPos) | p = serialBlock + Pr7_StudRat + 4 * TabIdt; | Interstys.jsfx-inc:29417 |
| `Left` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | Interstys.jsfx-inc:29386 |
| `Right` | Shift | panneau | largeur des colonnes (genericItemsPos) | // try to increase colum size | Interstys.jsfx-inc:29358 |
| `U` |  | plugin | commandes d'Interstys (do_Plugin_Keys) | gui_show_UI = gui_show_UI ? 0 : 1; | Interstys.jsfx-inc:19929 |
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
