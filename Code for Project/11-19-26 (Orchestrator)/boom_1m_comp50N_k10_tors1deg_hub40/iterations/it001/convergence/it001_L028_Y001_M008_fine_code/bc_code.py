# === OpenSeesPy piece: supports, loads and solution (written by the shell-bc-load skill) ===
# 1 fixed nodes, 2 rigid end(s), 1 nodal loads; linear analysis; results .npz
# provides: the solved model and the results file (argument 1, default results/<NAME>.npz)
# needs:    FACETS, FRAMES, MESH (mesh piece), LAMINATE (laminate piece)
NAME = 'it001_L028_Y001_M008_fine'
ANALYSIS = 'linear'
GEOMETRY = {'L': 1000.0, 'section': {'type': 'boom', 'id': 'M008'}, 'size': 1.32, 'boom': 'M008'}
CASE = {'name': 'it001_L028_Y001_M008_fine', 'laminate': {'json': 'C:\\Users\\fbenazzo\\Desktop\\ME295\\BenazzoVenkatadri_ThinShellSims\\Code for Project\\11-19-26 (Orchestrator)\\boom_1m_comp50N_k10_tors1deg_hub40\\iterations\\it001\\lam.json'}, 'geometry': {'L': 1000.0, 'section': {'type': 'boom', 'id': 'M008'}, 'size': 1.32, 'boom': 'M008'}, 'element': {'type': 'ASDShellQ4', 'corotational': False}, 'supports': [{'rigid_end': 'x0', 'dofs': [1, 1, 1, 1, 1, 1]}, {'rigid_end': 'xL'}], 'loads': [{'node': {'rigid': 'xL'}, 'force': [0.0, 0.0, -50.0]}], 'analysis': {'type': 'linear'}, 'report_node': {'rigid': 'xL'}}
RIGID = {'x0': 142693, 'xL': 142694}
HISTORY_COLUMNS = ['load_factor']
REPORT_NODE = 142694
if MESH['geometry'] != GEOMETRY or MESH['n_nodes'] != 142692:
    raise ValueError('the mesh piece was written for another geometry than this supports/loads piece')

# --- rigid end master node at the edge centroid ---
ops.node(142693, 0.0, -1.9984014443252818e-15, -5.421010862427522e-19)

# --- rigid end fixture: master node tied to every edge node ---
for r in [
    (1,),
    (760,),
    (1519,),
    (2278,),
    (3037,),
    (3796,),
    (4555,),
    (5314,),
    (6073,),
    (6832,),
    (7591,),
    (8350,),
    (9109,),
    (9868,),
    (10627,),
    (11386,),
    (12145,),
    (12904,),
    (13663,),
    (14422,),
    (15181,),
    (15940,),
    (16699,),
    (17458,),
    (18217,),
    (18976,),
    (19735,),
    (20494,),
    (21253,),
    (22012,),
    (22771,),
    (23530,),
    (24289,),
    (25048,),
    (25807,),
    (26566,),
    (27325,),
    (28084,),
    (28843,),
    (29602,),
    (30361,),
    (31120,),
    (31879,),
    (32638,),
    (33397,),
    (34156,),
    (34915,),
    (35674,),
    (36433,),
    (37192,),
    (37951,),
    (38710,),
    (39469,),
    (40228,),
    (40987,),
    (41746,),
    (42505,),
    (43264,),
    (44023,),
    (44782,),
    (45541,),
    (46300,),
    (47059,),
    (47818,),
    (48577,),
    (49336,),
    (50095,),
    (50854,),
    (51613,),
    (52372,),
    (53131,),
    (53890,),
    (54649,),
    (55408,),
    (56167,),
    (56926,),
    (57685,),
    (58444,),
    (59203,),
    (59962,),
    (60721,),
    (61480,),
    (62239,),
    (62998,),
    (63757,),
    (64516,),
    (65275,),
    (66034,),
    (66793,),
    (67552,),
    (68311,),
    (69070,),
    (69829,),
    (70588,),
    (71347,),
    (72106,),
    (72865,),
    (73624,),
    (74383,),
    (75142,),
    (75901,),
    (76660,),
    (77419,),
    (78178,),
    (78937,),
    (79696,),
    (80455,),
    (81214,),
    (81973,),
    (82732,),
    (83491,),
    (84250,),
    (85009,),
    (85768,),
    (86527,),
    (87286,),
    (88045,),
    (88804,),
    (89563,),
    (90322,),
    (91081,),
    (91840,),
    (92599,),
    (93358,),
    (94117,),
    (94876,),
    (95635,),
    (96394,),
    (97153,),
    (97912,),
    (98671,),
    (99430,),
    (100189,),
    (100948,),
    (101707,),
    (102466,),
    (103225,),
    (103984,),
    (104743,),
    (105502,),
    (106261,),
    (107020,),
    (107779,),
    (108538,),
    (109297,),
    (110056,),
    (110815,),
    (111574,),
    (112333,),
    (113092,),
    (113851,),
    (114610,),
    (115369,),
    (116128,),
    (116887,),
    (117646,),
    (118405,),
    (119164,),
    (119923,),
    (120682,),
    (121441,),
    (122200,),
    (122959,),
    (123718,),
    (124477,),
    (125236,),
    (125995,),
    (126754,),
    (127513,),
    (128272,),
    (129031,),
    (129790,),
    (130549,),
    (131308,),
    (132067,),
    (132826,),
    (133585,),
    (134344,),
    (135103,),
    (135862,),
    (136621,),
    (137380,),
    (138139,),
    (138898,),
    (139657,),
    (140416,),
    (141175,),
    (141934,),
]:
    ops.rigidLink('beam', 142693, *r)

# --- supports: ux uy uz rx ry rz, 1 = fixed ---
ops.fix(142693, 1, 1, 1, 1, 1, 1)

# --- rigid end master node at the edge centroid ---
ops.node(142694, 1000.0000000000013, -1.9984014443252818e-15, -5.421010862427522e-19)

# --- rigid end fixture: master node tied to every edge node ---
for r in [
    (759,),
    (1518,),
    (2277,),
    (3036,),
    (3795,),
    (4554,),
    (5313,),
    (6072,),
    (6831,),
    (7590,),
    (8349,),
    (9108,),
    (9867,),
    (10626,),
    (11385,),
    (12144,),
    (12903,),
    (13662,),
    (14421,),
    (15180,),
    (15939,),
    (16698,),
    (17457,),
    (18216,),
    (18975,),
    (19734,),
    (20493,),
    (21252,),
    (22011,),
    (22770,),
    (23529,),
    (24288,),
    (25047,),
    (25806,),
    (26565,),
    (27324,),
    (28083,),
    (28842,),
    (29601,),
    (30360,),
    (31119,),
    (31878,),
    (32637,),
    (33396,),
    (34155,),
    (34914,),
    (35673,),
    (36432,),
    (37191,),
    (37950,),
    (38709,),
    (39468,),
    (40227,),
    (40986,),
    (41745,),
    (42504,),
    (43263,),
    (44022,),
    (44781,),
    (45540,),
    (46299,),
    (47058,),
    (47817,),
    (48576,),
    (49335,),
    (50094,),
    (50853,),
    (51612,),
    (52371,),
    (53130,),
    (53889,),
    (54648,),
    (55407,),
    (56166,),
    (56925,),
    (57684,),
    (58443,),
    (59202,),
    (59961,),
    (60720,),
    (61479,),
    (62238,),
    (62997,),
    (63756,),
    (64515,),
    (65274,),
    (66033,),
    (66792,),
    (67551,),
    (68310,),
    (69069,),
    (69828,),
    (70587,),
    (71346,),
    (72105,),
    (72864,),
    (73623,),
    (74382,),
    (75141,),
    (75900,),
    (76659,),
    (77418,),
    (78177,),
    (78936,),
    (79695,),
    (80454,),
    (81213,),
    (81972,),
    (82731,),
    (83490,),
    (84249,),
    (85008,),
    (85767,),
    (86526,),
    (87285,),
    (88044,),
    (88803,),
    (89562,),
    (90321,),
    (91080,),
    (91839,),
    (92598,),
    (93357,),
    (94116,),
    (94875,),
    (95634,),
    (96393,),
    (97152,),
    (97911,),
    (98670,),
    (99429,),
    (100188,),
    (100947,),
    (101706,),
    (102465,),
    (103224,),
    (103983,),
    (104742,),
    (105501,),
    (106260,),
    (107019,),
    (107778,),
    (108537,),
    (109296,),
    (110055,),
    (110814,),
    (111573,),
    (112332,),
    (113091,),
    (113850,),
    (114609,),
    (115368,),
    (116127,),
    (116886,),
    (117645,),
    (118404,),
    (119163,),
    (119922,),
    (120681,),
    (121440,),
    (122199,),
    (122958,),
    (123717,),
    (124476,),
    (125235,),
    (125994,),
    (126753,),
    (127512,),
    (128271,),
    (129030,),
    (129789,),
    (130548,),
    (131307,),
    (132066,),
    (132825,),
    (133584,),
    (134343,),
    (135102,),
    (135861,),
    (136620,),
    (137379,),
    (138138,),
    (138897,),
    (139656,),
    (140415,),
    (141174,),
    (141933,),
    (142692,),
]:
    ops.rigidLink('beam', 142694, *r)

# --- load pattern ---
ops.timeSeries('Linear', 1)
ops.pattern('Plain', 1, 1)

# --- nodal loads (consistent shares), reference level = load factor 1 ---
ops.load(142694, 0.0, 0.0, -50.0, 0.0, 0.0, 0.0)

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
