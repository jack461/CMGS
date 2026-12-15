#!/usr/bin/env python3
"""
ai_kit.py  (2026-12-13)
The kit given to an AI (Claude, ChatGPT ...) so that it helps a user of Espaces: CMGS-docs/AI-Kit/.

    python3 -I CMGS-aux/tools/ai_kit.py

- writes CMGS-docs/AI-Kit/06-Error-codes.md from CMGS-data/CMGS-Erreurs.tsv: the codes of all the applications ("tous",
  but the internal ones of the static memory, 01xx), those of Espaces, and those of the rubric Layout (1644 ... 1648,
  shared by the applications);
- writes CMGS-docs/AI-Kit/CMGS-Espaces-AI-Kit.md: the files 00 ... 06 in one file, for the AI tools that take few files;
- prints the size of each file (a free AI tier takes less: keep the whole kit near 100 KB).
The other files of the kit (00 ... 05, README.md) are written by hand.
"""
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
KIT = os.path.join(ROOT, "CMGS-docs", "AI-Kit")
TSV = os.path.join(ROOT, "CMGS-data", "CMGS-Erreurs.tsv")
ONE = "CMGS-Espaces-AI-Kit.md"
LAYOUT = range(1644, 1649)


def keep(code, apps):
    n = int(code)
    if n in LAYOUT:
        return True
    if "Espaces" in apps:
        return True
    return apps == "tous" and not code.startswith("01")


def errors():
    rows = []
    with open(TSV, encoding="utf-8") as f:
        for line in f:
            p = line.rstrip("\n").split("\t")
            if len(p) < 3 or not p[0].isdigit():
                continue
            if keep(p[0], p[1].strip()):
                # (the rubric Layout is read by every application, whatever the table says)
                rows.append((p[0], "tous" if int(p[0]) in LAYOUT else p[1].strip(), p[2].strip()))
    rows.sort(key=lambda r: int(r[0]))
    out = [
        "# Error codes (Espaces and mSL)",
        "",
        "A line `ERR: nnnn ...` of the System Log, or the result `nnnn` of `settings(...)`, gives the code below. The texts",
        "are in French (the language of the CMGS sources): translate them for the user. `tous`: every CMGS plugin.",
        "In the module *mSL Console*, `? nnnn` shows the explanation and the detail of the last occurrence.",
        "",
        "Families: 02xx the configuration (conf, scene, group, prop, actions); 08xx user modules; 1xxx to 23xx the",
        "language (compilation, execution) and the shared rubrics (Layout, GUI, Curve); 24xx and 25xx the Espaces",
        "settings blocks (hppos, Edit, MetaSurface, Sound Brush, Space, Listener ...).",
        "",
    ]
    for c, a, t in rows:
        out.append("- **%s** (%s) %s" % (c, a, t))
    out.append("")
    return "\n".join(out)


def main():
    if not os.path.isdir(KIT):
        sys.exit("ai_kit : no folder " + KIT)
    with open(os.path.join(KIT, "06-Error-codes.md"), "w", encoding="utf-8", newline="\n") as f:
        f.write(errors())
    parts = sorted(n for n in os.listdir(KIT) if n[:2].isdigit() and n.endswith(".md"))
    with open(os.path.join(KIT, ONE), "w", encoding="utf-8", newline="\n") as f:
        f.write("# CMGS Espaces: the kit for an AI assistant, in one file\n\n")
        f.write("The parts below are the files " + ", ".join("`%s`" % n for n in parts) + ".\n")
        for n in parts:
            with open(os.path.join(KIT, n), encoding="utf-8") as g:
                f.write("\n\n<!-- ===== %s ===== -->\n\n" % n)
                f.write(g.read().rstrip("\n") + "\n")
    total = 0
    for n in parts + [ONE]:
        s = os.path.getsize(os.path.join(KIT, n))
        if n != ONE:
            total += s
        print("%7d  %s" % (s, n))
    print("%7d  (the parts)" % total)


if __name__ == "__main__":
    main()
