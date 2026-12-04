# === OpenSeesPy piece: laminate (written by the laminate-properties skill) ===
# [0/0/0/0] h = 0.14 mm, L005 T40-800 / Solvay CYCOM 5215 epoxy (NCAMP)
# 1 section(s): one coincident ASDShellQ4 per facet and distinct ply angle
# provides: SECTIONS [(section tag, ply angle from the facet x axis)], LAMINATE (JSON, results file)
# needs:    a model with 6 DOFs per node: ops.model('basic', '-ndm', 3, '-ndf', 6)
LAMINATE = '{"kind": "laminate", "name": "", "n_sub": 4, "merge": true, "G_out": null, "materials": [{"E1": 148800.0, "E2": 7790.0, "E3": 7790.0, "nu12": 0.366, "nu13": 0.366, "nu23": 0.45, "G12": 3740.0, "G13": 3740.0, "G23": 2686.206896551724, "rho": 0.0, "nu23_assumed": false, "nu21": 0.019160887096774194, "nu31": 0.019160887096774194, "nu32": 0.45, "Xt": 2560.0, "Xc": 1405.0, "Yt": 42.0, "Yc": 204.6, "S": 71.2, "t_ply": 0.034999999999999996, "name": "L005 T40-800 / Solvay CYCOM 5215 epoxy (NCAMP)"}], "plies": [{"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}]}'

# --- ply materials: ElasticOrthotropic -> PlaneStress -> PlateFromPlaneStress ---
ops.nDMaterial('ElasticIsotropic', 1, 0.0, 0.0)
ops.nDMaterial('ElasticOrthotropic', 2, 148800.0, 7790.0, 7790.0, 0.366, 0.45, 0.019160887096774194, 3740.0, 2686.206896551724, 3740.0, 0.0)
ops.nDMaterial('PlaneStress', 3, 2)
ops.nDMaterial('PlateFromPlaneStress', 4, 3, 3740.0)

# --- shell sections, layers bottom (-z) to top (+z): material, thickness ---
ops.section('LayeredShell', 1, 16, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999)

SECTIONS = [(1, 0.0)]
