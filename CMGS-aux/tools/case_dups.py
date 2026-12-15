# Names equal but for case in one JSFX/EEL2 function: its parameters and its
# local(...) list. EEL2 names are case-insensitive, so sb_Draw(v, x, y, w, h)
# local(W, H) made W the parameter w (2026-12-15: the path of the Sound Brush
# cut at a fixed distance from the left edge; sp_MkBlend(K) local(k), 2026-12-10).
# Usage: python3 -I case_dups.py [file...]
# (no file: CMGS-effects/*.jsfx and CMGS-effects/CMGS-libs/*.jsfx-inc)
# Exit status 1 when a collision is found.
import glob, os, re, sys

HEAD = re.compile(r'^\s*function\s+(\w+)\s*\(([^)]*)\)\s*(?:(?://[^\n]*)?\s*local\s*\(([^)]*)\))?', re.I)

def scan(path):
    found = 0
    lines = open(path, encoding='utf-8', errors='replace').read().split('\n')
    for i, ln in enumerate(lines):
        if not re.match(r'^\s*function\s', ln, re.I):
            continue
        # the local(...) list may be on the next line(s)
        hdr = ln
        j = i + 1
        while ('local' not in hdr.lower() or hdr.lower().count('(') > hdr.count(')')) and j < min(i + 4, len(lines)):
            nxt = lines[j].strip()
            if not (nxt.lower().startswith('local') or 'local' in hdr.lower()):
                break
            hdr += ' ' + nxt
            j += 1
        m = HEAD.match(hdr)
        if not m:
            continue
        names = []
        for part in (m.group(2), m.group(3)):
            if part:
                names += [n for n in re.split(r'[,\s]+', part) if n]
        seen = {}
        for n in names:
            k = n.lower()
            if k in seen and seen[k] != n:
                print('%s:%d: %s: %s / %s' % (path, i + 1, m.group(1), seen[k], n))
                found += 1
            seen.setdefault(k, n)
    return found

def main(args):
    if not args:
        root = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'CMGS-effects')
        args = sorted(glob.glob(os.path.join(root, '*.jsfx')) + glob.glob(os.path.join(root, 'CMGS-libs', '*.jsfx-inc')))
        args = [os.path.relpath(a) for a in args]
    total = sum(scan(a) for a in args)
    print('%d collision(s) in %d file(s)' % (total, len(args)))
    return 1 if total else 0

if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
