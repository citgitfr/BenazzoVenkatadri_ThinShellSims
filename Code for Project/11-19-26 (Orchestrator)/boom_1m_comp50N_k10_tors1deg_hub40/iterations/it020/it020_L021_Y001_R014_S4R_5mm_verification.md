# it020_L021_Y001_R014: OpenSeesPy vs Abaqus S4R 5 mm, independent check of the outputs

**Verdict: AGREE.** This check used only the two result files and the tools in `.claude/verification/`. It did not read either model script.

## Files
- OpenSees: `results/it020_L021_Y001_R014.npz` (ASDShellQ4, linear; a 50 N tip load in -z on rigid end xL, rigid end x0 fully fixed; this comes from the results' meta)
- Abaqus: `it020_L021_Y001_R014_S4R_5mm_odb.npz` (Abaqus/Standard 2026, step Load, 2 frames, S4R)
- Tool output: `verify_S4R_5mm/` (comparison .md/.json and 4 PNGs)
- Command: `python .claude/verification/compare_results.py results/it020_L021_Y001_R014.npz it020_L021_Y001_R014_S4R_5mm_odb.npz --out verify_S4R_5mm` (default tol 3%)

## Matching
- Abaqus axes are in the same order as the global axes (columns [0,1,2]). The meshes are the same: 9648 nodes and 9400 elements in each. The largest node pairing distance is 4e-6 mm and the largest centroid pairing distance is 2.4e-6 mm, against a 5 mm element size.
- Both reference points are present, each 3.4e-7 mm from the OpenSees rigid-end node.
- Laminates: flange [0/0/0] on 8800 facets; web [0/0/0/0/0/0] (doubled, mirror) on 600 facets. There are 18 section points in the web.

## Key values
| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| max \|u\| (node at x=1000, y=0, z=-17) | 4.1678 mm | 4.1743 mm | +0.15% | PASS |
| uz, tip (largest component) | -4.158 mm | -4.1644 mm | -0.15% | PASS |
| tip reference point ux / ry | 0.019528 / 0.0050904 | 0.01956 / 0.0050988 | +0.17% / +0.17% | PASS |
| root reference point (fixed) | 0 | ~1e-32 | - | PASS (~0) |
| kxx peak | 5.77e-4 | 5.73e-4 | -0.74% | PASS |
| kyy peak | 1.86e-3 | 1.84e-3 | -1.33% | PASS |
| kxy peak | -6.07e-4 | -6.21e-4 | -2.30% | PASS |
| web s1 peak (all plies, x=2.5, z=-14.2) | -137.42 MPa | -138.96 MPa | -1.12% | PASS |
| flange s1 peak (ply 1 bottom, x=2.5, y=-63.4) | 86.02 MPa | 85.73 MPa | -0.34% | PASS |
| flange t12 peak (ply 3 top, x=17.5) | 3.569 MPa | 3.560 MPa | -0.27% | PASS |
| web s2 peak (x=2.5, z=-8.5) | -0.925 MPa | -0.989 MPa | -6.85% | CHECK, expected |
| web t12 peak (x=2.5, z=-14.2) | -2.263 MPa | -2.055 MPa | +9.16% | CHECK, expected |
| N11 / M11 / M22 peaks | -28.86 / 0.01241 / 0.001265 | -29.18 / 0.01232 / 0.001248 | -1.1 / -0.7 / -1.3% | PASS |
| load factor | linear, 1 step | 2 frames | - | not compared |

The tool's summary is 57 of 84 checks PASS and 27 CHECK.

## CHECK lines and my judgment
1. **Web s2 (S22), all 6 plies, and N22 (SF2):** -6.85% at the peak, rel. RMS 8.3% for s2 and 6.9% for N22, LSQ scale 0.97 and 0.98. The peak is in the first element row (x=2.5), next to the clamped rigid end. s2 is a small secondary stress: about 1 MPa, against 138 MPa for s1.
   - I compared the web membrane strain e22 by x band. Over x = 100 to 900 the rel. RMS is 0.19% and the scale 1.002. In the first element row it is 6.2%.
   - **Judgment:** an expected S4R vs ASDShellQ4 difference at the clamp, not an error.
2. **Web t12 (S12), all plies, and N12 (SF3):** +9.16% at the peak, at x=2.5 next to the clamp. Over all elements the agreement is good: rel. RMS 2.6% for t12 and 0.66% for N12, scale 0.995 and 1.0005. The sign is right everywhere, so this is not a sign or factor-2 problem.
   - **Judgment:** an expected discretization difference at the clamp.
3. **Rotation rz:** rel. RMS 10.6%, but the diff at the peak is only +0.31% and the scale is 0.988. rz is small and mixes the shells' in-plane (drilling) rotations, which the two elements treat differently.
   - **Judgment:** expected.

## Notes
- **Self-check in `_results.txt`:** the self-check printed by the Abaqus run shows t12 = -161% (OpenSees +3.57, Abaqus -2.20) and s2 = -6.85%. That check compares the "largest magnitude at section point 18". Section point 18 exists only in the 6-ply web: the 3-ply flange has 9 section points. So the Abaqus value is a web stress, while the OpenSees value (+3.57) is the flange t12 peak. It is a location mismatch in that printed self-check, not a model difference. Paired point by point, the flange t12 agrees within 0.3% and the web t12 within 2.6% rel. RMS.
- **Display bug in `compare_results.py`:** for the root reference point the `rel. RMS` column prints huge percentages (~1e270%). The OpenSees values are exactly 0, so the tool divides by zero. The verdict, `PASS (~0)`, is still correct. I did not edit the tool.

## Pictures (in `verify_S4R_5mm/`)
- `it020_L021_Y001_R014_deformed.png`: the two deformed shapes (x24) lie on top of each other. The beam bends down in z, with a slight twist toward the tip.
- `it020_L021_Y001_R014_fields.png`:
  - \|u\|: the two maps look the same; the difference is at most 0.007 mm, about 0.15%, and grows smoothly toward the tip.
  - kyy: the difference is below 1e-4 and sits along the web and flange junction lines.
  - s1 top ply: the difference is within ±1.5 MPa, at the root.
- `it020_L021_Y001_R014_parity.png`: the displacement, curvature and ply stress points all lie on the line. kxy scatters a little near zero.
- `it020_L021_Y001_R014_along_x.png`: along the line y=10.1, z=38.4, the uz, kyy and s1 curves overlap, including the element-to-element zig-zag of kyy and s1.

## Not compared, and what would settle it
- The load path was not compared, because the analysis is linear.
- The web s2 and t12 differences at the clamp are the only items above 3%. A run of both models at 2.5 mm would confirm that they shrink with mesh refinement. It is not needed for this verdict.
