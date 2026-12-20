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
