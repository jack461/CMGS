"""Translate a LibreOffice flat document (.fodt) through a translation memory.

  python3 -I fodt_translate.py extract SRC.fodt TM.json TODO.json [--start TEXT] [--end TEXT]
  python3 -I fodt_translate.py merge   SRC.fodt TM.json TODO.json      (TODO.json filled: "en" of each item)
  python3 -I fodt_translate.py apply   SRC.fodt TM.json OUT.fodt [--lang en-US]

Each paragraph or heading of the source is a "segment". Its French text is written with placeholders for the
inline markup, so that the translation keeps the formatting:

  ⟦k⟧ ... ⟦/k⟧   a span or a link (text:span, text:a): its text is translated, its tag is kept
  ⟦k|code⟧       an inline code span (style Source_Text): kept as is, the text after | only shows it
  ⟦k/⟧           anything else kept as is: spaces <text:s/>, tabs, line breaks, bookmarks, fields, notes, frames

The memory TM.json maps each French segment (with its placeholders) to its translation:
  {"segments": {"fr": "en", ...}, "strings": {"fr": "en", ...}}
"strings" holds the texts outside the paragraphs: the table of contents title, the user-defined metadata.

(2026-11-29) The code is translated too (the comments, the names chosen by the author) : extract --code also lists the
code paragraphs (Preformatted_Text, "code": true ; a line that does not change : its translation is itself), and the
text after | of an inline code span may be changed in the translation (its span kept ; runs of spaces : <text:s/>).
extract lists the segments of the source that the memory lacks (between the first paragraph whose text starts
with --start and the next one that starts with --end, outside the table of contents), in document order, with
their style and a readable view. apply writes the source with every known segment translated (the others are left
as they are), the language of the styles and of the metadata set to --lang, and no soft page breaks (LibreOffice
puts them back).
"""
import html, json, re, sys
from xml.sax.saxutils import escape

TOK = re.compile(r'<[^>]+>|[^<]+')
NAME = re.compile(r'</?([\w:.-]+)')
PH = re.compile(r'⟦(/?)(\d+)(/|\|[^⟧]*)?⟧')
PARA = ('text:p', 'text:h')
WRAP = ('text:span', 'text:a')
CODE_P = ('Preformatted_20_Text',)
CODE_T = ('Source_5f_Text',)


def tokens(doc):
    """[(start, end, kind, name)]: kind 'o' open, 'c' close, 'e' empty, 't' text."""
    out = []
    for m in TOK.finditer(doc):
        s = m.group(0)
        if s[0] != '<':
            out.append((m.start(), m.end(), 't', None))
        elif s.startswith('<?') or s.startswith('<!'):
            out.append((m.start(), m.end(), 'x', None))
        else:
            n = NAME.match(s).group(1)
            k = 'c' if s[1] == '/' else 'e' if s.endswith('/>') else 'o'
            out.append((m.start(), m.end(), k, n))
    return out


def match_close(tk):
    """Index of the closing token of each opening token."""
    close, stack = {}, []
    for i, (_, _, k, n) in enumerate(tk):
        if k == 'o':
            stack.append(i)
        elif k == 'c':
            j = stack.pop()
            assert tk[j][3] == n, (tk[j], tk[i])
            close[j] = i
    assert not stack
    return close


def style_parents(doc):
    par = {}
    for m in re.finditer(r'<style:style ([^>]*)>', doc):
        a = m.group(1)
        n = re.search(r'style:name="([^"]+)"', a)
        p = re.search(r'style:parent-style-name="([^"]+)"', a)
        if n and p:
            par[n.group(1)] = p.group(1)
    return par


def based_on(style, roots, par):
    seen = 0
    while style and seen < 20:
        if style in roots:
            return True
        style, seen = par.get(style), seen + 1
    return False


def attr(tag, name):
    m = re.search(name + r'="([^"]*)"', tag)
    return m.group(1) if m else None


class Seg:
    pass


def segments(doc):
    """Every paragraph/heading outside the indexes: its key, its parts and its span in the document."""
    tk = tokens(doc)
    close = match_close(tk)
    par = style_parents(doc)
    segs = []
    skip_to = -1
    for i, (s, e, k, n) in enumerate(tk):
        if i < skip_to:
            continue
        if k == 'o' and n == 'text:index-body':
            skip_to = close[i]
            continue
        if k != 'o' or n not in PARA:
            continue
        st = attr(doc[s:e], 'text:style-name')
        g = Seg()
        g.open, g.close = i, close[i]
        g.start, g.end = tk[i][1], tk[close[i]][0]     # content
        g.style = st
        g.code = n == 'text:p' and based_on(st, CODE_P, par)
        key, parts, n_ph = [], [], [0]
        ctags = {}

        def walk(a, b):
            j = a
            while j < b:
                s2, e2, k2, n2 = tk[j]
                if k2 == 't':
                    key.append(html.unescape(doc[s2:e2]))
                    j += 1
                elif k2 == 'e' and n2 == 'text:soft-page-break':
                    j += 1
                elif k2 == 'o' and n2 in WRAP and not based_on(attr(doc[s2:e2], 'text:style-name'), CODE_T, par):
                    c = close[j]
                    n_ph[0] += 1
                    p = n_ph[0]
                    parts.append((p, doc[s2:e2], doc[tk[c][0]:tk[c][1]], None))
                    key.append('⟦%d⟧' % p)
                    walk(j + 1, c)
                    key.append('⟦/%d⟧' % p)
                    j = c + 1
                else:
                    c = close.get(j, j) if k2 == 'o' else j
                    n_ph[0] += 1
                    p = n_ph[0]
                    raw = doc[s2:tk[c][1]]
                    parts.append((p, raw, None, (j, c + 1)))
                    if k2 == 'o' and n2 == 'text:span':
                        code = re.sub(r'<text:s/>', ' ', re.sub(r'<text:s text:c="(\d+)"/>',
                                      lambda m: ' ' * int(m.group(1)), raw))
                        code = html.unescape(re.sub(r'<[^>]+>', '', code))
                        key.append('⟦%d|%s⟧' % (p, code))
                        ctags[p] = (doc[s2:e2], doc[tk[c][0]:tk[c][1]], code)
                    else:
                        key.append('⟦%d/⟧' % p)
                    j = c + 1
        walk(i + 1, close[i])
        g.key = ''.join(key)
        g.parts = {p: (o, c) for p, o, c, _ in parts}
        g.rng = {p: r for p, _, _, r in parts}
        g.ctags = ctags
        segs.append(g)
    return segs


def has_text(key):
    return re.search(r'[^\W\d_]', PH.sub('', key)) is not None


def has_code_text(key):
    # (--code) letters in the text or in the inline code spans
    return re.search(r'[^\W\d_]', re.sub(r'⟦/?\d+/?\|?|⟧', '', key)) is not None


def render(en, g, opaque=None):
    """XML of a translation: placeholders replaced by the original markup (opaque(p) gives an opaque part)."""
    out, pos, stack = [], 0, []
    for m in PH.finditer(en):
        out.append(escape(en[pos:m.start()]))
        pos = m.end()
        p = int(m.group(2))
        if p not in g.parts:
            raise ValueError('unknown placeholder %d' % p)
        o, c = g.parts[p]
        if m.group(1):                       # ⟦/k⟧
            if not stack or stack[-1] != p:
                raise ValueError('bad nesting at ⟦/%d⟧' % p)
            stack.pop()
            out.append(c)
        elif m.group(3) and m.group(3)[0] == '|' and p in g.ctags and m.group(3)[1:] != g.ctags[p][2]:
            # an inline code span whose text is translated (2026-11-29 : the names of the examples) : its tags kept
            t = escape(m.group(3)[1:])
            t = re.sub(r'  +', lambda q: ' <text:s text:c="%d"/>' % (len(q.group(0)) - 1) if len(q.group(0)) > 2 else ' <text:s/>', t)
            out.append(g.ctags[p][0] + t + g.ctags[p][1])
        elif m.group(3):                     # ⟦k/⟧ or ⟦k|...⟧
            out.append(opaque(p) if opaque else o)
        else:
            if c is None:
                raise ValueError('⟦%d⟧ is not a span' % p)
            stack.append(p)
            out.append(o)
    out.append(escape(en[pos:]))
    if stack:
        raise ValueError('unclosed ⟦%d⟧' % stack[-1])
    return ''.join(out)


def check(fr, en, g):
    a = sorted(m.group(0) for m in PH.finditer(fr))
    b = sorted(re.sub(r'\|[^⟧]*⟧', '|⟧', m.group(0)) for m in PH.finditer(en))
    a = sorted(re.sub(r'\|[^⟧]*⟧', '|⟧', x) for x in a)
    if a != b:
        raise ValueError('placeholders differ: %s / %s' % (a, b))
    render(en, g)


def load_tm(path):
    try:
        tm = json.load(open(path, encoding='utf-8'))
    except FileNotFoundError:
        tm = {}
    tm.setdefault('segments', {})
    tm.setdefault('strings', {})
    return tm


def cmd_extract(src, tmp, out, start=None, end=None, code=None):
    doc = open(src, encoding='utf-8').read()
    tm = load_tm(tmp)
    segs = segments(doc)
    plain = [PH.sub('', g.key) for g in segs]
    a, b = 0, len(segs)
    if start:
        a = next(i for i, t in enumerate(plain) if t.startswith(start))
    if end:
        b = next(i for i in range(a + 1, len(segs)) if plain[i].startswith(end))
    todo, seen = [], set()
    for g in segs[a:b]:
        if (g.code and not code) or not (has_code_text(g.key) if code else has_text(g.key)) or g.key in tm['segments'] or g.key in seen:
            continue
        seen.add(g.key)
        todo.append({'style': g.style, 'code': bool(g.code), 'fr': g.key, 'en': ''})
    json.dump(todo, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('%d segments in range, %d to translate -> %s' % (b - a, len(todo), out))


def cmd_merge(src, tmp, done):
    """Add the translations of a TODO file (filled) to the memory, after checking them against the source."""
    doc = open(src, encoding='utf-8').read()
    tm = load_tm(tmp)
    segs = {g.key: g for g in segments(doc)}
    n, bad = 0, 0
    for it in json.load(open(done, encoding='utf-8')):
        if not it.get('en'):
            continue
        g = segs.get(it['fr'])
        if g is None:
            print('not in the source:', it['fr'][:80]); bad += 1; continue
        try:
            check(it['fr'], it['en'], g)
        except ValueError as e:
            print('ERROR', e, '\n  fr:', it['fr'], '\n  en:', it['en']); bad += 1; continue
        tm['segments'][it['fr']] = it['en']
        n += 1
    if bad:
        print('%d errors: memory NOT written' % bad)
        sys.exit(1)
    json.dump(tm, open(tmp, 'w', encoding='utf-8'), ensure_ascii=False, indent=1, sort_keys=True)
    print('%d translations added, %d in the memory' % (n, len(tm['segments'])))


def cmd_apply(src, tmp, out, lang='en-US'):
    doc = open(src, encoding='utf-8').read()
    tm = load_tm(tmp)
    segs = segments(doc)
    tk = tokens(doc)
    close = match_close(tk)
    seg_at = {g.open: g for g in segs if g.key in tm['segments']}
    missing = sum(1 for g in segs if not g.code and has_text(g.key) and g.key not in tm['segments'])
    sys.setrecursionlimit(10000)

    def emit(a, b):
        out, j = [], a
        while j < b:
            s, e, k, n = tk[j]
            if k == 'e' and n == 'text:soft-page-break':
                j += 1
            elif j in seg_at:
                g = seg_at[j]
                out.append(doc[s:e])
                out.append(render(tm['segments'][g.key], g, lambda p: emit(*g.rng[p])))
                c = close[j]
                out.append(doc[tk[c][0]:tk[c][1]])
                j = c + 1
            else:
                out.append(doc[s:e])
                j += 1
        return ''.join(out)
    doc = emit(0, len(tk))
    done = len(seg_at)
    lg, co = lang.split('-')
    doc = re.sub(r'fo:language="fr" fo:country="FR"', 'fo:language="%s" fo:country="%s"' % (lg, co), doc)
    doc = re.sub(r'fo:language="fr" fo:country="none"', 'fo:language="%s" fo:country="none"' % lg, doc)
    doc = doc.replace('<dc:language>fr-FR</dc:language>', '<dc:language>%s</dc:language>' % lang)
    for fr, en in tm['strings'].items():
        f, t = escape(fr), escape(en)
        doc = doc.replace('>%s</text:index-title-template>' % f, '>%s</text:index-title-template>' % t)
        doc = re.sub(r'(<meta:user-defined [^>]*>)%s(</meta:user-defined>)' % re.escape(f),
                     lambda m: m.group(1) + t + m.group(2), doc)
    import xml.dom.minidom as dm
    dm.parseString(doc.encode('utf-8'))
    open(out, 'w', encoding='utf-8').write(doc)
    print('%d segments translated, %d left in French -> %s' % (done, missing, out))


if __name__ == '__main__':
    a = sys.argv[1:]
    opt = {}
    for o in ('--start', '--end', '--lang'):
        if o in a:
            i = a.index(o); opt[o[2:]] = a[i + 1]; del a[i:i + 2]
    if '--code' in a:
        a.remove('--code'); opt['code'] = True
    {'extract': cmd_extract, 'merge': cmd_merge, 'apply': cmd_apply}[a[0]](*a[1:], **opt)
