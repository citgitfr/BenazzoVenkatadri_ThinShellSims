# it019_L028_Y001_R014_axial50N: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-19-26 (Orchestrator)\boom_1m_comp50N_k10_tors1deg_hub40\iterations\it019\results\it019_L028_Y001_R014_axial50N.npz`
- Abaqus results: `Code for Project\11-19-26 (Orchestrator)\boom_1m_comp50N_k10_tors1deg_hub40\iterations\it019\it019_L028_Y001_R014_axial50N_S4R_5mm_odb.npz` (ODB `it019_L028_Y001_R014_axial50N_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 9648 OpenSees shell nodes, 9648 Abaqus nodes; 9400 OpenSees facets, 9400 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 4e-06 mm, element centroids 2.44e-06 mm (element size 5 mm): **same mesh**
- laminates: flange: 8800 facets, [0/0/0]; web: 600 facets, [0/0/0/0/0/0]
- section points: 18 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (1000, 65.83, 77.22) | -0.0070904 | -0.0070921 | -0.0070921 | -0.02% | 0.02% | 1.0001 | PASS |
| displacement | uy | node at (985, 0.6433, 10.01) | -0.00018115 | -0.00018443 | -0.00018443 | -1.81% | 0.51% | 0.9982 | PASS |
| displacement | uz | node at (1000, -65.83, 77.22) | +0.013985 | +0.014008 | +0.014008 | +0.17% | 0.16% | 1.0016 | PASS |
| rotation | rx | node at (985, -0.161, 5.015) | -3.6902e-05 | -3.7729e-05 | +3.7729e-05 | -2.24% | 9.79% | 1.0097 | CHECK |
| rotation | ry | node at (995, 0, -17) | -3.0212e-05 | -2.8928e-05 | -3.6366e-05 | +4.25% | 1.78% | 1.0019 | CHECK |
| rotation | rz | node at (5, 0.6433, 10.01) | -2.227e-05 | -2.2729e-05 | -2.2729e-05 | -2.06% | 6.83% | 1.0109 | PASS |
| displacement | |u| | node at (1000, -65.83, 77.22) | +0.015679 | +0.015701 | +0.015701 | +0.14% | 0.12% | 1.0012 | PASS |
| rigid end x0 | ux | reference point (3.4e-07 from the OpenSees node) | +0 | -5e-35 | -5e-35 |  | 5000000233505509483757729875059225810680325986628176135068060343792586226569326123042854865336043867394990295650881416158038009908240599858881474660481708476826586062914136207238039444711518375404898837084765158721511931419594185639397923641057359911071775309992820736.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (3.4e-07 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (3.4e-07 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (3.4e-07 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (3.4e-07 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (3.4e-07 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (3.4e-07 from the OpenSees node) | -0.0061359 | -0.0061361 | -0.0061361 | -0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | uy | reference point (3.4e-07 from the OpenSees node) | +1.8189e-13 | -2.0713e-14 | -2.0713e-14 |  | 111.39% | -0.1139 | PASS (~0) |
| rigid end xL | uz | reference point (3.4e-07 from the OpenSees node) | +0.013985 | +0.014008 | +0.014008 | +0.17% | 0.17% | 1.0017 | PASS |
| rigid end xL | ry | reference point (3.4e-07 from the OpenSees node) | -2.7969e-05 | -2.8016e-05 | -2.8016e-05 | -0.17% | 0.17% | 1.0017 | PASS |
| membrane strain | exx (SE1) | element at (107.5, 63.37, 76.74) | -7.0773e-06 | -7.0791e-06 | -7.0851e-06 | -0.03% | 0.02% | 1.0001 | PASS |
| membrane strain | eyy (SE2) | element at (17.5, 53.67, 74.21) | +2.2163e-06 | +2.244e-06 | +2.244e-06 | +1.25% | 0.39% | 1.0004 | PASS |
| membrane strain | gxy (SE3) | element at (997.5, 1.735e-16, -14.17) | +1.8585e-06 | +1.7737e-06 | -1.7737e-06 | -4.56% | 15.50% | 0.9803 | CHECK |
| curvature | kxx (SK2) | element at (997.5, -39.92, 68.14) | +4.3186e-06 | +4.3639e-06 | +4.3639e-06 | +1.05% | 4.74% | 1.0141 | PASS |
| curvature | kyy (SK1) | element at (12.5, 0.4022, 7.513) | -7.6669e-06 | -8.1082e-06 | -8.1082e-06 | -5.76% | 10.93% | 1.0136 | CHECK |
| curvature | kxy (SK3) | element at (7.5, 0.0805, 2.508) | -3.7519e-06 | -3.8861e-06 | +5.0306e-06 | -3.58% | 32.75% | 1.1231 | CHECK |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (2.5, 53.67, 74.21) | -2.236 | -2.2391 | -2.2391 | -0.14% | 0.03% | 1.0001 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (2.5, 44.37, 70.46) | -0.012102 | -0.012102 | -0.012102 | +0.00% | 5.52% | 0.9914 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (2.5, 63.37, 76.74) | -0.0070521 | -0.0072324 | -0.0072324 | -2.56% | 16.29% | 1.0213 | CHECK |
| flange ply 1 (0 deg) top | s1 (S11) | element at (2.5, 63.37, 76.74) | -2.2025 | -2.2022 | -2.2022 | +0.01% | 0.02% | 1.0001 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (2.5, 44.37, 70.46) | -0.011789 | -0.011727 | -0.011809 | +0.53% | 4.56% | 0.9906 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (2.5, 63.37, 76.74) | -0.0066447 | -0.0065581 | -0.0065581 | +1.30% | 15.60% | 0.9932 | CHECK |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (2.5, 63.37, 76.74) | -2.2025 | -2.2022 | -2.2022 | +0.01% | 0.02% | 1.0001 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (2.5, 44.37, 70.46) | -0.011789 | -0.011727 | -0.011809 | +0.53% | 4.56% | 0.9906 | PASS |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (2.5, 63.37, 76.74) | -0.0066447 | -0.0065581 | -0.0065581 | +1.30% | 15.60% | 0.9932 | CHECK |
| flange ply 2 (0 deg) top | s1 (S11) | element at (7.5, 58.48, 75.63) | -2.1948 | -2.2 | -2.2 | -0.24% | 0.02% | 1.0001 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (2.5, 48.96, 72.48) | -0.011479 | -0.01158 | -0.01158 | -0.88% | 3.68% | 0.9905 | PASS |
| flange ply 2 (0 deg) top | t12 (S12) | element at (997.5, -63.37, 76.74) | -0.0062373 | -0.0058837 | -0.0058837 | +5.67% | 16.00% | 0.9700 | CHECK |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (7.5, 58.48, 75.63) | -2.1948 | -2.2 | -2.2 | -0.24% | 0.02% | 1.0001 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (2.5, 48.96, 72.48) | -0.011479 | -0.01158 | -0.01158 | -0.88% | 3.68% | 0.9905 | PASS |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (997.5, -63.37, 76.74) | -0.0062373 | -0.0058837 | -0.0058837 | +5.67% | 16.00% | 0.9700 | CHECK |
| flange ply 3 (0 deg) top | s1 (S11) | element at (7.5, 58.48, 75.63) | -2.2132 | -2.2233 | -2.2233 | -0.45% | 0.03% | 1.0001 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (997.5, 48.96, 72.48) | -0.0112 | -0.011351 | -0.011351 | -1.35% | 3.14% | 0.9913 | PASS |
| flange ply 3 (0 deg) top | t12 (S12) | element at (997.5, -63.37, 76.74) | -0.00583 | -0.0052094 | -0.0052094 | +10.65% | 17.36% | 0.9543 | CHECK |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (42.5, 8.675e-16, -2.833) | -1.5044 | -1.5038 | -1.5038 | +0.04% | 0.06% | 0.9995 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.0080273 | -0.0078117 | -0.0078117 | +2.69% | 6.81% | 0.9729 | PASS |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.007118 | +0.0067934 | -0.0067934 | -4.56% | 15.22% | 0.9796 | CHECK |
| web ply 1 (0 deg) top | s1 (S11) | element at (42.5, 8.675e-16, -2.833) | -1.5044 | -1.5038 | -1.5038 | +0.04% | 0.06% | 0.9995 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.0080273 | -0.0078117 | -0.0078117 | +2.69% | 6.81% | 0.9729 | PASS |
| web ply 1 (0 deg) top | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.007118 | +0.0067934 | -0.0067934 | -4.56% | 15.22% | 0.9796 | CHECK |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (42.5, 8.675e-16, -2.833) | -1.5044 | -1.5038 | -1.5038 | +0.04% | 0.06% | 0.9995 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.0080273 | -0.0078117 | -0.0078117 | +2.69% | 6.81% | 0.9729 | PASS |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.007118 | +0.0067934 | -0.0067934 | -4.56% | 15.22% | 0.9796 | CHECK |
| web ply 2 (0 deg) top | s1 (S11) | element at (42.5, 8.675e-16, -2.833) | -1.5044 | -1.5038 | -1.5038 | +0.04% | 0.06% | 0.9995 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.0080273 | -0.0078117 | -0.0078117 | +2.69% | 6.81% | 0.9729 | PASS |
| web ply 2 (0 deg) top | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.007118 | +0.0067934 | -0.0067934 | -4.56% | 15.22% | 0.9796 | CHECK |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (42.5, 8.675e-16, -2.833) | -1.5044 | -1.5038 | -1.5038 | +0.04% | 0.06% | 0.9995 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.0080273 | -0.0078117 | -0.0078117 | +2.69% | 6.81% | 0.9729 | PASS |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.007118 | +0.0067934 | -0.0067934 | -4.56% | 15.22% | 0.9796 | CHECK |
| web ply 3 (0 deg) top | s1 (S11) | element at (42.5, 8.675e-16, -2.833) | -1.5044 | -1.5038 | -1.5038 | +0.04% | 0.06% | 0.9995 | PASS |
| web ply 3 (0 deg) top | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.0080273 | -0.0078117 | -0.0078117 | +2.69% | 6.81% | 0.9729 | PASS |
| web ply 3 (0 deg) top | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.007118 | +0.0067934 | -0.0067934 | -4.56% | 15.22% | 0.9796 | CHECK |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (42.5, 8.675e-16, -2.833) | -1.5044 | -1.5038 | -1.5038 | +0.04% | 0.06% | 0.9995 | PASS |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.0080273 | -0.0078117 | -0.0078117 | +2.69% | 6.81% | 0.9729 | PASS |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.007118 | +0.0067934 | -0.0067934 | -4.56% | 15.22% | 0.9796 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (42.5, 8.675e-16, -2.833) | -1.5044 | -1.5038 | -1.5038 | +0.04% | 0.06% | 0.9995 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.0080273 | -0.0078117 | -0.0078117 | +2.69% | 6.81% | 0.9729 | PASS |
| web ply 4 (0 deg) top | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.007118 | +0.0067934 | -0.0067934 | -4.56% | 15.22% | 0.9796 | CHECK |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (42.5, 8.675e-16, -2.833) | -1.5044 | -1.5038 | -1.5038 | +0.04% | 0.06% | 0.9995 | PASS |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.0080273 | -0.0078117 | -0.0078117 | +2.69% | 6.81% | 0.9729 | PASS |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.007118 | +0.0067934 | -0.0067934 | -4.56% | 15.22% | 0.9796 | CHECK |
| web ply 5 (0 deg) top | s1 (S11) | element at (42.5, 8.675e-16, -2.833) | -1.5044 | -1.5038 | -1.5038 | +0.04% | 0.06% | 0.9995 | PASS |
| web ply 5 (0 deg) top | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.0080273 | -0.0078117 | -0.0078117 | +2.69% | 6.81% | 0.9729 | PASS |
| web ply 5 (0 deg) top | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.007118 | +0.0067934 | -0.0067934 | -4.56% | 15.22% | 0.9796 | CHECK |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (42.5, 8.675e-16, -2.833) | -1.5044 | -1.5038 | -1.5038 | +0.04% | 0.06% | 0.9995 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.0080273 | -0.0078117 | -0.0078117 | +2.69% | 6.81% | 0.9729 | PASS |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.007118 | +0.0067934 | -0.0067934 | -4.56% | 15.22% | 0.9796 | CHECK |
| web ply 6 (0 deg) top | s1 (S11) | element at (42.5, 8.675e-16, -2.833) | -1.5044 | -1.5038 | -1.5038 | +0.04% | 0.06% | 0.9995 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.0080273 | -0.0078117 | -0.0078117 | +2.69% | 6.81% | 0.9729 | PASS |
| web ply 6 (0 deg) top | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.007118 | +0.0067934 | -0.0067934 | -4.56% | 15.22% | 0.9796 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (42.5, 8.675e-16, -2.833) | -0.31592 | -0.3158 | -0.31581 | +0.04% | 0.03% | 1.0000 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.5, 8.675e-16, -2.833) | -0.0016857 | -0.0016405 | -0.0016405 | +2.69% | 4.50% | 0.9884 | PASS |
| section force (N/mm) | N12 (SF3) | element at (997.5, 1.735e-16, -14.17) | +0.0014948 | +0.0014266 | -0.0014266 | -4.56% | 15.36% | 0.9799 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (997.5, -39.92, 68.14) | +0.0001294 | +0.00013071 | +0.00013071 | +1.01% | 4.76% | 1.0141 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (12.5, 0.4022, 7.513) | -5.3988e-06 | -5.7101e-06 | -5.7101e-06 |  | 10.86% | 1.0139 | PASS (~0) |
| section moment (N mm/mm) | M12 (SM3) | element at (7.5, 0.0805, 2.508) | -1.3862e-06 | -1.4358e-06 | +1.8587e-06 |  | 32.75% | 1.1231 | PASS (~0) |

**59/83 PASS, 24 CHECK.**

Pictures: `it019_L028_Y001_R014_axial50N_along_x.png`, `it019_L028_Y001_R014_axial50N_deformed.png`, `it019_L028_Y001_R014_axial50N_fields.png`, `it019_L028_Y001_R014_axial50N_parity.png`
