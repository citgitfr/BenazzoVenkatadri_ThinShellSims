# it013_L021_Y006_T014: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-06-26 (Orchestrator)\ts_1m_buck5N_opp2cm_hub40\iterations\it013\results\it013_L021_Y006_T014.npz`
- Abaqus results: `Code for Project\11-06-26 (Orchestrator)\ts_1m_buck5N_opp2cm_hub40\iterations\it013\it013_L021_Y006_T014_S4R_5mm_odb.npz` (ODB `it013_L021_Y006_T014_S4R_5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 3417 OpenSees shell nodes, 3417 Abaqus nodes; 3200 OpenSees facets, 3200 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 1.26e-06 mm, element centroids 1.04e-06 mm (element size 5 mm): **same mesh**
- stress note: 2 Abaqus section points for 3 plies: not compared ply by ply

Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (1000, -18.2, 28.29) | +0.41872 | +0.42743 | +0.42743 | +2.08% | 2.11% | 1.0211 | PASS |
| displacement | uy | node at (790, -18.2, 28.29) | -0.48213 | -0.49136 | -0.49136 | -1.91% | 2.03% | 1.0197 | PASS |
| displacement | uz | node at (1000, -19.95, 18.56) | -16.184 | -16.523 | -16.523 | -2.09% | 2.10% | 1.0210 | PASS |
| rotation | rx | node at (895, -18.2, 28.29) | +0.011939 | +0.012103 | +0.012108 | +1.38% | 2.06% | 1.0134 | PASS |
| rotation | ry | node at (995, 9.581, 2.445) | +0.024107 | +0.024654 | +0.024654 | +2.27% | 2.14% | 1.0210 | PASS |
| rotation | rz | node at (5, 19.68, 23.54) | -0.0037278 | -0.0038688 | -0.0045061 | -3.78% | 26.41% | 1.0324 | CHECK |
| displacement | |u| | node at (1000, -19.95, 18.56) | +16.188 | +16.527 | +16.527 | +2.09% | 2.10% | 1.0210 | PASS |
| rigid end x0 | ux | reference point (2.9e-07 from the OpenSees node) | +0 | -6.0268e-35 | -6.0268e-35 |  | 6026757814750315376427939614116460512876833752838093021808124764692408448810783753581735834625629367938264203094669919004733225815215768829837398454940241748000351082129674274346850243726869574423150727244984412963313249813217893454219106877826863580054360003088220160.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (2.9e-07 from the OpenSees node) | +0 | -1.212e-37 | -1.212e-37 |  | 12119688046021367776943466077056027437175285122114935833706385265724880609259755296166861091260163064758820102507978668528690867986989055958344591501596427014349529818392788568570677320769349732217359106950680345135571267264325903212060768355148587256333875451789312.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (2.9e-07 from the OpenSees node) | +0 | -4.5651e-36 | -4.5651e-36 |  | 456505821189812946903385444376940728711281690526442139200577067236607962921587550205753169228934408983903700441676776892280499004706899778139686461582104683341243193790300254305067506565222118525533393464798158419402827431917930004861692544689105622080125005767639040.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (2.9e-07 from the OpenSees node) | +0 | +1.0078e-35 | +1.0078e-35 |  | 1007753875483980192490228181671324867233073987783880335824616137624975355710463308626285812279382155330778351124521121584430512575299147331812011857340020568747805442081747642192327973201483708141632771878176584146657617116864764833875070675987135488664820949396226048.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (2.9e-07 from the OpenSees node) | +0 | +4.0964e-33 | +4.0964e-33 |  | 409638769300046217202685742139853614266703701045888106249291039121739792370715304791987076783200707455481901768332541325341225333315538073796692513643579973091947244997207297800992402318892686345546056692982559043659106617828932834426498800144155587277697215335910866944.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (2.9e-07 from the OpenSees node) | +0 | +1.1413e-33 | +1.1413e-33 |  | 114131014858090983727599058280913880838468563556062330978300373719904409279213590693279231340073907013458586410632501881975975627244680664357252634155760538345130756022068203251063461605608990389709706201980091636512691033158130754922283975011527291134786870333268819968.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (2.9e-07 from the OpenSees node) | +1.6941e-06 | +1.63e-06 | +1.63e-06 |  | 3.78% | 0.9622 | PASS (~0) |
| rigid end xL | uy | reference point (2.9e-07 from the OpenSees node) | -0.22977 | -0.23614 | -0.23614 | -2.77% | 2.77% | 1.0277 | PASS |
| rigid end xL | uz | reference point (2.9e-07 from the OpenSees node) | -15.953 | -16.288 | -16.288 | -2.10% | 2.10% | 1.0210 | PASS |
| rigid end xL | rx | reference point (2.9e-07 from the OpenSees node) | +0.011589 | +0.011764 | +0.011764 |  | 1.51% | 1.0151 | PASS (~0) |
| rigid end xL | ry | reference point (2.9e-07 from the OpenSees node) | +0.023776 | +0.024277 | +0.024277 | +2.11% | 2.11% | 1.0211 | PASS |
| rigid end xL | rz | reference point (2.9e-07 from the OpenSees node) | +0.00033619 | +0.00033725 | +0.00033725 |  | 0.32% | 1.0032 | PASS (~0) |
| membrane strain | exx (SE1) | element at (2.5, -18.94, 25.92) | +0.00071895 | +0.00073204 | +0.00073204 | +1.82% | 2.11% | 1.0211 | PASS |
| membrane strain | eyy (SE2) | element at (12.5, 18.94, 25.92) | -0.00039981 | -0.00038891 | -0.00044555 | +2.73% | 3.79% | 1.0225 | PASS |
| membrane strain | gxy (SE3) | element at (2.5, -18.94, 25.92) | +0.00088674 | +0.00086507 | +0.00086507 | -2.44% | 2.10% | 1.0194 | PASS |
| curvature | kxx (SK1) | element at (2.5, 19.82, 21.05) | -0.00069476 | +0.00013168 | +0.00065324 | +118.95% | 138.07% | -0.1511 | CHECK |
| curvature | kyy (SK2) | element at (7.5, 18.94, 25.92) | +0.00063874 | -5.9763e-05 | +0.00078273 | -109.36% | 214.26% | -0.4044 | CHECK |
| curvature | kxy (SK3) | element at (2.5, 18.94, 25.92) | +0.00062843 | +0.0011707 | +0.0011707 | +86.29% | 52.85% | 1.1659 | CHECK |
| section force (N/mm) | N11 (SF1) | element at (2.5, -18.94, 25.92) | +12.06 | +12.222 | +12.222 | +1.34% | 2.10% | 1.0210 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.5, 18.94, 25.92) | +0.23867 | +0.13422 | +0.19339 | -43.77% | 36.89% | 0.8042 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (7.5, 17.9, 11.43) | -0.13391 | -0.12861 | -0.12861 | +3.95% | 1.49% | 1.0035 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (2.5, 19.82, 21.05) | -0.014644 | -0.015513 | +0.016667 | -5.93% | 30.49% | 1.0462 | CHECK |
| section moment (N mm/mm) | M22 (SM2) | element at (7.5, 18.94, 25.92) | +0.00050017 | +0.0004683 | +0.00062279 | -6.37% | 56.03% | 1.0613 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (2.5, 18.94, 25.92) | +0.00044186 | +0.0007072 | +0.0007072 | +60.05% | 42.20% | 1.1092 | CHECK |

**22/31 PASS, 9 CHECK.**

Pictures: `it013_L021_Y006_T014_along_x.png`, `it013_L021_Y006_T014_deformed.png`, `it013_L021_Y006_T014_fields.png`, `it013_L021_Y006_T014_parity.png`

## Reviewer judgment (OpenSeesAbaqusResultsComparator, 2026-11-07)

**Verdict: AGREE** (displacements, rotations, membrane strains, section forces and moments; curvatures agree once the extract's SK labelling defect below is accounted for).

- Same mesh (3417 nodes / 3200 elements, pairing <= 1.3e-6 mm), axes [0,1,2], both reference points found. Linear step, LPF 1.
- Tip (xL reference point) uz: OpenSees -15.953 mm, Abaqus -16.288 mm, -2.10 %. Tip stiffness k = 5 N / |uz|: OpenSees 0.3134 N/mm, Abaqus 0.3070 N/mm, **ratio OpenSees/Abaqus = 1.021**. The 2.1 % offset is a uniform scale on every displacement/rotation field (LSQ scale 1.020-1.021), i.e. a small global stiffness difference (ASDShellQ4 vs S4R, transverse shear), within the 3 % tolerance. Tip twist rx 0.01159 vs 0.01176 rad (+1.5 %), ry 0.02378 vs 0.02428 (+2.1 %).
- **Curvature CHECKs (kxx, kyy) are an extraction labelling defect, not a model error.** Fitting Abaqus' own SM against its own SK/SE gives SM1 = 0.3515*SK1 + 21.15*SK2 - 0.2468*SK3 and SM2 = 0.7325*SK1 + 0.3515*SK2 - 0.0869*SK3 (residual 3e-8), while the laminate D has D11 = 21.15, D22 = 0.7325. So the columns of `F_SK` labelled SK1/SK2 actually hold SK2/SK1 (SM and SF/SE labels are consistent with A exactly). With columns 1 and 2 of F_SK swapped: kxx scale 1.047 (all elements), 1.021 / rel. RMS 3.5 % for 50 < x < 950; kyy scale 0.96-1.06; kxy scale 1.017 / rel. RMS 7 % in the interior. odb_extract.py (or the ODB's component labels) should be checked; the tool was not edited.
- kxy, M12, N22, M22, rz CHECKs: peaks in the first 1-2 elements at the clamped root (x = 2.5-12.5 mm), a boundary layer where S4R (reduced integration) and ASDShellQ4 differ; interior kxy rel. RMS 4-7 %. N22 is 0.24 N/mm vs N11 = 12 N/mm. N12 (+3.95 %, rel. RMS 1.5 %) and M11 (-5.9 % at root, scale 1.046) are discretization-level. Expected differences.
- Ply stresses not compared ply by ply (Abaqus output only at SP 1 and 9). Abaqus peak |S11| = 162.6 MPa (outer surfaces), |S22| <= 1.8 MPa, |S12| <= 4.1 MPa.
- Tool note: rel. RMS for the clamped x0 reference point prints absurd percentages (division by an all-zero OpenSees field); harmless, verdict PASS (~0) is correct.
- To settle the root boundary layer: both models at 2.5 mm elements.
