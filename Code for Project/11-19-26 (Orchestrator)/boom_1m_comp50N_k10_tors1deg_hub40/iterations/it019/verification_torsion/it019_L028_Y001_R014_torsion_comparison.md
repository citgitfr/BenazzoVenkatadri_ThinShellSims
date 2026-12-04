# it019_L028_Y001_R014_torsion: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-19-26 (Orchestrator)\boom_1m_comp50N_k10_tors1deg_hub40\iterations\it019\results\it019_L028_Y001_R014_torsion.npz`
- Abaqus results: `Code for Project\11-19-26 (Orchestrator)\boom_1m_comp50N_k10_tors1deg_hub40\iterations\it019\it019_L028_Y001_R014_torsion_S4R_5mm_odb.npz` (ODB `it019_L028_Y001_R014_torsion_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 9648 OpenSees shell nodes, 9648 Abaqus nodes; 9400 OpenSees facets, 9400 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 4e-06 mm, element centroids 2.44e-06 mm (element size 5 mm): **same mesh**
- laminates: flange: 8800 facets, [0/0/0]; web: 600 facets, [0/0/0/0/0/0]
- section points: 18 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (500, 65.83, 77.22) | +0.0003043 | +0.00030829 | +0.00030829 | +1.31% | 1.24% | 1.0123 | PASS |
| displacement | uy | node at (1000, 0, -17) | +0.029688 | +0.029951 | +0.029951 | +0.89% | 0.98% | 1.0098 | PASS |
| displacement | uz | node at (965, 65.83, 77.22) | +0.037173 | +0.037511 | +0.037511 | +0.91% | 0.93% | 1.0093 | PASS |
| rotation | rx | node at (925, 65.83, 77.22) | +0.00058222 | +0.00058652 | +0.00058652 | +0.74% | 0.92% | 1.0091 | PASS |
| rotation | ry | node at (500, 65.83, 77.22) | -5.7845e-05 | -5.8284e-05 | -5.8284e-05 | -0.76% | 2.01% | 1.0091 | PASS |
| rotation | rz | node at (925, 0, -17) | +4.2802e-05 | +4.3302e-05 | +4.3302e-05 | +1.17% | 1.18% | 1.0091 | PASS |
| displacement | |u| | node at (970, 65.83, 77.22) | +0.043857 | +0.044269 | +0.044269 | +0.94% | 0.95% | 1.0095 | PASS |
| rigid end x0 | ux | reference point (3.4e-07 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (3.4e-07 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (3.4e-07 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (3.4e-07 from the OpenSees node) | +0 | +1e-36 | +1e-36 |  | 100000003593912981393241969355599978809668926877469138467265032408097525330523894002180348040865596351905487115225509568250707603172884733931052597850065167380147130903563654827006133204812683357867717893996887120443628932324279931889833750504123943448743953504927744.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (3.4e-07 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (3.4e-07 from the OpenSees node) | +0 | +1.4013e-45 | +1.4013e-45 |  | 140129846432481691111806434785566107465367142678540215684332028609181211162206053456514613980513188195726163921902580937390799512478124937027992961050958638832948367009146739738065018436988596674594863808535127709645584509689525440933954837646744165426397184.00% |  | PASS (~0) |
| rigid end xL | uy | reference point (3.4e-07 from the OpenSees node) | -0.0041236 | -0.0041796 | -0.0041796 | -1.36% | 1.36% | 1.0136 | PASS |
| rigid end xL | uz | reference point (3.4e-07 from the OpenSees node) | -4.5818e-14 | +1.6505e-14 | +1.6505e-14 |  | 136.02% | -0.3602 | PASS (~0) |
| rigid end xL | rx | reference point (3.4e-07 from the OpenSees node) | +0.00056269 | +0.00056799 | +0.00056799 | +0.94% | 0.94% | 1.0094 | PASS |
| membrane strain | exx (SE1) | element at (2.5, 63.37, 76.74) | +9.9549e-07 | +1.0149e-06 | +1.0149e-06 | +1.95% | 1.24% | 1.0120 | PASS |
| membrane strain | eyy (SE2) | element at (992.5, -0.0805, 2.508) | +3.118e-07 | +3.1444e-07 | +3.1444e-07 | +0.85% | 2.15% | 1.0139 | PASS |
| membrane strain | gxy (SE3) | element at (17.5, -3.277, 22.26) | -2.3809e-06 | -2.3916e-06 | -2.3916e-06 | -0.45% | 0.86% | 1.0051 | PASS |
| curvature | kxx (SK2) | element at (997.5, -0.4022, 7.513) | -2.745e-06 | -2.771e-06 | -2.8121e-06 | -0.95% | 3.57% | 1.0079 | PASS |
| curvature | kyy (SK1) | element at (42.5, 0.0805, 2.508) | +4.9261e-06 | +5.0322e-06 | +5.0322e-06 | +2.15% | 2.81% | 1.0075 | PASS |
| curvature | kxy (SK3) | element at (992.5, -1.044, 12.49) | -2.5902e-06 | -2.6166e-06 | -2.6166e-06 | -1.02% | 1.70% | 1.0084 | PASS |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (997.5, 63.37, 76.74) | -0.32121 | -0.3249 | +0.3249 | -1.15% | 1.24% | 1.0120 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (992.5, -0.0805, 2.508) | +0.0019399 | +0.0018174 | +0.0018174 | -6.32% | 3.43% | 1.0066 | CHECK |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (17.5, -3.277, 22.26) | -0.0089453 | -0.0089873 | -0.0089873 | -0.47% | 0.87% | 1.0050 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (2.5, 63.37, 76.74) | +0.31303 | +0.31824 | +0.31824 | +1.66% | 1.24% | 1.0120 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (992.5, -0.0805, 2.508) | +0.0021436 | +0.0021196 | +0.0021196 | -1.12% | 4.47% | 1.0059 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (17.5, -3.277, 22.26) | -0.0090609 | -0.0091022 | -0.0091022 | -0.46% | 0.86% | 1.0051 | PASS |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (2.5, 63.37, 76.74) | +0.31303 | +0.31824 | +0.31824 | +1.66% | 1.24% | 1.0120 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (992.5, -0.0805, 2.508) | +0.0021436 | +0.0021196 | +0.0021196 | -1.12% | 4.47% | 1.0059 | PASS |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (17.5, -3.277, 22.26) | -0.0090609 | -0.0091022 | -0.0091022 | -0.46% | 0.86% | 1.0051 | PASS |
| flange ply 2 (0 deg) top | s1 (S11) | element at (2.5, 63.37, 76.74) | +0.30486 | +0.31159 | +0.31159 | +2.21% | 1.24% | 1.0120 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (992.5, 0.0805, 2.508) | -0.0023472 | -0.0024217 | +0.0024217 | -3.17% | 3.11% | 1.0089 | CHECK |
| flange ply 2 (0 deg) top | t12 (S12) | element at (17.5, -3.277, 22.26) | -0.0091765 | -0.0092171 | -0.0092171 | -0.44% | 0.86% | 1.0051 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (2.5, 63.37, 76.74) | +0.30486 | +0.31159 | +0.31159 | +2.21% | 1.24% | 1.0120 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (992.5, 0.0805, 2.508) | -0.0023472 | -0.0024217 | +0.0024217 | -3.17% | 3.11% | 1.0089 | CHECK |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (17.5, -3.277, 22.26) | -0.0091765 | -0.0092171 | -0.0092171 | -0.44% | 0.86% | 1.0051 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (12.5, 63.37, 76.74) | +0.30276 | +0.30672 | +0.30672 | +1.31% | 1.25% | 1.0121 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (7.5, -0.0805, 2.508) | -0.0025509 | -0.0027239 | +0.0027239 | -6.78% | 2.56% | 1.0083 | CHECK |
| flange ply 3 (0 deg) top | t12 (S12) | element at (982.5, -3.277, 22.26) | -0.0092922 | -0.009332 | -0.009332 | -0.43% | 0.85% | 1.0051 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | +0.05998 | +0.060298 | -0.060298 | +0.53% | 2.07% | 1.0096 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | +0.00082327 | +0.0009165 | -0.0009165 | +11.32% | 9.68% | 1.0391 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (922.5, 1.735e-16, -14.17) | +0.0010337 | +0.0010481 | +0.0010481 | +1.39% | 2.20% | 1.0125 | PASS |
| web ply 1 (0 deg) top | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | +0.039987 | +0.040199 | -0.040199 | +0.53% | 2.07% | 1.0096 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | +0.00054885 | +0.000611 | -0.000611 | +11.32% | 9.68% | 1.0391 | CHECK |
| web ply 1 (0 deg) top | t12 (S12) | element at (922.5, 1.735e-16, -14.17) | +0.00068915 | +0.00069875 | +0.00069875 | +1.39% | 2.20% | 1.0125 | PASS |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | +0.039987 | +0.040199 | -0.040199 | +0.53% | 2.07% | 1.0096 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | +0.00054885 | +0.000611 | -0.000611 | +11.32% | 9.68% | 1.0391 | CHECK |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (922.5, 1.735e-16, -14.17) | +0.00068915 | +0.00069875 | +0.00069875 | +1.39% | 2.20% | 1.0125 | PASS |
| web ply 2 (0 deg) top | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | +0.019993 | +0.020099 | -0.020099 | +0.53% | 2.07% | 1.0096 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | +0.00027442 | +0.0003055 | -0.0003055 |  | 9.68% | 1.0391 | PASS (~0) |
| web ply 2 (0 deg) top | t12 (S12) | element at (922.5, 1.735e-16, -14.17) | +0.00034458 | +0.00034937 | +0.00034937 | +1.39% | 2.20% | 1.0125 | PASS |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | +0.019993 | +0.020099 | -0.020099 | +0.53% | 2.07% | 1.0096 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | +0.00027442 | +0.0003055 | -0.0003055 |  | 9.68% | 1.0391 | PASS (~0) |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (922.5, 1.735e-16, -14.17) | +0.00034458 | +0.00034937 | +0.00034937 | +1.39% | 2.20% | 1.0125 | PASS |
| web ply 3 (0 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -1.5212e-12 | +1.0843e-12 | +1.0843e-12 |  | 132.23% | -0.3057 | PASS (~0) |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -1.5212e-12 | +1.0843e-12 | +1.0843e-12 |  | 132.23% | -0.3057 | PASS (~0) |
| web ply 4 (0 deg) top | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | -0.019993 | -0.020099 | +0.020099 | -0.53% | 2.07% | 1.0096 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | -0.00027442 | -0.0003055 | +0.0003055 |  | 9.68% | 1.0391 | PASS (~0) |
| web ply 4 (0 deg) top | t12 (S12) | element at (922.5, 1.735e-16, -14.17) | -0.00034458 | -0.00034937 | -0.00034937 | -1.39% | 2.20% | 1.0125 | PASS |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | -0.019993 | -0.020099 | +0.020099 | -0.53% | 2.07% | 1.0096 | PASS |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | -0.00027442 | -0.0003055 | +0.0003055 |  | 9.68% | 1.0391 | PASS (~0) |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (922.5, 1.735e-16, -14.17) | -0.00034458 | -0.00034937 | -0.00034937 | -1.39% | 2.20% | 1.0125 | PASS |
| web ply 5 (0 deg) top | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | -0.039987 | -0.040199 | +0.040199 | -0.53% | 2.07% | 1.0096 | PASS |
| web ply 5 (0 deg) top | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | -0.00054885 | -0.000611 | +0.000611 | -11.32% | 9.68% | 1.0391 | CHECK |
| web ply 5 (0 deg) top | t12 (S12) | element at (922.5, 1.735e-16, -14.17) | -0.00068915 | -0.00069875 | -0.00069875 | -1.39% | 2.20% | 1.0125 | PASS |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | -0.039987 | -0.040199 | +0.040199 | -0.53% | 2.07% | 1.0096 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | -0.00054885 | -0.000611 | +0.000611 | -11.32% | 9.68% | 1.0391 | CHECK |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (922.5, 1.735e-16, -14.17) | -0.00068915 | -0.00069875 | -0.00069875 | -1.39% | 2.20% | 1.0125 | PASS |
| web ply 6 (0 deg) top | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | -0.05998 | -0.060298 | +0.060298 | -0.53% | 2.07% | 1.0096 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | -0.00082327 | -0.0009165 | +0.0009165 | -11.32% | 9.68% | 1.0391 | CHECK |
| web ply 6 (0 deg) top | t12 (S12) | element at (922.5, 1.735e-16, -14.17) | -0.0010337 | -0.0010481 | -0.0010481 | -1.39% | 2.20% | 1.0125 | PASS |
| section force (N/mm) | N11 (SF1) | element at (2.5, 63.37, 76.74) | +0.03244 | +0.033066 | +0.033066 | +1.93% | 1.24% | 1.0120 | PASS |
| section force (N/mm) | N22 (SF2) | element at (992.5, -0.0805, 2.508) | +0.00023577 | +0.00023842 | +0.00023842 | +1.12% | 4.78% | 1.0075 | PASS |
| section force (N/mm) | N12 (SF3) | element at (17.5, -3.277, 22.26) | -0.00095747 | -0.00096176 | -0.00096176 | -0.45% | 0.86% | 1.0051 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (997.5, 8.675e-16, -2.833) | -0.00044085 | -0.00044319 | +0.00044319 | -0.53% | 2.29% | 1.0094 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (982.5, 5.205e-16, -8.5) | -6.051e-06 | -6.7363e-06 | +6.7363e-06 | -11.32% | 4.68% | 1.0127 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (922.5, 1.735e-16, -14.17) | -7.5979e-06 | -7.7037e-06 | -7.7037e-06 | -1.39% | 2.11% | 1.0118 | PASS |

**67/78 PASS, 11 CHECK.**

Pictures: `it019_L028_Y001_R014_torsion_along_x.png`, `it019_L028_Y001_R014_torsion_deformed.png`, `it019_L028_Y001_R014_torsion_fields.png`, `it019_L028_Y001_R014_torsion_parity.png`
