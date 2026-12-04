# Verification: it020_L021_Y001_R014_torsion, OpenSeesPy vs Abaqus S4R 5 mm

**Verdict: AGREE** (date 11-20-26, checked from the outputs only)

## Files
- OpenSees: `results/it020_L021_Y001_R014_torsion.npz`
- Abaqus: `it020_L021_Y001_R014_torsion_S4R_5mm_odb.npz` (from ODB `it020_L021_Y001_R014_torsion_S4R_5mm.odb`, step `Load`, Abaqus/Standard 2026, 2 frames, linear)
- Tool output (full tables, JSON, pictures): `verification_torsion/`
  (`compare_results.py`, default tol 3 %, not loosened)

## Matching
- Abaqus axes = global (x, y, z) in column order [0, 1, 2].
- 9648 / 9648 nodes, 9400 / 9400 shell elements; node pairing max 4e-6 mm, centroid pairing 2.4e-6 mm (element 5 mm): **same mesh**.
- Laminates: flange [0/0/0] (8800 facets), web doubled [0/0/0/0/0/0] (600 facets); 18 section points paired by (layer, position).
- Both reference points found (3.4e-7 mm from the OpenSees rigid-end nodes).

## Key values (final frame)
| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| max \|u\| (node x=975, flange edge) | 0.051774 mm | 0.052259 mm | +0.94 % | PASS |
| largest component uz (x=970, flange edge) | 0.043525 mm | 0.043923 mm | +0.91 % | PASS |
| tip RP rx (twist) | 6.5997e-4 rad | 6.6616e-4 rad | +0.94 % | PASS |
| tip RP uy | -5.5547e-3 mm | -5.6238e-3 mm | -1.24 % | PASS |
| root RP (all dofs) | 0 | 0 | - | PASS |
| peak kyy (x=37.5, near bond) | 4.755e-6 /mm | 4.863e-6 /mm | +2.25 % | PASS |
| peak kxx (x=997.5, at tip) | 2.831e-6 /mm | 2.928e-6 /mm | +3.42 % | CHECK |
| peak kxy | -2.651e-6 /mm | -2.668e-6 /mm | -0.67 % | PASS |
| flange s1, ply 1 bottom (x=997.5, flange edge) | 0.29852 MPa | 0.30147 MPa | +0.99 % | PASS |
| flange t12, ply 3 top (x=987.5) | -0.009925 MPa | -0.009982 MPa | -0.58 % | PASS |
| flange s2, ply 3 top (x=992.5, at bond) | 0.002549 MPa | 0.002723 MPa | +6.8 % | CHECK |
| web s1, ply 1 bottom (x=997.5) | 0.047594 MPa | 0.047924 MPa | +0.69 % | PASS |
| web s2, ply 1 bottom (x=982.5) | 8.12e-4 MPa | 8.87e-4 MPa | +9.2 % | CHECK |
| N11 / N12 peaks | 0.030426 / -0.0010044 N/mm | 0.030944 / -0.0010084 | +1.7 / -0.4 % | PASS |
| M11 / M12 peaks | -3.498e-4 / -9.319e-6 | -3.522e-4 / -9.420e-6 | -0.7 / -1.1 % | PASS |
| M22 peak (web, x=982.5) | -5.96e-6 N | -6.52e-6 N | -9.2 % | CHECK |

Least-squares scale Abaqus/OpenSees: 1.005-1.013 for all displacement, rotation, curvature, s1, t12 and section-force fields (rel. RMS 0.8-2 %); Abaqus is uniformly ~1 % more compliant (larger twist and displacements), consistent with S4R (reduced integration, hourglass control) vs ASDShellQ4 and with transverse-shear modelling differences; it is a uniform scale, not a localized error. No scale near -1, 2 or 0.5 anywhere. 67/78 PASS, 11 CHECK.

## CHECK lines and judgment
All 11 CHECKs are **expected discretization differences**, not errors:
- **kxx (SK2) +3.4 %**, peak at x=997.5 next to the tip rigid end; rel. RMS 4.2 %, scale 1.009. Just over tol, at the rigid end only.
- **flange s2 (ply 2 top / ply 3 bottom -3.2 %, ply 3 top +6.8 %)** at x=992.5 on the flange-web bond line. s2 is <1 % of the s1 peak (0.0025 vs 0.30 MPa); scale 1.007-1.009, rel. RMS 2.5-3.9 %. Local, near tip + bond.
- **web s2 (plies 1, 5, 6 at outer section points, +/-9.2 %) and M22 (-9.2 %)**, peak at x=982.5 near the tip. Scale 1.036, rel. RMS 9.3 % (s2) / 4.5 % (M22); magnitudes ~2 % of the web s1 peak. Transverse bending in the thin web next to the rigid tip, the kind of quantity where S4R and ASDShellQ4 differ most. The inner-ply web s2 entries with the same scale are marked PASS (~0) only because they are smaller.
- The sign column "Abaqus peak" with opposite sign (e.g. web s1) reflects a different element of equal |value| (symmetric section), not a sign flip: the same-point values have the same sign and scale ~ +1.

The Abaqus run's own `_results.txt` reports CHECKs of -117 %, -135 %, +87 % for "top-ply top-surface stress (section point 18)". These are **not a disagreement**: section point 18 exists only on the 6-ply web elements, so that line compares the web's top point (Abaqus -0.0479 MPa) with the flange top-ply peak in OpenSees (+0.286 MPa). The per-ply, per-element pairing in compare_results.py matches both to within 1-2 %. That summary line in the Abaqus-side script should pick the top section point per section (9 for the flange, 18 for the web); this is a reporting issue, not a model issue. Its displacement lines (uy, rx, max |u_i|) all PASS.

Tool cosmetic issue: the root rigid-end rx/rz rows print absurd rel. RMS percentages (1e-36 / 0); values are zero in both, verdict PASS (~0) is correct.

## Pictures (`verification_torsion/`)
- `it020_L021_Y001_R014_torsion_deformed.png`: twisted shapes (x2300) lie on top of each other along the whole boom.
- `it020_L021_Y001_R014_torsion_fields.png`: |u|, kyy, top-ply s1 maps identical; differences ~1 % of |u|, kyy/s1 differences only at the rigid ends and bond line.
- `it020_L021_Y001_R014_torsion_parity.png`: displacements and ply stresses on the 1:1 line; curvatures on the line with small scatter near zero.
- `it020_L021_Y001_R014_torsion_along_x.png`: uz, kyy, s1 along x coincide; the element-to-element kyy oscillation appears identically in both codes.

## Not compared / open
- Nothing missing from the ODB (U, UR, SE, SK, SF, SM, S at all section points present). Single linear step, so no load path.
- To settle the near-tip kxx, web s2 and M22 differences: run both models at 2.5 mm; they should shrink if they are discretization.
