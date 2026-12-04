# trac_R001_0_90_0: OpenSeesPy vs Abaqus results

**WARNING: the Abaqus file comes from the stand-in ODB (odb_mock.py), not from an Abaqus run: this is a test of the tools, not a verification.**

- OpenSees results: `_test_out\cases\trac_R001_0_90_0.npz`
- Abaqus results: `_test_out\trac_R001_0_90_0\default_section_points_only\job_odb.npz` (ODB `job.odb`, step Load, Abaqus mock, 5 frames)
- 208 OpenSees shell nodes, 208 Abaqus nodes; 180 OpenSees facets, 180 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [2, 0, 1]; node pairing max distance 0 mm, element centroids 0 mm (element size 4 mm): **same mesh**
- laminates: flange: 150 facets, [0/90/0]; web: 30 facets, [0/-90/0/0/90/0]
- section points: 3 Abaqus stress section points paired with plies (layer, position): 1b, 3t, 6t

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
| flange ply 3 (0 deg) top | s1 (S11) | element at (2, 10.57, 12.19) | +5.5014 | +5.5014 | +5.5014 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (6, -3.77, 8.73) | +0.15161 | +0.15161 | +0.15161 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (0 deg) top | t12 (S12) | element at (54, -1.5, 5.605) | -0.7881 | -0.7881 | -0.7881 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (2, 1.225e-16, -6) | -3.8234 | -3.8234 | -3.8234 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (2, 1.225e-16, -6) | -0.11515 | -0.11515 | -0.11515 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (26, 1.225e-16, -6) | +0.13388 | +0.13388 | +0.13388 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 6 (0 deg) top | s1 (S11) | element at (58, 3.674e-16, -2) | -3.1012 | -3.1012 | -3.1012 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (58, 3.674e-16, -2) | -0.090239 | -0.090239 | -0.090239 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 6 (0 deg) top | t12 (S12) | element at (30, 3.674e-16, -2) | -0.20793 | -0.20793 | -0.20793 | +0.00% | 0.00% | 1.0000 | PASS |
| section force (N/mm) | N11 (SF1) | element at (2, -6.895, 11) | +0.3983 | +0.3983 | +0.3983 | +0.00% | 0.00% | 1.0000 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2, -0.3059, 1.931) | -0.016003 | -0.016003 | -0.016003 | -0.00% | 0.00% | 1.0000 | PASS |
| section force (N/mm) | N12 (SF3) | element at (6, -1.5, 5.605) | -0.076194 | -0.076194 | -0.076194 | +0.00% | 0.00% | 1.0000 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (2, 3.674e-16, -2) | +0.014622 | +0.014622 | +0.014622 | +0.00% | 0.00% | 1.0000 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (46, 3.674e-16, -2) | +0.000942 | +0.000942 | +0.000942 | -0.00% | 0.00% | 1.0000 | PASS |
| section moment (N mm/mm) | M12 (SM3) | element at (34, 1.225e-16, -6) | -0.0011584 | -0.0011584 | -0.0011584 | +0.00% | 0.00% | 1.0000 | PASS |

**43/43 PASS, 0 CHECK.**

Pictures: `trac_R001_0_90_0_along_x.png`, `trac_R001_0_90_0_deformed.png`, `trac_R001_0_90_0_fields.png`, `trac_R001_0_90_0_parity.png`
