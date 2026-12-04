# it005_L021_Y001_S005_torsion: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\12-02-26 (Orchestrator)\trac_shape_test_comp50N_k10_tors1deg_hub40\iterations\it005\results\it005_L021_Y001_S005_torsion.npz`
- Abaqus results: `Code for Project\12-02-26 (Orchestrator)\trac_shape_test_comp50N_k10_tors1deg_hub40\iterations\it005\it005_L021_Y001_S005_torsion_S4R_5mm_odb.npz` (ODB `it005_L021_Y001_S005_torsion_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 8241 OpenSees shell nodes, 8241 Abaqus nodes; 8000 OpenSees facets, 8000 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 3.52e-06 mm, element centroids 2.75e-06 mm (element size 5 mm): **same mesh**
- laminates: flange: 7200 facets, [0/0/0]; web: 800 facets, [0/0/0/0/0/0]
- section points: 18 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (500, 52.26, 67.44) | +0.00071138 | +0.00072427 | +0.00072427 | +1.81% | 1.67% | 1.0164 | PASS |
| displacement | uy | node at (1000, 0, -22.29) | +0.088302 | +0.089488 | +0.089488 | +1.34% | 1.44% | 1.0143 | PASS |
| displacement | uz | node at (980, 52.26, 67.44) | +0.091672 | +0.092942 | +0.092942 | +1.39% | 1.40% | 1.0140 | PASS |
| rotation | rx | node at (955, 42.6, 64.18) | +0.0017691 | +0.0017925 | +0.0017932 | +1.32% | 1.39% | 1.0139 | PASS |
| rotation | ry | node at (500, 52.26, 67.44) | -0.00013928 | -0.00014118 | -0.00014118 | -1.37% | 1.87% | 1.0144 | PASS |
| rotation | rz | node at (500, 52.26, 67.44) | -0.00010305 | -0.00010446 | -0.00010446 | -1.36% | 1.42% | 1.0136 | PASS |
| displacement | |u| | node at (985, 52.26, 67.44) | +0.11468 | +0.1163 | +0.1163 | +1.42% | 1.42% | 1.0142 | PASS |
| rigid end x0 | ux | reference point (1.7e-06 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (1.7e-06 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (1.7e-06 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (1.7e-06 from the OpenSees node) | +0 | +1e-36 | +1e-36 |  | 100000003593912981393241969355599978809668926877469138467265032408097525330523894002180348040865596351905487115225509568250707603172884733931052597850065167380147130903563654827006133204812683357867717893996887120443628932324279931889833750504123943448743953504927744.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (1.7e-06 from the OpenSees node) | +0 | +1.4013e-45 | +1.4013e-45 |  | 140129846432481691111806434785566107465367142678540215684332028609181211162206053456514613980513188195726163921902580937390799512478124937027992961050958638832948367009146739738065018436988596674594863808535127709645584509689525440933954837646744165426397184.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (1.7e-06 from the OpenSees node) | +0 | +4.2039e-45 | +4.2039e-45 |  | 420389539297445153351592498914949611354322916690714212790095953618441558241711901537990695753124422844364902224359231727331325658633260161749598732585256880859117728997400772356086009479140491580724022367373679876516947159707800103090840962657767990245720064.00% |  | PASS (~0) |
| rigid end xL | uy | reference point (1.7e-06 from the OpenSees node) | -0.011269 | -0.011477 | -0.011477 | -1.85% | 1.85% | 1.0185 | PASS |
| rigid end xL | uz | reference point (1.7e-06 from the OpenSees node) | +4.809e-05 | +4.8816e-05 | +4.8816e-05 | +1.51% | 1.51% | 1.0151 | PASS |
| rigid end xL | rx | reference point (1.7e-06 from the OpenSees node) | +0.0017526 | +0.0017771 | +0.0017771 | +1.40% | 1.40% | 1.0140 | PASS |
| membrane strain | exx (SE1) | element at (997.5, 49.82, 66.71) | -2.2511e-06 | -2.3031e-06 | +2.3031e-06 | -2.31% | 1.64% | 1.0160 | PASS |
| membrane strain | eyy (SE2) | element at (982.5, 49.82, 66.71) | +6.8619e-07 | +7.0882e-07 | -7.1767e-07 | +3.30% | 2.44% | 1.0179 | CHECK |
| membrane strain | gxy (SE3) | element at (17.5, 2.322, 17.65) | -3.2999e-06 | -3.3194e-06 | -3.323e-06 | -0.59% | 1.08% | 1.0069 | PASS |
| curvature | kxx (SK2) | element at (2.5, 0.09339, 2.548) | -4.4978e-06 | -4.6528e-06 | -4.6528e-06 | -3.44% | 4.20% | 1.0131 | CHECK |
| curvature | kyy (SK1) | element at (962.5, -0.09314, 2.545) | +8.2518e-06 | +8.4517e-06 | -8.4517e-06 | +2.42% | 3.06% | 1.0148 | PASS |
| curvature | kxy (SK3) | element at (502.5, 23.32, 51.94) | -5.5564e-06 | -5.6323e-06 | -5.6323e-06 | -1.36% | 1.66% | 1.0133 | PASS |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (997.5, 49.82, 66.71) | -0.51162 | -0.5199 | +0.5199 | -1.62% | 1.64% | 1.0160 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (2.5, 19.64, 48.41) | -0.0033461 | -0.0034153 | -0.0034153 | -2.07% | 4.26% | 1.0132 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (17.5, 2.322, 17.65) | -0.014829 | -0.014915 | -0.014915 | -0.58% | 1.10% | 1.0067 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (997.5, 49.82, 66.71) | -0.50425 | -0.51461 | +0.51461 | -2.05% | 1.64% | 1.0160 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (2.5, 19.64, 48.41) | -0.0031155 | -0.0031631 | -0.0031631 | -1.53% | 6.25% | 1.0079 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (17.5, 2.322, 17.65) | -0.015195 | -0.015284 | -0.015285 | -0.59% | 1.09% | 1.0068 | PASS |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (997.5, 49.82, 66.71) | -0.50425 | -0.51461 | +0.51461 | -2.05% | 1.64% | 1.0160 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (2.5, 19.64, 48.41) | -0.0031155 | -0.0031631 | -0.0031631 | -1.53% | 6.25% | 1.0079 | PASS |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (17.5, 2.322, 17.65) | -0.015195 | -0.015284 | -0.015285 | -0.59% | 1.09% | 1.0068 | PASS |
| flange ply 2 (0 deg) top | s1 (S11) | element at (997.5, 49.82, 66.71) | -0.49689 | -0.50932 | +0.50932 | -2.50% | 1.64% | 1.0160 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (7.5, 0.09339, 2.548) | +0.003572 | +0.003688 | +0.003688 | +3.25% | 4.41% | 1.0109 | CHECK |
| flange ply 2 (0 deg) top | t12 (S12) | element at (502.5, 0.4664, 7.632) | -0.015599 | -0.015672 | -0.015744 | -0.47% | 1.08% | 1.0070 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (997.5, 49.82, 66.71) | -0.49689 | -0.50932 | +0.50932 | -2.50% | 1.64% | 1.0160 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (7.5, 0.09339, 2.548) | +0.003572 | +0.003688 | +0.003688 | +3.25% | 4.41% | 1.0109 | CHECK |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (502.5, 0.4664, 7.632) | -0.015599 | -0.015672 | -0.015744 | -0.47% | 1.08% | 1.0070 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (992.5, 49.82, 66.71) | -0.49755 | -0.50559 | +0.50559 | -1.62% | 1.65% | 1.0161 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (7.5, 0.09339, 2.548) | +0.004126 | +0.0043821 | +0.0043821 | +6.21% | 2.88% | 1.0146 | CHECK |
| flange ply 3 (0 deg) top | t12 (S12) | element at (502.5, 0.4664, 7.632) | -0.016231 | -0.016312 | -0.016372 | -0.50% | 1.08% | 1.0072 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (2.5, 1.194e-15, -2.786) | -0.076591 | -0.077489 | -0.077489 | -1.17% | 1.99% | 1.0122 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (17.5, 8.53e-16, -8.359) | -0.0014733 | -0.0016197 | -0.0016197 | -9.94% | 6.74% | 1.0318 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (92.5, 1.706e-16, -19.5) | +0.0022583 | +0.0022873 | +0.0022903 | +1.29% | 1.64% | 1.0146 | PASS |
| web ply 1 (0 deg) top | s1 (S11) | element at (2.5, 1.194e-15, -2.786) | -0.051006 | -0.051604 | -0.051604 | -1.17% | 1.99% | 1.0122 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (17.5, 8.53e-16, -8.359) | -0.00098174 | -0.0010794 | -0.0010794 | -9.94% | 6.74% | 1.0318 | CHECK |
| web ply 1 (0 deg) top | t12 (S12) | element at (92.5, 1.706e-16, -19.5) | +0.0015064 | +0.0015258 | +0.0015293 | +1.28% | 1.64% | 1.0146 | PASS |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (2.5, 1.194e-15, -2.786) | -0.051006 | -0.051604 | -0.051604 | -1.17% | 1.99% | 1.0122 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (17.5, 8.53e-16, -8.359) | -0.00098174 | -0.0010794 | -0.0010794 | -9.94% | 6.74% | 1.0318 | CHECK |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (92.5, 1.706e-16, -19.5) | +0.0015064 | +0.0015258 | +0.0015293 | +1.28% | 1.64% | 1.0146 | PASS |
| web ply 2 (0 deg) top | s1 (S11) | element at (2.5, 1.194e-15, -2.786) | -0.02542 | -0.02572 | -0.02572 | -1.18% | 2.00% | 1.0121 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (17.5, 8.53e-16, -8.359) | -0.00049022 | -0.00053904 | -0.00053904 |  | 6.75% | 1.0318 | PASS (~0) |
| web ply 2 (0 deg) top | t12 (S12) | element at (87.5, 5.118e-16, -13.93) | +0.0007568 | +0.00076837 | +0.00076837 | +1.53% | 1.63% | 1.0146 | PASS |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (2.5, 1.194e-15, -2.786) | -0.02542 | -0.02572 | -0.02572 | -1.18% | 2.00% | 1.0121 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (17.5, 8.53e-16, -8.359) | -0.00049022 | -0.00053904 | -0.00053904 |  | 6.75% | 1.0318 | PASS (~0) |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (87.5, 5.118e-16, -13.93) | +0.0007568 | +0.00076837 | +0.00076837 | +1.53% | 1.63% | 1.0146 | PASS |
| web ply 3 (0 deg) top | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | +0.00046188 | +0.00047726 | +0.00047726 |  | 2.00% | 1.0196 | PASS (~0) |
| web ply 3 (0 deg) top | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | +2.9303e-06 | +3.2548e-06 | +3.2548e-06 |  | 8.59% | 0.9898 | PASS (~0) |
| web ply 3 (0 deg) top | t12 (S12) | element at (902.5, 1.194e-15, -2.786) | +1.2736e-05 | +1.2919e-05 | +1.2922e-05 |  | 2.20% | 1.0113 | PASS (~0) |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | +0.00046188 | +0.00047726 | +0.00047726 |  | 2.00% | 1.0196 | PASS (~0) |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | +2.9303e-06 | +3.2548e-06 | +3.2548e-06 |  | 8.59% | 0.9898 | PASS (~0) |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (902.5, 1.194e-15, -2.786) | +1.2736e-05 | +1.2919e-05 | +1.2922e-05 |  | 2.20% | 1.0113 | PASS (~0) |
| web ply 4 (0 deg) top | s1 (S11) | element at (2.5, 1.194e-15, -2.786) | +0.025752 | +0.026049 | +0.026049 | +1.15% | 1.95% | 1.0126 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (17.5, 8.53e-16, -8.359) | +0.00049283 | +0.00054159 | +0.00054159 |  | 6.73% | 1.0318 | PASS (~0) |
| web ply 4 (0 deg) top | t12 (S12) | element at (92.5, 1.706e-16, -19.5) | -0.00074912 | -0.00075887 | -0.00075887 | -1.30% | 1.65% | 1.0148 | PASS |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (2.5, 1.194e-15, -2.786) | +0.025752 | +0.026049 | +0.026049 | +1.15% | 1.95% | 1.0126 | PASS |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (17.5, 8.53e-16, -8.359) | +0.00049283 | +0.00054159 | +0.00054159 |  | 6.73% | 1.0318 | PASS (~0) |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (92.5, 1.706e-16, -19.5) | -0.00074912 | -0.00075887 | -0.00075887 | -1.30% | 1.65% | 1.0148 | PASS |
| web ply 5 (0 deg) top | s1 (S11) | element at (2.5, 1.194e-15, -2.786) | +0.051338 | +0.051934 | +0.051934 | +1.16% | 1.97% | 1.0124 | PASS |
| web ply 5 (0 deg) top | s2 (S22) | element at (17.5, 8.53e-16, -8.359) | +0.00098435 | +0.0010819 | +0.0010819 | +9.91% | 6.74% | 1.0318 | CHECK |
| web ply 5 (0 deg) top | t12 (S12) | element at (92.5, 1.706e-16, -19.5) | -0.001501 | -0.0015204 | -0.0015204 | -1.30% | 1.65% | 1.0147 | PASS |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (2.5, 1.194e-15, -2.786) | +0.051338 | +0.051934 | +0.051934 | +1.16% | 1.97% | 1.0124 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (17.5, 8.53e-16, -8.359) | +0.00098435 | +0.0010819 | +0.0010819 | +9.91% | 6.74% | 1.0318 | CHECK |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (92.5, 1.706e-16, -19.5) | -0.001501 | -0.0015204 | -0.0015204 | -1.30% | 1.65% | 1.0147 | PASS |
| web ply 6 (0 deg) top | s1 (S11) | element at (2.5, 1.194e-15, -2.786) | +0.076924 | +0.077818 | +0.077818 | +1.16% | 1.97% | 1.0124 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (17.5, 8.53e-16, -8.359) | +0.0014759 | +0.0016222 | +0.0016222 | +9.92% | 6.74% | 1.0318 | CHECK |
| web ply 6 (0 deg) top | t12 (S12) | element at (92.5, 1.706e-16, -19.5) | -0.0022528 | -0.002282 | -0.002282 | -1.29% | 1.65% | 1.0147 | PASS |
| section force (N/mm) | N11 (SF1) | element at (997.5, 49.82, 66.71) | -0.05256 | -0.053756 | +0.053756 | -2.28% | 1.64% | 1.0160 | PASS |
| section force (N/mm) | N22 (SF2) | element at (7.5, 0.09339, 2.548) | +0.00034597 | +0.0003508 | +0.0003508 | +1.40% | 7.23% | 1.0028 | PASS |
| section force (N/mm) | N12 (SF3) | element at (17.5, 2.322, 17.65) | -0.0016146 | -0.0016242 | -0.0016259 | -0.59% | 1.08% | 1.0069 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (2.5, 1.194e-15, -2.786) | +0.00056417 | +0.00057075 | +0.00057075 | +1.17% | 2.25% | 1.0124 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (17.5, 8.53e-16, -8.359) | +1.0838e-05 | +1.1914e-05 | +1.1914e-05 | +9.93% | 4.15% | 1.0186 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (92.5, 1.706e-16, -19.5) | -1.6578e-05 | -1.6792e-05 | -1.6792e-05 | -1.29% | 1.64% | 1.0145 | PASS |

**70/82 PASS, 12 CHECK.**

Pictures: `it005_L021_Y001_S005_torsion_along_x.png`, `it005_L021_Y001_S005_torsion_deformed.png`, `it005_L021_Y001_S005_torsion_fields.png`, `it005_L021_Y001_S005_torsion_parity.png`
