#!/usr/bin/env python3
"""Global variables equal but for case (2026-12-18) : one variable in EEL2 (cg_sc / cg_sC, ED_PUBN / ed_pubN).

    python3 -I CMGS-aux/tools/global_dups.py CMGS-effects/Espaces.jsfx ...

Each plugin is read with all the files it imports or includes (their globals are shared). Functions (a name followed by
"(") are left aside : a function and a variable may have the same name. So are the spellings declared in a local(...) or
as parameters somewhere : case_dups.py checks those inside each function. A name listed here is not always an error (one
variable written in two ways) : read the lines.
"""
import collections
import os
import re
import sys


def blank(m):
    return re.sub(r'[^\n]', ' ', m.group(0))


def clean(t):
    return re.sub(r'"(?:\\.|[^"\\\n])*"|\'[^\'\n]*\'|//[^\n]*|/\*.*?\*/', blank, t, flags=re.S)


def files_of(f, base, seen):
    if f in seen or not os.path.isfile(f):
        return seen
    seen.append(f)
    t = open(f, encoding='utf8', errors='replace').read()
    for m in re.finditer(r'^\s*import\s+(\S+)|include\(\s*"([^"]+)"', t, re.M):
        g = m.group(1) or m.group(2)
        p = os.path.join(base, g)
        files_of(p if os.path.isfile(p) else os.path.join(base, 'CMGS-libs', g), base, seen)
    return seen


def scan(plugin):
    files = files_of(plugin, os.path.dirname(os.path.abspath(plugin)), [])
    uses = collections.defaultdict(lambda: collections.defaultdict(list))
    loc = set()
    for f in files:
        t = clean(open(f, encoding='utf8', errors='replace').read())
        for m in re.finditer(r'\b(?:local|instance)\s*\(([^()]*)\)|\bfunction\s+[\w.]+\s*\(([^()]*)\)', t):
            loc.update(re.findall(r'[A-Za-z_]\w*', m.group(1) or m.group(2) or ''))
        for n, line in enumerate(t.split('\n'), 1):
            for m in re.finditer(r'(?<![\w.#$])[A-Za-z_][\w.]*(?![\w.])(?!\s*\()', line):
                uses[m.group(0).lower()][m.group(0)].append('%s:%d' % (os.path.basename(f), n))
    c = 0
    for k in sorted(uses):
        sp = {w: v for w, v in uses[k].items() if w not in loc}
        if len(sp) > 1:
            c += 1
            print('  ' + ' | '.join('%s x%d (%s)' % (w, len(v), v[0]) for w, v in sp.items()))
    print('%s : %d name(s) written in several ways (%d files)' % (os.path.basename(plugin), c, len(files)))


if __name__ == '__main__':
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for a in sys.argv[1:]:
        scan(a)
