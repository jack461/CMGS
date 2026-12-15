"""Part IV of the general manual (the list of the errors), from CMGS-Erreurs.tsv.

  python3 -I CMGS-aux/tools/md2odt/make_errors_md.py

Reads CMGS-Erreurs-intro.md (the text before the lists) and CMGS-data/CMGS-Erreurs.tsv (code <TAB> application <TAB>
explanation ; in CMGS-data since 2026-11-19 : the mSL Console reads it at run time, "? n"), writes CMGS-Manuel-P4.md : the intro, then one table per range of codes. The widths of the columns
(8 / 22 / 70 %) come from the dashes of the separator line (pandoc pipe tables, long lines). Then build the part and
insert it into the manual (insert_part.py "Partie IV —"), see the head of insert_part.py.
"""
import os, re
T = os.path.dirname(os.path.abspath(__file__)) + '/'
E = os.path.normpath(T + '../../../CMGS-data/CMGS-Erreurs.tsv')
rows = [l.rstrip('\n').split('\t') for l in open(E, encoding='utf-8') if l.strip()]
rows.sort(key=lambda r: int(r[0]))

def cell(t):
    # a code span with a symbol inside, `op(`sym, ...)` (set(`pval, …), thread(`new, …), curve(`samples, …) ...) : a
    # double backquote around it (2026-11-25 : any operation)
    t = re.sub(r'`(\w+\(`[^)]*\))`', r'`` \1 ``', t)
    # (2026-12-15) the other backquotes, from left to right : `` ... `` kept ; a backquote opens a code span only if the
    # next one closes it (after a non-space, before a non-word character or the end : `umod(...)`, `power`) ; else
    # an mSL symbol (`set, `on, `diff) shown as code, `` `set `` ; a lone backquote not before a word (2303 : "` suivi
    # d'un caractère") escaped. (Before : an odd count of backquotes broke the table, 0891 0894.)
    out, i, n = [], 0, len(t)
    while i < n:
        if t.startswith('``', i):
            j = t.find('``', i + 2)
            j = n if j < 0 else j + 2
            out.append(t[i:j]); i = j
        elif t[i] == '`':
            j = t.find('`', i + 1)
            if j > i + 1 and not t[j - 1].isspace() and (j + 1 == n or not (t[j + 1].isalnum() or t[j + 1] == '_')):
                out.append(t[i:j + 1]); i = j + 1
            else:
                m = re.match(r'`\w+', t[i:])
                if m:
                    out.append('`` %s ``' % m.group(0)); i += len(m.group(0))
                else:
                    out.append('\\`'); i += 1
        else:
            out.append(t[i]); i += 1
    return ''.join(out).replace('|', '\\|')

secs = [(100, 999, 'Codes 0100 à 0999'), (1000, 1999, 'Codes 1000 à 1999'), (2000, 2999, 'Codes 2000 à 2999'),
        (3000, 4999, 'Codes 3000 à 4999'), (5000, 9999, 'Codes 6000 à 9999')]
out = [open(T + 'CMGS-Erreurs-intro.md', encoding='utf-8').read()]
for a, b, t in secs:
    rs = [r for r in rows if a <= int(r[0]) <= b]
    if not rs: continue
    out.append('\n## %s\n\n| Code | Application | Signification |\n|%s|%s|%s|\n' % (t, '-' * 8, '-' * 22, '-' * 70))
    out += ['| %s | %s | %s |\n' % (r[0], cell(r[1]), cell(r[2])) for r in rs]
open(T + 'CMGS-Manuel-P4.md', 'w', encoding='utf-8').write(''.join(out))
print('%d codes' % len(rows))
