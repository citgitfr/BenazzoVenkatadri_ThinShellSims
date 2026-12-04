# it002_L006_Y001_T014: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-06-26 (Orchestrator)\ts_1m_buck5N_opp2cm_hub40\iterations\it002\results\it002_L006_Y001_T014.npz`
- Abaqus results: `Code for Project\11-06-26 (Orchestrator)\ts_1m_buck5N_opp2cm_hub40\iterations\it002\it002_L006_Y001_T014_S4R_5mm_odb.npz` (ODB `it002_L006_Y001_T014_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 3417 OpenSees shell nodes, 3417 Abaqus nodes; 3200 OpenSees facets, 3200 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 1.26e-06 mm, element centroids 1.04e-06 mm (element size 5 mm): **same mesh**
- stress note: 2 Abaqus section points for 3 plies: not compared ply by ply

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (990, 18.2, 28.29) | +0.41819 | +0.42487 | +0.42488 | +1.60% | 1.60% | 1.0160 | PASS |
| displacement | uy | node at (195, 18.2, 28.29) | -0.049879 | -0.049844 | +0.049844 | +0.07% | 0.65% | 1.0025 | PASS |
| displacement | uz | node at (1000, -19.95, 18.56) | -16.365 | -16.623 | -16.623 | -1.58% | 1.58% | 1.0158 | PASS |
| rotation | rx | node at (185, -19.68, 23.54) | -0.0021678 | -0.0021614 | +0.0032496 | +0.30% | 6.01% | 1.0006 | PASS |
| rotation | ry | node at (995, 0, 0) | +0.024757 | +0.025134 | +0.025134 | +1.52% | 1.59% | 1.0157 | PASS |
| rotation | rz | node at (5, -19.68, 23.54) | +0.0017556 | +0.0020318 | +0.0025795 | +15.74% | 47.76% | 1.0790 | CHECK |
| displacement | |u| | node at (1000, -18.2, 28.29) | +16.37 | +16.628 | +16.628 | +1.58% | 1.58% | 1.0158 | PASS |
| rigid end x0 | ux | reference point (2.9e-07 from the OpenSees node) | +0 | -6.0815e-35 | -6.0815e-35 |  | 6081488326629371872966147859798142542278819500618317062982362300862987384763515721995828139675824117356111176057831126765037227580657924767469576484668712191311193633867824236423188361527480376704649895865430913789025533797618359297390224348328436724565261564021571584.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (2.9e-07 from the OpenSees node) | +0 | -7.7083e-38 | -7.7083e-38 |  | 7708269879309968188136013822012660584501075721163042113333726713787538900215958297530169886701059248106818663106712231100649891588097766085592122476097101159375110000890187209393698531362547703681195234951898626630943771302541660933020140264232716670742062635679744.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (2.9e-07 from the OpenSees node) | +0 | -4.7315e-36 | -4.7315e-36 |  | 473148170882434584512808777392716548514010014889141096894399381485676917132793053273228240383760227327672787245569572004589574443533658270933297907692091526647986790010959272198137916704494019687825050335313933781468490141439246420698700254230701613728839894392897536.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (2.9e-07 from the OpenSees node) | +0 | +6.2511e-36 | +6.2511e-36 |  | 625113532121721517351615143338100044792760648821795612014108906069311440833674195002811628534286796069192968037630341860474708550425027489840537178920791310759642481589213487878377530013249420828012967481606226923158416460436179880316294245845124587163274948653350912.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (2.9e-07 from the OpenSees node) | +0 | +4.0886e-33 | +4.0886e-33 |  | 408861326723771146961572848479614499710137617883169537522618740429846073970868170922247190812156756438994312610480711357584570886718764047981398856410680857836336067998876677282411083949642772561538956932512270265591484135767120841594769380345857899781477777487347843072.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (2.9e-07 from the OpenSees node) | +0 | +1.1518e-33 | +1.1518e-33 |  | 115177076260628222005557702508148493765721524871589029142079328521396636196664696734707904245257683588371778883430538381991638071710323539788343359019457254317016842992116025825721534760645583543308106886350625310505106988597921746639900620408124410759537509304903925760.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (2.9e-07 from the OpenSees node) | +4.7317e-07 | +7.5311e-07 | +7.5311e-07 |  | 59.16% | 1.5916 | PASS (~0) |
| rigid end xL | uy | reference point (2.9e-07 from the OpenSees node) | -3.9251e-10 | +1.2985e-13 | +1.2985e-13 |  | 100.03% | -0.0003 | PASS (~0) |
| rigid end xL | uz | reference point (2.9e-07 from the OpenSees node) | -16.365 | -16.623 | -16.623 | -1.58% | 1.58% | 1.0158 | PASS |
| rigid end xL | rx | reference point (2.9e-07 from the OpenSees node) | +1.7333e-11 | -5.3025e-15 | -5.3025e-15 |  | 100.03% | -0.0003 | PASS (~0) |
| rigid end xL | ry | reference point (2.9e-07 from the OpenSees node) | +0.024097 | +0.024481 | +0.024481 | +1.60% | 1.60% | 1.0160 | PASS |
| membrane strain | exx (SE1) | element at (2.5, -18.94, 25.92) | +0.00072201 | +0.00073477 | +0.00073477 | +1.77% | 1.60% | 1.0160 | PASS |
| membrane strain | eyy (SE2) | element at (7.5, -18.94, 25.92) | -0.00027754 | -0.00029446 | -0.00029446 | -6.10% | 2.43% | 1.0173 | CHECK |
| membrane strain | gxy (SE3) | element at (7.5, -17.9, 11.43) | +0.00031418 | +0.00031067 | +0.00031067 | -1.12% | 0.83% | 1.0039 | PASS |
| curvature | kxx (SK1) | element at (2.5, -2.472, 0.3104) | +0.00039264 | -1.4601e-06 | +0.00038064 | -100.37% | 210.14% | -0.4400 | CHECK |
| curvature | kyy (SK2) | element at (7.5, -18.94, 25.92) | +0.00031565 | -2.5517e-05 | +0.00042231 | -108.08% | 136.32% | -0.1911 | CHECK |
| curvature | kxy (SK3) | element at (12.5, -18.94, 25.92) | +0.00035161 | +0.00044983 | -0.00061218 | +27.94% | 49.59% | 1.2005 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (2.5, -18.94, 25.92) | +12.006 | +12.204 | +12.204 | +1.66% | 1.60% | 1.0160 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.5, -18.94, 25.92) | +0.096911 | +0.061602 | -0.091344 | -36.43% | 23.21% | 0.9143 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (7.5, -17.9, 11.43) | +0.12866 | +0.12722 | +0.12722 | -1.12% | 0.83% | 1.0039 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (2.5, -2.472, 0.3104) | +0.0060169 | +0.0062908 | +0.0065443 | +4.55% | 17.93% | 1.0447 | CHECK |
| section moment (N mm/mm) | M22 (SM2) | element at (7.5, -18.94, 25.92) | +0.00025433 | +0.00027585 | +0.00030872 | +8.46% | 17.16% | 1.0285 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (12.5, -18.94, 25.92) | +0.00013228 | +0.00016924 | -0.00023032 |  | 49.59% | 1.2005 | PASS (~0) |

**22/30 PASS, 8 CHECK.**

Pictures: `it002_L006_Y001_T014_along_x.png`, `it002_L006_Y001_T014_deformed.png`, `it002_L006_Y001_T014_fields.png`, `it002_L006_Y001_T014_parity.png`

## Reviewer assessment (OpenSeesAbaqusResultsComparator, 2026-11-07)

**Verdict: agree.** OpenSees is uniformly 1.6% stiffer than Abaqus S4R. None of the 8 CHECK rows is a modelling error.

- Matching: same mesh (3417 nodes, 3200 elements, pairing distance about 1e-6 mm, element size 5 mm). Both reference points paired (2.9e-7 mm). Linear static analysis, tip load Fz = -5 N on the xL rigid end, laminate [0/0/0] of L006 (t = 0.105 mm).
- Tip stiffness: OpenSees uz = -16.365 mm, Abaqus RP uz = -16.623 mm. Stiffness ratio OpenSees/Abaqus = 1.0158. Tip ry is 0.024097 vs 0.024481 (+1.6%). The difference is a uniform scale over the whole |u| field (ux, uz and ry all 1.016, see `_fields.png`), which points to the element formulation (ASDShellQ4 vs S4R) rather than to BCs or the load. Layering cannot cause it because all plies are 0 deg.
- kxx / kyy CHECK (scale -0.44 / -0.19): **data-labeling artifact, not a model error.** In this ODB the SM components are labelled [SM2, SM1, SM3]. Abaqus' own data satisfy SM(col j) = D * SK(col j) with residual 4e-8 when D22 = 0.743 sits in column 0 and D11 = 15.33 in column 1. So SK columns 0 and 1 also hold (SK2, SK1), even though the ODB labels them SK1, SK2. The membrane fields (SF1 = A11*SE1 with A11 = 16685) put the fibre along local 1, so the SK labels are the inconsistent ones. With SK columns swapped, kxx scale = 1.044 overall and 1.018 for 25 < x < 975 (rel. RMS 7.8%), and kyy = 1.027 / 1.006 (RMS 3.7%). On the bottom line, kxx is 4.49e-5 vs 4.44e-5 at x = 52.5 and 2.38e-5 vs 2.42e-5 at x = 502.5. The `_along_x.png` and `_parity.png` curvature panels are therefore wrong for kxx/kyy. The SM rows are not affected (picked by label): M11 scale 1.045, M22 1.028.
- kxy (scale 1.20, RMS 50%), M11 (+4.6% at the root element), M22 (+8.5%), eyy (-6.1% at x = 7.5): the peaks all sit in the first 1 to 3 elements at the clamped rigid end. Away from the ends (25 < x < 975), kxy has scale 0.996, M11 1.018 and M22 1.005. This is the expected S4R vs ASDShellQ4 difference at the support.
- N22 (-36% at the peak): the peak is only 0.097 N/mm, against N11 = 12 N/mm (under 1% of the group), at the root. Negligible.
- rz (scale 1.08, RMS 48%): rz is at most 2e-3, about 7% of ry, with the peaks at x = 5. Away from the ends the scale is 1.0006 (RMS 30%, max 5e-4). These are near-drilling rotations that S4R and ASDShellQ4 handle differently. Not significant.
- Tool issues (not fixed): (1) compare_results.py picks SK by ODB label, which is wrong for this ODB, as shown above. (2) In the rigid-end rows where OpenSees is exactly 0, rel. RMS is divided by about 0, which prints the absurd percentages. Those rows are correct (PASS ~0).
- Not compared: ply stresses ply by ply (Abaqus has only 2 section points, SNEG of ply 1 and SPOS of ply 3). Not needed for a 0-deg-only laminate. A run of both models at 2.5 mm would show whether the 1.6% gap and the root peaks are discretization.
