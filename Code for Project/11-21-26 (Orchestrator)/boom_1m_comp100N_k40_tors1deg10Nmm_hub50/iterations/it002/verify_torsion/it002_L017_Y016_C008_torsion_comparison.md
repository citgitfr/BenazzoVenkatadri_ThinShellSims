# it002_L017_Y016_C008_torsion: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-21-26 (Orchestrator)\boom_1m_comp100N_k40_tors1deg10Nmm_hub50\iterations\it002\results\it002_L017_Y016_C008_torsion.npz`
- Abaqus results: `Code for Project\11-21-26 (Orchestrator)\boom_1m_comp100N_k40_tors1deg10Nmm_hub50\iterations\it002\it002_L017_Y016_C008_torsion_S4R_4p5mm_odb.npz` (ODB `it002_L017_Y016_C008_torsion_S4R_4p5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 23192 OpenSees shell nodes, 23192 Abaqus nodes; 23088 OpenSees facets, 23088 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 3.05e-05 mm, element centroids 2.43e-05 mm (element size 4.5 mm): **same mesh**
- laminates: flange: 22200 facets, [0/0/0/0]; web: 888 facets, [0/0/0/0/0/0/0/0]
- section points: 24 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t, 7b, 7m, 7t, 8b, 8m, 8t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (500, 60.05, -21.84) | -3.3903e-06 | -3.4291e-06 | -3.4291e-06 | -1.15% | 1.49% | 1.0142 | PASS |
| displacement | uy | node at (1000, -5.329e-15, -65.28) | +0.00058289 | +0.0005843 | -0.0005843 | +0.24% | 0.26% | 1.0024 | PASS |
| displacement | uz | node at (1000, 78.61, 0) | +0.00070188 | +0.00070358 | -0.00070358 | +0.24% | 0.24% | 1.0023 | PASS |
| rotation | rx | node at (959.5, 58.35, 7.841) | +1.0285e-05 | +1.0355e-05 | +1.0355e-05 | +0.68% | 0.77% | 1.0029 | PASS |
| rotation | ry | node at (22.52, -78.61, 0) | +2.7713e-06 | +2.8071e-06 | +2.8071e-06 | +1.29% | 28.35% | 1.1044 | CHECK |
| rotation | rz | node at (995.5, -11.59, -60.7) | +7.5017e-07 | +7.8538e-07 | -7.8538e-07 | +4.69% | 38.00% | 0.9466 | CHECK |
| displacement | |u| | node at (1000, 78.61, 0) | +0.00070188 | +0.00070358 | +0.00070358 | +0.24% | 0.24% | 1.0024 | PASS |
| rigid end x0 | ux | reference point (1.6e-30 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (1.6e-30 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (1.6e-30 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (1.6e-30 from the OpenSees node) | +0 | +1e-35 | +1e-35 |  | 1000000018002509370418900760730004650897367428658174413072496246464778285915398307725841602213423580569450722393017111854171434445866378824967729647058483499781450359768136107503491118779569673562292742369221657024232706583500096560670353661223293291115517854407983104.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (1.6e-30 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (1.6e-30 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (1.4e-12 from the OpenSees node) | -4.1703e-17 | -3.7331e-19 | -3.7331e-19 | +99.10% | 99.10% | 0.0090 | CHECK |
| rigid end xL | uy | reference point (1.4e-12 from the OpenSees node) | +5.5193e-16 | +2.25e-16 | +2.25e-16 | -59.23% | 59.23% | 0.4077 | CHECK (factor 2: tensor vs engineering?) |
| rigid end xL | uz | reference point (1.4e-12 from the OpenSees node) | +6.5383e-16 | -4.3541e-13 | -4.3541e-13 | -66694.18% | 66694.18% | -665.9418 | CHECK |
| rigid end xL | rx | reference point (1.4e-12 from the OpenSees node) | +8.929e-06 | +8.9506e-06 | +8.9506e-06 | +0.24% | 0.24% | 1.0024 | PASS |
| rigid end xL | ry | reference point (1.4e-12 from the OpenSees node) | -6.5236e-19 | +9.3613e-19 | +9.3613e-19 |  | 243.50% | -1.4350 | PASS (~0) |
| rigid end xL | rz | reference point (1.4e-12 from the OpenSees node) | +5.14e-19 | +1.7907e-19 | +1.7907e-19 |  | 65.16% | 0.3484 | PASS (~0) |
| membrane strain | exx (SE1) | element at (997.7, 62.89, -2.355) | +3.3975e-08 | +3.4914e-08 | -3.4914e-08 | +2.76% | 2.92% | 1.0170 | PASS |
| membrane strain | eyy (SE2) | element at (2.252, -67.24, -0.4868) | +3.489e-08 | +3.6163e-08 | -3.6163e-08 | +3.65% | 7.32% | 1.0120 | CHECK |
| membrane strain | gxy (SE3) | element at (993.2, -2.018, 64.93) | -5.2998e-07 | -5.2957e-07 | -5.2978e-07 | +0.08% | 0.51% | 1.0023 | PASS |
| curvature | kxx (SK2) | element at (2.252, -71.86, 0) | +3.304e-07 | +3.2755e-07 | +3.4214e-07 | -0.86% | 16.01% | 1.0071 | CHECK |
| curvature | kyy (SK1) | element at (38.29, -62.89, -2.355) | -7.2765e-07 | -7.1945e-07 | -7.2958e-07 | +1.13% | 6.08% | 1.0076 | PASS |
| curvature | kxy (SK3) | element at (24.77, -76.36, 0) | -3.5491e-07 | -3.5913e-07 | -3.5913e-07 | -1.19% | 26.72% | 0.8655 | CHECK |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (997.7, -67.24, -0.4868) | -0.0075851 | -0.0085696 | -0.0085696 | -12.98% | 3.82% | 1.0184 | CHECK |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (38.29, -62.89, -2.355) | +0.00042329 | +0.0004189 | +0.00042627 | -1.04% | 6.21% | 1.0067 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (984.2, -2.018, 64.93) | -0.0029595 | -0.0029625 | -0.0029631 | -0.10% | 0.53% | 1.0028 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (997.7, 62.89, -2.355) | +0.0063952 | +0.0064917 | -0.0065984 | +1.51% | 3.24% | 1.0177 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (2.252, -67.24, 0.4868) | -0.00035589 | -0.00037021 | -0.00037021 | -4.03% | 6.62% | 1.0058 | CHECK |
| flange ply 1 (0 deg) top | t12 (S12) | element at (993.2, -2.018, 64.93) | -0.0029621 | -0.0029594 | -0.0029646 | +0.09% | 0.52% | 1.0026 | PASS |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (997.7, 62.89, -2.355) | +0.0063952 | +0.0064917 | -0.0065984 | +1.51% | 3.24% | 1.0177 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (2.252, -67.24, 0.4868) | -0.00035589 | -0.00037021 | -0.00037021 | -4.03% | 6.62% | 1.0058 | CHECK |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (993.2, -2.018, 64.93) | -0.0029621 | -0.0029594 | -0.0029646 | +0.09% | 0.52% | 1.0026 | PASS |
| flange ply 2 (0 deg) top | s1 (S11) | element at (997.7, 62.89, -2.355) | +0.00565 | +0.0058035 | +0.0058035 | +2.72% | 2.92% | 1.0170 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (2.252, -67.24, 0.4868) | -0.00035992 | -0.00038386 | -0.00038386 | -6.65% | 12.11% | 1.0045 | CHECK |
| flange ply 2 (0 deg) top | t12 (S12) | element at (993.2, -2.018, 64.93) | -0.0029679 | -0.0029656 | -0.0029667 | +0.08% | 0.51% | 1.0023 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (997.7, 62.89, -2.355) | +0.00565 | +0.0058035 | +0.0058035 | +2.72% | 2.92% | 1.0170 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (2.252, -67.24, 0.4868) | -0.00035992 | -0.00038386 | -0.00038386 | -6.65% | 12.11% | 1.0045 | CHECK |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (993.2, -2.018, 64.93) | -0.0029679 | -0.0029656 | -0.0029667 | +0.08% | 0.51% | 1.0023 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (993.2, 62.89, -2.355) | +0.0053814 | +0.0055786 | -0.0055786 | +3.66% | 2.96% | 1.0162 | CHECK |
| flange ply 3 (0 deg) top | s2 (S22) | element at (6.757, -67.24, 0.4868) | -0.00038232 | -0.00038109 | -0.00039751 | +0.32% | 6.32% | 1.0088 | PASS |
| flange ply 3 (0 deg) top | t12 (S12) | element at (993.2, -2.018, 64.93) | -0.0029737 | -0.0029718 | -0.0029718 | +0.06% | 0.50% | 1.0020 | PASS |
| flange ply 4 (0 deg) bottom | s1 (S11) | element at (993.2, 62.89, -2.355) | +0.0053814 | +0.0055786 | -0.0055786 | +3.66% | 2.96% | 1.0162 | CHECK |
| flange ply 4 (0 deg) bottom | s2 (S22) | element at (6.757, -67.24, 0.4868) | -0.00038232 | -0.00038109 | -0.00039751 | +0.32% | 6.32% | 1.0088 | PASS |
| flange ply 4 (0 deg) bottom | t12 (S12) | element at (993.2, -2.018, 64.93) | -0.0029737 | -0.0029718 | -0.0029718 | +0.06% | 0.50% | 1.0020 | PASS |
| flange ply 4 (0 deg) top | s1 (S11) | element at (993.2, 62.89, -2.355) | +0.0057359 | +0.0058156 | -0.0058156 | +1.39% | 3.36% | 1.0155 | PASS |
| flange ply 4 (0 deg) top | s2 (S22) | element at (6.757, -67.24, -0.4868) | +0.00049967 | +0.00052731 | +0.00052731 | +5.53% | 6.06% | 1.0082 | CHECK |
| flange ply 4 (0 deg) top | t12 (S12) | element at (993.2, -2.018, -64.93) | -0.0029794 | -0.002978 | -0.002978 | +0.05% | 0.51% | 1.0018 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (2.252, -71.86, 0) | -0.0076723 | -0.007601 | -0.007601 | +0.93% | 5.98% | 0.9959 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | +0.0002742 | +0.00027324 | -0.00031891 | -0.35% | 19.23% | 1.0546 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (24.77, -76.36, 0) | +0.00027825 | +0.00028156 | +0.00028156 | +1.19% | 13.45% | 1.0316 | CHECK |
| web ply 1 (0 deg) top | s1 (S11) | element at (2.252, -71.86, 0) | -0.0057543 | -0.0057008 | -0.0057008 | +0.93% | 5.98% | 0.9959 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | +0.00020565 | +0.00020493 | -0.00023918 | -0.35% | 19.23% | 1.0546 | CHECK |
| web ply 1 (0 deg) top | t12 (S12) | element at (24.77, -76.36, 0) | +0.00020869 | +0.00021117 | +0.00021117 | +1.19% | 13.45% | 1.0316 | CHECK |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (2.252, -71.86, 0) | -0.0057543 | -0.0057008 | -0.0057008 | +0.93% | 5.98% | 0.9959 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | +0.00020565 | +0.00020493 | -0.00023918 | -0.35% | 19.23% | 1.0546 | CHECK |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (24.77, -76.36, 0) | +0.00020869 | +0.00021117 | +0.00021117 | +1.19% | 13.45% | 1.0316 | CHECK |
| web ply 2 (0 deg) top | s1 (S11) | element at (2.252, -71.86, 0) | -0.0038362 | -0.0038005 | -0.0038005 | +0.93% | 5.98% | 0.9959 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | +0.0001371 | +0.00013662 | -0.00015945 | -0.35% | 19.23% | 1.0546 | CHECK |
| web ply 2 (0 deg) top | t12 (S12) | element at (24.77, -76.36, 0) | +0.00013913 | +0.00014078 | +0.00014078 | +1.19% | 13.45% | 1.0316 | CHECK |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (2.252, -71.86, 0) | -0.0038362 | -0.0038005 | -0.0038005 | +0.93% | 5.98% | 0.9959 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | +0.0001371 | +0.00013662 | -0.00015945 | -0.35% | 19.23% | 1.0546 | CHECK |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (24.77, -76.36, 0) | +0.00013913 | +0.00014078 | +0.00014078 | +1.19% | 13.45% | 1.0316 | CHECK |
| web ply 3 (0 deg) top | s1 (S11) | element at (2.252, -71.86, 0) | -0.0019181 | -0.0019003 | -0.0019003 | +0.93% | 5.98% | 0.9959 | PASS |
| web ply 3 (0 deg) top | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | +6.855e-05 | +6.8309e-05 | -7.9726e-05 | -0.35% | 19.23% | 1.0546 | CHECK |
| web ply 3 (0 deg) top | t12 (S12) | element at (24.77, -76.36, 0) | +6.9563e-05 | +7.039e-05 | +7.039e-05 | +1.19% | 13.45% | 1.0316 | CHECK |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (2.252, -71.86, 0) | -0.0019181 | -0.0019003 | -0.0019003 | +0.93% | 5.98% | 0.9959 | PASS |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | +6.855e-05 | +6.8309e-05 | -7.9726e-05 | -0.35% | 19.23% | 1.0546 | CHECK |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (24.77, -76.36, 0) | +6.9563e-05 | +7.039e-05 | +7.039e-05 | +1.19% | 13.45% | 1.0316 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (997.7, -76.36, 0) | -4.1774e-14 | +1.3548e-14 | -1.3637e-14 |  | 100.28% | 0.0455 | PASS (~0) |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (997.7, -76.36, 0) | -4.1774e-14 | +1.3548e-14 | -1.3637e-14 |  | 100.28% | 0.0455 | PASS (~0) |
| web ply 5 (0 deg) top | s1 (S11) | element at (2.252, 71.86, 8.882e-15) | -0.0019181 | -0.0019003 | +0.0019003 | +0.93% | 5.98% | 0.9959 | PASS |
| web ply 5 (0 deg) top | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | -6.855e-05 | -6.8309e-05 | +7.9726e-05 | +0.35% | 19.23% | 1.0546 | CHECK |
| web ply 5 (0 deg) top | t12 (S12) | element at (24.77, -76.36, 0) | -6.9563e-05 | -7.039e-05 | -7.039e-05 | -1.19% | 13.45% | 1.0316 | CHECK |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (2.252, 71.86, 8.882e-15) | -0.0019181 | -0.0019003 | +0.0019003 | +0.93% | 5.98% | 0.9959 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | -6.855e-05 | -6.8309e-05 | +7.9726e-05 | +0.35% | 19.23% | 1.0546 | CHECK |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (24.77, -76.36, 0) | -6.9563e-05 | -7.039e-05 | -7.039e-05 | -1.19% | 13.45% | 1.0316 | CHECK |
| web ply 6 (0 deg) top | s1 (S11) | element at (2.252, 71.86, 8.882e-15) | -0.0038362 | -0.0038005 | +0.0038005 | +0.93% | 5.98% | 0.9959 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | -0.0001371 | -0.00013662 | +0.00015945 | +0.35% | 19.23% | 1.0546 | CHECK |
| web ply 6 (0 deg) top | t12 (S12) | element at (24.77, -76.36, 0) | -0.00013913 | -0.00014078 | -0.00014078 | -1.19% | 13.45% | 1.0316 | CHECK |
| web ply 7 (0 deg) bottom | s1 (S11) | element at (2.252, 71.86, 8.882e-15) | -0.0038362 | -0.0038005 | +0.0038005 | +0.93% | 5.98% | 0.9959 | PASS |
| web ply 7 (0 deg) bottom | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | -0.0001371 | -0.00013662 | +0.00015945 | +0.35% | 19.23% | 1.0546 | CHECK |
| web ply 7 (0 deg) bottom | t12 (S12) | element at (24.77, -76.36, 0) | -0.00013913 | -0.00014078 | -0.00014078 | -1.19% | 13.45% | 1.0316 | CHECK |
| web ply 7 (0 deg) top | s1 (S11) | element at (2.252, 71.86, 8.882e-15) | -0.0057543 | -0.0057008 | +0.0057008 | +0.93% | 5.98% | 0.9959 | PASS |
| web ply 7 (0 deg) top | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | -0.00020565 | -0.00020493 | +0.00023918 | +0.35% | 19.23% | 1.0546 | CHECK |
| web ply 7 (0 deg) top | t12 (S12) | element at (24.77, -76.36, 0) | -0.00020869 | -0.00021117 | -0.00021117 | -1.19% | 13.45% | 1.0316 | CHECK |
| web ply 8 (0 deg) bottom | s1 (S11) | element at (2.252, 71.86, 8.882e-15) | -0.0057543 | -0.0057008 | +0.0057008 | +0.93% | 5.98% | 0.9959 | PASS |
| web ply 8 (0 deg) bottom | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | -0.00020565 | -0.00020493 | +0.00023918 | +0.35% | 19.23% | 1.0546 | CHECK |
| web ply 8 (0 deg) bottom | t12 (S12) | element at (24.77, -76.36, 0) | -0.00020869 | -0.00021117 | -0.00021117 | -1.19% | 13.45% | 1.0316 | CHECK |
| web ply 8 (0 deg) top | s1 (S11) | element at (2.252, -71.86, 0) | +0.0076723 | +0.007601 | +0.007601 | -0.93% | 5.98% | 0.9959 | PASS |
| web ply 8 (0 deg) top | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | -0.0002742 | -0.00027324 | +0.00031891 | +0.35% | 19.23% | 1.0546 | CHECK |
| web ply 8 (0 deg) top | t12 (S12) | element at (24.77, -76.36, 0) | -0.00027825 | -0.00028156 | -0.00028156 | -1.19% | 13.45% | 1.0316 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (997.7, 62.89, -2.355) | +0.00079101 | +0.00081249 | -0.00081249 | +2.72% | 2.92% | 1.0170 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.252, -67.24, 0.4868) | -5.0389e-05 | -5.3741e-05 | +5.3741e-05 | -6.65% | 12.11% | 1.0045 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (993.2, -2.018, 64.93) | -0.00041551 | -0.00041518 | -0.00041534 | +0.08% | 0.51% | 1.0023 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (2.252, -71.86, 0) | +0.00010025 | +9.932e-05 | +9.932e-05 | -0.93% | 6.65% | 0.9964 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (979.7, 71.86, 8.882e-15) | -3.5829e-06 | -3.5703e-06 | +4.167e-06 | +0.35% | 10.03% | 1.0166 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (24.77, -76.36, 0) | -3.6358e-06 | -3.6791e-06 | -3.6791e-06 | -1.19% | 14.66% | 1.0210 | CHECK |

**52/99 PASS, 47 CHECK.**

Pictures: `it002_L017_Y016_C008_torsion_along_x.png`, `it002_L017_Y016_C008_torsion_deformed.png`, `it002_L017_Y016_C008_torsion_fields.png`, `it002_L017_Y016_C008_torsion_parity.png`
