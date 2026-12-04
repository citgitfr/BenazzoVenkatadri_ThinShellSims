# it003_L021_Y001_T015: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-06-26 (Orchestrator)\ts_1m_buck5N_opp2cm_hub40\iterations\it003\results\it003_L021_Y001_T015.npz`
- Abaqus results: `Code for Project\11-06-26 (Orchestrator)\ts_1m_buck5N_opp2cm_hub40\iterations\it003\it003_L021_Y001_T015_S4R_5mm_odb.npz` (ODB `it003_L021_Y001_T015_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 3417 OpenSees shell nodes, 3417 Abaqus nodes; 3200 OpenSees facets, 3200 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 9.35e-07 mm, element centroids 8.83e-07 mm (element size 5 mm): **same mesh**
- stress note: 2 Abaqus section points for 3 plies: not compared ply by ply

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (990, -27.32, 24.39) | +0.37632 | +0.38296 | +0.38297 | +1.77% | 1.77% | 1.0177 | PASS |
| displacement | uy | node at (195, -27.32, 24.39) | +0.074629 | +0.074597 | +0.074597 | -0.04% | 0.54% | 1.0019 | PASS |
| displacement | uz | node at (1000, 27.32, 24.39) | -16.447 | -16.734 | -16.734 | -1.74% | 1.74% | 1.0174 | PASS |
| rotation | rx | node at (185, 27.32, 24.39) | +0.0036038 | +0.0035735 | -0.0035805 | -0.84% | 3.01% | 1.0001 | PASS |
| rotation | ry | node at (995, 0, 0) | +0.024931 | +0.02535 | +0.02535 | +1.68% | 1.75% | 1.0174 | PASS |
| rotation | rz | node at (5, 26.31, 19.49) | -0.001682 | -0.0020658 | +0.0022173 | -22.82% | 27.76% | 1.0193 | CHECK |
| displacement | |u| | node at (1000, 27.32, 24.39) | +16.452 | +16.739 | +16.739 | +1.74% | 1.74% | 1.0174 | PASS |
| rigid end x0 | ux | reference point (2.2e-07 from the OpenSees node) | +0 | -7.5755e-35 | -7.5755e-35 |  | 7575539924608946050883108231375024554583106370666016241211392490901103474281823833516049644330182999218038618392147868351377532287193795301248164446082040674958636163671088202918577334837027911347735660849000320771236228645957180891374391827352597569035849225235070976.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (2.2e-07 from the OpenSees node) | +0 | +7.533e-38 | +7.533e-38 |  | 7532966880903547351885252712235786342045529079746806899376610468693194369145996866078648235269440259478735934093397905860842706898746591615418837891750085912690201891332855683970467803103614325481881383499233498610257593994470034644357169399938859698209285182849024.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (2.2e-07 from the OpenSees node) | +0 | -4.6664e-36 | -4.6664e-36 |  | 466644495838895864603163219568959637489158467764565299514794398358750506981961354442261456920244508245150392585770740029457881308388765073390059066814796777154112203066409913314847331808281389762625977872520085856674035306894073613665147850831641504045900175192883200.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (2.2e-07 from the OpenSees node) | +0 | +7.9636e-36 | +7.9636e-36 |  | 796361908173819951734899495479718655500525546283732026637593430149334702186697436863577739400232958028799868353408771162858959306605829660179787162267648986704422806745440757959670583882091365448925770074085259570053903067533949039317278386892892197452878695549108224.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (2.2e-07 from the OpenSees node) | +0 | +4.0042e-33 | +4.0042e-33 |  | 400416648775860736363766398184727085040097477765385808406693752666982456400615789290056133352432150298319524764431585748710715008605982929536575856071696337788369418792221669778228361212700655538589767437637804174657729237772330392159199999801252083890527109115923136512.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (2.2e-07 from the OpenSees node) | +0 | +2.0316e-33 | +2.0316e-33 |  | 203159825398952045159033230596737884142303403187392810595459748906290353349801780824520262088697001967881768853005683004495239251442639586680095404597619331151133952684721566789094383836735204713173290654320672573930869401941745398562042981420173013141474770301231300608.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (2.2e-07 from the OpenSees node) | +3.058e-07 | +4.343e-07 | +4.343e-07 |  | 42.02% | 1.4202 | PASS (~0) |
| rigid end xL | uy | reference point (2.2e-07 from the OpenSees node) | +9.5867e-10 | +4.863e-14 | +4.863e-14 |  | 99.99% | 0.0001 | PASS (~0) |
| rigid end xL | uz | reference point (2.2e-07 from the OpenSees node) | -16.447 | -16.734 | -16.734 | -1.74% | 1.74% | 1.0174 | PASS |
| rigid end xL | rx | reference point (2.2e-07 from the OpenSees node) | -5.9746e-11 | -2.8462e-15 | -2.8462e-15 |  | 100.00% | 0.0000 | PASS (~0) |
| rigid end xL | ry | reference point (2.2e-07 from the OpenSees node) | +0.024144 | +0.02457 | +0.02457 | +1.76% | 1.76% | 1.0176 | PASS |
| membrane strain | exx (SE1) | element at (2.5, 26.82, 21.94) | +0.00063676 | +0.00064894 | +0.00064894 | +1.91% | 1.77% | 1.0177 | PASS |
| membrane strain | eyy (SE2) | element at (7.5, 26.82, 21.94) | -0.00020529 | -0.00022033 | -0.00022033 | -7.33% | 2.47% | 1.0189 | CHECK |
| membrane strain | gxy (SE3) | element at (7.5, 20.02, 8.812) | -0.00030281 | -0.00030124 | +0.0003027 | +0.52% | 1.01% | 1.0048 | PASS |
| curvature | kxx (SK1) | element at (2.5, 2.491, 0.2275) | +0.00037412 | -6.6112e-07 | +0.00039467 | -100.18% | 316.68% | -0.8177 | CHECK |
| curvature | kyy (SK2) | element at (7.5, 26.82, 21.94) | +0.00031055 | -2.2987e-05 | +0.00038484 | -107.40% | 117.69% | -0.1179 | CHECK |
| curvature | kxy (SK3) | element at (12.5, 26.82, 21.94) | -0.00032841 | -0.00045321 | -0.00053131 | -38.00% | 29.96% | 1.0893 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (2.5, 26.82, 21.94) | +14.866 | +15.143 | +15.143 | +1.86% | 1.77% | 1.0177 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.5, 26.82, 21.94) | +0.073306 | +0.0515 | +0.070956 | -29.75% | 18.63% | 0.9462 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (7.5, 20.02, 8.812) | -0.14817 | -0.1474 | +0.14811 | +0.52% | 1.01% | 1.0048 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (2.5, 2.491, 0.2275) | +0.0080358 | +0.0082673 | +0.0082673 | +2.88% | 12.73% | 1.0230 | CHECK |
| section moment (N mm/mm) | M22 (SM2) | element at (7.5, 26.82, 21.94) | +0.00022129 | +0.00026283 | +0.00026283 |  | 10.53% | 1.0153 | PASS (~0) |
| section moment (N mm/mm) | M12 (SM3) | element at (12.5, 26.82, 21.94) | -0.00014763 | -0.00020374 | -0.00023885 |  | 29.96% | 1.0893 | PASS (~0) |

**23/30 PASS, 7 CHECK.**

Pictures: `it003_L021_Y001_T015_along_x.png`, `it003_L021_Y001_T015_deformed.png`, `it003_L021_Y001_T015_fields.png`, `it003_L021_Y001_T015_parity.png`

---

## Comparator judgment (OpenSeesAbaqusResultsComparator, 2026-11-07)

**Verdict: AGREE.** Linear analysis, 5 N tip load on the xL rigid end, same mesh (node pairing 9.4e-7 mm, element size 5 mm), Abaqus S4R vs OpenSees ASDShellQ4, laminate [0/0/0] 0.105 mm (L021 M40JB/TP80EP).

**Tip stiffness**: k = 5 N / |uz(xL)|: OpenSees 5/16.447 = 0.3040 N/mm, Abaqus 5/16.734 = 0.2988 N/mm, **ratio OpenSees/Abaqus = 1.0174** (OpenSees 1.7% stiffer). ry(xL) +1.76%, max |u| +1.74%, ux +1.77%: one uniform scale, consistent with ASDShellQ4 vs S4R plus layer-integration differences. Within 3%.

### The 7 CHECK lines

1. **kxx (SK1) scale -0.82, kyy (SK2) scale -0.12: not a model difference; the Abaqus SK columns are mislabeled in the extract.** The extract labels SK as [SK1, SK2, SK3] while SM is labeled [SM2, SM1, SM3] (both straight from `fieldOutput.componentLabels`). Checked inside the Abaqus data alone: curvatures from the section-point strains, (E at SPOS of layer 3 - E at SNEG of layer 1)/t, give k11 = SK column 1 and k22 = SK column 0 exactly (scale 1.0000, residual 0), and D*k (with this laminate's D11 = 21.48 N mm) gives SM1 exactly. So the SK data are stored in [k22, k11, k12] order under labels [SK1, SK2, SK3]; `compare_results.py` trusts the labels. With the columns put in k11, k22, k12 order (picture `it003_L021_Y001_T015_curvatures_reordered.png`):
   - all elements: kxx +2.86% at the peak (clamped end, x = 2.5), rel. RMS 12.6%, scale 1.023; kyy scale 1.015, RMS 9.9%; kxy scale 1.089, RMS 30% (peaks at the end rows next to the rigid ends).
   - 50 < x < 950 mm: kxx RMS 1.8% (scale 1.018), kyy RMS 3.0% (scale 1.006), kxy RMS 2.6% (scale 0.999): **PASS**.
   The remaining differences sit in the first/last element rows at the rigid ends: expected S4R vs ASDShellQ4 discretization.
   The `kxx` panels of `_fields.png` and the curvature panel of `_parity.png` show Abaqus k22 as kxx (the sinusoidal pattern along x is kyy) and should be ignored.
2. **kxy (SK3) -38% peak, RMS 30%**: concentrated at the corner elements next to the rigid ends (12.5, +/-26.8, 21.9); interior RMS 2.6%. Expected (discretization at the rigid end).
3. **eyy (SE2) -7.3% at the peak** (x = 7.5, edge row at the clamped end); RMS 1.8% over all elements, scale 1.018. Expected (local, rigid end).
4. **N22 (SF2) -30% at the peak, RMS 19%**: N22 is ~0.5% of N11 (0.073 vs 14.9 N/mm), so it is a near-zero quantity dominated by end-row effects. Expected.
5. **M11 (SM1) +2.9% at the peak, RMS 12.7%, scale 1.023**: same as the reordered kxx (D*k); end-row effect. Expected.
6. **rz -23% at the peak, RMS 28%**: rz peaks at only 1.7e-3 rad at the free edges near the clamped end (x = 5-10 mm); interior (50 < x < 950) RMS 7.7%, scale 1.019. Secondary rotation with local end effects (and drilling-rotation treatment differs between the elements). Expected.

Rigid-end rows marked PASS (~0) print absurd relative RMS values (~1e260 %) because the OpenSees value is exactly 0 and the Abaqus value is ~1e-35: a display issue of the tool (division by ~0), the verdicts are right.

Ply stresses: the ODB has only 2 section points for 3 plies (SNEG of ply 1, SPOS of ply 3), so the tool did not compare per ply. The Abaqus run's own text file reports top-ply top-surface s1 143.06 vs 141.39 MPa (+1.2%), t12 -1.44 vs -1.45 (+0.7%), s2 0.665 vs 0.729 (-8.8%, s2 is ~0.5% of s1; same end-row effect as N22).

### Pictures
- `it003_L021_Y001_T015_deformed.png`: deformed shapes (x6) overlap; Abaqus slightly lower at the tip (1.7%).
- `it003_L021_Y001_T015_fields.png`: |u| maps alike, difference grows linearly to 0.29 mm at the tip (uniform 1.7%); kxx panels invalid (Abaqus column is k22, see above).
- `it003_L021_Y001_T015_parity.png`: displacements on the line with slope 1.017; curvature panel invalid (mislabeled SK columns).
- `it003_L021_Y001_T015_along_x.png`: uz along x overlaps; kxx line invalid (Abaqus shows k22).
- `it003_L021_Y001_T015_curvatures_reordered.png` (added by the comparator, not by the tool): kxx, kyy, kxy with the SK columns in physical order; maps match, differences only in the end rows.

### Open items
- Tool issue (not fixed, not asked): `compare_results.py` relies on the SK component labels; for this Abaqus 2026 ODB they do not match the data order (SM labels do). A fix would derive the SK order from E/SM consistency or follow the SM label order; after any fix rerun `test_verification.py`.
- Per-ply stresses: request all section points (or the middle ply) in the field output to compare ply 2.
- End-row differences (kxy, N22, rz): a run of both models at 2.5 mm would confirm they are discretization.
