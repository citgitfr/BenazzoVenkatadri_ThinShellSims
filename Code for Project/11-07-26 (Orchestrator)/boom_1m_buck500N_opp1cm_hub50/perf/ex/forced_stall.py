"""Run boom_buckling with stall_frac 0.01 so every step past B_pass counts as hard (forces the new stop)."""
import sys, json
from pathlib import Path
sys.path.insert(0, r'C:\Users\fbenazzo\Desktop\ME295\BenazzoVenkatadri_ThinShellSims\.claude\skills\shell-buckling')
import shell_buckling as sb, boom_buckling as bb
orig = sb.imperfect_path
sb.imperfect_path = lambda *a, **k: orig(*a, **{**k, 'stall_frac': 0.01})
case = json.loads(Path(sys.argv[1]).read_text())
r = bb.run(case, Path('out'), 'B')
print('stop =', r['B']['stop'], 'peak =', r['B']['peak_load'], 'last =', r['B']['peak_is_last_point'])
