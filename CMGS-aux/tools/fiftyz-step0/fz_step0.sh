#!/bin/bash
# FiFTyz, step 0 (2026-12-20) : measures the cost of the spectral processing. Starts REAPER (it must be closed) on a new
# project, runs the series of FiFTyz-Step0.jsfx (about 1 minute, the output muted), writes the results, quits REAPER and
# puts its settings back (reaper.ini : the last project, the recent projects).
#   fz_step0.sh [results.txt]          FZ_NOGUI=1 : without the window of the effect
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
"$REAPER_BIN" -nosplash -ignoreerrors -new "$HERE/fz_step0.lua" > /dev/null 2>&1 &
PID=$!
N=0
while kill -0 $PID 2>/dev/null && [ $N -lt 280 ]; do sleep 1; N=$((N + 1)); done
if kill -0 $PID 2>/dev/null; then echo "REAPER did not quit : quit it by hand, then copy $TMP/reaper.ini back" >&2; exit 2; fi
cp -p "$TMP/reaper.ini" "$RES/reaper.ini"
cat "$FZ_OUT"
