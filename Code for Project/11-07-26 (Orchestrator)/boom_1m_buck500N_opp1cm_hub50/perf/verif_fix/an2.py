"""Scratch: regress Abaqus SK/SM columns on OpenSees curvatures (curvature-label check)."""
import sys
from pathlib import Path
import numpy as np
sys.path.insert(0, str(Path(__file__).resolve().parents[5] / '.claude' / 'verification'))
import compare_results as cr

os_ = cr.load_opensees(sys.argv[1]); ab = cr.load_abaqus(sys.argv[2])
m = cr.align(os_, ab); em = m['elem_map']; st = os_['strains']
print(ab['meta'].get('version'), {f: ab['meta']['fields'][f]['components'] for f in ab['meta']['fields']})
print({f: ab['meta']['fields'][f]['section_point_descriptions'] for f in ('S',) if f in ab['meta']['fields']})
for f in ('SK', 'SM'):
    if 'F_' + f not in ab:
        continue
    A = ab['F_' + f][:, 0, :][em]; B = st[:, 3:6]
    for c, lab in enumerate(ab['meta']['fields'][f]['components']):
        print(f, lab, ' | '.join(f'{b}: s={A[:, c] @ B[:, j] / (B[:, j] @ B[:, j]):+.3f} r={np.corrcoef(A[:, c], B[:, j])[0, 1]:+.3f}'
                                 for j, b in enumerate(['k11', 'k22', 'k12'])))
