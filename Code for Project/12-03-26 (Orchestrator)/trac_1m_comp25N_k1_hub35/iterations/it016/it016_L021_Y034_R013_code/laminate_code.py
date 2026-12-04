# === OpenSeesPy piece: laminate (written by the laminate-properties skill) ===
# [0/0/60/0/0] h = 0.175 mm, L021 M40JB / NTPT ThinPreg TP80EP epoxy (thin ply)
# 2 section(s): one coincident ASDShellQ4 per facet and distinct ply angle
# provides: SECTIONS [(section tag, ply angle from the facet x axis)], LAMINATE (JSON, results file)
# needs:    a model with 6 DOFs per node: ops.model('basic', '-ndm', 3, '-ndf', 6)
LAMINATE = '{"kind": "laminate", "name": "", "n_sub": 3, "merge": true, "G_out": null, "materials": [{"E1": 222000.0, "E2": 7010.0, "E3": 7010.0, "nu12": 0.314, "nu13": 0.314, "nu23": 0.45, "G12": 4660.0, "G13": 4660.0, "G23": 2417.241379310345, "rho": 0.0, "nu23_assumed": false, "nu21": 0.009915045045045045, "nu31": 0.009915045045045045, "nu32": 0.45, "Xt": 2250.0, "Xc": 1052.0, "Yt": 23.0, "Yc": 117.69999999999999, "S": 88.25999999999999, "t_ply": 0.034999999999999996, "name": "L021 M40JB / NTPT ThinPreg TP80EP epoxy (thin ply)"}], "plies": [{"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 60.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}, {"theta": 0.0, "t": 0.034999999999999996, "mat": 0}]}'

# --- ply materials: ElasticOrthotropic -> PlaneStress -> PlateFromPlaneStress ---
ops.nDMaterial('ElasticIsotropic', 1, 0.0, 0.0)
ops.nDMaterial('ElasticOrthotropic', 2, 222000.0, 7010.0, 7010.0, 0.314, 0.45, 0.009915045045045045, 4660.0, 2417.241379310345, 4660.0, 0.0)
ops.nDMaterial('PlaneStress', 3, 2)
ops.nDMaterial('PlateFromPlaneStress', 4, 3, 4660.0)

# --- shell sections, layers bottom (-z) to top (+z): material, thickness ---
ops.section('LayeredShell', 1, 15, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 1, 0.011666666666666665, 1, 0.011666666666666665, 1, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665)
ops.section('LayeredShell', 2, 15, 1, 0.011666666666666665, 1, 0.011666666666666665, 1, 0.011666666666666665, 1, 0.011666666666666665, 1, 0.011666666666666665, 1, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 4, 0.011666666666666665, 1, 0.011666666666666665, 1, 0.011666666666666665, 1, 0.011666666666666665, 1, 0.011666666666666665, 1, 0.011666666666666665, 1, 0.011666666666666665)

SECTIONS = [(1, 0.0), (2, 60.0)]
