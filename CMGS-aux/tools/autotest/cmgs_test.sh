#!/bin/bash
# Automatic tests of CMGS (2026-11-25) : REAPER opens a project, a CMGS application runs mSL scripts, their logs are
# checked by CMGS-scripts/Tests/check_scripts.py. See README.md (same folder).
#
#   cmgs_test.sh [options] project.RPP App script.mSL ...
#       App       the application that runs the scripts : GamePlayer, Interstys, Espaces, ScriptMaster or FilePlayer
#                 (one instance of it in the project)
#       options   --timeout s   the longest run of one script (idle), default 120
#                 --wait s      the wait after the start of REAPER, before the first script, default 10
#                 --keep        REAPER stays open at the end (else : the copy of the project saved, REAPER quits)
#   cmgs_test.sh --install      installs REAPER/Scripts/__startup.lua (starts CMGS-auxiliary.eel with REAPER)
#
# The project is never modified : REAPER opens a copy of it, <name>-autotest.RPP (same folder : the media are found),
# removed at the end. Exit status : 0 all the scripts are correct, 1 some are not, 2 the run failed.

set -u
RES="$HOME/Library/Application Support/REAPER"
HERE="$(cd "$(dirname "$0")" && pwd)"
REPO="$(cd "$HERE/../../.." && pwd)"
AUX="$REPO/CMGS-auxiliary.eel"
CHECK="$REPO/CMGS-scripts/Tests/check_scripts.py"
REAPER_BIN="/Applications/REAPER.app/Contents/MacOS/REAPER"
RUN="$RES/CMGS-run.txt"
RESULT="$RES/CMGS-run-result.txt"
STARTUP="$RES/Scripts/__startup.lua"
MARK="CMGS-autotest"

die() { echo "cmgs_test : $*" >&2; exit 2; }

# ---- --install
if [ "${1:-}" = "--install" ]; then
    if [ -f "$STARTUP" ] && ! grep -q "$MARK" "$STARTUP"; then
        die "$STARTUP exists and is not the one of CMGS : merge $HERE/__startup.lua into it by hand"
    fi
    sed "s#@AUX@#$AUX#" "$HERE/__startup.lua" > "$STARTUP" || die "can not write $STARTUP"
    echo "Installed : $STARTUP (starts $AUX)"
    exit 0
fi

# ---- options, arguments
TIMEOUT=120; WAIT=10; KEEP=0
while [ $# -gt 0 ]; do
    case "$1" in
        --timeout) TIMEOUT="$2"; shift 2 ;;
        --wait) WAIT="$2"; shift 2 ;;
        --keep) KEEP=1; shift ;;
        --*) die "unknown option $1" ;;
        *) break ;;
    esac
done
[ $# -ge 3 ] || die "usage : cmgs_test.sh [--timeout s] [--wait s] [--keep] project.RPP App script.mSL ... (or --install)"
PROJ="$1"; APP="$2"; shift 2
[ -f "$PROJ" ] || die "no project $PROJ"
case "$APP" in GamePlayer|Interstys|Espaces|ScriptMaster|FilePlayer) ;; *) die "unknown application $APP" ;; esac
[ -x "$REAPER_BIN" ] || die "REAPER not found ($REAPER_BIN)"
pgrep -x REAPER > /dev/null && die "REAPER is running : quit it first"
grep -q "$MARK" "$STARTUP" 2>/dev/null || die "REAPER/Scripts/__startup.lua does not start CMGS-auxiliary.eel : cmgs_test.sh --install"

# ---- the copy of the project
PDIR="$(cd "$(dirname "$PROJ")" && pwd)"
PNAME="$(basename "$PROJ" .RPP)"; PNAME="$(basename "$PNAME" .rpp)"
COPY="$PDIR/$PNAME-autotest.RPP"
cp "$PROJ" "$COPY" || die "can not copy the project"

# ---- the instructions
N=0
{
    echo "# CMGS automatic tests, $(date '+%Y-%m-%d %H:%M:%S') : $APP, $COPY"
    echo "wait $WAIT"
    for S in "$@"; do
        F="$(cd "$(dirname "$S")" && pwd)/$(basename "$S")"
        [ -f "$F" ] || { echo "cmgs_test : no script $S" >&2; continue; }
        echo "run $APP $F"
        echo "idle $APP $TIMEOUT"
        echo "log $APP"
        N=$((N + 1))
    done
    if [ $KEEP -eq 1 ]; then echo "end"; else echo "quit"; fi
} > "$RUN"
[ $N -gt 0 ] || { rm -f "$RUN" "$COPY"; die "no script to run"; }
rm -f "$RESULT"

# ---- REAPER (its settings kept : after it quits, its last project and its recent projects are put back, else it would
# open the copy, removed, at its next start)
INI="$RES/reaper.ini"
BAK="$(mktemp -t cmgs-reaper-ini)" && cp "$INI" "$BAK" || die "can not save $INI"
echo "REAPER : $COPY ($N scripts in $APP)"
"$REAPER_BIN" -nosplash -ignoreerrors "$COPY" > /dev/null 2>&1 &
TOTAL=$((WAIT + 30 + N * (TIMEOUT + 25)))
T=0; SEEN=0
while [ $T -lt $TOTAL ]; do
    sleep 2; T=$((T + 2))
    if [ -f "$RESULT" ]; then
        L=$(wc -l < "$RESULT")
        if [ "$L" -gt "$SEEN" ]; then sed -n "$((SEEN + 1)),${L}p" "$RESULT" | sed 's/^/  /'; SEEN=$L; fi
        grep -qx "done" "$RESULT" && break
    fi
done
grep -qx "done" "$RESULT" 2>/dev/null || { rm -f "$BAK"; echo "cmgs_test : no end after $TOTAL s (REAPER left open, its last project : the copy)" >&2; exit 2; }
if [ $KEEP -eq 0 ]; then
    T=0; while pgrep -x REAPER > /dev/null && [ $T -lt 60 ]; do sleep 1; T=$((T + 1)); done
    if pgrep -x REAPER > /dev/null; then
        echo "cmgs_test : REAPER did not quit (a dialog ?) : its last project is the copy, close it yourself" >&2
    else
        # the last project and the recent projects of REAPER, as before the run
        python3 -I - "$BAK" "$INI" <<'PYEOF'
import sys
bak, ini = sys.argv[1], sys.argv[2]
old = open(bak, encoding='utf-8', errors='surrogateescape').read().split('\n')
new = open(ini, encoding='utf-8', errors='surrogateescape').read().split('\n')
keys = ('lastproject=', 'lastprojuiref=')
oldv = {k: l for l in old for k in keys if l.startswith(k)}
def section(lines, name):
    try:
        a = lines.index(name)
    except ValueError:
        return None, None
    b = a + 1
    while b < len(lines) and not lines[b].startswith('['):
        b += 1
    return a, b
out = [oldv.get(next((k for k in keys if l.startswith(k)), None), l) for l in new]
# the project tabs reopened at the start of REAPER (projecttab1=..., projecttabs=) : those of before the run
tabs = [l for l in old if l.startswith('projecttab')]
pos = [i for i, l in enumerate(out) if l.startswith('projecttab')]
if pos or tabs:
    at = pos[0] if pos else next((i + 1 for i, l in enumerate(out) if l.startswith('lastprojuiref=')), len(out))
    out = [l for l in out[:at] if not l.startswith('projecttab')] + tabs + [l for l in out[at:] if not l.startswith('projecttab')]
oa, ob = section(old, '[Recent]'); na, nb = section(out, '[Recent]')
if oa is not None and na is not None:
    out = out[:na] + old[oa:ob] + out[nb:]
open(ini, 'w', encoding='utf-8', errors='surrogateescape').write('\n'.join(out))
PYEOF
    fi
    rm -f "$COPY" "$COPY-bak"
fi
rm -f "$BAK"

# ---- the logs
STATUS=0; NL=0
while IFS= read -r LINE; do
    case "$LINE" in
        "log /"*)
            F="${LINE#log }"; NL=$((NL + 1))
            echo "== $F"
            python3 -I "$CHECK" "$F" || STATUS=1 ;;
        *" : no answer"*|*" : timeout"*|*" : not written"*|*" : refused"*)
            STATUS=1 ;;
    esac
done < "$RESULT"
[ $NL -gt 0 ] || { echo "cmgs_test : no log written" >&2; exit 2; }
[ $STATUS -eq 0 ] && echo "cmgs_test : all correct" || echo "cmgs_test : some failures (see above)"
exit $STATUS
