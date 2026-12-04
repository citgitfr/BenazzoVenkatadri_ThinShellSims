# it035_L028_Y001_S035: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\12-03-26 (Orchestrator)\trac_1m_comp25N_k1_hub35\iterations\it035\results\it035_L028_Y001_S035.npz`
- Abaqus results: `Code for Project\12-03-26 (Orchestrator)\trac_1m_comp25N_k1_hub35\iterations\it035\it035_L028_Y001_S035_S4R_3p1mm_odb.npz` (ODB `it035_L028_Y001_S035_S4R_3p1mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 8424 OpenSees shell nodes, 8424 Abaqus nodes; 8075 OpenSees facets, 8075 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 3.04e-05 mm, element centroids 1.64e-05 mm (element size 3.1 mm): **same mesh**
- laminates: flange: 7106 facets, [0/0/0]; web: 969 facets, [0/0/0/0/0/0]
- section points: 18 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (972.1, 0, -8) | -0.14525 | -0.14601 | -0.14601 | -0.52% | 0.51% | 1.0051 | PASS |
| displacement | uy | node at (89.78, 8.391, 31.31) | +0.045358 | +0.044337 | +0.044355 | -2.25% | 4.02% | 0.9640 | PASS |
| displacement | uz | node at (1000, 8.391, 31.31) | -4.9999 | -5.0246 | -5.0246 | -0.50% | 0.50% | 1.0050 | PASS |
| rotation | rx | node at (89.78, 5.66, 26.02) | -0.003077 | -0.0030011 | -0.0030031 | +2.47% | 4.03% | 0.9654 | PASS |
| rotation | ry | node at (978.3, 8.391, 31.31) | +0.0078157 | +0.0078187 | +0.0078214 | +0.04% | 0.56% | 1.0049 | PASS |
| rotation | rz | node at (18.58, 8.391, 31.31) | +0.0010376 | +0.0010216 | +0.0010216 | -1.53% | 4.92% | 0.9865 | PASS |
| displacement | |u| | node at (1000, 0, -8) | +5.002 | +5.0267 | +5.0267 | +0.50% | 0.50% | 1.0050 | PASS |
| rigid end x0 | ux | reference point (3.7e-07 from the OpenSees node) | +0 | -2.5813e-35 | -2.5813e-35 |  | 2581306099304381548846434951459114552330206468434117630691381914987267862068390899182993630658033744155872686467148718678676572366956888600787299726470417194947936322779718123963313984278948273348275034726919703957077015811745194210015322330154557818801788743988543488.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (3.7e-07 from the OpenSees node) | +0 | -8.1237e-38 | -8.1237e-38 |  | 8123729090090533471835084613826929386165622451609008526892816128244211000588464742294243911703787059453181761751147071083669134266774585815389430710654859535294793338455181130145005177566404869993700593326188840212294811402203797463131781221996897677652603338489856.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (3.7e-07 from the OpenSees node) | +0 | -4.847e-36 | -4.847e-36 |  | 484698601045502476845959840138788235887263214251785877654704378764779786207494869221260088732374459775817665935530761143656293385439112127899055159573613291291581762654577653659997941579658105329519064374777899459744123951734354945329851409487493583884901077238153216.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (3.7e-07 from the OpenSees node) | +0 | +1.5764e-37 | +1.5764e-37 |  | 15764153702951749880538513253072798123942101992898348728360480359660723960410843910345199049970923788756046712393118386710423418646084728922658135788256282436628306674827652512134930782211110434143029171846880508992915803791291021278862005492654740030368373488484352.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (3.7e-07 from the OpenSees node) | +0 | +4.5768e-33 | +4.5768e-33 |  | 457675088807009741752151399859809305192317136202896548904213117056278055198735272524865109057298384766822799245811625293512809683405256411861785809491605664549062999070755876672006574852359197482604850679135807994845949739052114944734347610252679219285314069879928651776.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (3.7e-07 from the OpenSees node) | +0 | -1.9827e-34 | -1.9827e-34 |  | 19826847401903553027194308702179974618254179864269848990411800628862733337257864856831164019214588090574721849776312467955134737700810002513839064550853062685373045262427209752735948339459731963789313152110072474681826739386400901633890161434484237121512438641899601920.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (3.7e-07 from the OpenSees node) | +0.010992 | +0.011048 | +0.011048 | +0.51% | 0.51% | 1.0051 | PASS |
| rigid end xL | uy | reference point (3.7e-07 from the OpenSees node) | +1.335e-09 | -4.3573e-13 | -4.3573e-13 |  | 100.03% | -0.0003 | PASS (~0) |
| rigid end xL | uz | reference point (3.7e-07 from the OpenSees node) | -4.9999 | -5.0246 | -5.0246 | -0.50% | 0.50% | 1.0050 | PASS |
| rigid end xL | rx | reference point (3.7e-07 from the OpenSees node) | -3.2683e-10 | +9.2803e-14 | +9.2803e-14 |  | 100.03% | -0.0003 | PASS (~0) |
| rigid end xL | ry | reference point (3.7e-07 from the OpenSees node) | +0.0072117 | +0.0072483 | +0.0072483 | +0.51% | 0.51% | 1.0051 | PASS |
| membrane strain | exx (SE1) | element at (1.548, 8.164e-17, -6.667) | -0.0002856 | -0.00028886 | -0.00028886 | -1.14% | 0.52% | 1.0051 | PASS |
| membrane strain | eyy (SE2) | element at (17.03, 8.164e-17, -6.667) | +8.0643e-05 | +8.2178e-05 | +8.2544e-05 | +1.90% | 0.97% | 1.0058 | PASS |
| membrane strain | gxy (SE3) | element at (320.4, 1.449, 13.31) | +0.00023489 | +0.00023525 | +0.00023525 | +0.15% | 0.58% | 1.0011 | PASS |
| curvature | kxx (SK2) | element at (1.548, 5.073, 24.65) | -0.00025339 | -0.00025153 | -0.00025203 | +0.73% | 5.50% | 0.9884 | PASS |
| curvature | kyy (SK1) | element at (32.51, -0.03547, 1.49) | +0.00048301 | +0.0004749 | +0.0004749 | -1.68% | 3.67% | 0.9776 | PASS |
| curvature | kxy (SK3) | element at (7.74, 2.151, 16.21) | +0.00018784 | +0.00019284 | -0.00019381 | +2.66% | 6.86% | 1.0009 | PASS |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (1.548, -7.677, 30.01) | +84.674 | +85.011 | +85.011 | +0.40% | 0.52% | 1.0051 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (1.548, 6.311, 27.36) | +0.38733 | +0.41383 | +0.41383 | +6.84% | 5.00% | 0.9776 | CHECK |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (311.1, -1.449, 13.31) | -0.90019 | -0.90153 | +0.90154 | -0.15% | 0.40% | 1.0013 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (1.548, -7.677, 30.01) | +82.726 | +83.318 | +83.318 | +0.71% | 0.52% | 1.0051 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (1.548, 6.311, 27.36) | +0.37393 | +0.39765 | +0.39765 | +6.34% | 6.52% | 0.9818 | CHECK |
| flange ply 1 (0 deg) top | t12 (S12) | element at (317.3, 1.449, 13.31) | +0.89981 | +0.90117 | +0.90118 | +0.15% | 0.39% | 1.0013 | PASS |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (1.548, -7.677, 30.01) | +82.726 | +83.318 | +83.318 | +0.71% | 0.52% | 1.0051 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (1.548, 6.311, 27.36) | +0.37393 | +0.39765 | +0.39765 | +6.34% | 6.52% | 0.9818 | CHECK |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (317.3, 1.449, 13.31) | +0.89981 | +0.90117 | +0.90118 | +0.15% | 0.39% | 1.0013 | PASS |
| flange ply 2 (0 deg) top | s1 (S11) | element at (1.548, -7.677, 30.01) | +80.779 | +81.625 | +81.625 | +1.05% | 0.52% | 1.0051 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (1.548, -6.311, 27.36) | +0.36053 | +0.38146 | +0.38146 | +5.81% | 5.08% | 0.9859 | CHECK |
| flange ply 2 (0 deg) top | t12 (S12) | element at (320.4, 1.449, 13.31) | +0.89943 | +0.90083 | +0.90083 | +0.16% | 0.39% | 1.0013 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (1.548, -7.677, 30.01) | +80.779 | +81.625 | +81.625 | +1.05% | 0.52% | 1.0051 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (1.548, -6.311, 27.36) | +0.36053 | +0.38146 | +0.38146 | +5.81% | 5.08% | 0.9859 | CHECK |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (320.4, 1.449, 13.31) | +0.89943 | +0.90083 | +0.90083 | +0.16% | 0.39% | 1.0013 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (10.84, -7.677, 30.01) | +79.98 | +80.295 | +80.295 | +0.39% | 0.52% | 1.0051 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (1.548, -6.311, 27.36) | +0.34713 | +0.36528 | +0.36528 | +5.23% | 3.56% | 0.9807 | CHECK |
| flange ply 3 (0 deg) top | t12 (S12) | element at (326.6, 1.449, 13.31) | +0.89906 | +0.90048 | +0.90049 | +0.16% | 0.39% | 1.0013 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (1.548, 8.164e-17, -6.667) | -88.628 | -89.622 | -89.622 | -1.12% | 0.52% | 1.0051 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (1.548, 2.449e-16, -4) | -0.35461 | -0.38156 | -0.38156 | -7.60% | 10.26% | 0.9682 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (1.548, 8.164e-17, -6.667) | -0.81348 | -0.75604 | -0.76124 | +7.06% | 2.30% | 0.9968 | CHECK |
| web ply 1 (0 deg) top | s1 (S11) | element at (1.548, 8.164e-17, -6.667) | -88.628 | -89.622 | -89.622 | -1.12% | 0.52% | 1.0051 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (1.548, 2.449e-16, -4) | -0.35461 | -0.38156 | -0.38156 | -7.60% | 10.26% | 0.9682 | CHECK |
| web ply 1 (0 deg) top | t12 (S12) | element at (1.548, 8.164e-17, -6.667) | -0.81348 | -0.75604 | -0.76124 | +7.06% | 2.30% | 0.9968 | CHECK |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (1.548, 8.164e-17, -6.667) | -88.628 | -89.622 | -89.622 | -1.12% | 0.52% | 1.0051 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (1.548, 2.449e-16, -4) | -0.35461 | -0.38156 | -0.38156 | -7.60% | 10.26% | 0.9682 | CHECK |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (1.548, 8.164e-17, -6.667) | -0.81348 | -0.75604 | -0.76124 | +7.06% | 2.30% | 0.9968 | CHECK |
| web ply 2 (0 deg) top | s1 (S11) | element at (1.548, 8.164e-17, -6.667) | -88.628 | -89.622 | -89.622 | -1.12% | 0.52% | 1.0051 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (1.548, 2.449e-16, -4) | -0.35461 | -0.38156 | -0.38156 | -7.60% | 10.26% | 0.9682 | CHECK |
| web ply 2 (0 deg) top | t12 (S12) | element at (1.548, 8.164e-17, -6.667) | -0.81348 | -0.75604 | -0.76124 | +7.06% | 2.30% | 0.9968 | CHECK |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (1.548, 8.164e-17, -6.667) | -88.628 | -89.622 | -89.622 | -1.12% | 0.52% | 1.0051 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (1.548, 2.449e-16, -4) | -0.35461 | -0.38156 | -0.38156 | -7.60% | 10.26% | 0.9682 | CHECK |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (1.548, 8.164e-17, -6.667) | -0.81348 | -0.75604 | -0.76124 | +7.06% | 2.30% | 0.9968 | CHECK |
| web ply 3 (0 deg) top | s1 (S11) | element at (1.548, 8.164e-17, -6.667) | -88.628 | -89.622 | -89.622 | -1.12% | 0.52% | 1.0051 | PASS |
| web ply 3 (0 deg) top | s2 (S22) | element at (1.548, 2.449e-16, -4) | -0.35461 | -0.38156 | -0.38156 | -7.60% | 10.26% | 0.9682 | CHECK |
| web ply 3 (0 deg) top | t12 (S12) | element at (1.548, 8.164e-17, -6.667) | -0.81348 | -0.75604 | -0.76124 | +7.06% | 2.30% | 0.9968 | CHECK |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (1.548, 8.164e-17, -6.667) | -88.628 | -89.622 | -89.622 | -1.12% | 0.52% | 1.0051 | PASS |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (1.548, 2.449e-16, -4) | -0.35461 | -0.38156 | -0.38156 | -7.60% | 10.26% | 0.9682 | CHECK |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (1.548, 8.164e-17, -6.667) | -0.81348 | -0.75604 | -0.76124 | +7.06% | 2.30% | 0.9968 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (1.548, 8.164e-17, -6.667) | -88.628 | -89.622 | -89.622 | -1.12% | 0.52% | 1.0051 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (1.548, 2.449e-16, -4) | -0.35461 | -0.38156 | -0.38156 | -7.60% | 10.26% | 0.9682 | CHECK |
| web ply 4 (0 deg) top | t12 (S12) | element at (1.548, 8.164e-17, -6.667) | -0.81348 | -0.75604 | -0.76124 | +7.06% | 2.30% | 0.9968 | CHECK |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (1.548, 8.164e-17, -6.667) | -88.628 | -89.622 | -89.622 | -1.12% | 0.52% | 1.0051 | PASS |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (1.548, 2.449e-16, -4) | -0.35461 | -0.38156 | -0.38156 | -7.60% | 10.26% | 0.9682 | CHECK |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (1.548, 8.164e-17, -6.667) | -0.81348 | -0.75604 | -0.76124 | +7.06% | 2.30% | 0.9968 | CHECK |
| web ply 5 (0 deg) top | s1 (S11) | element at (1.548, 8.164e-17, -6.667) | -88.628 | -89.622 | -89.622 | -1.12% | 0.52% | 1.0051 | PASS |
| web ply 5 (0 deg) top | s2 (S22) | element at (1.548, 2.449e-16, -4) | -0.35461 | -0.38156 | -0.38156 | -7.60% | 10.26% | 0.9682 | CHECK |
| web ply 5 (0 deg) top | t12 (S12) | element at (1.548, 8.164e-17, -6.667) | -0.81348 | -0.75604 | -0.76124 | +7.06% | 2.30% | 0.9968 | CHECK |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (1.548, 8.164e-17, -6.667) | -88.628 | -89.622 | -89.622 | -1.12% | 0.52% | 1.0051 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (1.548, 2.449e-16, -4) | -0.35461 | -0.38156 | -0.38156 | -7.60% | 10.26% | 0.9682 | CHECK |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (1.548, 8.164e-17, -6.667) | -0.81348 | -0.75604 | -0.76124 | +7.06% | 2.30% | 0.9968 | CHECK |
| web ply 6 (0 deg) top | s1 (S11) | element at (1.548, 8.164e-17, -6.667) | -88.628 | -89.622 | -89.622 | -1.12% | 0.52% | 1.0051 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (1.548, 2.449e-16, -4) | -0.35461 | -0.38156 | -0.38156 | -7.60% | 10.26% | 0.9682 | CHECK |
| web ply 6 (0 deg) top | t12 (S12) | element at (1.548, 8.164e-17, -6.667) | -0.81348 | -0.75604 | -0.76124 | +7.06% | 2.30% | 0.9968 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (1.548, 8.164e-17, -6.667) | -18.612 | -18.821 | -18.821 | -1.12% | 0.52% | 1.0051 | PASS |
| section force (N/mm) | N22 (SF2) | element at (1.548, 2.449e-16, -4) | -0.074469 | -0.080127 | -0.080127 | -7.60% | 8.67% | 0.9781 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (1.548, 8.164e-17, -6.667) | -0.17083 | -0.15877 | -0.15986 | +7.06% | 0.91% | 1.0007 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (1.548, 5.073, 24.65) | -0.0075907 | -0.0075355 | -0.0075504 | +0.73% | 5.52% | 0.9882 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (32.51, -0.03547, 1.49) | +0.00031873 | +0.00031339 | +0.00031339 |  | 3.70% | 0.9776 | PASS (~0) |
| section moment (N mm/mm) | M12 (SM3) | element at (7.74, 2.151, 16.21) | +6.9401e-05 | +7.1249e-05 | -7.1607e-05 |  | 6.86% | 1.0009 | PASS (~0) |

**52/84 PASS, 32 CHECK.**

Pictures: `it035_L028_Y001_S035_along_x.png`, `it035_L028_Y001_S035_comparison_along_x.png`, `it035_L028_Y001_S035_comparison_deformed.png`, `it035_L028_Y001_S035_comparison_fields.png`, `it035_L028_Y001_S035_comparison_parity.png`, `it035_L028_Y001_S035_deformed.png`, `it035_L028_Y001_S035_fields.png`, `it035_L028_Y001_S035_parity.png`
