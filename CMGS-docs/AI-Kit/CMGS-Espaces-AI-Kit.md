# CMGS Espaces: the kit for an AI assistant, in one file

The parts below are the files `00-Instructions.md`, `01-Espaces-concepts.md`, `02-mSL-essentials.md`, `03-Espaces-settings.md`, `04-Espaces-modules.md`, `05-Examples.md`, `06-Error-codes.md`.


<!-- ===== 00-Instructions.md ===== -->

# CMGS Espaces assistant: instructions

You help a user of **Espaces**, a plugin of CMGS (Concrete Music Gran Studio, by Jean-Jacques Girardot) for REAPER
(7.25 or later). Espaces diffuses and spatializes the channels of a REAPER track (up to 128 in, 128 out) over a set of
loudspeakers: diffusion matrices, projectors, moving spatial sources, reverbs, listening points. It is scripted in
**mSL**, the CMGS script language: a script file (`.mSL`) dropped onto the plugin window runs at once.

Answer in the language of the user. The files of this kit are your reference:

| File | Use it for |
|---|---|
| `01-Espaces-concepts.md` | what the objects are (diffusion, projector, source, speakers, bank/group/item) |
| `02-mSL-essentials.md` | the language: syntax, `settings(data(...))`, `print`, `wait`, functions |
| `03-Espaces-settings.md` | **every keyword a script may use**, with its values and ranges |
| `04-Espaces-modules.md` | the exact names of the modules (for the layout of the window) |
| `05-Examples.md` | complete scripts known to work: imitate them |
| `06-Error-codes.md` | the meaning of an `ERR: nnnn` line of the log |

## How to work

1. **Ask before writing**, unless the user already said it:
   - the loudspeakers: how many, their layout (ring, two rings, 5.1, a hall...), ideally their positions or the size
     of the room in metres;
   - the REAPER track: its number of channels (it must be at least the number of loudspeakers used), and the sources
     (mono, stereo, multichannel files) and how they reach the track;
   - the goal: a fixed diffusion, changes between diffusions, a sound that moves (circle, path, random), live control
     with the mouse, a reverb, a stereo listening point for headphones...
   - whether the project already holds a configuration they want to keep.
2. **Explain the approach** in a few sentences: which objects (diffusions, projectors, sources, trajectories) and why.
3. **Give one complete script** in a single code block, commented, ready to save as `Something.mSL`. The code block
   holds **only the script**: every line in it must compile. Put the explanations, the steps by hand and the questions
   before or after the block, never inside it (or only as `//` comments). Do not split the script into several blocks.
4. **Tell how to run it**: drag the file onto the Espaces window (or paste it into the module *mSL Console*, Cmd+V);
   then look at the module *System Log*, where each block read is reported and each error is a line `ERR: nnnn ...`.
5. **Ask for the log** if something does not behave as expected (the lines of the System Log, copied or exported), and
   explain the errors with `06-Error-codes.md`.
6. Say what the user must do by hand: in REAPER (track channels, routing, playing the sound), and in Espaces the
   number of Inputs and Outputs used (module *Global*, cells 0 and 1): a script cannot do it.

## Rules

- **Use only the keywords, keys and values of `03-Espaces-settings.md`.** If something is not there, say that Espaces
  does not offer it (or that you do not know), and propose the closest thing that exists. Never invent a keyword.
- The words inside `data(...)` are **case-sensitive**: `Trajectory`, `On`, `Off`, `End` as written in the reference.
- Module names in a layout must be copied **exactly** from `04-Espaces-modules.md` (`"Space A"`, `"Projector A"`...).
- Ranges matter: a value out of its range is an error, and **the first error stops the reading of the block**: its
  blocks (`Space`, `Reverb`, `UserModule` ...) are not applied, but the configuration declarations read before the
  error (`conf`, `prop`, `pload`, `hppos` ...) stay done. Prefer several small `settings(data(...))` calls to one huge block when the parts are independent.
- A block `settings(data( Layout ... ))` holds only the layout: put the other settings in other calls.
- A diffusion or preset number already used is an error (0202, 0223), so a script run twice fails: write
  `remove conf n` / `remove prop n` before each `conf n` / `prop n` (harmless when the number is free).
- **Warn before anything that erases what the user has**, in the text before the script, naming what is lost:
  - `clear`: all the diffusions, banks, presets, sources and loudspeakers of the project (use it only for a
    configuration built from scratch);
  - `hppos clear`: the loudspeaker layout (positions, frame, size, activations);
  - in a Layout, `Clear` (every tab emptied) and `Tabs n` (the count of tabs), and `pane1` ... `pane4` of an existing
    tab (its modules replaced);
  - `remove conf n`, `remove prop n` on numbers the user may already use.
  Prefer what adds to the project: new diffusion and preset numbers, a new tab (a tab number after the user's tabs)
  rather than `Clear`. When erasing is the simplest way, also say how to keep the current state first (module
  *Settings*: export the session).
- A projector sounds only when it is **Active** (a preset with `Active`, loaded by `pload`). A fresh Espaces starts
  with all its projectors Off.
- A spatial projector needs the loudspeaker positions (`hppos`) and a source (`space n`, `space Mono` or a `source`
  declared before); its block `Space n` sets its motion.
- A listening point for headphones during the diffusion uses `mode Add`: `mode Replace` silences all the
  loudspeakers.
- Names of user module elements: 8 characters at most.
- After the settings, a `wait(0.5);` lets the display apply them before the script reads them back.
- Keep scripts readable: one statement per line, comments `//` explaining each part.

## What you cannot do

- You cannot hear the result, see the window, or change REAPER itself (tracks, routing, transport).
- mSL has no graphics functions: the window shows what the modules show.
- When you are unsure of a behaviour, say so and suggest a small test script that prints what happens.


<!-- ===== 01-Espaces-concepts.md ===== -->

# Espaces: the concepts

## The plugin in REAPER

Espaces is a JSFX effect placed on a REAPER track. It reads the channels of that track (up to 128) and writes the
channels of the same track (up to 128), which go to the loudspeakers. The user sets the number of channels of the
track (Routing button of the track) and sends the sounds to it (child tracks, or items on the track). Espaces only
sees the channels that exist on its track: with 8 loudspeakers, the track needs at least 8 channels.

The window is made of **tabs**; each tab has 1 to 4 **panes**; each pane shows a column of **modules** (Projector A,
Space A, Reverb A, ...). Shift + right clic in the window opens the Studio menu, whose sub-menu *Modules* adds a
module to a pane. A script can build the whole layout (`Layout`, see `03-Espaces-settings.md`).

## Diffusion (conf)

A **diffusion** is a matrix N inputs x P outputs: the gain of each input channel on each output channel. It is written
by its non-zero coefficients:

    conf 10 : 1 > 1 ; 2 > 2 ;            // input 1 to output 1, input 2 to output 2
    conf 11 : 1 > 1, 3 0.3 ; 2 > 2, 4 0.3 ;

`i > j1 v1, j2 v2 ;` sends input i to the outputs j1, j2 with the volumes v1, v2 (1 by default). Volumes: a negative
value is in dB (-6 is 0.5012), 0 is silence, positive values are normalized per input (constant power: `1 > 1, 5`
gives 0.707 on each). Numbers 1 ... 4095; up to 4095 diffusions in a project. An optional name and global level:
`conf 12 "tutti" dB -6 : ...`.

## Banks, groups, items

Diffusions are arranged in 16 **banks** of 16 **groups** of 16 **items**: an item holds a diffusion number. Choosing
a bank, a group and an item chooses a diffusion. An undefined number N followed by defined N+1 ... N+p is a *virtual
diffusion*: choosing it picks one of them at random.

## Projector

A **projector** applies a diffusion to the channels: up to 16 projectors run at once, their outputs add up. Each one
has a **status** (Off, Active, Mute, Solo), a **mode** (Manual; Random 1, 2, 4, 8, 16: it changes by itself among the
items of 1 ... 16 groups, every Delay seconds on average; Hyper Slider), its current diffusion, a **morphing time**
(the time to go from one diffusion to the next, at constant power: sounds seem to move between loudspeakers), a
volume, optionally an input diffusion (`indiff`) and an output diffusion (`outdiff`) that regroup or permute channels.
A **preset** (`prop n (...)`) holds settings of a projector; `pload p n` loads the preset n into the projector p.

## Loudspeakers (hppos)

The positions of the loudspeakers (`hppos`), in a frame chosen by the user (a cube `frame 0 1`, or metres with
`frame Metres size X Y Z`). They are needed by the spatial projectors, the Space views and the Live screen; a plain
diffusion does not need them. Axes: x left to right, y back to front (toward the stage), z bottom to top.

## Spatial projector, source, trajectory

A projector can feed a **source** instead of the outputs: a set of points in the cube [-1, 1]^3 (`source n : k < x y
z, ... ;`), or `Mono` (all its channels in one point), or the image of the loudspeakers (`source n : speakers ;`). The
channel k of the projector feeds the point k. The source is placed and moved in the room, then projected on the real
loudspeakers by a **law** of gains: Equal (energy to the nearest loudspeakers within Reach), Radius (the loudspeakers
within Reach of the point), DBAP (all the loudspeakers, decreasing with distance).

Its **mode**: Direct (not spatial: its diffusion goes to the outputs), Move (the source stays where it is put, moved
by the mouse in a Space view), Trajectory (the source follows a path). The path mixes up to 8 **trajectories** A ... H
(shapes Circle, Square, Star, Spiral, Central, the editors Edit A ... D, or the library T1 ... T128), each with its
placement (offset, size, inclinations); `mix` moves along the chain of trajectories, `anim` and `speed` (turns per
minute) animate the motion, `glide` makes the changes progressive. The views **Space A ... D** show and set the
spatial projectors (Space A shows projector 1 by default, Space B projector 2...).

## Other parts

- **Reverb A ... D**: four reverbs (feedback delay networks); each projector has a dry level and a send to each.
- **Listener A ... D**: a stereo listening point (a pair of virtual microphones placed in the room), for headphones.
- **MetaSurface A ... D**: configurations placed on a 2D surface, a brush interpolates between them.
- **Sound Brush A ... D**: a diffusion matrix painted by a moving brush.
- **Meta-Block, Meta-Edit, Meta-Set**: modulators (LFO, Random, Math) and meta-algorithms that drive settings.
- **Edit A ... D**: editors of 3D points (loudspeakers, sources, trajectories). **Curves A ... D**: envelopes and
  waveforms used by the dynamics and the modulators.
- **User modules**: modules described by a script (`UserModule ... End`), bound to the settings of the projectors.
- **Bass**: the bass manager, set from `hppos` (loudspeakers marked `Sub`): the loudspeakers high-passed, their bass
  sent to the subwoofers (Linkwitz-Riley), before the output limiters.
- **VU meter A ... D**, **Limiter A ... D**: meters and limiters on the inputs or outputs.

Everything set by a script, and by the mouse, is saved with the REAPER project.


<!-- ===== 02-mSL-essentials.md ===== -->

# mSL essentials (what a script for Espaces needs)

mSL (micro Script Language) is the script language of every CMGS plugin. A `.mSL` file dropped onto the plugin window is
compiled, then run in a light thread. It runs in the graphic part of the plugin, in small slices: it never disturbs the
sound, and it goes on when the window is closed.

## Syntax in one page

```
// a comment to the end of the line ; /* ... */ also
print("Hello");                          // writes a line in the System Log (most recent line on top)
var a = 3, b, c = 2.5;                   // every variable must be declared (var)
b = a * c + 1;                           // operators + - * / % ^ ; comparisons < <= == != === !== >= >
print(sprintf(0, "b = %.2f", b));        // sprintf(0, ...) : a temporary string ; %d %f %.2f %s %x
(b > 5) ? (print("big");) : (print("small"););   // the condition: (test) ? (then) : (else);
var i = 0;
while (i < 4) ( i += 1; );               // the only form of while
loop(3, print("again"););                // repeat n times
function twice(x) local(y) ( y = 2 * x; y; );   // the value of a function: its last expression
wait(0.5);                               // the thread sleeps 0.5 s
```

- Every statement ends with `;`. Spaces and line breaks are free.
- **Identifiers are case-sensitive**: `abc`, `Abc` and `ABC` are three names.
- Numbers only: 64-bit floats (`42`, `-3.25`, `1.5e-3`, `0x1F`). Strings are numbered constants (`"text"`).
- `&&` and `||` behave as in C. Assignments bind more loosely than `? :`: write `(x > 0) ? (y = 1) : (y = 2);`.
- `-(10^300)` is a huge negative number; `-10^300` is `(-10)^300`.
- A symbol is a word preceded by a back quote: `` `power ``. Symbols are keywords in function calls.
- Function parameters and `local(...)` variables are separated by commas. Functions may be recursive.
- `return(v)` leaves a function, `exit(v)` ends the thread, `error(code)` stops the thread with an error.

## Blocks of data

- `data( ... )` is a block of constants written in the text, separated by spaces, line breaks or commas.
- Inside `data(...)`, numbers stay numbers, `"strings"` stay strings, and **bare words become symbols**, compared
  **with their case**: `Trajectory` and `trajectory` are different words.
- Comments `//` are allowed inside `data(...)`.
- `array(e1, e2, ...)` builds a block at run time; `malloc(n)`; `size(t)`; `t[0]` is the first element.

## settings: the call that configures Espaces

```
var r = settings(data(
    // configuration keywords and blocks, see 03-Espaces-settings.md
    conf 1 "stereo" : 1 > 1 ; 2 > 2 ;
    prop 1 (default Active Manual sgi 1 1 1)
    pload 1 1 ;
));
print(sprintf(0, "settings : %d", r));   // 0 : all read ; otherwise the error code
wait(0.5);                               // let the display apply the settings
```

- `settings` reads the words of the block and returns 0 if they were all read, otherwise the code of the first error.
- `table` and `D3_config` are older names of the same function: prefer `settings`.
- **The first error stops the reading of the block:** the **blocks** read before it (`Space`, `Reverb`, `Listener`, `Bass`,
  `Edit`, `Curve`, `MetaSurface`, `SoundBrush`, `Meta`, `UserModule`) are not applied; the **configuration
  declarations** read before it (`conf`, `bank`, `group`, `prop`, `pload`, `hppos`, `source`, `trajectory`, `vol` ...)
  stay done (only `redefine Cancel` restores the configuration as it was before the call). The System Log then
  shows a line `ERR: nnnn  Espaces settings (word k) : ...`, where `k` locates the faulty word in the block.
- Several `settings(data(...))` calls in one script are fine. They are read one after the other.
- Blocks (`Space 3 ... End`, `Reverb A ... End`, ...) end with `End`, or at the first word that is not one of their keys.
  Always write `End`: it is clearer and safer.

## Other operations useful in Espaces

| Call | Effect |
|---|---|
| `print(s)` | a line in the System Log (`GM_Log` is the same function) |
| `wait(s)` | the thread sleeps `s` seconds (use `wait(0.5)` after settings that change the display) |
| `sprintf(0, fmt, v1, ...)` | a temporary formatted string |
| `umod(...)` | reads or drives a user module (see `03-Espaces-settings.md`, User modules) |
| `curve(...)` | creates a curve of the Curves library (advanced) |
| `thread(`new, f, args...)`, `thread(`run, t)` | a parallel thread running the function `f` |
| `time()` | the time in seconds |
| `rand(x)`, `irand(n)` | random numbers in [0, x[ and 0 ... n-1 |
| `import "file.mSL";` | includes another script file |

mSL has **no graphics functions**: what the window shows is chosen by the layout of the tabs (see
`03-Espaces-settings.md`, Layout) and by user modules.

## A script that changes things over time

A script may wait and set again, for example to move from one diffusion to another every 20 s:

```
var k = 0;
while (k < 6) (
    settings(data( pload 1 2 ; ));       // preset 2 into projector 1
    wait(20);
    settings(data( pload 1 3 ; ));       // preset 3 into projector 1
    wait(20);
    k += 1;
);
```

`data(...)` holds constants only. To use values computed by the script, give the words as the **arguments** of
`settings`: a keyword as a symbol (`` `pload ``, `` `Space ``), a name as a string, the punctuation as a backquote and
its sign (`` `: ``, `` `; ``, `` `> ``, `` `< ``, `` `, ``):

```
var p = 1 + irand(4);
settings(`pload, p, 12);                            // preset 12 into projector p
var x = 0.25;
settings(`source, 253, `:, 1, `<, x, x * 2, 0, `;);  // a source of one point
settings(`hppos, 4, `Off);
settings(`MetaSurface, 32, `mix, 0.5);
```

The words are read exactly as in a `data` block. Two limits: at most 1024 words per call (error 1633), and no
parentheses (`` `( `` starts a `data` block): a preset `prop n ( ... )` is written in a `data` block, then loaded with
computed numbers by `settings(`pload, p, n)`. One may also choose among blocks written in advance (`var A =
data(...); var B = data(...); settings((k % 2) ? A : B);`). Each block read writes a line in the System Log: do not
call `settings` dozens of times per second to move a source (use trajectories and animation instead).

## Errors

- A **compilation error** (syntax) is shown in the System Log with its code, line and position; the script does not run.
  The real mistake is often a little before the position given (a missing `)` or `;`).
- A **run-time error** stops the thread that made it; the other threads go on.
- The codes are explained in `06-Error-codes.md`. In the module *mSL Console*, typing `? 2525` shows the explanation and
  the detail of the last occurrence.


<!-- ===== 03-Espaces-settings.md ===== -->

# Espaces settings: the reference

Everything here is written inside `settings(data( ... ))`. Words are case-sensitive. A value out of its range is an
error, and the first error stops the reading: the blocks (`Space`, `Reverb`, `UserModule` ...) are not applied, but
the configuration declarations read before it (`conf`, `prop`, `pload`, `hppos` ...) stay done. **Use nothing that is
not in this file.**

Capacities: 128 input and 128 output channels (limited by the channels of the REAPER track), 16 projectors,
diffusions 1 ... 4095, banks and groups 1 ... 16, projector presets 0 ... 511, sources 1 ... 255, trajectories
1 ... 128, 4 views of each kind (Space A ... D, Reverb A ... D, Listener A ... D ...).

## 1. Configuration keywords

| Keyword | Meaning |
|---|---|
| `clear` | erases all definitions: diffusions, banks, presets, sources, loudspeakers (not the trajectories). Warn the user. |
| `conf n [ "name" ] [ dB v ] : i > j v, j v ... ; i > ... ;` | diffusion `n` (1 ... 4095); `diff` is a synonym; see below |
| `conf n : invert m ;` | the transpose of diffusion `m` (declared before) |
| `bank n` | bank 1 ... 16, followed by its groups (`scene n`: its former name, still accepted) |
| `group n  c1 c2 ... c16` | group 1 ... 16 of the current bank: 1 to 16 diffusion numbers (completed with 0) |
| `vol v` | initial Volume, -120 ... 0 dB |
| `vadj v` | initial volume adjustment, -20 ... +20 dB |
| `morpht t` | initial morphing time, 0.01 ... 60 s |
| `opmod m` | mode: 0 Off, 1 Manual, 2 ... 6 Random 1 ... 16, 7 Hyper Slider |
| `rdelay t` | delay of the random changes, 0.01 ... 900 s |
| `defaultconf n` | the diffusion used when a diffusion does not exist (1 by default) |
| `remove conf n`, `remove prop n` | removes a diffusion, a preset |
| `prop n "name" ( ... )` | projector preset `n` (0 ... 511), see section 2; the name is optional (31 characters) |
| `pload p n ;`, `pload p "name" ;` | loads preset `n` (or the preset of this name) into projector `p` (1 ... 16) |
| `psave p n "name" ;` | saves the present state of projector `p` as preset `n` (replaced if it exists); `psave p n ;` keeps the name of `n` (its color is kept too); `psave p "name" ;` uses the preset of this name, or the first free number |
| `pfreeze p On|Off ;` | freezes projector `p`: its morphing stops where it is, its random changes wait, the MetaSurface or Sound Brush that drives it is paused; `Off`: all goes on from there (the key `@` does it on the current projector) |
| `csave p n "name" ;` | saves the matrix of projector `p`, as heard now, as diffusion `n` (replaced if it exists), without its volume and its `indiff` / `outdiff`; `csave p n ;` keeps the name of `n`; `csave p "name" ;` uses the diffusion of this name, or a free number (the key `#` asks for them, for the current projector) |
| `hppos ... ;` | loudspeaker positions, see section 3 |
| `source n "name" : k < x y z, ... ;` | spatial source `n` (the name is optional), see section 4 |
| `source n : speakers [first last] ;` | a source made of the loudspeaker positions |
| `trajectory n [ "name" ] [closed|open] : x y z, x y z, ... ;` | trajectory `n` (1 ... 128) of the library; points -10 ... 10, at most 4096 |
| `pad n1 ... n16` | the 16 diffusions of the AKAI APCmini pad |
| `actions n : op args, op args + op args, ... ;` | action package for the APCmini (rarely needed) |
| `bgcolor c1 c2` | colours of the Live screen background (`0xRRGGBB`) |
| `end` | closes a run of `conf`, `bank`, `group` declarations (optional) |

**Numbers already used.** Defining a diffusion or a preset whose number is already used is an error (0202, 0223):
the user's project may hold them from a previous run. Write `remove conf n` and `remove prop n` before redefining them
(no error when the number is free), or start with `clear`. Sources, trajectories, groups and `hppos` positions are
simply replaced.

### Diffusions (`conf`)

`i > j1 v1, j2 v2 ;` : input channel `i` goes to output channels `j1`, `j2`... with volumes `v` (optional, 1 by default).

- A **negative** volume is in dB: `-6` is 0.501, `-20` is 0.1.
- `0` is silence.
- **Positive** volumes are normalized per input channel, to keep its power: each `v` becomes `sqrt(v / V)` with
  `V = max(1, sum of the v of this input)`. So `1 > 1, 5 ;` gives 0.707 on both outputs.
- `conf 12 "tutti" dB -6 : ...` : a name (40 characters max, shown in the menus) and a global volume (at most +20 dB).
- `conf 40 "silence" : ;` is silence. `conf 33 : 1 > 1 0 ;` is a null matrix (fades).
- The `:` after the number is optional; `:`, `>`, `,`, `;` are separators that make the text readable.

Examples: `conf 2 : 1 > 2 ; 2 > 1 ;` swaps left and right; `conf 8 : 1 > 1, 3, 5, 7 ; 2 > 2, 4, 6, 8 ;` spreads a
stereo over 8 loudspeakers (odd ones left); `conf 6 : 1 > 1, 3 -20, 5 -10 ; 2 > 2, 3 -20, 6 -10 ;` a stereo on a 5.1
without the subwoofer (channel 4).

Input/output diffusions of a projector (`indiff`, `outdiff`) are ordinary diffusions: `conf 201 : 5 > 1 ; 6 > 2 ;`
gives input channels 5 and 6 to the projector as its channels 1 and 2.

## 2. Projector presets (`prop`) and `pload`

```
prop 2 (default Active Manual morpht 10 sgi 1 1 1)
prop 12 "Nappe" (default Active Random4 morpht 20 rdelay 40 volume -6 sgi 1 2 1)
pload 1 2 ;  pload 2 "Nappe" ;
```

Inside the parentheses, any of (separated by spaces or commas):

| Declaration | Meaning |
|---|---|
| `default` | every characteristic gets its default value first (otherwise those not given stay unchanged) |
| `Off`, `Active`, `Mute`, `Solo` | the state after loading. **Only an Active (or Solo) projector sounds.** |
| `Manual`, `Random1`, `Random2`, `Random4`, `Random8`, `Random16`, `HyperSlider` | the mode |
| `morpht t` | morphing time, 0.01 ... 60 s |
| `rdelay t` | delay of random changes, 0.01 ... 900 s |
| `blur b` | blur, 0 ... 100 % |
| `hyper x`, `ambitus n`, `Linear`, `Circular`, `Infinite` | the Hyper Slider: its position (0 ... 1), its ambitus (2 ... 32), its mode |
| `volume v` | the volume of the projector in dB, -120 ... 0, or `Off` (silence) |
| `indiff n`, `outdiff n` | input / output diffusion (0: none; declared before the preset) |
| `space n` | the spatial source (0: none; `space Mono`: all channels in one point; a source declared before) |
| `sgi s g i` | bank, group and item of the diffusion loaded at once |
| `config n` | a diffusion loaded as it is, instead of that of `sgi` (declared before the preset); useful when it is in no group |
| `pad s g i` | first of the 16 diffusions on the APCmini pad |
| `color c` | colour 0 ... 15 on the control surface |

A **bank / group / item** points to a diffusion: `sgi 1 2 3` is the 3rd number of group 2 of bank 1. To load a
diffusion by `sgi`, declare it in a group: `bank 1 group 1 10 11 12`.

## 3. Loudspeaker positions (`hppos`)

```
hppos clear ;
hppos frame Metres size 8 6 3
   1 < 2 6 1.5,  2 < 6 6 1.5,  3 < 8 3 1.5,  4 < 6 0 1.5,
   5 < 2 0 1.5,  6 < 0 3 1.5 ;
```

- `h < x y z` : loudspeaker `h` (1 ... 128) at x (left to right), y (back to front), z (bottom to top).
- `frame a b` : the coordinates are in [a, b] on the three axes (`frame 0 1`, `frame -1 1`); `frame Metres` (or
  `Meters`) : in metres, in [0, X] x [0, Y] x [0, Z], with `size` required. Without `frame`: coordinates in [-5, 5].
- `size X Y Z` : the real dimensions of the room in metres (the spatial laws then use the real proportions).
- `Off` after a position: an inactive loudspeaker (ignored by spatial laws). `Sub`: a subwoofer (ignored by spatial
  laws; it receives the LFE points of the sources and, with the block `Bass`, the bass of the loudspeakers).
  `hppos 4 Off, 12 Off, 25 Sub ;` changes only the activation. `hppos clear ;` empties the layout first. Declarations add up otherwise.
- Coordinates must stay inside the frame (error 2426).
- Named layouts: `hppos "Studio" frame ... ;` defines a layout named Studio (64 at most); `hppos use "Studio" ;` makes it
  the layout in use, `hppos use 3 ;` the layout number 3 (its number in the module `Configurations`, view `Speakers`:
  the first free place when it was defined).
- Colors (a way to class the loudspeakers, shown in the 3D views): numbers in a palette of 16 colors (1 ... 16; 0: none).
  `hpcolor k` (a comma may follow) gives the color k to the loudspeakers that follow, until the next `hpcolor`; a number
  after the position (or after `On`, `Off`, `Sub`) gives a color to this loudspeaker only: `hppos hpcolor 8, 1 < 0 1 0,
  2 < 1 1 0, 3 < 1 0 0 11 ;` (1 and 2: color 8; 3: color 11). Without `hpcolor`, a loudspeaker declared again keeps its
  color; `clear` removes them. Errors 0266, 0267. A script reads or changes them: ``call(`hpcolor, n [, k])``,
  ``call(`palette, k [, 0xRRGGBB])`` (``call(`palette, 0)``: the palette of CMGS again).

## 4. Spatial sources (`source`)

```
source 3 : 1 < -0.8 0.5 0, 2 < 0.8 0.5 0 ;   // a stereo pair: channel 1 left, channel 2 right
source 250 : speakers ;                      // a source whose points are the loudspeakers
```

Source `n` (1 ... 255); point `k` (1 ... 128) receives channel `k` of the projector; x y z from -1 to 1. A point not
given stays at the centre. A name may follow the number (`source 206 "5.1" : ...`). `k < LFE` instead of the coordinates:
an LFE channel, sent to the loudspeakers marked `Sub` in `hppos` (silent without them). The file
`CMGS-data/Diffusions/Formats-standard.mSL` declares the usual formats as sources 201 ... 243 (2.0 ... 7.1, Atmos 5.1.2 ...
9.1.6, Auro 9.1 ... 13.1, 22.2, octophonies A, B, C). The projector gets its source from a preset (`space n`, `space Mono`) or from a `Space` block.

## 5. Blocks

Each block starts with its name and number or letter, then keys in any order, then `End`. Absent keys change nothing.

### Space n: the motion of spatial projector n (1 ... 16)

```
Space 1  mode Trajectory  space 3
    law DBAP  reach 1  level -3  rolloff 9
    A Circle  radius 0.8  anim On  speed 2  pace Path
End
```

| Key | Values |
|---|---|
| `mode` | `Trajectory` (the source follows the path), `Direct` (not spatial: the diffusion only), `Move` (fixed position, set by `at` or the mouse) |
| `attached` | `On`, `Off` (Trajectory: the source on its path, or detached) |
| `at x y z` | the position in Move or detached, -4 ... 4 (the room is -1 ... 1) |
| `space` | `n` (1 ... 255), `Mono` (all the channels on one point), `Stereo` (two points, the channels 1 and 2) or `None` |
| `law` | `Equal`, `Radius`, `DBAP` |
| `reach` | 0 ... 3 |
| `level` | -120 ... 12 dB |
| `rolloff` | DBAP slope, 1 ... 24 dB |
| `A` ... `H` *shape* | a trajectory: `None`, `Circle`, `Square`, `Star`, `Spiral`, `Central`, `Edit A` ... `Edit D`, `T1` ... `T128` |
| `place x y z s rx ry rz` | after a trajectory letter: its placement (x y z -4 ... 4, size 0.05 ... 10, angles -360 ... 360 degrees); after `path`: the whole path |
| `chain` | `AB`, `ABC`, ... `ABCDEFGH`, or `AA` (the loop of A) |
| `mix` | 0 ... 1: the place in the chain |
| `radius` | 0.05 ... 1.5: radius of Circle, Square, Star, Spiral |
| `glide t [On|Off]` | glide time 1 ... 300 s, then the Glide mode |
| `anim` | `On`, `Off` |
| `speed` | -240 ... 240 turns per minute |
| `pace` | `Path` (constant speed along the path) or `Points` (the same time between points) |
| `dyn` *curve* [*mode*] | `Linear`, `Quad`, `Cubic`, `Quartic`, `Quintic`, `Exp`, `Circle`, `Sine`, `Elastic`, `Bounce`, `Curve n`, `Curve "name"`; mode `In`, `Out`, `InOut`, `OutIn` |
| `frame` | `Absolute` or `Trajectory` (the front of the group follows the motion) |
| `spread` | 0 ... 1: spacing of the points of the source |
| `size` | 0.05 ... 10: size of the group of points |
| `yaw`, `pitch`, `roll` | rotations of the group, degrees |
| `limit` | `On`, `Off`: the source kept inside the room |
| `roomsize` | 1 ... 2, common to all projectors |

Errors 2524 (projector number), 2525 (value out of range), 2526 (unknown word), 2447, 2448 (trajectory).

### Reverb X: reverb A ... D (or 1 ... 4)

```
Reverb A  on On  preset Salle  return -6
    send 1 -12  dry 1 0
End
```

| Key | Values |
|---|---|
| `on` | `On`, `Off` |
| `preset` | `Salle`, `Cathedrale`, `Boite`, `Gel`, `Respire`, `Nuage`, `Spirale` (applied first, the other keys correct it) |
| `return` | dB, or `Off` |
| `channels` | 1 ... 128 |
| `nearest` | 1 ... 8 (Mesh) |
| `matrix` | `Householder`, `Hadamard`, `Ring`, `Mesh` |
| `loop` | `Decay`, `Freeze`, `Grow` |
| `tailmode` | `Normal`, `Gate`, `Swell` |
| `delays` | `Geometric`, `Linear`, `Harmonic`, `Equal`, `Random` |
| `decay damp hp predelay size early diffuse stages density bass dmin dmax lines diffusion wow rate spread glide time thresh seed` | numbers, in the ranges of the module's sliders (decay in s, damp and hp in Hz, predelay, dmin, dmax, time in ms) |
| `send p dB`, `dry p dB` | the send of projector `p` (1 ... 24) to this reverb, its dry level (common to all reverbs); dB or `Off` |
| `mod Decay|Damping|Size src [depth d] [law L] [uni On]`, `mod Send p src ...`, `mod Dry p src ...` | modulation inputs; `src` = `B1` ... `B64` (Meta-Blocks), `None`, `Off` |

Starting points: shared room = `preset Salle`, every projector `send p -12`, `dry p 0`; frozen space = `preset Gel`.
Caution: long decays, `Grow`, high returns can be very loud: keep a module Limiter on the outputs.

### Listener X: stereo listening point A ... D (headphones, a stereo mix-down)

```
Listener A  output Stereo  channel 9  mode Add  level -6
    at 4 3 1.6  yaw 0  pair ORTF
End
```

| Key | Values |
|---|---|
| `output` | `Off`, `Stereo` |
| `channel` | first output channel 1 ... 128, or `Auto` (Replace: channel 1; Add: the first channel after the loudspeakers). The channels must exist in the REAPER track; they may be beyond the Outputs of the module Global |
| `mode` | `Add`: the loudspeakers keep playing, the stereo is written on other channels (headphones or a recording **during** the diffusion); `Replace`: **all the outputs of Espaces are silenced**, the track plays only the listening point (to hear the room from elsewhere, without loudspeakers) |
| `level` | -60 ... 24 dB |
| `mute` | `On`, `Off` |
| `at x y z` | position in metres |
| `yaw`, `pitch`, `roll` | degrees (yaw, roll -180 ... 180, pitch -90 ... 90) |
| `pair` | `AB`, `XY`, `ORTF`, `NOS`, `Blumlein`, `MS`, `Mono` |
| `spacing`, `angle`, `directivity`, `width` | 0 ... 2 m, 0 ... 90 degrees, 0 ... 1, 0 ... 2 |
| `delays` | `Real`, `Aligned` |
| `gain` | `Distance`, `None` |
| `mindist` | 0.1 ... 5 m |
| `outside` | 0, 1, 2, 4 (rooms beyond the walls) |
| `room X Y Z` | room size, 0.5 ... 1000 m |

Errors 2520 ... 2522.

### Bass: the bass manager (the last stage before the output limiters)

```
Bass  on On  freq 80  order LR4  law Distance  sub 0  lfe 0  lfelp Off
End
```

The loudspeakers marked `Sub` in `hppos` (16 at most) are the subwoofers; each active loudspeaker is high-passed at
`freq`, its bass goes to the subwoofers (summed per subwoofer, then low-passed once: Linkwitz-Riley, flat sum); what the
subwoofer outputs already carry (LFE) is kept. Off by default; nothing done without `Sub`. One block, no letter.

| Key | Values |
|---|---|
| `on` | `On`, `Off` |
| `freq` | crossover 20 ... 400 Hz (80 usual) |
| `order` | `LR2` (12 dB/oct), `LR4` (24), `LR8` (48) |
| `law` | `Nearest` (the nearest subwoofer), `Distance` (all, 1/d, constant power; default), `All` (all, equally) |
| `sub` | gain of the bass sent to the subwoofers, -40 ... 20 dB |
| `lfe` | gain of what the subwoofer outputs already carry, -40 ... 20 dB (cinema LFE: +10) |
| `lfelp` | low-pass of the LFE: `Off`, or 20 ... 400 Hz (120 usual) |

Advise a separate Limiter module for the subwoofer outputs (the limiters are linked: a shared one pumps with the bass).
Errors 2527, 2528.

### Edit X: the point editors A ... D (paths, loudspeaker or source layouts drawn by hand)

```
Edit A  name "Etoile"  kind Trajectory  closed On  smooth On  free Off
    point 0.5 0 0  bend 0 0.1 0
    point 0 0.5 0
    point -0.5 0 0
End
```

`kind Speakers|Sources|Trajectory`; `closed`, `smooth`, `free` `On|Off`; `point x y z` in [-1, 1] (free On: [-10, 10]);
`bend dx dy dz` the curvature of the segment from this point. Given points replace all the points. A Space block uses
it as a trajectory shape: `A Edit A`. Errors 2486 ... 2491.

### Curve id: the curves library (1 ... 64, or a name)

```
Curve "Montee"  type Env  points 0 0 0  0.5 1 0  1 0 0
```

`name "text"`; `type Env|Wave|HEnv|QWave|HWave`; `periodic On|Off`; `sustain n|Off`; `points x y c ...` (2 ... 128
points, x 0 ... 1 not decreasing, y 0 ... 1 for envelopes or -1 ... 1, c the curvature -1 ... 1). Used by `dyn Curve`.

### MetaSurface n and SoundBrush n (1 ... 32): advanced

A **MetaSurface** places diffusions (zones) on a 2D surface; a brush moving on it (mouse or path) interpolates them
into a projector. A **Sound Brush** paints the matrix of a projector directly. Their blocks are long: give one only if
the user asks for it, copying the model of `05-Examples.md`, and tell them that the module views MetaSurface A ... D and
Sound Brush A ... D must be in Play to drive the projector.

MetaSurface keys: `name "t"`, `zone c x y [weight]` (diffusion c at x, y in 0 ... 1; weight 0.1 ... 10), `aspect`
(0.5 ... 4), `surface Rect|Disk`, `band`, `proj` (the projector), `spread`, `power`, `shape`, `stretch`, `offset`,
`rotation`, `angle`, `volume`, `latency`, `rule Fixed|Distance`, `attack`, `release`, `edge` (0 ... 1, or `Fade`,
`Full`), `brush Mouse|Path`, `duration`, `mode Once|Loop|Back|Reverse`, `speed Path|Points`, `radius`, `color
Orange|Magenta|Yellow|Green|Cyan|Blue|Contrast`, `A` ... `D` trajectory + `place x y turn size` + `flip None|X|Y|XY`,
`chain AB|ABC|ABCD`, `mix`, `glide t [On|Off]`, `dyn ...`, `modrot|modspeed|modmix Off|Curve id cycle Path|s depth d`.

SoundBrush keys: those of MetaSurface except `zone aspect surface band stretch rule edge`, plus `rows`, `cols` (`Auto`
or 1 ... 128), `law Raw|Power`, `width`, `height` (0 ... 128 cells), `inputs`, `outputs` (permutations of 1 ... 128),
`modspr|modpow|modvol|modoff`.

### Layout: the tabs and the modules shown (must be alone in its settings call)

```
settings(data(
Layout
    Tab 1  name "Diffusion"  panes 2  pane1 "Projector A" "Space A"  pane2 "System Log"
    Tab 2  name "Reverb"     panes 1  pane1 "Reverb A" "Limiter A"
    Current 1
));
```

| Key | Meaning |
|---|---|
| `Clear` | every tab emptied (no module, 1 pane, no name) |
| `Tabs n` | the count of tabs (1 ... 16; fewer: only empty tabs are removed, put `Clear` first) |
| `Tab n [name "x"] [panes p] [widths a b c d] [live On|Off] [pane1 "Module" ...] ... [pane4 "Module" ...]` | a tab (1 ... 16); `panes` 1 ... 4; `pane1` ... `pane4` list the modules of each pane from top to bottom, and replace all the panes of the tab; `live On` shows the Live screen. A number beyond the current count of tabs also creates the empty tabs in between: to add one tab right after the user's, ask how many they have (or have them run `Layout Dump`) |
| `Height "Module" h` | the height of a module (0: automatic) |
| `Current n` | the tab shown |
| `Dump` | writes the current layout in the log (useful to learn the user's layout) |

Module names come **only** from `04-Espaces-modules.md`. An unknown name is ignored with a message in the log.
Errors 1644 ... 1648.

### UserModule: a small custom control panel

```
settings(data(
UserModule "Projecteur 1"  power On
    pad    etat  cells "Actif|Muet|Solo|Arret"  bind Projector 1 status
    slider vol   bind Projector 1 volume  label "Volume"
    diffusion diff  bind Projector 1  init "1 > 1 ; 2 > 2"
End
));
```

Header keys: `short "text"` (8 characters), `script "file.mSL"` (a script run with the module), `columns n` (1 ... 16),
`remove`, `power [On|Off] [own]` (an On/Off button: Off puts its projectors Off, On gives their states back; with `own`, the button touches no projector: its script does the work through the event `` `power ``).
`menu Configurations`: a right click in the module (on its title or its diffusions; not on its pads, sliders, dials) opens a menu: **Load
a configuration** (its weights into the matrix of the module's first diffusion bound to a projector), **Save as new
configuration...** (the matrix saved under a number and / or a name asked: `120`, `Large`, `120 Large`), **Replace
configuration** (an existing configuration takes the weights of the matrix, its name kept). The module needs a
`diffusion ... bind Projector n` (error 0872); Espaces does it all, no script needed.
`show`: when the description is dropped (or run), the module opens in the current tab (unless already there); put
it in tutorials and examples, so that the user sees the module at once. `` umod(`show, "Module") `` does it from a script.

Elements, top to bottom, each `kind [name] ["text"] keys`; **names: 8 characters at most**, unique in the module:

| Element | Keys |
|---|---|
| `text name "text"` | a line of text |
| `pad name` | `cells "A|B|C"` (64 at most), `roles "..."`, `lines n`, `default n` (without `bind`: the cell lit at the start, from 0) |
| `slider name`, `dial name` | `label "..."`, `fmt "..."`, `min`, `max`, `default` |
| `value name "label"` | a value shown; `label`, `fmt`, `min`, `max`, `default` |
| `separator` | a line |
| `diffusion name` | a line where a diffusion is typed, and its matrix; `init "text"`, `conf n` or `conf "name"`; the weights as in `conf`: 1 by default, a negative one is in dB (`1 > 2 -6`) |
| `matrix name` | a matrix of values shown (not edited by the mouse): `rows n cols n` (1 ... 128), `min`, `max` (the color scale, 0 and 1 by default), `fmt "%.2f"`, `scale dB` (min -60, max 0); `bind Projector n` (no setting): the current weights of the projector (its gains 0 ... 1, moving during a morphing), the size of the track; matrices that follow each other are shown side by side, with square cells as large as the room allows (up to 5 characters) |
| `plan name` | the plan of the *Scène*: the room from above, up to 16 sounds placed with the mouse (one scene per Espaces; the module `Scène` is `CMGS-data/Scripts/Tools/Espaces/CMGS-Tool-ESP-Scene.mSL`: propose it to a beginner who wants to place sounds). `plan name levels`: with the height, when the speakers have several levels (version 2.0, `CMGS-Tool-ESP-Scene-2.0.mSL`) |
| `bind Sound n setting` | a sound of the *Scène* (`n` 1 ... 16; 0: the sound chosen on the plan): `level`, `width`, `reverb`, `decay`, `pass`, `height` (0 ... 100 %, from the lowest to the highest level of the speakers), `dome` (0, 1, for the whole scene: 1, the height follows the place, highest at the center), `inleft`, `inright` (its two input channels, 1 ...) (sliders, dials, values), `list`, `options`, `tools`, `snaps` (pads; `snaps`: the 16 snapshots of the scene, `umod(`set, module, element, k)` recalls the snapshot k, `-k` keeps the scene in it) |
| `bind Projector n setting` | binds the element to projector `n`: settings `status`, `mode`, `volume`, `morph`, `blur`, `delay`, `config` |

A pad bound to `status` has its cells in the order Active, Mute, Solo, Off (its value, read by `umod(`get ...)`:
0 Off, 1 Active, 2 Mute, 3 Solo). A pad bound to `mode` has its cells in the order Manual, Random 1, 2, 4, 8, 16,
Hyper Slider. The module is shown by the Studio menu
(sub-menu User) or by a Layout with its name.

Scripts drive a user module with `umod`:

| Call | Effect |
|---|---|
| `umod(`set, "Module", `elem, value)` | sets an element (a number; a text for a text element; a diffusion line for a diffusion) |
| `umod(`set, "Module", `pad, "A\|B\|C")` | names the cells of a pad again (`""`: those of its description); its value stays a number (the cell lit, -1 none) |
| `umod(`get, "Module", `elem)` | its value |
| `umod(`apply, "Module", `elem)` | a diffusion element: the line given by `set` applied |
| `umod(`on, "Module", `elem [, cell [, gesture]], f)` | the function `f(ev)` called at each interaction (`ev[`val]`, `ev[`cell]`, `ev[`gest]`) |
| `umod(`on, "Module", `channels, f)` | `f(ev)` called when the number of channels of the track changes (`ev[`val]` its outputs, `ev[`cell]` its inputs) |
| `umod(`handler, "Module", f)` | the function of all interactions without their own |
| `umod(`run, "Module")` | runs its script again |
| `umod(`power, "Module" [, on])` | reads (1 On, 0 Off) or sets its On/Off button |
| `umod(`show, "Module")` | opens the module in the current tab (1; 0: no room) |
| `umod(`menu, "Module", "A\|B\|C")` | a menu at the mouse (`#` greyed, `!` checked, `>`/`<` a sub-menu, empty item: a separator); the item chosen (1 ..., a greyed item counts, a sub-menu header does not), 0: none |
| `umod(`menu, "Module", "A\|B", `config [, c])` | the items, then the configurations of Espaces (`c` checked): a configuration chosen gives its number, the item `i` gives `-i`, 0: none |
| `umod(`get, "Module", `mat [, i, j])` | a matrix: a copy of its values (a new block, `m[(i - 1) * cols + j - 1]`), or the cell `i, j` (from 1) |
| `umod(`set, "Module", `mat, i, j, v)`, `umod(`set, "Module", `mat, m)` | writes a cell, or copies the block `m` (not for a projector: read only) |
| `umod(`size, "Module", `mat [, rows, cols])` | `array(rows, cols)`, or a new size |
| `umod(`bind, "Module", `mat, m, rows, cols)` | shows the block `m` of the script: the script writes `m`, the display follows |
| `umod(`bind, "Module", `mat, `Projector, n)`, `umod(`bind, "Module", `mat, 0)` | shows the current weights of projector `n`; back to its own source |
| `umod(`bind, "Module", `mat, `config, c)` | shows the gains of configuration `c` (as the projectors hear it; read only: `umod(`get ...)` reads them, for `call(`target ...)`) |
| `umod(`bind, "Module", `mat, `Projector, n, `config)` | shows the gains of the configuration that projector `n` uses (follows its changes) |
| `umod(`size, "Module", `mat, rows, cols)` on a matrix bound to a projector or a configuration | the part shown (from the first cell); a new `bind` gives back the size of the track |

Errors 0882 ... 0897, 0900 ... 0902, 0904.

The **Target mode** of a projector: a script writes the target matrix, Espaces goes to it sample by sample (as a morphing
between two configurations); the projector stays in manual mode and ignores the loads of configurations meanwhile.

| Call | Effect |
|---|---|
| `call(`target, n, m, rows, cols [, t])` | projector `n` goes to the gains of the block `m` (`m[(i - 1) * cols + j - 1]`: input `i` on output `j`, kept in 0 ... 1) in `t` seconds (by default its Morph; 0: at once) |
| `call(`target, n, 0)` | releases it: its configuration again, with its Morph |
| `call(`target, n)` | 1 if a script drives it |
| `call(`cpu [, k])` | the load of the audio of Espaces, a share of one core (mean over about 0.3 s ; `k` : 0 inputs, 1 projectors, 2 reverbs, 3 outputs, 4 `@block`, -1 the peak of the last second, 5 the step of the interpolations: 1, or 4 ... 128 samples when the audio is loaded) |

A projector driven by a MetaSurface or a Sound Brush refuses it (error 0903). A `matrix` element bound to the projector
shows its current weights moving toward the target (`Scripts/Tools/Espaces/CMGS-Tool-ESP-Morphing.mSL`).

**Rule: a user module whose interactions are handled by functions must name its script** (`script "file.mSL"`). The
description is saved with the project, but the functions given by `umod(`on ...)` and `umod(`handler ...)` are not:
when the project is opened again, the script is run again and gives them back. The script is the code of the module:
it registers the functions and may define the module too (the same script is not run twice). A module without `script`
that receives a function from a script file takes that file as its script by itself (a line in the log says so).
A module whose script is not found or not compiled shows it under its title (a clic runs it again).

Deleting a user module (`UserModule "name" remove End`, or Studio > Action > Remove a user module...) gives its
projectors back the state they had before it (configuration, mode, status, morphing); removing it from a tab does not.


<!-- ===== 04-Espaces-modules.md ===== -->

# Espaces modules: exact names

A Layout (see `03-Espaces-settings.md`) names the modules exactly as below (the case is ignored, the spelling is not).
The user can also add a module by hand: Shift + right clic in the window, Studio menu, sub-menu *Modules*.

## Diffusion and projectors

| Module | What it shows / does |
|---|---|
| `Global` | the general settings: **Inputs n, Outputs n** (the channels used, 2 ... 128, chosen by hand in cells 0 and 1: no settings keyword), the current projector, Run / Hold / Freeze, the configuration file (File 1 ... 9), Volume and Adjust faders, one volume fader per projector |
| `Projectors` | the 16 projectors at a glance: state (Off, Active, Mute, Solo), mode; clic: Active / Mute |
| `Projector A` ... `Projector H` | one projector each (A shows projector 1, B projector 2 ...): state, mode, bank/group/item, diffusion, morphing, blur, volume, source, input/output diffusions |
| `Configurations` | three views (cell 1): the diffusions, the sources, the loudspeaker layouts (`Speakers`: the named layouts and the one in use; left click: put in use; right click: edit in Edit A ... D, rename, copy, export, delete); export of the configuration |
| `Banks` | the banks of diffusions (named Scenes until December 2026): 16 banks of 16 groups of 16 items, edited, copied, exported |
| `Conf Editor` | a matrix editor of the weights of a diffusion |
| `Trajectories` | the library of trajectories |

## Space

| Module | What it shows / does |
|---|---|
| `Space A` ... `Space D` | a 3D view of the room, the loudspeakers and one spatial projector (A shows projector 1 ...): source, law, trajectories A ... H, animation; mouse modes Room, Path, Trajectory, Sources, Head |
| `Edit A` ... `Edit D` | 3D point editors: a path, a loudspeaker or source layout drawn by hand; kind Speakers: menu Action (or the menu of the name) makes the points the loudspeakers of Espaces (the layout in use, or a named layout, new or replaced; point k = loudspeaker k) |
| `Curves A` ... `Curves D` | the curves library (motion dynamics, modulations) |
| `Listener A` ... `Listener D` | a stereo listening point in the room (headphones, stereo mix-down) |

## Surfaces and modulation (advanced)

| Module | What it shows / does |
|---|---|
| `MetaSurface A` ... `MetaSurface D` | diffusions placed on a 2D surface, a brush interpolating them into a projector (Edit / Play / Off) |
| `Sound Brush A` ... `Sound Brush D` | a brush painting the matrix of a projector (Edit / Play / Off) |
| `Meta-Block A` ... `Meta-Block H` | modulation blocks (LFO, Random, Math) feeding the modulation inputs |
| `Meta-Edit A` ... `Meta-Edit D`, `Meta-Set A` ... `Meta-Set D` | meta-algorithms: groups of modulation blocks with parameters and presets |

## Sound and metering

| Module | What it shows / does |
|---|---|
| `Reverb A` ... `Reverb D` | the four reverbs; projector sends and dry levels |
| `VU meter A` ... `VU meter D` | level meters of the outputs |
| `Limiter A` ... `Limiter D` | output limiters (recommended with reverbs and many sources) |
| `Bass` | the bass manager: On/Off, order, law, LFE low-pass, Check (the assignments in the log), Export; crossover, Sub and LFE gains |

## System

| Module | What it shows / does |
|---|---|
| `System Log` | the log: settings read, messages of the scripts, errors `ERR: nnnn`. **Always keep it visible while trying a script.** |
| `mSL Console` | type an mSL expression, paste a script (Cmd+V) |
| `Settings` | exports the state as mSL scripts (session, profile), keeps scripts dropped on it |
| `GUI` | the look (theme, sizes) |
| `Main Status`, `Memory 1`, `Memory 2`, `Scheduler`, `Processes Manager` | technical information (rarely useful) |

User modules (`UserModule "name"`) are also modules: once defined, a Layout can name them like the others.

## Usual layouts

- Discovering: one tab with `Projector A`, `Space A` | `System Log`.
- Concert with diffusions: `Projectors`, `Projector A`, `Projector B` | `Configurations` | `VU meter A`, `Limiter A`.
- Spatial work: `Space A` (large pane) | `Projector A`, `Curves A`, `System Log`.
- Reverb: `Reverb A`, `Projector A` | `VU meter A`, `Limiter A`.
- Panes are 1 to 4 per tab; a pane holds its modules from top to bottom.


<!-- ===== 05-Examples.md ===== -->

# Examples (scripts checked on Espaces)

Each example is a complete `.mSL` file, which may be run again: a diffusion or a preset number already used is an
error, so a script starts with `clear` (everything erased) or with `remove conf n` / `remove prop n` for the numbers it
defines. Imitate their form: comments, one `settings(data(...))` per subject, the
result printed, `wait(0.5)` after the settings. They assume the conventions below; adapt the numbers to the user's
installation.

**The ring of 8 used in the examples**: loudspeakers 1 to 8 clockwise seen from above, 1 front left, 2 front right,
3 and 4 on the right side, 5 rear right, 6 rear left, 7 and 8 on the left side. The REAPER track has 8 channels (or
more), the stereo sound arrives on channels 1 (left) and 2 (right), and the module Global shows Inputs 2 (or more) and
Outputs 8.

## 1. A stereo on a ring of 8: five diffusions, chosen by hand or at random

```
// Example 1 : a stereo (channels 1-2) on a ring of 8 loudspeakers.
// Five diffusions in group 1 of bank 1 ; projector 1 plays them by hand (preset 1) or at random (preset 2).
// CAUTION : clear erases the diffusions, banks, presets, sources and loudspeakers of the project.
var r = settings(data(
    clear
    vol 0  vadj 0  morpht 3
    conf 1 "Frontal"     : 1 > 1 ; 2 > 2 ;
    conf 2 "Large"       : 1 > 1, 8 -3 ; 2 > 2, 3 -3 ;
    conf 3 "Enveloppant" : 1 > 1, 8, 7, 6 ; 2 > 2, 3, 4, 5 ;
    conf 4 "Arriere"     : 1 > 6 ; 2 > 5 ;
    conf 5 "Croise"      : 1 > 2, 4 ; 2 > 1, 7 ;
    end
    // Random 1 draws among the 16 items of the group : the 5 diffusions repeated, none empty
    bank 1
    group 1   1 2 3 4 5   1 2 3 4 5   1 2 3 4 5   3
    end
    prop 1 (default Active Manual morpht 4 sgi 1 1 1)              // by hand, starting on "Frontal"
    prop 2 (default Active Random1 morpht 6 rdelay 15 sgi 1 1 1)   // a new diffusion every 7.5 to 22.5 s
    pload 1 1 ;
));
print(sprintf(0, "Example 1 : %d", r));    // 0 : everything was read
wait(0.5);
```

To go to the random mode later: `settings(data( pload 1 2 ; ));`. In the module *Projector A*, the cells Bank,
Group, Item and Config choose the diffusion by hand.

## 2. A stereo turning slowly around the room (spatial projector)

```
// Example 2 : the loudspeaker positions, a stereo source, projector 1 moving it on a slow circle.
var r = settings(data(
    // the ring of 8 in a cube [-1, 1], room of 6 x 6 x 3 m ; y : back to front
    hppos clear ;
    hppos frame -1 1  size 6 6 3
        1 < -0.3827  0.9239 0,   2 <  0.3827  0.9239 0,
        3 <  0.9239  0.3827 0,   4 <  0.9239 -0.3827 0,
        5 <  0.3827 -0.9239 0,   6 < -0.3827 -0.9239 0,
        7 < -0.9239 -0.3827 0,   8 < -0.9239  0.3827 0 ;
    // the source : two points 0.6 apart, channel 1 on the left, channel 2 on the right
    source 1 : 1 < -0.3 0 0, 2 < 0.3 0 0 ;
    // a number of diffusion or preset already used is an error (0202, 0223) : remove them first, so that the
    // script may run again (removing a number not used is not an error)
    remove conf 1  remove prop 1
    // the projector passes its two channels unchanged to the source
    conf 1 "Stereo" : 1 > 1 ; 2 > 2 ;
    bank 1  group 1  1
    end
    prop 1 (default Active Manual sgi 1 1 1 space 1)
    pload 1 1 ;
));
print(sprintf(0, "Example 2, configuration : %d", r));
wait(0.5);

// the motion : a circle of radius 0.8, 2 turns per minute, energy shared by the nearest loudspeakers
r = settings(data(
Space 1  mode Trajectory  space 1
    law Equal  reach 0.5  level 0
    A Circle  radius 0.8
    anim On  speed 2  pace Path
    frame Trajectory  limit On
End
));
print(sprintf(0, "Example 2, motion : %d", r));
wait(0.5);
```

`speed -2` turns the other way; `frame Absolute` keeps left on the left of the room instead of following the motion.
A module *Space A* shows the room, the loudspeakers and the source.

## 3. A shared room: reverb A for projector 1

```
// Example 3 : the reverb A (preset Salle) fed by projector 1 at -12 dB, its dry sound kept at 0 dB.
var r = settings(data(
Reverb A  on On  preset Salle  return -6
    send 1 -12  dry 1 0
End
));
print(sprintf(0, "Example 3 : %d", r));
wait(0.5);
```

Lower `return` or the sends if it is too strong; keep a module *Limiter A* on the outputs.

## 4. A stereo listening point for headphones on outputs 9-10

```
// Example 4 : listener A at the centre of a 6 x 6 x 3 m room, an ORTF pair, written on channels 9 and 10.
// mode Add : the 8 loudspeakers keep playing (mode Replace would silence them all).
// The REAPER track needs 10 channels ; channels 9-10 are routed to the headphones.
var r = settings(data(
Listener A  output Stereo  channel 9  mode Add  level 0
    room 6 6 3  at 3 3 1.6  yaw 0
    pair ORTF
End
));
print(sprintf(0, "Example 4 : %d", r));
wait(0.5);
```

## 5. A window arranged for this work (Layout)

```
// Example 5 : two tabs. A Layout is alone in its settings call.
// CAUTION : the modules of tabs 1 and 2 are replaced (the other tabs are kept) ; to add tabs instead, use numbers
// after the user's tabs (settings(data( Layout Dump )) writes the current layout in the log).
var r = settings(data(
Layout
    Tab 1  name "Espace"  panes 2  pane1 "Space A"  pane2 "Projector A" "Global" "System Log"
    Tab 2  name "Salle"   panes 2  pane1 "Reverb A" "Listener A"  pane2 "VU meter A" "Limiter A"
    Current 1
));
print(sprintf(0, "Example 5 : %d", r));
```

## 6. A user module: a small control panel with an On/Off button

```
// Example 6 : a module "Stereo 1" : the On/Off button, the state of projector 1, its volume, its diffusion typed.
var r = settings(data(
UserModule "Stereo 1"  short "Stereo1"  power On
    pad    etat   cells "Actif|Muet|Solo|Arret"  bind Projector 1 status
    slider vol    bind Projector 1 volume  label "Volume"
    slider morph  bind Projector 1 morph   label "Morphing"
    diffusion diff  bind Projector 1  init "1 > 1 ; 2 > 2"
End
));
print(sprintf(0, "Example 6 : %d", r));
wait(0.5);
```

The module is then in the Studio menu (sub-menu User), or in a Layout: `pane1 "Stereo 1"`.

## 7. A timed sequence

```
// Example 7 : projector 1 goes through presets 1 and 2 of example 1, twice, 30 s each.
var k = 0;
while (k < 2) (
    settings(data( pload 1 1 ; ));
    print("manual");
    wait(30);
    settings(data( pload 1 2 ; ));
    print("random");
    wait(30);
    k += 1;
);
```

The script runs in a thread of its own; the sound goes on meanwhile. The module *Processes Manager* counts the
running scripts; with Cmd held down, its cell Kill Scripts stops them all.


<!-- ===== 06-Error-codes.md ===== -->

# Error codes (Espaces and mSL)

A line `ERR: nnnn ...` of the System Log, or the result `nnnn` of `settings(...)`, gives the code below. The texts
are in French (the language of the CMGS sources): translate them for the user. `tous`: every CMGS plugin.
In the module *mSL Console*, `? nnnn` shows the explanation and the detail of the last occurrence.

Families: 02xx the configuration (conf, bank, group, prop, actions); 08xx user modules; 1xxx to 23xx the
language (compilation, execution) and the shared rubrics (Layout, GUI, Curve); 24xx and 25xx the Espaces
settings blocks (hppos, Edit, MetaSurface, Sound Brush, Space, Listener ...).

- **0202** (Espaces) Settings : cette configuration est déjà définie, et différente ; le chargement est annulé (règle redefine Cancel, par défaut pour conf ; voir redefine Warn, Keep, Replace).
- **0203** (Espaces) Table de diffusion : erreur de syntaxe dans une déclaration de diffusion.
- **0204** (Espaces) Table de diffusion : numéro de canal incorrect ou manquant dans une diffusion.
- **0206** (Espaces) Table de diffusion : le caractère « > » est attendu.
- **0207** (Espaces) Table de diffusion : numéro de paquet d’actions incorrect (1 à 16).
- **0208** (Espaces) Table de diffusion : numéro d’opération incorrect dans un paquet d’actions.
- **0209** (Espaces) Table de diffusion : un volume est attendu après dB.
- **0210** (Espaces) Table de diffusion : conf ou prop est attendu après remove.
- **0211** (Espaces) Table de diffusion : numéro de groupe manquant ou incorrect.
- **0212** (Espaces) Table de diffusion : numéro de diffusion attendu après remove conf.
- **0213** (Espaces) Table de diffusion : diffusion non définie (dans un groupe, ou après pad).
- **0214** (Espaces) Table de diffusion : trop de diffusions après pad.
- **0215** (Espaces) Table de diffusion : plus de 16 diffusions dans un groupe.
- **0216** (Espaces) Table de diffusion : volume incorrect (vol).
- **0217** (Espaces) Table de diffusion : ajustement de volume incorrect (vadj).
- **0218** (Espaces) Table de diffusion : temps de morphing incorrect (morpht).
- **0219** (Espaces) Table de diffusion : mode incorrect (opmod).
- **0220** (Espaces) Table de diffusion : délai aléatoire incorrect (rdelay).
- **0222** (Espaces) Table de diffusion : numéro de banque attendu.
- **0223** (Espaces) Settings : ce préset (prop) est déjà défini, et différent ; le chargement est annulé (règle redefine Cancel, par défaut pour prop ; voir redefine Warn, Keep, Replace).
- **0224** (Espaces) Table de diffusion : numéro de préset ou parenthèse attendus après prop.
- **0225** (Espaces) Table de diffusion : numéro de préset ou parenthèse attendus après prop.
- **0226** (Espaces) Table de diffusion : déclaration incorrecte dans un préset.
- **0227** (Espaces) Table de diffusion : déclaration incorrecte dans un préset.
- **0228** (Espaces) Table de diffusion : valeur de morpht attendue dans un préset.
- **0229** (Espaces) Table de diffusion : valeur de rdelay attendue dans un préset.
- **0230** (Espaces) Table de diffusion : diffusion non définie (indiff, outdiff, config) : elle doit être déclarée avant le préset.
- **0231** (Espaces) Table de diffusion : numéro de diffusion attendu (indiff, outdiff, config).
- **0233** (Espaces) Table de diffusion : numéro de diffusion attendu après defaultconf.
- **0234** (Espaces) Table de diffusion : numéro de banque attendu (sgi, pad).
- **0235** (Espaces) Table de diffusion : numéro de projecteur attendu (pload, psave, csave, pfreeze).
- **0236** (Espaces) Table de diffusion : préset non défini (pload ; son numéro, ou son nom).
- **0237** (Espaces) Table de diffusion : numéro ou nom de préset attendu (pload, psave).
- **0238** (Espaces) Table de diffusion : numéro de préset attendu après remove prop.
- **0239** (Espaces) Table de diffusion : numéro de couleur attendu (color).
- **0240** (Espaces) Table de diffusion : numéro de couleur attendu (color).
- **0241** (Espaces) Table de diffusion, préset (prop) : valeur attendue pour blur (0 à 100), hyper (0 à 1), ambitus (2 à 32) ou volume (-120 à 0 dB, ou Off).
- **0250** (Espaces) Table de diffusion : numéro de haut-parleur (1 à 128), frame, size ou « ; » attendu (hppos).
- **0251** (Espaces) Table de diffusion : « < », On, Off ou Sub attendu après un numéro de haut-parleur (hppos).
- **0252** (Espaces) Table de diffusion : position x attendue, un nombre (hppos ; le cadre est vérifié à la fin : 2426).
- **0253** (Espaces) Table de diffusion : position y attendue, un nombre (hppos ; le cadre est vérifié à la fin : 2426).
- **0254** (Espaces) Table de diffusion : position z attendue, un nombre (hppos ; le cadre est vérifié à la fin : 2426).
- **0255** (Espaces) Table de diffusion : On, Off, Sub, « , » ou « ; » attendu (hppos).
- **0256** (Espaces) Table de diffusion : la configuration est trop grande (plus de 34 000 mots ; conf).
- **0259** (Espaces) Table de diffusion : invert : une diffusion déclarée avant (et pas celle-ci) est attendue.
- **0264** (Espaces) Settings, redefine : Cancel, Warn, Keep ou Replace est attendu (précédé ou non d'un genre : conf, prop, source, trajectory, hppos, group, actions, Curve, Meta, UserModule).
- **0265** (Espaces) Settings : cet élément (source, trajectoire, disposition hppos, groupe, action, courbe, Meta, module utilisateur) est déjà défini, et différent ; règle redefine Cancel (annulation du chargement) ou Warn (l'ancien est gardé).
- **0266** (Espaces) Settings, hppos : après hpcolor, un numéro de couleur dans [0, 16] est attendu (0 : aucune couleur).
- **0267** (Espaces) Settings, hppos : la couleur d'un haut-parleur (le nombre après sa position, ou après On, Off, Sub) doit être un numéro dans [0, 16].
- **0269** (Espaces) Table de diffusion : état inconnu de l'analyseur (erreur interne).
- **0297** (Espaces) Table de diffusion : caractère inattendu.
- **0298** (Espaces) Table de diffusion : mot-clé inconnu.
- **0299** (Espaces) Table de diffusion : l'analyseur s'est arrêté (erreur interne).
- **0490** (tous) Écran « Live » : erreur interne en libérant une boîte d'affichage.
- **0491** (tous) Écran « Live » : erreur interne en libérant une boîte d'affichage.
- **0492** (tous) Écran « Live » : erreur interne (boîte d'affichage incohérente).
- **0493** (tous) Écran « Live » : erreur interne en libérant une boîte d'affichage.
- **0505** (tous) Écran « Live » : rien à afficher (avertissement interne).
- **0621** (Espaces, Game Master, Interstys, ScriptMaster) `set(`pval, …)` : ce paramètre appartient à une autre application (il n'est donc pas modifié).
- **0710** (Espaces) Matrices : libération d’une matrice qui n’était pas utilisée : erreur interne.
- **0872** (Espaces) `settings(data( UserModule ... menu ... ))` : menu Configurations est attendu, et le module a besoin d'une diffusion liée à un projecteur (`diffusion ... bind Projector n`).
- **0873** (Espaces) Module utilisateur, Save as new configuration... : un numéro de 1 à 4094 non défini est attendu (Replace configuration remplace une configuration existante), ou un nom qui n'est pas celui d'une autre configuration.
- **0874** (Espaces) Module utilisateur, menu Configurations : aucun numéro de configuration libre, ou pas de mémoire.
- **0882** (Game Master, Espaces, Interstys, ScriptMaster) `settings(data( UserModule ... ))` : un nom est attendu après UserModule ("nom", non vide).
- **0883** (Game Master, Espaces, Interstys, ScriptMaster) `settings(data( UserModule ... ))` : une valeur hors de sa plage (columns 1 à 16, lines 1 à 16, groups 1 à 16, bind : le numéro de l’objet, conf 1 à 4095 ; scale log : 0 < min < max, sans bind), une clé qui ne s’applique pas à l’élément (cells, roles, lines : pad ; groups : dial ; label, fmt, min, max : slider, dial, value ; default : de même, et un pad sans bind, l’une de ses cases, à partir de 0 ; conf, init : diffusion), une clé avant tout élément, ou un élément lié deux fois.
- **0884** (Game Master, Espaces, Interstys, ScriptMaster) `settings(data( UserModule ... ))` : un "texte" est attendu après la clé (un mot de plus de 8 caractères s’écrit entre guillemets).
- **0885** (Game Master, Espaces, Interstys, ScriptMaster) `settings(data( UserModule ... ))` : bind : un objet de l’application est attendu (Espaces : Projector n), puis un de ses réglages permis pour cet élément (status, mode : pad, value ; volume, morph, blur, delay : slider, dial, value ; config : value, diffusion ; une diffusion peut n’en nommer aucun).
- **0886** (Game Master, Espaces, Interstys, ScriptMaster) `settings(data( UserModule ... ))` : un module trop grand (64 éléments, 4096 caractères au plus), ou trop de modules dans les mêmes settings.
- **0887** (Game Master, Espaces, Interstys, ScriptMaster) `settings(data( UserModule ... ))` : un élément incomplet (un pad sans ses cases ; une diffusion sans bind).
- **0888** (Game Master, Espaces, Interstys, ScriptMaster) Module utilisateur : pas de mémoire pour lui, ou 255 modules utilisateurs déjà définis.
- **0889** (Game Master, Espaces, Interstys, ScriptMaster) `settings(data( UserModule ... ))` : le nom d’un élément a 8 caractères au plus, et n’est pas celui d’un autre élément du module.
- **0890** (Game Master, Espaces, Interstys, ScriptMaster) `settings(data( UserModule ... ))` : le texte d’une diffusion (`init`, ou la matrice identité) n’est pas une diffusion des entrées sur les sorties de la piste (« 1 > 1 ; 2 > 2, 3 0.5 »), ou aucun numéro de configuration n’est libre.
- **0891** (Game Master, Espaces, Interstys, ScriptMaster) `umod(...)` : une commande est attendue en premier argument (`set, `get, `apply, `on, `handler, `run, `power, `show, `menu, `size, `bind, `preset, `onMemory, `memory, `reset ... : le message donne la liste).
- **0892** (Game Master, Espaces, Interstys, ScriptMaster) `umod(..., module ...)` : aucun module utilisateur de ce nom ("nom"), de cet identifiant (1 à 255) ou de ce numéro (257 à 511).
- **0893** (Game Master, Espaces, Interstys, ScriptMaster) `umod(`on ...)`, `umod(`handler ...)`, `umod(`onSave|`onLoad|`onRandom|`onHelp|`onKey|`onMemory ...)` : une fonction (ou 0 pour la retirer) est attendue en dernier argument ; un geste s’écrit `left, `right, `Alt_left, `Shift_left, `Cmd_left, `Cmd_Shift_Alt_right ... ou `key (une ligne tapée).
- **0894** (Game Master, Espaces, Interstys, ScriptMaster) `umod(...)` : pas de mémoire pour les valeurs et les fonctions du module, ou plus de 32 fonctions `on dans un module.
- **0895** (Game Master, Espaces, Interstys, ScriptMaster) `umod(..., module, élément ...)` : le module n’a pas d’élément de ce nom (le nom donné à l’élément dans sa description, par exemple `diff).
- **0896** (Game Master, Espaces, Interstys, ScriptMaster) `umod(`set, module, élément, valeur)` : quatre arguments ; un nombre pour un pad, un slider, un dial, une valeur ; un séparateur n’a pas de valeur.
- **0897** (Game Master, Espaces, Interstys, ScriptMaster) `umod(`apply, module, élément)` : l’élément n’est pas une diffusion.
- **0898** (Game Master, Espaces, Interstys, ScriptMaster) Module utilisateur : une fonction donnée par `umod(`on ...)`, `umod(`handler ...)`, `umod(`onMemory ...)`, etc. n’a pas pu être lancée (pas de processus libre, ou une erreur dans ses arguments) ; le System Log donne l’erreur.
- **0899** (Game Master, Espaces, Interstys, ScriptMaster) Module utilisateur : son script (`script "fichier"`) est introuvable ; cherché tel quel s’il contient un « / », sinon dans le dossier Data du projet, puis dans REAPER/Data/CMGS.
- **0900** (Game Master, Espaces, Interstys, ScriptMaster) `umod(`power, module [, on])` : le module n’a pas de bouton On/Off (`power` dans sa description), ou on n’est pas un nombre (0 : Off).
- **0901** (Game Master, Espaces, Interstys, ScriptMaster) `settings(data( UserModule ... ))` : un élément `matrix` sans taille (`rows n cols n`) ni lien (`bind Projector n`), un `bind` avec un réglage (une matrice montre les poids de l’objet), ou `scale` suivi d’autre chose que `lin` ou `dB`.
- **0902** (Espaces) `umod(..., module, matrice ...)` : une commande invalide sur un élément `matrix` (`get`, `set`, `size`, `bind`, `on` seulement), une case hors de la matrice, un bloc attendu ou trop petit, une matrice qui montre les poids d’un projecteur (lecture seule), ou `size` / `bind` sur un élément qui n’est pas une matrice.
- **0903** (Espaces) `call(`target, n, m, rows, cols [, t])` : n n’est pas le numéro d’un projecteur, m n’est pas un bloc ou ne contient pas rows × cols valeurs, rows et cols hors de 1 … 128, t négatif, un nombre d’arguments faux, ou le projecteur est piloté par une vue d’une MetaSurface ou d’une Sound Brush.
- **0904** (Espaces) `umod(`menu, module, "A|B|C" [, `config [, c]])` : les articles ne sont pas une chaîne, un argument après eux n’est pas `config, ou la configuration cochée n’est pas un nombre.
- **0905** (Espaces) Module utilisateur : l’élément `plan` n’existe que dans une application qui a un plan à montrer (la Scène d’Espaces).
- **0906** (Game Master, Espaces, Interstys, ScriptMaster) `umod(`dots, module, pad, cell, c1 [, c2 [, c3]])` : l’élément n’est pas un pad sans `bind`, la case n’est pas un nombre de 0 à 63, ou une couleur n’est ni un nombre de 0 à 0xFFFFFF, ni `mute, ni `solo, ni -1 (aucune).
- **0907** (Game Master, Espaces, Interstys, ScriptMaster) Préset d’un module utilisateur (`UserModule "nom" preset n "ident" … End`) : un nom d’élément suivi de sa valeur (nombre ou chaîne) est attendu ; après `onLoad`, des nombres, des chaînes ou des symboles ; puis `End`.
- **0908** (Game Master, Espaces, Interstys, ScriptMaster) Préset d’un module utilisateur : le module n’existe pas, ou aucun de ses pads n’a la clé `presets`.
- **0909** (Game Master, Espaces, Interstys, ScriptMaster) `umod(`preset, module, `save|`load [, n])` : n n’est pas un nombre de 1 à 32 ; ou un préset est déjà en cours de lecture ou d’écriture. `umod(`reset, module)` : de même. `umod(`random, module, x)`, `umod(`memory, module, x)` : x n’est pas un nombre de 0 à 100.
- **0910** (Game Master, Espaces, Interstys, ScriptMaster) Préset d’un module utilisateur : le fichier n’existe pas (dossier Data du projet, puis REAPER/Data/CMGS-data/Presets), ou n’a pas pu être lu.
- **0911** (Game Master, Espaces, Interstys, ScriptMaster) Préset d’un module utilisateur : le fichier n’a pas pu être écrit (CMGS-auxiliary.eel arrêté, trop ancien ou occupé ; texte trop long).
- **0912** (Game Master, Espaces, Interstys, ScriptMaster) Préset d’un module utilisateur : la fonction `onSave` a échoué, dure plus de 10 s, ou n’a pas rendu un `array(...)` de nombres, de chaînes et de symboles. Rien n’est écrit.
- **0913** (Game Master, Espaces, Interstys, ScriptMaster) umod(`help ...) : forme incorrecte (`clear, `show, `hide, `title et un texte, des textes, `color ou `back et une couleur 0xRRGGBB).
- **0914** (tous) settings(data( ... £ nom ... )) : aucune variable externe de ce nom (elle se déclare avant : ext nom = valeur), ou elle n’a pas de valeur, ou c’est un bloc ou une fonction. Un nombre, une chaîne ou un symbole est attendu.
- **0916** (tous) umod(`instance, module [, `a [, `b ...] [, `own]]) : les noms (symboles) de 1 à 4 instances, ou 0, sont attendus.
- **0917** (Game Master, Espaces, Interstys, ScriptMaster) Menu Studio, Tools : la liste des outils n’a pas pu être lue : CMGS-auxiliary.eel ne tourne pas, est trop ancien (il faut la version 1.14 : relancer REAPER), ou est occupé.
- **1001** (tous) Compilateur : mémoire insuffisante pour compiler.
- **1002** (tous) Compilateur : débordement d'une table (par exemple un appel de plus de 250 arguments : pour une longue liste de constantes, employez `data`).
- **1003** (tous) Compilateur : mémoire insuffisante pour la table des variables locales.
- **1010** (tous) Compilateur : erreur en créant la table des constantes.
- **1016** (tous) Création d'un processus impossible : plus de place.
- **1025** (tous) Mémoire dynamique : initialisation impossible (zone de moins de 131 072 mots, ou déjà initialisée).
- **1026** (tous) Mémoire dynamique (erreur système) : un bloc semble hors de la mémoire.
- **1027** (tous) Mémoire dynamique (erreur système) : un bloc libre n'a pas le type « free ».
- **1028** (tous) Mémoire dynamique (erreur système) : bloc plus petit que prévu.
- **1029** (tous) Mémoire dynamique (erreur système) : les tailles de début et de fin d'un bloc diffèrent.
- **1030** (tous) Mémoire dynamique (erreur système) : le type de fin de bloc n'est pas celui d'un bloc libre.
- **1031** (tous) Mémoire dynamique (erreur système) : élément de liste incorrect.
- **1032** (tous) Mémoire dynamique : le bloc relu après allocation est incorrect.
- **1033** (tous) Mémoire dynamique : plus de bloc libre ; le processus qui demandait de la mémoire s'arrête.
- **1034** (tous) Mémoire dynamique (erreur système) : bloc libre suivant invalide.
- **1035** (tous) Mémoire dynamique (erreur système) : bloc libre précédent invalide.
- **1036** (tous) Mémoire dynamique (erreur système) : élément de liste incorrect.
- **1037** (tous) Mémoire dynamique (erreur système) : erreur en tête de liste.
- **1038** (tous) Mémoire dynamique (erreur système) : erreur en fin de liste.
- **1039** (tous) Mémoire dynamique (erreur système) : un bloc semble hors de la mémoire.
- **1040** (tous) Mémoire dynamique endommagée.
- **1100** (tous) Appel de `malloc` incorrect (nombre d'arguments).
- **1104** (tous) `sprintf` : trop de paramètres.
- **1271** (tous) Compilateur : impossible d'allouer la mémoire nécessaire.
- **1272** (tous) Compilateur : impossible d'allouer la mémoire nécessaire.
- **1273** (tous) Compilateur : impossible d'allouer les structures de compilation.
- **1274** (tous) Compilateur : impossible d'allouer les structures de compilation.
- **1275** (tous) Compilateur : tables des variables non disponibles.
- **1276** (tous) Compilateur : allocation de mémoire impossible.
- **1277** (tous) Compilateur : allocation de mémoire impossible.
- **1278** (tous) Compilateur : impossible d'allouer les chaînes constantes.
- **1279** (tous) Compilateur : trop de constantes statiques.
- **1423** (tous) Table des variables « semi-locales » (`loc`) pleine : impossible de la mettre à jour.
- **1601** (tous) Ordonnanceur : plus d'entrée libre pour une nouvelle tâche.
- **1602** (tous) Ordonnanceur : trop de tâches actives.
- **1603** (tous) Ordonnanceur : libération d'une entrée de tâche invalide (erreur interne).
- **1604** (tous) Ordonnanceur : libération d'une entrée de tâche encore attachée à une liste (erreur interne).
- **1619** (tous) Débordement de la pile (expression trop profonde, ou récursion trop profonde) : le processus s'arrête.
- **1620** (tous) Une fonction est attendue (appel d'une valeur qui n'est pas une fonction).
- **1621** (tous) Appel de fonction : nombre d'arguments incorrect.
- **1622** (tous) Une fonction est attendue.
- **1623** (tous) Appel de fonction : paramètres incorrects.
- **1627** (tous) Affectation à l'adresse 0 (variable non initialisée).
- **1628** (tous) Affectation à l'adresse 0 (variable non initialisée).
- **1629** (tous) Écriture indexée hors d'un bloc (indice négatif ou trop grand), ou hors de la partie utilisée de la pile.
- **1630** (tous) Écriture indexée dans quelque chose qui n'est pas un bloc (par exemple un tableau non défini, qui vaut 0).
- **1631** (tous) `poke` : arguments ou adresse incorrects.
- **1632** (tous) `settings` (ou `table`) appelé sans argument.
- **1633** (tous) `settings` : plus de 1024 arguments (utiliser un bloc `data`).
- **1634** (tous) Écriture `` t[`clé] = v `` dans une table associative : la clé n’y est pas (un bloc ne s’agrandit pas ; prévoir la paire à sa création).
- **1640** (tous) `settings(data( GUI ... ))` : une clé est attendue (theme, shade, size, style, tabs, variant, fonts, palette, hue, chroma, light, danger, hover, disabled, fadetime, title, tcolor, tstyle, tfont, fontlist, mframe, mradius, mthick, mcolor, mlight, tabcount, adjust, ucolor, assign, ptext, bold, ftext, fbold, fwidth, gapx, gapy, corners, fade, extend, select, contrast, frame, radius, thick, color, opacity, defaults, default, restore) ; après default (le défaut de l'utilisateur), size et tabcount ne sont pas acceptés, ni restore (theme l'est depuis le 2026-11-28).
- **1641** (tous) `settings(data( GUI ... ))` : une valeur hors de sa plage.
- **1642** (tous) `settings(data( GUI ... ))` : une valeur parmi celles de la clé est attendue (frame : None, Rect, Round ; color : Cell, Lighter, Darker, Grey ; extend, bold, fbold : Off, On ; tcolor : Border, Accent, Text ; tstyle : Std, Bold, Italic, BoldItalic ; tfont : Std, le numéro d'une police de la liste ou son nom entre guillemets (liste pleine : 16) ; fontlist : des noms de polices entre guillemets (16 au plus) ou Std ; mframe : Auto, None, Rect, Round ; mcolor : Border, Accent, Text, Grey ; style : Classic, Soft ; tabs : Style, Always, Hover ; variant : Std, Faded, Text, Outline ; palette : Theme, Mono, Analog, Complement, Spectrum, Muted, Pastel, Contrast ; danger : Red, Palette ; adjust : un rôle (Action, Choice, Navigation, Value, Object, State, Danger, Alert, Mute, Solo, Off, Information, Empty, ou Identity suivi d'une lettre A ... P), une palette ou reset ; theme : 0 ... 11 ou un nom entre guillemets, "Light Blue" (ou "Default"), "Black", "Tron", "Light Cyan", "Orange", "Blue", "Dark Cyan", "Dark Green", "Dark Red", "Light Amber", "Neon Green", "Light Magenta").
- **1643** (tous) `settings(data( GUI tabcount n ))` : moins d'onglets refusé, pas assez d'onglets vides (seuls les onglets sans module ni affichage live sont supprimés : les derniers d'abord, puis ceux du milieu) ; rien n'est changé.
- **1644** (tous) `settings(data( Layout ... ))` : une clé est attendue (Clear, Tabs, Tab, Height, Current, Dump) ; après Tab n : name, panes, widths, live, pane1 ... pane4 ; live : On ou Off.
- **1645** (tous) `settings(data( Layout ... ))` : un nombre hors de sa plage (Tab, Tabs, Current : 1 ... 16 ; panes : 1 ... 4 ; widths : 1 ... 100000 ; Height : 0 ... 100000).
- **1646** (tous) `settings(data( Layout ... ))` : un texte entre guillemets est attendu (Tab n name "nom", Height "module" h).
- **1647** (tous) `settings(data( Layout Tabs n ))` : moins d'onglets refusé, pas assez d'onglets vides (mettre Clear avant) ; rien n'est changé.
- **1648** (tous) `settings(data( Layout Height "module" h ))` : aucun module de ce nom.
- **1649** (tous) `settings(data( GUI assign ... ))` ou Cmd + Alt + clic droit sur une cellule : trop d'étiquettes de pads (64), trop de types donnés aux cellules (128) ou de règles (64 : un type quand la cellule montre un texte).
- **1650** (Espaces) `settings(data( Curve id ... ))` : un numéro de courbe (1 à 64) ou un nom est attendu, ou plus de courbe libre pour un nouveau nom.
- **1651** (Espaces) `settings(data( Curve ... name ... ))` : un nom de 1 à 31 caractères, sans guillemet, est attendu ; ou ce nom est celui d’une autre courbe.
- **1652** (Espaces) `settings(data( Curve ... ))` : type Env, Wave, HEnv, QWave ou HWave ; periodic On ou Off.
- **1653** (Espaces) `settings(data( Curve ... points ... ))` : des points x y c (2 à 128), x de 0 à 1 sans décroître, c de −1 à 1.
- **1654** (Espaces) `settings(data( Curve ... points ... ))` : un y hors de la plage du type (0 à 1 pour Env et HEnv, −1 à 1 pour les formes d’onde).
- **1655** (Espaces) `settings(data( Curve ... sustain ... ))` : un numéro de point de la courbe, ou Off ; seule une enveloppe (Env) a un point de sustain.
- **1656** (Espaces, Interstys) Curves, export : pas de courbe, le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n’a pas pu être écrit.
- **1657** (Espaces, Interstys) `curve(`samples, c, a [, type])` ou `curve(`points, c, a [, type])` : les arguments ; c, un numéro de courbe (1 à 64) ou un nom ; le mode samples : les types Env et Wave seulement.
- **1658** (Espaces, Interstys) `curve(...)` : le troisième argument, un bloc (malloc, array, data) ; le mode samples : 2 à 4096 valeurs ; le mode points : 2 à 128 points x y c (x de 0 à 1 sans décroître, y dans les bornes du type, c de -1 à 1).
- **1659** (Espaces, Interstys) `curve(...)` : un nouveau nom, mais aucune courbe libre (64 courbes).
- **1666** (tous) Les mots 0 à 7 de la mémoire ont été modifiés (erreur grave, mémoire endommagée).
- **1667** (tous) Les mots 0 à 7 de la mémoire ont été modifiés (erreur grave, mémoire endommagée).
- **1668** (tous) Les mots 0 à 7 de la mémoire ont été modifiés (erreur grave, mémoire endommagée).
- **1669** (tous) Les mots 0 à 7 de la mémoire ont été modifiés (erreur grave, mémoire endommagée).
- **1670** (tous) Les mots 0 à 7 de la mémoire ont été modifiés (erreur grave, mémoire endommagée).
- **1675** (tous) Compilateur : structure interne incorrecte.
- **1677** (tous) Création de la table des variables « semi-locales » d'un processus impossible (dictionnaire plein).
- **1717** (tous) Une erreur a déjà été détectée : le script n'est pas lancé.
- **1796** (tous) Copie d'un bloc impossible : mémoire insuffisante.
- **1901** (tous) Instruction illégale « 0 » : code exécutable endommagé.
- **1980** (tous) Interprète invalide (erreur interne).
- **1983** (tous) Compilateur invalide (erreur interne).
- **1999** (tous) Paramètre de `compile` incorrect (une chaîne est attendue).
- **2011** (tous) Compilateur : chaînage interne rompu (erreur à la libération).
- **2101** (tous) Conversion d'une chaîne en nombre : chaîne vide.
- **2103** (tous) Conversion d'une chaîne en nombre : chaîne vide ou caractère illégal.
- **2104** (tous) Conversion d'une chaîne en nombre : aucun chiffre après le « e » de l'exposant.
- **2105** (tous) Conversion d'une chaîne en nombre : un nombre est attendu après le signe « - » ou « + ».
- **2106** (tous) Conversion d'une chaîne en nombre : caractère inattendu.
- **2201** (tous) Erreur de syntaxe sur un opérateur.
- **2202** (tous) Erreur de syntaxe : opérande incorrect.
- **2203** (tous) Fin de fichier inattendue.
- **2204** (tous) Caractère inattendu.
- **2205** (tous) Fin de fichier inattendue.
- **2206** (tous) Erreur de syntaxe dans un opérateur.
- **2207** (tous) Opérande manquant.
- **2208** (tous) Fin de fichier inattendue.
- **2209** (tous) Fin de fichier inattendue (chaîne ou constante non terminée).
- **2210** (tous) Fin de fichier inattendue.
- **2220** (tous) Erreur de syntaxe.
- **2221** (tous) Compilateur : erreur de chaînage interne.
- **2222** (tous) Compilateur : erreur de chaînage interne.
- **2223** (tous) Compilateur : erreur de chaînage interne.
- **2224** (tous) Parenthèse ou crochet fermant manquant.
- **2225** (tous) Parenthèses ou crochets mal imbriqués.
- **2226** (tous) Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`.
- **2227** (tous) Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`.
- **2228** (tous) Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`.
- **2229** (tous) Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`.
- **2230** (tous) Erreur de syntaxe dans une déclaration (point-virgule attendu).
- **2231** (tous) Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`.
- **2232** (tous) Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`.
- **2233** (tous) Erreur de syntaxe dans une déclaration `var`, `loc`, `ptr`, `ext` ou `function`.
- **2234** (tous) Caractère invalide dans un `data`.
- **2235** (tous) Erreur dans une instruction `import`.
- **2236** (tous) Opérateur sans ses opérandes : une expression incomplète (par exemple « 2 + ; »).
- **2251** (tous) Erreur dans la définition d'une fonction (`function`).
- **2252** (tous) Erreur dans la définition d'une fonction (`function`).
- **2253** (tous) Erreur dans la définition d'une fonction (`function`).
- **2254** (tous) Erreur dans la définition d'une fonction (`function`).
- **2255** (tous) Erreur dans les paramètres d'une fonction (un « ; » n'est permis que dans la forme variadique `(n; args)`).
- **2256** (tous) Lambda-expression (`function (x) (…)`) : son corps doit suivre ses paramètres (et ses groupes `local(…)`), entre parenthèses.
- **2257** (tous) Lambda-expression (`function (x) (…)`) : une parenthèse ouverte n'est pas fermée.
- **2258** (tous) Trop de lambda-expressions dans un même texte (62 au plus).
- **2259** (tous) Lambda-expression : son code compilé n'est pas trouvé (erreur interne du compilateur).
- **2301** (tous) Identificateur trop long.
- **2302** (tous) Erreur lexicale (caractère ou suite de caractères non reconnus).
- **2303** (tous) Compilateur : ` suivi d'un caractère qui ne donne pas une ponctuation (erreur interne).
- **2331** (tous) Erreur de syntaxe dans une expression entre parenthèses.
- **2332** (tous) Erreur de syntaxe dans des crochets.
- **2333** (tous) Indexation : il faut un identificateur ou une expression avant les crochets.
- **2334** (tous) Erreur dans une construction `gmem[…]`.
- **2335** (tous) Erreur de syntaxe dans un appel de fonction.
- **2336** (tous) Erreur de syntaxe dans un `while`.
- **2337** (tous) Erreur de syntaxe dans un `while`.
- **2338** (tous) Erreur de syntaxe dans une expression entre parenthèses.
- **2341** (tous) Unité inconnue dans une expression.
- **2404** (tous) Le fichier n'a pas pu être ouvert.
- **2405** (tous) Le script n'a pas pu être ouvert.
- **2406** (tous) Pas de processus disponible pour exécuter le script.
- **2407** (tous) Trop de fichiers à compiler en même temps : ce fichier est ignoré.
- **2408** (tous) Impossible de créer un nouveau processus.
- **2409** (tous) Une erreur dans le script a empêché sa compilation (aucun code produit).
- **2410** (tous) Aucun processus disponible.
- **2411** (tous) `thread` : nombre d'arguments incorrect.
- **2412** (tous) Entrée d'ordonnanceur incorrecte (erreur interne).
- **2413** (tous) Code exécutable incorrect.
- **2414** (tous) Processus incorrect.
- **2415** (tous) `thread(`new, …)` : une fonction est attendue.
- **2416** (tous) Code exécutable incorrect.
- **2417** (tous) Pas de pile définie pour le processus (erreur interne).
- **2418** (tous) Pas de table des variables globales (erreur interne).
- **2419** (tous) Pas de table des variables pointeurs (erreur interne).
- **2420** (tous) Pas de table des variables propres (erreur interne).
- **2421** (tous) Appel de fonction : le nombre d'arguments ne correspond pas au nombre de paramètres.
- **2423** (Espaces) hppos frame : deux nombres a b (a < b) ou Metres attendus.
- **2424** (Espaces) hppos size : trois nombres X Y Z attendus (les dimensions en mètres, positives).
- **2425** (Espaces) hppos frame Metres : les dimensions sont nécessaires (size X Y Z).
- **2426** (Espaces) hppos : la position d'un haut-parleur sort du cadre (frame a b : [a, b] ; Metres : [0, X] × [0, Y] × [0, Z] ; sans frame : [−5, 5]) ; le log donne le haut-parleur.
- **2427** (Espaces) hppos : trop d'entrées.
- **2428** (Espaces) hppos : mémoire insuffisante pour les positions.
- **2429** (Espaces) Meta : un nom entre guillemets est attendu (Meta, param, output, preset).
- **2430** (Espaces) Meta : un mot ou une valeur n’est pas celui attendu (block, link, param, output, preset, End ; LFO, Random, Math ; « > » ; un nombre).
- **2431** (Espaces) Meta : trop de blocs (16), de lignes de paramètres (16), de sorties (8), d’entrées d’un bloc (4) ou de métas lus avant l’image suivante (4).
- **2432** (Espaces) Meta : ce n’est pas l’étiquette d’un bloc déclaré avant (block).
- **2433** (Espaces) Meta : ce n’est pas un réglage du bloc (link, param).
- **2434** (Espaces) Meta : aucun méta libre (16 au plus), ou pas assez de blocs libres dans la réserve (64).
- **2435** (Espaces) Meta, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n’a pas pu être écrit.
- **2436** (Espaces) `settings(data( MetaSurface ... meta ... ))` : un numéro de méta (1 à 16) ou un « nom » est attendu.
- **2437** (Espaces) MetaSurface : aucun méta de ce nom (clé meta des settings) ; le bloc Meta « nom » … End doit être lu avant ou dans les mêmes settings.
- **2438** (Espaces) D3_config : l’argument n’est pas une liste de mots (data(…)).
- **2439** (Espaces) Couleur attendue, de 0 à 0xFFFFFF (bgcolor).
- **2440** (Espaces) Fichier de configuration non trouvé.
- **2441** (Espaces) `settings(data( MetaSurface n ... ))` : un numéro de MetaSurface (1 à 32) est attendu.
- **2443** (Espaces) `settings(data( MetaSurface ... ))` : une valeur hors de sa plage (réglages, zone, place, glide, cycle, depth).
- **2444** (Espaces) `settings(data( MetaSurface ... ))` : un mot de la liste de la clé est attendu (surface Rect, Disk ; rule Fixed, Distance ; edge Fade, Full (ou un nombre de 0 à 1) ; brush Mouse, Path ; mode Once, Loop, Back, Reverse ; speed Path, Points ; chain AB, ABC, ABCD ; flip None, X, Y, XY ; dyn Linear, Quad, Cubic, Quartic, Quintic, Exp, Circle, Sine, Elastic, Bounce).
- **2445** (Espaces) `settings(data( MetaSurface ... name ... ))` : un « texte » est attendu.
- **2446** (Espaces) `settings(data( MetaSurface ... zone ... ))` : plus de 32 configurations.
- **2447** (Espaces) `settings(data( MetaSurface ... ))`, `settings(data( Space ... ))` : dyn, modrot, modspeed, modmix : Curve n (1 à 64) ou Curve "nom" (une courbe du projet, ou d’un bloc Curve placé avant) est attendu.
- **2448** (Espaces) `settings(data( MetaSurface ... A ... ))` : une trajectoire est attendue après A, B, C ou D (Space : A à H ; None, Circle, Square, Star, Spiral, Central, Edit A à D, T1 à T128).
- **2449** (Espaces) `settings(data( MetaSurface ... ))` : place ou flip sans A, B, C, D ou path avant.
- **2450** (Espaces) MetaSurface, export : aucune MetaSurface utilisée, le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, ou le texte est trop long : rien n’est écrit.
- **2451** (Espaces) MetaSurface, export : le fichier n’a pas pu être écrit.
- **2452** (Espaces) `trajectory(`xyz, t, a [, `closed])` ou `trajectory(`xy, t, a [, `closed])` : les arguments ; t, un numéro de trajectoire (1 à 128) ou un nom (31 caractères au plus, sans guillemet) ; le quatrième, closed ou open.
- **2453** (Espaces) `trajectory(...)` : le troisième argument, un bloc (malloc, array, data), de 1 à 4096 points (3 nombres par point en mode xyz, 2 en mode xy), les coordonnées de −10 à 10.
- **2454** (Espaces) `trajectory(...)` : un nouveau nom, mais aucune trajectoire vide (128 trajectoires).
- **2455** (Espaces) `settings(data( SoundBrush n ... ))` : un numéro de Sound Brush (1 à 32) est attendu.
- **2456** (Espaces) `settings(data( SoundBrush ... ))` : une clé des MetaSurfaces qu’une Sound Brush n’a pas (zone, aspect, surface, band, stretch, rule, edge).
- **2457** (Espaces) `settings(data( SoundBrush ... inputs ... ))` ou `outputs` : une permutation est attendue, des numéros de 1 à 128 tous différents.
- **2458** (Espaces) Sound Brush, export : aucune Sound Brush utilisée, le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n’a pas pu être écrit : rien n’est écrit.
- **2459** (Espaces) Hppos use : cette disposition des haut-parleurs (son nom, ou son numéro) n’est pas définie (hppos "nom" … ; d’abord).
- **2460** (Espaces) Projet : des enregistrements de la configuration trop grands, perdus au chargement.
- **2461** (Espaces) Configurations, copie ou renumérotation : un numéro de source (1 à 255) ou de diffusion (1 à 4094) est attendu.
- **2462** (Espaces) Configurations : ce numéro est déjà utilisé : supprimer d’abord la source ou la diffusion.
- **2463** (Espaces) Configurations, copie ou renumérotation : un numéro de source (1 à 255) ou de diffusion (1 à 4094) est attendu.
- **2464** (Espaces) Configurations : ce numéro est déjà utilisé : supprimer d’abord la source ou la diffusion.
- **2465** (Espaces) Configurations : la diffusion n’est plus définie.
- **2466** (Espaces) Configurations : pas de mémoire pour la copie.
- **2467** (Espaces) Export (Configurations, Trajectories) : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien (à relancer), ou est occupé : rien n’est écrit.
- **2468** (Espaces) Export (Configurations, Trajectories) : le texte est trop long : rien n’est écrit.
- **2469** (Espaces) Hppos : trop de dispositions nommées des haut-parleurs (64 au plus).
- **2470** (Espaces) Numéro de trajectoire attendu, de 1 à 128 (trajectory).
- **2471** (Espaces) « nom », closed, open ou « : » attendu (trajectory).
- **2472** (Espaces) Coordonnée attendue, de −10 à 10 (trajectory ; ou plus de 4096 points).
- **2473** (Espaces) « , » ou « ; » attendu (trajectory).
- **2474** (Espaces) Trajectoire de GRM Spaces déposée : la bibliothèque est pleine (128).
- **2475** (Espaces) Edit, copie du tracé dans la bibliothèque : elle est pleine.
- **2476** (Espaces) Edit, copie du tracé dans la bibliothèque : il faut au moins 2 points.
- **2477** (Espaces) Export (Configurations, Trajectories) : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien (à relancer), ou est occupé : rien n’est écrit.
- **2478** (Espaces) Export (Configurations, Trajectories) : le texte est trop long : rien n’est écrit.
- **2480** (Espaces) Edit, export : la configuration n’a pas de point.
- **2481** (Espaces) Edit, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien (à relancer), ou est occupé : rien n’est écrit.
- **2482** (Espaces) Edit, export : le texte est trop long : rien n’est écrit.
- **2483** (Espaces) Edit, export : le fichier n’a pas pu être écrit.
- **2484** (Espaces) Edit : la configuration de la bibliothèque a plus de 128 points : elle n’est pas chargée.
- **2485** (Espaces) Edit, export d’une trajectoire (.xml) : il faut au moins 2 points.
- **2486** (Espaces) Edit, settings : un bloc Edit A, B, C ou D est attendu.
- **2487** (Espaces) Edit, settings : name attend un "texte".
- **2488** (Espaces) Edit, settings : kind attend Speakers, Sources ou Trajectory.
- **2489** (Espaces) Edit, settings : une clé (name, kind, closed, smooth, free, point) ou Edit est attendue.
- **2490** (Espaces) Edit, settings : une valeur hors de sa plage (coordonnées, courbures, On / Off).
- **2491** (Espaces) Edit, settings : plus de 128 points.
- **2492** (Espaces) Numéro de source attendu, de 1 à 255 (source).
- **2493** (Espaces) « "nom" » ou « : » attendu après le numéro (source).
- **2494** (Espaces) Numéro de point attendu, de 1 à 128, suivi de « < » (source ; ou plus de 128 points).
- **2495** (Espaces) Coordonnée attendue, entre −1 et 1, ou LFE à la place des trois coordonnées (source).
- **2496** (Espaces) « , » ou « ; » attendu (source).
- **2497** (Espaces) Space (préset) : la source n’est pas déclarée.
- **2498** (Espaces) Space (préset) : un numéro de source (ou Mono) est attendu.
- **2499** (Espaces) Source n : speakers : deux numéros de haut-parleurs, de 1 à 128, le premier au plus égal au second, sont attendus (ou aucun : tous les haut-parleurs).
- **2501** (Espaces) Conf Editor : la configuration n’est pas définie (chargement, Add, Subtract).
- **2502** (Espaces) Conf Editor : un numéro de configuration entre 1 et 4094 est attendu (Save as, Rename).
- **2503** (Espaces) Conf Editor : (plus utilisé depuis le 2026-11-21 : une matrice vide est enregistrée comme une configuration sans source).
- **2504** (Espaces) Conf Editor : plus de mémoire pour la configuration.
- **2505** (Espaces) Conf Editor : le ring est plein (64 configurations) : en retirer une d’abord.
- **2506** (Espaces) Conf Editor : plus de numéro libre pour une nouvelle configuration.
- **2507** (Espaces) Conf Editor : un facteur entre 0.1 et 10 (ou entre -20 dB et +20 dB) est attendu (cellule 3, Other value).
- **2510** (Espaces) `settings(data( Reverb X ... ))` : une réverbération A, B, C, D (ou 1 à 4) est attendue après Reverb.
- **2511** (Espaces) `settings(data( Reverb ... ))` : une valeur hors de sa plage (les réglages, ceux des curseurs du module ; return, send, dry : des dB ou Off ; channels 1 à 128 ; nearest 1 à 8 ; depth −100 à 100).
- **2512** (Espaces) `settings(data( Reverb ... ))` : un mot de la liste de la clé est attendu (on On, Off ; preset Salle, Cathedrale, Boite, Gel, Respire, Nuage, Spirale ; matrix Householder, Hadamard, Ring, Mesh ; loop Decay, Freeze, Grow ; tailmode Normal, Gate, Swell ; delays Geometric, Linear, Harmonic, Equal, Random ; law Default, Add, Scale, Oct, dB ; uni On, Off).
- **2513** (Espaces) `settings(data( Reverb ... ))` : après mod, une entrée est attendue (Decay, Damping, Size ; Dry p, Send p) ; après send, dry, mod Dry, mod Send, un numéro de projecteur de 1 à 24.
- **2514** (Espaces) `settings(data( Reverb ... mod ... ))` : une source est attendue : B1 à B64 (ou 1 à 64), None ou Off.
- **2515** (Espaces) Reverb, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n’a pas pu être écrit.
- **2516** (Espaces) Banks, Type a number... : un numéro de configuration dans [0, 4094] est attendu (0 : l'item vidé ; un numéro non défini est gardé, marqué « n ? »).
- **2520** (Espaces) `settings(data( Listener X ... ))` : un point d’écoute A, B, C, D (ou 1 à 4) est attendu après Listener.
- **2521** (Espaces) `settings(data( Listener ... ))` : une valeur hors de sa plage (channel 1 à 128 ou Auto ; level −60 à 24 dB ; at, room : des mètres, room 0,5 à 1000 ; yaw, roll −180 à 180 ; pitch −90 à 90 ; spacing 0 à 2 m ; angle 0 à 90 ; directivity 0 à 1 ; width 0 à 2 ; mindist 0,1 à 5 m ; outside 0, 1, 2 ou 4).
- **2522** (Espaces) `settings(data( Listener ... ))` : un mot de la liste de la clé est attendu (output Off, Stereo ; mode Replace, Add ; mute On, Off ; pair AB, XY, ORTF, NOS, Blumlein, MS, Mono ; delays Real, Aligned ; gain Distance, None ; outside Off, On).
- **2523** (Espaces) Listener, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n’a pas pu être écrit.
- **2524** (Espaces) `settings(data( Space n ... ))` : un projecteur 1 à 16 est attendu après Space.
- **2525** (Espaces) `settings(data( Space ... ))` : une valeur hors de sa plage (at, place x y z −4 à 4 ; size, place size 0,05 à 10 ; les angles −360 à 360 ; reach 0 à 3 ; level −120 à 12 dB ; rolloff 1 à 24 ; mix, spread 0 à 1 ; radius 0,05 à 1,5 ; glide 1 à 300 s ; speed −240 à 240 ; roomsize 1 à 2 ; space 1 à 255, None ou Mono), ou place sans trajectoire (A à H) ni path avant lui.
- **2526** (Espaces) `settings(data( Space ... ))` : un mot de la liste de la clé est attendu (mode Trajectory, Direct, Move ; attached, anim, limit On, Off ; law Equal, Radius, DBAP ; chain AB, ABC ... ABCDEFGH, AA ; pace Path, Points ; dyn Linear, Quad, Cubic, Quartic, Quintic, Exp, Circle, Sine, Elastic, Bounce ; frame Absolute, Trajectory).
- **2527** (Espaces) `settings(data( Bass ... ))` : une valeur hors de sa plage (freq 20 à 400 Hz ; sub, lfe −40 à 20 dB ; lfelp 20 à 400 Hz ou Off).
- **2528** (Espaces) `settings(data( Bass ... ))` : un mot de la liste de la clé est attendu (on On, Off ; order LR2, LR4, LR8 ; law Nearest, Distance, All).
- **2529** (Espaces) Bass, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien ou est occupé, le texte est trop long, ou le fichier n’a pas pu être écrit.
- **2530** (Espaces) Edit, les points deviennent les haut-parleurs d’Espaces : l’éditeur n’a pas de point.
- **2531** (Espaces) Edit, les points deviennent les haut-parleurs d’Espaces : la disposition est refusée (l’erreur juste avant dans le log : un point hors du cadre, plus de mémoire) ; rien ne change.
- **2532** (Espaces) Edit, nouvelle disposition nommée des haut-parleurs : le nom a 31 caractères au plus.
- **2533** (Espaces) Edit, nouvelle disposition nommée des haut-parleurs : il y a déjà 64 dispositions nommées (module Configurations, vue Speakers : en supprimer une).
- **2534** (Espaces) Configurations, vue Speakers (renommer, copier, nommer) : le nom d’une disposition a 31 caractères au plus.
- **2535** (Espaces) Configurations, vue Speakers (renommer, copier, nommer) : une disposition porte déjà ce nom.
- **2536** (Espaces) Configurations, vue Speakers (copier, nommer) : il y a déjà 64 dispositions nommées : en supprimer une.
- **2537** (Espaces) Configurations, vue Speakers, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien (à relancer), ou est occupé : rien n’est écrit.
- **2538** (Espaces) Configurations, vue Speakers, export : le texte est trop long : rien n’est écrit.
- **2539** (Espaces) Présets des projecteurs (sauver, copier, renuméroter) : un numéro de 0 à 511, un nom de 31 caractères au plus, ou les deux (12 Nappe).
- **2540** (Espaces) Présets des projecteurs (sauver, copier, psave) : plus de numéro libre, ou plus de mémoire.
- **2541** (Espaces) Configurations, vue Presets, export : le script CMGS-auxiliary.eel ne tourne pas, est trop ancien (à relancer), ou est occupé : rien n’est écrit.
- **2542** (Espaces) Configurations, vue Presets, export : le texte est trop long : rien n’est écrit.
- **2543** (Espaces) csave, touche # : la matrice d’un projecteur spatial (qui a une source) n’est pas une configuration.
- **2544** (Espaces) csave, touche # : le projecteur est Off, ou sa matrice est vide : rien n’est sauvé.
- **2545** (Espaces) csave, touche # : numéro de configuration (1 à 4094), nom, ou les deux, attendus.
- **2546** (Espaces) csave, touche # : plus de numéro libre pour la configuration, ou plus de mémoire.
- **3001** (tous) Compilateur : marqueur perdu (erreur système possible).
- **3301** (tous) Erreur dans une instruction `import`.
- **3303** (tous) Compilateur : code manquant.
- **3333** (tous) Ramasse-miettes : bloc endommagé.
- **3334** (tous) Opération non définie.
- **3335** (tous) Opération non définie.
- **3336** (tous) Ramasse-miettes : erreur en reconstruisant la mémoire libre.
- **3337** (tous) Ramasse-miettes : tables pleines, certains objets n'ont pas pu être marqués : rien n'est libéré.
- **3338** (tous) Ramasse-miettes : taille de bloc incorrecte (rien de plus n'est libéré).
- **3381** (tous) Processus non noté actif (erreur interne de l'ordonnanceur).
- **3401** (tous) Expression invalide.
- **3402** (tous) Expression invalide.
- **3403** (tous) Expression invalide.
- **3404** (tous) Indexation invalide.
- **3411** (tous) Instruction `loop` invalide.
- **3412** (tous) Expression invalide dans un `data`.
- **3413** (tous) Expression invalide dans un `data`.
- **3414** (tous) Expression invalide dans un `data`.
- **3415** (tous) Compilateur : type inconnu.
- **3416** (tous) Identificateur non déclaré.
- **3417** (tous) Identificateur non déclaré.
- **3418** (tous) Identificateur non déclaré (lu comme valeur) ; « ? 3418 » dans la console mSL donne son nom et sa position.
- **3419** (tous) Identificateur non déclaré (affecté : il manque var, loc ou ext) ; « ? 3419 » dans la console mSL donne son nom et sa position.
- **3420** (tous) Identificateur non déclaré.
- **3422** (tous) Compilateur : structure interne incorrecte.
- **3555** (tous) Appel de fonction invalide.
- **3556** (tous) Appel de fonction invalide.
- **4001** (tous) Compilateur : zone de travail trop petite.
- **4002** (tous) Compilateur : débordement d'une table interne.
- **4003** (tous) Compilateur : pas de mémoire virtuelle fournie.
- **4090** (Espaces) Écriture en mémoire refusée (adresse trop basse) : erreur interne.
- **4092** (Espaces) Écriture en mémoire refusée (adresse hors de la zone de travail) : erreur interne.
- **4093** (Espaces) Matrices : plus de matrice libre (mémoire saturée) : erreur interne.
- **4094** (Espaces) Projecteur compromis : erreur interne.
- **4097** (Espaces) Actions : erreur dans l'exécution d'une liste d'actions.
- **4401** (tous) Erreur dans la définition d'une fonction.
- **4402** (tous) Erreur dans la définition d'une fonction.
- **4403** (tous) Erreur dans la définition d'une fonction.
- **4404** (tous) Erreur dans la définition d'une fonction.
- **4410** (Espaces) Erreur interne d'Espaces.
- **4444** (tous) Compilateur : erreur en lisant une chaîne de caractères.
- **4621** (tous) Ordonnanceur : entrée de tâche invalide (erreur interne).
- **4622** (tous) Ordonnanceur : entrée de tâche invalide (erreur interne).
- **4623** (tous) Ordonnanceur : liste de tâches incohérente (erreur interne).
- **4626** (tous) Ordonnanceur : entrée de tâche invalide (erreur interne).
- **9124** (tous) Compilateur : erreur interne.
- **9602** (tous) Erreur en restaurant un processus (`mSL_load_thread`).
- **9603** (tous) Erreur en sauvegardant un processus (`mSL_save_thread`).
- **9606** (tous) Aucun processus disponible.
- **9988** (tous) Mémoire statique saturée (erreur interne).
