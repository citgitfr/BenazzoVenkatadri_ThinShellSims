# it001_L038_Y001_T014: OpenSeesPy vs Abaqus results

- OpenSees results: `results\it001_L038_Y001_T014.npz`
- Abaqus results: `it001_L038_Y001_T014_S4R_5mm_odb.npz` (ODB `it001_L038_Y001_T014_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 3417 OpenSees shell nodes, 3417 Abaqus nodes; 3200 OpenSees facets, 3200 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 1.26e-06 mm, element centroids 1.04e-06 mm (element size 5 mm): **same mesh**
- stress note: 2 Abaqus section points for 3 plies: not compared ply by ply

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (995, -18.2, 28.29) | +0.51992 | +0.52822 | +0.52822 | +1.60% | 1.60% | 1.0160 | PASS |
| displacement | uy | node at (195, -18.2, 28.29) | +0.039593 | +0.039555 | +0.039555 | -0.10% | 0.80% | 1.0020 | PASS |
| displacement | uz | node at (1000, 19.95, 18.56) | -20.198 | -20.518 | -20.518 | -1.58% | 1.58% | 1.0158 | PASS |
| rotation | rx | node at (5, 18.2, 28.29) | -0.0019951 | -0.0036271 | +0.0036271 | -81.80% | 7.78% | 1.0014 | CHECK |
| rotation | ry | node at (995, 0, 0) | +0.030456 | +0.030927 | +0.030927 | +1.55% | 1.59% | 1.0158 | PASS |
| rotation | rz | node at (5, 19.68, 23.54) | -0.0019676 | -0.0022823 | +0.0027535 | -15.99% | 60.34% | 1.1484 | CHECK |
| displacement | |u| | node at (1000, 18.2, 28.29) | +20.205 | +20.525 | +20.525 | +1.58% | 1.58% | 1.0158 | PASS |
| rigid end x0 | ux | reference point (2.9e-07 from the OpenSees node) | +0 | -6.0672e-35 | -6.0672e-35 |  | 6067170024834639020916656557901890537367913259094973632694334340791707210333629785031909241907516313181386646565231161709957990122720377923694334312811253665688528303457513862245979306042683233750985695142661447446085375899123668165941824701854675444172002244578770944.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (2.9e-07 from the OpenSees node) | +0 | -7.6403e-38 | -7.6403e-38 |  | 7640295132883113822778321246706421292553269417193045021823862878803914556060601333163032244541650759815761473778891878323934029271288686040843702240754624820121899116132195689414797171703667128443568848871426250353716198680989438726780222044394895675992673573928960.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (2.9e-07 from the OpenSees node) | +0 | -4.7351e-36 | -4.7351e-36 |  | 473509737275315944579012035987703097013906874874335711632136282122124998219145349882519530840710201597931371313636564607771741216908165563132094960007515448784403904550757328107533065784940025009965698411889655494789036298384888628228856150219344141152646036734345216.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (2.9e-07 from the OpenSees node) | +0 | +6.172e-36 | +6.172e-36 |  | 617200325705120389200643350250524650136213639140897699372721159130650884419582086157815857461877273697315465088759342255046234378124129220851090220378032475776337601419654759010263527807967434738135118282936008755240222841229779623864777302645841101694733405709664256.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (2.9e-07 from the OpenSees node) | +0 | +4.0908e-33 | +4.0908e-33 |  | 409076625860963945417070191205128029895899184073610446353823966240851330595810490033723176794502724747872178565833373974334390591377908036562489876279739744787267949228396918912269525376698784652370227888432890990122093389436705380538321517010909637429910591557970427904.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (2.9e-07 from the OpenSees node) | +0 | +1.1491e-33 | +1.1491e-33 |  | 114905821755626353415704983493341037169764458403722117919570779459690596012699921229556252921941740177571507114004625329841245329490699478324546031248983342023236844607968352573946920908731521491981511011127978003992171347956336565203262778366214817068539373955703635968.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (2.9e-07 from the OpenSees node) | +4.6858e-07 | +7.7448e-07 | +7.7448e-07 |  | 65.28% | 1.6528 | PASS (~0) |
| rigid end xL | uy | reference point (2.9e-07 from the OpenSees node) | +1.126e-09 | +1.6975e-13 | +1.6975e-13 |  | 99.98% | 0.0002 | PASS (~0) |
| rigid end xL | uz | reference point (2.9e-07 from the OpenSees node) | -20.198 | -20.518 | -20.518 | -1.58% | 1.58% | 1.0158 | PASS |
| rigid end xL | rx | reference point (2.9e-07 from the OpenSees node) | -4.6727e-11 | -7.2972e-15 | -7.2972e-15 |  | 99.98% | 0.0002 | PASS (~0) |
| rigid end xL | ry | reference point (2.9e-07 from the OpenSees node) | +0.029959 | +0.030437 | +0.030437 | +1.59% | 1.59% | 1.0159 | PASS |
| membrane strain | exx (SE1) | element at (2.5, 18.94, 25.92) | +0.00089592 | +0.00091149 | +0.00091149 | +1.74% | 1.60% | 1.0160 | PASS |
| membrane strain | eyy (SE2) | element at (7.5, 18.94, 25.92) | -0.00033313 | -0.00035538 | -0.00035538 | -6.68% | 2.40% | 1.0173 | CHECK |
| membrane strain | gxy (SE3) | element at (7.5, 17.9, 11.43) | -0.00023475 | -0.00023228 | +0.00023228 | +1.05% | 0.83% | 1.0038 | PASS |
| curvature | kxx (SK1) | element at (2.5, 2.472, 0.3104) | +0.00041906 | -1.4304e-06 | +0.00042414 | -100.34% | 174.99% | -0.3550 | CHECK |
| curvature | kyy (SK2) | element at (7.5, 18.94, 25.92) | +0.00037282 | -2.3377e-06 | +0.00051366 | -100.63% | 160.09% | -0.3083 | CHECK |
| curvature | kxy (SK3) | element at (12.5, 18.94, 25.92) | -0.00038692 | -0.00049147 | -0.00068982 | -27.02% | 58.15% | 1.2853 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (2.5, 18.94, 25.92) | +11.979 | +12.176 | +12.176 | +1.64% | 1.60% | 1.0160 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.5, 18.94, 25.92) | +0.090747 | +0.059921 | +0.083493 | -33.97% | 22.52% | 0.9171 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (7.5, 17.9, 11.43) | -0.12817 | -0.12683 | +0.12683 | +1.05% | 0.83% | 1.0038 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (2.5, 2.472, 0.3104) | +0.0051615 | +0.0054343 | +0.0063871 | +5.28% | 18.51% | 1.0504 | CHECK |
| section moment (N mm/mm) | M22 (SM2) | element at (7.5, 18.94, 25.92) | +0.00023238 | +0.00023819 | +0.00026875 | +2.50% | 23.67% | 1.0488 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (12.5, 18.94, 25.92) | -0.00019409 | -0.00024654 | -0.00034604 |  | 58.15% | 1.2853 | PASS (~0) |

**21/30 PASS, 9 CHECK.**

Pictures: `it001_L038_Y001_T014_along_x.png`, `it001_L038_Y001_T014_deformed.png`, `it001_L038_Y001_T014_fields.png`, `it001_L038_Y001_T014_parity.png`

## Reviewer judgment (OpenSeesAbaqusResultsComparator, 2026-11-06)

**Verdict: AGREE.** Linear static cantilever (x0 clamped, -5 N z load on the xL rigid end), [0/0/0] L038 thin-ply laminate (h = 0.105 mm), same 5 mm mesh (200 x 16 quads; node pairing 1.3e-6 mm, element pairing 1.0e-6 mm, Abaqus axes [0, 1, 2]); both rigid-end reference points found 2.9e-7 mm from the OpenSees nodes. Abaqus: S4R, Abaqus/Standard 2026, step Load, 2 frames (final frame used).

### Key values

| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| tip RP uz [mm] (= max abs(u)) | -20.198 | -20.518 | -1.58% | PASS |
| tip RP ry [rad] | 0.029959 | 0.030437 | +1.59% | PASS |
| max abs(u) over shell [mm] | 20.205 | 20.525 | +1.58% | PASS |
| peak kxx [1/mm] (x = 2.5, bottom of arc), Abaqus SK1/SK2 swapped (see below) | 4.19e-4 | 4.41e-4 | +5.3% (interior rel. RMS 1.6%) | expected (clamp) |
| peak kyy [1/mm] (x = 7.5, arc edge) | 3.73e-4 | 4.24e-4 | +13.8% (interior rel. RMS 3.1%) | expected (clamp) |
| peak kxy [1/mm] (x = 12.5, arc edge) | -3.87e-4 | -4.91e-4 | -27% (interior rel. RMS 4.0%) | expected (clamp) |
| peak M11 [N mm/mm] (x = 2.5) | 5.16e-3 | 5.43e-3 | +5.3% (interior rel. RMS 1.6%) | expected (clamp) |
| peak N11 [N/mm] (x = 2.5) | 11.98 | 12.18 | +1.6% | PASS |
| ply 1 bottom s1 [MPa] (x = 2.5, arc edge) | 115.62 | 117.05 | +1.2% | PASS |
| ply 1 bottom s2 [MPa] (x = 2.5, bottom) | -0.852 | -0.835 | +2.0% | PASS |
| ply 1 bottom t12 [MPa] (x = 7.5) | -1.191 | -1.180 | +0.9% | PASS |
| ply 3 top s1 [MPa] (x = 7.5, arc edge) | 114.27 | 115.28 | +0.9% | PASS |
| ply 3 top s2 [MPa] (x = 2.5, arc edge) | 0.902 | 0.668 (Abaqus peak 0.780) | -26% (interior rel. RMS 3.3%) | expected (clamp, s2 is ~0.7% of s1) |
| ply 3 top t12 [MPa] (x = 7.5) | -1.250 | -1.235 | +1.2% | PASS |
| load factor / load path | linear run, 1 step | 1 frame | n/a | n/a |

Ply stresses were computed by the reviewer (the tool skips them because Abaqus wrote only section points 1 = SNEG layer 1 and 9 = SPOS layer 3): OpenSees ply 1 bottom vs SP 1 and ply 3 top vs SP 9, with least-squares scales 1.004-1.016 (s2 0.92-0.93 because of the clamp elements; 1.005 in the interior).

### CHECK lines

- **kxx (SK1) scale -0.36, kyy (SK2) scale -0.31: not a model error; component labels in the Abaqus extract.** The `F_SK` column labelled SK1 holds the circumferential curvature and the one labelled SK2 the axial one. Proof from the Abaqus file alone: with D of the [0]3 laminate, Abaqus SM (as labelled) = D x [SK2, SK1, SK3] to rel. RMS 0.0 for all three components, and Abaqus S at SPOS = Q (SE + h/2 [SK2, SK1, SK3]) to 0.0, whereas the labelled order gives 166% / 105% and 31% (s2) mismatch. With the columns swapped, the curvatures agree with OpenSees: scale 1.050 / 1.043 / 1.285 overall, interior (100 < x < 900) rel. RMS 1.6% / 3.1% / 4.0%. The labels in the extract are copied from the ODB's `componentLabels` and also look odd for SM (`SM2, SM1, SM3`) and SE/SF (`SE1, SE2, SE6, SE3, ...`), so the label-to-column mapping in the extract (odb_extract.py or the ODB) needs a check; the tool's curvature rows, `_fields.png` curvature panels, `_parity.png` curvature panel and `_along_x.png` kxx panel all use the mislabelled column and should be ignored.
- **kxy (SK3) -27%, scale 1.29; M12 (SM3) scale 1.29:** peaks at x = 12.5 next to the clamp; interior rel. RMS 4%. Discretization at the support (S4R vs ASDShellQ4); expected.
- **rx -82% at peak, rz -16% at peak (rel. RMS 60%):** both peak at x = 5, beside the clamp; rel. RMS is 1.3% (rx) and 4% (rz) for 100 < x < 900 and grows only in the first/last ~100 mm (clamp and rigid-end coupling). These rotations are ~1/15 of the tip ry. Expected boundary-layer / constraint-modelling difference.
- **eyy (SE2) -6.7% at x = 7.5, rel. RMS 2.4%; N22 (SF2) -34% at x = 2.5:** both at the clamp, N22 is <1% of N11. Expected.
- **M11 (SM1) +5.3% at x = 2.5, rel. RMS 18.5% (interior 1.6%); M22 (SM2) rel. RMS 23.7% (interior 3.4%):** clamp elements. Expected.
- Tool output issue: the `rigid end x0` rows print astronomically large rel. RMS percentages (0/0 at a clamped point); the verdicts (PASS ~0) are right. Not edited.
- Results.txt CHECK on top-ply s2 (-13.6%): same clamp-edge s2 discussed above.

### Pictures
- `it001_L038_Y001_T014_deformed.png`: deformed shapes (x4.9) lie on top of each other.
- `it001_L038_Y001_T014_fields.png`: abs(u) maps identical, difference grows linearly to +0.3 mm at the tip (the 1.6% stiffness gap); kxx panel uses the mislabelled Abaqus column (ignore).
- `it001_L038_Y001_T014_parity.png`: displacements on the line (Abaqus slightly larger); curvature panel uses the mislabelled column (ignore).
- `it001_L038_Y001_T014_along_x.png`: uz along the bottom line agrees within 1.6%; kxx panel uses the mislabelled column (ignore).

### Open points
- Abaqus is ~1.6% more flexible everywhere in a uniform way (all displacement scales 1.016); within the 3% tolerance and typical of S4R vs ASDShellQ4 / transverse-shear differences.
- Have the SK (and SM/SE/SF) component label order in `<job>_odb.npz` checked against the ODB (Abaqus/CAE query of `fieldOutputs['SK'].componentLabels` and one element's values), then rerun compare_results.py; with the right order the curvature rows should pass in the interior.
- A run of both models at 2.5 mm would settle the clamp-region differences (kxy, rx, rz, s2).
