# === OpenSeesPy piece: supports, loads and solution (written by the shell-bc-load skill) ===
# 1 fixed nodes, 2 rigid end(s), 1 nodal loads; linear analysis; results .npz
# provides: the solved model and the results file (argument 1, default results/<NAME>.npz)
# needs:    FACETS, FRAMES, MESH (mesh piece), LAMINATE (laminate piece)
NAME = 'it024_L028_Y001_S024'
ANALYSIS = 'linear'
GEOMETRY = {'L': 1000.0, 'section': {'type': 'branched', 'web_stack': 'mirror', 'branches': [{'section': {'type': 'segments', 'segments': [['line', 5.59]], 'start': [0.0, -5.59], 'heading': 90.0}, 'laminate': 'web'}, {'section': {'type': 'segments', 'segments': [['arc', -42.48, 32.07365037385349]], 'start': [0.0, 0.0], 'heading': 90.0}, 'laminate': 'flange', 'flip': True}, {'section': {'type': 'segments', 'segments': [['arc', 65.41, 37.81044988672074]], 'start': [0.0, 0.0], 'heading': 90.0}, 'laminate': 'flange'}]}, 'size': 2.8}
CASE = {'name': 'it024_L028_Y001_S024', 'laminate': {'json': 'C:\\Users\\fbenazzo\\Desktop\\ME295\\BenazzoVenkatadri_ThinShellSims\\Code for Project\\12-03-26 (Orchestrator)\\trac_1m_comp25N_k1_hub35\\iterations\\it024\\lam.json'}, 'geometry': {'L': 1000.0, 'section': {'type': 'branched', 'web_stack': 'mirror', 'branches': [{'section': {'type': 'segments', 'segments': [['line', 5.59]], 'start': [0.0, -5.59], 'heading': 90.0}, 'laminate': 'web'}, {'section': {'type': 'segments', 'segments': [['arc', -42.48, 32.07365037385349]], 'start': [0.0, 0.0], 'heading': 90.0}, 'laminate': 'flange', 'flip': True}, {'section': {'type': 'segments', 'segments': [['arc', 65.41, 37.81044988672074]], 'start': [0.0, 0.0], 'heading': 90.0}, 'laminate': 'flange'}]}, 'size': 2.8}, 'element': {'type': 'ASDShellQ4', 'corotational': False}, 'supports': [{'rigid_end': 'x0', 'dofs': [1, 1, 1, 1, 1, 1]}, {'rigid_end': 'xL'}], 'loads': [{'node': {'rigid': 'xL'}, 'force': [0.0, 0.0, -5.0]}], 'analysis': {'type': 'linear'}, 'report_node': {'rigid': 'xL'}}
RIGID = {'x0': 10025, 'xL': 10026}
HISTORY_COLUMNS = ['load_factor']
REPORT_NODE = 10026
if MESH['geometry'] != GEOMETRY or MESH['n_nodes'] != 10024:
    raise ValueError('the mesh piece was written for another geometry than this supports/loads piece')

# --- rigid end master node at the edge centroid ---
ops.node(10025, 0.0, -0.25781266122876206, 15.550913093577668)

# --- rigid end fixture: master node tied to every edge node ---
for r in [
    (1,),
    (359,),
    (717,),
    (1075,),
    (1433,),
    (1791,),
    (2149,),
    (2507,),
    (2865,),
    (3223,),
    (3581,),
    (3939,),
    (4297,),
    (4655,),
    (5013,),
    (5371,),
    (5729,),
    (6087,),
    (6445,),
    (6803,),
    (7161,),
    (7519,),
    (7877,),
    (8235,),
    (8593,),
    (8951,),
    (9309,),
    (9667,),
]:
    ops.rigidLink('beam', 10025, *r)

# --- supports: ux uy uz rx ry rz, 1 = fixed ---
ops.fix(10025, 1, 1, 1, 1, 1, 1)

# --- rigid end master node at the edge centroid ---
ops.node(10026, 1000.0000000000005, -0.25781266122876206, 15.550913093577668)

# --- rigid end fixture: master node tied to every edge node ---
for r in [
    (358,),
    (716,),
    (1074,),
    (1432,),
    (1790,),
    (2148,),
    (2506,),
    (2864,),
    (3222,),
    (3580,),
    (3938,),
    (4296,),
    (4654,),
    (5012,),
    (5370,),
    (5728,),
    (6086,),
    (6444,),
    (6802,),
    (7160,),
    (7518,),
    (7876,),
    (8234,),
    (8592,),
    (8950,),
    (9308,),
    (9666,),
    (10024,),
]:
    ops.rigidLink('beam', 10026, *r)

# --- load pattern ---
ops.timeSeries('Linear', 1)
ops.pattern('Plain', 1, 1)

# --- nodal loads (consistent shares), reference level = load factor 1 ---
ops.load(10026, 0.0, 0.0, -5.0, 0.0, 0.0, 0.0)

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
