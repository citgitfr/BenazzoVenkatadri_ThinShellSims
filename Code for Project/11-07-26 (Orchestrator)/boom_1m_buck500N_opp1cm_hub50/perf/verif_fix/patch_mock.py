"""Scratch: patch the scratch copy of odb_mock.py (Abaqus 2026 SK/SM order, per-section section points, web laminate)."""
from pathlib import Path

p = Path(__file__).parent / 'verification' / 'odb_mock.py'
t = p.read_text(encoding='utf-8')
rep = [
("""another order, the rigid-end master as an assembly reference point, element
fields at the centroid with 3 section points per ply (S in ply axes), section
strains/curvatures/forces in the facet axes, and for displacement control a
Riks-like step with LPF history. Ply stresses come from the failure-check
skill and section forces from laminate-properties (independent of
compare_results.py). Perturbations (scale a field, flip a sign) test that
the comparison reports them.
""",
"""another order, the rigid-end master as an assembly reference point, element
fields at the centroid with 3 section points per ply (S in ply axes; numbered
3k-2, 3k-1, 3k from the bottom and described as Abaqus 2026 does, 'SNEG,
(fraction = -1.0), Layer = 1', 'fraction = -0.833333, Layer = 1', ... with the
fraction of the whole thickness; sp='default': only Abaqus' default points,
bottom of layer 1 and top of the last layer), section strains/curvatures/
forces in the facet axes with Abaqus 2026's component order and labels (SK
data [kyy, kxx, kxy] labelled SK1, SK2, SK3: SK1 = curvature about local
axis 1; SM data [M22, M11, M12] labelled SM2, SM1, SM3), and for
displacement control a Riks-like step with LPF history. Web facets (TRAC /
omega / corrugated) carry the doubled laminate, found with
failure_check.facet_groups. Ply stresses come from the failure-check skill
and section forces from laminate-properties (independent of
compare_results.py). Perturbations (scale a field, flip a sign) test that
the comparison reports them.
"""),
("""_SKILLS = Path(__file__).resolve().parents[1] / 'skills'
""",
"""_HERE = Path(__file__).resolve()
_SKILLS = next((q / '.claude' / 'skills' for q in _HERE.parents if (q / '.claude' / 'skills').is_dir()),
               _HERE.parents[1] / 'skills')
"""),
("""def make_odb(npz, u_scale=1.0, field_scale=None, n_frames=4, n_sp=3):
    \"\"\"field_scale: {'SK': [1, 1, 2], 'S': [...], ...} multiplies components.\"\"\"
""",
"""def make_odb(npz, u_scale=1.0, field_scale=None, n_frames=4, n_sp=3, sp='all', sk_order='abaqus',
             web_single=False, layer_scale=None):
    \"\"\"field_scale: {'SK': [1, 1, 2], 'S': [...], ...} multiplies the components as stored
    (SK: [SK1, SK2, SK3] = [kyy, kxx, kxy]). sp: 'all' section points or Abaqus' 'default'
    ones. sk_order 'clt': SK stored as [kxx, kyy, kxy] (the old, wrong assumption).
    web_single: web facets get the single laminate (not the FE model's doubled one).
    layer_scale: {layer number: [f11, f22, f12]} multiplies S in that layer only.\"\"\"
"""),
("""    sig12 = fc.ply_stresses(strains, lam, 'centroid')[0][:, 0]           # (nf, ply, 3 z, 3)
    nm = strains.mean(axis=1)[:, :6] @ lam.abd().T                      # N, M from the CLT ABD
    e_mean = strains.mean(axis=1)

    def elem(name, data, comps, sp=None, desc=None):
        s = np.array(field_scale.get(name, [1.0] * len(comps)))
        vals = []
        for e in range(len(faces)):
            if sp is None:
                vals.append(NS(elementLabel=5000 + e, instance=inst, sectionPoint=None, data=tuple(data[e] * s)))
            else:
                for j in range(sp):
                    vals.append(NS(elementLabel=5000 + e, instance=inst, data=tuple(data[e, j] * s),
                                   sectionPoint=NS(number=j + 1, description=desc[j])))
        return Field(vals, comps)

    n_ply = len(lam.plies)
    S = np.zeros((len(faces), n_ply * n_sp, 3))
    desc = []
    for p in range(n_ply):
        for j in range(n_sp):
            zf = j / (n_sp - 1)
            S[:, p * n_sp + j] = sig12[:, p, 0] * (1 - 2 * zf) * (1 - zf) + sig12[:, p, 1] * 4 * zf * (1 - zf) \\
                + sig12[:, p, 2] * zf * (2 * zf - 1)            # quadratic through bottom/mid/top (linear: exact)
            desc.append(f'Layer = {p + 1}, point {j + 1}')
""",
"""    e_mean = strains.mean(axis=1)
    res = dict(meta=meta, faces=faces, points=pts)
    groups = fc.facet_groups(res, lam)[0]                               # flange / web (doubled) facets
    nm = np.zeros((len(faces), 6))
    sp_vals = [[] for _ in faces]                                       # per element: [(number, desc, data)]
    layer_scale = layer_scale or {}
    for _, glam, idx in groups:
        glam = lam if web_single else glam
        nm[idx] = e_mean[idx, :6] @ glam.abd().T                        # N, M from the CLT ABD
        sig12 = fc.ply_stresses(strains[idx], glam, 'centroid')[0][:, 0]      # (n, ply, 3 z, 3)
        n_ply = len(glam.plies)
        for p in range(n_ply):
            for j in range(n_sp):
                num = p * n_sp + j + 1
                if sp == 'default' and num not in (1, n_ply * n_sp):
                    continue
                zf = j / (n_sp - 1)
                v = sig12[:, p, 0] * (1 - 2 * zf) * (1 - zf) + sig12[:, p, 1] * 4 * zf * (1 - zf) \\
                    + sig12[:, p, 2] * zf * (2 * zf - 1)        # quadratic through bottom/mid/top (linear: exact)
                v = v * np.array(layer_scale.get(p + 1, [1.0, 1.0, 1.0]))
                f = -1 + 2 * (p + zf) / n_ply                               # fraction of the whole thickness
                d = (f'SNEG, (fraction = -1.0), Layer = {p + 1}' if num == 1 else
                     f'SPOS, (fraction = 1.0), Layer = {p + 1}' if num == n_ply * n_sp else
                     f'Mid, (fraction = 0.0), Layer = {p + 1}' if abs(f) < 1e-9 else
                     f'fraction = {f:.6f}, Layer = {p + 1}')
                for e, row in zip(idx, v):
                    sp_vals[e].append((num, d, row))

    def elem(name, data, comps):
        s = np.array(field_scale.get(name, [1.0] * len(comps)))
        return Field([NS(elementLabel=5000 + e, instance=inst, sectionPoint=None, data=tuple(data[e] * s))
                      for e in range(len(faces))], comps)

    s_scale = np.array(field_scale.get('S', [1.0] * 3))
    S_field = Field([NS(elementLabel=5000 + e, instance=inst, data=tuple(row * s_scale),
                        sectionPoint=NS(number=num, description=d))
                     for e in range(len(faces)) for num, d, row in sp_vals[e]], ('S11', 'S22', 'S12'))
"""),
("""    last['S'] = elem('S', S, ('S11', 'S22', 'S12'), n_ply * n_sp, desc)
    last['SE'] = elem('SE', e_mean[:, 0:3], ('SE1', 'SE2', 'SE3'))
    last['SK'] = elem('SK', e_mean[:, 3:6], ('SK1', 'SK2', 'SK3'))
    last['SF'] = elem('SF', nm[:, 0:3], ('SF1', 'SF2', 'SF3'))
    last['SM'] = elem('SM', nm[:, 3:6], ('SM1', 'SM2', 'SM3'))
""",
"""    last['S'] = S_field
    last['SE'] = elem('SE', e_mean[:, 0:3], ('SE1', 'SE2', 'SE3'))
    k_abq = e_mean[:, [4, 3, 5]] if sk_order == 'abaqus' else e_mean[:, 3:6]
    last['SK'] = elem('SK', k_abq, ('SK1', 'SK2', 'SK3'))           # SK1 = about local axis 1 = kyy
    last['SF'] = elem('SF', nm[:, 0:3], ('SF1', 'SF2', 'SF3'))
    last['SM'] = elem('SM', nm[:, [4, 3, 5]], ('SM2', 'SM1', 'SM3'))   # Abaqus 2026 order and labels
"""),
]
for a, b in rep:
    assert t.count(a) == 1, a[:70]
    t = t.replace(a, b)
p.write_text(t, encoding='utf-8')
print('patched', p)
