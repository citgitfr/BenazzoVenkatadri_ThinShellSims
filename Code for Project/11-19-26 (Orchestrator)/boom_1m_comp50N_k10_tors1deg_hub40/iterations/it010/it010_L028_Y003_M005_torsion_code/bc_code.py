# === OpenSeesPy piece: supports, loads and solution (written by the shell-bc-load skill) ===
# 1 fixed nodes, 2 rigid end(s), 1 nodal loads; linear analysis; results .npz
# provides: the solved model and the results file (argument 1, default results/<NAME>.npz)
# needs:    FACETS, FRAMES, MESH (mesh piece), LAMINATE (laminate piece)
NAME = 'it010_L028_Y003_M005_torsion'
ANALYSIS = 'linear'
GEOMETRY = {'L': 1000.0, 'section': {'type': 'boom', 'id': 'M005'}, 'size': 2.6, 'boom': 'M005'}
CASE = {'name': 'it010_L028_Y003_M005_torsion', 'laminate': {'json': 'C:\\Users\\fbenazzo\\Desktop\\ME295\\BenazzoVenkatadri_ThinShellSims\\Code for Project\\11-19-26 (Orchestrator)\\boom_1m_comp50N_k10_tors1deg_hub40\\iterations\\it010\\lam.json'}, 'geometry': {'L': 1000.0, 'section': {'type': 'boom', 'id': 'M005'}, 'size': 2.6, 'boom': 'M005'}, 'element': {'type': 'ASDShellQ4', 'corotational': False}, 'supports': [{'rigid_end': 'x0', 'dofs': [1, 1, 1, 1, 1, 1]}, {'rigid_end': 'xL'}], 'loads': [{'node': {'rigid': 'xL'}, 'force': [0.0, 0.0, 0.0], 'moment': [1.0, 0.0, 0.0]}], 'analysis': {'type': 'linear'}, 'report_node': {'rigid': 'xL'}}
RIGID = {'x0': 50953, 'xL': 50954}
HISTORY_COLUMNS = ['load_factor']
REPORT_NODE = 50954
if MESH['geometry'] != GEOMETRY or MESH['n_nodes'] != 50952:
    raise ValueError('the mesh piece was written for another geometry than this supports/loads piece')

# --- rigid end master node at the edge centroid ---
ops.node(50953, 0.0, 5.995204332975845e-15, 1.3660947373317356e-16)

# --- rigid end fixture: master node tied to every edge node ---
for r in [
    (1,),
    (387,),
    (773,),
    (1159,),
    (1545,),
    (1931,),
    (2317,),
    (2703,),
    (3089,),
    (3475,),
    (3861,),
    (4247,),
    (4633,),
    (5019,),
    (5405,),
    (5791,),
    (6177,),
    (6563,),
    (6949,),
    (7335,),
    (7721,),
    (8107,),
    (8493,),
    (8879,),
    (9265,),
    (9651,),
    (10037,),
    (10423,),
    (10809,),
    (11195,),
    (11581,),
    (11967,),
    (12353,),
    (12739,),
    (13125,),
    (13511,),
    (13897,),
    (14283,),
    (14669,),
    (15055,),
    (15441,),
    (15827,),
    (16213,),
    (16599,),
    (16985,),
    (17371,),
    (17757,),
    (18143,),
    (18529,),
    (18915,),
    (19301,),
    (19687,),
    (20073,),
    (20459,),
    (20845,),
    (21231,),
    (21617,),
    (22003,),
    (22389,),
    (22775,),
    (23161,),
    (23547,),
    (23933,),
    (24319,),
    (24705,),
    (25091,),
    (25477,),
    (25863,),
    (26249,),
    (26635,),
    (27021,),
    (27407,),
    (27793,),
    (28179,),
    (28565,),
    (28951,),
    (29337,),
    (29723,),
    (30109,),
    (30495,),
    (30881,),
    (31267,),
    (31653,),
    (32039,),
    (32425,),
    (32811,),
    (33197,),
    (33583,),
    (33969,),
    (34355,),
    (34741,),
    (35127,),
    (35513,),
    (35899,),
    (36285,),
    (36671,),
    (37057,),
    (37443,),
    (37829,),
    (38215,),
    (38601,),
    (38987,),
    (39373,),
    (39759,),
    (40145,),
    (40531,),
    (40917,),
    (41303,),
    (41689,),
    (42075,),
    (42461,),
    (42847,),
    (43233,),
    (43619,),
    (44005,),
    (44391,),
    (44777,),
    (45163,),
    (45549,),
    (45935,),
    (46321,),
    (46707,),
    (47093,),
    (47479,),
    (47865,),
    (48251,),
    (48637,),
    (49023,),
    (49409,),
    (49795,),
    (50181,),
    (50567,),
]:
    ops.rigidLink('beam', 50953, *r)

# --- supports: ux uy uz rx ry rz, 1 = fixed ---
ops.fix(50953, 1, 1, 1, 1, 1, 1)

# --- rigid end master node at the edge centroid ---
ops.node(50954, 999.999999999999, 5.995204332975845e-15, 1.3660947373317356e-16)

# --- rigid end fixture: master node tied to every edge node ---
for r in [
    (386,),
    (772,),
    (1158,),
    (1544,),
    (1930,),
    (2316,),
    (2702,),
    (3088,),
    (3474,),
    (3860,),
    (4246,),
    (4632,),
    (5018,),
    (5404,),
    (5790,),
    (6176,),
    (6562,),
    (6948,),
    (7334,),
    (7720,),
    (8106,),
    (8492,),
    (8878,),
    (9264,),
    (9650,),
    (10036,),
    (10422,),
    (10808,),
    (11194,),
    (11580,),
    (11966,),
    (12352,),
    (12738,),
    (13124,),
    (13510,),
    (13896,),
    (14282,),
    (14668,),
    (15054,),
    (15440,),
    (15826,),
    (16212,),
    (16598,),
    (16984,),
    (17370,),
    (17756,),
    (18142,),
    (18528,),
    (18914,),
    (19300,),
    (19686,),
    (20072,),
    (20458,),
    (20844,),
    (21230,),
    (21616,),
    (22002,),
    (22388,),
    (22774,),
    (23160,),
    (23546,),
    (23932,),
    (24318,),
    (24704,),
    (25090,),
    (25476,),
    (25862,),
    (26248,),
    (26634,),
    (27020,),
    (27406,),
    (27792,),
    (28178,),
    (28564,),
    (28950,),
    (29336,),
    (29722,),
    (30108,),
    (30494,),
    (30880,),
    (31266,),
    (31652,),
    (32038,),
    (32424,),
    (32810,),
    (33196,),
    (33582,),
    (33968,),
    (34354,),
    (34740,),
    (35126,),
    (35512,),
    (35898,),
    (36284,),
    (36670,),
    (37056,),
    (37442,),
    (37828,),
    (38214,),
    (38600,),
    (38986,),
    (39372,),
    (39758,),
    (40144,),
    (40530,),
    (40916,),
    (41302,),
    (41688,),
    (42074,),
    (42460,),
    (42846,),
    (43232,),
    (43618,),
    (44004,),
    (44390,),
    (44776,),
    (45162,),
    (45548,),
    (45934,),
    (46320,),
    (46706,),
    (47092,),
    (47478,),
    (47864,),
    (48250,),
    (48636,),
    (49022,),
    (49408,),
    (49794,),
    (50180,),
    (50566,),
    (50952,),
]:
    ops.rigidLink('beam', 50954, *r)

# --- load pattern ---
ops.timeSeries('Linear', 1)
ops.pattern('Plain', 1, 1)

# --- nodal loads (consistent shares), reference level = load factor 1 ---
ops.load(50954, 0.0, 0.0, 0.0, 1.0, 0.0, 0.0)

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
