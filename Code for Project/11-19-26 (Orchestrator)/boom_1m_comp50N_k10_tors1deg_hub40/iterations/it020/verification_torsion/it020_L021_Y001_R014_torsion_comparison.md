# it020_L021_Y001_R014_torsion: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-19-26 (Orchestrator)\boom_1m_comp50N_k10_tors1deg_hub40\iterations\it020\results\it020_L021_Y001_R014_torsion.npz`
- Abaqus results: `Code for Project\11-19-26 (Orchestrator)\boom_1m_comp50N_k10_tors1deg_hub40\iterations\it020\it020_L021_Y001_R014_torsion_S4R_5mm_odb.npz` (ODB `it020_L021_Y001_R014_torsion_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 9648 OpenSees shell nodes, 9648 Abaqus nodes; 9400 OpenSees facets, 9400 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 4e-06 mm, element centroids 2.44e-06 mm (element size 5 mm): **same mesh**
- laminates: flange: 8800 facets, [0/0/0]; web: 600 facets, [0/0/0/0/0/0]
- section points: 18 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (500, 65.83, 77.22) | +0.00039521 | +0.00040008 | +0.00040008 | +1.23% | 1.15% | 1.0114 | PASS |
| displacement | uy | node at (1000, 0, -17) | +0.034103 | +0.034406 | +0.034406 | +0.89% | 0.97% | 1.0097 | PASS |
| displacement | uz | node at (970, 65.83, 77.22) | +0.043525 | +0.043923 | +0.043923 | +0.91% | 0.93% | 1.0093 | PASS |
| rotation | rx | node at (940, 65.83, 77.22) | +0.0006724 | +0.00067785 | +0.00067785 | +0.81% | 0.92% | 1.0092 | PASS |
| rotation | ry | node at (500, 65.83, 77.22) | -6.6728e-05 | -6.7254e-05 | -6.7254e-05 | -0.79% | 1.70% | 1.0093 | PASS |
| rotation | rz | node at (930, 0, -17) | +4.303e-05 | +4.3439e-05 | +4.3439e-05 | +0.95% | 1.06% | 1.0090 | PASS |
| displacement | |u| | node at (975, 65.83, 77.22) | +0.051774 | +0.052259 | +0.052259 | +0.94% | 0.95% | 1.0095 | PASS |
| rigid end x0 | ux | reference point (3.4e-07 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (3.4e-07 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (3.4e-07 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (3.4e-07 from the OpenSees node) | +0 | +1e-36 | +1e-36 |  | 100000003593912981393241969355599978809668926877469138467265032408097525330523894002180348040865596351905487115225509568250707603172884733931052597850065167380147130903563654827006133204812683357867717893996887120443628932324279931889833750504123943448743953504927744.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (3.4e-07 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (3.4e-07 from the OpenSees node) | +0 | -1.4013e-45 | -1.4013e-45 |  | 140129846432481691111806434785566107465367142678540215684332028609181211162206053456514613980513188195726163921902580937390799512478124937027992961050958638832948367009146739738065018436988596674594863808535127709645584509689525440933954837646744165426397184.00% |  | PASS (~0) |
| rigid end xL | uy | reference point (3.4e-07 from the OpenSees node) | -0.0055547 | -0.0056238 | -0.0056238 | -1.24% | 1.24% | 1.0124 | PASS |
| rigid end xL | uz | reference point (3.4e-07 from the OpenSees node) | +2.9777e-13 | -2.5103e-14 | -2.5103e-14 |  | 108.43% | -0.0843 | PASS (~0) |
| rigid end xL | rx | reference point (3.4e-07 from the OpenSees node) | +0.00065997 | +0.00066616 | +0.00066616 | +0.94% | 0.94% | 1.0094 | PASS |
| membrane strain | exx (SE1) | element at (997.5, -63.37, 76.74) | +1.303e-06 | +1.3257e-06 | +1.3257e-06 | +1.74% | 1.14% | 1.0111 | PASS |
| membrane strain | eyy (SE2) | element at (982.5, -63.37, 76.74) | -3.9715e-07 | -4.0813e-07 | -4.0813e-07 | -2.76% | 2.01% | 1.0129 | PASS |
| membrane strain | gxy (SE3) | element at (982.5, 2.004, 17.41) | -2.0528e-06 | -2.0609e-06 | -2.0609e-06 | -0.39% | 0.80% | 1.0049 | PASS |
| curvature | kxx (SK2) | element at (997.5, 0.0805, 2.508) | +2.8308e-06 | +2.9277e-06 | -2.9277e-06 | +3.42% | 4.15% | 1.0088 | CHECK |
| curvature | kyy (SK1) | element at (37.5, 0.0805, 2.508) | +4.7553e-06 | +4.8625e-06 | +4.8625e-06 | +2.25% | 2.73% | 1.0083 | PASS |
| curvature | kxy (SK3) | element at (992.5, 1.044, 12.49) | -2.6507e-06 | -2.6684e-06 | -2.6684e-06 | -0.67% | 1.64% | 1.0086 | PASS |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (997.5, -63.37, 76.74) | +0.29852 | +0.30147 | +0.30147 | +0.99% | 1.14% | 1.0111 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (997.5, 23.87, 56.19) | +0.0018536 | +0.0018844 | -0.0018844 | +1.66% | 3.85% | 1.0068 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (982.5, 3.277, 22.26) | -0.0093615 | -0.0094035 | -0.0094035 | -0.45% | 0.81% | 1.0048 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (997.5, -63.37, 76.74) | +0.29269 | +0.29696 | +0.29696 | +1.46% | 1.14% | 1.0111 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (992.5, 0.0805, 2.508) | -0.0019815 | -0.0019541 | +0.0019541 | +1.38% | 5.59% | 1.0030 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (982.5, 3.277, 22.26) | -0.0094707 | -0.0095104 | -0.0095104 | -0.42% | 0.80% | 1.0048 | PASS |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (997.5, -63.37, 76.74) | +0.29269 | +0.29696 | +0.29696 | +1.46% | 1.14% | 1.0111 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (992.5, 0.0805, 2.508) | -0.0019815 | -0.0019541 | +0.0019541 | +1.38% | 5.59% | 1.0030 | PASS |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (982.5, 3.277, 22.26) | -0.0094707 | -0.0095104 | -0.0095104 | -0.42% | 0.80% | 1.0048 | PASS |
| flange ply 2 (0 deg) top | s1 (S11) | element at (997.5, -63.37, 76.74) | +0.28686 | +0.29244 | +0.29244 | +1.95% | 1.14% | 1.0111 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (992.5, 0.0805, 2.508) | -0.0022652 | -0.0023383 | +0.0023383 | -3.23% | 3.92% | 1.0065 | CHECK |
| flange ply 2 (0 deg) top | t12 (S12) | element at (982.5, 2.004, 17.41) | -0.0096806 | -0.0097204 | -0.0097263 | -0.41% | 0.80% | 1.0049 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (997.5, -63.37, 76.74) | +0.28686 | +0.29244 | +0.29244 | +1.95% | 1.14% | 1.0111 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (992.5, 0.0805, 2.508) | -0.0022652 | -0.0023383 | +0.0023383 | -3.23% | 3.92% | 1.0065 | CHECK |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (982.5, 2.004, 17.41) | -0.0096806 | -0.0097204 | -0.0097263 | -0.41% | 0.80% | 1.0049 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (992.5, -63.37, 76.74) | +0.28604 | +0.28893 | +0.28893 | +1.01% | 1.15% | 1.0112 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (992.5, -0.0805, 2.508) | +0.0025489 | +0.0027225 | +0.0027225 | +6.81% | 2.53% | 1.0086 | CHECK |
| flange ply 3 (0 deg) top | t12 (S12) | element at (987.5, 2.004, 17.41) | -0.0099246 | -0.0099823 | -0.0099823 | -0.58% | 0.80% | 1.0049 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | +0.047594 | +0.047924 | -0.047924 | +0.69% | 1.98% | 1.0089 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | +0.00081154 | +0.00088654 | -0.00088999 | +9.24% | 9.28% | 1.0361 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (927.5, 1.735e-16, -14.17) | +0.0012679 | +0.0012816 | +0.0012828 | +1.08% | 1.89% | 1.0114 | PASS |
| web ply 1 (0 deg) top | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | +0.031729 | +0.03195 | -0.03195 | +0.69% | 1.98% | 1.0089 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | +0.00054103 | +0.00059103 | -0.00059333 | +9.24% | 9.28% | 1.0361 | CHECK |
| web ply 1 (0 deg) top | t12 (S12) | element at (927.5, 1.735e-16, -14.17) | +0.00084524 | +0.00085441 | +0.00085523 | +1.08% | 1.89% | 1.0114 | PASS |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | +0.031729 | +0.03195 | -0.03195 | +0.69% | 1.98% | 1.0089 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | +0.00054103 | +0.00059103 | -0.00059333 | +9.24% | 9.28% | 1.0361 | CHECK |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (927.5, 1.735e-16, -14.17) | +0.00084524 | +0.00085441 | +0.00085523 | +1.08% | 1.89% | 1.0114 | PASS |
| web ply 2 (0 deg) top | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | +0.015865 | +0.015975 | -0.015975 | +0.69% | 1.98% | 1.0089 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | +0.00027051 | +0.00029551 | -0.00029666 |  | 9.28% | 1.0361 | PASS (~0) |
| web ply 2 (0 deg) top | t12 (S12) | element at (927.5, 1.735e-16, -14.17) | +0.00042262 | +0.00042721 | +0.00042761 | +1.08% | 1.89% | 1.0114 | PASS |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | +0.015865 | +0.015975 | -0.015975 | +0.69% | 1.98% | 1.0089 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | +0.00027051 | +0.00029551 | -0.00029666 |  | 9.28% | 1.0361 | PASS (~0) |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (927.5, 1.735e-16, -14.17) | +0.00042262 | +0.00042721 | +0.00042761 | +1.08% | 1.89% | 1.0114 | PASS |
| web ply 3 (0 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | +1.0073e-11 | -1.1085e-12 | -1.1085e-12 |  | 108.14% | -0.0811 | PASS (~0) |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | +1.0073e-11 | -1.1085e-12 | -1.1085e-12 |  | 108.14% | -0.0811 | PASS (~0) |
| web ply 4 (0 deg) top | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | -0.015865 | -0.015975 | +0.015975 | -0.69% | 1.98% | 1.0089 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | -0.00027051 | -0.00029551 | +0.00029666 |  | 9.28% | 1.0361 | PASS (~0) |
| web ply 4 (0 deg) top | t12 (S12) | element at (927.5, 1.735e-16, -14.17) | -0.00042262 | -0.00042721 | -0.00042761 | -1.08% | 1.89% | 1.0114 | PASS |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | -0.015865 | -0.015975 | +0.015975 | -0.69% | 1.98% | 1.0089 | PASS |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | -0.00027051 | -0.00029551 | +0.00029666 |  | 9.28% | 1.0361 | PASS (~0) |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (927.5, 1.735e-16, -14.17) | -0.00042262 | -0.00042721 | -0.00042761 | -1.08% | 1.89% | 1.0114 | PASS |
| web ply 5 (0 deg) top | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | -0.031729 | -0.03195 | +0.03195 | -0.69% | 1.98% | 1.0089 | PASS |
| web ply 5 (0 deg) top | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | -0.00054103 | -0.00059103 | +0.00059333 | -9.24% | 9.28% | 1.0361 | CHECK |
| web ply 5 (0 deg) top | t12 (S12) | element at (927.5, 1.735e-16, -14.17) | -0.00084524 | -0.00085441 | -0.00085523 | -1.08% | 1.89% | 1.0114 | PASS |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | -0.031729 | -0.03195 | +0.03195 | -0.69% | 1.98% | 1.0089 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | -0.00054103 | -0.00059103 | +0.00059333 | -9.24% | 9.28% | 1.0361 | CHECK |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (927.5, 1.735e-16, -14.17) | -0.00084524 | -0.00085441 | -0.00085523 | -1.08% | 1.89% | 1.0114 | PASS |
| web ply 6 (0 deg) top | s1 (S11) | element at (997.5, 8.675e-16, -2.833) | -0.047594 | -0.047924 | +0.047924 | -0.69% | 1.98% | 1.0089 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (982.5, 5.205e-16, -8.5) | -0.00081154 | -0.00088654 | +0.00088999 | -9.24% | 9.28% | 1.0361 | CHECK |
| web ply 6 (0 deg) top | t12 (S12) | element at (927.5, 1.735e-16, -14.17) | -0.0012679 | -0.0012816 | -0.0012828 | -1.08% | 1.89% | 1.0114 | PASS |
| section force (N/mm) | N11 (SF1) | element at (997.5, -63.37, 76.74) | +0.030426 | +0.030944 | +0.030944 | +1.70% | 1.14% | 1.0111 | PASS |
| section force (N/mm) | N22 (SF2) | element at (992.5, 0.0805, 2.508) | -0.00022296 | -0.00022535 | +0.00022535 | -1.08% | 6.28% | 1.0010 | PASS |
| section force (N/mm) | N12 (SF3) | element at (982.5, 2.004, 17.41) | -0.0010044 | -0.0010084 | -0.0010084 | -0.39% | 0.80% | 1.0049 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (997.5, 8.675e-16, -2.833) | -0.00034982 | -0.00035224 | +0.00035224 | -0.69% | 2.31% | 1.0089 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (982.5, 5.205e-16, -8.5) | -5.9648e-06 | -6.5161e-06 | +6.5414e-06 | -9.24% | 4.48% | 1.0128 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (927.5, 1.735e-16, -14.17) | -9.3188e-06 | -9.4199e-06 | -9.4289e-06 | -1.08% | 1.84% | 1.0108 | PASS |

**67/78 PASS, 11 CHECK.**

Pictures: `it020_L021_Y001_R014_torsion_along_x.png`, `it020_L021_Y001_R014_torsion_deformed.png`, `it020_L021_Y001_R014_torsion_fields.png`, `it020_L021_Y001_R014_torsion_parity.png`
