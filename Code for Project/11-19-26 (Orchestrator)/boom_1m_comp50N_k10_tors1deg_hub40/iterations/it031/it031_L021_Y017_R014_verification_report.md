# it031_L021_Y017_R014: OpenSeesPy vs Abaqus verification (outputs only)

**Verdict: AGREE.** All 49 CHECK lines are explained by discretization differences (S4R vs ASDShellQ4) at the clamped root (x < 25 mm) or by low-magnitude, element-to-element noise. No sign, factor-2, ply-order or BC error was found.

## Files
- OpenSees: `results/it031_L021_Y017_R014.npz`
- Abaqus: `it031_L021_Y017_R014_S4R_5mm_odb.npz` (ODB `it031_L021_Y017_R014_S4R_5mm.odb`, step `Load`, Abaqus/Standard 2026, 2 frames, S4R, 5 mm mesh). The Abaqus text summary `it031_L021_Y017_R014_S4R_5mm_results.txt` was also read.
- Tool output: `verification/` (`it031_L021_Y017_R014_comparison.md/.json`, `_deformed.png`, `_fields.png`, `_parity.png`, `_along_x.png`). Command: `compare_results.py ... --out verification`, default tol 0.03 (not loosened).
- Extra check (scratch script, does not change the tool): the tool's element-field comparisons were rerun without the root/tip element bands.

## Matching
- Abaqus axis order [0, 1, 2]. Both models have 9648 shell nodes and 9400 elements. Largest node pairing distance 4e-6 mm, largest element-centroid distance 2.4e-6 mm, element size 5 mm: **the meshes are identical**.
- Both rigid-end reference points were found, each 3.4e-7 mm from its OpenSees node.
- Laminates: flange [0/30/30/0] (8800 facets); web, which is doubled, [0/-30/-30/0/0/30/30/0] (600 facets). 24 section points were paired as 8 plies x (bottom, mid, top).
- Abaqus log: the shell normal was flipped on 3 faces. Stresses still match ply by ply with LS scale about +1.00, so the flip is handled consistently.

## Key values (final frame)
| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| max \|u\| at (1000, 65.8, 77.2) | 5.963 mm | 5.991 mm | +0.46% | PASS |
| uz (largest component), same node | -5.851 mm | -5.877 mm | -0.45% | PASS |
| tip RP xL: uz | -4.467 mm | -4.481 mm | -0.31% | PASS |
| tip RP xL: uy | 0.4128 mm | 0.4151 mm | +0.56% | PASS |
| tip RP xL: rx (twist) | -0.02102 | -0.02120 | -0.89% | PASS |
| tip RP xL: ry | 0.006405 | 0.006424 | +0.30% | PASS |
| root RP x0 | 0 | ~1e-32 or smaller | - | PASS (clamped) |
| kyy peak (root, x = 12.5) | -4.311e-3 /mm | -4.503e-3 | -4.5% (LS scale 0.994) | root discretization |
| flange ply 1 (0 deg) bottom s1, root | -121.6 MPa | -127.0 | -4.4% (rel. RMS 0.5%) | root discretization |
| flange ply 1 (0 deg) top s1 | 119.9 MPa | 120.0 | +0.1% | PASS |
| web ply 8 (0 deg) top s1, root (x = 2.5) | -165.0 MPa | -172.3 | -4.5% (rel. RMS 0.8%) | root discretization |
| flange ply 2/3 (30 deg) t12 | -4.51 MPa | -4.53 | -0.5% | PASS |
| web ply 2/3 (-30 deg) t12 | -6.56 MPa | -6.56 | -0.05% | PASS |
| N11 (SF1), root | -31.33 N/mm | -31.99 | -2.1% | PASS |
| M11 (SM1), root | -0.508 N | -0.439 | +13.6% (scale 0.97) | root discretization |
| M12 (SM3), root | -0.385 N | -0.362 | +5.8% (rel. RMS 2.5%) | root discretization |

This is a linear static step, so there is no load path to compare.

## CHECK lines (49 with the full tool, all elements)
1. **Peaks at the clamped root, x = 2.5 to 32.5 mm**: exx; kxx, kyy, kxy; s1/s2 of flange plies 1-3; t12 of flange ply 4; s1/s2 of web plies 2-8; N22, N12, M11, M22, M12. Peak differences are 4-10% (up to 23% on N22/M22, which are small). LS scales are 0.92-1.04 and the rel. RMS of s1 is at most 4%. All are positive-scale and local, so they are expected S4R vs ASDShellQ4 differences at the clamp. Removing the elements with x < 25 mm (and x > 975) raises the count from 54/103 to 92/103 PASS.
2. **Web 0-deg ply t12 (plies 1, 4, 5, 8)**: rel. RMS 14-25% everywhere, but LS scale 0.97-1.04 and interior peaks 0.5-1 MPa, against s1 peaks of 170 MPa. This is low-magnitude, element-to-element (checkerboard) noise in in-plane shear on the narrow 600-element web, not a convention error.
3. **kxy, and kxx in the interior**: rel. RMS about 21%, LS scale 1.01-1.02. The along-x plot shows the same element-scale zig-zag in both codes. These are small-magnitude twist curvatures, so this is a discretization or element-formulation difference.
4. **N22 in the interior**: 0.18 vs 0.07 N/mm (scale 0.65). This is under 1% of the N11 peak (31 N/mm), i.e. noise level.
5. The Abaqus results.txt CHECKs (top-ply top s1 -9.7%, s2 +12%, t12 +32%) compare peaks at different locations. Paired point by point, s1 and s2 agree within the root-band explanation above, and the t12 case is the web 0-deg noise of item 2.

None of the tool's verdicts flagged `sign convention?` or `factor 2`.

## Pictures (in `verification/`)
- `_deformed.png`: the OpenSees and Abaqus deformed shapes overlap completely.
- `_fields.png`: \|u\|, kyy and top-ply s1 maps look alike. \|u\| differs by at most 0.025 mm, growing toward the tip (Abaqus about 0.4% more flexible). The kyy and s1 differences sit at the root only.
- `_parity.png`: displacements lie on the line. s1 lies on the line with some scatter at -100 to -150 MPa (root elements). Curvature shows modest scatter around the line.
- `_along_x.png`: uz, kyy and s1 along x overlay. The kyy zig-zag appears in both, Abaqus with a slightly larger amplitude. The root and tip spikes are in both.

## Not compared / open items
- All requested fields were present: U, UR, S (24 section points), SE, SK, SF, SM.
- To confirm the root differences converge, run both models at 2.5 mm. The peaks at the root should approach each other, or both grow with refinement (stress concentration at the clamp).
- Tool note, cosmetic: when the OpenSees value is exactly 0 (root RP), the rel. RMS column of the `rigid end x0` rows prints huge percentages, because it divides by ~1e-300. The verdict (PASS ~0) is correct. The tool was not edited.
