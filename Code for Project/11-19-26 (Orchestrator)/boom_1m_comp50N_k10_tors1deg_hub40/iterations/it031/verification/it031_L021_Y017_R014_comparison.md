# it031_L021_Y017_R014: OpenSeesPy vs Abaqus results

- OpenSees results: `results\it031_L021_Y017_R014.npz`
- Abaqus results: `it031_L021_Y017_R014_S4R_5mm_odb.npz` (ODB `it031_L021_Y017_R014_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 9648 OpenSees shell nodes, 9648 Abaqus nodes; 9400 OpenSees facets, 9400 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 4e-06 mm, element centroids 2.44e-06 mm (element size 5 mm): **same mesh**
- laminates: flange: 8800 facets, [0/30/30/0]; web: 600 facets, [0/-30/-30/0/0/30/30/0]
- section points: 24 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t, 7b, 7m, 7t, 8b, 8m, 8t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (970, 0, -17) | -0.3542 | -0.35535 | -0.35536 | -0.33% | 0.31% | 1.0031 | PASS |
| displacement | uy | node at (470, 0, -17) | -1.7996 | -1.7996 | -1.7996 | +0.00% | 0.60% | 1.0047 | PASS |
| displacement | uz | node at (1000, 65.83, 77.22) | -5.8506 | -5.8768 | -5.8768 | -0.45% | 0.35% | 1.0033 | PASS |
| rotation | rx | node at (430, 1.041e-15, 0) | -0.05863 | -0.058463 | -0.058464 | +0.29% | 0.99% | 1.0016 | PASS |
| rotation | ry | node at (740, 65.83, 77.22) | +0.0079425 | +0.0079955 | +0.0079955 | +0.67% | 1.37% | 1.0039 | PASS |
| rotation | rz | node at (40, 0, -17) | -0.01223 | -0.012537 | -0.012948 | -2.51% | 8.79% | 1.0122 | PASS |
| displacement | |u| | node at (1000, 65.83, 77.22) | +5.9631 | +5.9905 | +5.9905 | +0.46% | 0.35% | 1.0034 | PASS |
| rigid end x0 | ux | reference point (3.4e-07 from the OpenSees node) | +0 | -2.8026e-45 | -2.8026e-45 |  | 280259692864963382223612869571132214930734285357080431368664057218362422324412106913029227961026376391452327843805161874781599024956249874055985922101917277665896734018293479476130036873977193349189727617070255419291169019379050881867909675293488330852794368.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (3.4e-07 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (3.4e-07 from the OpenSees node) | +0 | -5e-35 | -5e-35 |  | 5000000233505509483757729875059225810680325986628176135068060343792586226569326123042854865336043867394990295650881416158038009908240599858881474660481708476826586062914136207238039444711518375404898837084765158721511931419594185639397923641057359911071775309992820736.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (3.4e-07 from the OpenSees node) | +0 | +2.9427e-44 | +2.9427e-44 |  | 2942726775082115806740570177210476316286188787984687603740338782692764491841670840204445357566588099053266280708342992374122855873103203296695124963322194951479582009748603562686298885793401102541936720099054769977017984682490521454005965239545924285164945408.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (3.4e-07 from the OpenSees node) | +0 | +5e-32 | +5e-32 |  | 4999999898305948952149859447357490279361344537090441515230193013218204321683499504851753062652075969228903931787379033107568397731844143401251744622698351199941261221411320951201855317435064393993861335054108303240623883094546096306511426138431146531801744707512904450048.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (3.4e-07 from the OpenSees node) | +0 | +3.279e-43 | +3.279e-43 |  | 32790384065200718013959670650492339430364927394891092687930557571220810588268903755653229480705518641172599457539879954917336330060915948650298121902985909131904399881945872955441421667076339733154128484861244390821032326012340034880162756901240818870150758400.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (3.4e-07 from the OpenSees node) | +0.031166 | +0.031202 | +0.031202 | +0.11% | 0.11% | 1.0011 | PASS |
| rigid end xL | uy | reference point (3.4e-07 from the OpenSees node) | +0.41281 | +0.41511 | +0.41511 | +0.56% | 0.56% | 1.0056 | PASS |
| rigid end xL | uz | reference point (3.4e-07 from the OpenSees node) | -4.4671 | -4.481 | -4.481 | -0.31% | 0.31% | 1.0031 | PASS |
| rigid end xL | rx | reference point (3.4e-07 from the OpenSees node) | -0.021017 | -0.021203 | -0.021203 | -0.89% | 0.89% | 1.0089 | PASS |
| rigid end xL | ry | reference point (3.4e-07 from the OpenSees node) | +0.0064047 | +0.0064241 | +0.0064241 | +0.30% | 0.30% | 1.0030 | PASS |
| rigid end xL | rz | reference point (3.4e-07 from the OpenSees node) | +0.00032271 | +0.00032342 | +0.00032342 |  | 0.22% | 1.0022 | PASS (~0) |
| membrane strain | exx (SE1) | element at (2.5, 1.735e-16, -14.17) | -0.00067349 | -0.00071203 | -0.00071203 | -5.72% | 0.57% | 1.0031 | CHECK |
| membrane strain | eyy (SE2) | element at (27.5, 1.735e-16, -14.17) | +0.00092405 | +0.00092292 | +0.00093828 | -0.12% | 2.36% | 1.0030 | PASS |
| membrane strain | gxy (SE3) | element at (2.5, -63.37, 76.74) | -0.00077086 | -0.000753 | -0.000753 | +2.32% | 1.21% | 1.0025 | PASS |
| curvature | kxx (SK2) | element at (2.5, 0.4022, 7.513) | +0.0017538 | +0.0018533 | +0.0018533 | +5.68% | 10.68% | 1.0418 | CHECK |
| curvature | kyy (SK1) | element at (12.5, 0.4022, 7.513) | -0.004311 | -0.0045033 | -0.0045033 | -4.46% | 4.08% | 0.9939 | CHECK |
| curvature | kxy (SK3) | element at (7.5, 1.044, 12.49) | +0.0021617 | +0.0022693 | +0.0022693 | +4.97% | 21.19% | 1.0201 | CHECK |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (2.5, 0.4022, 7.513) | -121.62 | -127 | -127 | -4.42% | 0.52% | 1.0031 | CHECK |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (27.5, -0.4022, 7.513) | +2.7646 | +2.9099 | +3.008 | +5.26% | 2.04% | 1.0018 | CHECK |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (2.5, -63.37, 76.74) | -3.6819 | -3.6474 | -3.6474 | +0.94% | 1.11% | 1.0029 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (2.5, -63.37, 76.74) | +119.87 | +120.03 | +120.03 | +0.14% | 0.48% | 1.0030 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (32.5, -0.4022, 7.513) | +2.0902 | +2.1115 | +2.2114 | +1.02% | 1.97% | 1.0026 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (2.5, -63.37, 76.74) | -3.637 | -3.5782 | -3.5782 | +1.62% | 0.97% | 1.0027 | PASS |
| flange ply 2 (30 deg) bottom | s1 (S11) | element at (2.5, 0.0805, 2.508) | -72.365 | -65.69 | -65.69 | +9.22% | 2.03% | 0.9990 | CHECK |
| flange ply 2 (30 deg) bottom | s2 (S22) | element at (2.5, -63.37, 76.74) | +2.9766 | +2.7556 | +3.0395 | -7.42% | 1.55% | 1.0021 | CHECK |
| flange ply 2 (30 deg) bottom | t12 (S12) | element at (17.5, -63.37, 76.74) | -4.4964 | -4.5152 | -4.5368 | -0.42% | 0.78% | 1.0035 | PASS |
| flange ply 2 (30 deg) top | s1 (S11) | element at (2.5, 0.0805, 2.508) | -66.959 | -60.954 | -60.954 | +8.97% | 1.64% | 1.0000 | CHECK |
| flange ply 2 (30 deg) top | s2 (S22) | element at (2.5, -63.37, 76.74) | +2.9485 | +2.7164 | +3.023 | -7.87% | 1.50% | 1.0023 | CHECK |
| flange ply 2 (30 deg) top | t12 (S12) | element at (17.5, -63.37, 76.74) | -4.507 | -4.5283 | -4.529 | -0.47% | 0.79% | 1.0035 | PASS |
| flange ply 3 (30 deg) bottom | s1 (S11) | element at (2.5, 0.0805, 2.508) | -66.959 | -60.954 | -60.954 | +8.97% | 1.64% | 1.0000 | CHECK |
| flange ply 3 (30 deg) bottom | s2 (S22) | element at (2.5, -63.37, 76.74) | +2.9485 | +2.7164 | +3.023 | -7.87% | 1.50% | 1.0023 | CHECK |
| flange ply 3 (30 deg) bottom | t12 (S12) | element at (17.5, -63.37, 76.74) | -4.507 | -4.5283 | -4.529 | -0.47% | 0.79% | 1.0035 | PASS |
| flange ply 3 (30 deg) top | s1 (S11) | element at (2.5, 0.0805, 2.508) | -61.553 | -56.218 | -56.679 | +8.67% | 1.70% | 1.0004 | CHECK |
| flange ply 3 (30 deg) top | s2 (S22) | element at (2.5, -63.37, 76.74) | +2.9205 | +2.6772 | +3.0066 | -8.33% | 1.61% | 1.0022 | CHECK |
| flange ply 3 (30 deg) top | t12 (S12) | element at (17.5, -63.37, 76.74) | -4.5176 | -4.5414 | +4.6358 | -0.53% | 0.86% | 1.0033 | PASS |
| flange ply 4 (0 deg) bottom | s1 (S11) | element at (2.5, -63.37, 76.74) | +117.2 | +117.7 | +117.7 | +0.43% | 0.48% | 1.0030 | PASS |
| flange ply 4 (0 deg) bottom | s2 (S22) | element at (27.5, -0.0805, 2.508) | +2.7541 | +2.8208 | +2.9095 | +2.42% | 2.43% | 1.0034 | PASS |
| flange ply 4 (0 deg) bottom | t12 (S12) | element at (2.5, -63.37, 76.74) | -3.5474 | -3.4398 | -3.4398 | +3.03% | 0.82% | 1.0023 | CHECK |
| flange ply 4 (0 deg) top | s1 (S11) | element at (7.5, -63.37, 76.74) | +116.03 | +114.8 | +116.54 | -1.06% | 0.52% | 1.0030 | PASS |
| flange ply 4 (0 deg) top | s2 (S22) | element at (27.5, -0.0805, 2.508) | +3.5282 | +3.5766 | +3.6579 | +1.37% | 2.99% | 1.0025 | PASS |
| flange ply 4 (0 deg) top | t12 (S12) | element at (2.5, -63.37, 76.74) | -3.5025 | -3.3706 | -3.3706 | +3.77% | 0.84% | 1.0021 | CHECK |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (47.5, 1.735e-16, -14.17) | -144.58 | -145.06 | -145.06 | -0.33% | 0.89% | 1.0034 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (32.5, 1.735e-16, -14.17) | +5.0529 | +4.972 | +5.0188 | -1.60% | 3.52% | 1.0023 | PASS |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.1137 | -1.7266 | -1.7266 | +18.31% | 18.67% | 1.0268 | CHECK |
| web ply 1 (0 deg) top | s1 (S11) | element at (47.5, 1.735e-16, -14.17) | -144.26 | -144.74 | -145.99 | -0.33% | 0.87% | 1.0034 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (32.5, 1.735e-16, -14.17) | +5.0514 | +4.9683 | +5.0244 | -1.65% | 3.45% | 1.0020 | PASS |
| web ply 1 (0 deg) top | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.1865 | -1.8076 | -1.8076 | +17.33% | 16.92% | 1.0160 | CHECK |
| web ply 2 (-30 deg) bottom | s1 (S11) | element at (2.5, 8.675e-16, -2.833) | -58.169 | -60.924 | -60.924 | -4.74% | 2.60% | 0.9940 | CHECK |
| web ply 2 (-30 deg) bottom | s2 (S22) | element at (27.5, 1.735e-16, -14.17) | +3.0401 | +2.9825 | +2.9825 | -1.89% | 6.14% | 0.9959 | PASS |
| web ply 2 (-30 deg) bottom | t12 (S12) | element at (42.5, 1.735e-16, -14.17) | -6.5605 | -6.564 | -6.59 | -0.05% | 1.43% | 1.0049 | PASS |
| web ply 2 (-30 deg) top | s1 (S11) | element at (2.5, 8.675e-16, -2.833) | -61.774 | -65.264 | -65.264 | -5.65% | 1.91% | 0.9982 | CHECK |
| web ply 2 (-30 deg) top | s2 (S22) | element at (27.5, 1.735e-16, -14.17) | +3.0825 | +3.0414 | +3.0414 | -1.33% | 5.75% | 0.9974 | PASS |
| web ply 2 (-30 deg) top | t12 (S12) | element at (42.5, 1.735e-16, -14.17) | -6.493 | -6.4834 | -6.5096 | +0.15% | 1.49% | 1.0041 | PASS |
| web ply 3 (-30 deg) bottom | s1 (S11) | element at (2.5, 8.675e-16, -2.833) | -61.774 | -65.264 | -65.264 | -5.65% | 1.91% | 0.9982 | CHECK |
| web ply 3 (-30 deg) bottom | s2 (S22) | element at (27.5, 1.735e-16, -14.17) | +3.0825 | +3.0414 | +3.0414 | -1.33% | 5.75% | 0.9974 | PASS |
| web ply 3 (-30 deg) bottom | t12 (S12) | element at (42.5, 1.735e-16, -14.17) | -6.493 | -6.4834 | -6.5096 | +0.15% | 1.49% | 1.0041 | PASS |
| web ply 3 (-30 deg) top | s1 (S11) | element at (2.5, 8.675e-16, -2.833) | -65.379 | -69.603 | -69.603 | -6.46% | 1.90% | 1.0024 | CHECK |
| web ply 3 (-30 deg) top | s2 (S22) | element at (27.5, 1.735e-16, -14.17) | +3.1249 | +3.1003 | +3.1003 | -0.79% | 5.45% | 0.9987 | PASS |
| web ply 3 (-30 deg) top | t12 (S12) | element at (42.5, 1.735e-16, -14.17) | -6.4255 | -6.4027 | -6.6593 | +0.35% | 1.61% | 1.0033 | PASS |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -145.21 | -153.52 | -153.52 | -5.72% | 0.84% | 1.0034 | CHECK |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (27.5, 1.735e-16, -14.17) | +5.0492 | +5.0355 | +5.0355 | -0.27% | 3.44% | 1.0016 | PASS |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.3322 | -1.9695 | -1.9695 | +15.55% | 14.46% | 0.9907 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -149.17 | -157.28 | -157.28 | -5.44% | 0.83% | 1.0034 | CHECK |
| web ply 4 (0 deg) top | s2 (S22) | element at (27.5, 1.735e-16, -14.17) | +5.0487 | +5.0411 | +5.0798 | -0.15% | 3.50% | 1.0014 | PASS |
| web ply 4 (0 deg) top | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.4051 | -2.0505 | -2.0505 | +14.74% | 14.95% | 0.9794 | CHECK |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -149.17 | -157.28 | -157.28 | -5.44% | 0.83% | 1.0034 | CHECK |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (27.5, 1.735e-16, -14.17) | +5.0487 | +5.0411 | +5.0798 | -0.15% | 3.50% | 1.0014 | PASS |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.4051 | -2.0505 | -2.0505 | +14.74% | 14.95% | 0.9794 | CHECK |
| web ply 5 (0 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -153.13 | -161.05 | -161.05 | -5.17% | 0.83% | 1.0035 | CHECK |
| web ply 5 (0 deg) top | s2 (S22) | element at (27.5, 1.735e-16, -14.17) | +5.0482 | +5.0466 | +5.2286 | -0.03% | 3.60% | 1.0012 | PASS |
| web ply 5 (0 deg) top | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.4779 | -2.1315 | -2.1315 | +13.98% | 16.87% | 0.9721 | CHECK |
| web ply 6 (30 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -144.58 | -131.07 | -131.07 | +9.34% | 3.41% | 0.9965 | CHECK |
| web ply 6 (30 deg) bottom | s2 (S22) | element at (12.5, 1.735e-16, -14.17) | +3.1098 | +2.921 | +3.4799 | -6.07% | 4.13% | 0.9987 | CHECK |
| web ply 6 (30 deg) bottom | t12 (S12) | element at (27.5, 1.735e-16, -14.17) | +6.4856 | +6.4943 | +6.5038 | +0.13% | 2.40% | 1.0039 | PASS |
| web ply 6 (30 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -148.2 | -134.11 | -134.11 | +9.51% | 3.64% | 0.9932 | CHECK |
| web ply 6 (30 deg) top | s2 (S22) | element at (12.5, 1.735e-16, -14.17) | +3.1842 | +2.911 | +3.5806 | -8.58% | 4.50% | 0.9974 | CHECK |
| web ply 6 (30 deg) top | t12 (S12) | element at (22.5, 1.735e-16, -14.17) | +6.5753 | +6.5166 | +6.6432 | -0.89% | 2.43% | 1.0045 | PASS |
| web ply 7 (30 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -148.2 | -134.11 | -134.11 | +9.51% | 3.64% | 0.9932 | CHECK |
| web ply 7 (30 deg) bottom | s2 (S22) | element at (12.5, 1.735e-16, -14.17) | +3.1842 | +2.911 | +3.5806 | -8.58% | 4.50% | 0.9974 | CHECK |
| web ply 7 (30 deg) bottom | t12 (S12) | element at (22.5, 1.735e-16, -14.17) | +6.5753 | +6.5166 | +6.6432 | -0.89% | 2.43% | 1.0045 | PASS |
| web ply 7 (30 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -151.82 | -137.15 | -137.15 | +9.66% | 4.10% | 0.9897 | CHECK |
| web ply 7 (30 deg) top | s2 (S22) | element at (7.5, 1.735e-16, -14.17) | +3.2702 | +3.6812 | +3.6812 | +12.57% | 4.89% | 0.9962 | CHECK |
| web ply 7 (30 deg) top | t12 (S12) | element at (22.5, 1.735e-16, -14.17) | +6.6716 | +6.6105 | +6.8009 | -0.92% | 2.47% | 1.0051 | PASS |
| web ply 8 (0 deg) bottom | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -161.04 | -168.58 | -168.58 | -4.68% | 0.82% | 1.0035 | CHECK |
| web ply 8 (0 deg) bottom | s2 (S22) | element at (12.5, 1.735e-16, -14.17) | +5.1249 | +4.9007 | +5.5261 | -4.37% | 3.85% | 1.0008 | CHECK |
| web ply 8 (0 deg) bottom | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.6237 | -2.2934 | -2.2934 | +12.59% | 22.42% | 0.9735 | CHECK |
| web ply 8 (0 deg) top | s1 (S11) | element at (2.5, 1.735e-16, -14.17) | -165 | -172.34 | -172.34 | -4.45% | 0.83% | 1.0035 | CHECK |
| web ply 8 (0 deg) top | s2 (S22) | element at (12.5, 1.735e-16, -14.17) | +5.2552 | +4.9669 | +5.6749 | -5.49% | 4.00% | 1.0006 | CHECK |
| web ply 8 (0 deg) top | t12 (S12) | element at (2.5, 1.735e-16, -14.17) | -2.6965 | -2.3744 | -2.3744 | +11.95% | 24.88% | 0.9803 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (2.5, 1.735e-16, -14.17) | -31.329 | -31.988 | -31.988 | -2.10% | 0.57% | 1.0024 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.5, 1.735e-16, -14.17) | -2.6658 | -2.0454 | -2.6313 | +23.27% | 18.18% | 0.9207 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (2.5, 1.735e-16, -14.17) | -3.7156 | -3.1151 | -3.1151 | +16.16% | 4.92% | 0.9974 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (2.5, 1.735e-16, -14.17) | -0.50834 | -0.43931 | -0.43931 | +13.58% | 11.84% | 0.9695 | CHECK |
| section moment (N mm/mm) | M22 (SM2) | element at (2.5, 1.735e-16, -14.17) | -0.12924 | -0.10294 | -0.10294 | +20.35% | 19.53% | 0.9447 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (2.5, 1.735e-16, -14.17) | -0.38452 | -0.36207 | -0.36207 | +5.84% | 2.48% | 0.9928 | CHECK |

**54/103 PASS, 49 CHECK.**

Pictures: `it031_L021_Y017_R014_along_x.png`, `it031_L021_Y017_R014_deformed.png`, `it031_L021_Y017_R014_fields.png`, `it031_L021_Y017_R014_parity.png`
