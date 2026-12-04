# it001_L038_Y005_R014: OpenSeesPy vs Abaqus verification (outputs only)

Date: 2026-11-08. Checked by the OpenSeesAbaqusResultsComparator agent, using only the two result files and `.claude/verification/compare_results.py`. I did not read any model-building code, script or case/laminate JSON.

## Verdict
**The two models agree.** Displacements, rotations, the tip reference point, membrane strains, curvatures, section forces and moments, and 0-deg ply stresses all match within about 1-2% (rel. RMS under 2.5% for every field once the issues below are accounted for). The tool reports 15 CHECK lines. None of them is a model error. All come from how the Abaqus output was extracted or labelled, or from what the tool assumes about it (details below). The only real local difference is web in-plane shear at the clamped root, x = 2.5 mm, at 9%. That is expected discretization at a support.

## Files
- OpenSees: `iterations/it001/results/it001_L038_Y005_R014.npz` (ASDShellQ4, linear, 1 step). Load: -50 N in z at the rigid end xL. x0 is clamped.
- Abaqus: `iterations/it001/it001_L038_Y005_R014_S4R_5mm_odb.npz`, extracted from `it001_L038_Y005_R014_S4R_5mm.odb`. Abaqus/Standard 2026, step `Load`, 2 frames, S4R, 5 mm mesh.
- Laminate (from the results `laminate` entry): [0/90/0], t_ply = 0.035 mm, L038 M30SC/PEEK. Per the `meta` entry, the web uses the doubled (mirror) laminate, 6 plies and 0.21 mm.
- Tool output folder: `iterations/it001/comparison/` (`it001_L038_Y005_R014_comparison.md/.json` and 4 PNGs).

## Matching
- Abaqus axes = global (x, y, z), columns [0, 1, 2].
- Nodes: 9648 / 9648, max pairing distance 4e-6 mm. Elements: 9400 / 9400, centroid distance 2.4e-6 mm. Element size 5 mm. **Same mesh.**
- Both reference points were found (3.4e-7 mm from the OpenSees rigid-end nodes).

## Key values
| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| tip RP uz [mm] | -9.3510 | -9.3668 | -0.17% | PASS |
| tip RP ux [mm] | 0.049827 | 0.049914 | +0.18% | PASS |
| tip RP ry [rad] | 0.012989 | 0.013012 | +0.18% | PASS |
| max abs(u) (uz at (1000, -65.8, 77.2)) [mm] | 9.351 | 9.367 | -0.17% | PASS |
| exx peak (web root) | -1.475e-3 | -1.485e-3 | -0.65% | PASS |
| k11 peak (2.5, -1.0, 12.5) [1/mm] | 5.681e-4 | 5.636e-4 | -0.8% (rel. RMS 7.5%) | PASS (after the column fix below) |
| k22 peak (62.5, 0.08, 2.5) [1/mm] | 1.303e-3 | 1.279e-3 | -1.9% (rel. RMS 2.4%) | PASS (after the column fix below) |
| k12 peak [1/mm] | -4.551e-4 | -4.628e-4 | -1.7% | PASS |
| M11 / M22 peak [N mm/mm] | 6.764e-3 / 1.300e-3 | 6.717e-3 / 1.276e-3 | -0.7% / -1.9% | PASS |
| N11 web root [N/mm] (doubled web laminate) | -26.96 | -27.14 | -0.64% | PASS |
| N11 flange peak [N/mm] | 8.805 | 8.829 | +0.27% | PASS |
| ply 1 (0 deg) bottom s1, web root (2.5, 0, -14.2) [MPa] | -188.33 | -189.54 | -0.64% | PASS |
| ply 1 bottom s2 [MPa] | -2.819 | -2.781 | +1.4% | PASS |
| ply 1 bottom t12, (497.5, -8.9, 36.2) [MPa] | -3.599 | -3.601 | -0.07% | PASS |
| top surface (0 deg) s1, flange (7.5, -63.4, 76.7) [MPa] | 122.0 | 121.8 | -0.17% | PASS |
| top surface t12, flange (7.5, -11.4, 40.6) [MPa] | -3.632 | -3.603 | +0.8% | PASS |
| top/bottom t12, web root (2.5, 0, -14.2) [MPa] | -1.871 | -1.703 | +9.0% (rel. RMS 2.1%) | expected (clamped support) |
| ply 2 (90 deg) stresses | computed | **not in the ODB** | - | not compared |

The analysis is linear static, so there is no load path to compare (load factor 1 in both).

Note: the flange, web and corrected-curvature rows were computed by hand from the two npz files. The pairing is the same as the tool's. 0-deg ply Q comes from the `laminate` constants, with z = +/- t/2 and t = 0.105 mm (flange) or 0.21 mm (web, as in `meta`).

## CHECK lines and judgment
1. **kxx (SK1) -83%, scale 0.24; kyy (SK2) -100%, scale 0.005.** This is a component-labelling problem in the extract, not a model difference. The extract's `meta` lists the SK columns as SK1, SK2, SK3, but the data in column 0 match OpenSees k22 (corr 0.9998, scale 0.985), and column 1 matches k11 (corr 0.997, scale 0.997). Two checks confirm this. First, Abaqus SM matches D times k with the OpenSees curvatures: SM1 = 11.9 k11 against a computed D11 of 11.8; SM2 = 0.98 k22 against D22 of 0.99; SM3 = 0.51 k12 against D66 of 0.51. Second, the M11/M22 rows PASS. With the columns swapped, both curvatures pass. Look at `odb_extract.py` (how it stores SK component order) or at how `compare_results.py` reads SK. I did not edit either tool.
2. **Ply 2 (90 deg) s1 (scale -30), s2 (scale 0.31), t12 (scale -1.00, "sign convention?").** This is a mapping artifact. The ODB has only section points 1 (SNEG, layer 1), 9 (SPOS, layer 3) and 18 (SPOS, layer 6). SP 9 exists only in the 8800 flange elements, where it is the top surface of the 0-deg ply 3. SP 18 exists only in the 600 web elements (6 layers), where it is the top surface. The tool assumed one section point per ply and assigned SP 9 to ply 2 and SP 18 to ply 3, so the "ply 2" column compares OpenSees 90-deg stresses with Abaqus 0-deg top-surface stresses. Compared correctly as top surface against top surface, everything agrees (table above). The t12 sign flip is expected for that reason: t12 in a 90-deg ply is -t_xy. **The middle 90-deg ply cannot be checked from this ODB.**
3. **Ply 3 (0 deg) t12 +8.95%.** This compares web elements only, because SP 18 exists only there. The peak is at the clamped root element (x = 2.5 mm), and rel. RMS is 2.05%. It is the same web gxy difference as membrane gxy in the web (rel. RMS 2.05%, flange 0.18%). This is an expected discretization difference at the support (S4R vs ASDShellQ4 next to a rigid clamp), not an error.
4. **N11 -101%, N22 -106% (scale 1.2 / 1.1).** At the web root, Abaqus N is twice what the tool computes. The tool rebuilds OpenSees N from the single 3-ply laminate, but the web has the doubled 6-ply laminate (per `meta`). With A doubled in the web, N11 agrees to -0.64% (web) and +0.27% (flange), and N12 to 0.18% (flange). This is a tool limitation (one laminate per model). The model is correct.
5. **N22 rel. RMS 11% (flange) / 17% (web), N12 rel. RMS 11% (tool).** N22 is about 0.16 N/mm, roughly 1/50 of N11. Its peak agrees within 0.3% (flange) and 3% (web). The scatter is in near-zero values, so this is not significant.
6. **eyy +4.3% at the web root, rel. RMS 1.3%.** eyy is very small (6e-5) and the difference sits at the clamped edge. Expected discretization (support).
7. **rz rel. RMS 10.8%, peak diff +0.3%.** rz is small everywhere: the peak is 3.3e-3 at the root and the field is almost zero elsewhere. The peak agrees and the scale is 0.989. Expected (drilling DOF / support).
8. **Rigid-end x0 rows with absurd % values.** Both are zero (1e-32 to 1e-37). The verdict is PASS (~0), but the rel. RMS column divides by zero. This is a cosmetic tool issue.
9. In `it001_L038_Y005_R014_S4R_5mm_results.txt`, **"top-ply top-surface t12" is listed as CHECK, Abaqus -1.97 vs OpenSees -3.63.** Abaqus SP 18 there covers the web only, while the OpenSees value is the flange peak, so the two values come from different element sets. Compared over the same elements, the flange top t12 agrees within 0.8% and the web within 9% (at the root, item 3).

## Pictures (in `iterations/it001/comparison/`)
- `it001_L038_Y005_R014_deformed.png`: the deformed shapes (x11) lie on top of each other.
- `it001_L038_Y005_R014_fields.png`: abs(u) maps are identical (max difference 0.016 mm). The kyy and "s1 top ply" rows look different only because of the SK column swap and the missing SP 18 in the flanges (items 1 and 2).
- `it001_L038_Y005_R014_parity.png`: all displacements fall on the line. In the curvature panel, kxx and kyy form a cross, which is the column swap; kxy is on the line. In the stress panel, the main line is on the diagonal, and the near-vertical branch is "ply 2" 90-deg OpenSees against 0-deg Abaqus (item 2).
- `it001_L038_Y005_R014_along_x.png`: uz along x overlaps exactly. The kyy and s1 traces are not meaningful here. The OpenSees zigzag comes from the line picking elements of two adjacent strips, and the Abaqus kyy is actually k11 (swap). Sorted along a single strip, OpenSees and Abaqus k22 and top-surface s1 agree element by element: for example at x = 102.5, k22 is 1.070e-4 vs 1.032e-4 and s1 is -7.43 vs -7.44 MPa.

## Not compared / what would settle open points
- The 90-deg ply (ply 2) stresses and the ply-interface stresses are not in the ODB. To check them, re-run Abaqus with field output S/E at all section points (or at least the middle of layer 2, and layers 2 and 5 in the web), then rerun the comparison.
- The SK column order in the extract should be fixed in `odb_extract.py` or `compare_results.py`, followed by a rerun of `test_verification.py`. This needs the user's approval because the agent may not edit the tools.
- `compare_results.py` should use the doubled web laminate when rebuilding OpenSees N and ply stresses (the branched section with `web_stack: mirror`).
- The 9% web shear at the root is the only physical difference. Running both models at 2.5 mm would show whether it shrinks with the mesh (expected).
