# it001_L028_Y002_C005: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-21-26 (Orchestrator)\boom_1m_comp100N_k40_tors1deg10Nmm_hub50\iterations\it001\results\it001_L028_Y002_C005.npz`
- Abaqus results: `Code for Project\11-21-26 (Orchestrator)\boom_1m_comp100N_k40_tors1deg10Nmm_hub50\iterations\it001\it001_L028_Y002_C005_S4R_4p5mm_odb.npz` (ODB `it001_L028_Y002_C005_S4R_4p5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 22746 OpenSees shell nodes, 22746 Abaqus nodes; 22644 OpenSees facets, 22644 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 3.03e-05 mm, element centroids 2.43e-05 mm (element size 4.5 mm): **same mesh**
- laminates: flange: 21756 facets, [0/30/0]; web: 888 facets, [0/-30/0/0/30/0]
- section points: 18 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (955, -2.34, 63.96) | +0.19621 | +0.19638 | +0.19638 | +0.09% | 0.09% | 1.0009 | PASS |
| displacement | uy | node at (545, -2.34, -63.96) | -0.13621 | -0.1364 | -0.1364 | -0.14% | 0.41% | 1.0012 | PASS |
| displacement | uz | node at (1000, 69.17, 0) | -2.5474 | -2.5505 | -2.5505 | -0.12% | 0.12% | 1.0012 | PASS |
| rotation | rx | node at (900.9, -60.17, 0) | -0.0082038 | -0.0080345 | +0.0080345 | +2.06% | 5.33% | 0.9966 | PASS |
| rotation | ry | node at (977.5, -69.17, 0) | +0.0060521 | +0.0061222 | +0.0061222 | +1.16% | 2.78% | 1.0088 | PASS |
| rotation | rz | node at (4.505, 54.11, 28.04) | -0.0021467 | -0.0022048 | -0.0026035 | -2.71% | 30.76% | 0.9425 | CHECK |
| displacement | |u| | node at (1000, 2.34, -63.96) | +2.5553 | +2.5583 | +2.5583 | +0.12% | 0.12% | 1.0012 | PASS |
| rigid end x0 | ux | reference point (4.6e-23 from the OpenSees node) | +0 | +2.3946e-36 | +2.3946e-36 |  | 239455746992340433097807435045524135895707437797666404681899756079601108743107353035441664575419405166561390352170566821467466064510446321032721841781272332633129629337768291767831213951166013045557359611223125574185015891329260592442123899139812472445654514026938368.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (4.6e-23 from the OpenSees node) | +0 | +1.8418e-36 | +1.8418e-36 |  | 184178401368875676176834901914174988486383264946348052779964703836936052788882555543051483882185153232042226482444157751017255232148384915100377213214961584279845876017864315769626225492216250400624209589835844107043315268492718657186467031228232517734322253626081280.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (4.6e-23 from the OpenSees node) | +0 | -9.9574e-35 | -9.9574e-35 |  | 9957409459780346655239502730571352820262034904840756040134133010002357640728061699543742105809069011987822367808712385943312768704288820162199645290462319523042702116109685898766033238232924518407559854650401278266146020108820924396591795330052784696718347799831248896.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (4.6e-23 from the OpenSees node) | +0 | -2.5453e-35 | -2.5453e-35 |  | 2545332126557817927587564979482577289170400534900358797720108094792702589797208278192288662533652813771045228432344408799708060270897888421029874901430887683508117527140534795286603202761991469045791683446108011227294588592854144166745792383363075022974345788191145984.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (4.6e-23 from the OpenSees node) | +0 | +1e-31 | +1e-31 |  | 9999997445623196270250215739571548385259143987628277824464279476757428919969741488012425410154141948455140392983833534837061154756082397260273154519534543577286923200266854199769934175413315049419794105911709309418197625655132426764657882098036414872633273559305993322496.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (4.6e-23 from the OpenSees node) | +0 | +1.4298e-34 | +1.4298e-34 |  | 14297544676713693884201282226086275195382055902934985305438612927140760089877610997397094944625482298002923746576752629447658411995161325639254297992262525627611419506940305547603362297367822521302985618597923465355340528225358606129335196333483672575350256039375142912.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (1e-12 from the OpenSees node) | -3.7776e-11 | -6.7233e-11 | -6.7233e-11 |  | 77.98% | 1.7798 | PASS (~0) |
| rigid end xL | uy | reference point (1e-12 from the OpenSees node) | -0.039604 | -0.039594 | -0.039594 | +0.03% | 0.03% | 0.9997 | PASS |
| rigid end xL | uz | reference point (1e-12 from the OpenSees node) | -2.5474 | -2.5505 | -2.5505 | -0.12% | 0.12% | 1.0012 | PASS |
| rigid end xL | rx | reference point (1e-12 from the OpenSees node) | -2.1429e-12 | -1.7074e-11 | -1.7074e-11 |  | 696.78% | 7.9678 | PASS (~0) |
| rigid end xL | ry | reference point (1e-12 from the OpenSees node) | +0.0030463 | +0.0030487 | +0.0030487 | +0.08% | 0.08% | 1.0008 | PASS |
| rigid end xL | rz | reference point (1e-12 from the OpenSees node) | +0.00040409 | +0.00040472 | +0.00040472 |  | 0.16% | 1.0016 | PASS (~0) |
| membrane strain | exx (SE1) | element at (6.757, 1.066e-14, -63.96) | -0.00040649 | -0.00040917 | +0.00040917 | -0.66% | 0.27% | 1.0009 | PASS |
| membrane strain | eyy (SE2) | element at (11.26, 50.72, 38.95) | -0.00039487 | -0.00043356 | -0.00043356 | -9.80% | 2.13% | 1.0034 | CHECK |
| membrane strain | gxy (SE3) | element at (11.26, -47.39, 42.17) | -0.00061693 | -0.00062384 | -0.00062384 | -1.12% | 0.78% | 1.0019 | PASS |
| curvature | kxx (SK2) | element at (6.757, -53.59, -25.76) | +0.00054739 | +0.00065687 | -0.00065687 | +20.00% | 33.27% | 1.2032 | CHECK |
| curvature | kyy (SK1) | element at (11.26, 53.91, 2.005) | +0.0014405 | +0.0014656 | -0.0016737 | +1.74% | 14.06% | 1.0074 | CHECK |
| curvature | kxy (SK3) | element at (2.252, 51.9, 21.45) | -0.00069936 | -0.00096766 | +0.00096766 | -38.36% | 33.07% | 1.0343 | CHECK |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (6.757, 1.066e-14, 63.96) | +130.16 | +132 | +132 | +1.42% | 0.50% | 1.0009 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (11.26, 53.91, 2.005) | -2.6917 | -2.7658 | +3.0188 | -2.75% | 2.31% | 1.0034 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (11.26, -47.39, 42.17) | -2.356 | -2.3724 | -2.3724 | -0.69% | 0.83% | 1.0024 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (6.757, 1.066e-14, 63.96) | +127.3 | +128.41 | +128.41 | +0.88% | 0.31% | 1.0009 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (11.26, 53.95, 30.38) | -2.4036 | -2.6833 | -2.6833 | -11.63% | 2.18% | 1.0034 | CHECK |
| flange ply 1 (0 deg) top | t12 (S12) | element at (11.26, -47.39, 42.17) | -2.3606 | -2.3837 | -2.3837 | -0.98% | 0.79% | 1.0021 | PASS |
| flange ply 2 (30 deg) bottom | s1 (S11) | element at (2.252, 51.9, 21.45) | +40.006 | +37.745 | -37.745 | -5.65% | 0.91% | 1.0011 | CHECK |
| flange ply 2 (30 deg) bottom | s2 (S22) | element at (988.7, -53.91, 2.005) | +2.9295 | +2.9927 | +3.2055 | +2.16% | 1.70% | 1.0029 | PASS |
| flange ply 2 (30 deg) bottom | t12 (S12) | element at (11.26, 1.066e-14, -63.96) | +3.0171 | +3.0821 | -3.084 | +2.16% | 1.21% | 1.0014 | PASS |
| flange ply 2 (30 deg) top | s1 (S11) | element at (2.252, 51.9, 21.45) | +37.317 | +33.528 | +36.381 | -10.15% | 0.88% | 1.0002 | CHECK |
| flange ply 2 (30 deg) top | s2 (S22) | element at (11.26, -48.44, 13.26) | +2.9143 | +3.0686 | +3.0686 | +5.29% | 1.69% | 1.0028 | CHECK |
| flange ply 2 (30 deg) top | t12 (S12) | element at (11.26, -4.581, -63.29) | +3.0197 | +3.0632 | -3.0835 | +1.44% | 1.22% | 1.0014 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (2.252, 1.066e-14, 63.96) | +127.13 | +127.38 | +127.38 | +0.20% | 0.30% | 1.0009 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (11.26, 53.59, 25.76) | -2.479 | -2.6931 | -2.6931 | -8.64% | 2.19% | 1.0034 | CHECK |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (11.26, -47.39, 42.17) | -2.3651 | -2.3949 | -2.3949 | -1.26% | 0.78% | 1.0017 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (2.252, 1.066e-14, 63.96) | +129.88 | +130.63 | +130.63 | +0.57% | 0.49% | 1.0009 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (11.26, 53.59, 25.76) | -2.6518 | -2.8289 | -2.8289 | -6.68% | 2.33% | 1.0035 | CHECK |
| flange ply 3 (0 deg) top | t12 (S12) | element at (11.26, 47.39, -42.17) | +2.3696 | +2.4062 | -2.4062 | +1.54% | 0.78% | 1.0014 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (997.7, -66.92, 0) | +19.846 | +19.671 | +19.671 | -0.88% | 1.20% | 1.0013 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (984.2, -62.42, 0) | -0.45638 | -0.41659 | +0.68327 | +8.72% | 6.68% | 1.0010 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (2.252, -62.42, 0) | -0.22438 | -0.25723 | -0.25723 | -14.64% | 16.03% | 1.0030 | CHECK |
| web ply 1 (0 deg) top | s1 (S11) | element at (997.7, -66.92, 0) | +16.985 | +17.033 | +17.033 | +0.28% | 0.87% | 1.0015 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (993.2, 66.92, 0) | +0.39463 | +0.60139 | +0.60139 | +52.39% | 5.92% | 1.0012 | CHECK |
| web ply 1 (0 deg) top | t12 (S12) | element at (2.252, -62.42, 0) | -0.20558 | -0.22143 | -0.22143 | -7.71% | 16.68% | 0.9955 | CHECK |
| web ply 2 (-30 deg) bottom | s1 (S11) | element at (997.7, -66.92, 0) | +11.078 | +8.9286 | +8.9286 | -19.40% | 5.01% | 0.9912 | CHECK |
| web ply 2 (-30 deg) bottom | s2 (S22) | element at (993.2, 66.92, 0) | +0.33297 | +0.53629 | +0.53629 | +61.06% | 8.63% | 1.0000 | CHECK |
| web ply 2 (-30 deg) bottom | t12 (S12) | element at (984.2, -66.92, 0) | +0.34574 | +0.34624 | +0.37163 | +0.14% | 2.42% | 1.0025 | PASS |
| web ply 2 (-30 deg) top | s1 (S11) | element at (997.7, -66.92, 0) | +8.4874 | +6.823 | +6.823 | -19.61% | 4.56% | 0.9941 | CHECK |
| web ply 2 (-30 deg) top | s2 (S22) | element at (993.2, 66.92, 0) | +0.27756 | +0.44194 | +0.44194 | +59.22% | 7.56% | 1.0002 | CHECK |
| web ply 2 (-30 deg) top | t12 (S12) | element at (993.2, -66.92, 0) | +0.33818 | +0.39776 | +0.39776 | +17.62% | 2.44% | 1.0022 | CHECK |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (997.7, -66.92, 0) | +14.123 | +14.394 | +14.394 | +1.92% | 0.59% | 1.0016 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (993.2, 66.92, 0) | +0.34961 | +0.51951 | +0.51951 | +48.60% | 5.40% | 1.0013 | CHECK |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (997.7, 62.42, -3.553e-15) | +0.18833 | +0.17877 | -0.18562 | -5.07% | 18.26% | 0.9762 | CHECK |
| web ply 3 (0 deg) top | s1 (S11) | element at (975.2, -66.92, 0) | +12.431 | +12.481 | +12.481 | +0.41% | 0.46% | 1.0016 | PASS |
| web ply 3 (0 deg) top | s2 (S22) | element at (876.1, -66.92, 0) | -0.31339 | -0.31137 | -0.43763 | +0.65% | 5.21% | 1.0013 | PASS |
| web ply 3 (0 deg) top | t12 (S12) | element at (997.7, 62.42, -3.553e-15) | +0.17135 | +0.14367 | -0.14981 | -16.15% | 20.09% | 0.9516 | CHECK |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (975.2, -66.92, 0) | +12.431 | +12.481 | +12.481 | +0.41% | 0.46% | 1.0016 | PASS |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (876.1, -66.92, 0) | -0.31339 | -0.31137 | -0.43763 | +0.65% | 5.21% | 1.0013 | PASS |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (997.7, 62.42, -3.553e-15) | +0.17135 | +0.14367 | -0.14981 | -16.15% | 20.09% | 0.9516 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (997.7, 66.92, 0) | -14.123 | -14.394 | -14.394 | -1.92% | 0.59% | 1.0016 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (993.2, -66.92, 0) | -0.34961 | -0.51951 | -0.51951 | -48.60% | 5.40% | 1.0013 | CHECK |
| web ply 4 (0 deg) top | t12 (S12) | element at (997.7, -62.42, 0) | +0.18833 | +0.17877 | -0.18562 | -5.07% | 18.26% | 0.9762 | CHECK |
| web ply 5 (30 deg) bottom | s1 (S11) | element at (997.7, 66.92, 0) | -8.4874 | -6.823 | -6.823 | +19.61% | 4.56% | 0.9941 | CHECK |
| web ply 5 (30 deg) bottom | s2 (S22) | element at (993.2, -66.92, 0) | -0.27756 | -0.44194 | -0.44194 | -59.22% | 7.56% | 1.0002 | CHECK |
| web ply 5 (30 deg) bottom | t12 (S12) | element at (993.2, 66.92, 0) | +0.33818 | +0.39776 | +0.39776 | +17.62% | 2.44% | 1.0022 | CHECK |
| web ply 5 (30 deg) top | s1 (S11) | element at (997.7, 66.92, 0) | -11.078 | -8.9286 | -8.9286 | +19.40% | 5.01% | 0.9912 | CHECK |
| web ply 5 (30 deg) top | s2 (S22) | element at (993.2, -66.92, 0) | -0.33297 | -0.53629 | -0.53629 | -61.06% | 8.63% | 1.0000 | CHECK |
| web ply 5 (30 deg) top | t12 (S12) | element at (984.2, 66.92, 0) | +0.34574 | +0.34624 | +0.37163 | +0.14% | 2.42% | 1.0025 | PASS |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (997.7, 66.92, 0) | -16.985 | -17.033 | -17.033 | -0.28% | 0.87% | 1.0015 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (993.2, -66.92, 0) | -0.39463 | -0.60139 | -0.60139 | -52.39% | 5.92% | 1.0012 | CHECK |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (2.252, 62.42, -3.553e-15) | -0.20558 | -0.22143 | -0.22143 | -7.71% | 16.68% | 0.9955 | CHECK |
| web ply 6 (0 deg) top | s1 (S11) | element at (997.7, 66.92, 0) | -19.846 | -19.671 | -19.671 | +0.88% | 1.20% | 1.0013 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (984.2, 62.42, -3.553e-15) | +0.45638 | +0.41659 | -0.68327 | -8.72% | 6.68% | 1.0010 | CHECK |
| web ply 6 (0 deg) top | t12 (S12) | element at (2.252, 62.42, -3.553e-15) | -0.22438 | -0.25723 | -0.25723 | -14.64% | 16.03% | 1.0030 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (2.252, 1.066e-14, -63.96) | -9.3022 | -9.2886 | +9.3095 | +0.15% | 0.29% | 1.0008 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.252, 51.9, 21.45) | +0.27033 | +0.21586 | +0.21586 | -20.15% | 31.84% | 0.8300 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (997.7, 49.71, 17.45) | +0.66966 | +0.61812 | +0.61812 | -7.70% | 0.69% | 1.0013 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (2.252, -62.42, 0) | +0.060999 | +0.063069 | -0.063271 | +3.39% | 23.02% | 1.0712 | CHECK |
| section moment (N mm/mm) | M22 (SM2) | element at (997.7, -66.92, 0) | -0.0031751 | -0.0024314 | -0.0030743 | +23.42% | 17.78% | 0.9932 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (997.7, -66.92, 0) | +0.010954 | +0.0092699 | -0.0092699 | -15.37% | 3.04% | 0.9929 | CHECK |

**45/85 PASS, 40 CHECK.**

Pictures: `it001_L028_Y002_C005_along_x.png`, `it001_L028_Y002_C005_deformed.png`, `it001_L028_Y002_C005_fields.png`, `it001_L028_Y002_C005_parity.png`
