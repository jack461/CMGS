#!/usr/bin/env python3
"""The versions of CMGS : the experimental one (main, every day) and the stable ones (tags vX.Y, GitHub releases).

    python3 -I CMGS-aux/tools/release/release.py check [--tests] [--version X.Y]
    python3 -I CMGS-aux/tools/release/release.py dev [--push]
    python3 -I CMGS-aux/tools/release/release.py rc X.Y [--push] [--skip-tests]
    python3 -I CMGS-aux/tools/release/release.py stable X.Y [--push] [--skip-tests]

check   the conditions of a stable version: a clean working tree, the code checks (paren_balance, def_order) of every
        plug-in, CMGS-auxiliary.eel up to date, one version in the four ReaPack headers, reapack-index --check, the
        English manual complete (no segment left to translate), the PDF newer than their .fodt, the section of the
        version in CHANGELOG.md, the hand tests done for it (hand-tests.md); --tests : the automatic suites of
        autotests.txt too (REAPER closed ; long).
dev     the experimental version of the day, X.Y-dev.YYYY.MM.DD (then .2, .3 the same day), X.Y the next stable version:
        the four headers, a commit, index.xml regenerated and committed. ReaPack shows it only to the users who
        enabled the pre-releases. --push : git push.
rc      a release candidate X.Y-rcN (N : the next one), a pre-release too: the checks but the hand tests, the headers,
        the commits, the tag vX.Y-rcN ; --push : the push and a GitHub pre-release.
stable  the stable version X.Y: all the checks (with the automatic suites unless --skip-tests), the headers (the
        changelog: the first line of the section of CHANGELOG.md), the commits, the tag vX.Y, the archive
        CMGS-X.Y.zip (the files of a manual install, the README, the CHANGELOG, the PDF of the manuals) in ../CMGS-dist ;
        --push : the push of main and of the tag, the GitHub release (the archive, the PDF, the section as notes).
The design: CMGS-Internals, chapter "Versions stables et expérimentales" (md2odt/CMGS-Internals-ch-versions.md).
"""
import datetime
import glob
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
HERE = os.path.join(ROOT, "CMGS-aux", "tools", "release")
TOOLS = os.path.join(ROOT, "CMGS-aux", "tools")
GEMBIN = os.path.expanduser("~/.gem/ruby/2.6.0/bin")
HEADERS = ["CMGS-effects/GamePlayer.jsfx", "CMGS-data/CMGS-data.data", "CMGS-scripts/CMGS-scripts.data",
           "ReaPack/CMGS-auxiliary.data"]
USER_FILES = {"Expressions.mSL"}  # untracked files of the author, never part of a version
TRAILER = "\n\nCo-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>\n"
STABLE_RE = re.compile(r"^\d+\.\d+(\.\d+)?$")


def run(cmd, cwd=ROOT, check=False, env=None):
    e = dict(os.environ)
    e["PATH"] = GEMBIN + os.pathsep + e.get("PATH", "")
    if env:
        e.update(env)
    r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, env=e)
    if check and r.returncode != 0:
        sys.exit("FAILED: %s\n%s%s" % (" ".join(cmd), r.stdout, r.stderr))
    return r


def git(*a, check=True):
    return run(["git"] + list(a), check=check).stdout.strip()


def py(*a):
    return run([sys.executable, "-I"] + list(a))


# ---------------------------------------------------------------- the checks

def chk_clean(pb):
    if git("status", "--porcelain", "--untracked-files=no"):
        pb.append("uncommitted changes (git status)")
    for ln in git("status", "--porcelain").splitlines():
        if ln.startswith("??") and ln[3:].strip() not in USER_FILES:
            print("  note: untracked", ln[3:])


def chk_code(pb):
    eff = os.path.join(ROOT, "CMGS-effects")
    for f in sorted(glob.glob(os.path.join(eff, "*.jsfx"))):
        n = os.path.basename(f)
        r = run([sys.executable, "-I", os.path.join(TOOLS, "paren_balance.py"), n], cwd=eff)
        if " balance 0 " not in r.stdout or "issues []" not in r.stdout:
            pb.append("paren_balance %s: %s" % (n, r.stdout.strip()))
        r = run([sys.executable, "-I", os.path.join(TOOLS, "def_order.py"), n], cwd=eff)
        bad = [x for x in r.stdout.splitlines() if "used before its definition" in x]
        if bad or r.returncode != 0:
            pb.append("def_order %s: %s" % (n, "; ".join(bad[:3]) or r.stderr.strip()[:200]))


def chk_aux(pb):
    r = py(os.path.join(TOOLS, "make_auxiliary.py"), "--check")
    if r.returncode != 0:
        pb.append(r.stdout.strip())


def chk_reapack(pb):
    r = py(os.path.join(TOOLS, "reapack_release.py"))
    if "WARNING" in r.stdout or "not distributed" in r.stdout or r.returncode != 0:
        pb.append("reapack_release.py: " + r.stdout.strip().replace("\n", " | "))
    r = run(["reapack-index", "--check"])
    out = r.stdout + r.stderr  # (its summary goes to stderr)
    if r.returncode != 0 or " with 0 failures" not in out:
        pb.append("reapack-index --check: " + out.strip()[-400:])


def chk_translation(pb):
    out = os.path.join(HERE, ".missing.json")
    r = py(os.path.join(TOOLS, "translate", "fodt_translate.py"), "extract", "CMGS-docs/CMGS-Manuel.fodt",
           "CMGS-aux/tools/translate/CMGS-Manuel-EN.json", out, "--code")
    if os.path.exists(out):
        os.remove(out)
    m = re.search(r"(\d+) to translate", r.stdout + r.stderr)
    if not m or m.group(1) != "0":
        pb.append("the English manual is not complete: %s" % (r.stdout + r.stderr).strip()[-200:])


def chk_pdf(pb):
    for f in sorted(glob.glob(os.path.join(ROOT, "CMGS-docs", "*.fodt"))):
        p = f[:-5] + ".pdf"
        if not os.path.exists(p):
            print("  note: no PDF for", os.path.basename(f))
        elif os.path.getmtime(p) + 1 < os.path.getmtime(f):
            pb.append("%s older than its .fodt: regenerate the PDF" % os.path.basename(p))


def changelog_section(v):
    p = os.path.join(ROOT, "CHANGELOG.md")
    if not os.path.exists(p):
        return None
    s = open(p, encoding="utf-8").read()
    m = re.search(r"^## %s\b.*?\n(.*?)(?=^## |\Z)" % re.escape(v), s, re.M | re.S)
    return m.group(1).strip() if m else None


def chk_changelog(pb, v):
    sec = changelog_section(v) if v else ""
    if v and not sec:
        pb.append("CHANGELOG.md has no section '## %s'" % v)
    elif v and ("to be written" in sec or "à rédiger" in sec):
        pb.append("CHANGELOG.md: the section '## %s' is still to be written" % v)


def chk_hand(pb, v):
    p = os.path.join(HERE, "hand-tests.md")
    s = open(p, encoding="utf-8").read() if os.path.exists(p) else ""
    if v and not re.search(r"^Fait pour la version\s*:\s*%s\s*$" % re.escape(v), s, re.M):
        pb.append("hand-tests.md: the hand tests are not marked done for %s ('Fait pour la version : %s')" % (v, v))


def chk_tests(pb):
    if run(["pgrep", "-x", "REAPER"]).returncode == 0:
        pb.append("automatic tests: REAPER is running, quit it first")
        return
    sh = os.path.join(TOOLS, "autotest", "cmgs_test.sh")
    for ln in open(os.path.join(HERE, "autotests.txt"), encoding="utf-8"):
        if not ln.strip() or ln.startswith("#"):
            continue
        opts, prj, app, scripts = [x.strip() for x in ln.split("|")]
        files = []
        for g in scripts.split():
            files += sorted(glob.glob(os.path.join(ROOT, g)))
        cmd = [sh] + opts.split() + [os.path.expanduser(prj), app] + files
        print("  tests %s: %d scripts ..." % (app, len(files)), flush=True)
        r = run(cmd)
        lines = (r.stdout + r.stderr).strip().splitlines()
        # the failures (ÉCHEC / FAIL and their "missing ..." lines) wherever they are, then the summary
        bad = [l for i, l in enumerate(lines[:-6]) if re.search(r"ÉCHEC|FAIL|unexpected|missing|\?\?\?", l)]
        tail = "\n".join(bad[:40] + lines[-6:])
        print("    " + tail.replace("\n", "\n    "))
        if r.returncode != 0:
            pb.append("automatic tests %s: exit %d" % (app, r.returncode))


def check(version=None, tests=False, hand=True):
    pb = []
    steps = [("working tree", chk_clean), ("code", chk_code), ("auxiliary script", chk_aux),
             ("ReaPack", chk_reapack), ("English manual", chk_translation), ("PDF", chk_pdf)]
    for name, f in steps:
        print("check:", name, flush=True)
        f(pb)
    if version:
        base = version.split("-")[0]
        print("check: CHANGELOG", flush=True)
        chk_changelog(pb, base)
        if hand:
            print("check: hand tests", flush=True)
            chk_hand(pb, base)
    if tests:
        print("check: automatic tests (long)", flush=True)
        chk_tests(pb)
    print()
    if pb:
        print("NOT READY:")
        for x in pb:
            print("  -", x)
    else:
        print("all the checks passed")
    return not pb


# ---------------------------------------------------------------- the versions

def tags():
    return git("tag", "--list", "v*").split()


def next_stable():
    vs = [t[1:] for t in tags() if STABLE_RE.match(t[1:])]
    if not vs:
        return "1.0"
    last = max(vs, key=lambda v: [int(x) for x in v.split(".")])
    a = [int(x) for x in last.split(".")]
    return "%d.%d" % (a[0], a[1] + 1)


def current_version():
    s = open(os.path.join(ROOT, HEADERS[0]), encoding="utf-8").read()
    return re.search(r"^version:\s*(\S+)", s, re.M).group(1)


def set_version(v, changelog):
    r = py(os.path.join(TOOLS, "reapack_release.py"), v, changelog)
    if r.returncode != 0 or "WARNING" in r.stdout:
        sys.exit("reapack_release.py failed:\n" + r.stdout + r.stderr)


def commit(msg, files):
    git("add", *files)
    r = subprocess.run(["git", "commit", "-q", "-F", "-"], cwd=ROOT, input=msg + TRAILER, text=True,
                       capture_output=True)
    if r.returncode != 0:
        sys.exit("git commit failed:\n" + r.stdout + r.stderr)


def index_commit(v):
    r = run(["reapack-index", "--no-commit"])
    if r.returncode != 0:
        sys.exit("reapack-index failed:\n" + r.stdout + r.stderr)
    if ('<version name="%s"' % v) not in open(os.path.join(ROOT, "index.xml"), encoding="utf-8").read():
        sys.exit("index.xml has no version %s: see reapack-index --check\n%s" % (v, (r.stdout + r.stderr)[-600:]))
    if git("status", "--porcelain", "index.xml"):
        commit("The ReaPack index for CMGS %s (reapack-index), the files of the version at the commit %s"
               % (v, git("rev-parse", "--short", "HEAD~0")), ["index.xml"])


def require_clean():
    if git("status", "--porcelain", "--untracked-files=no"):
        sys.exit("commit (or put aside) the changes first: the version is made from the committed state")


def push(tag=None):
    git("push", "-q", "origin", "main")
    if tag:
        git("push", "-q", "origin", tag)


def dev(do_push):
    require_clean()
    base = next_stable()
    day = datetime.date.today().strftime("%Y.%m.%d")  # (reapack-index refuses a segment > 65535 : not YYYYMMDD)
    cur = current_version()
    v = "%s-dev.%s" % (base, day)
    if cur == v or cur.startswith(v + "."):
        n = int(cur[len(v) + 1:] or 1) + 1 if cur != v else 2
        v = "%s.%d" % (v, n)
    set_version(v, "Experimental version of %s (updated every day ; may be unstable)." % datetime.date.today().isoformat())
    commit("CMGS %s: the experimental version of the day (ReaPack pre-release, for the users who enabled the "
           "pre-releases), the four ReaPack headers" % v, HEADERS)
    index_commit(v)
    if do_push:
        push()
    print("experimental version", v, "(pushed)" if do_push else "(not pushed)")


def stable(v, rc, do_push, skip_tests):
    if not STABLE_RE.match(v):
        sys.exit("a stable version is X.Y or X.Y.Z")
    require_clean()
    if rc:
        n = 1 + max([int(t.rsplit("rc", 1)[1]) for t in tags() if t.startswith("v%s-rc" % v)] or [0])
        ver = "%s-rc%d" % (v, n)
    else:
        ver = v
    if ("v" + ver) in tags():
        sys.exit("the tag v%s exists already" % ver)
    if not check(version=ver, tests=not skip_tests, hand=not rc):
        sys.exit("not published")
    notes = changelog_section(v)
    first = next((ln.strip("-* ").strip() for ln in notes.splitlines() if ln.strip() and not ln.startswith("#")), "")
    set_version(ver, ("Release candidate %s: " % ver if rc else "") + first)
    commit("CMGS %s: %s, the four ReaPack headers (the notes: CHANGELOG.md)"
           % (ver, "a release candidate (ReaPack pre-release)" if rc else "a stable version"), HEADERS)
    index_commit(ver)
    tag = "v" + ver
    git("tag", "-a", tag, "-m", "CMGS %s" % ver)
    dist = os.path.join(os.path.dirname(ROOT), "CMGS-dist")
    os.makedirs(dist, exist_ok=True)
    zp = os.path.join(dist, "CMGS-%s.zip" % ver)
    paths = ["CMGS-effects", "CMGS-data", "CMGS-scripts", "CMGS-auxiliary.eel", "README.md", "CHANGELOG.md"]
    paths += sorted(os.path.relpath(p, ROOT) for p in glob.glob(os.path.join(ROOT, "CMGS-docs", "*.pdf")))
    git("archive", "--format=zip", "--prefix=CMGS-%s/" % ver, "-o", zp, tag, *paths)
    nf = os.path.join(dist, "notes-%s.md" % ver)
    open(nf, "w", encoding="utf-8").write(notes + "\n")
    print("archive:", zp)
    if do_push:
        push(tag)
        pdfs = sorted(glob.glob(os.path.join(ROOT, "CMGS-docs", "*.pdf")))
        cmd = ["gh", "release", "create", tag, zp] + pdfs + ["--title", "CMGS %s" % ver, "--notes-file", nf]
        if rc:
            cmd.append("--prerelease")
        r = run(cmd)
        print(r.stdout + r.stderr)
    print("version", ver, "made" + (" and published" if do_push else " (not pushed: git push origin main %s, "
                                                                       "then the GitHub release)" % tag))


def main():
    a = sys.argv[1:]
    if not a or a[0] not in ("check", "dev", "rc", "stable"):
        sys.exit(__doc__)
    if a[0] == "check":
        v = a[a.index("--version") + 1] if "--version" in a else None
        sys.exit(0 if check(version=v, tests="--tests" in a) else 1)
    if a[0] == "dev":
        dev("--push" in a)
        return
    if len(a) < 2:
        sys.exit(__doc__)
    stable(a[1], a[0] == "rc", "--push" in a, "--skip-tests" in a)


if __name__ == "__main__":
    main()
