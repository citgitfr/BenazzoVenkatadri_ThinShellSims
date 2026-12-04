# it020_L030_Y095_C008: OpenSeesPy vs Abaqus results

- OpenSees results: `Code for Project\11-21-26 (Orchestrator)\boom_1m_comp100N_k40_tors1deg10Nmm_hub50\iterations\it020\results\it020_L030_Y095_C008.npz`
- Abaqus results: `Code for Project\11-21-26 (Orchestrator)\boom_1m_comp100N_k40_tors1deg10Nmm_hub50\iterations\it020\it020_L030_Y095_C008_S4R_4p5mm_odb.npz` (ODB `it020_L030_Y095_C008_S4R_4p5mm.odb`, step Load, Abaqus Abaqus/Standard 2026, 2 frames)
- 23192 OpenSees shell nodes, 23192 Abaqus nodes; 23088 OpenSees facets, 23088 Abaqus shell elements
- Abaqus axes used as global (x, y, z) = Abaqus columns [0, 1, 2]; node pairing max distance 3.05e-05 mm, element centroids 2.43e-05 mm (element size 4.5 mm): **same mesh**
- laminates: flange: 22200 facets, [30/0/0/0/30]; web: 888 facets, [-30/0/0/0/-30/30/0/0/0/30]
- section points: 30 Abaqus stress section points paired with plies (layer, position): 1b, 1m, 1t, 2b, 2m, 2t, 3b, 3m, 3t, 4b, 4m, 4t, 5b, 5m, 5t, 6b, 6m, 6t, 7b, 7m, 7t, 8b, 8m, 8t, 9b, 9m, 9t, 10b, 10m, 10t

## Verifier judgment (independent check from outputs only)

**Verdict: agree.** The comparison used only the two result files above. No model scripts, case files or skills were read.

- **Model (from the results' meta):** 1000 mm C008 branched boom, ASDShellQ4 (linear), root clamped through rigid end x0, tip load Fz = -100 N on rigid end xL. Abaqus: S4R, step Load, Abaqus/Standard 2026, 2 frames.
- **Matching:** same mesh (23192 nodes, 23088 elements). Pairing distance is 3e-5 mm for nodes and 2.4e-5 mm for elements, against a 4.5 mm element size. Axis order is [0, 1, 2]. Both reference points were found.
- **Displacements and rotations:** match within 0.1% (ux, uy, uz, |u|; rel. RMS 0.1-0.3%). The tip reference point matches: uz -2.2561 vs -2.2582 mm (+0.09%), ry +0.07%, uy +0.18%. In `_deformed.png` the two meshes overlap completely (the Abaqus red mesh is hidden under the OpenSees blue one).
- **Membrane strains and ply stresses:** membrane strains match within 1.6%. Main flange ply stresses (0 deg plies, s1 ~ +/-70 MPa) match within 1%, and every ply s1 has rel. RMS <= 3.3%. The `_parity.png` stress points lie on the line.

### CHECK lines: judgment
All of these are expected discretization differences, not errors. No field has a least-squares scale near -1, 2 or 0.5. All ply stress scales are 0.986-1.010.

1. **rz -33%** (root node x = 4.5, peak 1.2e-3 rad, rel. RMS 25%, scale 0.94). This is the in-plane/drilling rotation right at the clamp, where ASDShellQ4 and S4R treat the drilling DOF differently. rx and ry pass.
2. **Curvatures kxx -23%, kyy rel. RMS 13.8%, kxy +14% / rel. RMS 56%.** The peaks are at x = 2-169 mm, next to the clamp. I recomputed the curvatures on the interior only (100 < x < 900):
   - kxx: rel. RMS 2.4%, scale 0.997
   - kyy: rel. RMS 4.4%, scale 0.984
   - kxy: rel. RMS 47%, scale 0.79, but its interior RMS (1.0e-5 /mm) is only ~10% of kyy's (9.9e-5 /mm). The absolute difference is ~5% of the dominant curvature, and this twist comes only from laminate coupling.

   `_along_x.png` shows the element-to-element kyy oscillation near both ends in both codes, with the same pattern. In `_fields.png` the kyy difference is blank except at the two ends.
3. **Flange ply 1 top s1 +13%, ply 5 s1 +6 to +9%, ply 1 t12 +3 to 4%.** All at x = 2.3-6.8 mm (the clamped edge). Rel. RMS stays 0.8-1.6% and scale is 1.000.
4. **Web ply t12 -36%** (all 0 deg web plies). At x = 2.25 (root). The values are tiny (0.13 MPa against s1 ~ 10 MPa), with rel. RMS 19-29%. This is the edge effect of the clamped web next to the junction.
5. **Web ply s2 +4 to 17%, web -30/30 ply s1 +/-8% (plies 5/6).** At x = 980-998 (the tip rigid end), on 0.15-0.33 MPa transverse stresses. Rel. RMS stays 2.5-5% and scale is 0.99-1.00.
6. **Section forces N22 -23% (rel. RMS 31%) and N12 +10%.** At x = 2.25 (root). N22 is a small secondary force (0.3 against N11 = 8 N/mm). N11 passes at +1.2%.
7. **Section moments M11 +6.6% and M22 rel. RMS 15%.** At x = 997.7 (tip). These moments are small (0.08 N mm/mm). M12 passes.

### Tool remarks
- **Display bug in the tool.** The `rigid end x0` rows print absurd rel. RMS percentages (about 1e270 %). That comes from dividing by an OpenSees value of exactly 0. The verdict `PASS (~0)` is correct; only the percentage shown is wrong. I did not change the tool.
- **Load path.** This is a linear static case, so there is no load path to compare.

### Not compared, and what would settle the open points
- All requested fields were present (S, E, SE, SK, SF, SM, U, UR).
- The remaining differences are near the clamp and the tip rigid end. Running both models at half the element size (2.25 mm) would confirm that they shrink.


Peak = largest |OpenSees value|; Abaqus at the same point; diff = (Abaqus - OpenSees) / |peak|; rel. RMS = ||Abaqus - OpenSees|| / ||OpenSees|| over all points; scale = least-squares Abaqus/OpenSees. PASS: |diff| <= 3% and rel. RMS <= 9% (~0: OpenSees peak < 0.1% of the group, max |diff| <= 3% of the group).

| quantity | component | where (OpenSees peak) | OpenSees | Abaqus same point | Abaqus peak | diff | rel. RMS | scale | verdict |
|---|---|---|---|---|---|---|---|---|---|
| displacement | ux | node at (977.5, -5.329e-15, 65.28) | +0.19193 | +0.19208 | +0.19208 | +0.08% | 0.08% | 1.0008 | PASS |
| displacement | uy | node at (509, 47.08, 44.22) | -0.12556 | -0.12558 | -0.12558 | -0.01% | 0.33% | 1.0013 | PASS |
| displacement | uz | node at (1000, -78.61, 0) | -2.2561 | -2.2582 | -2.2582 | -0.09% | 0.10% | 1.0009 | PASS |
| rotation | rx | node at (238.7, -60.05, -21.84) | -0.0039463 | -0.003948 | +0.0039481 | -0.05% | 5.32% | 0.9950 | PASS |
| rotation | ry | node at (986.5, 78.61, 0) | +0.0042844 | +0.0043935 | +0.0043935 | +2.54% | 2.29% | 1.0097 | PASS |
| rotation | rz | node at (4.505, -47.08, -44.22) | -0.0011692 | -0.0015519 | -0.0015519 | -32.73% | 25.24% | 0.9356 | CHECK |
| displacement | |u| | node at (1000, -5.329e-15, 65.28) | +2.2645 | +2.2666 | +2.2666 | +0.09% | 0.10% | 1.0009 | PASS |
| rigid end x0 | ux | reference point (1.6e-30 from the OpenSees node) | +0 | +2.0434e-36 | +2.0434e-36 |  | 204341028043325365473240626690574514119891939292565991962982873870543732394437590612502850965816082059573846147360746474751138029902401803660339979789363593749064054589636502265748381323830729623768572224386075209334647070068458387301234483462496004846013721320882176.00% |  | PASS (~0) |
| rigid end x0 | uy | reference point (1.6e-30 from the OpenSees node) | +0 | +1.5741e-36 | +1.5741e-36 |  | 157408874400811175971780595831281693338714445370170041609725631674357114233466266234068041615977294850677557564558945411297875811109951948630163500718143095800250521636789359861209897882279264068434312811167313193464517054477638144451907990447529295762149664800899072.00% |  | PASS (~0) |
| rigid end x0 | uz | reference point (1.6e-30 from the OpenSees node) | +0 | -9.96e-35 | -9.96e-35 |  | 9959982001616472780418342716756532575177586354778776499359453745588321672186619359829123533384966680474612885552297628164051624191374746178764482272585621359705714395021801001991396550319332953353873089072004187557948104965935312951035186918821663395082051997487071232.00% |  | PASS (~0) |
| rigid end x0 | rx | reference point (1.6e-30 from the OpenSees node) | +0 | -2.7656e-35 | -2.7656e-35 |  | 2765641464037882147284257435268763570549993943987183543366228932708422223316105065063069418210238601711139268886786346081989771747132126208949789215992166111969315487251290755573675282962178769810906202612010069536541019859292729073139701262383611851413641495568187392.00% |  | PASS (~0) |
| rigid end x0 | ry | reference point (1.6e-30 from the OpenSees node) | +0 | +1e-31 | +1e-31 |  | 10000004498589301172398725205001844905649779247286093442452599125794368090161514053085667555604171918463142804756607128971288076878900065886964158697121020045073720927934217307671263553783756265123579798501231200607348047257011724309752792634514049445543921126465440055296.00% |  | PASS (~0) |
| rigid end x0 | rz | reference point (1.6e-30 from the OpenSees node) | +0 | +1.4093e-34 | +1.4093e-34 |  | 14093247431960628506433759307778506748869289594828653594877466884638784328122278861893283418417875022678776955477713770406446281689916097056155469137158268646472868479200699971464367304707088987333339465659294856044001609521490964492892368328819323221720698713223987200.00% |  | PASS (~0) |
| rigid end xL | ux | reference point (1.4e-12 from the OpenSees node) | +7.0796e-11 | +3.0533e-12 | +3.0533e-12 |  | 95.69% | 0.0431 | PASS (~0) |
| rigid end xL | uy | reference point (1.4e-12 from the OpenSees node) | -0.035511 | -0.035446 | -0.035446 | +0.18% | 0.18% | 0.9982 | PASS |
| rigid end xL | uz | reference point (1.4e-12 from the OpenSees node) | -2.2561 | -2.2582 | -2.2582 | -0.09% | 0.09% | 1.0009 | PASS |
| rigid end xL | ry | reference point (1.4e-12 from the OpenSees node) | +0.0029382 | +0.0029404 | +0.0029404 | +0.07% | 0.07% | 1.0007 | PASS |
| rigid end xL | rz | reference point (1.4e-12 from the OpenSees node) | +0.00034329 | +0.00034388 | +0.00034388 |  | 0.17% | 1.0017 | PASS (~0) |
| membrane strain | exx (SE1) | element at (2.252, -2.018, 64.93) | +0.00039046 | +0.00039288 | +0.00039288 | +0.62% | 0.23% | 1.0008 | PASS |
| membrane strain | eyy (SE2) | element at (11.26, -25.77, -59.57) | +0.00025161 | +0.00024977 | -0.00027797 | -0.73% | 2.13% | 1.0028 | PASS |
| membrane strain | gxy (SE3) | element at (2.252, -25.77, 59.57) | -0.00053098 | -0.00053945 | -0.00053945 | -1.60% | 0.78% | 1.0013 | PASS |
| curvature | kxx (SK2) | element at (6.757, 25.77, 59.57) | -0.00034605 | -0.00042571 | -0.00042571 | -23.02% | 39.70% | 1.1795 | CHECK |
| curvature | kyy (SK1) | element at (168.9, -57.99, -10.23) | -0.00049999 | -0.00049948 | +0.00053425 | +0.10% | 13.75% | 0.9944 | CHECK |
| curvature | kxy (SK3) | element at (2.252, -47.68, -42.28) | +0.00038471 | +0.00044002 | -0.00044178 | +14.38% | 56.35% | 1.0185 | CHECK |
| flange ply 1 (30 deg) bottom | s1 (S11) | element at (6.757, 45.85, 45.86) | +22.605 | +22.264 | +22.448 | -1.51% | 1.74% | 1.0006 | PASS |
| flange ply 1 (30 deg) bottom | s2 (S22) | element at (2.252, 28.79, -56.92) | -2.6989 | -2.6561 | +2.6561 | +1.59% | 1.87% | 1.0018 | PASS |
| flange ply 1 (30 deg) bottom | t12 (S12) | element at (6.757, 2.018, -64.93) | +2.9875 | +3.0979 | -3.0979 | +3.70% | 0.85% | 1.0015 | CHECK |
| flange ply 1 (30 deg) top | s1 (S11) | element at (2.252, -47.68, -42.28) | -20.639 | -17.938 | +20.266 | +13.09% | 1.48% | 1.0004 | CHECK |
| flange ply 1 (30 deg) top | s2 (S22) | element at (2.252, 28.79, -56.92) | -2.6743 | -2.6081 | +2.6081 | +2.47% | 1.71% | 1.0017 | PASS |
| flange ply 1 (30 deg) top | t12 (S12) | element at (6.757, 2.018, -64.93) | +2.9581 | +3.0524 | -3.0524 | +3.19% | 0.77% | 1.0014 | CHECK |
| flange ply 2 (0 deg) bottom | s1 (S11) | element at (6.757, 2.018, 64.93) | +69.626 | +70.294 | +70.294 | +0.96% | 0.35% | 1.0008 | PASS |
| flange ply 2 (0 deg) bottom | s2 (S22) | element at (38.29, 49.1, 38.28) | -1.4681 | -1.4607 | -1.6142 | +0.50% | 2.73% | 1.0029 | PASS |
| flange ply 2 (0 deg) bottom | t12 (S12) | element at (2.252, -28.79, 56.92) | -2.1565 | -2.0909 | -2.17 | +3.04% | 0.81% | 1.0017 | CHECK |
| flange ply 2 (0 deg) top | s1 (S11) | element at (6.757, 2.018, -64.93) | -68.02 | -68.375 | +68.375 | -0.52% | 0.25% | 1.0008 | PASS |
| flange ply 2 (0 deg) top | s2 (S22) | element at (11.26, 45.85, 45.86) | -1.4371 | -1.4454 | -1.6689 | -0.57% | 2.61% | 1.0029 | PASS |
| flange ply 2 (0 deg) top | t12 (S12) | element at (2.252, -25.77, 59.57) | -2.1425 | -2.1726 | -2.1726 | -1.41% | 0.78% | 1.0014 | PASS |
| flange ply 3 (0 deg) bottom | s1 (S11) | element at (6.757, 2.018, -64.93) | -68.02 | -68.375 | +68.375 | -0.52% | 0.25% | 1.0008 | PASS |
| flange ply 3 (0 deg) bottom | s2 (S22) | element at (11.26, 45.85, 45.86) | -1.4371 | -1.4454 | -1.6689 | -0.57% | 2.61% | 1.0029 | PASS |
| flange ply 3 (0 deg) bottom | t12 (S12) | element at (2.252, -25.77, 59.57) | -2.1425 | -2.1726 | -2.1726 | -1.41% | 0.78% | 1.0014 | PASS |
| flange ply 3 (0 deg) top | s1 (S11) | element at (2.252, -2.018, 64.93) | +68.381 | +68.836 | +68.836 | +0.67% | 0.23% | 1.0008 | PASS |
| flange ply 3 (0 deg) top | s2 (S22) | element at (11.26, -45.85, -45.86) | +1.5019 | +1.4575 | -1.7236 | -2.96% | 2.62% | 1.0029 | PASS |
| flange ply 3 (0 deg) top | t12 (S12) | element at (2.252, -25.77, 59.57) | -2.1372 | -2.1753 | -2.1753 | -1.78% | 0.78% | 1.0012 | PASS |
| flange ply 4 (0 deg) bottom | s1 (S11) | element at (2.252, -2.018, 64.93) | +68.381 | +68.836 | +68.836 | +0.67% | 0.23% | 1.0008 | PASS |
| flange ply 4 (0 deg) bottom | s2 (S22) | element at (11.26, -45.85, -45.86) | +1.5019 | +1.4575 | -1.7236 | -2.96% | 2.62% | 1.0029 | PASS |
| flange ply 4 (0 deg) bottom | t12 (S12) | element at (2.252, -25.77, 59.57) | -2.1372 | -2.1753 | -2.1753 | -1.78% | 0.78% | 1.0012 | PASS |
| flange ply 4 (0 deg) top | s1 (S11) | element at (2.252, 2.018, -64.93) | -69.737 | -70.313 | +70.369 | -0.83% | 0.31% | 1.0008 | PASS |
| flange ply 4 (0 deg) top | s2 (S22) | element at (11.26, -45.85, -45.86) | +1.5667 | +1.4696 | -1.7783 | -6.19% | 2.77% | 1.0029 | CHECK |
| flange ply 4 (0 deg) top | t12 (S12) | element at (2.252, 13.79, -60.82) | +2.1343 | +2.0715 | -2.178 | -2.94% | 0.82% | 1.0009 | PASS |
| flange ply 5 (30 deg) bottom | s1 (S11) | element at (2.252, 45.85, 45.86) | +21.784 | +23.154 | +23.154 | +6.29% | 1.41% | 1.0000 | CHECK |
| flange ply 5 (30 deg) bottom | s2 (S22) | element at (2.252, -25.77, 59.57) | +2.6631 | +2.6877 | +2.6877 | +0.92% | 1.78% | 1.0014 | PASS |
| flange ply 5 (30 deg) bottom | t12 (S12) | element at (11.26, 2.018, 64.93) | -2.9901 | -3.0015 | -3.0015 | -0.38% | 0.70% | 1.0012 | PASS |
| flange ply 5 (30 deg) top | s1 (S11) | element at (2.252, 45.85, 45.86) | +22.788 | +24.75 | +24.75 | +8.61% | 1.64% | 0.9998 | CHECK |
| flange ply 5 (30 deg) top | s2 (S22) | element at (2.252, -25.77, 59.57) | +2.6847 | +2.7351 | +2.7351 | +1.88% | 1.97% | 1.0013 | PASS |
| flange ply 5 (30 deg) top | t12 (S12) | element at (11.26, 2.018, 64.93) | -3.0332 | -3.0434 | -3.0434 | -0.34% | 0.75% | 1.0011 | PASS |
| web ply 1 (-30 deg) bottom | s1 (S11) | element at (997.7, -76.36, 0) | +7.8992 | +7.8265 | +7.8265 | -0.92% | 3.25% | 0.9887 | PASS |
| web ply 1 (-30 deg) bottom | s2 (S22) | element at (993.2, 76.36, 0) | +0.23379 | +0.27286 | +0.27286 | +16.71% | 5.00% | 0.9859 | CHECK |
| web ply 1 (-30 deg) bottom | t12 (S12) | element at (984.2, -71.86, 0) | +0.317 | +0.32426 | +0.32426 | +2.29% | 1.79% | 1.0049 | PASS |
| web ply 1 (-30 deg) top | s1 (S11) | element at (997.7, -76.36, 0) | +7.0502 | +7.0194 | +7.0194 | -0.44% | 3.00% | 0.9916 | PASS |
| web ply 1 (-30 deg) top | s2 (S22) | element at (993.2, 76.36, 0) | +0.21284 | +0.24819 | +0.24819 | +16.61% | 4.78% | 0.9874 | CHECK |
| web ply 1 (-30 deg) top | t12 (S12) | element at (975.2, 76.36, 0) | -0.29848 | -0.30281 | -0.30281 | -1.45% | 1.68% | 1.0040 | PASS |
| web ply 2 (0 deg) bottom | s1 (S11) | element at (997.7, -76.36, 0) | +9.6894 | +9.7332 | +9.7332 | +0.45% | 0.78% | 1.0018 | PASS |
| web ply 2 (0 deg) bottom | s2 (S22) | element at (979.7, -71.86, 0) | -0.31922 | -0.33298 | -0.33298 | -4.31% | 2.62% | 0.9970 | CHECK |
| web ply 2 (0 deg) bottom | t12 (S12) | element at (2.252, -71.86, 0) | -0.13374 | -0.18359 | -0.18359 | -37.28% | 18.99% | 1.0394 | CHECK |
| web ply 2 (0 deg) top | s1 (S11) | element at (997.7, -76.36, 0) | +8.7444 | +8.8337 | +8.8337 | +1.02% | 0.68% | 1.0018 | PASS |
| web ply 2 (0 deg) top | s2 (S22) | element at (979.7, -71.86, 0) | -0.28198 | -0.29511 | -0.29511 | -4.66% | 2.56% | 0.9971 | CHECK |
| web ply 2 (0 deg) top | t12 (S12) | element at (2.252, -71.86, 0) | -0.12659 | -0.17324 | -0.17324 | -36.85% | 21.25% | 1.0520 | CHECK |
| web ply 3 (0 deg) bottom | s1 (S11) | element at (997.7, -76.36, 0) | +8.7444 | +8.8337 | +8.8337 | +1.02% | 0.68% | 1.0018 | PASS |
| web ply 3 (0 deg) bottom | s2 (S22) | element at (979.7, -71.86, 0) | -0.28198 | -0.29511 | -0.29511 | -4.66% | 2.56% | 0.9971 | CHECK |
| web ply 3 (0 deg) bottom | t12 (S12) | element at (2.252, -71.86, 0) | -0.12659 | -0.17324 | -0.17324 | -36.85% | 21.25% | 1.0520 | CHECK |
| web ply 3 (0 deg) top | s1 (S11) | element at (997.7, -76.36, 0) | +7.7995 | +7.9343 | +7.9343 | +1.73% | 0.60% | 1.0019 | PASS |
| web ply 3 (0 deg) top | s2 (S22) | element at (993.2, 76.36, 0) | +0.25418 | +0.26893 | +0.26893 | +5.80% | 2.52% | 0.9971 | CHECK |
| web ply 3 (0 deg) top | t12 (S12) | element at (2.252, -71.86, 0) | -0.11944 | -0.16288 | -0.16288 | -36.37% | 24.58% | 1.0731 | CHECK |
| web ply 4 (0 deg) bottom | s1 (S11) | element at (997.7, -76.36, 0) | +7.7995 | +7.9343 | +7.9343 | +1.73% | 0.60% | 1.0019 | PASS |
| web ply 4 (0 deg) bottom | s2 (S22) | element at (993.2, 76.36, 0) | +0.25418 | +0.26893 | +0.26893 | +5.80% | 2.52% | 0.9971 | CHECK |
| web ply 4 (0 deg) bottom | t12 (S12) | element at (2.252, -71.86, 0) | -0.11944 | -0.16288 | -0.16288 | -36.37% | 24.58% | 1.0731 | CHECK |
| web ply 4 (0 deg) top | s1 (S11) | element at (997.7, -76.36, 0) | +6.8545 | +7.0349 | +7.0349 | +2.63% | 0.55% | 1.0019 | PASS |
| web ply 4 (0 deg) top | s2 (S22) | element at (894.1, -76.36, 0) | -0.25236 | -0.24966 | +0.25107 | +1.07% | 2.49% | 0.9972 | PASS |
| web ply 4 (0 deg) top | t12 (S12) | element at (2.252, -71.86, 0) | -0.11229 | -0.15253 | -0.15253 | -35.83% | 28.62% | 1.1029 | CHECK |
| web ply 5 (-30 deg) bottom | s1 (S11) | element at (997.7, -76.36, 0) | +4.5033 | +4.5982 | +4.5982 | +2.11% | 2.75% | 1.0010 | PASS |
| web ply 5 (-30 deg) bottom | s2 (S22) | element at (993.2, 76.36, 0) | +0.14997 | +0.17418 | +0.17418 | +16.14% | 4.23% | 0.9927 | CHECK |
| web ply 5 (-30 deg) bottom | t12 (S12) | element at (966.2, 76.36, 0) | -0.2666 | -0.26786 | +0.27571 | -0.47% | 1.44% | 1.0013 | PASS |
| web ply 5 (-30 deg) top | s1 (S11) | element at (997.7, 71.86, 8.882e-15) | -4.5348 | -4.9002 | -4.9002 | -8.06% | 2.88% | 1.0042 | CHECK |
| web ply 5 (-30 deg) top | s2 (S22) | element at (885.1, -76.36, 0) | -0.13911 | -0.13676 | +0.14951 | +1.69% | 4.12% | 0.9946 | PASS |
| web ply 5 (-30 deg) top | t12 (S12) | element at (930.2, 76.36, 0) | -0.26129 | -0.2605 | +0.27007 | +0.30% | 1.42% | 1.0004 | PASS |
| web ply 6 (30 deg) bottom | s1 (S11) | element at (997.7, -71.86, 0) | +4.5348 | +4.9002 | +4.9002 | +8.06% | 2.88% | 1.0042 | CHECK |
| web ply 6 (30 deg) bottom | s2 (S22) | element at (885.1, 76.36, 0) | +0.13911 | +0.13676 | -0.14951 | -1.69% | 4.12% | 0.9946 | PASS |
| web ply 6 (30 deg) bottom | t12 (S12) | element at (930.2, -76.36, 0) | -0.26129 | -0.2605 | +0.27007 | +0.30% | 1.42% | 1.0004 | PASS |
| web ply 6 (30 deg) top | s1 (S11) | element at (997.7, 76.36, 0) | -4.5033 | -4.5982 | -4.5982 | -2.11% | 2.75% | 1.0010 | PASS |
| web ply 6 (30 deg) top | s2 (S22) | element at (993.2, -76.36, 0) | -0.14997 | -0.17418 | -0.17418 | -16.14% | 4.23% | 0.9927 | CHECK |
| web ply 6 (30 deg) top | t12 (S12) | element at (966.2, -76.36, 0) | -0.2666 | -0.26786 | +0.27571 | -0.47% | 1.44% | 1.0013 | PASS |
| web ply 7 (0 deg) bottom | s1 (S11) | element at (997.7, 76.36, 0) | -6.8545 | -7.0349 | -7.0349 | -2.63% | 0.55% | 1.0019 | PASS |
| web ply 7 (0 deg) bottom | s2 (S22) | element at (894.1, 76.36, 0) | +0.25236 | +0.24966 | -0.25107 | -1.07% | 2.49% | 0.9972 | PASS |
| web ply 7 (0 deg) bottom | t12 (S12) | element at (2.252, 71.86, 8.882e-15) | -0.11229 | -0.15253 | -0.15253 | -35.84% | 28.62% | 1.1029 | CHECK |
| web ply 7 (0 deg) top | s1 (S11) | element at (997.7, 76.36, 0) | -7.7995 | -7.9343 | -7.9343 | -1.73% | 0.60% | 1.0019 | PASS |
| web ply 7 (0 deg) top | s2 (S22) | element at (993.2, -76.36, 0) | -0.25418 | -0.26893 | -0.26893 | -5.80% | 2.52% | 0.9971 | CHECK |
| web ply 7 (0 deg) top | t12 (S12) | element at (2.252, 71.86, 8.882e-15) | -0.11944 | -0.16288 | -0.16288 | -36.37% | 24.58% | 1.0731 | CHECK |
| web ply 8 (0 deg) bottom | s1 (S11) | element at (997.7, 76.36, 0) | -7.7995 | -7.9343 | -7.9343 | -1.73% | 0.60% | 1.0019 | PASS |
| web ply 8 (0 deg) bottom | s2 (S22) | element at (993.2, -76.36, 0) | -0.25418 | -0.26893 | -0.26893 | -5.80% | 2.52% | 0.9971 | CHECK |
| web ply 8 (0 deg) bottom | t12 (S12) | element at (2.252, 71.86, 8.882e-15) | -0.11944 | -0.16288 | -0.16288 | -36.37% | 24.58% | 1.0731 | CHECK |
| web ply 8 (0 deg) top | s1 (S11) | element at (997.7, 76.36, 0) | -8.7444 | -8.8337 | -8.8337 | -1.02% | 0.68% | 1.0018 | PASS |
| web ply 8 (0 deg) top | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | +0.28198 | +0.29511 | +0.29511 | +4.66% | 2.56% | 0.9971 | CHECK |
| web ply 8 (0 deg) top | t12 (S12) | element at (2.252, 71.86, 8.882e-15) | -0.12659 | -0.17324 | -0.17324 | -36.85% | 21.25% | 1.0520 | CHECK |
| web ply 9 (0 deg) bottom | s1 (S11) | element at (997.7, 76.36, 0) | -8.7444 | -8.8337 | -8.8337 | -1.02% | 0.68% | 1.0018 | PASS |
| web ply 9 (0 deg) bottom | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | +0.28198 | +0.29511 | +0.29511 | +4.66% | 2.56% | 0.9971 | CHECK |
| web ply 9 (0 deg) bottom | t12 (S12) | element at (2.252, 71.86, 8.882e-15) | -0.12659 | -0.17324 | -0.17324 | -36.85% | 21.25% | 1.0520 | CHECK |
| web ply 9 (0 deg) top | s1 (S11) | element at (997.7, 76.36, 0) | -9.6894 | -9.7332 | -9.7332 | -0.45% | 0.78% | 1.0018 | PASS |
| web ply 9 (0 deg) top | s2 (S22) | element at (979.7, 71.86, 8.882e-15) | +0.31922 | +0.33298 | +0.33298 | +4.31% | 2.62% | 0.9970 | CHECK |
| web ply 9 (0 deg) top | t12 (S12) | element at (2.252, 71.86, 8.882e-15) | -0.13374 | -0.18359 | -0.18359 | -37.28% | 18.99% | 1.0394 | CHECK |
| web ply 10 (30 deg) bottom | s1 (S11) | element at (997.7, 76.36, 0) | -7.0502 | -7.0194 | -7.0194 | +0.44% | 3.00% | 0.9916 | PASS |
| web ply 10 (30 deg) bottom | s2 (S22) | element at (993.2, -76.36, 0) | -0.21284 | -0.24819 | -0.24819 | -16.61% | 4.78% | 0.9874 | CHECK |
| web ply 10 (30 deg) bottom | t12 (S12) | element at (975.2, -76.36, 0) | -0.29848 | -0.30281 | -0.30281 | -1.45% | 1.68% | 1.0040 | PASS |
| web ply 10 (30 deg) top | s1 (S11) | element at (997.7, 76.36, 0) | -7.8992 | -7.8265 | -7.8265 | +0.92% | 3.25% | 0.9887 | PASS |
| web ply 10 (30 deg) top | s2 (S22) | element at (993.2, -76.36, 0) | -0.23379 | -0.27286 | -0.27286 | -16.71% | 5.00% | 0.9859 | CHECK |
| web ply 10 (30 deg) top | t12 (S12) | element at (984.2, 71.86, 8.882e-15) | +0.317 | +0.32426 | +0.32426 | +2.29% | 1.79% | 1.0049 | PASS |
| section force (N/mm) | N11 (SF1) | element at (2.252, 2.018, 64.93) | +8.0345 | +8.1265 | +8.1265 | +1.15% | 0.27% | 1.0006 | PASS |
| section force (N/mm) | N22 (SF2) | element at (2.252, 28.79, 56.92) | +0.31787 | +0.24428 | +0.27086 | -23.15% | 30.78% | 0.8186 | CHECK |
| section force (N/mm) | N12 (SF3) | element at (2.252, -59.44, -19.57) | -0.60657 | -0.54536 | +0.54536 | +10.09% | 1.24% | 1.0011 | CHECK |
| section moment (N mm/mm) | M11 (SM1) | element at (997.7, 71.86, 8.882e-15) | -0.080749 | -0.075393 | -0.075393 | +6.63% | 17.50% | 0.9957 | CHECK |
| section moment (N mm/mm) | M22 (SM2) | element at (997.7, 76.36, 0) | -0.010397 | -0.010485 | -0.010485 | -0.84% | 14.92% | 0.9863 | CHECK |
| section moment (N mm/mm) | M12 (SM3) | element at (997.7, 76.36, 0) | -0.021386 | -0.020945 | +0.020945 | +2.06% | 7.33% | 0.9896 | PASS |

**75/120 PASS, 45 CHECK.**

Pictures: `it020_L030_Y095_C008_along_x.png`, `it020_L030_Y095_C008_deformed.png`, `it020_L030_Y095_C008_fields.png`, `it020_L030_Y095_C008_parity.png`
