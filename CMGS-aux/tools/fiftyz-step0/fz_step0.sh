#!/bin/bash
# FiFTyz, step 0 (2026-12-20) : measures the cost of the spectral processing. Starts REAPER (it must be closed) on a new
# project, runs the series of FiFTyz-Step0.jsfx (about 1 minute, the output muted), writes the results, quits REAPER and
# puts its settings back (reaper.ini : the last project, the recent projects).
#   fz_step0.sh [results.txt]          FZ_NOGUI=1 : without the window of the effect
#   FZ_TEST=file fz_step0.sh [...]     the cost of a long file (FiFTyz-File.jsfx) : 5 minutes of stereo noise, 24 bits, made in
#                                      a temporary folder (or the file FZ_WAV)
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
RES="$HOME/Library/Application Support/REAPER"
LINK="$RES/Effects/FiFTyz-step0"
REAPER_BIN="/Applications/REAPER.app/Contents/MacOS/REAPER"
export FZ_OUT="${1:-$HERE/results.txt}"
pgrep -x REAPER > /dev/null && { echo "REAPER is running : quit it first" >&2; exit 2; }
[ -e "$LINK" ] || ln -s "$HERE" "$LINK" || exit 2
TMP="$(mktemp -d -t fz-step0)" || exit 2
export FZ_PRJ="$TMP/fz-step0.RPP"
cp -p "$RES/reaper.ini" "$TMP/reaper.ini" || exit 2
echo "(the settings of REAPER are saved in $TMP/reaper.ini)"
LUA="$HERE/fz_step0.lua"
if [ "${FZ_TEST:-}" = "file" ]; then
    LUA="$HERE/fz_file.lua"
    if [ -z "${FZ_WAV:-}" ]; then
        export FZ_WAV="$TMP/noise.wav"
        python3 -I -c 'import os, sys, wave
w = wave.open(sys.argv[1], "wb"); w.setnchannels(2); w.setsampwidth(3); w.setframerate(48000)
for k in range(300): w.writeframes(os.urandom(48000*6))
w.close()' "$FZ_WAV" || exit 2
    fi
fi
"$REAPER_BIN" -nosplash -ignoreerrors -new "$LUA" > /dev/null 2>&1 &
PID=$!
N=0
while kill -0 $PID 2>/dev/null && [ $N -lt 280 ]; do sleep 1; N=$((N + 1)); done
if kill -0 $PID 2>/dev/null; then echo "REAPER did not quit : quit it by hand, then copy $TMP/reaper.ini back" >&2; exit 2; fi
cp -p "$TMP/reaper.ini" "$RES/reaper.ini"
cat "$FZ_OUT"
