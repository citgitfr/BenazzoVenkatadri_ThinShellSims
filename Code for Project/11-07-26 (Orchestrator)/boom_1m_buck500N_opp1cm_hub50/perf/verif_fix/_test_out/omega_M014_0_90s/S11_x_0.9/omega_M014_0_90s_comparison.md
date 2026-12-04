# omega_M014_0_90s: OpenSeesPy vs Abaqus results

**WARNING: the Abaqus file comes from the stand-in ODB (odb_mock.py), not from an Abaqus run: this is a test of the tools, not a verification.**

- OpenSees results: `_test_out\cases\omega_M014_0_90s.npz`
- Abaqus results: `_test_out\omega_M014_0_90s\S11_x_0.9\job_odb.npz` (ODB `job.odb`, step Load, Abaqus mock, 5 frames)
- 416 OpenSees shell nodes, 416 Abaqus nodes; 390 OpenSees facets, 390 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [2, 0, 1]; node pairing max distance 0 mm, element centroids 0 mm (element size 3 mm): **same mesh**
- laminates: flange: 360 facets, [0/90/90/0]; web: 30 facets, [0/-90/-90/0/0/90/90/0]
- section points: 24 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t, 7b, 7m, 7t, 8b, 8m, 8t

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
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (4.5, 1.566, -11.16) | -1.1547 | -1.0392 | -1.0392 | +10.00% | 10.00% | 0.9000 | CHECK |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.029158 | -0.029158 | -0.029158 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (4.5, -6.236, -7.246) | -0.13738 | -0.13738 | -0.13738 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (4.5, 1.566, -11.16) | -1.1195 | -1.0075 | -1.0075 | +10.00% | 10.00% | 0.9000 | CHECK |
| flange ply 1 (0 deg) top | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.031134 | -0.031134 | -0.031134 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (4.5, -7.512, -4.29) | -0.13752 | -0.13752 | -0.13752 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) bottom | s1 (S11) | element at (7.5, -12.18, 0.3712) | +0.059822 | +0.05384 | +0.05384 | -10.00% | 10.00% | 0.9000 | CHECK |
| flange ply 2 (90 deg) bottom | s2 (S22) | element at (4.5, 1.566, -11.16) | -0.091683 | -0.091683 | -0.091683 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) bottom | t12 (S12) | element at (4.5, -7.512, -4.29) | +0.13752 | +0.13752 | +0.13752 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) top | s1 (S11) | element at (43.5, -12.18, -0.3712) | -0.059129 | -0.053216 | -0.053216 | +10.00% | 10.00% | 0.9000 | CHECK |
| flange ply 2 (90 deg) top | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.096911 | -0.096911 | -0.096911 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) top | t12 (S12) | element at (4.5, -7.512, -4.29) | +0.13771 | +0.13771 | +0.13771 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (90 deg) bottom | s1 (S11) | element at (43.5, -12.18, -0.3712) | -0.059129 | -0.053216 | -0.053216 | +10.00% | 10.00% | 0.9000 | CHECK |
| flange ply 3 (90 deg) bottom | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.096911 | -0.096911 | -0.096911 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (90 deg) bottom | t12 (S12) | element at (4.5, -7.512, -4.29) | +0.13771 | +0.13771 | +0.13771 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (90 deg) top | s1 (S11) | element at (43.5, -12.18, 0.3712) | +0.071941 | +0.064747 | +0.064747 | -10.00% | 10.00% | 0.9000 | CHECK |
| flange ply 3 (90 deg) top | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.10218 | -0.10218 | -0.10218 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (90 deg) top | t12 (S12) | element at (4.5, -7.512, -4.29) | +0.1379 | +0.1379 | +0.1379 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 4 (0 deg) bottom | s1 (S11) | element at (1.5, 1.566, -11.16) | -1.227 | -1.1043 | -1.1043 | +10.00% | 10.00% | 0.9000 | CHECK |
| flange ply 4 (0 deg) bottom | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.035088 | -0.035088 | -0.035088 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 4 (0 deg) bottom | t12 (S12) | element at (4.5, -7.512, -4.29) | -0.1379 | -0.1379 | -0.1379 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 4 (0 deg) top | s1 (S11) | element at (1.5, 1.566, -11.16) | -1.2896 | -1.1606 | -1.1606 | +10.00% | 10.00% | 0.9000 | CHECK |
| flange ply 4 (0 deg) top | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.037065 | -0.037065 | -0.037065 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 4 (0 deg) top | t12 (S12) | element at (4.5, -7.512, -4.29) | -0.13809 | -0.13809 | -0.13809 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (1.5, 15.25, 0) | -0.47767 | -0.4299 | -0.4299 | +10.00% | 10.00% | 0.9000 | CHECK |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (1.5, 15.25, 0) | -0.011994 | -0.011994 | -0.011994 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (37.5, -15.25, 0) | +0.014788 | +0.014788 | +0.014788 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 1 (0 deg) top | s1 (S11) | element at (1.5, 15.25, 0) | -0.44115 | -0.39703 | -0.39703 | +10.00% | 10.00% | 0.9000 | CHECK |
| web ply 1 (0 deg) top | s2 (S22) | element at (1.5, 15.25, 0) | -0.011177 | -0.011177 | -0.011177 | -0.00% | 0.00% | 1.0000 | PASS |
| web ply 1 (0 deg) top | t12 (S12) | element at (37.5, -15.25, 0) | +0.012558 | +0.012558 | +0.012558 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 2 (-90 deg) bottom | s1 (S11) | element at (4.5, -15.25, 0) | +0.03029 | +0.027261 | +0.027261 | -10.00% | 10.00% | 0.9000 | CHECK |
| web ply 2 (-90 deg) bottom | s2 (S22) | element at (1.5, 15.25, 0) | -0.036278 | -0.036278 | -0.036278 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 2 (-90 deg) bottom | t12 (S12) | element at (37.5, -15.25, 0) | -0.012558 | -0.012558 | -0.012558 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 2 (-90 deg) top | s1 (S11) | element at (4.5, -15.25, 0) | +0.020343 | +0.018309 | +0.018309 | -10.00% | 10.00% | 0.9000 | CHECK |
| web ply 2 (-90 deg) top | s2 (S22) | element at (1.5, 15.25, 0) | -0.033309 | -0.033309 | -0.033309 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 2 (-90 deg) top | t12 (S12) | element at (37.5, -15.25, 0) | -0.010328 | -0.010328 | -0.010328 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 3 (-90 deg) bottom | s1 (S11) | element at (4.5, -15.25, 0) | +0.020343 | +0.018309 | +0.018309 | -10.00% | 10.00% | 0.9000 | CHECK |
| web ply 3 (-90 deg) bottom | s2 (S22) | element at (1.5, 15.25, 0) | -0.033309 | -0.033309 | -0.033309 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 3 (-90 deg) bottom | t12 (S12) | element at (37.5, -15.25, 0) | -0.010328 | -0.010328 | -0.010328 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 3 (-90 deg) top | s1 (S11) | element at (4.5, 15.25, 0) | +0.012763 | +0.011487 | +0.011487 | -10.00% | 10.00% | 0.9000 | CHECK |
| web ply 3 (-90 deg) top | s2 (S22) | element at (1.5, 15.25, 0) | -0.03034 | -0.03034 | -0.03034 | -0.00% | 0.00% | 1.0000 | PASS |
| web ply 3 (-90 deg) top | t12 (S12) | element at (1.5, 15.25, 0) | -0.009156 | -0.009156 | -0.009156 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (1.5, 15.25, 0) | -0.3681 | -0.33129 | -0.33129 | +10.00% | 10.00% | 0.9000 | CHECK |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (1.5, 15.25, 0) | -0.009543 | -0.009543 | -0.009543 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (1.5, 15.25, 0) | +0.009156 | +0.009156 | +0.009156 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 4 (0 deg) top | s1 (S11) | element at (1.5, 15.25, 0) | -0.33158 | -0.29842 | -0.29842 | +10.00% | 10.00% | 0.9000 | CHECK |
| web ply 4 (0 deg) top | s2 (S22) | element at (1.5, 15.25, 0) | -0.008726 | -0.008726 | -0.008726 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 4 (0 deg) top | t12 (S12) | element at (1.5, 15.25, 0) | +0.0084189 | +0.0084189 | +0.0084189 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (1.5, 15.25, 0) | -0.33158 | -0.29842 | -0.29842 | +10.00% | 10.00% | 0.9000 | CHECK |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (1.5, 15.25, 0) | -0.008726 | -0.008726 | -0.008726 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (1.5, 15.25, 0) | +0.0084189 | +0.0084189 | +0.0084189 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 5 (0 deg) top | s1 (S11) | element at (4.5, 15.25, 0) | -0.3124 | -0.28116 | -0.28116 | +10.00% | 10.00% | 0.9000 | CHECK |
| web ply 5 (0 deg) top | s2 (S22) | element at (4.5, 15.25, 0) | -0.0079506 | -0.0079506 | -0.0079506 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 5 (0 deg) top | t12 (S12) | element at (43.5, -15.25, 0) | +0.0095555 | +0.0095555 | +0.0095555 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 6 (90 deg) bottom | s1 (S11) | element at (40.5, -15.25, 0) | +0.014348 | +0.012913 | +0.012913 | -10.00% | 10.00% | 0.9000 | CHECK |
| web ply 6 (90 deg) bottom | s2 (S22) | element at (4.5, 15.25, 0) | -0.025702 | -0.025702 | -0.025702 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 6 (90 deg) bottom | t12 (S12) | element at (43.5, -15.25, 0) | -0.0095555 | -0.0095555 | -0.0095555 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 6 (90 deg) top | s1 (S11) | element at (40.5, -15.25, 0) | +0.024232 | +0.021809 | +0.021809 | -10.00% | 10.00% | 0.9000 | CHECK |
| web ply 6 (90 deg) top | s2 (S22) | element at (43.5, -15.25, 0) | -0.029904 | -0.029904 | -0.029904 | -0.00% | 0.00% | 1.0000 | PASS |
| web ply 6 (90 deg) top | t12 (S12) | element at (43.5, -15.25, 0) | -0.01089 | -0.01089 | -0.01089 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 7 (90 deg) bottom | s1 (S11) | element at (40.5, -15.25, 0) | +0.024232 | +0.021809 | +0.021809 | -10.00% | 10.00% | 0.9000 | CHECK |
| web ply 7 (90 deg) bottom | s2 (S22) | element at (43.5, -15.25, 0) | -0.029904 | -0.029904 | -0.029904 | -0.00% | 0.00% | 1.0000 | PASS |
| web ply 7 (90 deg) bottom | t12 (S12) | element at (43.5, -15.25, 0) | -0.01089 | -0.01089 | -0.01089 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 7 (90 deg) top | s1 (S11) | element at (40.5, -15.25, 0) | +0.034117 | +0.030705 | +0.030705 | -10.00% | 10.00% | 0.9000 | CHECK |
| web ply 7 (90 deg) top | s2 (S22) | element at (43.5, -15.25, 0) | -0.036227 | -0.036227 | -0.036227 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 7 (90 deg) top | t12 (S12) | element at (43.5, -15.25, 0) | -0.012225 | -0.012225 | -0.012225 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 8 (0 deg) bottom | s1 (S11) | element at (43.5, -15.25, 0) | -0.44164 | -0.39748 | -0.39748 | +10.00% | 10.00% | 0.9000 | CHECK |
| web ply 8 (0 deg) bottom | s2 (S22) | element at (43.5, -15.25, 0) | -0.010901 | -0.010901 | -0.010901 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 8 (0 deg) bottom | t12 (S12) | element at (43.5, -15.25, 0) | +0.012225 | +0.012225 | +0.012225 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 8 (0 deg) top | s1 (S11) | element at (43.5, -15.25, 0) | -0.51921 | -0.46729 | -0.46729 | +10.00% | 10.00% | 0.9000 | CHECK |
| web ply 8 (0 deg) top | s2 (S22) | element at (43.5, -15.25, 0) | -0.012691 | -0.012691 | -0.012691 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 8 (0 deg) top | t12 (S12) | element at (43.5, -15.25, 0) | +0.01356 | +0.01356 | +0.01356 | +0.00% | 0.00% | 1.0000 | PASS |
| section force (N/mm) | N11 (SF1) | element at (1.5, 1.566, -11.16) | -0.088298 | -0.088298 | -0.088298 | -0.00% | 0.00% | 1.0000 | PASS |
| section force (N/mm) | N22 (SF2) | element at (43.5, -12.18, -0.3712) | -0.0051189 | -0.0051189 | -0.0051189 | +0.00% | 0.00% | 1.0000 | PASS |
| section force (N/mm) | N12 (SF3) | element at (4.5, -7.512, -4.29) | -0.019279 | -0.019279 | -0.019279 | +0.00% | 0.00% | 1.0000 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (1.5, -15.25, 0) | +0.0026291 | +0.0026291 | +0.0026291 | +0.00% | 0.00% | 1.0000 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (40.5, -15.25, 0) | +0.00023542 | +0.00023542 | +0.00023542 | -0.00% | 0.00% | 1.0000 | PASS |
| section moment (N mm/mm) | M12 (SM3) | element at (7.5, -15.25, 0) | -0.00011671 | -0.00011671 | -0.00011671 | -0.00% | 0.00% | 1.0000 | PASS |

**73/97 PASS, 24 CHECK.**

Pictures: `omega_M014_0_90s_along_x.png`, `omega_M014_0_90s_deformed.png`, `omega_M014_0_90s_fields.png`, `omega_M014_0_90s_parity.png`
