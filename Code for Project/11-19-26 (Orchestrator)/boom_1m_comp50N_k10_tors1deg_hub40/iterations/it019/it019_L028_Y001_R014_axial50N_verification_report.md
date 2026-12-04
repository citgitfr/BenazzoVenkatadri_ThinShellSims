# it019_L028_Y001_R014_axial50N: OpenSeesPy vs Abaqus, independent output check

Date: 11-20-26. Verdict: **AGREE**.

## Files
- OpenSees: `results/it019_L028_Y001_R014_axial50N.npz`
- Abaqus: `it019_L028_Y001_R014_axial50N_S4R_5mm_odb.npz` (ODB `it019_L028_Y001_R014_axial50N_S4R_5mm.odb`, step Load, Abaqus/Standard 2026, 2 frames, S4R 5 mm)
- Tool output (tables, json, PNGs): `verification_axial50N/` (compare_results.py, default --tol 0.03)

## Matching
- Abaqus axes = global (x, y, z), columns [0, 1, 2].
- 9648 / 9648 nodes, 9400 / 9400 shell elements; max node pairing distance 4e-6 mm, element centroid 2.4e-6 mm (element size 5 mm): **same mesh**.
- Both rigid-end reference points found (3.4e-7 mm from the OpenSees rigid-end nodes).
- Laminates: flange [0/0/0] (8800 facets), web doubled [0/0/0/0/0/0] (600 facets); 18 section points paired by (layer, position).

## Key values (final step)
| quantity | where | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|---|
| max abs(u) | node (1000, -65.8, 77.2) | 0.015679 mm | 0.015701 mm | +0.14% | PASS |
| largest component uz | same node | 0.013985 mm | 0.014008 mm | +0.17% | PASS |
| ux (axial shortening) | node (1000, 65.8, 77.2) | -0.0070904 mm | -0.0070921 mm | -0.02% | PASS |
| tip RP ux | rigid end xL | -0.0061359 mm | -0.0061361 mm | -0.00% | PASS |
| tip RP uz | rigid end xL | 0.013985 mm | 0.014008 mm | +0.17% | PASS |
| tip RP ry | rigid end xL | -2.7969e-5 | -2.8016e-5 | -0.17% | PASS |
| root RP | rigid end x0 | 0 | 0 | - | PASS (clamped) |
| kxx peak | (997.5, -39.9, 68.1) | 4.319e-6 /mm | 4.364e-6 /mm | +1.05% | PASS |
| kyy peak | (12.5, 0.40, 7.51), root web/flange junction | -7.667e-6 /mm | -8.108e-6 /mm | -5.8% (RMS 10.9%, scale 1.014) | CHECK, discretization |
| kxy peak | (7.5, 0.08, 2.51), root | -3.75e-6 /mm | -3.89e-6 /mm | -3.6% (RMS 33%, scale 1.12) | CHECK, discretization |
| flange s1, ply 1 bottom | (2.5, 53.7, 74.2) | -2.236 MPa | -2.239 MPa | -0.14% | PASS |
| flange s2, ply 1 bottom | (2.5, 44.4, 70.5) | -0.01210 MPa | -0.01210 MPa | 0.00% | PASS |
| flange t12, ply 3 top | (997.5, -63.4, 76.7) | -0.00583 MPa | -0.00521 MPa | +10.7% | CHECK, discretization (~0.3% of s1) |
| web s1, all plies | (42.5, 0, -2.83) | -1.5044 MPa | -1.5038 MPa | +0.04% | PASS |
| web t12, all plies | (997.5, 0, -14.2) | +0.00712 MPa | +0.00679 MPa | -4.6% | CHECK, discretization |
| N11 | (42.5, 0, -2.83) | -0.31592 N/mm | -0.31580 N/mm | +0.04% | PASS |
| N12 | (997.5, 0, -14.2) | 0.001495 N/mm | 0.001427 N/mm | -4.6% | CHECK, discretization |
| M11 | (997.5, -39.9, 68.1) | 1.294e-4 N | 1.307e-4 N | +1.0% | PASS |

Static linear run (no load path to compare). Tool total: 59/83 PASS, 24 CHECK.

## CHECK lines and judgment
All 24 CHECKs are expected discretization differences (S4R vs ASDShellQ4), not errors:
- rx (-2.2%, RMS 9.8%, scale 1.01) and ry (+4.3% at peak, RMS 1.8%): tiny rotations at nodes next to the rigid ends (x = 985, 995); global fields agree.
- gxy / N12 / web t12 (-4.6%, RMS ~15%, scale 0.98) and flange t12 (-2.6 to +10.7%, RMS 16-17%, scale 0.95-1.02): in-plane shear in a pure axial load case is a secondary end effect, peaking at x = 2.5 or 997.5 (first/last element row at the rigid ends); its magnitude is ~0.3% of s1. Scales near 1 (not -1, 2 or 0.5): no sign or tensor/engineering-shear error.
- kyy (-5.8%) and kxy (-3.6%, RMS 33%, scale 1.12) peaks at x = 7.5 to 12.5 at the web/flange junction near the root; along x (along_x.png) kyy matches over the whole span except a few elements at each end.
- Abaqus results.txt printed s1 -1.5038 vs -2.2132 (+32%) for "section point 18": that line pairs Abaqus SP 18 (top of the 6-ply web) with the OpenSees flange ply 3 top, so it compares different walls. With correct per-element pairing, flange s1 matches to 0.14% and web s1 to 0.04%. Not a model error; it is a limitation of the printout in the generated Abaqus script.

## Pictures (verification_axial50N/)
- `_deformed.png`: OpenSees and Abaqus deformed shapes coincide (x7100).
- `_fields.png`: abs(u), kyy, top-ply s1 maps look the same; differences up to 2e-5 mm (0.15%) in abs(u), kyy and s1 differences only at the end rows.
- `_parity.png`: displacements and ply stresses on the line; curvature scatter only at small values (end zones).
- `_along_x.png`: uz, kyy, s1 along x at (y, z) = (10.1, 38.4) overlap; small differences only within ~10 mm of the ends.

## Not compared / open
- Nothing missing from the ODB (U, UR, SE, SK, SF, SM, S at all section points present).
- Tool cosmetic issue: the rel. RMS for "rigid end x0 ux" prints a huge number (0 / 0 when OpenSees is exactly 0, Abaqus -5e-35); the verdict PASS (~0) is correct. Not edited.
- To confirm that the end-zone shear/curvature CHECKs shrink: run both models at 2.5 mm (not needed for this verdict).
