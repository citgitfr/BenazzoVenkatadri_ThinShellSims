# it001_L030_Y001_T008: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-06-26 (Orchestrator)\abaqus_pipeline_test\iterations\it001\results\it001_L030_Y001_T008.npz`
- Abaqus results: `Code for Project\11-06-26 (Orchestrator)\abaqus_pipeline_test\iterations\it001\it001_L030_Y001_T008_S4R_2p2mm_odb.npz` (ODB `it001_L030_Y001_T008_S4R_2p2mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 2052 OpenSees shell nodes, 2052 Abaqus nodes; 1816 OpenSees facets, 1816 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 1.52e-05 mm, element centroids 1.2e-05 mm (element size 2.2 mm): **same mesh**
- stress note: 2 Abaqus section points for 3 plies: not compared ply by ply

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (497.8, 5.56, 5.56) | +0.048492 | +0.052068 | +0.052068 | +7.38% | 7.37% | 1.0737 | CHECK |
| displacement | uy | node at (28.63, 5.56, 5.56) | -0.00098279 | -0.00095106 | +0.00095503 |  | 11.13% | 0.9340 | PASS (~0) |
| displacement | uz | node at (500, -5.56, 5.56) | -4.6423 | -4.9837 | -4.9837 | -7.35% | 7.35% | 1.0735 | CHECK |
| rotation | rx | node at (28.63, 5.56, 5.56) | +0.00022785 | +0.00019056 | -0.00026647 | -16.37% | 16.96% | 0.9545 | CHECK |
| rotation | ry | node at (497.8, 0, 0) | +0.013946 | +0.014969 | +0.014969 | +7.34% | 7.38% | 1.0738 | CHECK |
| rotation | rz | node at (4.405, 5.56, 5.56) | -9.5225e-05 | -0.00015798 | +0.00015798 | -65.90% | 50.03% | 0.8087 | CHECK |
| displacement | |u| | node at (500, -5.56, 5.56) | +4.6426 | +4.984 | +4.984 | +7.35% | 7.35% | 1.0735 | CHECK |
| rigid end x0 | ux | reference point (9.7e-09 from the OpenSees node) | +0 | -5.7143e-36 | -5.7143e-36 |  | 571431415701734021256015925502780027940607900974288261924132911821408019917753497856525594148622088004221102002118630647546852523489926682377971004256987365449867983885801090064967848840696196702959826194388547918374537073522902739032558637452979888214301395929530368.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (9.7e-09 from the OpenSees node) | +0 | +4.7835e-39 | +4.7835e-39 |  | 478350606898233984512158193517348127446368059738394697585062341773858229297066637776724629441282103714468117961361535287901929664085991075138876379865373041139122774859462121461877636079587835661148797748612939157616208782226382733918999724814091500889932776341504.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (9.7e-09 from the OpenSees node) | +0 | -8.0205e-38 | -8.0205e-38 |  | 8020470208851365055256338547629877864835985491947017324423154610371247138473831789493478083606272747032607438586967687666181991257638901327773423237686020180859043482782576215581751732419260273287615967787349540567638653229539499083086148712022839986993620165066752.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (9.7e-09 from the OpenSees node) | +0 | +9.4672e-38 | +9.4672e-38 |  | 9467229597955807930490344832691069364176817841086968675261116386361330934687898945774116208853841956531440179954071338899743806994500145956193603961413078329443137557321784702946881228976120075795457977076094193033968184028886906181086525133600399219824794535985152.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (9.7e-09 from the OpenSees node) | +0 | +3.6091e-35 | +3.6091e-35 |  | 3609146191460148582238472866764771885034874453571559207904136715174890788173732180757361419132740592319079869093170589728178610528725249713294157500547618175648553085165648585299724323664383850386539584287428728919606088808242607756528850936758169568608318350845542400.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (9.7e-09 from the OpenSees node) | +0 | +3.0568e-35 | +3.0568e-35 |  | 3056808487480122569180787977473216111383411501443512024067880181998464651853096855933433704438531475305853726896709146225849942931697202340574866316833660525092165729937758034573229671542323074545534879769547429514928792812872441734777355545722016216407739190313222144.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (9.7e-09 from the OpenSees node) | +7.3722e-08 | +1.2152e-07 | +1.2152e-07 |  | 64.84% | 1.6484 | PASS (~0) |
| rigid end xL | uy | reference point (9.7e-09 from the OpenSees node) | -2.811e-09 | -1.567e-14 | -1.567e-14 |  | 100.00% | 0.0000 | PASS (~0) |
| rigid end xL | uz | reference point (9.7e-09 from the OpenSees node) | -4.6423 | -4.9837 | -4.9837 | -7.35% | 7.35% | 1.0735 | CHECK |
| rigid end xL | rx | reference point (9.7e-09 from the OpenSees node) | +7.5417e-10 | +4.404e-15 | +4.404e-15 |  | 100.00% | 0.0000 | PASS (~0) |
| rigid end xL | ry | reference point (9.7e-09 from the OpenSees node) | +0.013878 | +0.0149 | +0.0149 | +7.37% | 7.37% | 1.0737 | CHECK |
| membrane strain | exx (SE1) | element at (1.101, -5.348, 4.496) | +0.00013462 | +0.00014483 | +0.00014483 | +7.59% | 7.37% | 1.0737 | CHECK |
| membrane strain | eyy (SE2) | element at (3.304, -5.348, 4.496) | -4.6284e-05 | -5.1476e-05 | -5.1476e-05 | -11.22% | 7.80% | 1.0752 | CHECK |
| membrane strain | gxy (SE3) | element at (3.304, -4.534, 2.53) | +3.2493e-05 | +3.3638e-05 | +3.3638e-05 | +3.53% | 3.76% | 1.0171 | CHECK |
| curvature | kxx (SK1) | element at (1.101, -1.064, 0.2116) | +0.00011999 | -5.3191e-06 | +5.6738e-05 | -104.43% | 148.83% | -0.4360 | CHECK |
| curvature | kyy (SK2) | element at (3.304, -5.348, 4.496) | +5.4517e-05 | +8.9019e-06 | +0.00013011 | -83.67% | 261.25% | -1.3073 | CHECK |
| curvature | kxy (SK3) | element at (5.507, 5.348, 4.496) | -6.6886e-05 | -7.1787e-05 | +7.1787e-05 | -7.33% | 45.07% | 1.0154 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (1.101, -5.348, 4.496) | +2.4508 | +2.634 | +2.634 | +7.48% | 7.37% | 1.0737 | CHECK |
| section force (N/mm) | N22 (SF2) | element at (1.101, -1.064, 0.2116) | -0.019069 | -0.019494 | -0.019494 | -2.23% | 31.44% | 0.8795 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (3.304, -4.534, 2.53) | +0.013749 | +0.014234 | +0.014234 | +3.53% | 3.76% | 1.0171 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (1.101, -1.064, 0.2116) | +0.0020112 | +0.0021816 | +0.0021816 | +8.47% | 8.40% | 1.0750 | CHECK |
| section moment (N mm/mm) | M22 (SM2) | element at (3.304, -5.348, 4.496) | +5.2507e-05 | +3.8223e-05 | +6.5727e-05 | -27.20% | 24.19% | 0.9167 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (5.507, 5.348, 4.496) | -2.6003e-05 | -2.7909e-05 | +2.7909e-05 |  | 45.07% | 1.0154 | PASS (~0) |

**11/30 PASS, 19 CHECK.**

Pictures: `it001_L030_Y001_T008_along_x.png`, `it001_L030_Y001_T008_deformed.png`, `it001_L030_Y001_T008_fields.png`, `it001_L030_Y001_T008_parity.png`
