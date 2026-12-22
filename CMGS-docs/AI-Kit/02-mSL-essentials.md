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
