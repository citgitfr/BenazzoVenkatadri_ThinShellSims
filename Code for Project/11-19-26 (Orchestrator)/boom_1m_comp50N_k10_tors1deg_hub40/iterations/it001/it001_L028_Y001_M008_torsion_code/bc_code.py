# === OpenSeesPy piece: supports, loads and solution (written by the shell-bc-load skill) ===
# 1 fixed nodes, 2 rigid end(s), 1 nodal loads; linear analysis; results .npz
# provides: the solved model and the results file (argument 1, default results/<NAME>.npz)
# needs:    FACETS, FRAMES, MESH (mesh piece), LAMINATE (laminate piece)
NAME = 'it001_L028_Y001_M008_torsion'
ANALYSIS = 'linear'
GEOMETRY = {'L': 1000.0, 'section': {'type': 'boom', 'id': 'M008'}, 'size': 2.2, 'boom': 'M008'}
CASE = {'name': 'it001_L028_Y001_M008_torsion', 'laminate': {'json': 'C:\\Users\\fbenazzo\\Desktop\\ME295\\BenazzoVenkatadri_ThinShellSims\\Code for Project\\11-19-26 (Orchestrator)\\boom_1m_comp50N_k10_tors1deg_hub40\\iterations\\it001\\lam.json'}, 'geometry': {'L': 1000.0, 'section': {'type': 'boom', 'id': 'M008'}, 'size': 2.2, 'boom': 'M008'}, 'element': {'type': 'ASDShellQ4', 'corotational': False}, 'supports': [{'rigid_end': 'x0', 'dofs': [1, 1, 1, 1, 1, 1]}, {'rigid_end': 'xL'}], 'loads': [{'node': {'rigid': 'xL'}, 'force': [0.0, 0.0, 0.0], 'moment': [1.0, 0.0, 0.0]}], 'analysis': {'type': 'linear'}, 'report_node': {'rigid': 'xL'}}
RIGID = {'x0': 52897, 'xL': 52898}
HISTORY_COLUMNS = ['load_factor']
REPORT_NODE = 52898
if MESH['geometry'] != GEOMETRY or MESH['n_nodes'] != 52896:
    raise ValueError('the mesh piece was written for another geometry than this supports/loads piece')

# --- rigid end master node at the edge centroid ---
ops.node(52897, 0.0, -1.5543122344752188e-15, 1.6479873021779663e-15)

# --- rigid end fixture: master node tied to every edge node ---
for r in [
    (1,),
    (457,),
    (913,),
    (1369,),
    (1825,),
    (2281,),
    (2737,),
    (3193,),
    (3649,),
    (4105,),
    (4561,),
    (5017,),
    (5473,),
    (5929,),
    (6385,),
    (6841,),
    (7297,),
    (7753,),
    (8209,),
    (8665,),
    (9121,),
    (9577,),
    (10033,),
    (10489,),
    (10945,),
    (11401,),
    (11857,),
    (12313,),
    (12769,),
    (13225,),
    (13681,),
    (14137,),
    (14593,),
    (15049,),
    (15505,),
    (15961,),
    (16417,),
    (16873,),
    (17329,),
    (17785,),
    (18241,),
    (18697,),
    (19153,),
    (19609,),
    (20065,),
    (20521,),
    (20977,),
    (21433,),
    (21889,),
    (22345,),
    (22801,),
    (23257,),
    (23713,),
    (24169,),
    (24625,),
    (25081,),
    (25537,),
    (25993,),
    (26449,),
    (26905,),
    (27361,),
    (27817,),
    (28273,),
    (28729,),
    (29185,),
    (29641,),
    (30097,),
    (30553,),
    (31009,),
    (31465,),
    (31921,),
    (32377,),
    (32833,),
    (33289,),
    (33745,),
    (34201,),
    (34657,),
    (35113,),
    (35569,),
    (36025,),
    (36481,),
    (36937,),
    (37393,),
    (37849,),
    (38305,),
    (38761,),
    (39217,),
    (39673,),
    (40129,),
    (40585,),
    (41041,),
    (41497,),
    (41953,),
    (42409,),
    (42865,),
    (43321,),
    (43777,),
    (44233,),
    (44689,),
    (45145,),
    (45601,),
    (46057,),
    (46513,),
    (46969,),
    (47425,),
    (47881,),
    (48337,),
    (48793,),
    (49249,),
    (49705,),
    (50161,),
    (50617,),
    (51073,),
    (51529,),
    (51985,),
    (52441,),
]:
    ops.rigidLink('beam', 52897, *r)

# --- supports: ux uy uz rx ry rz, 1 = fixed ---
ops.fix(52897, 1, 1, 1, 1, 1, 1)

# --- rigid end master node at the edge centroid ---
ops.node(52898, 1000.0000000000011, -1.5543122344752188e-15, 1.6479873021779663e-15)

# --- rigid end fixture: master node tied to every edge node ---
for r in [
    (456,),
    (912,),
    (1368,),
    (1824,),
    (2280,),
    (2736,),
    (3192,),
    (3648,),
    (4104,),
    (4560,),
    (5016,),
    (5472,),
    (5928,),
    (6384,),
    (6840,),
    (7296,),
    (7752,),
    (8208,),
    (8664,),
    (9120,),
    (9576,),
    (10032,),
    (10488,),
    (10944,),
    (11400,),
    (11856,),
    (12312,),
    (12768,),
    (13224,),
    (13680,),
    (14136,),
    (14592,),
    (15048,),
    (15504,),
    (15960,),
    (16416,),
    (16872,),
    (17328,),
    (17784,),
    (18240,),
    (18696,),
    (19152,),
    (19608,),
    (20064,),
    (20520,),
    (20976,),
    (21432,),
    (21888,),
    (22344,),
    (22800,),
    (23256,),
    (23712,),
    (24168,),
    (24624,),
    (25080,),
    (25536,),
    (25992,),
    (26448,),
    (26904,),
    (27360,),
    (27816,),
    (28272,),
    (28728,),
    (29184,),
    (29640,),
    (30096,),
    (30552,),
    (31008,),
    (31464,),
    (31920,),
    (32376,),
    (32832,),
    (33288,),
    (33744,),
    (34200,),
    (34656,),
    (35112,),
    (35568,),
    (36024,),
    (36480,),
    (36936,),
    (37392,),
    (37848,),
    (38304,),
    (38760,),
    (39216,),
    (39672,),
    (40128,),
    (40584,),
    (41040,),
    (41496,),
    (41952,),
    (42408,),
    (42864,),
    (43320,),
    (43776,),
    (44232,),
    (44688,),
    (45144,),
    (45600,),
    (46056,),
    (46512,),
    (46968,),
    (47424,),
    (47880,),
    (48336,),
    (48792,),
    (49248,),
    (49704,),
    (50160,),
    (50616,),
    (51072,),
    (51528,),
    (51984,),
    (52440,),
    (52896,),
]:
    ops.rigidLink('beam', 52898, *r)

# --- load pattern ---
ops.timeSeries('Linear', 1)
ops.pattern('Plain', 1, 1)

# --- nodal loads (consistent shares), reference level = load factor 1 ---
ops.load(52898, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0)

# --- analysis: linear static at load factor 1 (linear_solve) ---
t0 = time.perf_counter()
ops.system('UmfPack')
ops.numberer('RCM')
ops.constraints('Transformation')     # handles the rigid links
ops.integrator('LoadControl', 1.0)
ops.algorithm('Linear')
ops.analysis('Static')
if ops.analyze(1) != 0:
    # UmfPack (32-bit) runs out of memory near 1M DOFs; SuperLU solves those models
    print('UmfPack failed; retrying the linear step with SuperLU', flush=True)
    ops.system('SuperLU')
    ops.analysis('Static')
    if ops.analyze(1) != 0:
        raise RuntimeError('linear analysis failed')
ops.reactions()                       # re-forms element forces (strains read zero otherwise)
history = np.array([[0.0], [1.0]])

print(f"{MESH['summary']}\n{len(ops.getEleTags())} elements, {6 * len(ops.getNodeTags())} DOFs; "
      f"{ANALYSIS} solved in {time.perf_counter() - t0:.1f} s")


# --- results file (collect_results; read by shell-visualize and failure-check) ---
def strain_rotation(theta_deg):
    # [eps_1, eps_2, gam_12] = T [eps_x, eps_y, gam_xy] (laminate-properties)
    c, s = math.cos(math.radians(theta_deg)), math.sin(math.radians(theta_deg))
    return np.array([[c * c, s * s, c * s], [s * s, c * c, -c * s], [-2 * c * s, 2 * c * s, c * c - s * s]])


def facet_strains():
    # (facets, Gauss points, 8) [eps_xx eps_yy gam_xy k_xx k_yy k_xy gam_xz gam_yz] in the
    # facet frame, CLT curvature sign (OpenSees reports -k); first element of each facet
    out = []
    for first, _, th, *_ in FACETS:
        s = np.reshape(ops.eleResponse(first, 'strains'), (-1, 8)).copy()
        s[:, 3:6] *= -1.0
        if th != 0.0:
            T = strain_rotation(-th)           # element (ply) axes -> facet axes
            s[:, 0:3] = s[:, 0:3] @ T.T
            s[:, 3:6] = s[:, 3:6] @ T.T
            c, sn = math.cos(math.radians(th)), math.sin(math.radians(th))
            g1, g2 = s[:, 6].copy(), s[:, 7].copy()
            s[:, 6], s[:, 7] = c * g1 - sn * g2, sn * g1 + c * g2
        out.append(s)
    return np.array(out)


STRIP_KEYS = ('nstrips', 'strip_label', 'strip_s', 'web_stack', 'section_kind', 'boom')   # branched sections
tags = ops.getNodeTags()
index = {t: k for k, t in enumerate(tags)}
fixed = np.zeros(len(tags), dtype=np.int8)
fixed[[index[n] for n in ops.getFixedNodes()]] = 1
meta = dict(title=NAME, summary=MESH['summary'], nx=MESH['nx'], ny=MESH['ny'], L=MESH['L'], b=MESH['b'],
            element=MESH['element'], rigid=RIGID, case=CASE, history_columns=HISTORY_COLUMNS,
            **{k: MESH[k] for k in STRIP_KEYS if k in MESH})
results = dict(points=np.array([ops.nodeCoord(t) for t in tags]), node_tags=np.array(tags),
               disp=np.array([(ops.nodeDisp(t) + [0.0] * 6)[:6] for t in tags]), fixed=fixed,
               faces=np.array([[index[n] for n in f[3:]] for f in FACETS]), frames=FRAMES,
               strains=facet_strains(), history=history, laminate=LAMINATE, meta=json.dumps(meta))
out = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(__file__).resolve().parent / 'results' / f'{NAME}.npz'
out.parent.mkdir(parents=True, exist_ok=True)
np.savez_compressed(out, **results)
print(f'saved {out}')
print(f'report node {REPORT_NODE}: u = {np.round(ops.nodeDisp(REPORT_NODE), 6).tolist()}')
print(f"max |u| = {np.linalg.norm(results['disp'][:, :3], axis=1).max():.6g} mm")
