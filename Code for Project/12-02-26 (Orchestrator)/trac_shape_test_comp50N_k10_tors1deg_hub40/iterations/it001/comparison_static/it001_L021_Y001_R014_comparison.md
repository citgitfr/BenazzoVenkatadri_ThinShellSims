# it001_L021_Y001_R014: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\12-02-26 (Orchestrator)\trac_shape_test_comp50N_k10_tors1deg_hub40\iterations\it001\results\it001_L021_Y001_R014.npz`
- Abaqus results: `Code for Project\12-02-26 (Orchestrator)\trac_shape_test_comp50N_k10_tors1deg_hub40\iterations\it001\it001_L021_Y001_R014_S4R_5mm_odb.npz` (ODB `it001_L021_Y001_R014_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 9648 OpenSees shell nodes, 9648 Abaqus nodes; 9400 OpenSees facets, 9400 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 4e-06 mm, element centroids 2.44e-06 mm (element size 5 mm): **same mesh**
- laminates: flange: 8800 facets, [0/0/0]; web: 600 facets, [0/0/0/0/0/0]
- section points: 18 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (925, 0, -17) | -0.28994 | -0.29048 | -0.29048 | -0.19% | 0.17% | 1.0017 | PASS |
| displacement | uy | node at (180, 2.563, 19.86) | -0.1156 | -0.11487 | -0.11487 | +0.63% | 0.68% | 0.9960 | PASS |
| displacement | uz | node at (1000, 65.83, 77.22) | -4.158 | -4.1644 | -4.1644 | -0.15% | 0.15% | 1.0015 | PASS |
| rotation | rx | node at (85, -0.161, 5.015) | -0.0093593 | -0.0092347 | +0.0092347 | +1.33% | 1.57% | 0.9932 | PASS |
| rotation | ry | node at (990, -56.05, 75) | +0.006497 | +0.0065637 | +0.0065637 | +1.03% | 1.14% | 1.0013 | PASS |
| rotation | rz | node at (5, 0.6433, 10.01) | -0.0033001 | -0.0032899 | -0.0032899 | +0.31% | 10.62% | 0.9876 | CHECK |
| displacement | |u| | node at (1000, 0, -17) | +4.1678 | +4.1743 | +4.1743 | +0.15% | 0.15% | 1.0015 | PASS |
| rigid end x0 | ux | reference point (3.4e-07 from the OpenSees node) | +0 | -4.396e-35 | -4.396e-35 |  | 4395965745864820592254202888547875553053179893470381750562515583151642396053231799032618924547626642662301138790257579535587384265826631200655296205809714191418525183765519413644142201929930470198268748321530475338623378612810306981681261356198381737956449859332472832.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (3.4e-07 from the OpenSees node) | +0 | -3.475e-37 | -3.475e-37 |  | 34749520390514129456398055056038712284095156198612743858704402858735449203804108648086970444884378985222641490998343348060003347385895632139452564978068442104304598914996370707918083977414626276890968632455874281070133594435193201380128306657404158344785044592132096.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (3.4e-07 from the OpenSees node) | +0 | -4.9929e-35 | -4.9929e-35 |  | 4992919716751728902103186044667819229632227507549937983729318356132920368937873353045719460682168921379537884694217962701145942276620014151081058309474216903548346549587764047661846108627999406496520896756145527509942539019126380696518068749816053439631619247296217088.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (3.4e-07 from the OpenSees node) | +0 | +7.2106e-36 | +7.2106e-36 |  | 721061967070926030288335851300319442667989497269203860867428037855469980328612335273453100754510541839460106711914422523629501717424811433615467447583065151749406885383167556046019054830822976485699881726163481032566552010419770576050490783731972688540473453405274112.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (3.4e-07 from the OpenSees node) | +0 | +4.8521e-32 | +4.8521e-32 |  | 4852060407771911397729425299377531870924826892660935638447263895213528139536826008825730028350213707424291077730495385738570360312759721371642316484593350689040513563006077660966560661092894441785188706455042427001436817968582319515794774834346387342338150860043929518080.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (3.4e-07 from the OpenSees node) | +0 | -2.7865e-33 | -2.7865e-33 |  | 278652717471048756551995434879059609091661982852239532997525923112448664619633777914774189249711874019297080197572710822165730100220323052093950912761085005793607028570222810362005689225768574112465729049574343523877907574054751749892295592413364294130806532366942601216.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (3.4e-07 from the OpenSees node) | +0.019528 | +0.01956 | +0.01956 | +0.17% | 0.17% | 1.0017 | PASS |
| rigid end xL | uy | reference point (3.4e-07 from the OpenSees node) | +1.441e-10 | +5.8129e-17 | +5.8129e-17 |  | 100.00% | 0.0000 | PASS (~0) |
| rigid end xL | uz | reference point (3.4e-07 from the OpenSees node) | -4.158 | -4.1644 | -4.1644 | -0.15% | 0.15% | 1.0015 | PASS |
| rigid end xL | rx | reference point (3.4e-07 from the OpenSees node) | -1.5946e-11 | +2.8912e-16 | +2.8912e-16 |  | 100.00% | -0.0000 | PASS (~0) |
| rigid end xL | ry | reference point (3.4e-07 from the OpenSees node) | +0.0050904 | +0.0050988 | +0.0050988 | +0.17% | 0.17% | 1.0017 | PASS |
| membrane strain | exx (SE1) | element at (2.5, 1.735e-16, -14.17) | -0.00061792 | -0.00062499 | -0.00062499 | -1.14% | 0.21% | 1.0017 | PASS |
| membrane strain | eyy (SE2) | element at (27.5, 1.735e-16, -14.17) | +0.00017649 | +0.00018006 | +0.00018006 | +2.03% | 0.91% | 1.0028 | PASS |
| membrane strain | gxy (SE3) | element at (17.5, 8.922, 36.19) | +0.00076283 | +0.00076081 | +0.00076299 | -0.26% | 0.38% | 1.0008 | PASS |
| curvature | kxx (SK2) | element at (2.5, 1.044, 12.49) | +0.00057715 | +0.00057287 | +0.00057287 | -0.74% | 4.92% | 0.9996 | PASS |
| curvature | kyy (SK1) | element at (87.5, -0.0805, 2.508) | +0.0018645 | +0.0018396 | +0.0018396 | -1.33% | 1.83% | 0.9890 | PASS |
| curvature | kxy (SK3) | element at (7.5, 0.0805, 2.508) | -0.00060744 | -0.00062143 | -0.00062143 | -2.30% | 8.91% | 1.0111 | PASS |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (2.5, -63.37, 76.74) | +86.018 | +85.728 | +85.728 | -0.34% | 0.20% | 1.0017 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (2.5, 0.0805, 2.508) | -0.81384 | -0.83625 | -0.83625 | -2.75% | 2.63% | 0.9889 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (502.5, 8.922, 36.19) | +3.562 | +3.5652 | +3.5652 | +0.09% | 0.22% | 1.0009 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (2.5, -63.37, 76.74) | +84.077 | +84.197 | +84.197 | +0.14% | 0.19% | 1.0017 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (2.5, 0.0805, 2.508) | -0.7515 | -0.77129 | -0.77129 | -2.63% | 4.05% | 0.9896 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (502.5, 8.922, 36.19) | +3.5542 | +3.5575 | +3.5575 | +0.09% | 0.22% | 1.0009 | PASS |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (2.5, -63.37, 76.74) | +84.077 | +84.197 | +84.197 | +0.14% | 0.19% | 1.0017 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (2.5, 0.0805, 2.508) | -0.7515 | -0.77129 | -0.77129 | -2.63% | 4.05% | 0.9896 | PASS |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (502.5, 8.922, 36.19) | +3.5542 | +3.5575 | +3.5575 | +0.09% | 0.22% | 1.0009 | PASS |
| flange ply 2 (0 deg) top | s1 (S11) | element at (7.5, -63.37, 76.74) | +82.21 | +82.176 | +82.666 | -0.04% | 0.19% | 1.0017 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (2.5, 0.0805, 2.508) | -0.68917 | -0.70633 | -0.70633 | -2.49% | 3.54% | 0.9912 | PASS |
| flange ply 2 (0 deg) top | t12 (S12) | element at (17.5, 8.922, 36.19) | +3.5596 | +3.5501 | +3.5631 | -0.27% | 0.22% | 1.0009 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (7.5, -63.37, 76.74) | +82.21 | +82.176 | +82.666 | -0.04% | 0.19% | 1.0017 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (2.5, 0.0805, 2.508) | -0.68917 | -0.70633 | -0.70633 | -2.49% | 3.54% | 0.9912 | PASS |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (17.5, 8.922, 36.19) | +3.5596 | +3.5501 | +3.5631 | -0.27% | 0.22% | 1.0009 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (12.5, -63.37, 76.74) | +81.862 | +81.759 | +81.759 | -0.13% | 0.20% | 1.0017 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (7.5, 0.4022, 7.513) | -0.74523 | -0.76727 | -0.76727 | -2.96% | 2.04% | 0.9897 | PASS |
| flange ply 3 (0 deg) top | t12 (S12) | element at (17.5, 8.922, 36.19) | +3.5692 | +3.5596 | +3.5783 | -0.27% | 0.22% | 1.0009 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -137.42 | -138.96 | -138.96 | -1.12% | 0.27% | 1.0018 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (2.5, 5.205e-16, -8.5) | -0.92538 | -0.98875 | -0.98875 | -6.85% | 8.31% | 0.9731 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.2626 | -2.0553 | -2.1956 | +9.16% | 2.59% | 0.9946 | CHECK |
| web ply 1 (0 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -137.42 | -138.96 | -138.96 | -1.12% | 0.27% | 1.0018 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (2.5, 5.205e-16, -8.5) | -0.92538 | -0.98875 | -0.98875 | -6.85% | 8.31% | 0.9731 | CHECK |
| web ply 1 (0 deg) top | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.2626 | -2.0553 | -2.1956 | +9.16% | 2.59% | 0.9946 | CHECK |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -137.42 | -138.96 | -138.96 | -1.12% | 0.27% | 1.0018 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (2.5, 5.205e-16, -8.5) | -0.92538 | -0.98875 | -0.98875 | -6.85% | 8.31% | 0.9731 | CHECK |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.2626 | -2.0553 | -2.1956 | +9.16% | 2.59% | 0.9946 | CHECK |
| web ply 2 (0 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -137.42 | -138.96 | -138.96 | -1.12% | 0.27% | 1.0018 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (2.5, 5.205e-16, -8.5) | -0.92538 | -0.98875 | -0.98875 | -6.85% | 8.31% | 0.9731 | CHECK |
| web ply 2 (0 deg) top | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.2626 | -2.0553 | -2.1956 | +9.16% | 2.59% | 0.9946 | CHECK |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -137.42 | -138.96 | -138.96 | -1.12% | 0.27% | 1.0018 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (2.5, 5.205e-16, -8.5) | -0.92538 | -0.98875 | -0.98875 | -6.85% | 8.31% | 0.9731 | CHECK |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.2626 | -2.0553 | -2.1956 | +9.16% | 2.59% | 0.9946 | CHECK |
| web ply 3 (0 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -137.42 | -138.96 | -138.96 | -1.12% | 0.27% | 1.0018 | PASS |
| web ply 3 (0 deg) top | s2 (S22) | element at (2.5, 5.205e-16, -8.5) | -0.92538 | -0.98875 | -0.98875 | -6.85% | 8.31% | 0.9731 | CHECK |
| web ply 3 (0 deg) top | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.2626 | -2.0553 | -2.1956 | +9.16% | 2.59% | 0.9946 | CHECK |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -137.42 | -138.96 | -138.96 | -1.12% | 0.27% | 1.0018 | PASS |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (2.5, 5.205e-16, -8.5) | -0.92538 | -0.98875 | -0.98875 | -6.85% | 8.31% | 0.9731 | CHECK |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.2626 | -2.0553 | -2.1956 | +9.16% | 2.59% | 0.9946 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -137.42 | -138.96 | -138.96 | -1.12% | 0.27% | 1.0018 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (2.5, 5.205e-16, -8.5) | -0.92538 | -0.98875 | -0.98875 | -6.85% | 8.31% | 0.9731 | CHECK |
| web ply 4 (0 deg) top | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.2626 | -2.0553 | -2.1956 | +9.16% | 2.59% | 0.9946 | CHECK |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -137.42 | -138.96 | -138.96 | -1.12% | 0.27% | 1.0018 | PASS |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (2.5, 5.205e-16, -8.5) | -0.92538 | -0.98875 | -0.98875 | -6.85% | 8.31% | 0.9731 | CHECK |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.2626 | -2.0553 | -2.1956 | +9.16% | 2.59% | 0.9946 | CHECK |
| web ply 5 (0 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -137.42 | -138.96 | -138.96 | -1.12% | 0.27% | 1.0018 | PASS |
| web ply 5 (0 deg) top | s2 (S22) | element at (2.5, 5.205e-16, -8.5) | -0.92538 | -0.98875 | -0.98875 | -6.85% | 8.31% | 0.9731 | CHECK |
| web ply 5 (0 deg) top | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.2626 | -2.0553 | -2.1956 | +9.16% | 2.59% | 0.9946 | CHECK |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -137.42 | -138.96 | -138.96 | -1.12% | 0.27% | 1.0018 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (2.5, 5.205e-16, -8.5) | -0.92538 | -0.98875 | -0.98875 | -6.85% | 8.31% | 0.9731 | CHECK |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.2626 | -2.0553 | -2.1956 | +9.16% | 2.59% | 0.9946 | CHECK |
| web ply 6 (0 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -137.42 | -138.96 | -138.96 | -1.12% | 0.27% | 1.0018 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (2.5, 5.205e-16, -8.5) | -0.92538 | -0.98875 | -0.98875 | -6.85% | 8.31% | 0.9731 | CHECK |
| web ply 6 (0 deg) top | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.2626 | -2.0553 | -2.1956 | +9.16% | 2.59% | 0.9946 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (2.5, 1.735e-16, -14.17) | -28.859 | -29.183 | -29.183 | -1.12% | 0.24% | 1.0017 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.5, 5.205e-16, -8.5) | -0.19433 | -0.20764 | -0.20764 | -6.85% | 6.92% | 0.9825 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (2.5, 1.735e-16, -14.17) | -0.47515 | -0.43162 | -0.46109 | +9.16% | 0.66% | 1.0005 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (2.5, 1.044, 12.49) | +0.012406 | +0.012318 | +0.012318 | -0.71% | 4.90% | 0.9994 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (87.5, -0.0805, 2.508) | +0.0012646 | +0.0012478 | +0.0012478 | -1.33% | 1.85% | 0.9890 | PASS |
| section moment (N mm/mm) | M12 (SM3) | element at (7.5, 0.0805, 2.508) | -0.00027307 | -0.00027936 | -0.00027936 |  | 8.91% | 1.0111 | PASS (~0) |

**57/84 PASS, 27 CHECK.**

Pictures: `it001_L021_Y001_R014_along_x.png`, `it001_L021_Y001_R014_deformed.png`, `it001_L021_Y001_R014_fields.png`, `it001_L021_Y001_R014_parity.png`
