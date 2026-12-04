# it005_L021_Y001_S005_axial50N: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\12-02-26 (Orchestrator)\trac_shape_test_comp50N_k10_tors1deg_hub40\iterations\it005\results\it005_L021_Y001_S005_axial50N.npz`
- Abaqus results: `Code for Project\12-02-26 (Orchestrator)\trac_shape_test_comp50N_k10_tors1deg_hub40\iterations\it005\it005_L021_Y001_S005_axial50N_S4R_5mm_odb.npz` (ODB `it005_L021_Y001_S005_axial50N_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 8241 OpenSees shell nodes, 8241 Abaqus nodes; 8000 OpenSees facets, 8000 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 3.52e-06 mm, element centroids 2.75e-06 mm (element size 5 mm): **same mesh**
- laminates: flange: 7200 facets, [0/0/0]; web: 800 facets, [0/0/0/0/0/0]
- section points: 18 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (1000, -52.14, 67.41) | -0.011736 | -0.011741 | -0.011741 | -0.04% | 0.03% | 1.0001 | PASS |
| displacement | uy | node at (985, 0.7461, 10.17) | -0.00045058 | -0.00045612 | -0.00045612 | -1.23% | 0.69% | 0.9986 | PASS |
| displacement | uz | node at (1000, 52.26, 67.44) | +0.030699 | +0.030763 | +0.030763 | +0.21% | 0.20% | 1.0020 | PASS |
| rotation | rx | node at (15, -0.1863, 5.09) | -6.6017e-05 | -6.714e-05 | -6.714e-05 | -1.70% | 9.52% | 1.0130 | CHECK |
| rotation | ry | node at (995, 0, -22.29) | -6.4909e-05 | -6.3008e-05 | -7.6966e-05 | +2.93% | 1.62% | 1.0023 | PASS |
| rotation | rz | node at (995, -0.7441, 10.15) | -4.2652e-05 | -4.3705e-05 | -4.3705e-05 | -2.47% | 7.35% | 1.0177 | PASS |
| displacement | |u| | node at (1000, -52.14, 67.41) | +0.032866 | +0.032927 | +0.032927 | +0.19% | 0.18% | 1.0018 | PASS |
| rigid end x0 | ux | reference point (1.7e-06 from the OpenSees node) | +0 | -5e-35 | -5e-35 |  | 5000000233505509483757729875059225810680325986628176135068060343792586226569326123042854865336043867394990295650881416158038009908240599858881474660481708476826586062914136207238039444711518375404898837084765158721511931419594185639397923641057359911071775309992820736.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (1.7e-06 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (1.7e-06 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (1.7e-06 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (1.7e-06 from the OpenSees node) | +0 | +1.4013e-45 | +1.4013e-45 |  | 140129846432481691111806434785566107465367142678540215684332028609181211162206053456514613980513188195726163921902580937390799512478124937027992961050958638832948367009146739738065018436988596674594863808535127709645584509689525440933954837646744165426397184.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (1.7e-06 from the OpenSees node) | +0 | -0 | -0 |  | 0.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (1.7e-06 from the OpenSees node) | -0.0097021 | -0.0097027 | -0.0097027 | -0.01% | 0.01% | 1.0001 | PASS |
| rigid end xL | uy | reference point (1.7e-06 from the OpenSees node) | -0.00014305 | -0.00014333 | -0.00014333 | -0.19% | 0.19% | 1.0019 | PASS |
| rigid end xL | uz | reference point (1.7e-06 from the OpenSees node) | +0.030699 | +0.030763 | +0.030763 | +0.21% | 0.21% | 1.0021 | PASS |
| rigid end xL | rx | reference point (1.7e-06 from the OpenSees node) | +9.3307e-14 | -2.957e-14 | -2.957e-14 |  | 131.69% | -0.3169 | PASS (~0) |
| rigid end xL | ry | reference point (1.7e-06 from the OpenSees node) | -6.1398e-05 | -6.1526e-05 | -6.1526e-05 | -0.21% | 0.21% | 1.0021 | PASS |
| rigid end xL | rz | reference point (1.7e-06 from the OpenSees node) | -2.8611e-07 | -2.8665e-07 | -2.8665e-07 |  | 0.19% | 1.0019 | PASS (~0) |
| membrane strain | exx (SE1) | element at (22.5, -49.7, 66.68) | -1.1691e-05 | -1.1695e-05 | -1.1702e-05 | -0.03% | 0.04% | 1.0001 | PASS |
| membrane strain | eyy (SE2) | element at (17.5, -40.2, 63.06) | +3.809e-06 | +3.8605e-06 | +3.8957e-06 | +1.35% | 0.47% | 1.0005 | PASS |
| membrane strain | gxy (SE3) | element at (2.5, 1.706e-16, -19.5) | -2.7923e-06 | -2.5844e-06 | -2.5844e-06 | +7.45% | 17.61% | 0.9784 | CHECK |
| curvature | kxx (SK2) | element at (2.5, -31.32, 58.09) | +7.8697e-06 | +7.9853e-06 | +7.9993e-06 | +1.47% | 6.20% | 1.0195 | PASS |
| curvature | kyy (SK1) | element at (12.5, -0.4652, 7.622) | -1.498e-05 | -1.5558e-05 | -1.5558e-05 | -3.86% | 9.33% | 1.0105 | CHECK |
| curvature | kxy (SK3) | element at (7.5, -0.09314, 2.545) | +6.8339e-06 | +7.0287e-06 | -9.8529e-06 | +2.85% | 34.32% | 1.1415 | CHECK |
| flange ply 1 (0 deg) bottom | s1 (S11) | element at (2.5, -44.88, 65.04) | -2.6465 | -2.6483 | -2.6483 | -0.07% | 0.04% | 1.0002 | PASS |
| flange ply 1 (0 deg) bottom | s2 (S22) | element at (2.5, -35.67, 60.74) | -0.020526 | -0.020363 | -0.0205 | +0.79% | 6.71% | 0.9887 | PASS |
| flange ply 1 (0 deg) bottom | t12 (S12) | element at (997.5, -49.7, 66.68) | -0.011805 | -0.012075 | +0.012075 | -2.28% | 19.39% | 1.0253 | CHECK |
| flange ply 1 (0 deg) top | s1 (S11) | element at (2.5, -49.7, 66.68) | -2.6081 | -2.6077 | -2.6077 | +0.02% | 0.03% | 1.0002 | PASS |
| flange ply 1 (0 deg) top | s2 (S22) | element at (2.5, -35.67, 60.74) | -0.019962 | -0.019972 | -0.019972 | -0.05% | 5.81% | 0.9870 | PASS |
| flange ply 1 (0 deg) top | t12 (S12) | element at (997.5, -49.7, 66.68) | -0.010812 | -0.010467 | +0.010467 | +3.18% | 18.58% | 0.9959 | CHECK |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (2.5, -49.7, 66.68) | -2.6081 | -2.6077 | -2.6077 | +0.02% | 0.03% | 1.0002 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (2.5, -35.67, 60.74) | -0.019962 | -0.019972 | -0.019972 | -0.05% | 5.81% | 0.9870 | PASS |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (997.5, -49.7, 66.68) | -0.010812 | -0.010467 | +0.010467 | +3.18% | 18.58% | 0.9959 | CHECK |
| flange ply 2 (0 deg) top | s1 (S11) | element at (7.5, -49.7, 66.68) | -2.5969 | -2.5928 | -2.6007 | +0.16% | 0.03% | 1.0002 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (2.5, -35.67, 60.74) | -0.019397 | -0.01958 | -0.01958 | -0.94% | 4.91% | 0.9865 | PASS |
| flange ply 2 (0 deg) top | t12 (S12) | element at (997.5, -49.7, 66.68) | -0.0098184 | -0.0088605 | +0.0088605 | +9.76% | 18.96% | 0.9762 | CHECK |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (7.5, -49.7, 66.68) | -2.5969 | -2.5928 | -2.6007 | +0.16% | 0.03% | 1.0002 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (2.5, -35.67, 60.74) | -0.019397 | -0.01958 | -0.01958 | -0.94% | 4.91% | 0.9865 | PASS |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (997.5, -49.7, 66.68) | -0.0098184 | -0.0088605 | +0.0088605 | +9.76% | 18.96% | 0.9762 | CHECK |
| flange ply 3 (0 deg) top | s1 (S11) | element at (7.5, -44.88, 65.04) | -2.6274 | -2.6434 | -2.6434 | -0.61% | 0.04% | 1.0002 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (2.5, -35.67, 60.74) | -0.018832 | -0.019188 | -0.019188 | -1.89% | 4.26% | 0.9875 | PASS |
| flange ply 3 (0 deg) top | t12 (S12) | element at (997.5, -49.7, 66.68) | -0.008825 | -0.0072535 | -0.0074939 | +17.81% | 20.24% | 0.9673 | CHECK |
| web ply 1 (0 deg) bottom | s1 (S11) | element at (62.5, 1.194e-15, -2.786) | -1.6458 | -1.6449 | -1.6449 | +0.06% | 0.09% | 0.9993 | PASS |
| web ply 1 (0 deg) bottom | s2 (S22) | element at (2.5, 1.194e-15, -2.786) | -0.013469 | -0.013506 | -0.013506 | -0.27% | 5.88% | 0.9798 | PASS |
| web ply 1 (0 deg) bottom | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -0.013012 | -0.012043 | -0.012043 | +7.45% | 15.77% | 0.9681 | CHECK |
| web ply 1 (0 deg) top | s1 (S11) | element at (62.5, 1.194e-15, -2.786) | -1.6458 | -1.6449 | -1.6449 | +0.06% | 0.09% | 0.9993 | PASS |
| web ply 1 (0 deg) top | s2 (S22) | element at (2.5, 1.194e-15, -2.786) | -0.013469 | -0.013506 | -0.013506 | -0.27% | 5.88% | 0.9798 | PASS |
| web ply 1 (0 deg) top | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -0.013012 | -0.012043 | -0.012043 | +7.45% | 15.77% | 0.9681 | CHECK |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (62.5, 1.194e-15, -2.786) | -1.6458 | -1.6449 | -1.6449 | +0.06% | 0.09% | 0.9993 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (2.5, 1.194e-15, -2.786) | -0.013469 | -0.013506 | -0.013506 | -0.27% | 5.88% | 0.9798 | PASS |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -0.013012 | -0.012043 | -0.012043 | +7.45% | 15.77% | 0.9681 | CHECK |
| web ply 2 (0 deg) top | s1 (S11) | element at (62.5, 1.194e-15, -2.786) | -1.6458 | -1.6449 | -1.6449 | +0.06% | 0.09% | 0.9993 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (2.5, 1.194e-15, -2.786) | -0.013469 | -0.013506 | -0.013506 | -0.27% | 5.88% | 0.9798 | PASS |
| web ply 2 (0 deg) top | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -0.013012 | -0.012043 | -0.012043 | +7.45% | 15.77% | 0.9681 | CHECK |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (62.5, 1.194e-15, -2.786) | -1.6458 | -1.6449 | -1.6449 | +0.06% | 0.09% | 0.9993 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (2.5, 1.194e-15, -2.786) | -0.013469 | -0.013506 | -0.013506 | -0.27% | 5.88% | 0.9798 | PASS |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -0.013012 | -0.012043 | -0.012043 | +7.45% | 15.77% | 0.9681 | CHECK |
| web ply 3 (0 deg) top | s1 (S11) | element at (62.5, 1.194e-15, -2.786) | -1.6458 | -1.6449 | -1.6449 | +0.06% | 0.09% | 0.9993 | PASS |
| web ply 3 (0 deg) top | s2 (S22) | element at (2.5, 1.194e-15, -2.786) | -0.013469 | -0.013506 | -0.013506 | -0.27% | 5.88% | 0.9798 | PASS |
| web ply 3 (0 deg) top | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -0.013012 | -0.012043 | -0.012043 | +7.45% | 15.77% | 0.9681 | CHECK |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (62.5, 1.194e-15, -2.786) | -1.6458 | -1.6449 | -1.6449 | +0.06% | 0.09% | 0.9993 | PASS |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (2.5, 1.194e-15, -2.786) | -0.013469 | -0.013506 | -0.013506 | -0.27% | 5.88% | 0.9798 | PASS |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -0.013012 | -0.012043 | -0.012043 | +7.45% | 15.77% | 0.9681 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (62.5, 1.194e-15, -2.786) | -1.6458 | -1.6449 | -1.6449 | +0.06% | 0.09% | 0.9993 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (2.5, 1.194e-15, -2.786) | -0.013469 | -0.013506 | -0.013506 | -0.27% | 5.88% | 0.9798 | PASS |
| web ply 4 (0 deg) top | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -0.013012 | -0.012043 | -0.012043 | +7.45% | 15.77% | 0.9681 | CHECK |
| web ply 5 (0 deg) bottom | s1 (S11) | element at (62.5, 1.194e-15, -2.786) | -1.6458 | -1.6449 | -1.6449 | +0.06% | 0.09% | 0.9993 | PASS |
| web ply 5 (0 deg) bottom | s2 (S22) | element at (2.5, 1.194e-15, -2.786) | -0.013469 | -0.013506 | -0.013506 | -0.27% | 5.88% | 0.9798 | PASS |
| web ply 5 (0 deg) bottom | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -0.013012 | -0.012043 | -0.012043 | +7.45% | 15.77% | 0.9681 | CHECK |
| web ply 5 (0 deg) top | s1 (S11) | element at (62.5, 1.194e-15, -2.786) | -1.6458 | -1.6449 | -1.6449 | +0.06% | 0.09% | 0.9993 | PASS |
| web ply 5 (0 deg) top | s2 (S22) | element at (997.5, 1.194e-15, -2.786) | -0.013469 | -0.013506 | -0.013506 | -0.27% | 5.88% | 0.9798 | PASS |
| web ply 5 (0 deg) top | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -0.013012 | -0.012043 | -0.012043 | +7.45% | 15.77% | 0.9681 | CHECK |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (62.5, 1.194e-15, -2.786) | -1.6458 | -1.6449 | -1.6449 | +0.06% | 0.09% | 0.9993 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (997.5, 1.194e-15, -2.786) | -0.013469 | -0.013506 | -0.013506 | -0.27% | 5.88% | 0.9798 | PASS |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -0.013012 | -0.012043 | -0.012043 | +7.45% | 15.77% | 0.9681 | CHECK |
| web ply 6 (0 deg) top | s1 (S11) | element at (62.5, 1.194e-15, -2.786) | -1.6458 | -1.6449 | -1.6449 | +0.06% | 0.09% | 0.9993 | PASS |
| web ply 6 (0 deg) top | s2 (S22) | element at (997.5, 1.194e-15, -2.786) | -0.013469 | -0.013506 | -0.013506 | -0.27% | 5.88% | 0.9798 | PASS |
| web ply 6 (0 deg) top | t12 (S12) | element at (2.5, 1.706e-16, -19.5) | -0.013012 | -0.012043 | -0.012043 | +7.45% | 15.77% | 0.9681 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (62.5, 1.194e-15, -2.786) | -0.34562 | -0.34543 | -0.34543 | +0.06% | 0.05% | 1.0000 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.5, 1.194e-15, -2.786) | -0.0028285 | -0.0028362 | -0.0028362 | -0.27% | 5.46% | 0.9852 | PASS |
| section force (N/mm) | N12 (SF3) | element at (2.5, 1.706e-16, -19.5) | -0.0027326 | -0.0025291 | -0.0025291 | +7.45% | 16.66% | 0.9729 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (2.5, -31.32, 58.09) | +0.00016908 | +0.0001717 | +0.0001717 | +1.55% | 6.22% | 1.0195 | PASS |
| section moment (N mm/mm) | M22 (SM2) | element at (12.5, -0.4652, 7.622) | -1.0783e-05 | -1.1212e-05 | -1.1212e-05 | -3.98% | 9.39% | 1.0111 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (7.5, -0.09314, 2.545) | +3.0721e-06 | +3.1597e-06 | -4.4293e-06 |  | 34.32% | 1.1415 | PASS (~0) |

**61/85 PASS, 24 CHECK.**

Pictures: `it005_L021_Y001_S005_axial50N_along_x.png`, `it005_L021_Y001_S005_axial50N_deformed.png`, `it005_L021_Y001_S005_axial50N_fields.png`, `it005_L021_Y001_S005_axial50N_parity.png`
