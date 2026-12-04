# it001_L038_Y005_R014: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-07-26 (Orchestrator)\boom_1m_buck500N_opp1cm_hub50\iterations\it001\results\it001_L038_Y005_R014.npz`
- Abaqus results: `Code for Project\11-07-26 (Orchestrator)\boom_1m_buck500N_opp1cm_hub50\iterations\it001\it001_L038_Y005_R014_S4R_5mm_odb.npz` (ODB `it001_L038_Y005_R014_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 9648 OpenSees shell nodes, 9648 Abaqus nodes; 9400 OpenSees facets, 9400 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 4e-06 mm, element centroids 2.44e-06 mm (element size 5 mm): **same mesh**
- section points per ply: 1

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (960, 0, -17) | -0.73314 | -0.73447 | -0.73447 | -0.18% | 0.18% | 1.0018 | PASS |
| displacement | uy | node at (185, 3.992, 24.67) | -0.093896 | -0.093254 | -0.093254 | +0.68% | 0.92% | 0.9956 | PASS |
| displacement | uz | node at (1000, -65.83, 77.22) | -9.351 | -9.3668 | -9.3668 | -0.17% | 0.17% | 1.0017 | PASS |
| rotation | rx | node at (135, 0.6433, 10.01) | +0.0066621 | +0.0065795 | +0.0065805 | -1.24% | 1.77% | 0.9923 | PASS |
| rotation | ry | node at (995, 51.29, 73.42) | +0.01461 | +0.014581 | +0.014581 | -0.20% | 0.47% | 1.0016 | PASS |
| rotation | rz | node at (5, 0.6433, 10.01) | -0.003315 | -0.0033045 | -0.0033045 | +0.32% | 10.76% | 0.9888 | CHECK |
| displacement | |u| | node at (1000, 0, -17) | +9.3795 | +9.3954 | +9.3954 | +0.17% | 0.17% | 1.0017 | PASS |
| rigid end x0 | ux | reference point (3.4e-07 from the OpenSees node) | +0 | -4.4304e-35 | -4.4304e-35 |  | 4430351538499701731813232650398010507067469096514382224582325253016363588292889622721910490083024631879724923384216743576817962580795094250994056072458982675547130426796008077631606479390753494234214822181116520270844641506218759430412543366057874428060547664953999360.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (3.4e-07 from the OpenSees node) | +0 | -3.1627e-37 | -3.1627e-37 |  | 31627364633827233978017978885578328364462465053436803767697344928807979440255610994724581392473179651135064495170727943322281505163761597861459276451276392069741293879631312977928180322167900920521185240187770323337973809352963947647277348064578383645230630684327936.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (3.4e-07 from the OpenSees node) | +0 | -4.9936e-35 | -4.9936e-35 |  | 4993582080267768197611458564826772631406537357547911540161532382939049718860789899787538115945618722208043483430541322840383772754010263298503488265112931238878640951256892196824057558705372529624472048242361174660702805875451825156646035886532145059883066600827387904.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (3.4e-07 from the OpenSees node) | +0 | +6.5799e-36 | +6.5799e-36 |  | 657994442309795214415555401212669352961618681901180368701661578556267453381733309135229284622807044188951178321178292926009308778148247004037872546145210896451824226543291206255893067860242604103078963518363477394163206558578594447964583298757941409786297063303020544.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (3.4e-07 from the OpenSees node) | +0 | +4.8509e-32 | +4.8509e-32 |  | 4850905778445815979139467526181115386871652612234334775782226820418944498818538557652278167728767280163149354149504927782970028782765962406210257840803254550726808915363008426399371398154019626909646132622131051925478357235079768812617607391418406330649657266188681478144.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (3.4e-07 from the OpenSees node) | +0 | -2.8082e-33 | -2.8082e-33 |  | 280824075942208257118712261692258766133223633448876793154160600589530319910131357241102136182624604003915353742697238380879870174982774986579351157249789676831044923332516653486968693002686027582720346393993809074263223032311267829679146481141055037569946045884227649536.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (3.4e-07 from the OpenSees node) | +0.049827 | +0.049914 | +0.049914 | +0.18% | 0.18% | 1.0018 | PASS |
| rigid end xL | uy | reference point (3.4e-07 from the OpenSees node) | -1.3911e-09 | +9.3933e-16 | +9.3933e-16 |  | 100.00% | -0.0000 | PASS (~0) |
| rigid end xL | uz | reference point (3.4e-07 from the OpenSees node) | -9.351 | -9.3668 | -9.3668 | -0.17% | 0.17% | 1.0017 | PASS |
| rigid end xL | rx | reference point (3.4e-07 from the OpenSees node) | +1.5884e-10 | +5.0045e-16 | +5.0045e-16 |  | 100.00% | 0.0000 | PASS (~0) |
| rigid end xL | ry | reference point (3.4e-07 from the OpenSees node) | +0.012989 | +0.013012 | +0.013012 | +0.18% | 0.18% | 1.0018 | PASS |
| membrane strain | exx (SE1) | element at (2.5, 1.735e-16, -14.17) | -0.0014751 | -0.0014847 | -0.0014847 | -0.65% | 0.19% | 1.0018 | PASS |
| membrane strain | eyy (SE2) | element at (7.5, 1.735e-16, -14.17) | +6.2564e-05 | +6.5254e-05 | +6.5254e-05 | +4.30% | 1.27% | 1.0031 | CHECK |
| membrane strain | gxy (SE3) | element at (7.5, -11.39, 40.56) | -0.00069447 | -0.00068868 | +0.00069227 | +0.83% | 0.29% | 1.0006 | PASS |
| curvature | kxx (SK1) | element at (2.5, -1.044, 12.49) | +0.0005681 | +9.402e-05 | +0.0012786 | -83.45% | 687.43% | 0.2410 | CHECK |
| curvature | kyy (SK2) | element at (62.5, 0.0805, 2.508) | +0.0013032 | -1.9814e-06 | +0.00056359 | -100.15% | 100.53% | 0.0050 | CHECK |
| curvature | kxy (SK3) | element at (7.5, 0.4022, 7.513) | -0.00045508 | -0.00046282 | -0.00046282 | -1.70% | 8.86% | 1.0085 | PASS |
| ply 1 (0 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -188.33 | -189.54 | -189.54 | -0.64% | 0.19% | 1.0018 | PASS |
| ply 1 (0 deg) bottom | s2 (S22) | element at (2.5, 1.735e-16, -14.17) | -2.8194 | -2.7809 | -2.7809 | +1.37% | 0.35% | 1.0013 | PASS |
| ply 1 (0 deg) bottom | t12 (S12) | element at (497.5, -8.922, 36.19) | -3.599 | -3.6014 | +3.6014 | -0.07% | 0.29% | 1.0006 | PASS |
| ply 1 (0 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -188.33 | -189.54 | -189.54 | -0.64% | 0.38% | 1.0024 | PASS |
| ply 1 (0 deg) top | s2 (S22) | element at (2.5, 1.735e-16, -14.17) | -2.8194 | -2.7809 | -2.7809 | +1.37% | 6.67% | 1.0043 | PASS |
| ply 1 (0 deg) top | t12 (S12) | element at (7.5, -11.39, 40.56) | -3.6043 | -3.5594 | +3.6014 | +1.25% | 0.41% | 1.0004 | PASS |
| ply 2 (90 deg) bottom | s1 (S11) | element at (12.5, -0.4022, 7.513) | +5.2418 | -101.6 | +121.97 | -2038.24% | 3408.47% | -30.1375 | CHECK |
| ply 2 (90 deg) bottom | s2 (S22) | element at (2.5, 63.37, 76.74) | +5.5996 | +1.8157 | +1.8157 | -67.57% | 68.96% | 0.3114 | CHECK |
| ply 2 (90 deg) bottom | t12 (S12) | element at (7.5, -11.39, 40.56) | +3.6043 | -3.6029 | +3.6241 | -199.96% | 200.12% | -1.0012 | CHECK (sign convention?) |
| ply 2 (90 deg) top | s1 (S11) | element at (62.5, 0.0805, 2.508) | +5.9986 | -114.02 | +121.97 | -2000.85% | 3420.12% | -30.2641 | CHECK |
| ply 2 (90 deg) top | s2 (S22) | element at (2.5, 63.37, 76.74) | +5.5516 | +1.8157 | +1.8157 | -67.29% | 68.90% | 0.3119 | CHECK |
| ply 2 (90 deg) top | t12 (S12) | element at (7.5, -11.39, 40.56) | +3.6182 | -3.6029 | +3.6241 | -199.58% | 200.09% | -1.0009 | CHECK (sign convention?) |
| ply 3 (0 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -188.33 | -189.54 | -189.54 | -0.64% | 0.20% | 1.0018 | PASS |
| ply 3 (0 deg) bottom | s2 (S22) | element at (2.5, 1.735e-16, -14.17) | -2.8194 | -2.7809 | -2.7809 | +1.37% | 0.22% | 1.0015 | PASS |
| ply 3 (0 deg) bottom | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -1.8705 | -1.7031 | -1.9724 | +8.95% | 2.05% | 0.9955 | CHECK |
| ply 3 (0 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -188.33 | -189.54 | -189.54 | -0.64% | 0.20% | 1.0018 | PASS |
| ply 3 (0 deg) top | s2 (S22) | element at (2.5, 1.735e-16, -14.17) | -2.8194 | -2.7809 | -2.7809 | +1.37% | 0.22% | 1.0015 | PASS |
| ply 3 (0 deg) top | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -1.8705 | -1.7031 | -1.9724 | +8.95% | 2.05% | 0.9955 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (2.5, 1.735e-16, -14.17) | -13.482 | -27.135 | -27.135 | -101.27% | 46.36% | 1.2155 | CHECK |
| section force (N/mm) | N22 (SF2) | element at (2.5, 5.205e-16, -8.5) | -0.17655 | -0.36421 | -0.36421 | -106.30% | 35.51% | 1.1140 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (7.5, -11.39, 40.56) | -0.37918 | -0.37602 | -0.4142 | +0.83% | 11.10% | 1.0131 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (2.5, -1.044, 12.49) | +0.0067636 | +0.0067168 | +0.0067168 | -0.69% | 7.46% | 0.9967 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (62.5, -0.0805, 2.508) | +0.0013004 | +0.0012758 | +0.0012758 | -1.89% | 2.38% | 0.9847 | PASS |
| section moment (N mm/mm) | M12 (SM3) | element at (7.5, 0.4022, 7.513) | -0.00022828 | -0.00023217 | -0.00023217 |  | 8.86% | 1.0085 | PASS (~0) |

**33/48 PASS, 15 CHECK.**

Pictures: `it001_L038_Y005_R014_along_x.png`, `it001_L038_Y005_R014_deformed.png`, `it001_L038_Y005_R014_fields.png`, `it001_L038_Y005_R014_parity.png`
