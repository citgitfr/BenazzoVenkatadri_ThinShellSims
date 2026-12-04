# omega_M014_0_90s: OpenSeesPy vs Abaqus results

**WARNING: the Abaqus file comes from the stand-in ODB (odb_mock.py), not from an Abaqus run: this is a test of the tools, not a verification.**

- OpenSees results: `_test_out\cases\omega_M014_0_90s.npz`
- Abaqus results: `_test_out\omega_M014_0_90s\web_with_the_single_laminate\job_odb.npz` (ODB `job.odb`, step Load, Abaqus mock, 5 frames)
- 416 OpenSees shell nodes, 416 Abaqus nodes; 390 OpenSees facets, 390 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [2, 0, 1]; node pairing max distance 0 mm, element centroids 0 mm (element size 3 mm): **same mesh**
- laminates: flange: 360 facets, [0/90/90/0]; web: 30 facets, [0/-90/-90/0/0/90/90/0]
- section points: 12 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t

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
| flange ply 1 (0 deg) top | s1 (S11) | element at (4.5, 1.566, -11.16) | -1.1195 | -1.1195 | -1.1195 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.031134 | -0.031134 | -0.031134 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (4.5, -7.512, -4.29) | -0.13752 | -0.13752 | -0.13752 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) bottom | s1 (S11) | element at (7.5, -12.18, 0.3712) | +0.059822 | +0.059822 | +0.059822 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) bottom | s2 (S22) | element at (4.5, 1.566, -11.16) | -0.091683 | -0.091683 | -0.091683 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) bottom | t12 (S12) | element at (4.5, -7.512, -4.29) | +0.13752 | +0.13752 | +0.13752 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) top | s1 (S11) | element at (43.5, -12.18, -0.3712) | -0.059129 | -0.059129 | -0.059129 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) top | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.096911 | -0.096911 | -0.096911 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 2 (90 deg) top | t12 (S12) | element at (4.5, -7.512, -4.29) | +0.13771 | +0.13771 | +0.13771 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (90 deg) bottom | s1 (S11) | element at (43.5, -12.18, -0.3712) | -0.059129 | -0.059129 | -0.059129 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (90 deg) bottom | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.096911 | -0.096911 | -0.096911 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (90 deg) bottom | t12 (S12) | element at (4.5, -7.512, -4.29) | +0.13771 | +0.13771 | +0.13771 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (90 deg) top | s1 (S11) | element at (43.5, -12.18, 0.3712) | +0.071941 | +0.071941 | +0.071941 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (90 deg) top | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.10218 | -0.10218 | -0.10218 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 3 (90 deg) top | t12 (S12) | element at (4.5, -7.512, -4.29) | +0.1379 | +0.1379 | +0.1379 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 4 (0 deg) bottom | s1 (S11) | element at (1.5, 1.566, -11.16) | -1.227 | -1.227 | -1.227 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 4 (0 deg) bottom | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.035088 | -0.035088 | -0.035088 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 4 (0 deg) bottom | t12 (S12) | element at (4.5, -7.512, -4.29) | -0.1379 | -0.1379 | -0.1379 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 4 (0 deg) top | s1 (S11) | element at (1.5, 1.566, -11.16) | -1.2896 | -1.2896 | -1.2896 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 4 (0 deg) top | s2 (S22) | element at (1.5, 1.566, -11.16) | -0.037065 | -0.037065 | -0.037065 | +0.00% | 0.00% | 1.0000 | PASS |
| flange ply 4 (0 deg) top | t12 (S12) | element at (4.5, -7.512, -4.29) | -0.13809 | -0.13809 | -0.13809 | +0.00% | 0.00% | 1.0000 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (1.5, 15.25, 0) | -0.47767 | -0.40463 | -0.40463 | +15.29% | 23.39% | 0.8971 | CHECK |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (1.5, 15.25, 0) | -0.011994 | -0.01036 | -0.01036 | +13.62% | 25.16% | 0.8700 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (37.5, -15.25, 0) | +0.014788 | +0.010328 | +0.010328 | -30.16% | 22.85% | 0.8495 | CHECK |
| web ply 1 (0 deg) top | s1 (S11) | element at (1.5, 15.25, 0) | -0.44115 | -0.3681 | -0.3681 | +16.56% | 24.51% | 0.9170 | CHECK |
| web ply 1 (0 deg) top | s2 (S22) | element at (1.5, 15.25, 0) | -0.011177 | -0.009543 | -0.009543 | +14.62% | 26.73% | 0.8889 | CHECK |
| web ply 1 (0 deg) top | t12 (S12) | element at (37.5, -15.25, 0) | +0.012558 | +0.0080979 | +0.009156 | -35.52% | 24.60% | 0.8557 | CHECK |
| web ply 2 (-90 deg) bottom | s1 (S11) | element at (4.5, -15.25, 0) | +0.03029 | +0.010396 | +0.012763 | -65.68% | 64.45% | 0.3929 | CHECK |
| web ply 2 (-90 deg) bottom | s2 (S22) | element at (1.5, 15.25, 0) | -0.036278 | -0.03034 | -0.03034 | +16.37% | 24.48% | 0.9161 | CHECK |
| web ply 2 (-90 deg) bottom | t12 (S12) | element at (37.5, -15.25, 0) | -0.012558 | -0.0080979 | -0.009156 | +35.52% | 24.60% | 0.8557 | CHECK |
| web ply 2 (-90 deg) top | s1 (S11) | element at (4.5, -15.25, 0) | +0.020343 | +0.00044946 | +0.0079663 | -97.79% | 91.44% | 0.1958 | CHECK |
| web ply 2 (-90 deg) top | s2 (S22) | element at (1.5, 15.25, 0) | -0.033309 | -0.027371 | -0.027371 | +17.83% | 25.37% | 0.9421 | CHECK |
| web ply 2 (-90 deg) top | t12 (S12) | element at (37.5, -15.25, 0) | -0.010328 | -0.0058678 | -0.0084189 | +43.19% | 26.36% | 0.8691 | CHECK |
| web ply 3 (-90 deg) bottom | s1 (S11) | element at (4.5, -15.25, 0) | +0.020343 | +0.00044946 | +0.0079663 | -97.79% | 91.44% | 0.1958 | CHECK |
| web ply 3 (-90 deg) bottom | s2 (S22) | element at (1.5, 15.25, 0) | -0.033309 | -0.027371 | -0.027371 | +17.83% | 25.37% | 0.9421 | CHECK |
| web ply 3 (-90 deg) bottom | t12 (S12) | element at (37.5, -15.25, 0) | -0.010328 | -0.0058678 | -0.0084189 | +43.19% | 26.36% | 0.8691 | CHECK |
| web ply 3 (-90 deg) top | s1 (S11) | element at (4.5, 15.25, 0) | +0.012763 | +0.0031696 | +0.014348 | -75.17% | 143.71% | 0.0464 | CHECK |
| web ply 3 (-90 deg) top | s2 (S22) | element at (1.5, 15.25, 0) | -0.03034 | -0.024403 | -0.025702 | +19.57% | 25.92% | 0.9732 | CHECK |
| web ply 3 (-90 deg) top | t12 (S12) | element at (1.5, 15.25, 0) | -0.009156 | -0.0076817 | -0.0095555 | +16.10% | 28.00% | 0.8915 | CHECK |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (1.5, 15.25, 0) | -0.3681 | -0.29506 | -0.3124 | +19.84% | 25.92% | 0.9744 | CHECK |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (1.5, 15.25, 0) | -0.009543 | -0.007909 | -0.0079506 | +17.12% | 29.00% | 0.9534 | CHECK |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (1.5, 15.25, 0) | +0.009156 | +0.0076817 | +0.0095555 | -16.10% | 28.00% | 0.8915 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (1.5, 15.25, 0) | -0.33158 | -0.25854 | -0.36408 | +22.03% | 26.04% | 1.0080 | CHECK |
| web ply 4 (0 deg) top | s2 (S22) | element at (1.5, 15.25, 0) | -0.008726 | -0.007092 | -0.0091111 | +18.73% | 29.38% | 0.9953 | CHECK |
| web ply 4 (0 deg) top | t12 (S12) | element at (1.5, 15.25, 0) | +0.0084189 | +0.0069446 | +0.01089 | -17.51% | 29.33% | 0.9240 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (1.5, 1.566, -11.16) | -0.088298 | -0.088298 | -0.088298 | -0.00% | 13.31% | 0.9646 | CHECK |
| section force (N/mm) | N22 (SF2) | element at (43.5, -12.18, -0.3712) | -0.0051189 | -0.0051189 | -0.0051189 | +0.00% | 4.15% | 0.9966 | PASS |
| section force (N/mm) | N12 (SF3) | element at (4.5, -7.512, -4.29) | -0.019279 | -0.019279 | -0.019279 | +0.00% | 2.19% | 0.9990 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (1.5, -15.25, 0) | +0.0026291 | +0.00046407 | +0.00051127 | -82.35% | 72.80% | 0.3564 | CHECK |
| section moment (N mm/mm) | M22 (SM2) | element at (40.5, -15.25, 0) | +0.00023542 | +1.2777e-05 | +6.7764e-05 | -94.57% | 79.22% | 0.3355 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (7.5, -15.25, 0) | -0.00011671 | -1.4589e-05 | -1.4589e-05 | +87.50% | 85.68% | 0.1610 | CHECK |

**45/73 PASS, 28 CHECK.**

Pictures: `omega_M014_0_90s_along_x.png`, `omega_M014_0_90s_deformed.png`, `omega_M014_0_90s_fields.png`, `omega_M014_0_90s_parity.png`
