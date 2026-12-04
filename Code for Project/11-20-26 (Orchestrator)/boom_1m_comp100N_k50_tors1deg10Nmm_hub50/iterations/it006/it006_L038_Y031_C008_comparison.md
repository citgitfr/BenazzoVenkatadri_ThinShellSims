# it006_L038_Y031_C008: OpenSeesPy vs Abaqus results

- OpenSees results: `results\it006_L038_Y031_C008.npz`
- Abaqus results: `it006_L038_Y031_C008_S4R_4p5mm_odb.npz` (ODB `it006_L038_Y031_C008_S4R_4p5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 23192 OpenSees shell nodes, 23192 Abaqus nodes; 23088 OpenSees facets, 23088 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 3.05e-05 mm, element centroids 2.43e-05 mm (element size 4.5 mm): **same mesh**
- laminates: flange: 22200 facets, [0/0/0/0/0]; web: 888 facets, [0/0/0/0/0/0/0/0/0/0]
- section points: 30 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t, 7b, 7m, 7t, 8b, 8m, 8t, 9b, 9m, 9t, 10b, 10m, 10t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (959.5, -5.329e-15, -65.28) | -0.17347 | -0.17356 | +0.17356 | -0.05% | 0.05% | 1.0004 | PASS |
| displacement | uy | node at (801.8, 57.62, 12.62) | -0.032185 | -0.032833 | +0.032833 | -2.02% | 3.71% | 1.0103 | PASS |
| displacement | uz | node at (1000, -78.61, 0) | -2.398 | -2.4009 | -2.4009 | -0.12% | 0.12% | 1.0012 | PASS |
| rotation | rx | node at (108.1, -69.61, 0) | +0.006516 | +0.0064845 | +0.0064845 | -0.48% | 2.91% | 1.0047 | PASS |
| rotation | ry | node at (977.5, 78.61, 0) | +0.0054202 | +0.0054641 | +0.0054641 | +0.81% | 3.15% | 1.0151 | PASS |
| rotation | rz | node at (4.505, -49.92, 36.23) | -0.00071094 | -0.00076908 | -0.00076908 | -8.18% | 47.47% | 0.6742 | CHECK |
| displacement | |u| | node at (1000, -5.329e-15, 65.28) | +2.4043 | +2.4071 | +2.4071 | +0.12% | 0.12% | 1.0012 | PASS |
| rigid end x0 | ux | reference point (1.6e-30 from the OpenSees node) | +0 | +3.4871e-36 | +3.4871e-36 |  | 348709710405210374635450179178876862505357423387027039505562660551894219689036920710200619476696886529880045498433137012803903892750633884246509711900626808959925389982750624191636297601403455903577367493942049346582957619641341509651809970462822094208742341950308352.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (1.6e-30 from the OpenSees node) | +0 | +1.2437e-36 | +1.2437e-36 |  | 124366211770481130704240854171471887921378379109313513025321692618601498705471146920629648842561277793807812339519684699188466917316956530885358903785573883457986208422677974352747614546916496816905738027145966085890205085874516988540795087314828153615356172995395584.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (1.6e-30 from the OpenSees node) | +0 | -9.9662e-35 | -9.9662e-35 |  | 9966168270226416176916353607568429582754056876619660424728128661933115930751591431913393183018547108601584571128714216417604580614946055624627031839753186603361156090532015748722348743807717475539783292126090785517132041125374205968101539457122564488466267124912881664.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (1.6e-30 from the OpenSees node) | +0 | -2.3358e-35 | -2.3358e-35 |  | 2335841727989978826927373649575596457060533133545943732678390577557720790194689426544922649841462269345830339221824410443000763709454043340024345797527182406590313619074217902380254856285742165995396127975764394119946543383982788850623523417245268102633405140286046208.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (1.6e-30 from the OpenSees node) | +0 | +1e-31 | +1e-31 |  | 10000084432205156730081832479878538803410312190074670446320221814879678685668269790582411870704511578553836804848041195825859860937500310322795539376434420013324095174830999197219663175315423376433150981182479300751052825411643763154161778714593907938531260220939169693696.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (1.6e-30 from the OpenSees node) | +0 | +2.3725e-34 | +2.3725e-34 |  | 23725170082426715944439979185258305512449837758436943969760953535625758194688661555558644314219916960087288187076741136549846301144169910205615681835868749519764959732142991885988702077602730568327162933068362036592136787741834464842787602420036376959353516976550969344.00% |  | PASS (~0) |
| rigid end xL | uz | reference point (1.4e-12 from the OpenSees node) | -2.398 | -2.4009 | -2.4009 | -0.12% | 0.12% | 1.0012 | PASS |
| rigid end xL | rx | reference point (1.4e-12 from the OpenSees node) | +2.0395e-14 | +3.7814e-12 | +3.7814e-12 |  | 18440.59% | 185.4059 | PASS (~0) |
| rigid end xL | ry | reference point (1.4e-12 from the OpenSees node) | +0.0026516 | +0.0026527 | +0.0026527 | +0.04% | 0.04% | 1.0004 | PASS |
| membrane strain | exx (SE1) | element at (2.252, -2.018, -64.93) | -0.00036074 | -0.00036199 | +0.00036199 | -0.35% | 0.15% | 1.0005 | PASS |
| membrane strain | eyy (SE2) | element at (11.26, -2.018, -64.93) | +0.00013715 | +0.0001403 | -0.0001403 | +2.29% | 1.30% | 1.0019 | PASS |
| membrane strain | gxy (SE3) | element at (984.2, 59.63, -5.789) | +0.00055514 | +0.00055784 | -0.0005625 | +0.49% | 0.73% | 1.0031 | PASS |
| curvature | kxx (SK2) | element at (2.252, -71.86, 0) | +0.00034092 | +0.00033912 | +0.00035888 | -0.53% | 16.93% | 1.0330 | CHECK |
| curvature | kyy (SK1) | element at (966.2, 62.89, 2.355) | -0.00070942 | -0.00070139 | -0.00071021 | +1.13% | 6.36% | 0.9936 | PASS |
| curvature | kxy (SK3) | element at (975.2, 76.36, 0) | +0.00033135 | +0.00033741 | -0.00033851 | +1.83% | 26.07% | 0.9439 | CHECK |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (6.757, -2.018, -64.93) | -47.372 | -47.431 | +47.431 | -0.13% | 0.23% | 1.0005 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (2.252, -5.818, -63.57) | -0.49497 | -0.49763 | +0.49763 | -0.54% | 7.18% | 0.9903 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (6.757, -59.63, 5.789) | -2.8949 | -2.9385 | -2.9389 | -1.51% | 0.79% | 1.0038 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (6.757, -2.018, -64.93) | -46.627 | -46.694 | +46.694 | -0.14% | 0.19% | 1.0005 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (2.252, -5.818, -63.57) | -0.48951 | -0.47888 | +0.47888 | +2.17% | 8.21% | 0.9852 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (6.757, -59.63, 5.789) | -2.8895 | -2.9274 | -2.9331 | -1.31% | 0.76% | 1.0035 | PASS |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (6.757, -2.018, -64.93) | -46.627 | -46.694 | +46.694 | -0.14% | 0.19% | 1.0005 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (2.252, -5.818, -63.57) | -0.48951 | -0.47888 | +0.47888 | +2.17% | 8.21% | 0.9852 | PASS |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (6.757, -59.63, 5.789) | -2.8895 | -2.9274 | -2.9331 | -1.31% | 0.76% | 1.0035 | PASS |
| flange ply 2 (0 deg) top | s1 (S11) | element at (6.757, -2.018, -64.93) | -45.882 | -45.956 | +45.956 | -0.16% | 0.16% | 1.0005 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (2.252, -2.018, -64.93) | -0.49599 | -0.47731 | +0.47731 | +3.77% | 12.22% | 0.9588 | CHECK |
| flange ply 2 (0 deg) top | t12 (S12) | element at (984.2, 59.63, -5.789) | +2.8867 | +2.9012 | +2.9273 | +0.50% | 0.74% | 1.0032 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (6.757, -2.018, -64.93) | -45.882 | -45.956 | +45.956 | -0.16% | 0.16% | 1.0005 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (2.252, -2.018, -64.93) | -0.49599 | -0.47731 | +0.47731 | +3.77% | 12.22% | 0.9588 | CHECK |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (984.2, 59.63, -5.789) | +2.8867 | +2.9012 | +2.9273 | +0.50% | 0.74% | 1.0032 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (2.252, -2.018, -64.93) | -46.412 | -46.563 | +46.563 | -0.33% | 0.15% | 1.0005 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (2.252, -2.018, -64.93) | -0.50332 | -0.49235 | +0.49235 | +2.18% | 11.96% | 0.9609 | CHECK |
| flange ply 3 (0 deg) top | t12 (S12) | element at (984.2, 59.63, -5.789) | +2.8868 | +2.9004 | -2.9231 | +0.47% | 0.72% | 1.0030 | PASS |
| flange ply 4 (0 deg) bottom | s1 (S11) | element at (2.252, -2.018, -64.93) | -46.412 | -46.563 | +46.563 | -0.33% | 0.15% | 1.0005 | PASS |
| flange ply 4 (0 deg) bottom | s2 (S22) | element at (2.252, -2.018, -64.93) | -0.50332 | -0.49235 | +0.49235 | +2.18% | 11.96% | 0.9609 | CHECK |
| flange ply 4 (0 deg) bottom | t12 (S12) | element at (984.2, 59.63, -5.789) | +2.8868 | +2.9004 | -2.9231 | +0.47% | 0.72% | 1.0030 | PASS |
| flange ply 4 (0 deg) top | s1 (S11) | element at (2.252, -2.018, -64.93) | -47.259 | -47.406 | +47.406 | -0.31% | 0.16% | 1.0005 | PASS |
| flange ply 4 (0 deg) top | s2 (S22) | element at (2.252, -2.018, -64.93) | -0.51065 | -0.5074 | +0.5074 | +0.64% | 8.16% | 0.9855 | PASS |
| flange ply 4 (0 deg) top | t12 (S12) | element at (6.757, -62.89, -2.355) | -2.899 | -2.836 | -2.9192 | +2.17% | 0.72% | 1.0027 | PASS |
| flange ply 5 (0 deg) bottom | s1 (S11) | element at (2.252, -2.018, -64.93) | -47.259 | -47.406 | +47.406 | -0.31% | 0.16% | 1.0005 | PASS |
| flange ply 5 (0 deg) bottom | s2 (S22) | element at (2.252, -2.018, -64.93) | -0.51065 | -0.5074 | +0.5074 | +0.64% | 8.16% | 0.9855 | PASS |
| flange ply 5 (0 deg) bottom | t12 (S12) | element at (6.757, -62.89, -2.355) | -2.899 | -2.836 | -2.9192 | +2.17% | 0.72% | 1.0027 | PASS |
| flange ply 5 (0 deg) top | s1 (S11) | element at (2.252, -2.018, -64.93) | -48.106 | -48.249 | +48.249 | -0.30% | 0.19% | 1.0005 | PASS |
| flange ply 5 (0 deg) top | s2 (S22) | element at (2.252, -2.018, -64.93) | -0.51798 | -0.52244 | +0.5295 | -0.86% | 7.18% | 0.9903 | PASS |
| flange ply 5 (0 deg) top | t12 (S12) | element at (6.757, -62.89, -2.355) | -2.9508 | -2.8896 | -2.9152 | +2.07% | 0.72% | 1.0025 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (2.252, -71.86, 0) | -7.6159 | -7.5724 | -7.5724 | +0.57% | 4.88% | 0.9978 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (20.27, -71.86, 0) | +0.2344 | +0.23883 | +0.2703 | +1.89% | 15.84% | 1.0435 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (975.2, 76.36, 0) | -0.30153 | -0.30705 | +0.30805 | -1.83% | 10.79% | 1.0245 | CHECK |
| web ply 1 (0 deg) top | s1 (S11) | element at (2.252, -71.86, 0) | -6.0927 | -6.0579 | -6.0579 | +0.57% | 4.88% | 0.9978 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (20.27, -71.86, 0) | +0.18752 | +0.19106 | +0.21624 | +1.89% | 15.84% | 1.0435 | CHECK |
| web ply 1 (0 deg) top | t12 (S12) | element at (975.2, 76.36, 0) | -0.24123 | -0.24564 | +0.24644 | -1.83% | 10.79% | 1.0245 | CHECK |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (2.252, -71.86, 0) | -6.0927 | -6.0579 | -6.0579 | +0.57% | 4.88% | 0.9978 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (20.27, -71.86, 0) | +0.18752 | +0.19106 | +0.21624 | +1.89% | 15.84% | 1.0435 | CHECK |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (975.2, 76.36, 0) | -0.24123 | -0.24564 | +0.24644 | -1.83% | 10.79% | 1.0245 | CHECK |
| web ply 2 (0 deg) top | s1 (S11) | element at (2.252, -71.86, 0) | -4.5695 | -4.5434 | -4.5434 | +0.57% | 4.88% | 0.9978 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (20.27, -71.86, 0) | +0.14064 | +0.1433 | +0.16218 | +1.89% | 15.84% | 1.0435 | CHECK |
| web ply 2 (0 deg) top | t12 (S12) | element at (975.2, 76.36, 0) | -0.18092 | -0.18423 | +0.18483 | -1.83% | 10.79% | 1.0245 | CHECK |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (2.252, -71.86, 0) | -4.5695 | -4.5434 | -4.5434 | +0.57% | 4.88% | 0.9978 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (20.27, -71.86, 0) | +0.14064 | +0.1433 | +0.16218 | +1.89% | 15.84% | 1.0435 | CHECK |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (975.2, 76.36, 0) | -0.18092 | -0.18423 | +0.18483 | -1.83% | 10.79% | 1.0245 | CHECK |
| web ply 3 (0 deg) top | s1 (S11) | element at (2.252, -71.86, 0) | -3.0464 | -3.029 | -3.029 | +0.57% | 4.88% | 0.9978 | PASS |
| web ply 3 (0 deg) top | s2 (S22) | element at (20.27, -71.86, 0) | +0.093759 | +0.095532 | +0.10812 | +1.89% | 15.84% | 1.0435 | CHECK |
| web ply 3 (0 deg) top | t12 (S12) | element at (975.2, 76.36, 0) | -0.12061 | -0.12282 | +0.12322 | -1.83% | 10.79% | 1.0245 | CHECK |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (2.252, -71.86, 0) | -3.0464 | -3.029 | -3.029 | +0.57% | 4.88% | 0.9978 | PASS |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (20.27, -71.86, 0) | +0.093759 | +0.095532 | +0.10812 | +1.89% | 15.84% | 1.0435 | CHECK |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (975.2, 76.36, 0) | -0.12061 | -0.12282 | +0.12322 | -1.83% | 10.79% | 1.0245 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (2.252, 71.86, 8.882e-15) | -1.5232 | -1.5145 | -1.5145 | +0.57% | 4.88% | 0.9978 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (20.27, -71.86, 0) | +0.04688 | +0.047766 | +0.054059 |  | 15.84% | 1.0435 | PASS (~0) |
| web ply 4 (0 deg) top | t12 (S12) | element at (975.2, 76.36, 0) | -0.060306 | -0.061409 | +0.061609 | -1.83% | 10.79% | 1.0245 | CHECK |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (2.252, 71.86, 8.882e-15) | -1.5232 | -1.5145 | -1.5145 | +0.57% | 4.88% | 0.9978 | PASS |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (20.27, -71.86, 0) | +0.04688 | +0.047766 | +0.054059 |  | 15.84% | 1.0435 | PASS (~0) |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (975.2, 76.36, 0) | -0.060306 | -0.061409 | +0.061609 | -1.83% | 10.79% | 1.0245 | CHECK |
| web ply 5 (0 deg) top | s1 (S11) | element at (997.7, -76.36, 0) | +1.1595e-10 | +2.7599e-13 | -3.4657e-13 |  | 99.90% | 0.0010 | PASS (~0) |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (997.7, -76.36, 0) | +1.1595e-10 | +2.7599e-13 | -3.4657e-13 |  | 99.90% | 0.0010 | PASS (~0) |
| web ply 6 (0 deg) top | s1 (S11) | element at (2.252, -71.86, 0) | +1.5232 | +1.5145 | +1.5145 | -0.57% | 4.88% | 0.9978 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (20.27, -71.86, 0) | -0.04688 | -0.047766 | -0.054059 |  | 15.84% | 1.0435 | PASS (~0) |
| web ply 6 (0 deg) top | t12 (S12) | element at (975.2, 76.36, 0) | +0.060306 | +0.061409 | -0.061609 | +1.83% | 10.79% | 1.0245 | CHECK |
| web ply 7 (0 deg) bottom | s1 (S11) | element at (2.252, -71.86, 0) | +1.5232 | +1.5145 | +1.5145 | -0.57% | 4.88% | 0.9978 | PASS |
| web ply 7 (0 deg) bottom | s2 (S22) | element at (20.27, -71.86, 0) | -0.04688 | -0.047766 | -0.054059 |  | 15.84% | 1.0435 | PASS (~0) |
| web ply 7 (0 deg) bottom | t12 (S12) | element at (975.2, 76.36, 0) | +0.060306 | +0.061409 | -0.061609 | +1.83% | 10.79% | 1.0245 | CHECK |
| web ply 7 (0 deg) top | s1 (S11) | element at (2.252, -71.86, 0) | +3.0464 | +3.029 | +3.029 | -0.57% | 4.88% | 0.9978 | PASS |
| web ply 7 (0 deg) top | s2 (S22) | element at (20.27, -71.86, 0) | -0.093759 | -0.095532 | -0.10812 | -1.89% | 15.84% | 1.0435 | CHECK |
| web ply 7 (0 deg) top | t12 (S12) | element at (975.2, 76.36, 0) | +0.12061 | +0.12282 | -0.12322 | +1.83% | 10.79% | 1.0245 | CHECK |
| web ply 8 (0 deg) bottom | s1 (S11) | element at (2.252, -71.86, 0) | +3.0464 | +3.029 | +3.029 | -0.57% | 4.88% | 0.9978 | PASS |
| web ply 8 (0 deg) bottom | s2 (S22) | element at (20.27, -71.86, 0) | -0.093759 | -0.095532 | -0.10812 | -1.89% | 15.84% | 1.0435 | CHECK |
| web ply 8 (0 deg) bottom | t12 (S12) | element at (975.2, 76.36, 0) | +0.12061 | +0.12282 | -0.12322 | +1.83% | 10.79% | 1.0245 | CHECK |
| web ply 8 (0 deg) top | s1 (S11) | element at (2.252, -71.86, 0) | +4.5695 | +4.5434 | +4.5434 | -0.57% | 4.88% | 0.9978 | PASS |
| web ply 8 (0 deg) top | s2 (S22) | element at (20.27, -71.86, 0) | -0.14064 | -0.1433 | -0.16218 | -1.89% | 15.84% | 1.0435 | CHECK |
| web ply 8 (0 deg) top | t12 (S12) | element at (975.2, 76.36, 0) | +0.18092 | +0.18423 | -0.18483 | +1.83% | 10.79% | 1.0245 | CHECK |
| web ply 9 (0 deg) bottom | s1 (S11) | element at (2.252, -71.86, 0) | +4.5695 | +4.5434 | +4.5434 | -0.57% | 4.88% | 0.9978 | PASS |
| web ply 9 (0 deg) bottom | s2 (S22) | element at (20.27, -71.86, 0) | -0.14064 | -0.1433 | -0.16218 | -1.89% | 15.84% | 1.0435 | CHECK |
| web ply 9 (0 deg) bottom | t12 (S12) | element at (975.2, 76.36, 0) | +0.18092 | +0.18423 | -0.18483 | +1.83% | 10.79% | 1.0245 | CHECK |
| web ply 9 (0 deg) top | s1 (S11) | element at (2.252, -71.86, 0) | +6.0927 | +6.0579 | +6.0579 | -0.57% | 4.88% | 0.9978 | PASS |
| web ply 9 (0 deg) top | s2 (S22) | element at (20.27, -71.86, 0) | -0.18752 | -0.19106 | -0.21624 | -1.89% | 15.84% | 1.0435 | CHECK |
| web ply 9 (0 deg) top | t12 (S12) | element at (975.2, 76.36, 0) | +0.24123 | +0.24564 | -0.24644 | +1.83% | 10.79% | 1.0245 | CHECK |
| web ply 10 (0 deg) bottom | s1 (S11) | element at (2.252, -71.86, 0) | +6.0927 | +6.0579 | +6.0579 | -0.57% | 4.88% | 0.9978 | PASS |
| web ply 10 (0 deg) bottom | s2 (S22) | element at (20.27, -71.86, 0) | -0.18752 | -0.19106 | -0.21624 | -1.89% | 15.84% | 1.0435 | CHECK |
| web ply 10 (0 deg) bottom | t12 (S12) | element at (975.2, 76.36, 0) | +0.24123 | +0.24564 | -0.24644 | +1.83% | 10.79% | 1.0245 | CHECK |
| web ply 10 (0 deg) top | s1 (S11) | element at (2.252, -71.86, 0) | +7.6159 | +7.5724 | +7.5724 | -0.57% | 4.88% | 0.9978 | PASS |
| web ply 10 (0 deg) top | s2 (S22) | element at (20.27, -71.86, 0) | -0.2344 | -0.23883 | -0.2703 | -1.89% | 15.84% | 1.0435 | CHECK |
| web ply 10 (0 deg) top | t12 (S12) | element at (975.2, 76.36, 0) | +0.30153 | +0.30705 | -0.30805 | +1.83% | 10.79% | 1.0245 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (2.252, -2.018, -64.93) | -8.048 | -8.0748 | +8.0748 | -0.33% | 0.15% | 1.0005 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.252, -2.018, -64.93) | -0.08744 | -0.084846 | +0.084846 | +2.97% | 14.55% | 0.9387 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (984.2, 59.63, -5.789) | +0.50518 | +0.50764 | +0.51188 | +0.49% | 0.73% | 1.0031 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (2.252, -71.86, 0) | +0.15549 | +0.1546 | +0.1546 | -0.57% | 6.47% | 1.0002 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (20.27, -71.86, 0) | -0.0047856 | -0.0048761 | -0.0055186 | -1.89% | 8.05% | 0.9992 | PASS |
| section moment (N mm/mm) | M12 (SM3) | element at (975.2, 76.36, 0) | +0.0061563 | +0.0062689 | -0.0062893 | +1.83% | 12.13% | 1.0201 | CHECK |

**73/114 PASS, 41 CHECK.**

Pictures: `it006_L038_Y031_C008_along_x.png`, `it006_L038_Y031_C008_deformed.png`, `it006_L038_Y031_C008_fields.png`, `it006_L038_Y031_C008_parity.png`

## Verifier judgment (outputs-only check, 11-20-26)

**Verdict: the two models agree.** None of the 41 CHECK lines looks like a modelling error. They are all expected S4R vs ASDShellQ4 discretization differences, or small quantities near zero.

- Mesh: the two models share the same mesh (node and element pairing distances are about 3e-5 mm, element size 4.5 mm). Both reference points pair with the OpenSees rigid-end nodes.
- Displacements: tip uz is -2.398 (OpenSees) vs -2.4009 (Abaqus), -0.12%. Tip ry differs by +0.04%. Over the whole model, ux, uy and uz agree to rel. RMS <= 3.7%.
- rz CHECK (scale 0.67, rel. RMS 47%): I split the nodal rotations into the drilling part (about the shell normal) and the rest. Without the drilling part, the rotations agree to rel. RMS 0.9-2.9%. The rz difference therefore comes only from drilling rotation. That rotation is a penalty quantity in S4R and a stabilized DOF in ASDShellQ4, so this difference is expected.
- kxx CHECK (rel. RMS 17%): the difference is at the ends. For flange elements with 100 < x < 900 the rel. RMS is 2.6%, and the peak at the clamp differs by -0.5%.
- kxy CHECK (rel. RMS 26%, interior scale ~0.84): the interior twist is small (< 7e-5 1/mm, against a 7e-4 peak in kyy). The S4R one-point twist accounts for this. The peak differs by 1.8%, and the ply t12 stresses (dominated by membrane shear) agree to 0.7% rel. RMS.
- Web s2 / t12 CHECKs and the M12 / N22 CHECKs: these are small quantities that follow the same kxx/kxy pattern (peak diff < 3%, scale 0.94-1.04). The web s1 stresses and every flange s1 stress pass, with flange s1 within 0.3% at the peak (-48.106 vs -48.249 MPa).
- The CHECK lines in `it006_L038_Y031_C008_S4R_4p5mm_results.txt` (s1 +7.57 vs -48.1) are an artifact of that in-script check. Section point 30 exists only on the 10-ply web elements, so that check compared a web point in Abaqus with a flange point in OpenSees. The ply-by-ply pairing above resolves it.
- Tool display problem: the rigid-end x0 rows print rel. RMS percentages of about 1e270 %, because the reference value is exactly zero. These rows are correctly judged PASS (~0).
- To settle the residual twist and end differences, run both models at half the element size (2.25 mm). This is not needed to accept this result.
