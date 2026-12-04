# it027_L028_Y001_S027: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\12-03-26 (Orchestrator)\trac_1m_comp25N_k1_hub35\iterations\it027\results\it027_L028_Y001_S027.npz`
- Abaqus results: `Code for Project\12-03-26 (Orchestrator)\trac_1m_comp25N_k1_hub35\iterations\it027\it027_L028_Y001_S027_S4R_2p9mm_odb.npz` (ODB `it027_L028_Y001_S027_S4R_2p9mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 8304 OpenSees shell nodes, 8304 Abaqus nodes; 7935 OpenSees facets, 7935 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 3.01e-05 mm, element centroids 2.57e-05 mm (element size 2.9 mm): **same mesh**
- laminates: flange: 6900 facets, [0/0/0]; web: 1035 facets, [0/0/0/0/0/0]
- section points: 18 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (797.1, 10.3, 21.06) | +0.19659 | +0.19952 | +0.19953 | +1.49% | 1.34% | 1.0094 | PASS |
| displacement | uy | node at (1000, -9.129, 33.51) | -68.279 | -70.413 | -70.413 | -3.12% | 3.15% | 1.0315 | CHECK |
| displacement | uz | node at (1000, -9.129, 33.51) | -29.22 | -30.009 | -30.009 | -2.70% | 2.85% | 1.0273 | PASS |
| rotation | rx | node at (991.3, -9.129, 33.51) | +2.4646 | +2.5436 | +2.5436 | +3.21% | 3.20% | 1.0320 | CHECK |
| rotation | ry | node at (533.3, -9.129, 33.51) | +0.040748 | +0.041838 | +0.041839 | +2.68% | 2.98% | 1.0271 | PASS |
| rotation | rz | node at (513, -9.129, 33.51) | -0.097793 | -0.10086 | -0.10086 | -3.14% | 3.07% | 1.0307 | CHECK |
| displacement | |u| | node at (1000, -9.129, 33.51) | +74.269 | +76.541 | +76.541 | +3.06% | 3.10% | 1.0309 | CHECK |
| rigid end x0 | ux | reference point (2.3e-07 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (2.3e-07 from the OpenSees node) | +0 | -1.4013e-45 | -1.4013e-45 |  | 140129846432481691111806434785566107465367142678540215684332028609181211162206053456514613980513188195726163921902580937390799512478124937027992961050958638832948367009146739738065018436988596674594863808535127709645584509689525440933954837646744165426397184.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (2.3e-07 from the OpenSees node) | +0 | -5e-36 | -5e-36 |  | 500000009001254685209450380365002325448683714329087206536248123232389142957699153862920801106711790284725361196508555927085717222933189412483864823529241749890725179884068053751745559389784836781146371184610828512116353291750048280335176830611646645557758927203991552.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (2.3e-07 from the OpenSees node) | +0 | +2.3822e-44 | +2.3822e-44 |  | 2382207389352188722228651659835206730591834262650152478054611197092447948172471661704599486398195913241615983186126712963923949338395162145920673721388836538706698029832174391166474995372747909615799541097841072148114872121175524569114240090088805647593242624.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (2.3e-07 from the OpenSees node) | +0 | +5e-33 | +5e-33 |  | 500000011871113967168952514311546649897388239278867902429420617764511229045590340717723279673464168745251183074643929504493471416767076883347106767276165310704818531727666698551340527776771429654219565443858232859044289691099055752408986830609750136795040644992728039424.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (2.3e-07 from the OpenSees node) | +0 | -1.3579e-42 | -1.3579e-42 |  | 135785821193074767835856237218373622171497418125071166680726153939722589679843383539621751232908481489063632436096087827631522061781708955739561048710147811287651471429762014048741201958669924389025831301479380678786573528325568071144708545097399987775018631168.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (2.3e-07 from the OpenSees node) | +0.017113 | +0.01722 | +0.01722 | +0.63% | 0.63% | 1.0063 | PASS |
| rigid end xL | uy | reference point (2.3e-07 from the OpenSees node) | -15.986 | -16.443 | -16.443 | -2.86% | 2.86% | 1.0286 | PASS |
| rigid end xL | uz | reference point (2.3e-07 from the OpenSees node) | -7.6413 | -7.7383 | -7.7383 | -1.27% | 1.27% | 1.0127 | PASS |
| rigid end xL | rx | reference point (2.3e-07 from the OpenSees node) | +2.464 | +2.543 | +2.543 | +3.21% | 3.21% | 1.0321 | CHECK |
| rigid end xL | ry | reference point (2.3e-07 from the OpenSees node) | +0.0084936 | +0.0085491 | +0.0085491 |  | 0.65% | 1.0065 | PASS (~0) |
| rigid end xL | rz | reference point (2.3e-07 from the OpenSees node) | -0.0083794 | -0.0084857 | -0.0084857 |  | 1.27% | 1.0127 | PASS (~0) |
| membrane strain | exx (SE1) | element at (1.449, 9.157, 20.07) | +0.00040324 | +0.00041439 | +0.00041439 | +2.76% | 1.86% | 1.0131 | PASS |
| membrane strain | eyy (SE2) | element at (4.348, 9.157, 20.07) | -0.00012026 | -0.00012923 | -0.00012923 | -7.47% | 2.18% | 1.0139 | CHECK |
| membrane strain | gxy (SE3) | element at (833.3, -0.1622, 4.388) | -0.00048874 | -0.00049221 | -0.00049227 | -0.71% | 1.47% | 1.0041 | PASS |
| curvature | kxx (SK2) | element at (1.449, -4.65, 24.3) | -0.00087202 | -0.00088943 | -0.00088943 | -2.00% | 3.29% | 1.0318 | PASS |
| curvature | kyy (SK1) | element at (100, -0.03245, 1.464) | +0.0011168 | +0.0011325 | +0.0011325 | +1.40% | 5.07% | 1.0106 | PASS |
| curvature | kxy (SK3) | element at (500, -2.739, 18.77) | -0.0071817 | -0.0074111 | -0.0074111 | -3.19% | 3.15% | 1.0314 | CHECK |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (1.449, 9.157, 20.07) | +122.38 | +125.24 | +125.24 | +2.34% | 2.03% | 1.0145 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (1.449, -3.633, 21.56) | +0.66179 | +0.67898 | +0.67898 | +2.60% | 5.31% | 1.0110 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (500, 5.085, 15.6) | +2.0096 | +2.056 | +2.056 | +2.31% | 3.19% | 1.0211 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (1.449, 9.157, 20.07) | +124.21 | +127.45 | +127.45 | +2.61% | 2.06% | 1.0146 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (1.449, -3.633, 21.56) | +0.60483 | +0.62007 | +0.62007 | +2.52% | 5.87% | 1.0092 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (91.3, -0.1622, 4.388) | -1.6539 | -1.6664 | -1.667 | -0.75% | 1.95% | 1.0046 | PASS |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (1.449, 9.157, 20.07) | +124.21 | +127.45 | +127.45 | +2.61% | 2.06% | 1.0146 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (1.449, -3.633, 21.56) | +0.60483 | +0.62007 | +0.62007 | +2.52% | 5.87% | 1.0092 | PASS |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (91.3, -0.1622, 4.388) | -1.6539 | -1.6664 | -1.667 | -0.75% | 1.95% | 1.0046 | PASS |
| flange ply 2 (0 deg) top | s1 (S11) | element at (1.449, 9.157, 20.07) | +126.04 | +129.65 | +129.65 | +2.87% | 2.10% | 1.0147 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (1.449, -3.633, 21.56) | +0.54787 | +0.56115 | +0.56115 | +2.42% | 5.74% | 1.0111 | PASS |
| flange ply 2 (0 deg) top | t12 (S12) | element at (500, -0.1622, 4.388) | -2.2951 | -2.3161 | -2.3161 | -0.92% | 1.57% | 1.0095 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (1.449, 9.157, 20.07) | +126.04 | +129.65 | +129.65 | +2.87% | 2.10% | 1.0147 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (1.449, -3.633, 21.56) | +0.54787 | +0.56115 | +0.56115 | +2.42% | 5.74% | 1.0111 | PASS |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (500, -0.1622, 4.388) | -2.2951 | -2.3161 | -2.3161 | -0.92% | 1.57% | 1.0095 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (4.348, 9.157, 20.07) | +128.47 | +131.67 | +131.86 | +2.49% | 2.14% | 1.0149 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (1.449, -3.633, 21.56) | +0.49091 | +0.50224 | +0.50224 | +2.31% | 5.24% | 1.0119 | PASS |
| flange ply 3 (0 deg) top | t12 (S12) | element at (500, -0.1622, 4.388) | -3.2522 | -3.3014 | -3.3014 | -1.51% | 2.19% | 1.0188 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (1.449, 9.399e-17, -7.675) | -125.75 | -128.08 | -128.08 | -1.85% | 1.05% | 1.0096 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (1.449, 2.82e-16, -4.605) | -0.52643 | -0.57373 | -0.57373 | -8.99% | 5.66% | 1.0150 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (500, 9.399e-17, -7.675) | +2.6666 | +2.7445 | +2.7445 | +2.92% | 3.93% | 1.0374 | PASS |
| web ply 1 (0 deg) top | s1 (S11) | element at (1.449, 9.399e-17, -7.675) | -120.73 | -122.92 | -122.92 | -1.81% | 1.00% | 1.0092 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (1.449, 2.82e-16, -4.605) | -0.49291 | -0.53693 | -0.53693 | -8.93% | 6.67% | 1.0067 | CHECK |
| web ply 1 (0 deg) top | t12 (S12) | element at (500, 9.399e-17, -7.675) | +1.7158 | +1.769 | +1.769 | +3.10% | 4.50% | 1.0405 | CHECK |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (1.449, 9.399e-17, -7.675) | -120.73 | -122.92 | -122.92 | -1.81% | 1.00% | 1.0092 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (1.449, 2.82e-16, -4.605) | -0.49291 | -0.53693 | -0.53693 | -8.93% | 6.67% | 1.0067 | CHECK |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (500, 9.399e-17, -7.675) | +1.7158 | +1.769 | +1.769 | +3.10% | 4.50% | 1.0405 | CHECK |
| web ply 2 (0 deg) top | s1 (S11) | element at (1.449, 9.399e-17, -7.675) | -115.71 | -117.75 | -117.75 | -1.76% | 0.95% | 1.0088 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (1.449, 2.82e-16, -4.605) | -0.4594 | -0.50013 | -0.50013 | -8.87% | 8.54% | 0.9906 | CHECK |
| web ply 2 (0 deg) top | t12 (S12) | element at (1.449, 9.399e-17, -7.675) | -1.06 | -0.97175 | -0.99933 | +8.32% | 6.19% | 1.0335 | CHECK |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (1.449, 9.399e-17, -7.675) | -115.71 | -117.75 | -117.75 | -1.76% | 0.95% | 1.0088 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (1.449, 2.82e-16, -4.605) | -0.4594 | -0.50013 | -0.50013 | -8.87% | 8.54% | 0.9906 | CHECK |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (1.449, 9.399e-17, -7.675) | -1.06 | -0.97175 | -0.99933 | +8.32% | 6.19% | 1.0335 | CHECK |
| web ply 3 (0 deg) top | s1 (S11) | element at (1.449, 9.399e-17, -7.675) | -110.69 | -112.59 | -112.59 | -1.72% | 0.91% | 1.0085 | PASS |
| web ply 3 (0 deg) top | s2 (S22) | element at (1.449, 2.82e-16, -4.605) | -0.42588 | -0.46334 | -0.46334 | -8.80% | 11.13% | 0.9699 | CHECK |
| web ply 3 (0 deg) top | t12 (S12) | element at (1.449, 9.399e-17, -7.675) | -1.0688 | -0.97992 | -1.026 | +8.31% | 2.34% | 1.0001 | CHECK |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (1.449, 9.399e-17, -7.675) | -110.69 | -112.59 | -112.59 | -1.72% | 0.91% | 1.0085 | PASS |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (1.449, 2.82e-16, -4.605) | -0.42588 | -0.46334 | -0.46334 | -8.80% | 11.13% | 0.9699 | CHECK |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (1.449, 9.399e-17, -7.675) | -1.0688 | -0.97992 | -1.026 | +8.31% | 2.34% | 1.0001 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (1.449, 9.399e-17, -7.675) | -105.67 | -107.43 | -107.43 | -1.66% | 0.86% | 1.0081 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (1.449, 2.82e-16, -4.605) | -0.39236 | -0.42654 | -0.42654 | -8.71% | 10.77% | 0.9895 | CHECK |
| web ply 4 (0 deg) top | t12 (S12) | element at (500, 4.7e-16, -1.535) | -1.7007 | -1.7303 | -1.7303 | -1.74% | 2.06% | 1.0170 | PASS |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (1.449, 9.399e-17, -7.675) | -105.67 | -107.43 | -107.43 | -1.66% | 0.86% | 1.0081 | PASS |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (1.449, 2.82e-16, -4.605) | -0.39236 | -0.42654 | -0.42654 | -8.71% | 10.77% | 0.9895 | CHECK |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (500, 4.7e-16, -1.535) | -1.7007 | -1.7303 | -1.7303 | -1.74% | 2.06% | 1.0170 | PASS |
| web ply 5 (0 deg) top | s1 (S11) | element at (1.449, 9.399e-17, -7.675) | -100.65 | -102.26 | -102.26 | -1.60% | 0.81% | 1.0077 | PASS |
| web ply 5 (0 deg) top | s2 (S22) | element at (1.449, 2.82e-16, -4.605) | -0.35885 | -0.38974 | -0.38974 | -8.61% | 8.09% | 1.0184 | CHECK |
| web ply 5 (0 deg) top | t12 (S12) | element at (500, 4.7e-16, -1.535) | -2.6525 | -2.7085 | -2.7085 | -2.11% | 2.37% | 1.0222 | PASS |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (1.449, 9.399e-17, -7.675) | -100.65 | -102.26 | -102.26 | -1.60% | 0.81% | 1.0077 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (1.449, 2.82e-16, -4.605) | -0.35885 | -0.38974 | -0.38974 | -8.61% | 8.09% | 1.0184 | CHECK |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (500, 4.7e-16, -1.535) | -2.6525 | -2.7085 | -2.7085 | -2.11% | 2.37% | 1.0222 | PASS |
| web ply 6 (0 deg) top | s1 (S11) | element at (27.54, 9.399e-17, -7.675) | -95.895 | -96.649 | -97.102 | -0.79% | 0.77% | 1.0074 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (1.449, 2.82e-16, -4.605) | -0.32533 | -0.35294 | -0.35294 | -8.49% | 6.35% | 1.0291 | CHECK |
| web ply 6 (0 deg) top | t12 (S12) | element at (500, 4.7e-16, -1.535) | -3.6044 | -3.6868 | -3.6868 | -2.28% | 2.54% | 1.0245 | PASS |
| section force (N/mm) | N11 (SF1) | element at (1.449, 9.399e-17, -7.675) | -23.245 | -23.644 | -23.644 | -1.72% | 1.53% | 1.0111 | PASS |
| section force (N/mm) | N22 (SF2) | element at (1.449, 2.82e-16, -4.605) | -0.089435 | -0.097301 | -0.097301 | -8.80% | 8.40% | 0.9956 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (1.449, 9.399e-17, -7.675) | -0.22444 | -0.20578 | -0.21547 | +8.31% | 1.60% | 1.0036 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (998.6, 9.399e-17, -7.675) | -0.11465 | -0.11781 | -0.11781 | -2.76% | 3.12% | 1.0310 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (989.9, 2.82e-16, -4.605) | -0.0010106 | -0.0010745 | -0.0010745 | -6.32% | 4.75% | 1.0186 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (500, 2.82e-16, -4.605) | -0.021017 | -0.021773 | -0.021773 | -3.60% | 3.08% | 1.0305 | CHECK |

**56/85 PASS, 29 CHECK.**

Pictures: `it027_L028_Y001_S027_along_x.png`, `it027_L028_Y001_S027_deformed.png`, `it027_L028_Y001_S027_fields.png`, `it027_L028_Y001_S027_parity.png`

## Verifier judgment (12-03-26)

**Verdict: the two models agree (no modelling error found).** Abaqus is uniformly about 3% more flexible in torsion than OpenSees. The difference is just above the 3% tolerance, but it is a smooth, uniform stiffness offset. It is not a sign, factor-2 or pattern error.

- Matching: same mesh (8304 nodes / 7935 elements, pairing distance 3e-5 mm vs 2.9 mm elements), both reference points matched (2.3e-7 mm), axis order [0,1,2], linear step "Load", Abaqus/Standard 2026, S4R.
- Load case (from meta): cantilever, x0 rigid end clamped, -5 N in z at the xL rigid end, linear analysis. The response is torsion-dominated: the tip twist is rx = 2.46 rad (OpenSees) / 2.54 rad (Abaqus).
- Torsion-driven CHECKs (uy max -3.12%, |u| +3.06%, rx +3.21%, rz -3.14%, kxy -3.19%, M12 -3.60%): all have least-squares scale 1.03 and rel. RMS about 3%. The along_x plot shows kxy offset by about 3% along the whole span, including midspan, so the offset is not concentrated at supports. The parity points lie on a straight line with slope 1.03. The bending/axial quantities (uz tip -1.3%, s1 in all plies 1-3%, N11, M11) pass. This is consistent with a small St Venant/warping torsion stiffness difference between S4R and ASDShellQ4 (-noeas) on thin 0.105/0.21 mm walls. The earlier bending-dominated verifications in this study (it001, it013, it021) agree within 2% on displacements, which supports this reading.
- Local CHECKs (eyy -7.5% at x=4.3, web s2 -8.6 to -9.0% and t12 +8.3% at x=1.45, N22/N12 at x=1.45, M22 -6.3% at x=990): these lie in the elements next to the clamped or loaded rigid end, and the quantities are small (s2 < 0.6 MPa against s1 about 128 MPa). This is an expected discretization difference. Rel. RMS for web s2 reaches 11% only because the s2 field is near zero.
- `<job>_results.txt` top-ply CHECK (s1 Abaqus -97.1 vs OpenSees +128.5): this is an artifact of the script's own summary. It sets Abaqus section point 18, which exists only in the 6-ply web, against the OpenSees peak in the 3-ply flange. compare_results pairs the plies per laminate: flange ply 3 top s1 is +128.5 vs +131.7 (+2.5%) and web ply 6 top s1 is -95.9 vs -96.6 (-0.8%). It is not an error.
- Tool cosmetic issue: on the x0 rigid end, rel. RMS prints huge percentages because the OpenSees values are exactly 0 (Abaqus about 1e-33 to 1e-45). The verdict (PASS ~0) is correct.
- Caveat for design use: a linear tip twist of about 2.5 rad (about 140 deg) under 5 N is far outside the small-rotation range. Both solvers agree on the linear answer, but the true response needs a nonlinear (corotational / NLGEOM) run.
- To settle the 3% torsion offset: run both models at 1.45 mm elements, and ideally Abaqus with S4 as well as S4R.
