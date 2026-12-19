# FiFTyz, step 0: the cost of the spectral processing

An isolated test (2026-12-20), step 0 of the design of FiFTyz (CMGS-Internals, "FiFTyz, le plugin spectral (projet)"). It uses
nothing of CMGS and is not distributed by ReaPack.

- `FiFTyz-Step0.jsfx`: analysis and synthesis of 1 to 64 inputs and 1 to 128 outputs, up to 4096 partials, with the cost in %
  of one core and a check of the sound. Its header explains the settings. Beware: the button "Run the series" mutes the output.
- `fz_step0.sh [results.txt]`: REAPER closed, runs the whole series (1 minute), writes the results, quits REAPER and puts
  `reaper.ini` back. It creates the link `Effects/FiFTyz-step0` in the resource folder of REAPER, if needed.
- `results-2026-12-20.txt`: Apple M1 Max, 48 kHz, blocks of 512, REAPER 7.86.

- `FiFTyz-File.jsfx`, `FZ_TEST=file fz_step0.sh [results.txt]`: the cost of a long file (reading, analysis, a head on the
  spectra or on the sound). `results-file-2026-12-20.txt`: 5 minutes of stereo.

## What was learned

- The FFT is cheap. Loops written in EEL2 are not: with `convolve_c`, the work on the bins of a vocoder with 64 outputs goes from
  21.7 % to 3.0 % of a core, for the same sound. The phases are then unit vectors, and their advance is a rotation.
- The buffers of the channels must not be spaced by a power of 2 (cache): 6.2 % against 2.7 % for the inputs and outputs of 64
  channels.
- macOS slows down a core with little to do: a small load seems to cost 3 to 4 times more. The series keeps the core busy.
- Frames "By input" have peaks as low as "Spread" with 8 inputs, without its delay of 1/4 of window.
- A JSFX gets 128 M words at most (134 217 728), even when it asks for more.
- A long file: 5 minutes of stereo read in 0.2 s (from the cache of the disk), analysed in 0.9 s.
- The complex spectrum of N samples is N words, as the sound, amplitude and phase together. With 4 overlapping frames (needed to
  read at another speed) it is 4 times larger: better keep the sound, and analyse it on demand. A head costs then 0.48 % of a core
  per channel (0.20 % on frames kept in the memory).

Not measured: the treatments, a transposition (it needs the angles, so cos and sin for each bin).
