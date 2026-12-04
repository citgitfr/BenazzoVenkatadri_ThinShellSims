# === OpenSeesPy piece: laminate (written by the laminate-properties skill) ===
# [0/0/0/0] h = 0.14 mm, L012 T800S / Toray 2511 epoxy (P211AS-200)
# 1 section(s): one coincident ASDShellQ4 per facet and distinct ply angle
# provides: SECTIONS [(section tag, ply angle from the facet x axis)], LAMINATE (JSON, results file)
# needs:    a model with 6 DOFs per node: ops.model('basic', '-ndm', 3, '-ndf', 6)
LAMINATE = '{"kind": "laminate", "name": "", "n_sub": 4, "merge": true, "G_out": null, "materials": [{"E1": 145000.0, "E2": 9000.0, "E3": 9000.0, "nu12": 0.317, "nu13": 0.317, "nu23": 0.45, "G12": 3790.0, "G13": 3790.0, "G23": 3103.448275862069, "rho": 0.0, "nu23_assumed": false, "nu21": 0.019675862068965516, "nu31": 0.019675862068965516, "nu32": 0.45, "Xt": 2792.0, "Xc": 1241.0, "Yt": 51.0, "Yc": 221.0, "S": 90.3, "t_ply": 0.034999999999999996, "name": "L012 T800S / Toray 2511 epoxy (P211AS-200)"}], "plies": [{"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}]}'

# --- ply materials: ElasticOrthotropic -> PlaneStress -> PlateFromPlaneStress ---
ops.nDMaterial('ElasticIsotropic', 1, 0.0, 0.0)
ops.nDMaterial('ElasticOrthotropic', 2, 145000.0, 9000.0, 9000.0, 0.317, 0.45, 0.019675862068965516, 3790.0, 3103.448275862069, 3790.0, 0.0)
ops.nDMaterial('PlaneStress', 3, 2)
ops.nDMaterial('PlateFromPlaneStress', 4, 3, 3790.0)

# --- shell sections, layers bottom (-z) to top (+z): material, thickness ---
ops.section('LayeredShell', 1, 16, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999)

SECTIONS = [(1, 0.0)]
