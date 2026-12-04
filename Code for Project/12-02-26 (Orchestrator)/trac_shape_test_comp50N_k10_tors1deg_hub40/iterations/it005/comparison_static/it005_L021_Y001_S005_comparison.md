# it005_L021_Y001_S005: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\12-02-26 (Orchestrator)\trac_shape_test_comp50N_k10_tors1deg_hub40\iterations\it005\results\it005_L021_Y001_S005.npz`
- Abaqus results: `Code for Project\12-02-26 (Orchestrator)\trac_shape_test_comp50N_k10_tors1deg_hub40\iterations\it005\it005_L021_Y001_S005_S4R_5mm_odb.npz` (ODB `it005_L021_Y001_S005_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 8241 OpenSees shell nodes, 8241 Abaqus nodes; 8000 OpenSees facets, 8000 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 3.52e-06 mm, element centroids 2.75e-06 mm (element size 5 mm): **same mesh**
- laminates: flange: 7200 facets, [0/0/0]; web: 800 facets, [0/0/0/0/0/0]
- section points: 18 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (935, 0, -22.29) | -0.33262 | -0.33338 | -0.33338 | -0.23% | 0.21% | 1.0021 | PASS |
| displacement | uy | node at (865, -52.14, 67.41) | +0.12625 | +0.12767 | +0.12768 | +1.12% | 1.19% | 1.0074 | PASS |
| displacement | uz | node at (1000, 52.26, 67.44) | -5.1195 | -5.131 | -5.131 | -0.23% | 0.19% | 1.0019 | PASS |
| rotation | rx | node at (900, 0.1868, 5.097) | -0.011366 | -0.011306 | -0.011306 | +0.53% | 1.61% | 0.9996 | PASS |
| rotation | ry | node at (975, -52.14, 67.41) | +0.0078631 | +0.0078553 | +0.0079828 | -0.10% | 1.12% | 1.0017 | PASS |
| rotation | rz | node at (5, 0.7461, 10.17) | -0.0031511 | -0.0031493 | -0.0031493 | +0.06% | 10.65% | 0.9910 | CHECK |
| displacement | |u| | node at (1000, 52.26, 67.44) | +5.1261 | +5.1377 | +5.1377 | +0.23% | 0.19% | 1.0019 | PASS |
| rigid end x0 | ux | reference point (1.7e-06 from the OpenSees node) | +0 | -5.6128e-35 | -5.6128e-35 |  | 5612821369227040434282174980723153725962390721277825301345632608352221574655230930567387722535970688180674444190495649115966037361385733520632427583520325500683948068332631330468987778954775251773535475478822984013702136629459757576243635005983664837355609220857200640.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (1.7e-06 from the OpenSees node) | +0 | -4.1801e-37 | -4.1801e-37 |  | 41801486528863718224743181184233238534012154040060899606774297159244791634105105573670657822021827889859094848549092596573196710108629197058782165528273529818409785048157219883640244719074375890488303679896744885812680480471971413956508635140616407873685935303426048.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (1.7e-06 from the OpenSees node) | +0 | -4.987e-35 | -4.987e-35 |  | 4986990587531028562659433530066333277433172582589911870376104329848295241200723663831499373166797347892513807776388021403624778263424958148060457836176381709768238668749924989324149878898192085253078137349686225504428250593232715803925760351800930866577138153580134400.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (1.7e-06 from the OpenSees node) | +0 | +6.9778e-36 | +6.9778e-36 |  | 697782099273763478449838898522741034248803987567863918506232189424807198164309045811631831993261390314643011667215922102664780016408727029016987011828490434061993854270287842064919059382406953049660493949328983140546829666792936387830302311784053918119994240503119872.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (1.7e-06 from the OpenSees node) | +0 | +4.8195e-32 | +4.8195e-32 |  | 4819498038759783536947416894203257622913255103950842074031372544873846091520825800525759095522505694405892164209769592967787035949048370045759536324799381700388138395906026562136583755756772509516331200538360755617461942995463696586456322242063817557469375945533491773440.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (1.7e-06 from the OpenSees node) | +0 | -2.792e-33 | -2.792e-33 |  | 279199965192654195536493057476294723596199432787533609279384373129806059812116025917132516889208787770453155941837339045736091445671978927397178584874808965919715082052898213581577301651523697294895441254130391904693249939793441735523327399893808588059746140220918071296.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (1.7e-06 from the OpenSees node) | +0.030699 | +0.030763 | +0.030763 | +0.21% | 0.21% | 1.0021 | PASS |
| rigid end xL | uy | reference point (1.7e-06 from the OpenSees node) | +0.025592 | +0.025923 | +0.025923 | +1.29% | 1.29% | 1.0129 | PASS |
| rigid end xL | uz | reference point (1.7e-06 from the OpenSees node) | -4.9939 | -5.0035 | -5.0035 | -0.19% | 0.19% | 1.0019 | PASS |
| rigid end xL | rx | reference point (1.7e-06 from the OpenSees node) | -0.0024045 | -0.0024408 | -0.0024408 |  | 1.51% | 1.0151 | PASS (~0) |
| rigid end xL | ry | reference point (1.7e-06 from the OpenSees node) | +0.0063369 | +0.0063501 | +0.0063501 | +0.21% | 0.21% | 1.0021 | PASS |
| rigid end xL | rz | reference point (1.7e-06 from the OpenSees node) | +1.3881e-05 | +1.3916e-05 | +1.3916e-05 |  | 0.25% | 1.0025 | PASS (~0) |
| membrane strain | exx (SE1) | element at (2.5, 1.706e-16, -19.5) | -0.00070077 | -0.00070936 | -0.00070936 | -1.23% | 0.25% | 1.0021 | PASS |
| membrane strain | eyy (SE2) | element at (32.5, 1.706e-16, -19.5) | +0.00019824 | +0.00019945 | +0.00020211 | +0.61% | 0.94% | 1.0033 | PASS |
| membrane strain | gxy (SE3) | element at (497.5, 5.619, 27.29) | +0.00081471 | +0.00081549 | +0.00081549 | +0.10% | 0.43% | 1.0009 | PASS |
| curvature | kxx (SK2) | element at (2.5, -40.2, 63.06) | -0.00059108 | -0.00058863 | -0.00058863 | +0.41% | 6.35% | 1.0004 | PASS |
| curvature | kyy (SK1) | element at (87.5, -0.09314, 2.545) | +0.0019686 | +0.0019476 | +0.0019476 | -1.07% | 1.92% | 0.9912 | PASS |
| curvature | kxy (SK3) | element at (7.5, 0.09339, 2.548) | -0.00059983 | -0.00060411 | +0.00062843 | -0.71% | 12.34% | 1.0172 | CHECK |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (2.5, -49.7, 66.68) | +107.95 | +107.64 | +107.64 | -0.29% | 0.23% | 1.0021 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (2.5, -40.2, 63.06) | +0.89377 | +0.87744 | +0.91441 | -1.83% | 2.98% | 0.9908 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (497.5, 5.619, 27.29) | +3.8008 | +3.8043 | +3.8043 | +0.09% | 0.20% | 1.0010 | PASS |
| flange ply 1 (0 deg) top | s1 (S11) | element at (2.5, -49.7, 66.68) | +105.65 | +105.84 | +105.84 | +0.18% | 0.23% | 1.0021 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (2.5, -40.2, 63.06) | +0.84769 | +0.83358 | +0.87146 | -1.66% | 4.53% | 0.9901 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (497.5, 5.619, 27.29) | +3.798 | +3.8015 | +3.8015 | +0.09% | 0.20% | 1.0010 | PASS |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (2.5, -49.7, 66.68) | +105.65 | +105.84 | +105.84 | +0.18% | 0.23% | 1.0021 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (2.5, -40.2, 63.06) | +0.84769 | +0.83358 | +0.87146 | -1.66% | 4.53% | 0.9901 | PASS |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (497.5, 5.619, 27.29) | +3.798 | +3.8015 | +3.8015 | +0.09% | 0.20% | 1.0010 | PASS |
| flange ply 2 (0 deg) top | s1 (S11) | element at (7.5, -49.7, 66.68) | +103.49 | +103.49 | +104.05 | -0.00% | 0.23% | 1.0021 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (2.5, -44.88, 65.04) | +0.80593 | +0.82852 | +0.82852 | +2.80% | 3.27% | 0.9914 | PASS |
| flange ply 2 (0 deg) top | t12 (S12) | element at (502.5, 5.619, 27.29) | +3.7951 | +3.7988 | +3.7988 | +0.10% | 0.20% | 1.0010 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (7.5, -49.7, 66.68) | +103.49 | +103.49 | +104.05 | -0.00% | 0.23% | 1.0021 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (2.5, -44.88, 65.04) | +0.80593 | +0.82852 | +0.82852 | +2.80% | 3.27% | 0.9914 | PASS |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (502.5, 5.619, 27.29) | +3.7951 | +3.7988 | +3.7988 | +0.10% | 0.20% | 1.0010 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (7.5, -49.7, 66.68) | +103.13 | +102.75 | +103.02 | -0.37% | 0.24% | 1.0021 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (2.5, -44.88, 65.04) | +0.77729 | +0.78557 | +0.78557 | +1.07% | 1.72% | 0.9915 | PASS |
| flange ply 3 (0 deg) top | t12 (S12) | element at (502.5, 5.619, 27.29) | +3.7923 | +3.7961 | +3.7961 | +0.10% | 0.21% | 1.0010 | PASS |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | -155.79 | -157.67 | -157.67 | -1.20% | 0.30% | 1.0022 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | -1.0465 | -1.1192 | -1.1192 | -6.95% | 7.01% | 0.9796 | CHECK |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -2.6939 | -2.4537 | -2.6575 | +8.92% | 1.97% | 0.9973 | CHECK |
| web ply 1 (0 deg) top | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | -155.81 | -157.69 | -157.69 | -1.20% | 0.30% | 1.0022 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | -1.0467 | -1.1194 | -1.1194 | -6.94% | 7.01% | 0.9796 | CHECK |
| web ply 1 (0 deg) top | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -2.6939 | -2.4537 | -2.6575 | +8.92% | 1.97% | 0.9973 | CHECK |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | -155.81 | -157.69 | -157.69 | -1.20% | 0.30% | 1.0022 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | -1.0467 | -1.1194 | -1.1194 | -6.94% | 7.01% | 0.9796 | CHECK |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -2.6939 | -2.4537 | -2.6575 | +8.92% | 1.97% | 0.9973 | CHECK |
| web ply 2 (0 deg) top | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | -155.83 | -157.71 | -157.71 | -1.20% | 0.30% | 1.0022 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | -1.0469 | -1.1196 | -1.1196 | -6.94% | 7.00% | 0.9796 | CHECK |
| web ply 2 (0 deg) top | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -2.6939 | -2.4538 | -2.6574 | +8.92% | 1.97% | 0.9973 | CHECK |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | -155.83 | -157.71 | -157.71 | -1.20% | 0.30% | 1.0022 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | -1.0469 | -1.1196 | -1.1196 | -6.94% | 7.00% | 0.9796 | CHECK |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -2.6939 | -2.4538 | -2.6574 | +8.92% | 1.97% | 0.9973 | CHECK |
| web ply 3 (0 deg) top | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | -155.85 | -157.73 | -157.73 | -1.20% | 0.30% | 1.0022 | PASS |
| web ply 3 (0 deg) top | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | -1.0471 | -1.1197 | -1.1197 | -6.94% | 7.00% | 0.9797 | CHECK |
| web ply 3 (0 deg) top | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -2.6939 | -2.4538 | -2.6574 | +8.91% | 1.97% | 0.9973 | CHECK |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | -155.85 | -157.73 | -157.73 | -1.20% | 0.30% | 1.0022 | PASS |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | -1.0471 | -1.1197 | -1.1197 | -6.94% | 7.00% | 0.9797 | CHECK |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -2.6939 | -2.4538 | -2.6574 | +8.91% | 1.97% | 0.9973 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | -155.87 | -157.75 | -157.75 | -1.20% | 0.30% | 1.0022 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | -1.0473 | -1.1199 | -1.1199 | -6.93% | 7.00% | 0.9797 | CHECK |
| web ply 4 (0 deg) top | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -2.694 | -2.4538 | -2.6574 | +8.91% | 1.97% | 0.9973 | CHECK |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | -155.87 | -157.75 | -157.75 | -1.20% | 0.30% | 1.0022 | PASS |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | -1.0473 | -1.1199 | -1.1199 | -6.93% | 7.00% | 0.9797 | CHECK |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -2.694 | -2.4538 | -2.6574 | +8.91% | 1.97% | 0.9973 | CHECK |
| web ply 5 (0 deg) top | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | -155.89 | -157.77 | -157.77 | -1.20% | 0.30% | 1.0022 | PASS |
| web ply 5 (0 deg) top | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | -1.0475 | -1.1201 | -1.1201 | -6.93% | 7.00% | 0.9797 | CHECK |
| web ply 5 (0 deg) top | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -2.694 | -2.4539 | -2.6573 | +8.91% | 1.97% | 0.9973 | CHECK |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | -155.89 | -157.77 | -157.77 | -1.20% | 0.30% | 1.0022 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | -1.0475 | -1.1201 | -1.1201 | -6.93% | 7.00% | 0.9797 | CHECK |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -2.694 | -2.4539 | -2.6573 | +8.91% | 1.97% | 0.9973 | CHECK |
| web ply 6 (0 deg) top | s1 (S11) | element at (2.5, 1.706e-16, -19.5) | -155.91 | -157.79 | -157.79 | -1.20% | 0.30% | 1.0022 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (2.5, 5.118e-16, -13.93) | -1.0477 | -1.1203 | -1.1203 | -6.93% | 6.99% | 0.9797 | CHECK |
| web ply 6 (0 deg) top | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -2.694 | -2.4539 | -2.6573 | +8.91% | 1.97% | 0.9973 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (2.5, 1.706e-16, -19.5) | -32.729 | -33.123 | -33.123 | -1.20% | 0.27% | 1.0022 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.5, 5.118e-16, -13.93) | -0.21989 | -0.23515 | -0.23515 | -6.94% | 6.54% | 0.9833 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (2.5, 1.706e-16, -19.5) | -0.56573 | -0.5153 | -0.55805 | +8.91% | 0.75% | 1.0005 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (2.5, -40.2, 63.06) | -0.012699 | -0.012644 | -0.012644 | +0.43% | 6.31% | 1.0002 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (87.5, -0.09314, 2.545) | +0.0013351 | +0.0013208 | +0.0013208 | -1.07% | 1.95% | 0.9912 | PASS |
| section moment (N mm/mm) | M12 (SM3) | element at (7.5, 0.09339, 2.548) | -0.00026965 | -0.00027158 | +0.00028251 |  | 11.93% | 1.0171 | PASS (~0) |

**57/85 PASS, 28 CHECK.**

Pictures: `it005_L021_Y001_S005_along_x.png`, `it005_L021_Y001_S005_deformed.png`, `it005_L021_Y001_S005_fields.png`, `it005_L021_Y001_S005_parity.png`
