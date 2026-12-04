# it019_L004_Y001_T014: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-06-26 (Orchestrator)\ts_1m_buck5N_opp2cm_hub40\iterations\it019\results\it019_L004_Y001_T014.npz`
- Abaqus results: `Code for Project\11-06-26 (Orchestrator)\ts_1m_buck5N_opp2cm_hub40\iterations\it019\it019_L004_Y001_T014_S4R_5mm_odb.npz` (ODB `it019_L004_Y001_T014_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 3417 OpenSees shell nodes, 3417 Abaqus nodes; 3200 OpenSees facets, 3200 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 1.26e-06 mm, element centroids 1.04e-06 mm (element size 5 mm): **same mesh**
- stress note: 2 Abaqus section points for 3 plies: not compared ply by ply

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (995, 18.2, 28.29) | +0.47675 | +0.48437 | +0.48437 | +1.60% | 1.60% | 1.0160 | PASS |
| displacement | uy | node at (195, 18.2, 28.29) | -0.039812 | -0.039758 | +0.039758 | +0.14% | 0.68% | 1.0016 | PASS |
| displacement | uz | node at (1000, -19.95, 18.56) | -18.551 | -18.845 | -18.845 | -1.58% | 1.58% | 1.0158 | PASS |
| rotation | rx | node at (185, 19.68, 23.54) | +0.0017412 | +0.0017386 | +0.0032007 | -0.15% | 7.38% | 1.0008 | PASS |
| rotation | ry | node at (995, 0, 0) | +0.028005 | +0.028437 | +0.028437 | +1.54% | 1.59% | 1.0158 | PASS |
| rotation | rz | node at (5, -19.68, 23.54) | +0.0017715 | +0.0020642 | +0.0026548 | +16.52% | 60.29% | 1.1367 | CHECK |
| displacement | |u| | node at (1000, -18.2, 28.29) | +18.557 | +18.851 | +18.851 | +1.58% | 1.58% | 1.0158 | PASS |
| rigid end x0 | ux | reference point (2.9e-07 from the OpenSees node) | +0 | -6.0708e-35 | -6.0708e-35 |  | 6070757922875161514621850611300701222975865345601975380633417739585212309912838101431255755821064176099745104028323952041622523671844754469193773157777889519661623595302992258570984368283950685806531672288528571701309438260079519855369370803164334946171715977744482304.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (2.9e-07 from the OpenSees node) | +0 | -7.9325e-38 | -7.9325e-38 |  | 7932509022687540015303332523215673277777558918882493511118393644319112127815415915121362475837354329307184275329617634770312734754991741340664927182260455194900242391150871018883625334813819328182892300424393077256559701187776210650139816958084539101606663117864960.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (2.9e-07 from the OpenSees node) | +0 | -4.7225e-36 | -4.7225e-36 |  | 472254891316094647582781287276022549810320944031496508445686213512749667818476158553326655326441101921297891901133983061249951626123184374641015866559098689970226506528194460735100223475814283418621701800096824920714575618128374071446781490864821983800486798766899200.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (2.9e-07 from the OpenSees node) | +0 | +6.455e-36 | +6.455e-36 |  | 645501371001202399481777277287995011889982230322142880442936439548821363780330157038066563581177029349019783438078400561115027940625523625998533684314493074073388520640803598606359810665942428263950108981134008709833164305825836334456779222177030232422956155659091968.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (2.9e-07 from the OpenSees node) | +0 | +4.0902e-33 | +4.0902e-33 |  | 409019761321742937234811726026480147647724418418195110330509497458543749740288222798472047252645218201784028012490619749816731454114747884407185372543671293210557937413245610216335081299310941270962147349618508278229071789827801600387510170265695916318630605097504079872.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (2.9e-07 from the OpenSees node) | +0 | +1.1497e-33 | +1.1497e-33 |  | 114973100440111704492215987517311808619323469855217363626415760779974145724622604497090341558293772237528439311632030742338687764366106852534249929060427806205657042587284328793396253663006954239021882650343945362167533417357974165165495197377399892561692401374236508160.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (2.9e-07 from the OpenSees node) | +5.1566e-07 | +8.5314e-07 | +8.5314e-07 |  | 65.45% | 1.6545 | PASS (~0) |
| rigid end xL | uy | reference point (2.9e-07 from the OpenSees node) | -3.1789e-09 | +1.4192e-13 | +1.4192e-13 |  | 100.00% | -0.0000 | PASS (~0) |
| rigid end xL | uz | reference point (2.9e-07 from the OpenSees node) | -18.551 | -18.845 | -18.845 | -1.58% | 1.58% | 1.0158 | PASS |
| rigid end xL | rx | reference point (2.9e-07 from the OpenSees node) | +1.5636e-10 | -6.2012e-15 | -6.2012e-15 |  | 100.00% | -0.0000 | PASS (~0) |
| rigid end xL | ry | reference point (2.9e-07 from the OpenSees node) | +0.027472 | +0.02791 | +0.02791 | +1.60% | 1.60% | 1.0160 | PASS |
| membrane strain | exx (SE1) | element at (2.5, -18.94, 25.92) | +0.00082155 | +0.0008361 | +0.0008361 | +1.77% | 1.60% | 1.0160 | PASS |
| membrane strain | eyy (SE2) | element at (7.5, -18.94, 25.92) | -0.00028727 | -0.00030432 | -0.00030432 | -5.93% | 2.45% | 1.0173 | CHECK |
| membrane strain | gxy (SE3) | element at (7.5, -17.9, 11.43) | +0.00024968 | +0.00024646 | +0.00024646 | -1.29% | 0.84% | 1.0038 | PASS |
| curvature | kxx (SK1) | element at (2.5, -2.472, 0.3104) | +0.000394 | -2.3211e-06 | +0.00034396 | -100.59% | 176.49% | -0.3515 | CHECK |
| curvature | kyy (SK2) | element at (7.5, -18.94, 25.92) | +0.0002978 | -6.3165e-06 | +0.00048084 | -102.12% | 156.72% | -0.2807 | CHECK |
| curvature | kxy (SK3) | element at (12.5, -18.94, 25.92) | +0.00034884 | +0.00042504 | -0.00060772 | +21.85% | 57.63% | 1.2610 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (2.5, -18.94, 25.92) | +11.986 | +12.183 | +12.183 | +1.64% | 1.60% | 1.0160 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.5, -18.94, 25.92) | +0.11753 | +0.073351 | -0.10622 | -37.59% | 24.69% | 0.9035 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (7.5, -17.9, 11.43) | +0.12977 | +0.1281 | +0.1281 | -1.29% | 0.84% | 1.0038 | PASS |
| section moment (N mm/mm) | M11 (SM1) | element at (2.5, -2.472, 0.3104) | +0.0052994 | +0.0056004 | +0.0065434 | +5.68% | 19.61% | 1.0583 | CHECK |
| section moment (N mm/mm) | M22 (SM2) | element at (7.5, -18.94, 25.92) | +0.00029496 | +0.00030493 | +0.00036479 | +3.38% | 20.26% | 1.0366 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (12.5, -18.94, 25.92) | +0.00016658 | +0.00020297 | -0.0002902 |  | 57.63% | 1.2610 | PASS (~0) |

**22/30 PASS, 8 CHECK.**

Pictures: `it019_L004_Y001_T014_along_x.png`, `it019_L004_Y001_T014_deformed.png`, `it019_L004_Y001_T014_fields.png`, `it019_L004_Y001_T014_parity.png`

## Reviewer judgment (OpenSeesAbaqusResultsComparator, 2026-11-07)

**Verdict: agree.** Same mesh (3417 nodes / 3200 elements, pairing <= 1.3e-6 mm, axis order [0,1,2]), linear step, both reference points matched.

- Tip (xL reference point) uz: OpenSees -18.551 mm, Abaqus -18.845 mm (P = 5 N). Tip stiffness OpenSees 0.2695 N/mm, Abaqus 0.2653 N/mm, ratio OpenSees/Abaqus = **1.016** (OpenSees 1.6% stiffer). ux, uz, ry, exx, N11 all show the same uniform 1.016 scale: a global stiffness difference between ASDShellQ4 and S4R, within the 3% tolerance. The laminate is [0]3 of one material, so Simpson vs mid-point layer integration contributes nothing.
- **Curvature CHECKs (kxx scale -0.35, kyy -0.28) are an extraction labelling problem, not a model error.** In the `_odb.npz` the SK data columns are in the same order as SM (labelled SM2, SM1, SM3), but the SK labels are stored as SK1, SK2, SK3. Abaqus's own D*SK reproduces SM exactly only with SK column 0 = k22 and column 1 = k11 (rel. error 0.0; any other pairing >= 5%). With that pairing: kxx scale 1.058 (all) / 1.014 (rel. RMS 14%, 30 < x < 970), kyy 1.032 / 1.005 (RMS 4%), kxy 1.26 / 1.033 (RMS 29%). So the kxx/kyy rows above, the kxx panels in `_fields.png`, the kxx curve in `_along_x.png` and the curvature parity panel compare OpenSees kxx with Abaqus k22 and vice versa. Tool not edited; odb_extract.py / compare_results.py should check the SK component order (for example against SM, or with D*SK = SM).
- M11 (+5.7% at the root element, RMS 20%; interior scale 1.014, RMS 15%), M22 (+3.4%, RMS 20%; interior scale 1.005, RMS 5%), kxy: peaks and most of the RMS are in the first/last ~30 mm next to the rigid ends. That is a discretization difference (S4R vs ASDShellQ4 at the rigid-end constraints).
- rz (+16.5%, RMS 60%): concentrated within 30 mm of the ends; for 100 < x < 900, scale 0.994 and RMS 4.9%. This is a small drilling/in-plane rotation (1.8e-3 vs ry 2.8e-2), and the difference is expected at the rigid ends.
- eyy (-5.9% at the root element): interior scale 1.016, RMS 1.6%, so this is a root effect. N22 (-37.6%): N22 is about 1% of N11 (0.12 vs 12 N/mm) and close to zero in the interior. Expected, not an error.
- Not compared: ply stresses (the ODB has only 2 section points, SNEG of ply 1 and SPOS of ply 3, for 3 plies). There is no load path because the analysis is linear.
- Tool cosmetic bug: the rel. RMS for the x0 reference point rows overflows (OpenSees value exactly 0). The verdict there is correct (PASS ~0).
- To settle the end effects: both models at 2.5 mm elements.
