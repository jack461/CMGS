#!/usr/bin/env python3
"""Prepare a version of CMGS for ReaPack.

    python3 -I CMGS-aux/tools/reapack_release.py                    # check only: report what is out of step
    python3 -I CMGS-aux/tools/reapack_release.py 0.9.1 "What changed."  # set this version everywhere
(the versions are made by CMGS-aux/tools/release/release.py: X.Y stable, X.Y-dev.YYYY.MM.DD[.N] and X.Y-rcN
pre-releases)

All CMGS has one version, written in the four packages of the index:
  CMGS-effects/GamePlayer.jsfx       version: / changelog:   (the package of all the plug-ins)
  CMGS-data/CMGS-data.data           @version / @changelog
  CMGS-scripts/CMGS-scripts.data     @version / @changelog
  ReaPack/CMGS-auxiliary.data        @version / @changelog
The tool also
  - rewrites the provides list of GamePlayer.jsfx from the .jsfx files of CMGS-effects (a new plug-in is never
    forgotten), and adds "noindex: true" after the desc line of the other .jsfx (they are not packages of their own);
  - lists the files of CMGS-data and CMGS-scripts known to git that no @provides line covers.
Then: git commit, reapack-index --commit (it reads .reapack-index.conf and adds index.xml to a commit of its own),
git push. Details: CMGS-Internals, chapter on ReaPack.
"""
import fnmatch
import os
import re
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
GP = "CMGS-effects/GamePlayer.jsfx"
DATAS = ["CMGS-data/CMGS-data.data", "CMGS-scripts/CMGS-scripts.data", "ReaPack/CMGS-auxiliary.data"]
VERS_RE = re.compile(r"^\d+\.\d+(\.\d+)?(-(dev\.\d{4}\.\d{2}\.\d{2}(\.\d+)?|rc\d+))?$")  # X.Y[.Z], X.Y-dev.YYYY.MM.DD[.N], X.Y-rcN


def rd(p):
    with open(os.path.join(ROOT, p), encoding="utf-8", newline="") as f:
        return f.read()


def wr(p, s):
    with open(os.path.join(ROOT, p), "w", encoding="utf-8", newline="") as f:
        f.write(s)


def jsfx_list():
    d = os.path.join(ROOT, "CMGS-effects")
    return sorted(f for f in os.listdir(d) if f.endswith(".jsfx"))


def gp_provides(s):
    """The provides block of GamePlayer.jsfx rewritten from the folder."""
    lines = ["provides:", "  . > ../GamePlayer.jsfx"]
    lines += ["  %s > ../%s" % (f, f) for f in jsfx_list() if f != "GamePlayer.jsfx"]
    lines += ["  CMGS-libs/*.jsfx-inc > ../CMGS-libs/", "  README.txt > ../README.txt"]
    m = re.search(r"^provides:\n(?:  .*\n)+", s, re.M)
    if not m:
        sys.exit("no provides: block in " + GP)
    return s[:m.start()] + "\n".join(lines) + "\n" + s[m.end():]


def noindex(s):
    if re.search(r"^noindex:\s*true\s*$", s, re.M):
        return s
    m = re.search(r"^desc:.*\n", s, re.M)
    if not m:
        return s
    return s[:m.end()] + "noindex: true\n" + s[m.end():]


def covered(data_file):
    """Files of the folder of a .data known to git, and those no @provides pattern covers."""
    s = rd(data_file)
    folder = os.path.dirname(data_file)
    pats = []
    inprov = False
    for ln in s.splitlines():
        if ln.startswith("@provides"):
            inprov = True
            continue
        if inprov and ln.startswith("@"):
            inprov = False
        if inprov and ln.strip():
            src = re.sub(r"^\[[^\]]*\]\s*", "", ln.strip()).split(" > ")[0].strip()
            pats.append(src)
    out = subprocess.run(["git", "-C", ROOT, "ls-files", folder], capture_output=True, text=True).stdout.split()
    miss = []
    for f in out:
        rel = os.path.relpath(f, folder)
        if rel == os.path.basename(data_file) or rel.endswith(".md") and folder == "CMGS-data":
            continue
        if not any(fnmatch.fnmatch(rel, p) and ("/" in p or "/" not in rel) for p in pats):
            miss.append(f)
    return miss


IGNORED_SCRIPTS = ("CMGS-scripts/Tests/",)  # never distributed


def main():
    a = sys.argv[1:]
    setv = None
    if a:
        if len(a) != 2 or not VERS_RE.match(a[0]):
            sys.exit(__doc__)
        setv, chg = a[0], " ".join(a[1].split())
    vers = {}
    s = rd(GP)
    if setv:
        s = re.sub(r"^version:.*$", "version: " + setv, s, count=1, flags=re.M)
        s = re.sub(r"^changelog:.*$", "changelog: " + chg, s, count=1, flags=re.M)
    s2 = gp_provides(s)
    if s2 != rd(GP):
        wr(GP, s2)
        print("written", GP)
    vers[GP] = re.search(r"^version:\s*(\S+)", s2, re.M).group(1)
    for f in jsfx_list():
        if f == "GamePlayer.jsfx":
            continue
        p = "CMGS-effects/" + f
        t = rd(p)
        t2 = noindex(t)
        if t2 != t:
            wr(p, t2)
            print("noindex added to", p)
    for p in DATAS:
        t = rd(p)
        if setv:
            t2 = re.sub(r"^@version .*$", "@version " + setv, t, count=1, flags=re.M)
            t2 = re.sub(r"^@changelog .*$", "@changelog " + chg, t2, count=1, flags=re.M)
            if t2 != t:
                wr(p, t2)
                print("written", p)
            t = t2
        vers[p] = re.search(r"^@version (\S+)", t, re.M).group(1)
    for p, v in vers.items():
        print("%-34s %s" % (p, v))
    if len(set(vers.values())) != 1:
        print("WARNING: the versions differ: give one version to all (reapack_release.py VERSION \"changelog\")")
    for p in DATAS[:2]:
        for m in covered(p):
            if not m.startswith(IGNORED_SCRIPTS):
                print("not distributed (no @provides line covers it):", m)
    if setv:
        print("next: git commit, then reapack-index --commit (PATH=$HOME/.gem/ruby/2.6.0/bin:$PATH), then git push")


if __name__ == "__main__":
    main()
