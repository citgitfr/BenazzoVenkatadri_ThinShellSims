# tape_spring_0_90s: OpenSeesPy vs Abaqus results

**WARNING: the Abaqus file comes from the stand-in ODB (odb_mock.py), not from an Abaqus run: this is a test of the tools, not a verification.**

- OpenSees results: `_test_out\cases\tape_spring_0_90s.npz`
- Abaqus results: `_test_out\tape_spring_0_90s\curvature_kxy_x_2\job_odb.npz` (ODB `job.odb`, step Load, Abaqus mock, 5 frames)
- 651 OpenSees shell nodes, 651 Abaqus nodes; 600 OpenSees facets, 600 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [2, 0, 1]; node pairing max distance 0 mm, element centroids 0 mm (element size 5 mm): **same mesh**
- section points: 12 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (120, -42.07, 22.98) | +0.06148 | +0.06148 | +0.06148 | +0.00% | 0.00% | 1.0000 | PASS |
| displacement | uy | node at (120, -42.07, 22.98) | -0.10018 | -0.10018 | -0.10018 | +0.00% | 0.00% | 1.0000 | PASS |
| displacement | uz | node at (150, -42.07, 22.98) | -0.65515 | -0.65515 | -0.65515 | +0.00% | 0.00% | 1.0000 | PASS |
| rotation | rx | node at (120, -35.87, 15.16) | +0.004724 | +0.004724 | +0.004724 | +0.00% | 0.00% | 1.0000 | PASS |
| rotation | ry | node at (85, -42.07, 22.98) | +0.0066301 | +0.0066301 | +0.0066301 | +0.00% | 0.00% | 1.0000 | PASS |
| rotation | rz | node at (5, -39.17, 18.92) | +0.0022425 | +0.0022425 | +0.0022425 | +0.00% | 0.00% | 1.0000 | PASS |
| displacement | |u| | node at (150, -42.07, 22.98) | +0.66105 | +0.66105 | +0.66105 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | ux | reference point (0 from the OpenSees node) | +2.4579e-07 | +2.4579e-07 | +2.4579e-07 |  | 0.00% | 1.0000 | PASS (~0) |
| rigid end xL | uy | reference point (0 from the OpenSees node) | -0.029795 | -0.029795 | -0.029795 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | uz | reference point (0 from the OpenSees node) | -0.55298 | -0.55298 | -0.55298 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | rx | reference point (0 from the OpenSees node) | +0.0024284 | +0.0024284 | +0.0024284 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | ry | reference point (0 from the OpenSees node) | +0.0038265 | +0.0038265 | +0.0038265 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | rz | reference point (0 from the OpenSees node) | +1.3517e-05 | +1.3517e-05 | +1.3517e-05 |  | 0.00% | 1.0000 | PASS (~0) |
| membrane strain | exx (SE1) | element at (2.5, -40.62, 20.95) | +0.00080045 | +0.00080045 | +0.00080045 | +0.00% | 0.00% | 1.0000 | PASS |
| membrane strain | eyy (SE2) | element at (7.5, -40.62, 20.95) | -4.1878e-05 | -4.1878e-05 | -4.1878e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| membrane strain | gxy (SE3) | element at (7.5, -30.22, 10.25) | +0.00080949 | +0.00080949 | +0.00080949 | +0.00% | 0.00% | 1.0000 | PASS |
| curvature | kxx (SK2) | element at (2.5, -7.463, 0.6232) | +0.00059319 | +0.00059319 | +0.00059319 | +0.00% | 0.00% | 1.0000 | PASS |
| curvature | kyy (SK1) | element at (12.5, -37.52, 17.04) | +0.00018997 | +0.00018997 | +0.00018997 | +0.00% | 0.00% | 1.0000 | PASS |
| curvature | kxy (SK3) | element at (12.5, -40.62, 20.95) | +0.00046983 | +0.00093966 | +0.00093966 | +100.00% | 100.00% | 2.0000 | CHECK (factor 2: tensor vs engineering?) |
| ply 1 (0 deg) bottom | s1 (S11) | element at (2.5, -40.62, 20.95) | +66.732 | +66.732 | +66.732 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 1 (0 deg) bottom | s2 (S22) | element at (2.5, -40.62, 20.95) | +1.727 | +1.727 | +1.727 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 1 (0 deg) bottom | t12 (S12) | element at (72.5, -30.22, 10.25) | +2.3616 | +2.3616 | +2.3616 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 1 (0 deg) top | s1 (S11) | element at (2.5, -40.62, 20.95) | +65.709 | +65.709 | +65.709 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 1 (0 deg) top | s2 (S22) | element at (2.5, -40.62, 20.95) | +1.7171 | +1.7171 | +1.7171 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 1 (0 deg) top | t12 (S12) | element at (72.5, -30.22, 10.25) | +2.3424 | +2.3424 | +2.3424 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 2 (90 deg) bottom | s1 (S11) | element at (7.5, -40.62, 20.95) | -2.1173 | -2.1173 | -2.1173 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 2 (90 deg) bottom | s2 (S22) | element at (2.5, -40.62, 20.95) | +5.4203 | +5.4203 | +5.4203 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 2 (90 deg) bottom | t12 (S12) | element at (72.5, -30.22, 10.25) | -2.3424 | -2.3424 | -2.3424 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 2 (90 deg) top | s1 (S11) | element at (7.5, -40.62, 20.95) | -1.6115 | -1.6115 | -1.6115 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 2 (90 deg) top | s2 (S22) | element at (2.5, -40.62, 20.95) | +5.3413 | +5.3413 | +5.3413 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 2 (90 deg) top | t12 (S12) | element at (7.5, -30.22, 10.25) | -2.3718 | -2.3718 | -2.3718 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 3 (90 deg) bottom | s1 (S11) | element at (7.5, -40.62, 20.95) | -1.6115 | -1.6115 | -1.6115 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 3 (90 deg) bottom | s2 (S22) | element at (2.5, -40.62, 20.95) | +5.3413 | +5.3413 | +5.3413 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 3 (90 deg) bottom | t12 (S12) | element at (7.5, -30.22, 10.25) | -2.3718 | -2.3718 | -2.3718 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 3 (90 deg) top | s1 (S11) | element at (22.5, -40.62, 20.95) | -1.2793 | -1.2793 | -1.2793 | -0.00% | 0.00% | 1.0000 | PASS |
| ply 3 (90 deg) top | s2 (S22) | element at (2.5, -40.62, 20.95) | +5.2624 | +5.2624 | +5.2624 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 3 (90 deg) top | t12 (S12) | element at (7.5, -30.22, 10.25) | -2.4039 | -2.4039 | -2.4039 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 4 (0 deg) bottom | s1 (S11) | element at (2.5, -40.62, 20.95) | +63.665 | +63.665 | +63.665 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 4 (0 deg) bottom | s2 (S22) | element at (2.5, -40.62, 20.95) | +1.6974 | +1.6974 | +1.6974 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 4 (0 deg) bottom | t12 (S12) | element at (7.5, -30.22, 10.25) | +2.4039 | +2.4039 | +2.4039 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 4 (0 deg) top | s1 (S11) | element at (2.5, -40.62, 20.95) | +62.642 | +62.642 | +62.642 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 4 (0 deg) top | s2 (S22) | element at (2.5, -40.62, 20.95) | +1.6875 | +1.6875 | +1.6875 | +0.00% | 0.00% | 1.0000 | PASS |
| ply 4 (0 deg) top | t12 (S12) | element at (7.5, -30.22, 10.25) | +2.436 | +2.436 | +2.436 | +0.00% | 0.00% | 1.0000 | PASS |
| section force (N/mm) | N11 (SF1) | element at (2.5, -40.62, 20.95) | +4.902 | +4.902 | +4.902 | +0.00% | 0.00% | 1.0000 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.5, -2.496, 0.1249) | -0.13506 | -0.13506 | -0.13506 | -0.00% | 0.00% | 1.0000 | PASS |
| section force (N/mm) | N12 (SF3) | element at (7.5, -30.22, 10.25) | +0.33205 | +0.33205 | +0.33205 | +0.00% | 0.00% | 1.0000 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (2.5, -7.463, 0.6232) | +0.0097112 | +0.0097112 | +0.0097112 | -0.00% | 0.00% | 1.0000 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (7.5, -37.52, 17.04) | +0.00085005 | +0.00085005 | +0.00085005 | +0.00% | 0.00% | 1.0000 | PASS |
| section moment (N mm/mm) | M12 (SM3) | element at (12.5, -40.62, 20.95) | +0.00031478 | +0.00031478 | +0.00031478 | +0.00% | 0.00% | 1.0000 | PASS |

**48/49 PASS, 1 CHECK.**

Pictures: `tape_spring_0_90s_along_x.png`, `tape_spring_0_90s_deformed.png`, `tape_spring_0_90s_fields.png`, `tape_spring_0_90s_parity.png`
