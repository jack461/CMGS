# Paren balance of JSFX/EEL2 sources, skipping // and /* */ comments,
# "strings" and 'char' constants. Also flags an @section opened with
# a pending "(" and extra ")", and (2026-12-22) "while (...) ? (...)" : the "?" is one too many (a loop without a body, up
# to the limit of EEL2, then the block once at most). A shell .jsfx : the files it includes too (import, <? include ?>,
# recursively), one line for each one that has a problem. Exit code 1 if any problem.
# Usage: python3 -I paren_balance.py file...
import os, re, sys
WHILE = re.compile(r'(?<![\w.#$])while\s*$', re.I)
GAP = re.compile(r'(?:\s|//[^\n]*|/\*.*?\*/)*', re.S)
INC = re.compile(r'^\s*import\s+(\S+)|^[^\n/]*<\?[^\n]*?include\(\s*"([^"]+)"', re.M)
def scan(path):
    s = open(path, encoding='utf-8', errors='replace').read()
    i, n, line = 0, len(s), 1
    depth = 0; stack = []; issues = []
    sec = None; secdepth = {}
    while i < n:
        c = s[i]
        if c == '\n':
            line += 1
            if s.startswith('@', i+1):
                if depth: issues.append((line, 'section start with depth %d' % depth))
            i += 1; continue
        if s.startswith('//', i):
            j = s.find('\n', i); i = n if j < 0 else j; continue
        if s.startswith('/*', i):
            j = s.find('*/', i+2); seg = s[i:(n if j<0 else j+2)]
            line += seg.count('\n'); i = n if j < 0 else j+2; continue
        if c in '"\'':
            j = i+1
            while j < n and s[j] != c:
                if s[j] == '\\': j += 1
                if j < n and s[j] == '\n': line += 1
                j += 1
            i = j+1; continue
        if c == '(':
            depth += 1; stack.append((line, WHILE.search(s, max(0, i-40), i) is not None))
        elif c == ')':
            if depth == 0: issues.append((line, 'extra )'))
            else:
                depth -= 1; l0, wh = stack.pop()
                if wh and s.startswith('?', GAP.match(s, i+1).end()):
                    issues.append((l0, 'while (...) ? : the "?" is one too many'))
        i += 1
    return depth, [l for l, w in stack], issues
def included(path, root, seen):
    """The files included by path (names relative to the folder of the shell, or to that of the file)"""
    for m in INC.finditer(open(path, encoding='utf-8', errors='replace').read()):
        name = m.group(1) or m.group(2)
        for d in (root, os.path.dirname(path)):
            q = os.path.realpath(os.path.join(d, name))
            if os.path.isfile(q):
                if q not in seen: seen.append(q); included(q, root, seen)
                break
        else: print('  not found :', name, 'in', os.path.basename(path))
    return seen
bad = 0
for p in sys.argv[1:]:
    d, st, iss = scan(p); bad |= bool(d or iss)
    print(p.split('/')[-1], 'balance', d, 'unclosed at', st[:10], 'issues', iss[:10])
    if p.endswith('.jsfx'):
        lst = included(p, os.path.dirname(os.path.abspath(p)), []); nb = 0
        for q in lst:
            d, st, iss = scan(q)
            if d or iss:
                nb += 1; print('  ', os.path.basename(q), 'balance', d, 'unclosed at', st[:10], 'issues', iss[:10])
        bad |= nb > 0
        print('  %d included files, %d with a problem' % (len(lst), nb))
sys.exit(1 if bad else 0)
