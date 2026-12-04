# === OpenSeesPy piece: laminate (written by the laminate-properties skill) ===
# [0/0/0/0] h = 0.14 mm, L014 T300 / BSL914C epoxy (WWFE-I)
# 1 section(s): one coincident ASDShellQ4 per facet and distinct ply angle
# provides: SECTIONS [(section tag, ply angle from the facet x axis)], LAMINATE (JSON, results file)
# needs:    a model with 6 DOFs per node: ops.model('basic', '-ndm', 3, '-ndf', 6)
LAMINATE = '{"kind": "laminate", "name": "", "n_sub": 4, "merge": true, "G_out": null, "materials": [{"E1": 138000.0, "E2": 11000.0, "E3": 11000.0, "nu12": 0.28, "nu13": 0.28, "nu23": 0.4, "G12": 5500.0, "G13": 5500.0, "G23": 3928.571428571429, "rho": 0.0, "nu23_assumed": false, "nu21": 0.022318840579710147, "nu31": 0.022318840579710147, "nu32": 0.4, "Xt": 1500.0, "Xc": 900.0, "Yt": 27.0, "Yc": 200.0, "S": 80.0, "t_ply": 0.034999999999999996, "name": "L014 T300 / BSL914C epoxy (WWFE-I)"}], "plies": [{"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}]}'

# --- ply materials: ElasticOrthotropic -> PlaneStress -> PlateFromPlaneStress ---
ops.nDMaterial('ElasticIsotropic', 1, 0.0, 0.0)
ops.nDMaterial('ElasticOrthotropic', 2, 138000.0, 11000.0, 11000.0, 0.28, 0.4, 0.022318840579710147, 5500.0, 3928.571428571429, 5500.0, 0.0)
ops.nDMaterial('PlaneStress', 3, 2)
ops.nDMaterial('PlateFromPlaneStress', 4, 3, 5500.0)

# --- shell sections, layers bottom (-z) to top (+z): material, thickness ---
ops.section('LayeredShell', 1, 16, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999, 4, 0.008749999999999999)

SECTIONS = [(1, 0.0)]
