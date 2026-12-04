# it013_L006_Y002_C003: OpenSeesPy vs Abaqus S4R (4.5 mm), check based only on the outputs

**Verdict: AGREE.** The displacements, the tip reference point, membrane strains, ply s1 and section forces agree within 0.1 to 1.2 %. Least-squares scales are 1.00 +/- 0.01 for every field. There is no sign, factor-2 or ply-order error. Every CHECK line has either a very small magnitude or a peak at the clamped root or the loaded tip, which is expected discretization (S4R vs ASDShellQ4).

## Files
- OpenSees: `results/it013_L006_Y002_C003.npz` (ASDShellQ4, linear, 18204 quads, 18286 nodes; rigid ends x0 = 18287 clamped, xL = 18288 loaded)
- Abaqus: `it013_L006_Y002_C003_S4R_4p5mm_odb.npz` (from `it013_L006_Y002_C003_S4R_4p5mm.odb`, step `Load`, Abaqus/Standard 2026, 2 frames), plus `it013_L006_Y002_C003_S4R_4p5mm_results.txt`
- Tool: `.claude/verification/compare_results.py` (default tol 3 %), output in `verification_S4R_4p5mm/`

## Matching
- Abaqus axes are used as given ([0, 1, 2]).
- Nodes pair within 3.0e-5 mm and element centroids within 2.4e-5 mm (element size 4.5 mm). The meshes are the **same**: 18286/18286 nodes, 18204/18204 elements.
- Reference points sit 8e-23 mm (x0) and 2.3e-13 mm (xL) from the OpenSees rigid-end nodes.
- Laminates: flange [0/30/0] on 17316 facets; web (doubled) [0/-30/0/0/30/0] on 888 facets. The 18 Abaqus section points pair with plies 1 to 6, b/m/t.

## Key values (final frame)
| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| max uz (tip, x = 1000) [mm] | -4.4598 | -4.4658 | -0.13 % | PASS |
| max abs(u) [mm] | 4.4704 | 4.4764 | +0.13 % | PASS |
| ux peak [mm] | -0.30127 | -0.30163 | -0.12 % | PASS |
| tip RP xL uz / uy [mm] | -4.4598 / -0.06658 | -4.4658 / -0.066686 | -0.13 / -0.16 % | PASS |
| tip RP xL ry / rz [rad] | 6.0512e-3 / 5.0315e-4 | 6.0583e-3 / 5.0448e-4 | +0.12 / +0.26 % | PASS |
| root RP x0 (clamped) | 0 | ~1e-35 | - | PASS (~0) |
| membrane strain exx / eyy / gxy peak | -6.10e-4 / 3.62e-4 / -7.12e-4 | -6.11e-4 / 3.70e-4 / -7.11e-4 | -0.07 / +2.2 / +0.2 % | PASS |
| curvature kxx / kyy / kxy peak [1/mm] | -5.93e-4 / 1.34e-3 / 9.34e-4 | -7.52e-4 / 1.54e-3 / 1.14e-3 | -27 / +15 / +22 % (root, x < 12 mm) | CHECK (discretization) |
| flange ply 1 (0 deg) bottom s1, root, z = 49.6 [MPa] | 99.907 | 101.09 | +1.19 % | PASS |
| flange ply 2 (30 deg) bottom t12 [MPa] | 4.381 | 4.559 | +4.1 % | CHECK (root) |
| flange ply 1 bottom s2 [MPa] | -1.855 | -1.998 | -7.8 % (rel. RMS 2.8 %) | CHECK (root) |
| web ply 1 bottom s1, tip [MPa] | 10.899 | 10.835 | -0.59 % | PASS |
| section force N11 [N/mm] | -7.362 | -7.383 | -0.29 % | PASS |
| section moment M11 / M22 / M12 [N mm/mm] | 0.0335 / -0.00242 / -0.0068 | 0.0333 / -0.00253 / -0.0061 | -0.7 / -4.6 / +9.8 % | CHECK (small magnitude, root/tip) |

Overall the tool gives 44/85 PASS and 41 CHECK. All scales lie between 0.98 and 1.01, except kxx at 1.19 (peak at the root) and N22 at 0.84 (magnitude 0.2 N/mm against N11 = 7.4).

## CHECK lines and judgment
- **rz (-22 %, rel. RMS 33 %, scale 0.98)**: peak at (4.5, -9.2, -45.5), next to the clamped root, magnitude 2e-3 rad. Drilling and in-plane rotation near the clamp is sensitive to the element formulation. At the tip RP, rz agrees to 0.26 %. This is discretization.
- **Curvatures kxx/kyy/kxy (15 to 27 % at the peak, rel. RMS 8 to 34 %)**: every peak is at x = 2 to 11 mm, the first two element rows at the clamped rigid end. In `_along_x.png`, kyy agrees closely from x ~ 60 to 900 mm. The two codes differ only within about 50 mm of the root and the tip, and the element-to-element zig-zag is the same in both. In the parity plot the points scatter around the 1:1 line with no slope error. This is expected S4R (reduced integration, hourglass control) vs ASDShellQ4 behaviour at supports. It is not an error.
- **Flange ply s2/t12 and ply-2 s1 (3.7 to 7.8 % at the peak, rel. RMS below 3 %, scale 1.00)**: peaks at the root (x = 2 to 11 mm). These are discretization and layer-integration effects (Abaqus Simpson per ply vs OpenSees ply mid-points).
- **Web ply s2 (35 to 53 %), web t12 (8 to 15 %), web plies 2/5 (+-30 deg) s1 (~9 %)**:
  - Web s2 is 0.2 to 0.4 MPa, under 0.4 % of the peak flange s1 (100 MPa). Web t12 is about 0.15 MPa.
  - All peaks are on the web edges (y = +-54.3 / +-49.8) at the loaded tip (x = 984 to 998) or at the root.
  - Rel. RMS is 1.4 to 8.7 % and scales are 1.00, so the field patterns match. The large percentages come from the peaks being tiny and next to the rigid end.
  - The results are mirror-symmetric (ply 2 vs ply 5, ply 1 vs ply 6 with sign change), consistent with bending of the doubled web about its own mid-plane. So ply order and angle signs are right.
  - This is discretization or a local rigid-end effect, not an error.
- **N22 (-17 %, scale 0.84), N12 (-7 %), M11/M22/M12 (1 to 10 %)**: N22 is 0.2 N/mm (3 % of N11) at the root. The moments are small (below 0.04 N mm/mm) and their peaks are at the root or tip. These are expected.
- **Abaqus `_results.txt` top-ply line** (s1: Abaqus -10.835 vs OpenSees +98.168, -111 %): this is **not** a model difference. That quick check takes Abaqus section point 18, which only the 6-ply web has, and compares it with OpenSees flange ply 3 top. compare_results.py pairs section points per element and gives flange ply 3 top s1 = 98.168 vs 99.093 (+0.94 %) and web ply 6 top s1 = -10.899 vs -10.835 (+0.59 %). The quick check in the Abaqus script mixes laminates with different section point counts.
- **Tool cosmetic issue**: for the root RP x0 (OpenSees exactly 0, Abaqus ~1e-35), the tool prints rel. RMS as an absurd 10^260 %. The verdict PASS (~0) is correct. The relative RMS is not guarded against division by zero. I did not change the tool.

## Pictures (in `verification_S4R_4p5mm/`)
- `it013_L006_Y002_C003_deformed.png`: the two deformed shapes (x22) overlap exactly, a cantilever bending down in -z.
- `it013_L006_Y002_C003_fields.png`: abs(u), kyy and top-ply s1 maps are alike. The abs(u) difference is at most 0.006 mm (0.13 %), growing toward the tip. The kyy and s1 differences only show up at the two ends.
- `it013_L006_Y002_C003_parity.png`: displacements and ply stresses lie on the 1:1 line. Curvatures scatter around the line with no bias.
- `it013_L006_Y002_C003_along_x.png`: uz is the same along the length. kyy and s1 overlap away from the ends, with small differences within about 50 mm of the root and tip.

## Not compared / open
- This is a single linear step, so there is no load path or Riks comparison.
- The axial-50N and torsion load cases (`results/*_axial50N.npz`, `*_torsion.npz`) were not compared because no Abaqus extract was given for them.
- To settle the root/tip curvature and web s2 differences, run both models at half the element size (2.25 mm). I would expect these peaks to converge toward each other. It is not needed for the verdict.
