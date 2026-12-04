# === OpenSeesPy piece: laminate (written by the laminate-properties skill) ===
# [0/0/0/0/0] h = 0.175 mm, L009 T800S / Toray F3900 epoxy
# 1 section(s): one coincident ASDShellQ4 per facet and distinct ply angle
# provides: SECTIONS [(section tag, ply angle from the facet x axis)], LAMINATE (JSON, results file)
# needs:    a model with 6 DOFs per node: ops.model('basic', '-ndm', 3, '-ndf', 6)
LAMINATE = '{"kind": "laminate", "name": "", "n_sub": 3, "merge": true, "G_out": null, "materials": [{"E1": 161700.0, "E2": 7350.0, "E3": 7350.0, "nu12": 0.317, "nu13": 0.317, "nu23": 0.439, "G12": 4000.0, "G13": 4000.0, "G23": 2553.8568450312714, "rho": 0.0, "nu23_assumed": false, "nu21": 0.014409090909090908, "nu31": 0.014409090909090908, "nu32": 0.439, "Xt": 2524.0, "Xc": 693.0, "Yt": 44.8, "Yc": 170.5, "S": 128.7, "t_ply": 0.034999999999999996, "name": "L009 T800S / Toray F3900 epoxy"}], "plies": [{"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}]}'

# --- ply materials: ElasticOrthotropic -> PlaneStress -> PlateFromPlaneStress ---
ops.nDMaterial('ElasticIsotropic', 1, 0.0, 0.0)
ops.nDMaterial('ElasticOrthotropic', 2, 161700.0, 7350.0, 7350.0, 0.317, 0.439, 0.014409090909090908, 4000.0, 2553.8568450312714, 4000.0, 0.0)
ops.nDMaterial('PlaneStress', 3, 2)
ops.nDMaterial('PlateFromPlaneStress', 4, 3, 4000.0)

# --- shell sections, layers bottom (-z) to top (+z): material, thickness ---
ops.section('LayeredShell', 1, 15, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665)

SECTIONS = [(1, 0.0)]
