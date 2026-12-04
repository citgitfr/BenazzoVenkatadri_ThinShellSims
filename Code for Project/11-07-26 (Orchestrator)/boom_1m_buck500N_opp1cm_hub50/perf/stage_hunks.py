"""Write a patch of only the buckling-solver hunks of study.py (for git apply --cached)."""
import subprocess, sys
diff = subprocess.run(['git', 'diff', '-U3', '--', '.claude/orchestrator/tools/study.py'],
                      capture_output=True, text=True, check=True).stdout
lines = diff.splitlines(keepends=True)
head, hunks, cur = [], [], None
for ln in lines:
    if ln.startswith('@@'):
        cur = [ln]; hunks.append(cur)
    elif cur is None:
        head.append(ln)
    else:
        cur.append(ln)
keep = [h for h in hunks if any('solver_settings' in l for l in h)]
assert len(keep) == 2, len(keep)
open(sys.argv[1], 'w', newline='\n').write(''.join(head) + ''.join(''.join(h) for h in keep))
print('kept', len(keep), 'of', len(hunks), 'hunks')
