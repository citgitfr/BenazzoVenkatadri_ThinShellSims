# trac_R001_0_90_0: OpenSeesPy vs Abaqus results

**WARNING: the Abaqus file comes from the stand-in ODB (odb_mock.py), not from an Abaqus run: this is a test of the tools, not a verification.**

- OpenSees results: `_test_out\cases\trac_R001_0_90_0.npz`
- Abaqus results: `_test_out\trac_R001_0_90_0\web_with_the_single_laminate\job_odb.npz` (ODB `job.odb`, step Load, Abaqus mock, 5 frames)
- 208 OpenSees shell nodes, 208 Abaqus nodes; 180 OpenSees facets, 180 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [2, 0, 1]; node pairing max distance 0 mm, element centroids 0 mm (element size 4 mm): **same mesh**
- laminates: flange: 150 facets, [0/90/0]; web: 30 facets, [0/-90/0/0/90/0]
- section points: 9 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (32, 12.5, 12.5) | +0.002587 | +0.002587 | +0.002587 | +0.00% | 0.00% | 1.0000 | PASS |
| displacement | uy | node at (60, 0, -8) | +0.15648 | +0.15648 | +0.15648 | +0.00% | 0.00% | 1.0000 | PASS |
| displacement | uz | node at (60, -12.5, 12.5) | -0.13634 | -0.13634 | -0.13634 | +0.00% | 0.00% | 1.0000 | PASS |
| rotation | rx | node at (56, -8.637, 11.89) | +0.010806 | +0.010806 | +0.010806 | +0.00% | 0.00% | 1.0000 | PASS |
| rotation | ry | node at (32, -12.5, 12.5) | +0.0034435 | +0.0034435 | +0.0034435 | +0.00% | 0.00% | 1.0000 | PASS |
| rotation | rz | node at (32, 0, -8) | +0.0033809 | +0.0033809 | +0.0033809 | +0.00% | 0.00% | 1.0000 | PASS |
| displacement | |u| | node at (60, 0, -8) | +0.1565 | +0.1565 | +0.1565 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end x0 | ux | reference point (0 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (0 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (0 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (0 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (0 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (0 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (0 from the OpenSees node) | -0.00012197 | -0.00012197 | -0.00012197 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | uy | reference point (0 from the OpenSees node) | +0.0078228 | +0.0078228 | +0.0078228 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | uz | reference point (0 from the OpenSees node) | -0.0027595 | -0.0027595 | -0.0027595 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | rx | reference point (0 from the OpenSees node) | +0.010687 | +0.010687 | +0.010687 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | ry | reference point (0 from the OpenSees node) | +4.2961e-05 | +4.2961e-05 | +4.2961e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | rz | reference point (0 from the OpenSees node) | +1.0922e-05 | +1.0922e-05 | +1.0922e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| membrane strain | exx (SE1) | element at (2, -6.895, 11) | +6.7548e-05 | +6.7548e-05 | +6.7548e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| membrane strain | eyy (SE2) | element at (58, -0.3059, 1.931) | +4.4815e-06 | +4.4815e-06 | +4.4815e-06 | +0.00% | 0.00% | 1.0000 | PASS |
| membrane strain | gxy (SE3) | element at (6, -1.5, 5.605) | -0.00024766 | -0.00024766 | -0.00024766 | +0.00% | 0.00% | 1.0000 | PASS |
| curvature | kxx (SK2) | element at (2, 3.674e-16, -2) | +0.00030709 | +0.00030709 | +0.00030709 | +0.00% | 0.00% | 1.0000 | PASS |
| curvature | kyy (SK1) | element at (10, 0.3059, 1.931) | +0.00035399 | +0.00035399 | +0.00035399 | +0.00% | 0.00% | 1.0000 | PASS |
| curvature | kxy (SK3) | element at (30, -10.57, 12.19) | -0.00060478 | -0.00060478 | -0.00060478 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (2, -6.895, 11) | +6.5918 | +6.5918 | +6.5918 | -0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (2, -6.895, 11) | +0.18158 | +0.18158 | +0.18158 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (6, -1.5, 5.605) | -0.66325 | -0.66325 | -0.66325 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (2, -6.895, 11) | +5.839 | +5.839 | +5.839 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (2, -6.895, 11) | +0.16405 | +0.16405 | +0.16405 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (6, -1.5, 5.605) | -0.70486 | -0.70486 | -0.70486 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) bottom | s1 (S11) | element at (50, 0.3059, 1.931) | +0.59132 | +0.59132 | +0.59132 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) bottom | s2 (S22) | element at (2, -6.895, 11) | +0.48531 | +0.48531 | +0.48531 | -0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) bottom | t12 (S12) | element at (6, -1.5, 5.605) | +0.70486 | +0.70486 | +0.70486 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) top | s1 (S11) | element at (54, -0.3059, 1.931) | +0.62102 | +0.62102 | +0.62102 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) top | s2 (S22) | element at (2, -6.895, 11) | +0.42389 | +0.42389 | +0.42389 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) top | t12 (S12) | element at (54, -1.5, 5.605) | +0.74646 | +0.74646 | +0.74646 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (2, -6.895, 11) | +5.0862 | +5.0862 | +5.0862 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (2, -6.895, 11) | +0.14652 | +0.14652 | +0.14652 | -0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (54, -1.5, 5.605) | -0.74646 | -0.74646 | -0.74646 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (2, 10.57, 12.19) | +5.5014 | +5.5014 | +5.5014 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (6, -3.77, 8.73) | +0.15161 | +0.15161 | +0.15161 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (0 deg) top | t12 (S12) | element at (54, -1.5, 5.605) | -0.7881 | -0.7881 | -0.7881 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (2, 1.225e-16, -6) | -3.8234 | -2.5761 | -2.5761 | +32.62% | 36.97% | 0.6826 | CHECK |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (2, 1.225e-16, -6) | -0.11515 | -0.074543 | -0.074543 | +35.26% | 41.50% | 0.6210 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (26, 1.225e-16, -6) | +0.13388 | +0.055078 | -0.055878 | -58.86% | 67.42% | 0.3525 | CHECK |
| web ply 1 (0 deg) top | s1 (S11) | element at (2, 1.225e-16, -6) | -2.9919 | -1.7446 | -1.7446 | +41.69% | 46.30% | 0.6451 | CHECK |
| web ply 1 (0 deg) top | s2 (S22) | element at (2, 1.225e-16, -6) | -0.088078 | -0.047472 | -0.047472 | +46.10% | 54.92% | 0.5374 | CHECK (factor 2: tensor vs engineering?) |
| web ply 1 (0 deg) top | t12 (S12) | element at (26, 1.225e-16, -6) | +0.081346 | +0.0025433 | -0.052376 | -96.87% | 115.86% | -0.0171 | CHECK |
| web ply 2 (-90 deg) bottom | s1 (S11) | element at (14, 3.674e-16, -2) | +0.30234 | +0.095619 | +0.095619 | -68.37% | 72.98% | 0.2923 | CHECK |
| web ply 2 (-90 deg) bottom | s2 (S22) | element at (2, 1.225e-16, -6) | -0.24995 | -0.14451 | -0.14451 | +42.19% | 46.96% | 0.6370 | CHECK |
| web ply 2 (-90 deg) bottom | t12 (S12) | element at (26, 1.225e-16, -6) | -0.081346 | -0.0025433 | +0.052376 | +96.87% | 115.86% | -0.0171 | CHECK |
| web ply 2 (-90 deg) top | s1 (S11) | element at (14, 3.674e-16, -2) | +0.16453 | -0.042196 | +0.09789 | -125.65% | 134.80% | -0.2030 | CHECK |
| web ply 2 (-90 deg) top | s2 (S22) | element at (2, 1.225e-16, -6) | -0.17965 | -0.074212 | -0.083848 | +58.69% | 59.93% | 0.6484 | CHECK |
| web ply 2 (-90 deg) top | t12 (S12) | element at (2, 3.674e-16, -2) | +0.054127 | +0.048874 | +0.080365 | -9.70% | 236.28% | 0.4916 | CHECK (factor 2: tensor vs engineering?) |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (2, 1.225e-16, -6) | -2.1603 | -0.91302 | -1.0229 | +57.74% | 58.71% | 0.6593 | CHECK |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (2, 1.225e-16, -6) | -0.061007 | -0.020401 | -0.025057 | +66.56% | 76.36% | 0.4944 | CHECK (factor 2: tensor vs engineering?) |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (2, 3.674e-16, -2) | -0.054127 | -0.048874 | -0.080365 | +9.70% | 236.28% | 0.4916 | CHECK (factor 2: tensor vs engineering?) |
| web ply 3 (0 deg) top | s1 (S11) | element at (2, 1.225e-16, -6) | -1.3288 | -0.081471 | -1.7981 | +93.87% | 70.22% | 0.8412 | CHECK |
| web ply 3 (0 deg) top | s2 (S22) | element at (2, 1.225e-16, -6) | -0.033936 | +0.0066704 | -0.051018 | +119.66% | 99.84% | 0.8001 | CHECK |
| web ply 3 (0 deg) top | t12 (S12) | element at (14, 3.674e-16, -2) | -0.055498 | -0.12166 | -0.13139 | -119.22% | 141.12% | 2.1463 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (2, -6.895, 11) | +0.3983 | +0.3983 | +0.3983 | +0.00% | 14.49% | 0.9580 | CHECK |
| section force (N/mm) | N22 (SF2) | element at (2, -0.3059, 1.931) | -0.016003 | -0.016003 | -0.016003 | -0.00% | 5.01% | 0.9950 | PASS |
| section force (N/mm) | N12 (SF3) | element at (6, -1.5, 5.605) | -0.076194 | -0.076194 | -0.076194 | +0.00% | 4.45% | 0.9960 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (2, 3.674e-16, -2) | +0.014622 | +0.0023158 | +0.0023158 | -84.16% | 81.57% | 0.2094 | CHECK |
| section moment (N mm/mm) | M22 (SM2) | element at (46, 3.674e-16, -2) | +0.000942 | +3.9164e-05 | +0.00031057 | -95.84% | 82.05% | 0.2821 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (34, 1.225e-16, -6) | -0.0011584 | -0.0001448 | -0.00017094 | +87.50% | 84.44% | 0.1852 | CHECK |

**45/67 PASS, 22 CHECK.**

Pictures: `trac_R001_0_90_0_along_x.png`, `trac_R001_0_90_0_deformed.png`, `trac_R001_0_90_0_fields.png`, `trac_R001_0_90_0_parity.png`
