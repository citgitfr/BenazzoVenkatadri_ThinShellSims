# it007_L030_Y032_C005: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-20-26 (Orchestrator)\boom_1m_comp100N_k50_tors1deg10Nmm_hub50\iterations\it007\results\it007_L030_Y032_C005.npz`
- Abaqus results: `Code for Project\11-20-26 (Orchestrator)\boom_1m_comp100N_k50_tors1deg10Nmm_hub50\iterations\it007\it007_L030_Y032_C005_S4R_4p5mm_odb.npz` (ODB `it007_L030_Y032_C005_S4R_4p5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 22746 OpenSees shell nodes, 22746 Abaqus nodes; 22644 OpenSees facets, 22644 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 3.03e-05 mm, element centroids 2.43e-05 mm (element size 4.5 mm): **same mesh**
- laminates: flange: 21756 facets, [0/0/30/0/0]; web: 888 facets, [0/0/-30/0/0/0/0/30/0/0]
- section points: 30 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t, 7b, 7m, 7t, 8b, 8m, 8t, 9b, 9m, 9t, 10b, 10m, 10t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (955, -2.34, 63.96) | +0.17479 | +0.17492 | +0.17492 | +0.07% | 0.07% | 1.0007 | PASS |
| displacement | uy | node at (693.7, -41.06, -45.05) | -0.090137 | -0.090255 | -0.090255 | -0.13% | 0.35% | 1.0017 | PASS |
| displacement | uz | node at (1000, 69.17, 0) | -2.26 | -2.2622 | -2.2622 | -0.10% | 0.10% | 1.0010 | PASS |
| rotation | rx | node at (130.6, 55.79, 0.8248) | -0.0044963 | -0.0044831 | -0.0044831 | +0.29% | 1.92% | 1.0019 | PASS |
| rotation | ry | node at (977.5, -69.17, 0) | +0.0046631 | +0.0046919 | +0.0046919 | +0.62% | 1.71% | 1.0057 | PASS |
| rotation | rz | node at (4.505, 13.7, 56.41) | -0.0012087 | -0.0014263 | -0.0014263 | -18.00% | 25.85% | 0.9186 | CHECK |
| displacement | |u| | node at (1000, 2.34, -63.96) | +2.2669 | +2.2691 | +2.2691 | +0.10% | 0.10% | 1.0010 | PASS |
| rigid end x0 | ux | reference point (4.6e-23 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (4.6e-23 from the OpenSees node) | +0 | +0 | +0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (4.6e-23 from the OpenSees node) | +0 | -1e-34 | -1e-34 |  | 10000000467011018967515459750118451621360651973256352270136120687585172453138652246085709730672087734789980591301762832316076019816481199717762949320963416953653172125828272414476078889423036750809797674169530317443023862839188371278795847282114719822143550619985641472.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (4.6e-23 from the OpenSees node) | +0 | +7.9874e-44 | +7.9874e-44 |  | 7987401246651455726571523494791840717540748060551012579531093399132512996619963870617609215126044575013171256393018039138284512867929076821715433367968134377142451686438359555553948099506894164144078645905099806553296703463642751964160621998218288312916901888.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (4.6e-23 from the OpenSees node) | +0 | +1e-31 | +1e-31 |  | 9999999796611897904299718894714980558722689074180883030460386026436408643366999009703506125304151938457807863574758066215136795463688286802503489245396702399882522442822641902403710634870128787987722670108216606481247766189092192613022852276862293063603489415025808900096.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (4.6e-23 from the OpenSees node) | +0 | +1.2331e-43 | +1.2331e-43 |  | 12331426486058389884721275521906501309728595071112786523382550088153252245675382586419244081106292004653054564576113641359176052047393465800671645231582773075436424669737720472174934344697325861456873761041335195083214018594534555872707711709147293143743332352.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (1e-12 from the OpenSees node) | -4.3597e-11 | -6.5136e-11 | -6.5136e-11 |  | 49.41% | 1.4941 | PASS (~0) |
| rigid end xL | uy | reference point (1e-12 from the OpenSees node) | -0.025397 | -0.025382 | -0.025382 | +0.06% | 0.06% | 0.9994 | PASS |
| rigid end xL | uz | reference point (1e-12 from the OpenSees node) | -2.26 | -2.2622 | -2.2622 | -0.10% | 0.10% | 1.0010 | PASS |
| rigid end xL | rx | reference point (1e-12 from the OpenSees node) | -1.15e-11 | -1.3821e-11 | -1.3821e-11 |  | 20.18% | 1.2018 | PASS (~0) |
| rigid end xL | ry | reference point (1e-12 from the OpenSees node) | +0.002717 | +0.0027188 | +0.0027188 | +0.07% | 0.07% | 1.0007 | PASS |
| rigid end xL | rz | reference point (1e-12 from the OpenSees node) | +0.00026716 | +0.00026773 | +0.00026773 |  | 0.21% | 1.0021 | PASS (~0) |
| membrane strain | exx (SE1) | element at (6.757, 1.066e-14, -63.96) | -0.00036296 | -0.00036485 | +0.00036485 | -0.52% | 0.17% | 1.0007 | PASS |
| membrane strain | eyy (SE2) | element at (11.26, -47.39, -42.17) | +0.00021576 | +0.00022576 | -0.00022576 | +4.63% | 1.24% | 1.0024 | CHECK |
| membrane strain | gxy (SE3) | element at (6.757, -50.72, 38.95) | -0.00047801 | -0.00047658 | -0.00047873 | +0.30% | 0.41% | 1.0018 | PASS |
| curvature | kxx (SK2) | element at (2.252, -12.21, -58.21) | -0.0002874 | -0.00030624 | -0.00030864 | -6.56% | 15.26% | 1.0852 | CHECK |
| curvature | kyy (SK1) | element at (930.2, 50.7, -4.972) | +0.00050351 | +0.00050295 | -0.00051523 | -0.11% | 4.92% | 1.0038 | PASS |
| curvature | kxy (SK3) | element at (2.252, 14.6, 54.25) | -0.00031855 | -0.00037469 | +0.00037469 | -17.62% | 19.92% | 0.9849 | CHECK |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (6.757, 1.066e-14, 63.96) | +66.019 | +66.661 | +66.661 | +0.97% | 0.26% | 1.0008 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (241, -48.44, -13.26) | +1.4513 | +1.4567 | -1.5057 | +0.38% | 1.62% | 1.0026 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (6.757, -50.72, 38.95) | -1.9211 | -1.9147 | -1.93 | +0.33% | 0.47% | 1.0025 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (6.757, 1.066e-14, 63.96) | +64.67 | +65.166 | +65.166 | +0.77% | 0.20% | 1.0007 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (11.26, 53.95, 30.38) | -1.3679 | -1.4705 | -1.4705 | -7.50% | 1.52% | 1.0027 | CHECK |
| flange ply 1 (0 deg) top | t12 (S12) | element at (6.757, -50.72, 38.95) | -1.9232 | -1.9171 | -1.9297 | +0.32% | 0.44% | 1.0022 | PASS |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (6.757, 1.066e-14, 63.96) | +64.67 | +65.166 | +65.166 | +0.77% | 0.20% | 1.0007 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (11.26, 53.95, 30.38) | -1.3679 | -1.4705 | -1.4705 | -7.50% | 1.52% | 1.0027 | CHECK |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (6.757, -50.72, 38.95) | -1.9232 | -1.9171 | -1.9297 | +0.32% | 0.44% | 1.0022 | PASS |
| flange ply 2 (0 deg) top | s1 (S11) | element at (6.757, 1.066e-14, 63.96) | +63.32 | +63.671 | +63.671 | +0.55% | 0.17% | 1.0007 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (11.26, 53.95, 30.38) | -1.3347 | -1.4352 | -1.4352 | -7.53% | 1.48% | 1.0027 | CHECK |
| flange ply 2 (0 deg) top | t12 (S12) | element at (6.757, -50.72, 38.95) | -1.9253 | -1.9194 | -1.9294 | +0.31% | 0.42% | 1.0019 | PASS |
| flange ply 3 (30 deg) bottom | s1 (S11) | element at (2.252, 51.9, 21.45) | +27.64 | +27.123 | +27.513 | -1.87% | 0.46% | 1.0014 | PASS |
| flange ply 3 (30 deg) bottom | s2 (S22) | element at (2.252, -43.28, 44.29) | +2.2582 | +2.257 | +2.257 | -0.06% | 0.82% | 1.0021 | PASS |
| flange ply 3 (30 deg) bottom | t12 (S12) | element at (11.26, 1.066e-14, -63.96) | +2.5748 | +2.6093 | -2.6093 | +1.34% | 0.43% | 1.0012 | PASS |
| flange ply 3 (30 deg) top | s1 (S11) | element at (2.252, -50.72, -38.95) | -28.68 | -28.562 | +28.562 | +0.41% | 0.45% | 1.0010 | PASS |
| flange ply 3 (30 deg) top | s2 (S22) | element at (2.252, -43.28, 44.29) | +2.278 | +2.2814 | +2.2814 | +0.15% | 0.81% | 1.0020 | PASS |
| flange ply 3 (30 deg) top | t12 (S12) | element at (11.26, 1.066e-14, 63.96) | -2.5802 | -2.6128 | -2.6128 | -1.26% | 0.44% | 1.0012 | PASS |
| flange ply 4 (0 deg) bottom | s1 (S11) | element at (2.252, 1.066e-14, 63.96) | +63.241 | +63.285 | +63.285 | +0.07% | 0.17% | 1.0007 | PASS |
| flange ply 4 (0 deg) bottom | s2 (S22) | element at (11.26, 53.59, 25.76) | -1.3235 | -1.3965 | -1.4036 | -5.52% | 1.48% | 1.0027 | CHECK |
| flange ply 4 (0 deg) bottom | t12 (S12) | element at (6.757, -50.72, 38.95) | -1.9275 | -1.9218 | -1.9292 | +0.29% | 0.40% | 1.0016 | PASS |
| flange ply 4 (0 deg) top | s1 (S11) | element at (2.252, 1.066e-14, 63.96) | +64.586 | +64.738 | +64.738 | +0.24% | 0.19% | 1.0007 | PASS |
| flange ply 4 (0 deg) top | s2 (S22) | element at (11.26, 53.59, 25.76) | -1.3926 | -1.4621 | -1.4621 | -4.99% | 1.54% | 1.0028 | CHECK |
| flange ply 4 (0 deg) top | t12 (S12) | element at (6.757, -50.72, 38.95) | -1.9296 | -1.9242 | -1.9289 | +0.28% | 0.40% | 1.0013 | PASS |
| flange ply 5 (0 deg) bottom | s1 (S11) | element at (2.252, 1.066e-14, 63.96) | +64.586 | +64.738 | +64.738 | +0.24% | 0.19% | 1.0007 | PASS |
| flange ply 5 (0 deg) bottom | s2 (S22) | element at (11.26, 53.59, 25.76) | -1.3926 | -1.4621 | -1.4621 | -4.99% | 1.54% | 1.0028 | CHECK |
| flange ply 5 (0 deg) bottom | t12 (S12) | element at (6.757, -50.72, 38.95) | -1.9296 | -1.9242 | -1.9289 | +0.28% | 0.40% | 1.0013 | PASS |
| flange ply 5 (0 deg) top | s1 (S11) | element at (2.252, 1.066e-14, 63.96) | +65.932 | +66.191 | +66.191 | +0.39% | 0.24% | 1.0007 | PASS |
| flange ply 5 (0 deg) top | s2 (S22) | element at (11.26, 53.59, 25.76) | -1.4617 | -1.5276 | -1.5276 | -4.51% | 1.65% | 1.0028 | CHECK |
| flange ply 5 (0 deg) top | t12 (S12) | element at (6.757, -50.72, 38.95) | -1.9317 | -1.9266 | -1.9286 | +0.26% | 0.40% | 1.0011 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (997.7, -62.42, 0) | +10.194 | +10.076 | +10.076 | -1.16% | 1.25% | 1.0018 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (993.2, 66.92, 0) | +0.26997 | +0.35361 | +0.35361 | +30.98% | 6.69% | 1.0066 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (975.2, 66.92, 0) | -0.17787 | -0.17989 | -0.20585 | -1.14% | 10.11% | 1.0210 | CHECK |
| web ply 1 (0 deg) top | s1 (S11) | element at (997.7, -62.42, 0) | +8.7165 | +8.6076 | +8.6076 | -1.25% | 1.04% | 1.0020 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (993.2, 66.92, 0) | +0.23927 | +0.31126 | +0.31126 | +30.09% | 5.78% | 1.0045 | CHECK |
| web ply 1 (0 deg) top | t12 (S12) | element at (2.252, -62.42, 0) | -0.15111 | -0.1846 | -0.1846 | -22.17% | 10.12% | 1.0212 | CHECK |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (997.7, -62.42, 0) | +8.7165 | +8.6076 | +8.6076 | -1.25% | 1.04% | 1.0020 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (993.2, 66.92, 0) | +0.23927 | +0.31126 | +0.31126 | +30.09% | 5.78% | 1.0045 | CHECK |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (2.252, -62.42, 0) | -0.15111 | -0.1846 | -0.1846 | -22.17% | 10.12% | 1.0212 | CHECK |
| web ply 2 (0 deg) top | s1 (S11) | element at (997.7, -66.92, 0) | +7.522 | +7.4742 | +7.4742 | -0.63% | 0.84% | 1.0021 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (993.2, 66.92, 0) | +0.20858 | +0.26891 | +0.26891 | +28.93% | 4.81% | 1.0027 | CHECK |
| web ply 2 (0 deg) top | t12 (S12) | element at (2.252, -62.42, 0) | -0.13631 | -0.16336 | -0.16336 | -19.84% | 10.14% | 1.0217 | CHECK |
| web ply 3 (-30 deg) bottom | s1 (S11) | element at (997.7, -66.92, 0) | +5.5087 | +5.3047 | +5.3047 | -3.70% | 2.38% | 0.9982 | CHECK |
| web ply 3 (-30 deg) bottom | s2 (S22) | element at (979.7, 62.42, -3.553e-15) | -0.2124 | -0.21007 | +0.25652 | +1.10% | 8.79% | 1.0108 | PASS |
| web ply 3 (-30 deg) bottom | t12 (S12) | element at (979.7, -66.92, 0) | +0.19643 | +0.19848 | +0.20728 | +1.05% | 1.81% | 1.0038 | PASS |
| web ply 3 (-30 deg) top | s1 (S11) | element at (997.7, -66.92, 0) | +4.5472 | +4.4052 | +4.4052 | -3.12% | 1.61% | 0.9992 | CHECK |
| web ply 3 (-30 deg) top | s2 (S22) | element at (2.252, -62.42, 0) | -0.15981 | -0.18193 | +0.20179 | -13.84% | 8.05% | 1.0061 | CHECK |
| web ply 3 (-30 deg) top | t12 (S12) | element at (993.2, -66.92, 0) | +0.17983 | +0.184 | +0.1858 | +2.32% | 1.37% | 1.0032 | PASS |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (997.7, -66.92, 0) | +6.4922 | +6.5029 | +6.5029 | +0.17% | 0.66% | 1.0022 | PASS |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (993.2, 66.92, 0) | +0.17788 | +0.22656 | +0.22656 | +27.37% | 3.86% | 1.0012 | CHECK |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (2.252, -62.42, 0) | -0.12151 | -0.14211 | -0.14211 | -16.95% | 10.18% | 1.0228 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (997.7, -66.92, 0) | +5.4624 | +5.5315 | +5.5315 | +1.27% | 0.51% | 1.0022 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (993.2, 66.92, 0) | +0.14719 | +0.18421 | +0.18421 | +25.16% | 3.09% | 1.0002 | CHECK |
| web ply 4 (0 deg) top | t12 (S12) | element at (2.252, -62.42, 0) | -0.10671 | -0.12087 | -0.12087 | -13.26% | 10.29% | 1.0259 | CHECK |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (997.7, -66.92, 0) | +5.4624 | +5.5315 | +5.5315 | +1.27% | 0.51% | 1.0022 | PASS |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (993.2, 66.92, 0) | +0.14719 | +0.18421 | +0.18421 | +25.16% | 3.09% | 1.0002 | CHECK |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (2.252, -62.42, 0) | -0.10671 | -0.12087 | -0.12087 | -13.26% | 10.29% | 1.0259 | CHECK |
| web ply 5 (0 deg) top | s1 (S11) | element at (975.2, -66.92, 0) | +4.5125 | +4.5215 | -4.5602 | +0.20% | 0.46% | 1.0023 | PASS |
| web ply 5 (0 deg) top | s2 (S22) | element at (993.2, -66.92, 0) | -0.11649 | -0.14186 | +0.14186 | -21.78% | 2.77% | 0.9998 | CHECK |
| web ply 5 (0 deg) top | t12 (S12) | element at (2.252, 62.42, -3.553e-15) | -0.091914 | -0.099619 | -0.099619 | -8.38% | 10.43% | 1.0299 | CHECK |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (975.2, -66.92, 0) | +4.5125 | +4.5215 | -4.5602 | +0.20% | 0.46% | 1.0023 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (993.2, -66.92, 0) | -0.11649 | -0.14186 | +0.14186 | -21.78% | 2.77% | 0.9998 | CHECK |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (2.252, 62.42, -3.553e-15) | -0.091914 | -0.099619 | -0.099619 | -8.38% | 10.43% | 1.0299 | CHECK |
| web ply 6 (0 deg) top | s1 (S11) | element at (997.7, 66.92, 0) | -5.4624 | -5.5315 | -5.5315 | -1.27% | 0.51% | 1.0022 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (993.2, -66.92, 0) | -0.14719 | -0.18421 | -0.18421 | -25.16% | 3.09% | 1.0002 | CHECK |
| web ply 6 (0 deg) top | t12 (S12) | element at (2.252, 62.42, -3.553e-15) | -0.10671 | -0.12087 | -0.12087 | -13.26% | 10.29% | 1.0259 | CHECK |
| web ply 7 (0 deg) bottom | s1 (S11) | element at (997.7, 66.92, 0) | -5.4624 | -5.5315 | -5.5315 | -1.27% | 0.51% | 1.0022 | PASS |
| web ply 7 (0 deg) bottom | s2 (S22) | element at (993.2, -66.92, 0) | -0.14719 | -0.18421 | -0.18421 | -25.16% | 3.09% | 1.0002 | CHECK |
| web ply 7 (0 deg) bottom | t12 (S12) | element at (2.252, 62.42, -3.553e-15) | -0.10671 | -0.12087 | -0.12087 | -13.26% | 10.29% | 1.0259 | CHECK |
| web ply 7 (0 deg) top | s1 (S11) | element at (997.7, 66.92, 0) | -6.4922 | -6.5029 | -6.5029 | -0.17% | 0.66% | 1.0022 | PASS |
| web ply 7 (0 deg) top | s2 (S22) | element at (993.2, -66.92, 0) | -0.17788 | -0.22656 | -0.22656 | -27.37% | 3.86% | 1.0012 | CHECK |
| web ply 7 (0 deg) top | t12 (S12) | element at (2.252, 62.42, -3.553e-15) | -0.12151 | -0.14211 | -0.14211 | -16.95% | 10.18% | 1.0228 | CHECK |
| web ply 8 (30 deg) bottom | s1 (S11) | element at (997.7, 66.92, 0) | -4.5472 | -4.4052 | -4.4052 | +3.12% | 1.61% | 0.9992 | CHECK |
| web ply 8 (30 deg) bottom | s2 (S22) | element at (2.252, 62.42, -3.553e-15) | +0.15982 | +0.18193 | -0.20179 | +13.84% | 8.05% | 1.0061 | CHECK |
| web ply 8 (30 deg) bottom | t12 (S12) | element at (993.2, 66.92, 0) | +0.17983 | +0.184 | +0.1858 | +2.32% | 1.37% | 1.0032 | PASS |
| web ply 8 (30 deg) top | s1 (S11) | element at (997.7, 66.92, 0) | -5.5087 | -5.3047 | -5.3047 | +3.70% | 2.38% | 0.9982 | CHECK |
| web ply 8 (30 deg) top | s2 (S22) | element at (979.7, -62.42, 0) | +0.2124 | +0.21007 | -0.25652 | -1.10% | 8.79% | 1.0108 | PASS |
| web ply 8 (30 deg) top | t12 (S12) | element at (979.7, 66.92, 0) | +0.19643 | +0.19848 | +0.20728 | +1.05% | 1.81% | 1.0038 | PASS |
| web ply 9 (0 deg) bottom | s1 (S11) | element at (997.7, 66.92, 0) | -7.522 | -7.4742 | -7.4742 | +0.63% | 0.84% | 1.0021 | PASS |
| web ply 9 (0 deg) bottom | s2 (S22) | element at (993.2, -66.92, 0) | -0.20858 | -0.26891 | -0.26891 | -28.93% | 4.81% | 1.0027 | CHECK |
| web ply 9 (0 deg) bottom | t12 (S12) | element at (2.252, 62.42, -3.553e-15) | -0.13631 | -0.16336 | -0.16336 | -19.84% | 10.14% | 1.0217 | CHECK |
| web ply 9 (0 deg) top | s1 (S11) | element at (997.7, 62.42, -3.553e-15) | -8.7165 | -8.6076 | -8.6076 | +1.25% | 1.04% | 1.0020 | PASS |
| web ply 9 (0 deg) top | s2 (S22) | element at (993.2, -66.92, 0) | -0.23927 | -0.31126 | -0.31126 | -30.09% | 5.78% | 1.0045 | CHECK |
| web ply 9 (0 deg) top | t12 (S12) | element at (2.252, 62.42, -3.553e-15) | -0.15111 | -0.1846 | -0.1846 | -22.17% | 10.12% | 1.0212 | CHECK |
| web ply 10 (0 deg) bottom | s1 (S11) | element at (997.7, 62.42, -3.553e-15) | -8.7165 | -8.6076 | -8.6076 | +1.25% | 1.04% | 1.0020 | PASS |
| web ply 10 (0 deg) bottom | s2 (S22) | element at (993.2, -66.92, 0) | -0.23927 | -0.31126 | -0.31126 | -30.09% | 5.78% | 1.0045 | CHECK |
| web ply 10 (0 deg) bottom | t12 (S12) | element at (2.252, 62.42, -3.553e-15) | -0.15111 | -0.1846 | -0.1846 | -22.17% | 10.12% | 1.0212 | CHECK |
| web ply 10 (0 deg) top | s1 (S11) | element at (997.7, 62.42, -3.553e-15) | -10.194 | -10.076 | -10.076 | +1.16% | 1.25% | 1.0018 | PASS |
| web ply 10 (0 deg) top | s2 (S22) | element at (993.2, -66.92, 0) | -0.26997 | -0.35361 | -0.35361 | -30.98% | 6.69% | 1.0066 | CHECK |
| web ply 10 (0 deg) top | t12 (S12) | element at (975.2, -66.92, 0) | -0.17787 | -0.17989 | -0.20585 | -1.14% | 10.11% | 1.0210 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (2.252, 1.066e-14, -63.96) | -9.3266 | -9.3176 | +9.3176 | +0.10% | 0.17% | 1.0007 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.252, 12.21, 58.21) | +0.23848 | +0.22919 | -0.22919 | -3.90% | 16.84% | 0.9316 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (997.7, 49.71, 17.45) | +0.56802 | +0.56066 | -0.56844 | -1.30% | 0.44% | 1.0017 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (2.252, -62.42, 0) | +0.13723 | +0.1357 | +0.1357 | -1.12% | 8.51% | 1.0129 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (20.27, 62.42, -3.553e-15) | -0.0052063 | -0.0050434 | -0.0060189 | +3.13% | 6.17% | 1.0068 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (997.7, -66.92, 0) | +0.0088392 | +0.0080333 | +0.0090679 | -9.12% | 3.65% | 0.9976 | CHECK |

**69/121 PASS, 52 CHECK.**

Pictures: `it007_L030_Y032_C005_along_x.png`, `it007_L030_Y032_C005_deformed.png`, `it007_L030_Y032_C005_fields.png`, `it007_L030_Y032_C005_parity.png`
