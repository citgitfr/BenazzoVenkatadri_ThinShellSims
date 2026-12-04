# === OpenSeesPy piece: supports, loads and solution (written by the shell-bc-load skill) ===
# 1 fixed nodes, 2 rigid end(s), 1 nodal loads; linear analysis; results .npz
# provides: the solved model and the results file (argument 1, default results/<NAME>.npz)
# needs:    FACETS, FRAMES, MESH (mesh piece), LAMINATE (laminate piece)
NAME = 'it005_L021_Y001_S005_fine'
ANALYSIS = 'linear'
GEOMETRY = {'L': 1000.0, 'section': {'type': 'branched', 'web_stack': 'mirror', 'branches': [{'section': {'type': 'segments', 'segments': [['line', 22.29]], 'start': [0.0, -22.29], 'heading': 90.0}, 'laminate': 'web'}, {'section': {'type': 'segments', 'segments': [['arc', -69.64, 91.82704284176269]], 'start': [0.0, 0.0], 'heading': 90.0}, 'laminate': 'flange', 'flip': True}, {'section': {'type': 'segments', 'segments': [['arc', 69.64, 91.70549811265381]], 'start': [0.0, 0.0], 'heading': 90.0}, 'laminate': 'flange'}]}, 'size': 3.0}
CASE = {'name': 'it005_L021_Y001_S005_fine', 'laminate': {'json': 'C:\\Users\\fbenazzo\\Desktop\\ME295\\BenazzoVenkatadri_ThinShellSims\\Code for Project\\12-02-26 (Orchestrator)\\trac_shape_test_comp50N_k10_tors1deg_hub40\\iterations\\it005\\lam.json'}, 'geometry': {'L': 1000.0, 'section': {'type': 'branched', 'web_stack': 'mirror', 'branches': [{'section': {'type': 'segments', 'segments': [['line', 22.29]], 'start': [0.0, -22.29], 'heading': 90.0}, 'laminate': 'web'}, {'section': {'type': 'segments', 'segments': [['arc', -69.64, 91.82704284176269]], 'start': [0.0, 0.0], 'heading': 90.0}, 'laminate': 'flange', 'flip': True}, {'section': {'type': 'segments', 'segments': [['arc', 69.64, 91.70549811265381]], 'start': [0.0, 0.0], 'heading': 90.0}, 'laminate': 'flange'}]}, 'size': 3.0}, 'element': {'type': 'ASDShellQ4', 'corotational': False}, 'supports': [{'rigid_end': 'x0', 'dofs': [1, 1, 1, 1, 1, 1]}, {'rigid_end': 'xL'}], 'loads': [{'node': {'rigid': 'xL'}, 'force': [0.0, 0.0, -50.0]}], 'analysis': {'type': 'linear'}, 'report_node': {'rigid': 'xL'}}
RIGID = {'x0': 23381, 'xL': 23382}
HISTORY_COLUMNS = ['load_factor']
REPORT_NODE = 23382
if MESH['geometry'] != GEOMETRY or MESH['n_nodes'] != 23380:
    raise ValueError('the mesh piece was written for another geometry than this supports/loads piece')

# --- rigid end master node at the edge centroid ---
ops.node(23381, 0.0, 0.02007708907353386, 34.46137520015109)

# --- rigid end fixture: master node tied to every edge node ---
for r in [
    (1,),
    (335,),
    (669,),
    (1003,),
    (1337,),
    (1671,),
    (2005,),
    (2339,),
    (2673,),
    (3007,),
    (3341,),
    (3675,),
    (4009,),
    (4343,),
    (4677,),
    (5011,),
    (5345,),
    (5679,),
    (6013,),
    (6347,),
    (6681,),
    (7015,),
    (7349,),
    (7683,),
    (8017,),
    (8351,),
    (8685,),
    (9019,),
    (9353,),
    (9687,),
    (10021,),
    (10355,),
    (10689,),
    (11023,),
    (11357,),
    (11691,),
    (12025,),
    (12359,),
    (12693,),
    (13027,),
    (13361,),
    (13695,),
    (14029,),
    (14363,),
    (14697,),
    (15031,),
    (15365,),
    (15699,),
    (16033,),
    (16367,),
    (16701,),
    (17035,),
    (17369,),
    (17703,),
    (18037,),
    (18371,),
    (18705,),
    (19039,),
    (19373,),
    (19707,),
    (20041,),
    (20375,),
    (20709,),
    (21043,),
    (21377,),
    (21711,),
    (22045,),
    (22379,),
    (22713,),
    (23047,),
]:
    ops.rigidLink('beam', 23381, *r)

# --- supports: ux uy uz rx ry rz, 1 = fixed ---
ops.fix(23381, 1, 1, 1, 1, 1, 1)

# --- rigid end master node at the edge centroid ---
ops.node(23382, 999.9999999999998, 0.02007708907353386, 34.46137520015109)

# --- rigid end fixture: master node tied to every edge node ---
for r in [
    (334,),
    (668,),
    (1002,),
    (1336,),
    (1670,),
    (2004,),
    (2338,),
    (2672,),
    (3006,),
    (3340,),
    (3674,),
    (4008,),
    (4342,),
    (4676,),
    (5010,),
    (5344,),
    (5678,),
    (6012,),
    (6346,),
    (6680,),
    (7014,),
    (7348,),
    (7682,),
    (8016,),
    (8350,),
    (8684,),
    (9018,),
    (9352,),
    (9686,),
    (10020,),
    (10354,),
    (10688,),
    (11022,),
    (11356,),
    (11690,),
    (12024,),
    (12358,),
    (12692,),
    (13026,),
    (13360,),
    (13694,),
    (14028,),
    (14362,),
    (14696,),
    (15030,),
    (15364,),
    (15698,),
    (16032,),
    (16366,),
    (16700,),
    (17034,),
    (17368,),
    (17702,),
    (18036,),
    (18370,),
    (18704,),
    (19038,),
    (19372,),
    (19706,),
    (20040,),
    (20374,),
    (20708,),
    (21042,),
    (21376,),
    (21710,),
    (22044,),
    (22378,),
    (22712,),
    (23046,),
    (23380,),
]:
    ops.rigidLink('beam', 23382, *r)

# --- load pattern ---
ops.timeSeries('Linear', 1)
ops.pattern('Plain', 1, 1)

# --- nodal loads (consistent shares), reference level = load factor 1 ---
ops.load(23382, 0.0, 0.0, -50.0, 0.0, 0.0, 0.0)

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
