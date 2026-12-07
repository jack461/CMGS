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
#                 --clip        (2026-12-07) CMGS-auxiliary.eel reads the clipboard (its command 32, the Paste of the mSL
#                               Console), "clip n : text" in REAPER/CMGS-run-result.txt, compared with pbpaste ; then
#                               writes a text of test into it (its command 33, the Copy), compared after the run ; the
#                               text of the clipboard of before is put back (only a text : an image would be lost)
#   cmgs_test.sh --install      installs REAPER/Scripts/__startup.lua (starts CMGS-auxiliary.eel with REAPER)
#   cmgs_test.sh --restore      after a run that did not end (REAPER left open, then quit by hand) : the last project and
#                               the recent projects of REAPER put back as before the run, the copy of the project removed
#
# (2026-12-01) Each script is checked in the logs exported after it (2026-12-04 : against all the scripts run until then,
# its best verdict kept ; the ring of the log, 800 lines, may have lost the output of the first scripts of a long series by
# the end ; a script whose threads run longer than the idle timeout ends in a later log) ; the settings of REAPER saved before the run are kept in
# REAPER/CMGS-reaper-ini-before-test.ini until they are put back (a run that did not end : --restore).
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
INI="$RES/reaper.ini"
BAK="$RES/CMGS-reaper-ini-before-test.ini"
COPYREC="$RES/CMGS-run-copy.txt"

die() { echo "cmgs_test : $*" >&2; exit 2; }

# the last project, the project tabs and the recent projects of REAPER put back as before the run (BAK), the copy of the
# project (named in COPYREC) removed ; REAPER must not run
restore() {
    [ -f "$BAK" ] && python3 -I - "$BAK" "$INI" <<'PYEOF'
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
    if [ -f "$COPYREC" ]; then C="$(cat "$COPYREC")"; [ -n "$C" ] && rm -f "$C" "$C-bak"; fi
    rm -f "$BAK" "$COPYREC"
}

# ---- --restore
if [ "${1:-}" = "--restore" ]; then
    pgrep -x REAPER > /dev/null && die "REAPER is running : quit it first"
    [ -f "$BAK" ] || die "nothing to put back (no $BAK)"
    restore
    echo "cmgs_test : the settings of REAPER put back, the copy of the project removed"
    exit 0
fi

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
TIMEOUT=120; WAIT=10; KEEP=0; CLIP=0
while [ $# -gt 0 ]; do
    case "$1" in
        --timeout) TIMEOUT="$2"; shift 2 ;;
        --wait) WAIT="$2"; shift 2 ;;
        --keep) KEEP=1; shift ;;
        --clip) CLIP=1; shift ;;
        --*) die "unknown option $1" ;;
        *) break ;;
    esac
done
[ $# -ge 3 ] || die "usage : cmgs_test.sh [--timeout s] [--wait s] [--keep] [--clip] project.RPP App script.mSL ... (or --install)"
PROJ="$1"; APP="$2"; shift 2
[ -f "$PROJ" ] || die "no project $PROJ"
case "$APP" in GamePlayer|Interstys|Espaces|ScriptMaster|FilePlayer) ;; *) die "unknown application $APP" ;; esac
[ -x "$REAPER_BIN" ] || die "REAPER not found ($REAPER_BIN)"
pgrep -x REAPER > /dev/null && die "REAPER is running : quit it first"
grep -q "$MARK" "$STARTUP" 2>/dev/null || die "REAPER/Scripts/__startup.lua does not start CMGS-auxiliary.eel : cmgs_test.sh --install"
[ -f "$BAK" ] && die "a former run did not end : cmgs_test.sh --restore first"

# ---- the copy of the project
PDIR="$(cd "$(dirname "$PROJ")" && pwd)"
PNAME="$(basename "$PROJ" .RPP)"; PNAME="$(basename "$PNAME" .rpp)"
COPY="$PDIR/$PNAME-autotest.RPP"
cp "$PROJ" "$COPY" || die "can not copy the project"
echo "$COPY" > "$COPYREC"

# ---- the instructions
N=0
{
    echo "# CMGS automatic tests, $(date '+%Y-%m-%d %H:%M:%S') : $APP, $COPY"
    echo "wait $WAIT"
    [ $CLIP -eq 1 ] && { echo "clip"; echo "clipset"; }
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
cp "$INI" "$BAK" || die "can not save $INI"
if [ $CLIP -eq 1 ]; then CLIPSAVE="$(mktemp -t cmgs-clip)"; LANG=en_US.UTF-8 pbpaste > "$CLIPSAVE"; fi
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
if [ $CLIP -eq 1 ]; then
    if [ "$(LANG=en_US.UTF-8 pbpaste)" = "$(printf 'CMGS clipboard test : copie, été\nline 2')" ]; then
        echo "  clipset : the clipboard holds the text of test"
    else
        echo "  clipset : the clipboard does NOT hold the text of test : $(LANG=en_US.UTF-8 pbpaste | head -c 120 | tr '\n' '|')"
    fi
    LANG=en_US.UTF-8 pbcopy < "$CLIPSAVE"; rm -f "$CLIPSAVE"
fi
grep -qx "done" "$RESULT" 2>/dev/null || { echo "cmgs_test : no end after $TOTAL s (REAPER left open, its last project : the copy) : quit REAPER, then cmgs_test.sh --restore" >&2; exit 2; }
if [ $KEEP -eq 0 ]; then
    T=0; while pgrep -x REAPER > /dev/null && [ $T -lt 60 ]; do sleep 1; T=$((T + 1)); done
    if pgrep -x REAPER > /dev/null; then
        echo "cmgs_test : REAPER did not quit (a dialog ?) : quit it, then cmgs_test.sh --restore" >&2
    else
        restore
    fi
else
    rm -f "$BAK" "$COPYREC" # (--keep : REAPER stays on the copy, as asked)
fi

# ---- the logs (2026-12-04) : each log checked against all the scripts run until then (the errors expected by the former
# scripts, still in the ring of the log, are not unexpected ; a script whose threads run on, Ex-0009 ..., ends in a later log),
# then each script gets its best verdict among the logs exported after its run (the first scripts of a long series may be
# lost by the last logs : the ring) ; the unexpected errors : once each ; an idle timeout is not a failure by itself
STATUS=0; NL=0; SCR=""; NTO=0
ONE="$(mktemp -d -t cmgs-one)"; OUTS="$(mktemp -d -t cmgs-outs)"
while IFS= read -r LINE; do
    case "$LINE" in
        "run $APP "*)
            SCR="${LINE#run $APP }"; SCR="${SCR% : *}" ;;
        "log /"*)
            F="${LINE#log }"; NL=$((NL + 1))
            [ -n "$SCR" ] && [ -f "$SCR" ] && cp "$SCR" "$ONE/"
            printf '%s\n%s\n' "$(basename "${SCR:-?}")" "$F" > "$OUTS/$(printf '%04d' $NL).txt"
            python3 -I "$CHECK" "$F" -s "$ONE" >> "$OUTS/$(printf '%04d' $NL).txt" 2>&1
            SCR="" ;;
        *" : timeout"*)
            NTO=$((NTO + 1)) ;;
        *" : no answer"*|*" : not written"*|*" : refused"*)
            STATUS=1 ;;
    esac
done < "$RESULT"
[ $NL -gt 0 ] && { python3 -I - "$OUTS" <<'PYEOF2' || STATUS=1; }
import glob, os, re, sys
outs = sorted(glob.glob(os.path.join(sys.argv[1], '*.txt')))
rank = {'OK': 2, '???': 1, 'ÉCHEC': 0}
order, best, unexp = [], {}, []
for f in outs:
    lines = open(f, encoding='utf-8', errors='replace').read().splitlines()
    scr, log = lines[0], lines[1]
    if scr not in order:
        order.append(scr)
    cur = None
    for l in lines[2:]:
        m = re.match(r'  (OK|ÉCHEC|\?\?\?)\s+(\S+\.mSL)(.*)$', l)
        if m:
            v, n = m.group(1), m.group(2)
            cur = n
            if n not in best or rank[v] > rank[best[n][0]]:
                best[n] = (v, [l.strip()], os.path.basename(log))
            elif v == best[n][0] == 'ÉCHEC':
                cur = None
            continue
        if l.startswith('           ') and cur and best[cur][0] == 'ÉCHEC':
            best[cur][1].append(l.strip())
            continue
        cur = None
        m = re.match(r'  ERR    (.*)$', l)
        if m and m.group(1) not in unexp:
            unexp.append(m.group(1))
nok = sum(1 for n in best if best[n][0] == 'OK')
nfail = sum(1 for n in best if best[n][0] == 'ÉCHEC')
print('== the scripts (the best verdict among the logs exported after each of them)')
for n in order + sorted(set(best) - set(order)):
    if n in best:
        v, d, lg = best[n]
        print('  ' + d[0] + ('' if v == 'OK' else '   [%s]' % lg))
        for x in d[1:]:
            print('      ' + x)
    else:
        print('  ???    %s : not found in its logs' % n)
for e in unexp:
    print('  ERR    ' + e)
print('%d correct, %d failed, %d unexpected error(s) (%d scripts)' % (nok, nfail, len(unexp), len(order)))
sys.exit(1 if nfail or unexp or any(n not in best for n in order) else 0)
PYEOF2
[ $NTO -gt 0 ] && echo "($NTO script(s) still busy at their idle timeout : their output was taken from the later logs)"
rm -rf "$ONE" "$OUTS"
[ $NL -gt 0 ] || { echo "cmgs_test : no log written" >&2; exit 2; }
[ $STATUS -eq 0 ] && echo "cmgs_test : all correct" || echo "cmgs_test : some failures (see above)"
exit $STATUS
