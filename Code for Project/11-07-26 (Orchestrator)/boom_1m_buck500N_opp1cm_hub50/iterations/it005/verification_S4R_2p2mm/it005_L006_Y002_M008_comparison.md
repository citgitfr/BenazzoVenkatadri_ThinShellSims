# it005_L006_Y002_M008: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-07-26 (Orchestrator)\boom_1m_buck500N_opp1cm_hub50\iterations\it005\results\it005_L006_Y002_M008.npz`
- Abaqus results: `Code for Project\11-07-26 (Orchestrator)\boom_1m_buck500N_opp1cm_hub50\iterations\it005\it005_L006_Y002_M008_S4R_2p2mm_odb.npz` (ODB `it005_L006_Y002_M008_S4R_2p2mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 52896 OpenSees shell nodes, 52896 Abaqus nodes; 52780 OpenSees facets, 52780 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 3.03e-05 mm, element centroids 2.39e-05 mm (element size 2.2 mm): **same mesh**
- laminates: flange: 50960 facets, [0/30/0]; web: 1820 facets, [0/-30/0/0/30/0]
- section points: 18 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (995.6, 2.188, -38.41) | -0.52676 | -0.52699 | +0.52699 | -0.04% | 0.04% | 1.0004 | PASS |
| displacement | uy | node at (512.1, -14.49, -34.18) | -0.31681 | -0.31698 | -0.31698 | -0.05% | 0.18% | 1.0012 | PASS |
| displacement | uz | node at (1000, 43, 0) | -9.5873 | -9.5915 | -9.5915 | -0.04% | 0.04% | 1.0004 | PASS |
| rotation | rx | node at (206.6, -26.14, -16.36) | -0.014466 | -0.014443 | +0.014443 | +0.16% | 0.52% | 0.9975 | PASS |
| rotation | ry | node at (989, -43, 0) | +0.016765 | +0.016822 | +0.016822 | +0.34% | 0.31% | 1.0005 | PASS |
| rotation | rz | node at (2.198, 24.27, 22.64) | -0.0045815 | -0.0045464 | -0.0046591 | +0.77% | 9.67% | 0.9906 | CHECK |
| displacement | |u| | node at (1000, 2.188, -38.41) | +9.6021 | +9.6064 | +9.6064 | +0.04% | 0.04% | 1.0004 | PASS |
| rigid end x0 | ux | reference point (5.6e-31 from the OpenSees node) | +0 | +1.1716e-36 | +1.1716e-36 |  | 117157161195319520924402801914873793929632677213360774135678590857435862980217468881029147255840519196252305939555807124598411795736960125991940448236968177274270125173293975189263565401859866868245919049993635949853043169558662574817412122609145901410550517323530240.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (5.6e-31 from the OpenSees node) | +0 | +4.6655e-37 | +4.6655e-37 |  | 46654539601149875603476429219629598214159042188793795266432190587737448692071656900946784636968726257424422961612338370075623049284206067679015450647348791444149052780474298674604918140778809383898569836411879440483843554664256938235009292679464810594551171542679552.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (5.6e-31 from the OpenSees node) | +0 | -4.9929e-35 | -4.9929e-35 |  | 4992942675625768297117865294115399048612159993415223198535046380341706730239216338310179569568985229999337402183715339440165871061833779211924170866721861655458495402671628331194819345510946072198948281487662100391291567671077219059457230652412520148325133463310041088.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (5.6e-31 from the OpenSees node) | +0 | -2.6862e-36 | -2.6862e-36 |  | 268624422487671436413199041257548008498953908434255866841575583083640265518928797663326917149239872747889798951370612636533037316691871319768061022653869245443269327107893072541723035999229560217542582006939510633569737468644367466828842430504723851266120733450829824.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (5.6e-31 from the OpenSees node) | +0 | +5e-32 | +5e-32 |  | 4999999898305948952149859447357490279361344537090441515230193013218204321683499504851753062652075969228903931787379033107568397731844143401251744622698351199941261221411320951201855317435064393993861335054108303240623883094546096306511426138431146531801744707512904450048.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (5.6e-31 from the OpenSees node) | +0 | +4.4395e-35 | +4.4395e-35 |  | 4439519877861451024065506769613499008766480009503682960238714933058330717813503421142977144970188106359628159296371062547262417965682709342784437370937835450104739560751499762034282272368378964043177561291704785935774553787602938567849447615798149441961698484331479040.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (1.1e-12 from the OpenSees node) | -9.5293e-12 | +5.2775e-10 | +5.2775e-10 |  | 5638.21% | -55.3821 | PASS (~0) |
| rigid end xL | uy | reference point (1.1e-12 from the OpenSees node) | -0.086748 | -0.086667 | -0.086667 | +0.09% | 0.09% | 0.9991 | PASS |
| rigid end xL | uz | reference point (1.1e-12 from the OpenSees node) | -9.5873 | -9.5915 | -9.5915 | -0.04% | 0.04% | 1.0004 | PASS |
| rigid end xL | rx | reference point (1.1e-12 from the OpenSees node) | -2.0528e-12 | +1.3191e-11 | +1.3191e-11 |  | 742.59% | -6.4259 | PASS (~0) |
| rigid end xL | ry | reference point (1.1e-12 from the OpenSees node) | +0.013663 | +0.013669 | +0.013669 | +0.04% | 0.04% | 1.0004 | PASS |
| rigid end xL | rz | reference point (1.1e-12 from the OpenSees node) | +0.0008965 | +0.00089727 | +0.00089727 |  | 0.09% | 1.0009 | PASS (~0) |
| membrane strain | exx (SE1) | element at (7.692, -1.094, 38.45) | +0.0010502 | +0.0010512 | +0.0010512 | +0.10% | 0.05% | 1.0004 | PASS |
| membrane strain | eyy (SE2) | element at (9.89, -9.625, -36.67) | +0.00063255 | +0.00064135 | +0.0006502 | +1.39% | 0.46% | 1.0009 | PASS |
| membrane strain | gxy (SE3) | element at (1.099, -7.555, 37.38) | -0.0012727 | -0.0012744 | -0.0012744 | -0.13% | 0.15% | 1.0004 | PASS |
| curvature | kxx (SK2) | element at (1.099, -15.39, -33.55) | -0.0024315 | -0.0024772 | -0.0024772 | -1.88% | 5.40% | 1.0301 | PASS |
| curvature | kyy (SK1) | element at (183.5, -27.67, -6.948) | -0.0025328 | -0.0025287 | +0.0026302 | +0.16% | 1.22% | 0.9972 | PASS |
| curvature | kxy (SK3) | element at (3.297, 26.45, 13.09) | -0.0024911 | -0.0026306 | -0.0026306 | -5.60% | 6.86% | 1.0116 | CHECK |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (5.495, -1.094, -38.45) | -172.29 | -173.24 | +173.24 | -0.55% | 0.08% | 1.0004 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (185.7, -27.67, -6.948) | +2.66 | +2.6593 | -2.6593 | -0.02% | 0.71% | 1.0007 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (1.099, -7.555, 37.38) | -4.9716 | -4.982 | +4.982 | -0.21% | 0.16% | 1.0005 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (5.495, -1.094, 38.45) | +167.59 | +168.01 | +168.01 | +0.26% | 0.06% | 1.0004 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (9.89, 21.55, 27.39) | -2.3461 | -2.4101 | -2.4334 | -2.73% | 0.69% | 1.0009 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (1.099, -7.555, 37.38) | -4.9663 | -4.9742 | +4.9742 | -0.16% | 0.15% | 1.0004 | PASS |
| flange ply 2 (30 deg) bottom | s1 (S11) | element at (3.297, -15.39, -33.55) | -40.218 | -40.101 | -40.101 | +0.29% | 0.20% | 1.0002 | PASS |
| flange ply 2 (30 deg) bottom | s2 (S22) | element at (1.099, -3.275, 38.27) | +6.1124 | +6.0957 | +6.0963 | -0.27% | 0.44% | 1.0004 | PASS |
| flange ply 2 (30 deg) bottom | t12 (S12) | element at (7.692, 1.094, -38.45) | +7.6342 | +7.6844 | +7.6844 | +0.66% | 0.13% | 1.0006 | PASS |
| flange ply 2 (30 deg) top | s1 (S11) | element at (1.099, -15.39, -33.55) | -46.158 | -46.178 | -46.178 | -0.04% | 0.20% | 1.0002 | PASS |
| flange ply 2 (30 deg) top | s2 (S22) | element at (1.099, -3.275, 38.27) | +6.3904 | +6.3797 | +6.3797 | -0.17% | 0.44% | 1.0004 | PASS |
| flange ply 2 (30 deg) top | t12 (S12) | element at (7.692, 1.094, -38.45) | +7.5993 | +7.6448 | +7.6448 | +0.60% | 0.13% | 1.0005 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (1.099, 1.094, 38.45) | +170 | +170.26 | +170.26 | +0.16% | 0.05% | 1.0004 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (9.89, 21.55, 27.39) | -2.3493 | -2.4117 | +2.4764 | -2.66% | 0.71% | 1.0010 | PASS |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (1.099, -7.555, 37.38) | -4.961 | -4.9664 | -4.9664 | -0.11% | 0.15% | 1.0004 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (1.099, 1.094, 38.45) | +182.02 | +182.57 | +182.57 | +0.30% | 0.08% | 1.0004 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (7.692, -26.27, -15.28) | +2.786 | +2.8837 | -2.8837 | +3.50% | 0.74% | 1.0009 | CHECK |
| flange ply 3 (0 deg) top | t12 (S12) | element at (1.099, -7.555, 37.38) | -4.9558 | -4.9586 | -4.9586 | -0.06% | 0.15% | 1.0004 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (998.9, -39.62, 0) | +16.935 | +16.634 | +16.799 | -1.78% | 0.47% | 1.0011 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (996.7, 41.88, 0) | +0.37327 | +0.41316 | +0.41316 | +10.69% | 1.78% | 0.9964 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (985.7, 39.62, 0) | -0.27185 | -0.27431 | -0.30683 | -0.91% | 7.90% | 1.0088 | PASS |
| web ply 1 (0 deg) top | s1 (S11) | element at (998.9, -41.88, 0) | +14.038 | +14.117 | +14.117 | +0.56% | 0.40% | 1.0012 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (996.7, 41.88, 0) | +0.33615 | +0.373 | +0.373 | +10.96% | 1.67% | 0.9963 | CHECK |
| web ply 1 (0 deg) top | t12 (S12) | element at (1.099, -39.62, 0) | -0.22517 | -0.26962 | -0.26962 | -19.74% | 8.32% | 1.0109 | CHECK |
| web ply 2 (-30 deg) bottom | s1 (S11) | element at (998.9, -41.88, 0) | +10.359 | +10.084 | +10.084 | -2.66% | 1.38% | 0.9943 | PASS |
| web ply 2 (-30 deg) bottom | s2 (S22) | element at (1.099, -39.62, 0) | -0.36456 | -0.39089 | -0.39089 | -7.22% | 3.13% | 0.9884 | CHECK |
| web ply 2 (-30 deg) bottom | t12 (S12) | element at (996.7, -41.88, 0) | +0.44508 | +0.46944 | +0.46944 | +5.47% | 0.87% | 1.0024 | CHECK |
| web ply 2 (-30 deg) top | s1 (S11) | element at (998.9, -41.88, 0) | +7.9471 | +7.7854 | +7.7854 | -2.03% | 1.02% | 0.9984 | PASS |
| web ply 2 (-30 deg) top | s2 (S22) | element at (1.099, -39.62, 0) | -0.24731 | -0.27059 | -0.27059 | -9.41% | 2.78% | 0.9906 | CHECK |
| web ply 2 (-30 deg) top | t12 (S12) | element at (996.7, -41.88, 0) | +0.41184 | +0.43568 | +0.43568 | +5.79% | 0.77% | 1.0010 | CHECK |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (998.9, -41.88, 0) | +11.255 | +11.434 | +11.434 | +1.58% | 0.35% | 1.0012 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (996.7, 41.88, 0) | +0.29903 | +0.33283 | +0.33283 | +11.30% | 1.61% | 0.9963 | CHECK |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (1.099, -39.62, 0) | -0.19477 | -0.23241 | -0.23241 | -19.33% | 9.63% | 1.0179 | CHECK |
| web ply 3 (0 deg) top | s1 (S11) | element at (981.3, -41.88, 0) | +8.9203 | +8.9126 | +8.9129 | -0.09% | 0.33% | 1.0012 | PASS |
| web ply 3 (0 deg) top | s2 (S22) | element at (893.4, 41.88, 0) | +0.29044 | +0.28732 | -0.29267 | -1.07% | 1.58% | 0.9963 | PASS |
| web ply 3 (0 deg) top | t12 (S12) | element at (1.099, 39.62, 0) | -0.16436 | -0.1952 | -0.1952 |  | 11.98% | 1.0331 | PASS (~0) |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (981.3, -41.88, 0) | +8.9203 | +8.9126 | +8.9129 | -0.09% | 0.33% | 1.0012 | PASS |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (893.4, 41.88, 0) | +0.29044 | +0.28732 | -0.29267 | -1.07% | 1.58% | 0.9963 | PASS |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (1.099, 39.62, 0) | -0.16436 | -0.1952 | -0.1952 |  | 11.98% | 1.0331 | PASS (~0) |
| web ply 4 (0 deg) top | s1 (S11) | element at (998.9, 41.88, 0) | -11.255 | -11.434 | -11.434 | -1.58% | 0.35% | 1.0012 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (996.7, -41.88, 0) | -0.29903 | -0.33283 | -0.33283 | -11.30% | 1.61% | 0.9963 | CHECK |
| web ply 4 (0 deg) top | t12 (S12) | element at (1.099, 39.62, 0) | -0.19477 | -0.23241 | -0.23241 | -19.33% | 9.63% | 1.0179 | CHECK |
| web ply 5 (30 deg) bottom | s1 (S11) | element at (998.9, 41.88, 0) | -7.9471 | -7.7854 | -7.7854 | +2.03% | 1.02% | 0.9984 | PASS |
| web ply 5 (30 deg) bottom | s2 (S22) | element at (1.099, 39.62, 0) | +0.24731 | +0.27059 | +0.27059 | +9.41% | 2.78% | 0.9906 | CHECK |
| web ply 5 (30 deg) bottom | t12 (S12) | element at (996.7, 41.88, 0) | +0.41184 | +0.43568 | +0.43568 | +5.79% | 0.77% | 1.0010 | CHECK |
| web ply 5 (30 deg) top | s1 (S11) | element at (998.9, 41.88, 0) | -10.359 | -10.084 | -10.084 | +2.66% | 1.38% | 0.9943 | PASS |
| web ply 5 (30 deg) top | s2 (S22) | element at (1.099, 39.62, 0) | +0.36457 | +0.39089 | +0.39089 | +7.22% | 3.13% | 0.9884 | CHECK |
| web ply 5 (30 deg) top | t12 (S12) | element at (996.7, 41.88, 0) | +0.44508 | +0.46944 | +0.46944 | +5.47% | 0.87% | 1.0024 | CHECK |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (998.9, 41.88, 0) | -14.038 | -14.117 | -14.117 | -0.56% | 0.40% | 1.0012 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (996.7, -41.88, 0) | -0.33615 | -0.373 | -0.373 | -10.96% | 1.67% | 0.9963 | CHECK |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (1.099, 39.62, 0) | -0.22518 | -0.26962 | -0.26962 | -19.74% | 8.32% | 1.0109 | CHECK |
| web ply 6 (0 deg) top | s1 (S11) | element at (998.9, 39.62, 0) | -16.935 | -16.634 | -16.799 | +1.78% | 0.47% | 1.0011 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (996.7, -41.88, 0) | -0.37327 | -0.41316 | -0.41316 | -10.69% | 1.78% | 0.9964 | CHECK |
| web ply 6 (0 deg) top | t12 (S12) | element at (985.7, -39.62, 0) | -0.27185 | -0.27431 | -0.30683 | -0.91% | 7.90% | 1.0088 | PASS |
| section force (N/mm) | N11 (SF1) | element at (1.099, -1.094, -38.45) | -12.697 | -12.702 | +12.702 | -0.04% | 0.05% | 1.0004 | PASS |
| section force (N/mm) | N22 (SF2) | element at (1.099, 9.625, 36.67) | +0.47337 | +0.46993 | +0.46993 | -0.73% | 6.04% | 0.9815 | PASS |
| section force (N/mm) | N12 (SF3) | element at (3.297, -26.27, -15.28) | -0.44926 | -0.44481 | +0.44481 | +0.99% | 0.22% | 1.0004 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (998.9, -39.62, 0) | -0.067884 | -0.066756 | -0.066756 | +1.66% | 4.61% | 1.0169 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (998.9, -41.88, 0) | -0.0038591 | -0.0036483 | -0.0036483 | +5.46% | 1.65% | 0.9969 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (998.9, -41.88, 0) | +0.0091173 | +0.0088346 | +0.0088346 | -3.10% | 1.41% | 0.9932 | CHECK |

**62/85 PASS, 23 CHECK.**

Pictures: `it005_L006_Y002_M008_along_x.png`, `it005_L006_Y002_M008_deformed.png`, `it005_L006_Y002_M008_fields.png`, `it005_L006_Y002_M008_parity.png`
