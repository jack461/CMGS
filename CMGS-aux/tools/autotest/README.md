# CMGS automatic tests

Run mSL test scripts (`CMGS-scripts/Tests/Ex-NNNN.mSL`) in a CMGS application without touching REAPER: a shell script
starts REAPER on a copy of a project, the auxiliary script `CMGS-auxiliary.eel` (1.7 or later) gives the scripts to the
application, has its system log exported after each one, quits REAPER, and the logs are checked by
`CMGS-scripts/Tests/check_scripts.py`.

## Install (once)

    CMGS-aux/tools/autotest/cmgs_test.sh --install

writes `REAPER/Scripts/__startup.lua` (REAPER runs it at each start): it starts `CMGS-auxiliary.eel` (the one of the
repository). If a `__startup.lua` of your own exists, merge `__startup.lua` of this folder into it by hand. Recompile the
CMGS plugins of the test projects once (the mailbox of the requests is new in gmem).

## Run

    cmgs_test.sh [--timeout s] [--wait s] [--keep] [--clip] project.RPP App script.mSL ...

- `App`: GamePlayer, Interstys, Espaces, ScriptMaster or FilePlayer; one instance of it in the project.
- The scripts: paths (the shell expands `CMGS-scripts/Tests/Ex-0*.mSL`).
- `--timeout`: the longest run of one script (default 120 s); `--wait`: the wait after the start of REAPER (10 s);
  `--keep`: REAPER stays open at the end.
  `--clip` (2026-12-07): the auxiliary script reads the clipboard (its command 32, used by the Paste of the mSL
  Console; `CMGS-auxiliary.eel` 1.8): `clip n : text` in the results, to compare with `pbpaste`;
  then it writes a text of test into the clipboard (command 33, the Copy of the console), checked after the run;
  the text of the clipboard of before is put back (an image would be lost).
- REAPER must not be running. The project is not modified: REAPER opens `<name>-autotest.RPP` (a copy, in the same
  folder), saved before REAPER quits, then removed.
- REAPER's own settings: after it quits, its last project, its project tabs (reopened at its start) and its list of
  recent projects (`reaper.ini`) are put back as they were before the run (else REAPER would open the copy, removed, at its next start).
  They are saved before the run in `REAPER/CMGS-reaper-ini-before-test.ini`. A run that does not end (no answer of the
  plug-in, REAPER stopped by a dialog) leaves REAPER open on the copy: quit it, then run `cmgs_test.sh --restore` (the
  settings put back, the copy removed); a new run refuses to start until then. With `--keep`, open another project
  before quitting REAPER.
- Exit status: 0 all the scripts are correct, 1 some are not, 2 the run failed.

Example:

    cmgs_test.sh ~/CMGS-FULL/CMGS-Tutorials/Tuto-01/GM-Octo-2024/GM-Octo.RPP GamePlayer CMGS-scripts/Tests/Ex-00*.mSL

## How it works

1. The shell writes the instructions in `REAPER/CMGS-run.txt` (REAPER: `~/Library/Application Support/REAPER`), then
   starts REAPER on the copy of the project.
2. At its start, `CMGS-auxiliary.eel` copies `CMGS-run.txt` as `CMGS-run-<date UTC>.txt` and empties it (a new start of
   REAPER does not run it again), then does its lines one by one, without blocking its other work:

        # a comment
        wait 10                        wait (seconds)
        run App /…/Ex-0001.mSL         App compiles and runs the file (as a file dropped on it)
        idle App 120                   wait until App is idle: no mSL thread, no file waiting to be compiled (twice in a
                                       row, one second apart), at most 120 s
        log App                        App exports its system log (as the key p), in the folder of the project
        save                           save the project
        quit                           save the project, then quit REAPER
        end                            the end (REAPER stays open)

3. The results go to `REAPER/CMGS-run-result.txt`: one line per instruction (`ok`, `timeout`, `no answer`…), `log <file>`
   for each log, `done` at the end. The shell shows them, then checks each log against all the scripts run until then
   (`check_scripts.py <log> -s <a folder with those scripts>`, 2026-12-04 ; until then the current script alone, which made
   the errors expected by the former scripts "unexpected"), and gives each script its best verdict among the logs exported
   after it: the ring of the log may have lost the first scripts of a long series by the end of it, and a script whose
   threads run longer than the idle timeout ends in a later log. The unexpected errors are listed once each.

The requests to the plugins go through a mailbox in gmem (`rmtSeq` … `rmtStr`, `mSL_gmem_map`); each application answers
them in `@gfx` (`mSL_Remote.jsfx-inc`, `rmt_Poll`): 1 compile and run a file, 2 export the log, 3 tell whether it is idle.

## Limits

- The tests that need the mouse (a file dropped on a module, the round trip of a session into a blank plug-in) stay manual.
- The log is a ring of about 800 lines: it is exported after each script, and each script is checked in its own log (a
  long series stays checkable ; a single script that writes more than 800 lines can not be checked whole).
- A script that leaves a thread running (waiting for an event that never comes) ends in `timeout`; the series goes on, and
  its output is looked for in the later logs (Ex-0009, Ex-0018, Ex-0020 … Ex-0022 run longer than 90 s). A timeout is
  not a failure by itself.
- REAPER starts with `-nosplash -ignoreerrors`; a dialog at its start (an audio device missing…) stops the run: the shell
  gives up after its total delay and leaves REAPER open.
