# === OpenSeesPy piece: laminate (written by the laminate-properties skill) ===
# [0/0/0/0] h = 0.14 mm, L023 T800 / NTPT ThinPreg 120EPHTg-402 epoxy (thin ply)
# 1 section(s): one coincident ASDShellQ4 per facet and distinct ply angle
# provides: SECTIONS [(section tag, ply angle from the facet x axis)], LAMINATE (JSON, results file)
# needs:    a model with 6 DOFs per node: ops.model('basic', '-ndm', 3, '-ndf', 6)
LAMINATE = '{"kind": "laminate", "name": "", "n_sub": 4, "merge": true, "G_out": null, "materials": [{"E1": 127900.0, "E2": 6490.0, "E3": 6490.0, "nu12": 0.354, "nu13": 0.354, "nu23": 0.45, "G12": 7620.0, "G13": 7620.0, "G23": 2237.9310344827586, "rho": 0.0, "nu23_assumed": false, "nu21": 0.017962939796716183, "nu31": 0.017962939796716183, "nu32": 0.45, "Xt": 2598.0, "Xc": 1537.0, "Yt": 60.8, "Yc": 216.0, "S": 68.89999999999999, "t_ply": 0.034999999999999996, "name": "L023 T800 / NTPT ThinPreg 120EPHTg-402 epoxy (thin ply)"}], "plies": [{"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}]}'

# --- ply materials: ElasticOrthotropic -> PlaneStress -> PlateFromPlaneStress ---
ops.nDMaterial('ElasticIsotropic', 1, 0.0, 0.0)
ops.nDMaterial('ElasticOrthotropic', 2, 127900.0, 6490.0, 6490.0, 0.354, 0.45, 0.017962939796716183, 7620.0, 2237.9310344827586, 7620.0, 0.0)
ops.nDMaterial('PlaneStress', 3, 2)
ops.nDMaterial('PlateFromPlaneStress', 4, 3, 7620.0)

# --- shell sections, layers bottom (-z) to top (+z): material, thickness ---
ops.section('LayeredShell', 1, 16, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999)

SECTIONS = [(1, 0.0)]
