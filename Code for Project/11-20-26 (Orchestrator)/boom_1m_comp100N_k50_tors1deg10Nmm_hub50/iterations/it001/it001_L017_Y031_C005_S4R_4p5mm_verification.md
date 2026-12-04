# Verification: it001_L017_Y031_C005, OpenSeesPy vs Abaqus S4R 4.5 mm

**Verdict: the two models agree.** Displacements, tangential rotations, membrane strains, section forces and flange ply stresses all match within 0.1-3%. The 37 CHECK lines are expected element differences (drilling rotation, small web stresses near the tip rigid end, root curvature). None of them points to a modelling error.

## Files
- OpenSees: `results\it001_L017_Y031_C005.npz` (ASDShellQ4, linear, tip load Fz = -100 N on rigid end xL, x0 clamped)
- Abaqus: `it001_L017_Y031_C005_S4R_4p5mm_odb.npz` (Abaqus/Standard 2026, step Load, 2 frames, S4R, 4.5 mm mesh)
- Tool output (same folder): `it001_L017_Y031_C005_comparison.md` / `.json`, `_deformed.png`, `_fields.png`, `_parity.png`, `_along_x.png`

## Matching
- Abaqus axes = global (x, y, z) in columns [0, 1, 2]. Node pairing max distance 3.0e-5 mm, element centroids 2.4e-5 mm, element size 4.5 mm: **same mesh** (22746 nodes, 22644 elements in both).
- Both reference points paired (distances 4.6e-23 and 1e-12 mm).
- Laminates: flange [0]5 (21756 facets), web doubled [0]10 (888 facets). 30 Abaqus section points paired with plies.

## Key values
| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| max uz (tip, x = 1000) [mm] | -2.2833 | -2.2864 | -0.14% | PASS |
| max abs(u) [mm] | 2.2885 | 2.2916 | +0.14% | PASS |
| rigid end xL uz [mm] | -2.2833 | -2.2864 | -0.14% | PASS |
| rigid end xL ry [rad] | 0.0024031 | 0.0024043 | +0.05% | PASS |
| rigid end x0 (all DOF) | 0 | 0 | - | PASS |
| ux peak [mm] | -0.15465 | -0.15474 | -0.06% | PASS |
| kyy (SK1) peak [1/mm] | -6.891e-4 | -6.918e-4 | -0.39% | PASS |
| kxx (SK2) peak, root x = 2.25 [1/mm] | -3.447e-4 | -3.626e-4 | -5.17% | CHECK (support) |
| kxy (SK3) peak, web x = 975 [1/mm] | 3.195e-4 | 3.277e-4 | +2.57% (rel RMS 19%) | CHECK (web near xL) |
| flange ply 5 top s1, x = 2.25 at the top crown [MPa] | 57.635 | 57.700 | +0.11% | PASS |
| flange ply 1 bottom s1 [MPa] | 56.869 | 57.060 | +0.34% | PASS |
| flange ply 5 top s2 [MPa] | 0.7253 | 0.7227 | -0.36% | PASS |
| flange ply 5 top t12, (6.8, -50.7, -5.0) [MPa] | -3.203 | -3.212 | -0.27% | PASS |
| web ply 10 top s1, root [MPa] | 9.222 | 9.184 | -0.42% | PASS |
| web s2 / t12 peaks, x = 975-980 [MPa] | 0.279 / 0.313 | 0.290 / 0.321 | -3.7% / -2.6% | CHECK (small, near xL) |
| N11 (SF1) [N/mm] | 9.6276 | 9.6288 | +0.01% | PASS |
| N12 (SF3) [N/mm] | -0.5590 | -0.5620 | -0.53% | PASS |
| M11 (SM1) [N mm/mm] | 0.18828 | 0.18750 | -0.42% | PASS |
| M22 / M12 web near xL [N mm/mm] | 0.00571 / 0.00639 | 0.00592 / 0.00656 | +3.7% / +2.6% | CHECK (small) |
| load factor | 1 (linear) | 1 (linear) | - | no load path |

## CHECK lines and judgment
1. **rz** (rel RMS 37.7%, scale 0.81, peak diff -2.65% at the root). Expected. rz is a small component here (rms 1.5e-4 against a total rotation rms of 2.5e-3). Taking each node's rotation apart along its own shell normal gives these results: the **tangential (bending) rotation agrees to 1.39%** (scale 1.004), and the **drilling rotation** (about the normal) differs by 5.5%. ASDShellQ4 has a real drilling stiffness, while the S4R drilling rotation comes only from the element formulation. The rz difference is largest where the shell normal is 45-70 deg from z, i.e. where global rz contains most of the drilling rotation. It is spread along the whole length, which fits an element-formulation effect rather than a BC or load error.
2. **kxx** (-5.2% at x = 2.25, rel RMS 8%, scale 1.02). The peak is in the first element row at the clamped rigid end. That is discretization at the support (S4R reduced integration vs ASDShellQ4 with -noeas), and kyy, which carries the bending, agrees to 0.4%.
3. **kxy, M12, web t12** (+2.6% at the peak, rel RMS 10-19%, scale 0.96-1.03). Peaks at x = 975 on the web, next to the tip rigid end. Scale is near 1, not -1 or 2, so this is not a sign or tensor/engineering twist error. The values are small (web t12 0.31 MPa vs flange t12 3.2 MPa).
4. **web s2, M22** (-3.7% at the peak, rel RMS 17%, scale 1.06). Peak at x = 980 near the tip rigid end. Magnitudes are about 1% of the flange s1. Web s1, which is the stress that matters in the web, agrees to 0.4% (RMS 4.7%). This is a local discretization effect at the rigid end. Sign and ply order are right: web plies 1-5 and 6-10 are mirrored correctly with the right sign.
5. The rigid end x0 / xL rows that show huge % values are PASS (~0). The tool divides by an OpenSees value that is exactly 0, so the % column is meaningless there (a cosmetic issue in compare_results.py, not changed).
6. **CHECK lines in `it001_L017_Y031_C005_S4R_4p5mm_results.txt`** (s1 Abaqus 9.18 vs OpenSees 57.6, s2, t12): these come from the Abaqus script's own summary, not from this comparison. It compares "section point 30" in Abaqus, which only the 10-ply web has (web top, 9.18 MPa = web ply 10 top here), against the OpenSees top-ply top over all facets, which is the flange (57.6 MPa). Point by point, the flange top ply gives 57.635 vs 57.700 (+0.11%). This is a defect in that summary, not a disagreement between the models.

## Pictures
- `it001_L017_Y031_C005_deformed.png`: deformed shapes (x44). The Abaqus outline lies on the OpenSees one (hidden under it).
- `it001_L017_Y031_C005_fields.png`: abs(u), kyy and top-ply s1 maps look the same. The abs(u) difference is at most 0.003 mm (about 0.14%, growing smoothly toward the tip). The kyy and s1 differences are only spots at the two rigid ends.
- `it001_L017_Y031_C005_parity.png`: displacement and ply-stress points lie on the line. Curvature points scatter a little around the line, mostly kyy/kxy near the ends.
- `it001_L017_Y031_C005_along_x.png`: uz, kyy and s1 along x at (y, z) = (48.2, 11.1) overlap. The kyy element-to-element oscillation near both ends is the same in both codes.

## Not compared / open
- Linear static run only: no load path (no Riks or nonlinear steps). The axial and torsion cases (`_axial100N.npz`, `_torsion.npz`) were not checked against Abaqus here.
- To settle the remaining local CHECKs at the rigid ends, run both models at 2.25 mm. The root kxx and the web s2/t12/kxy differences near xL should shrink. Not needed to accept this result.
