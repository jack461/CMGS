"""Remove the old traces of the work on CMGS, only those known to be useless (2026-12-01, the request of the author).

  python3 -I CMGS-aux/tools/cleanup/cmgs_cleanup.py            (a report only : nothing is removed)
  python3 -I CMGS-aux/tools/cleanup/cmgs_cleanup.py --apply    (removes)

The rules (each one can be turned off : --no-logs, --no-runs, --no-shots, --no-backups) :

  logs     the system logs exported by the plugins (key p, automatic tests), syslog-<Plugin>-<date>.txt, in the folders of
           the REAPER projects (~/Music/REAPER-Projects) and of CMGS-FULL, older than --log-days days (7) : removed.
  runs     the copies of the instructions of the automatic tests, REAPER/CMGS-run-<date>.txt, older than --log-days days
           (and CMGS-run-result.txt is kept) : removed.
  shots    the screenshots CleanShot*.png / .jpg of ~/Pictures and ~/Desktop, older than --shot-days days (14) : MOVED TO
           THE TRASH (they may be wanted again : the Trash keeps them until it is emptied). A screenshot named in a file of
           the folder --keep-list (one name per line) is kept.
  backups  the files of CMGS/Backups whose exact content is in the history of the git repository (a blob reachable from a
           commit : git rev-list --objects --all), older than --backup-days days (7) : removed, then the folders left empty.
           A file that git does not know (a version never committed, a private file such as Backups/Acousmonef) is never
           touched ; the folders listed in --keep-dirs (Acousmonef, tools by default) are never looked at.

The report : what goes (and why), what stays, the space freed. Exit status 0.
"""
import argparse, os, subprocess, sys, time, shutil

HOME = os.path.expanduser('~')
REPO = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..'))
REAPER = os.path.join(HOME, 'Library', 'Application Support', 'REAPER')

ap = argparse.ArgumentParser()
ap.add_argument('--apply', action='store_true')
ap.add_argument('--log-days', type=float, default=7)
ap.add_argument('--shot-days', type=float, default=14)
ap.add_argument('--backup-days', type=float, default=7)
ap.add_argument('--no-logs', action='store_true')
ap.add_argument('--no-runs', action='store_true')
ap.add_argument('--no-shots', action='store_true')
ap.add_argument('--no-backups', action='store_true')
ap.add_argument('--keep-dirs', default='Acousmonef,tools')
ap.add_argument('--keep-list', default=os.path.join(REPO, 'CMGS-aux', 'tools', 'cleanup', 'keep.txt'))
a = ap.parse_args()
now = time.time()
total = {'files': 0, 'bytes': 0}


def old(p, days):
    return (now - os.path.getmtime(p)) > days * 86400


def size(p):
    try:
        return os.path.getsize(p)
    except OSError:
        return 0


def gone(p, why, trash=False):
    total['files'] += 1
    total['bytes'] += size(p)
    print('  %s %s  (%s)' % ('trash ' if trash else 'remove', p, why))
    if a.apply:
        if trash:
            d = os.path.join(HOME, '.Trash', os.path.basename(p))
            if os.path.exists(d):
                d = d + '-' + time.strftime('%Y%m%d-%H%M%S')
            shutil.move(p, d)
        else:
            os.remove(p)


def walk(roots, test):
    for r in roots:
        for dp, dn, fn in os.walk(r):
            dn[:] = [d for d in dn if not d.startswith('.')]
            for f in fn:
                if test(f):
                    yield os.path.join(dp, f)


print('CMGS cleanup %s : %s' % (time.strftime('%Y-%m-%d %H:%M'), 'REMOVING' if a.apply else 'report only (--apply to remove)'))
print('(the removed files can also be found in the backups of Carbon Copy Cloner)')


def rule_logs():
    print('logs : syslog-*.txt older than %g days' % a.log_days)
    roots = [os.path.join(HOME, 'Music', 'REAPER-Projects'), os.path.dirname(REPO)]
    for p in sorted(walk(roots, lambda f: f.startswith('syslog-') and f.endswith('.txt'))):
        if old(p, a.log_days):
            gone(p, 'log older than %g days' % a.log_days)


def rule_runs():
    print('runs : REAPER/CMGS-run-<date>.txt older than %g days' % a.log_days)
    for f in sorted(os.listdir(REAPER)):
        p = os.path.join(REAPER, f)
        if f.startswith('CMGS-run-') and f.endswith('.txt') and f != 'CMGS-run-result.txt' and old(p, a.log_days):
            gone(p, 'instructions of an old automatic test')


def rule_shots():
    print('shots : CleanShot* older than %g days (to the Trash)' % a.shot_days)
    keep = set()
    if os.path.exists(a.keep_list):
        keep = {l.strip() for l in open(a.keep_list, encoding='utf-8') if l.strip() and not l.startswith('#')}
    for d in (os.path.join(HOME, 'Pictures'), os.path.join(HOME, 'Desktop')):
        if not os.path.isdir(d):
            continue
        for f in sorted(os.listdir(d)):
            p = os.path.join(d, f)
            if f.startswith('CleanShot') and os.path.isfile(p) and old(p, a.shot_days):
                if f in keep:
                    print('  keep   %s  (in %s)' % (p, a.keep_list))
                else:
                    gone(p, 'screenshot older than %g days' % a.shot_days, trash=True)


def rule_backups():
    B = os.path.join(REPO, 'Backups')
    print('backups : files of Backups known to git, older than %g days' % a.backup_days)
    blobs = set()
    out = subprocess.run(['git', '-C', REPO, 'rev-list', '--objects', '--all'], capture_output=True, text=True).stdout
    for l in out.splitlines():
        blobs.add(l.split(' ', 1)[0])
    skip = {x.strip() for x in a.keep_dirs.split(',') if x.strip()}
    kept_unknown = 0
    files = []
    for dp, dn, fn in os.walk(B):
        if os.path.relpath(dp, B).split(os.sep)[0] in skip:
            dn[:] = []
            continue
        for f in fn:
            files.append(os.path.join(dp, f))
    # (the hashes of all the files at once : git hash-object --stdin-paths)
    hs = subprocess.run(['git', '-C', REPO, 'hash-object', '--stdin-paths'], input='\n'.join(files) + '\n',
                        capture_output=True, text=True).stdout.split() if files else []
    for p, h in zip(files, hs):
        if h in blobs:
            if old(p, a.backup_days):
                gone(p, 'its content is in the git history')
        else:
            kept_unknown += 1
    print('  (%d file(s) of Backups unknown to git : kept)' % kept_unknown)
    if a.apply:
        for dp, dn, fn in sorted(os.walk(B, topdown=False)):
            if dp != B and not os.listdir(dp) and os.path.relpath(dp, B).split(os.sep)[0] not in skip:
                os.rmdir(dp)


# (each rule on its own : one that fails, a folder refused by macOS for instance, is reported and the others go on)
for off, f in ((a.no_logs, rule_logs), (a.no_runs, rule_runs), (a.no_shots, rule_shots), (a.no_backups, rule_backups)):
    if not off:
        try:
            f()
        except Exception as x:
            print('  ERROR in %s : %s' % (f.__name__, x))

print('%s : %d file(s), %.1f MB' % ('removed' if a.apply else 'would be removed', total['files'], total['bytes'] / 1e6))
