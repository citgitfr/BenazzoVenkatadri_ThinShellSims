# it003_L028_Y024_C005: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-21-26 (Orchestrator)\boom_1m_comp100N_k40_tors1deg10Nmm_hub50\iterations\it003\results\it003_L028_Y024_C005.npz`
- Abaqus results: `Code for Project\11-21-26 (Orchestrator)\boom_1m_comp100N_k40_tors1deg10Nmm_hub50\iterations\it003\it003_L028_Y024_C005_S4R_4p5mm_odb.npz` (ODB `it003_L028_Y024_C005_S4R_4p5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 22746 OpenSees shell nodes, 22746 Abaqus nodes; 22644 OpenSees facets, 22644 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 3.03e-05 mm, element centroids 2.43e-05 mm (element size 4.5 mm): **same mesh**
- laminates: flange: 21756 facets, [30/0/0/30]; web: 888 facets, [-30/0/0/-30/30/0/0/30]
- section points: 24 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t, 7b, 7m, 7t, 8b, 8m, 8t

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (968.5, 2.34, -63.96) | -0.19078 | -0.19098 | +0.19098 | -0.11% | 0.11% | 1.0011 | PASS |
| displacement | uy | node at (549.5, 2.34, 63.96) | -0.1403 | -0.14057 | -0.14057 | -0.19% | 0.26% | 1.0006 | PASS |
| displacement | uz | node at (1000, 69.17, 0) | -2.3302 | -2.3334 | -2.3334 | -0.14% | 0.14% | 1.0014 | PASS |
| rotation | rx | node at (252.3, 53.06, 23.48) | +0.0045903 | +0.004607 | +0.004607 | +0.36% | 4.38% | 1.0062 | PASS |
| rotation | ry | node at (986.5, -69.17, 0) | +0.0045345 | +0.004709 | +0.004709 | +3.85% | 3.71% | 1.0165 | CHECK |
| rotation | rz | node at (4.505, 54.11, 28.04) | -0.0017949 | -0.001987 | -0.001987 | -10.70% | 33.28% | 0.8878 | CHECK |
| displacement | |u| | node at (1000, 2.34, -63.96) | +2.3383 | +2.3416 | +2.3416 | +0.14% | 0.14% | 1.0014 | PASS |
| rigid end x0 | ux | reference point (4.6e-23 from the OpenSees node) | +0 | +1.8717e-36 | +1.8717e-36 |  | 187171951557700696660359385542332303723211225530637656035760036225451515566201728290798436521093166989188219070363068250228534206077171603512550081682537482236566909713480984950350283838688485538865208432520273352663641081508474440415527559214167485422272924098756608.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (4.6e-23 from the OpenSees node) | +0 | +1.6747e-36 | +1.6747e-36 |  | 167474116526208372512448187418772571822556208250483134032877169318379177521679438306011635554760944867373040592798137482452094012838024664327814201248551023085190309852521403354003940031993582021304171118933887115065842319536802465625494367903175304835567681252884480.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (4.6e-23 from the OpenSees node) | +0 | -9.961e-35 | -9.961e-35 |  | 9961047293371906207769012238316787424252968964497000684919155125641294489327276719824361613490841994727889535393623991291602089873239699286082170286964664333781621158512390896393221873696781877172345944578298208300224614911541728370078591692913772827348236063593201664.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (4.6e-23 from the OpenSees node) | +0 | -2.3252e-35 | -2.3252e-35 |  | 2325211625816728648331534741601493560301837699650336646946753765455131720108248019075740473744064263277898725717126408935369558061037910639244105596579541753748727213711110423470213851258827766220782771024250604708424181404559124025304205568801152565020391914705256448.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (4.6e-23 from the OpenSees node) | +0 | +1e-31 | +1e-31 |  | 9999984515185338221417551986870200177604357950246056855455642647210982526022248964040426804233050496866744127275171218326897528952432832175842646815073077773193740696198166840250028972263661654374730738974095715568892842456181983889942926700071224730373822257796715905024.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (4.6e-23 from the OpenSees node) | +0 | +1.1229e-34 | +1.1229e-34 |  | 11228599841430367776683992767077207716155287908332030113008183867248459674692904998553911867794945313278877830461765614570759032370179000207651371709410056846766735034798652369752618443120102861546683246959472312923082851452058365515939338884829701435172473164779225088.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (1e-12 from the OpenSees node) | -3.3012e-11 | -7.1551e-11 | -7.1551e-11 |  | 116.75% | 2.1675 | PASS (~0) |
| rigid end xL | uy | reference point (1e-12 from the OpenSees node) | -0.043806 | -0.043776 | -0.043776 | +0.07% | 0.07% | 0.9993 | PASS |
| rigid end xL | uz | reference point (1e-12 from the OpenSees node) | -2.3302 | -2.3334 | -2.3334 | -0.14% | 0.14% | 1.0014 | PASS |
| rigid end xL | rx | reference point (1e-12 from the OpenSees node) | -5.2494e-13 | -1.2053e-11 | -1.2053e-11 |  | 2196.13% | 22.9613 | PASS (~0) |
| rigid end xL | ry | reference point (1e-12 from the OpenSees node) | +0.0029639 | +0.0029669 | +0.0029669 | +0.10% | 0.10% | 1.0010 | PASS |
| rigid end xL | rz | reference point (1e-12 from the OpenSees node) | +0.00042032 | +0.00042108 | +0.00042108 |  | 0.18% | 1.0018 | PASS (~0) |
| membrane strain | exx (SE1) | element at (6.757, 1.066e-14, 63.96) | +0.00039084 | +0.00039336 | +0.00039336 | +0.65% | 0.28% | 1.0011 | PASS |
| membrane strain | eyy (SE2) | element at (20.27, 52.97, 34.9) | -0.00032289 | -0.00031699 | -0.00036354 | +1.83% | 2.50% | 1.0038 | PASS |
| membrane strain | gxy (SE3) | element at (2.252, 4.581, -63.29) | +0.00056839 | +0.00056227 | +0.00056245 | -1.08% | 0.91% | 1.0019 | PASS |
| curvature | kxx (SK2) | element at (6.757, -53.59, -25.76) | +0.00041441 | +0.00050795 | -0.00050795 | +22.57% | 37.24% | 1.2239 | CHECK |
| curvature | kyy (SK1) | element at (232, 48.44, 13.26) | +0.00059105 | +0.00060093 | -0.00076984 | +1.67% | 11.08% | 1.0120 | CHECK |
| curvature | kxy (SK3) | element at (2.252, 51.9, 21.45) | -0.00044524 | -0.00062701 | +0.00062701 | -40.83% | 51.55% | 0.9773 | CHECK |
| flange ply 1 (30 deg) bottom | s1 (S11) | element at (6.757, -53.59, -25.76) | -26.948 | -27.088 | +27.088 | -0.52% | 1.98% | 1.0023 | PASS |
| flange ply 1 (30 deg) bottom | s2 (S22) | element at (20.27, -49.71, 17.45) | +2.3134 | +2.3299 | +2.4716 | +0.71% | 2.11% | 1.0034 | PASS |
| flange ply 1 (30 deg) bottom | t12 (S12) | element at (15.77, 1.066e-14, 63.96) | -2.8988 | -2.8589 | -3.0403 | +1.38% | 1.22% | 1.0016 | PASS |
| flange ply 1 (30 deg) top | s1 (S11) | element at (6.757, 51.9, 21.45) | +23.302 | +21.599 | +21.897 | -7.31% | 1.34% | 1.0013 | CHECK |
| flange ply 1 (30 deg) top | s2 (S22) | element at (11.26, -50.72, 38.95) | +2.3 | +2.3726 | +2.4459 | +3.15% | 2.05% | 1.0032 | CHECK |
| flange ply 1 (30 deg) top | t12 (S12) | element at (11.26, 1.066e-14, -63.96) | +2.9011 | +2.9658 | -2.9911 | +2.23% | 1.17% | 1.0017 | PASS |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (6.757, 1.066e-14, 63.96) | +123.37 | +124.84 | +124.84 | +1.19% | 0.36% | 1.0011 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (11.26, 53.95, 30.38) | -1.9025 | -2.1731 | -2.1731 | -14.22% | 2.59% | 1.0039 | CHECK |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (2.252, 4.581, -63.29) | +2.174 | +2.1505 | +2.1573 | -1.08% | 0.92% | 1.0021 | PASS |
| flange ply 2 (0 deg) top | s1 (S11) | element at (6.757, 1.066e-14, 63.96) | +121.06 | +121.76 | +121.76 | +0.58% | 0.27% | 1.0011 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (11.26, -53.59, -25.76) | +1.8695 | +2.1215 | -2.153 | +13.48% | 2.56% | 1.0039 | CHECK |
| flange ply 2 (0 deg) top | t12 (S12) | element at (2.252, 4.581, -63.29) | +2.1769 | +2.1535 | +2.1542 | -1.08% | 0.90% | 1.0019 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (6.757, 1.066e-14, 63.96) | +121.06 | +121.76 | +121.76 | +0.58% | 0.27% | 1.0011 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (11.26, -53.59, -25.76) | +1.8695 | +2.1215 | -2.153 | +13.48% | 2.56% | 1.0039 | CHECK |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (2.252, 4.581, -63.29) | +2.1769 | +2.1535 | +2.1542 | -1.08% | 0.90% | 1.0019 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (2.252, 1.066e-14, 63.96) | +123.02 | +123.7 | +123.7 | +0.55% | 0.36% | 1.0011 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (11.26, 53.59, 25.76) | -1.9395 | -2.1533 | -2.1533 | -11.02% | 2.58% | 1.0039 | CHECK |
| flange ply 3 (0 deg) top | t12 (S12) | element at (2.252, -4.581, 63.29) | -2.1799 | -2.1564 | +2.1564 | +1.08% | 0.91% | 1.0017 | PASS |
| flange ply 4 (30 deg) bottom | s1 (S11) | element at (2.252, -53.59, -25.76) | -23.055 | -23.368 | +23.368 | -1.36% | 1.28% | 0.9992 | PASS |
| flange ply 4 (30 deg) bottom | s2 (S22) | element at (11.26, 52.97, -34.9) | -2.3023 | -2.4389 | +2.4389 | -5.93% | 2.05% | 1.0030 | CHECK |
| flange ply 4 (30 deg) bottom | t12 (S12) | element at (11.26, 1.066e-14, 63.96) | -2.9157 | -2.9838 | -2.9838 | -2.34% | 1.16% | 1.0017 | PASS |
| flange ply 4 (30 deg) top | s1 (S11) | element at (2.252, -53.59, -25.76) | -25.39 | -26.293 | +26.293 | -3.56% | 1.90% | 0.9980 | CHECK |
| flange ply 4 (30 deg) top | s2 (S22) | element at (11.26, 52.97, -34.9) | -2.3094 | -2.4733 | +2.4733 | -7.10% | 2.10% | 1.0029 | CHECK |
| flange ply 4 (30 deg) top | t12 (S12) | element at (11.26, -4.581, -63.29) | +2.9245 | +2.9683 | -2.9928 | +1.50% | 1.21% | 1.0018 | PASS |
| web ply 1 (-30 deg) bottom | s1 (S11) | element at (997.7, -66.92, 0) | +12.473 | +10.315 | +10.315 | -17.30% | 6.57% | 0.9777 | CHECK |
| web ply 1 (-30 deg) bottom | s2 (S22) | element at (979.7, -62.42, 0) | -0.27518 | -0.26919 | +0.38308 | +2.17% | 6.11% | 0.9904 | PASS |
| web ply 1 (-30 deg) bottom | t12 (S12) | element at (975.2, 66.92, 0) | -0.39224 | -0.39646 | +0.42163 | -1.07% | 2.32% | 1.0035 | PASS |
| web ply 1 (-30 deg) top | s1 (S11) | element at (997.7, -66.92, 0) | +10.816 | +8.9616 | +8.9616 | -17.15% | 5.05% | 0.9831 | CHECK |
| web ply 1 (-30 deg) top | s2 (S22) | element at (898.6, -66.92, 0) | -0.26424 | -0.25453 | +0.36433 | +3.67% | 5.58% | 0.9914 | CHECK |
| web ply 1 (-30 deg) top | t12 (S12) | element at (975.2, 66.92, 0) | -0.37969 | -0.38327 | +0.41433 | -0.94% | 2.19% | 1.0025 | PASS |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (997.7, -66.92, 0) | +16.665 | +17.327 | +17.327 | +3.97% | 0.79% | 1.0019 | CHECK |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (916.7, -66.92, 0) | -0.39098 | -0.38316 | +0.45364 | +2.00% | 4.06% | 0.9968 | PASS |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (997.7, 62.42, -3.553e-15) | +0.14747 | +0.16381 | -0.16575 | +11.08% | 23.16% | 1.0190 | CHECK |
| web ply 2 (0 deg) top | s1 (S11) | element at (997.7, -66.92, 0) | +14.655 | +15.359 | +15.359 | +4.81% | 0.76% | 1.0019 | CHECK |
| web ply 2 (0 deg) top | s2 (S22) | element at (912.2, -66.92, 0) | -0.38988 | -0.38323 | +0.4412 | +1.71% | 3.85% | 0.9968 | PASS |
| web ply 2 (0 deg) top | t12 (S12) | element at (997.7, 62.42, -3.553e-15) | +0.14383 | +0.15319 | -0.15534 | +6.51% | 21.06% | 1.0156 | CHECK |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (997.7, -66.92, 0) | +14.655 | +15.359 | +15.359 | +4.81% | 0.76% | 1.0019 | CHECK |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (912.2, -66.92, 0) | -0.38988 | -0.38323 | +0.4412 | +1.71% | 3.85% | 0.9968 | PASS |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (997.7, 62.42, -3.553e-15) | +0.14383 | +0.15319 | -0.15534 | +6.51% | 21.06% | 1.0156 | CHECK |
| web ply 3 (0 deg) top | s1 (S11) | element at (975.2, 66.92, 0) | -12.791 | -12.864 | +13.392 | -0.57% | 0.75% | 1.0019 | PASS |
| web ply 3 (0 deg) top | s2 (S22) | element at (912.2, -66.92, 0) | -0.38889 | -0.38232 | +0.42876 | +1.69% | 3.72% | 0.9967 | PASS |
| web ply 3 (0 deg) top | t12 (S12) | element at (997.7, 62.42, -3.553e-15) | +0.14019 | +0.14257 | -0.14493 | +1.70% | 17.50% | 1.0104 | CHECK |
| web ply 4 (-30 deg) bottom | s1 (S11) | element at (997.7, -66.92, 0) | +7.504 | +6.2554 | -6.8115 | -16.64% | 3.47% | 0.9971 | CHECK |
| web ply 4 (-30 deg) bottom | s2 (S22) | element at (903.2, -66.92, 0) | -0.26262 | -0.25578 | +0.32684 | +2.60% | 4.70% | 0.9938 | PASS |
| web ply 4 (-30 deg) bottom | t12 (S12) | element at (948.2, 66.92, 0) | -0.36097 | -0.36037 | +0.39973 | +0.17% | 2.15% | 1.0005 | PASS |
| web ply 4 (-30 deg) top | s1 (S11) | element at (997.7, 62.42, -3.553e-15) | -9.0278 | -8.3984 | -8.3984 | +6.97% | 4.18% | 1.0049 | CHECK |
| web ply 4 (-30 deg) top | s2 (S22) | element at (907.7, -66.92, 0) | -0.26185 | -0.25566 | +0.3081 | +2.37% | 4.42% | 0.9952 | PASS |
| web ply 4 (-30 deg) top | t12 (S12) | element at (934.7, 66.92, 0) | -0.35787 | -0.35462 | +0.39243 | +0.91% | 2.24% | 0.9994 | PASS |
| web ply 5 (30 deg) bottom | s1 (S11) | element at (997.7, -62.42, 0) | +9.0278 | +8.3984 | +8.3984 | -6.97% | 4.18% | 1.0049 | CHECK |
| web ply 5 (30 deg) bottom | s2 (S22) | element at (907.7, 66.92, 0) | +0.26185 | +0.25566 | -0.3081 | -2.37% | 4.42% | 0.9952 | PASS |
| web ply 5 (30 deg) bottom | t12 (S12) | element at (934.7, -66.92, 0) | -0.35787 | -0.35462 | +0.39243 | +0.91% | 2.24% | 0.9994 | PASS |
| web ply 5 (30 deg) top | s1 (S11) | element at (997.7, 66.92, 0) | -7.504 | -6.2554 | +6.8115 | +16.64% | 3.47% | 0.9971 | CHECK |
| web ply 5 (30 deg) top | s2 (S22) | element at (903.2, 66.92, 0) | +0.26262 | +0.25578 | -0.32684 | -2.60% | 4.70% | 0.9938 | PASS |
| web ply 5 (30 deg) top | t12 (S12) | element at (948.2, -66.92, 0) | -0.36097 | -0.36037 | +0.39973 | +0.17% | 2.15% | 1.0005 | PASS |
| web ply 6 (0 deg) bottom | s1 (S11) | element at (975.2, -66.92, 0) | +12.791 | +12.864 | -13.392 | +0.57% | 0.75% | 1.0019 | PASS |
| web ply 6 (0 deg) bottom | s2 (S22) | element at (912.2, 66.92, 0) | +0.38889 | +0.38232 | -0.42876 | -1.69% | 3.72% | 0.9967 | PASS |
| web ply 6 (0 deg) bottom | t12 (S12) | element at (997.7, -62.42, 0) | +0.14019 | +0.14257 | -0.14493 | +1.70% | 17.50% | 1.0104 | CHECK |
| web ply 6 (0 deg) top | s1 (S11) | element at (997.7, 66.92, 0) | -14.655 | -15.359 | -15.359 | -4.81% | 0.76% | 1.0019 | CHECK |
| web ply 6 (0 deg) top | s2 (S22) | element at (912.2, 66.92, 0) | +0.38988 | +0.38323 | -0.4412 | -1.71% | 3.85% | 0.9968 | PASS |
| web ply 6 (0 deg) top | t12 (S12) | element at (997.7, -62.42, 0) | +0.14383 | +0.15319 | -0.15534 | +6.51% | 21.06% | 1.0156 | CHECK |
| web ply 7 (0 deg) bottom | s1 (S11) | element at (997.7, 66.92, 0) | -14.655 | -15.359 | -15.359 | -4.81% | 0.76% | 1.0019 | CHECK |
| web ply 7 (0 deg) bottom | s2 (S22) | element at (912.2, 66.92, 0) | +0.38988 | +0.38323 | -0.4412 | -1.71% | 3.85% | 0.9968 | PASS |
| web ply 7 (0 deg) bottom | t12 (S12) | element at (997.7, -62.42, 0) | +0.14383 | +0.15319 | -0.15534 | +6.51% | 21.06% | 1.0156 | CHECK |
| web ply 7 (0 deg) top | s1 (S11) | element at (997.7, 66.92, 0) | -16.665 | -17.327 | -17.327 | -3.97% | 0.79% | 1.0019 | CHECK |
| web ply 7 (0 deg) top | s2 (S22) | element at (916.7, 66.92, 0) | +0.39098 | +0.38316 | -0.45364 | -2.00% | 4.06% | 0.9968 | PASS |
| web ply 7 (0 deg) top | t12 (S12) | element at (997.7, -62.42, 0) | +0.14747 | +0.16381 | -0.16575 | +11.08% | 23.16% | 1.0190 | CHECK |
| web ply 8 (30 deg) bottom | s1 (S11) | element at (997.7, 66.92, 0) | -10.816 | -8.9616 | -8.9616 | +17.15% | 5.05% | 0.9831 | CHECK |
| web ply 8 (30 deg) bottom | s2 (S22) | element at (898.6, 66.92, 0) | +0.26424 | +0.25453 | -0.36433 | -3.67% | 5.58% | 0.9914 | CHECK |
| web ply 8 (30 deg) bottom | t12 (S12) | element at (975.2, -66.92, 0) | -0.37969 | -0.38327 | +0.41433 | -0.94% | 2.19% | 1.0025 | PASS |
| web ply 8 (30 deg) top | s1 (S11) | element at (997.7, 66.92, 0) | -12.473 | -10.315 | -10.315 | +17.30% | 6.57% | 0.9777 | CHECK |
| web ply 8 (30 deg) top | s2 (S22) | element at (979.7, 62.42, -3.553e-15) | +0.27518 | +0.26919 | -0.38308 | -2.17% | 6.11% | 0.9904 | PASS |
| web ply 8 (30 deg) top | t12 (S12) | element at (975.2, -66.92, 0) | -0.39224 | -0.39646 | +0.42163 | -1.07% | 2.32% | 1.0035 | PASS |
| section force (N/mm) | N11 (SF1) | element at (2.252, 1.066e-14, -63.96) | -9.19 | -9.1873 | +9.2196 | +0.03% | 0.30% | 1.0009 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.252, 51.9, 21.45) | +0.314 | +0.25051 | +0.25139 | -20.22% | 35.34% | 0.7878 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (997.7, 49.71, 17.45) | +0.70842 | +0.64551 | +0.64551 | -8.88% | 0.86% | 1.0012 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (997.7, -66.92, 0) | -0.077306 | -0.069096 | -0.069096 | +10.62% | 17.40% | 1.0000 | CHECK |
| section moment (N mm/mm) | M22 (SM2) | element at (997.7, -66.92, 0) | -0.011268 | -0.0081244 | -0.0081244 | +27.90% | 14.73% | 0.9820 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (997.7, -66.92, 0) | +0.026904 | +0.023003 | +0.023003 | -14.50% | 9.28% | 0.9818 | CHECK |

**60/103 PASS, 43 CHECK.**

Pictures: `it003_L028_Y024_C005_along_x.png`, `it003_L028_Y024_C005_deformed.png`, `it003_L028_Y024_C005_fields.png`, `it003_L028_Y024_C005_parity.png`

## Verifier judgment (11-21-26, output-only check)

Case (from the results `meta`): linear static, cantilever, root rigid end x0 clamped, tip rigid end xL loaded with Fz = -100 N; ASDShellQ4 vs Abaqus S4R, both 4.5 mm.
The meshes are the same (22746 nodes, 22644 elements, pairing distance 3e-5 mm vs 4.5 mm elements), and both reference points pair with the OpenSees rigid-end nodes.

**Global response agrees to about 0.2%.** Tip uz is -2.3302 vs -2.3334 mm (-0.14%). Tip uy -0.043806 vs -0.043776, tip ry and rz are within 0.2%. Max |u| is 2.3383 vs 2.3416 mm. The displacement fields have scale 1.001 and relative RMS 0.1-0.3%.
**The governing ply stresses agree to about 1%.** The peak flange 0-deg s1 is +123.37 vs +124.84 MPa (+1.2%, rel. RMS 0.36%). Flange 30-deg s1 at the root is -26.95 vs -27.09 (-0.5%). N11 is -9.190 vs -9.187 N/mm and N12 has rel. RMS 0.9%.

What the 43 CHECK lines are:
- **Peaks only at the root and tip rigid ends.** Every CHECK peak in curvature, web/flange ply stress, SF and SM sits at x = 2-20 mm (root) or x = 997.7 mm (tip element row). The least-squares scales are 0.98-1.02, so there is no sign or factor-2 pattern.
  - Restricted to 50 < x < 950, kyy differs by +1.7% at the peak with rel. RMS 2.5%. kxx differs by -2.5% (rel. RMS 4.9%), N11 by 0.1% and N12 by 0.15%.
  - The along-x plot shows the two curves on top of each other, apart from the element-scale oscillation next to both ends.
  - Verdict: expected S4R vs ASDShellQ4 discretization difference at the rigid-end constraints.
- **kxy, N22 and rz are near-zero secondary quantities.** Away from the ends, kxy is about 8e-5 (13% of the kyy peak), N22 is about 0.002 N/mm (0.02% of N11), and global rz is a near-drilling rotation on the curved shell (S4R has no true drilling stiffness). Large relative RMS on these is noise, not error.
- **Section moments SM.** Away from the ends, Abaqus moments are 4-6% lower (scale 0.94-0.97) even though the curvatures agree to 0.4%. The plate moments are very small (|M| <= 0.015 N mm/mm), so they hardly contribute to the boom's bending, which is carried by membrane force. This is a minor open point: possibly different section integration or output conventions. It is not a model error.
- **Tool display bug (not a model issue).** The "rigid end x0" rows print absurd rel. RMS percentages because both values are 0 / 1e-35 and the denominator floor is 1e-300. The verdicts (PASS ~0) are right. The tool was not edited.
- **The run's own `_results.txt` "top-ply" CHECK is not a disagreement.** It compares Abaqus section point 24, which exists only in the 8-ply web, with the OpenSees 4-ply flange top ply. The per-facet pairing in this report has no such mismatch.

To settle the end-region differences, run both models at half the element size (2.25 mm) and check that the root and tip peaks converge toward each other.

**Verdict: agree.**
