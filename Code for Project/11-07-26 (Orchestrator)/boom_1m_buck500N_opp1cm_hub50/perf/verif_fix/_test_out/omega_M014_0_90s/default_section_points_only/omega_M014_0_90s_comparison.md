# omega_M014_0_90s: OpenSeesPy vs Abaqus results

**WARNING: the Abaqus file comes from the stand-in ODB (odb_mock.py), not from an Abaqus run: this is a test of the tools, not a verification.**

- OpenSees results: `_test_out\cases\omega_M014_0_90s.npz`
- Abaqus results: `_test_out\omega_M014_0_90s\default_section_points_only\job_odb.npz` (ODB `job.odb`, step Load, Abaqus mock, 5 frames)
- 416 OpenSees shell nodes, 416 Abaqus nodes; 390 OpenSees facets, 390 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [2, 0, 1]; node pairing max distance 0 mm, element centroids 0 mm (element size 3 mm): **same mesh**
- laminates: flange: 360 facets, [0/90/90/0]; web: 30 facets, [0/-90/-90/0/0/90/90/0]
- section points: 3 Abaqus stress section points paired with plies (layer, position): 1b, 4t, 8t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (45, 6.217e-15, -11.54) | -0.00033247 | -0.00033247 | -0.00033247 | +0.00% | 0.00% | 1.0000 | PASS |
| displacement | uy | node at (45, 6.217e-15, -11.54) | +0.00099045 | +0.00099045 | +0.00099045 | +0.00% | 0.00% | 1.0000 | PASS |
| displacement | uz | node at (45, -16.75, 0) | -0.0034023 | -0.0034023 | -0.0034023 | +0.00% | 0.00% | 1.0000 | PASS |
| rotation | rx | node at (39, 10.62, -0.7424) | +8.5796e-05 | +8.5796e-05 | +8.5796e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| rotation | ry | node at (39, -16.75, 0) | +0.00012699 | +0.00012699 | +0.00012699 | +0.00% | 0.00% | 1.0000 | PASS |
| rotation | rz | node at (42, 3.133, -10.79) | +3.3039e-05 | +3.3039e-05 | +3.3039e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| displacement | |u| | node at (45, -16.75, 0) | +0.003417 | +0.003417 | +0.003417 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | ux | reference point (0 from the OpenSees node) | -8.2416e-05 | -8.2416e-05 | -8.2416e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | uy | reference point (0 from the OpenSees node) | +0.0003136 | +0.0003136 | +0.0003136 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | uz | reference point (0 from the OpenSees node) | -0.0024196 | -0.0024196 | -0.0024196 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | rx | reference point (0 from the OpenSees node) | +5.8674e-05 | +5.8674e-05 | +5.8674e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | ry | reference point (0 from the OpenSees node) | +2.1676e-05 | +2.1676e-05 | +2.1676e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| rigid end xL | rz | reference point (0 from the OpenSees node) | +2.2404e-06 | +2.2404e-06 | +2.2404e-06 |  | 0.00% | 1.0000 | PASS (~0) |
| membrane strain | exx (SE1) | element at (1.5, 1.566, -11.16) | -1.4399e-05 | -1.4399e-05 | -1.4399e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| membrane strain | eyy (SE2) | element at (7.5, 1.566, -11.16) | +7.7741e-07 | +7.7741e-07 | +7.7741e-07 | +0.00% | 0.00% | 1.0000 | PASS |
| membrane strain | gxy (SE3) | element at (4.5, -7.512, -4.29) | -4.6999e-05 | -4.6999e-05 | -4.6999e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| curvature | kxx (SK2) | element at (1.5, -12.18, 0.3712) | +3.1426e-05 | +3.1426e-05 | +3.1426e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| curvature | kyy (SK1) | element at (40.5, -12.18, 0.3712) | +1.6089e-05 | +1.6089e-05 | +1.6089e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| curvature | kxy (SK3) | element at (7.5, -15.25, 0) | -2.1775e-05 | -2.1775e-05 | -2.1775e-05 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (4.5, 1.566, -11.16) | -1.1547 | -1.1547 | -1.1547 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.029158 | -0.029158 | -0.029158 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (4.5, -6.236, -7.246) | -0.13738 | -0.13738 | -0.13738 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 4 (0 deg) top | s1 (S11) | element at (1.5, 1.566, -11.16) | -1.2896 | -1.2896 | -1.2896 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 4 (0 deg) top | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.037065 | -0.037065 | -0.037065 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 4 (0 deg) top | t12 (S12) | element at (4.5, -7.512, -4.29) | -0.13809 | -0.13809 | -0.13809 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (1.5, 15.25, 0) | -0.47767 | -0.47767 | -0.47767 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (1.5, 15.25, 0) | -0.011994 | -0.011994 | -0.011994 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (37.5, -15.25, 0) | +0.014788 | +0.014788 | +0.014788 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 8 (0 deg) top | s1 (S11) | element at (43.5, -15.25, 0) | -0.51921 | -0.51921 | -0.51921 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 8 (0 deg) top | s2 (S22) | element at (43.5, -15.25, 0) | -0.012691 | -0.012691 | -0.012691 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 8 (0 deg) top | t12 (S12) | element at (43.5, -15.25, 0) | +0.01356 | +0.01356 | +0.01356 | +0.00% | 0.00% | 1.0000 | PASS |
| section force (N/mm) | N11 (SF1) | element at (1.5, 1.566, -11.16) | -0.088298 | -0.088298 | -0.088298 | -0.00% | 0.00% | 1.0000 | PASS |
| section force (N/mm) | N22 (SF2) | element at (43.5, -12.18, -0.3712) | -0.0051189 | -0.0051189 | -0.0051189 | +0.00% | 0.00% | 1.0000 | PASS |
| section force (N/mm) | N12 (SF3) | element at (4.5, -7.512, -4.29) | -0.019279 | -0.019279 | -0.019279 | +0.00% | 0.00% | 1.0000 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (1.5, -15.25, 0) | +0.0026291 | +0.0026291 | +0.0026291 | +0.00% | 0.00% | 1.0000 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (40.5, -15.25, 0) | +0.00023542 | +0.00023542 | +0.00023542 | -0.00% | 0.00% | 1.0000 | PASS |
| section moment (N mm/mm) | M12 (SM3) | element at (7.5, -15.25, 0) | -0.00011671 | -0.00011671 | -0.00011671 | -0.00% | 0.00% | 1.0000 | PASS |

**37/37 PASS, 0 CHECK.**

Pictures: `omega_M014_0_90s_along_x.png`, `omega_M014_0_90s_deformed.png`, `omega_M014_0_90s_fields.png`, `omega_M014_0_90s_parity.png`
