# it019_L028_Y001_R014: OpenSeesPy vs Abaqus S4R (5 mm) verification

**Verdict: AGREE.** All displacement, rotation, rigid-end, strain, curvature, flange ply stress and section-moment checks agree within 3% at the peak. The 27 CHECK lines are all small secondary quantities (web s2, web t12, web N22/N12, global rz). Their differences sit in the elements next to the clamped end and the loaded rigid end; they are not sign or factor errors.

## Files
- OpenSees: `results/it019_L028_Y001_R014.npz` (ASDShellQ4, linear, clamped rigid end x0, Fz = -50 N on rigid end xL; 9400 quads, 5 mm)
- Abaqus: `it019_L028_Y001_R014_S4R_5mm_odb.npz` (step Load, Abaqus/Standard 2026, 2 frames, S4R 5 mm). `it019_L028_Y001_R014_S4R_5mm_results.txt` was also read.
- Tool output: `verification_S4R_5mm/` (`it019_L028_Y001_R014_comparison.md/.json` + 4 PNGs), from `.claude/verification/compare_results.py` at the default tol of 3%

## Matching
- Abaqus axis order [0,1,2], i.e. the same global x, y, z axes. Both models have 9648 nodes and 9400 elements. The largest node-pairing distance is 4e-6 mm and the largest centroid-pairing distance is 2.4e-6 mm. Elements are 5 mm, so the two models use the **same mesh**.
- Both rigid-end reference points were found (3.4e-7 mm from the OpenSees nodes).
- Laminates: flange [0/0/0] (8800 facets), web [0/0/0/0/0/0] doubled (600 facets). 18 Abaqus section points were paired with ply bottom/mid/top.

## Key values (final frame)
| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| max uz (tip, x=1000) [mm] | -3.3524 | -3.3575 | -0.15% | PASS |
| max abs(u) [mm] | 3.3586 | 3.3638 | +0.15% | PASS |
| rigid end xL ux / uz [mm] | 0.013985 / -3.3524 | 0.014008 / -3.3575 | +0.17% / -0.15% | PASS |
| rigid end xL ry [rad] | 0.0036454 | 0.0036515 | +0.17% | PASS |
| rigid end x0 (clamped) | 0 | ~1e-32 | - | PASS |
| peak kyy (SK1) [1/mm] | 2.1067e-3 | 2.0793e-3 | -1.30% | PASS |
| peak kxx (SK2) [1/mm] | 4.782e-4 | 4.740e-4 | -0.89% | PASS |
| peak kxy (SK3) [1/mm] | -5.111e-4 | -5.038e-4 | +1.42% | PASS |
| web s1, all plies, root (x=2.5, z=-14.2) [MPa] | -144.53 | -146.47 | -1.35% | PASS |
| flange ply 1 bottom s1, root [MPa] | 86.10 | 85.78 | -0.37% | PASS |
| flange t12, x=500 [MPa] | -3.534 | -3.538 | -0.10% | PASS |
| flange s2 peak (ply 3 top) [MPa] | 0.7258 | 0.7171 | -1.20% | PASS |
| web s2 peak, root (x=2.5, z=-8.5) [MPa] | -0.637 | -0.687 | -7.97% (RMS 8.2%) | CHECK, expected |
| web t12 peak, root [MPa] | -2.120 | -1.939 | +8.54% (RMS 2.7%) | CHECK, expected |
| N11 / M11 / M22 peak | -30.35 / 0.01433 / 0.001391 | -30.76 / 0.01421 / 0.001373 | -1.35 / -0.88 / -1.30% | PASS |
| load factor | linear, 1 step | 1 frame | - | n/a |

## CHECK lines and judgment
1. **rotation rz**: the peak agrees (-0.90%), but the relative RMS is 11.1%. By x band, the RMS of the difference is 1.3e-4 at x<20 and x>980, 6e-5 within 100 mm of each end, and only 7.1e-6 for 100<x<900 (about 2.5% of the local RMS). The difference therefore comes from the clamped end and the rigid load end, where the drilling rotation and the in-plane rotation at the rigid coupling are handled differently by S4R and ASDShellQ4. Expected discretization difference.
2. **web plies 1-6, s2 (S22) and N22 (SF2)**: -7.97% at the support element (x=2.5). The scale is 0.98-0.99 and the relative RMS 8.2% / 6.4% is still under the 9% limit. s2 is less than 0.5% of the web s1, and it is the transverse stress next to the clamp. Expected; it is not a sign or ply-order error, since all six plies give the same values and s1 matches.
3. **web plies 1-6, t12 (S12) and N12 (SF3)**: +8.5% at the support element, with relative RMS 2.7% / 0.7% and scale 0.994-1.0006. This is clamp-local shear. Expected.
4. **The summary in `_results.txt` ("top-ply top-surface stress, section point 18")**: s2 is -0.687 against +0.726 and t12 is -2.21 against -3.53. This is not a model difference. Section point 18 exists only in the 6-ply web in Abaqus, so on the Abaqus side the summary takes the web peak, while on the OpenSees side it takes the model-wide peak (in the flange). Paired point by point, the flange values agree within 1.2% (s2) and 0.2% (t12). This is a limitation of the summary, not an error in either model.
5. **Tool cosmetic issue**: for the clamped end x0, the "rel. RMS" column prints astronomically large percentages because it divides by a zero OpenSees value. The verdict is correctly PASS (~0). This is a display bug in compare_results.py. I did not edit the tool.

## Pictures (in `verification_S4R_5mm/`)
- `it019_L028_Y001_R014_deformed.png`: the deformed shapes (x30) overlap completely; the cantilever tip bends down.
- `it019_L028_Y001_R014_fields.png`: the abs(u), kyy and top-ply s1 maps look the same. The abs(u) difference is at most 0.006 mm, and the kyy and s1 differences are confined to the fold lines and the root.
- `it019_L028_Y001_R014_parity.png`: displacement, curvature and ply-stress points lie on the 1:1 line. kxy shows slight scatter near zero.
- `it019_L028_Y001_R014_along_x.png`: uz, kyy and s1 along x at (y,z)=(10.1,38.4) overlap, including the element-to-element oscillation.

## Not compared and open questions
- The load path is not compared because both runs are linear static.
- The web s2/t12 and rz differences at the ends would be settled by running both models at 2.5 mm near the ends. This is not needed for the stiffness and stress results of this design.
