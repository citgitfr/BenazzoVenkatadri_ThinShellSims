# Verification it001_L028_Y001_M008: OpenSeesPy vs Abaqus S4R 2.2 mm

**Verdict: AGREE** (outputs only; model-building code, scripts and case JSONs not read)

## Files
- OpenSees: `results/it001_L028_Y001_M008.npz` (base case; tip deflection uz = -4.53 mm, bending about y; not the axial50N or torsion variants)
- Abaqus: `it001_L028_Y001_M008_S4R_2p2mm_odb.npz` (from `it001_L028_Y001_M008_S4R_2p2mm.odb`, step Load, Abaqus/Standard 2026, 2 frames, S4R)
- Tool: `.claude/verification/compare_results.py`, default tol 3 % (not changed)
- Full tables: `it001_L028_Y001_M008_S4R_2p2mm_comparison.md` / `.json`

## Matching
- Abaqus axis order (x, y, z) = columns [0, 1, 2] (identity).
- 52896 shell nodes / 52780 elements on both sides (the 2 extra OpenSees points are the rigid-end nodes); max node pairing distance 3.0e-5 mm, element centroids 2.4e-5 mm, element size 2.2 mm: **same mesh**.
- Both reference points found (x0 at 5.6e-31 mm, xL at 1.1e-12 mm from the OpenSees rigid-end nodes).
- Laminates: flange [0/0/0] (50960 facets), web doubled [0/0/0/0/0/0] (1820 facets); 18 Abaqus section points paired as (layer, bottom/mid/top).

## Key values (final frame)
| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| max uz (tip, x = 1000) [mm] | -4.5315 | -4.5335 | -0.04 % | PASS |
| max |u| [mm] | 4.5357 | 4.5376 | +0.04 % | PASS |
| ux peak [mm] | -0.19451 | -0.19457 | -0.03 % | PASS |
| rigid end xL uz [mm] | -4.5315 | -4.5335 | -0.04 % | PASS |
| rigid end xL ry [rad] | 0.0050471 | 0.0050486 | +0.03 % | PASS |
| rigid end x0 (clamped) | 0 | ~1e-31 | - | PASS (~0) |
| kxx peak (root, x = 1.1) [1/mm] | -0.0011067 | -0.0011396 | -2.97 % | PASS |
| kyy peak (x = 208) [1/mm] | 0.0022201 | 0.0022286 | +0.38 % | PASS |
| kxy peak (web, x = 977) [1/mm] | -0.0010542 | -0.0010634 | -0.88 % | PASS |
| s1 flange ply 3 top (root, x = 1.1) [MPa] | 135.26 | 135.26 | 0.00 % | PASS |
| s2 flange ply 3 top (x = 996.7) [MPa] | -1.0805 | -1.1433 | -5.8 % | CHECK (see below) |
| t12 flange ply 3 top (x = 7.7) [MPa] | 3.9872 | 3.9835 | -0.09 % | PASS |
| s1 web ply 6 top (root) [MPa] | 25.167 | 24.975 | -0.76 % | PASS |
| N11 [N/mm] | 13.031 | 13.036 | +0.04 % | PASS |
| M11 [N mm/mm] | 0.18498 | 0.18357 | -0.76 % | PASS |
| M22 [N mm/mm] | 0.0018902 | 0.0020187 | +6.8 % | CHECK (see below) |

Least-squares scale Abaqus/OpenSees is 1.000-1.004 for every displacement, strain, curvature, ply-stress and section-force field (1.012-1.038 only for the tiny web s2/t12/M12 fields). No scale near -1, 2 or 0.5: no sign-convention, ply-side or engineering/tensor-shear problem. Static analysis, single load step: no load path to compare.

74/83 PASS, 9 CHECK.

## CHECK lines and judgment
1. **rotation rz** (peak at x = 4.4, flange; -8.6e-4 vs -6.9e-4, rel. RMS 27 %, scale 0.90): **expected**. rz is a small secondary component here (8 % of max ry, 4 % of max rx) and on the curved flanges it is mostly the shell drilling rotation, which S4R (penalty) and ASDShellQ4 define differently. Split into the shell frame: the in-surface (bending) rotation agrees to 0.4 % rel. RMS over all nodes; the drilling component to 3.3 %. The rz scatter is the same along the whole length (rel. RMS 24-26 % from x = 20 to 980), so not a BC or load problem; displacements and curvatures, which depend on the physical rotations, agree.
2. **flange ply 3 top s2** (-5.8 % at x = 996.7, next to the tip rigid end; 1.1 MPa against s1 = 135 MPa; rel. RMS 0.8 %): **expected**, local transverse stress at the rigid end (discretization). Ply 1 and 2 s2 pass.
3. **web plies 1, 5, 6 s2 bottom/top (6 lines) and M22** (+/-6.8 % at x = 3.3 at the root, web; 0.26 MPa vs web s1 = 25 MPa; M22 = 0.002 vs M11 = 0.18; field scale 1.004-1.038): **expected**, small secondary transverse field at the clamped end; whole-field rel. RMS of M22 is 1.9 %.

None of the CHECKs looks like a modelling error.

## Notes
- The Abaqus run's own `it001_L028_Y001_M008_S4R_2p2mm_results.txt` prints CHECK lines for the top-ply stresses (s1: Abaqus 24.975 vs OpenSees 135.26). Its "section point 18" exists only on the 6-ply web (web ply 6 top), while the OpenSees value it is compared against is the flange top-ply peak. Paired correctly (this comparison), web ply 6 top s1 is 24.975 vs 25.167 (-0.76 %) and the flange top ply s1 is 135.26 vs 135.26. So that CHECK comes from how the self-check picks section points. It is not a model difference. The Abaqus script that writes that check was not read; whoever maintains it should look at the section-point choice for mixed flange/web sections.
- Cosmetic tool issue: in `compare_results.py`, the rel. RMS column shows huge percentages (e.g. 2e+270 %) for the clamped rigid end x0, where the OpenSees value is exactly 0. The verdict (PASS ~0) is correct. The tool was not edited.
- Not compared: load path (static run), the axial50N and torsion load cases (separate OpenSees results; no Abaqus runs given for them).

## Pictures
- `it001_L028_Y001_M008_S4R_2p2mm_deformed.png`: deformed shapes (x22) are on top of each other (the Abaqus dotted line is hidden under the OpenSees one).
- `it001_L028_Y001_M008_S4R_2p2mm_fields.png`: |u|, kyy and top-ply s1 maps look the same. The |u| difference is at most 0.002 mm and grows smoothly toward the tip. The kyy and s1 differences are near zero, with small spots only at the ends.
- `it001_L028_Y001_M008_S4R_2p2mm_parity.png`: displacements, curvatures and ply stresses all lie on the line. There is slight scatter in kyy/kxy around +/-0.001.
- `it001_L028_Y001_M008_S4R_2p2mm_along_x.png`: uz, kyy and s1 along x at (y, z) = (27.2, 7.9) overlap over the whole length, including the root peak.
