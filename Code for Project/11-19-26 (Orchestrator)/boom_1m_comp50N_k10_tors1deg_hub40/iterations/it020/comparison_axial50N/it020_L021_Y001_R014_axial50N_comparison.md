# it020_L021_Y001_R014_axial50N: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-19-26 (Orchestrator)\boom_1m_comp50N_k10_tors1deg_hub40\iterations\it020\results\it020_L021_Y001_R014_axial50N.npz`
- Abaqus results: `Code for Project\11-19-26 (Orchestrator)\boom_1m_comp50N_k10_tors1deg_hub40\iterations\it020\it020_L021_Y001_R014_axial50N_S4R_5mm_odb.npz` (ODB `it020_L021_Y001_R014_axial50N_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 9648 OpenSees shell nodes, 9648 Abaqus nodes; 9400 OpenSees facets, 9400 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 4e-06 mm, element centroids 2.44e-06 mm (element size 5 mm): **same mesh**
- laminates: flange: 8800 facets, [0/0/0]; web: 600 facets, [0/0/0/0/0/0]
- section points: 18 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (1000, -65.83, 77.22) | -0.0099009 | -0.0099034 | -0.0099034 | -0.02% | 0.02% | 1.0001 | PASS |
| displacement | uy | node at (985, -0.6433, 10.01) | +0.0002787 | +0.0002834 | -0.0002834 | +1.69% | 0.58% | 0.9981 | PASS |
| displacement | uz | node at (1000, 65.83, 77.22) | +0.019528 | +0.01956 | +0.01956 | +0.17% | 0.16% | 1.0016 | PASS |
| rotation | rx | node at (985, 0.161, 5.015) | +5.708e-05 | +5.8198e-05 | +5.8198e-05 | +1.96% | 9.89% | 1.0101 | CHECK |
| rotation | ry | node at (995, 0, -17) | -4.217e-05 | -4.0473e-05 | -5.1984e-05 | +4.02% | 2.12% | 1.0020 | CHECK |
| rotation | rz | node at (5, -0.6433, 10.01) | +3.7147e-05 | +3.7906e-05 | -3.7906e-05 | +2.04% | 6.31% | 1.0153 | PASS |
| displacement | |u| | node at (1000, 65.83, 77.22) | +0.021895 | +0.021925 | +0.021925 | +0.14% | 0.12% | 1.0012 | PASS |
| rigid end x0 | ux | reference point (3.4e-07 from the OpenSees node) | +0 | -5e-35 | -5e-35 |  | 5000000233505509483757729875059225810680325986628176135068060343792586226569326123042854865336043867394990295650881416158038009908240599858881474660481708476826586062914136207238039444711518375404898837084765158721511931419594185639397923641057359911071775309992820736.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (3.4e-07 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (3.4e-07 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (3.4e-07 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (3.4e-07 from the OpenSees node) | +0 | +4.2039e-45 | +4.2039e-45 |  | 420389539297445153351592498914949611354322916690714212790095953618441558241711901537990695753124422844364902224359231727331325658633260161749598732585256880859117728997400772356086009479140491580724022367373679876516947159707800103090840962657767990245720064.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (3.4e-07 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (3.4e-07 from the OpenSees node) | -0.0085681 | -0.0085684 | -0.0085684 | -0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | uy | reference point (3.4e-07 from the OpenSees node) | -8.5488e-13 | +7.4059e-14 | +7.4059e-14 |  | 108.66% | -0.0866 | PASS (~0) |
| rigid end xL | uz | reference point (3.4e-07 from the OpenSees node) | +0.019528 | +0.01956 | +0.01956 | +0.17% | 0.17% | 1.0017 | PASS |
| rigid end xL | rx | reference point (3.4e-07 from the OpenSees node) | +7.3613e-14 | -8.0251e-15 | -8.0251e-15 |  | 110.90% | -0.1090 | PASS (~0) |
| rigid end xL | ry | reference point (3.4e-07 from the OpenSees node) | -3.9056e-05 | -3.9121e-05 | -3.9121e-05 | -0.17% | 0.17% | 1.0017 | PASS |
| membrane strain | exx (SE1) | element at (97.5, -63.37, 76.74) | -9.8829e-06 | -9.8854e-06 | -9.8936e-06 | -0.03% | 0.03% | 1.0001 | PASS |
| membrane strain | eyy (SE2) | element at (982.5, 53.67, 74.21) | +3.2538e-06 | +3.2964e-06 | +3.2964e-06 | +1.31% | 0.40% | 1.0004 | PASS |
| membrane strain | gxy (SE3) | element at (997.5, 1.735e-16, -14.17) | +2.4525e-06 | +2.294e-06 | -2.294e-06 | -6.46% | 16.76% | 0.9715 | CHECK |
| curvature | kxx (SK2) | element at (2.5, 44.37, 70.46) | +7.1115e-06 | +7.2e-06 | +7.2e-06 | +1.24% | 5.20% | 1.0172 | PASS |
| curvature | kyy (SK1) | element at (987.5, 0.4022, 7.513) | -1.2235e-05 | -1.2897e-05 | -1.2897e-05 | -5.41% | 10.20% | 1.0129 | CHECK |
| curvature | kxy (SK3) | element at (992.5, -0.0805, 2.508) | -5.9198e-06 | -6.1218e-06 | +8.3284e-06 | -3.41% | 33.05% | 1.1298 | CHECK |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (997.5, 53.67, 74.21) | -2.2501 | -2.2542 | -2.2542 | -0.19% | 0.03% | 1.0001 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (2.5, 44.37, 70.46) | -0.017943 | -0.017929 | -0.017929 | +0.08% | 5.83% | 0.9908 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (997.5, -63.37, 76.74) | -0.010616 | -0.010934 | -0.010934 | -2.99% | 18.02% | 1.0228 | CHECK |
| flange ply 1 (0 deg) top | s1 (S11) | element at (2.5, -63.37, 76.74) | -2.2053 | -2.2049 | -2.2049 | +0.02% | 0.02% | 1.0001 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (997.5, 48.96, 72.48) | -0.017398 | -0.017461 | -0.017461 | -0.36% | 4.90% | 0.9896 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (997.5, -63.37, 76.74) | -0.0097727 | -0.0095758 | -0.0095758 | +2.01% | 16.66% | 0.9857 | CHECK |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (2.5, -63.37, 76.74) | -2.2053 | -2.2049 | -2.2049 | +0.02% | 0.02% | 1.0001 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (997.5, 48.96, 72.48) | -0.017398 | -0.017461 | -0.017461 | -0.36% | 4.90% | 0.9896 | PASS |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (997.5, -63.37, 76.74) | -0.0097727 | -0.0095758 | -0.0095758 | +2.01% | 16.66% | 0.9857 | CHECK |
| flange ply 2 (0 deg) top | s1 (S11) | element at (7.5, -58.48, 75.63) | -2.2001 | -2.207 | -2.207 | -0.31% | 0.03% | 1.0001 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (997.5, 48.96, 72.48) | -0.016892 | -0.017033 | -0.017033 | -0.83% | 4.03% | 0.9892 | PASS |
| flange ply 2 (0 deg) top | t12 (S12) | element at (997.5, -63.37, 76.74) | -0.0089291 | -0.0082175 | -0.0082175 | +7.97% | 16.83% | 0.9583 | CHECK |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (7.5, -58.48, 75.63) | -2.2001 | -2.207 | -2.207 | -0.31% | 0.03% | 1.0001 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (997.5, 48.96, 72.48) | -0.016892 | -0.017033 | -0.017033 | -0.83% | 4.03% | 0.9892 | PASS |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (997.5, -63.37, 76.74) | -0.0089291 | -0.0082175 | -0.0082175 | +7.97% | 16.83% | 0.9583 | CHECK |
| flange ply 3 (0 deg) top | s1 (S11) | element at (7.5, -58.48, 75.63) | -2.2277 | -2.2408 | -2.2408 | -0.59% | 0.04% | 1.0001 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (997.5, 48.96, 72.48) | -0.016387 | -0.016605 | -0.016605 | -1.33% | 3.45% | 0.9899 | PASS |
| flange ply 3 (0 deg) top | t12 (S12) | element at (997.5, -63.37, 76.74) | -0.0080854 | -0.0068591 | -0.0068591 | +15.17% | 18.31% | 0.9445 | CHECK |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (967.5, 8.675e-16, -2.833) | -1.5049 | -1.5044 | -1.5044 | +0.03% | 0.06% | 0.9995 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.012064 | -0.011712 | -0.01174 | +2.92% | 6.73% | 0.9727 | PASS |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.011428 | +0.01069 | -0.01069 | -6.46% | 17.12% | 0.9732 | CHECK |
| web ply 1 (0 deg) top | s1 (S11) | element at (967.5, 8.675e-16, -2.833) | -1.5049 | -1.5044 | -1.5044 | +0.03% | 0.06% | 0.9995 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.012064 | -0.011712 | -0.01174 | +2.92% | 6.73% | 0.9727 | PASS |
| web ply 1 (0 deg) top | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.011428 | +0.01069 | -0.01069 | -6.46% | 17.12% | 0.9732 | CHECK |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (967.5, 8.675e-16, -2.833) | -1.5049 | -1.5044 | -1.5044 | +0.03% | 0.06% | 0.9995 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (2.5, 8.675e-16, -2.833) | -0.012064 | -0.011712 | -0.01174 | +2.92% | 6.73% | 0.9727 | PASS |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.011428 | +0.01069 | -0.01069 | -6.46% | 17.12% | 0.9732 | CHECK |
| web ply 2 (0 deg) top | s1 (S11) | element at (967.5, 8.675e-16, -2.833) | -1.5049 | -1.5044 | -1.5044 | +0.03% | 0.06% | 0.9995 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (997.5, 8.675e-16, -2.833) | -0.012064 | -0.011712 | -0.01174 | +2.92% | 6.73% | 0.9727 | PASS |
| web ply 2 (0 deg) top | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.011428 | +0.01069 | -0.01069 | -6.46% | 17.12% | 0.9732 | CHECK |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (967.5, 8.675e-16, -2.833) | -1.5049 | -1.5044 | -1.5044 | +0.03% | 0.06% | 0.9995 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (997.5, 8.675e-16, -2.833) | -0.012064 | -0.011712 | -0.01174 | +2.92% | 6.73% | 0.9727 | PASS |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.011428 | +0.01069 | -0.01069 | -6.46% | 17.12% | 0.9732 | CHECK |
| web ply 3 (0 deg) top | s1 (S11) | element at (967.5, 8.675e-16, -2.833) | -1.5049 | -1.5044 | -1.5044 | +0.03% | 0.06% | 0.9995 | PASS |
| web ply 3 (0 deg) top | s2 (S22) | element at (997.5, 8.675e-16, -2.833) | -0.012064 | -0.011712 | -0.01174 | +2.92% | 6.73% | 0.9727 | PASS |
| web ply 3 (0 deg) top | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.011428 | +0.01069 | -0.01069 | -6.46% | 17.12% | 0.9732 | CHECK |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (967.5, 8.675e-16, -2.833) | -1.5049 | -1.5044 | -1.5044 | +0.03% | 0.06% | 0.9995 | PASS |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (997.5, 8.675e-16, -2.833) | -0.012064 | -0.011712 | -0.01174 | +2.92% | 6.73% | 0.9727 | PASS |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.011428 | +0.01069 | -0.01069 | -6.46% | 17.12% | 0.9732 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (967.5, 8.675e-16, -2.833) | -1.5049 | -1.5044 | -1.5044 | +0.03% | 0.06% | 0.9995 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (997.5, 8.675e-16, -2.833) | -0.012064 | -0.011712 | -0.01174 | +2.92% | 6.73% | 0.9727 | PASS |
| web ply 4 (0 deg) top | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.011428 | +0.01069 | -0.01069 | -6.46% | 17.12% | 0.9732 | CHECK |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (967.5, 8.675e-16, -2.833) | -1.5049 | -1.5044 | -1.5044 | +0.03% | 0.06% | 0.9995 | PASS |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (997.5, 8.675e-16, -2.833) | -0.012064 | -0.011712 | -0.01174 | +2.92% | 6.73% | 0.9727 | PASS |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.011428 | +0.01069 | -0.01069 | -6.46% | 17.12% | 0.9732 | CHECK |
| web ply 5 (0 deg) top | s1 (S11) | element at (967.5, 8.675e-16, -2.833) | -1.5049 | -1.5044 | -1.5044 | +0.03% | 0.06% | 0.9995 | PASS |
| web ply 5 (0 deg) top | s2 (S22) | element at (997.5, 8.675e-16, -2.833) | -0.012064 | -0.011712 | -0.01174 | +2.92% | 6.73% | 0.9727 | PASS |
| web ply 5 (0 deg) top | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.011428 | +0.01069 | -0.01069 | -6.46% | 17.12% | 0.9732 | CHECK |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (967.5, 8.675e-16, -2.833) | -1.5049 | -1.5044 | -1.5044 | +0.03% | 0.06% | 0.9995 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (997.5, 8.675e-16, -2.833) | -0.012064 | -0.011712 | -0.01174 | +2.92% | 6.73% | 0.9727 | PASS |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.011428 | +0.01069 | -0.01069 | -6.46% | 17.12% | 0.9732 | CHECK |
| web ply 6 (0 deg) top | s1 (S11) | element at (967.5, 8.675e-16, -2.833) | -1.5049 | -1.5044 | -1.5044 | +0.03% | 0.06% | 0.9995 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (997.5, 8.675e-16, -2.833) | -0.012064 | -0.011712 | -0.01174 | +2.92% | 6.73% | 0.9727 | PASS |
| web ply 6 (0 deg) top | t12 (S12) | element at (997.5, 1.735e-16, -14.17) | +0.011428 | +0.01069 | -0.01069 | -6.46% | 17.12% | 0.9732 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (967.5, 8.675e-16, -2.833) | -0.31602 | -0.31592 | -0.31592 | +0.03% | 0.03% | 1.0000 | PASS |
| section force (N/mm) | N22 (SF2) | element at (997.5, 8.675e-16, -2.833) | -0.0025334 | -0.0024595 | -0.0024655 | +2.92% | 4.80% | 0.9872 | PASS |
| section force (N/mm) | N12 (SF3) | element at (997.5, 1.735e-16, -14.17) | +0.0024 | +0.0022449 | -0.0022449 | -6.46% | 16.95% | 0.9724 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (2.5, 44.37, 70.46) | +0.00015278 | +0.00015476 | +0.00015476 | +1.29% | 5.23% | 1.0172 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (987.5, 0.4022, 7.513) | -8.8694e-06 | -9.355e-06 | -9.355e-06 | -5.48% | 10.16% | 1.0135 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (992.5, -0.0805, 2.508) | -2.6612e-06 | -2.752e-06 | +3.744e-06 |  | 33.05% | 1.1298 | PASS (~0) |

**59/84 PASS, 25 CHECK.**

Pictures: `it020_L021_Y001_R014_axial50N_along_x.png`, `it020_L021_Y001_R014_axial50N_deformed.png`, `it020_L021_Y001_R014_axial50N_fields.png`, `it020_L021_Y001_R014_axial50N_parity.png`
