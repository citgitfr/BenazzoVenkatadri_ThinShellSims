# it019_L028_Y001_R014_torsion: OpenSeesPy vs Abaqus verification (outputs only)

**Verdict: AGREE** (67/78 PASS; the 11 CHECK lines are all transverse ply stress s2 / moment M22,
second-order quantities at 1-3% of the governing s1, judged expected discretization differences).

## Files
- OpenSees: `results/it019_L028_Y001_R014_torsion.npz`
- Abaqus: `it019_L028_Y001_R014_torsion_S4R_5mm_odb.npz` (ODB `it019_L028_Y001_R014_torsion_S4R_5mm.odb`, step `Load`, Abaqus/Standard 2026, 2 frames, S4R 5 mm)
- Tool output: `verification_torsion/` (`*_comparison.md/.json`, 4 PNGs), `compare_results.py --tol 0.03` (default, not loosened)

## Matching
- Abaqus axes = global (x, y, z) columns [0, 1, 2]; 9648 / 9648 nodes, 9400 / 9400 elements.
- Node pairing max 4e-6 mm, element centroids 2.4e-6 mm (element size 5 mm): **same mesh**.
- Both reference points found (3.4e-7 mm from the OpenSees rigid-end nodes).
- Laminates: flange [0/0/0] (8800 facets), web doubled [0/0/0/0/0/0] (600 facets); 18 section points paired.

## Key values (final frame)
| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| max abs(u) (node 970, 65.8, 77.2) | 0.043857 mm | 0.044269 mm | +0.94% | PASS |
| largest component uz (965, 65.8, 77.2) | 0.037173 mm | 0.037511 mm | +0.91% | PASS |
| tip ref. point rx (twist) | 5.6269e-4 rad | 5.6799e-4 rad | +0.94% | PASS |
| tip ref. point uy | -4.1236e-3 mm | -4.1796e-3 mm | -1.36% | PASS |
| root ref. point (all 6 dof) | 0 | 0 (1e-36 denormals) | - | PASS |
| peak kyy (42.5, 0.08, 2.5) | 4.926e-6 /mm | 5.032e-6 /mm | +2.15% | PASS |
| peak kxx / kxy | -2.745e-6 / -2.590e-6 | -2.771e-6 / -2.617e-6 | -0.95% / -1.02% | PASS |
| peak s1, flange ply 1 bottom (997.5, 63.4, 76.7) | -0.3212 MPa | -0.3249 MPa | -1.15% | PASS |
| peak s1, flange ply 3 top (12.5, 63.4, 76.7) | 0.3028 MPa | 0.3067 MPa | +1.31% | PASS |
| peak t12, flange ply 3 top (982.5, -3.3, 22.3) | -9.292e-3 MPa | -9.332e-3 MPa | -0.43% | PASS |
| peak s2, flange ply 3 top (7.5, -0.08, 2.5) | -2.551e-3 MPa | -2.724e-3 MPa | -6.78% | CHECK (expected) |
| peak s1, web ply 1 bottom (997.5, 0, -2.8) | 0.05998 MPa | 0.06030 MPa | +0.53% | PASS |
| peak s2, web ply 1 bottom (982.5, 0, -8.5) | 8.23e-4 MPa | 9.17e-4 MPa | +11.3% | CHECK (expected) |
| N11 / N12 peak | 0.03244 / -9.575e-4 N/mm | 0.03307 / -9.618e-4 | +1.93% / -0.45% | PASS |
| M11 / M12 peak | -4.409e-4 / -7.598e-6 N | -4.432e-4 / -7.704e-6 | -0.53% / -1.39% | PASS |
| M22 peak (web, 982.5, 0, -8.5) | -6.05e-6 N | -6.74e-6 N | -11.3% | CHECK (expected) |

Linear static run (one load step, no load path to compare). Least-squares scales for every field are
+1.005 to +1.014 (web s2 1.039): Abaqus is uniformly ~1% more flexible in torsion, no sign (-1) or
factor-2 pattern anywhere.

## CHECK lines and judgment
1. Flange ply 1 bottom s2: -6.32% (rel. RMS 3.4%, scale 1.007).
2. Flange ply 2 top / ply 3 bottom s2: -3.17% (rel. RMS 3.1%, scale 1.009).
3. Flange ply 3 top s2: -6.78% (rel. RMS 2.6%, scale 1.008).
4. Web plies 1, 2 (bottom/top), 5, 6 s2: +-11.32% (rel. RMS 9.7%, scale 1.039).
5. Section moment M22 (web): -11.32% (rel. RMS 4.7%, scale 1.013).

Judgment: **expected discretization differences, not errors.** s2 in these all-0-degree plies is the
transverse (hoop) stress. It comes almost entirely from the hoop curvature kyy, and it is 1-3% of
the governing s1 (flange s2 about 0.0025 vs s1 0.32 MPa; web 0.0009 vs 0.06 MPa).
The peaks sit at one-element spots: the flange/web junction (y = +-0.08, z = 2.5) at the root
(x = 7.5) and tip (x = 992.5), and the web at x = 982.5 near the tip rigid end. Elsewhere the
field agrees (the s2 sign is the same at the same point, the scale is about +1, and the RMS is small).
The "Abaqus peak" column has the opposite sign for web s1/s2/M22. That is because the field is
antisymmetric and the opposite-signed peak sits elsewhere; the same-point values have the same sign.
kyy itself passes (+2.15%), but along_x.png shows a sawtooth from element to element in kyy and in
the top-ply s1 in both codes, with Abaqus' amplitude slightly larger. This is the usual S4R
(reduced integration, hourglass control) vs ASDShellQ4 difference in bending fields that change
quickly, which is what drives the small s2/M22 peaks.

## Pictures (in `verification_torsion/`)
- `*_deformed.png`: deformed shapes (x2.7e3) lie on top of each other along the whole boom, including the twisted tip.
- `*_fields.png`: abs(u), kyy and top-ply s1 maps look the same. Difference maps: abs(u) +0.0004 mm (~1%) growing smoothly to the tip; the kyy and s1 differences sit at the root and tip ends and along the flange edges and the junction.
- `*_parity.png`: displacements and ply stresses lie on the line. Curvatures lie on the line, with some scatter near zero for kyy/kxy.
- `*_along_x.png`: uz along x overlaps. kyy and s1 show the same element-to-element sawtooth in both codes, Abaqus' amplitude slightly larger.

## Notes / not compared
- `it019_L028_Y001_R014_torsion_S4R_5mm_results.txt` lists 3 "Top-ply" CHECK lines (s1 -120%, s2 +64%, t12 +89%).
  They compare Abaqus section point 18, which only the 6-ply web has, with the OpenSees
  top-ply peak, which is on the 3-ply flange. The two values are at different places, so these
  lines do not show a model error. The per-section-point pairing in compare_results.py (all PASS for
  s1/t12) is the valid comparison. The Abaqus script's summary should use the top section point of each
  section rather than a fixed index 18.
- In compare_results.py, rel. RMS prints huge numbers for 0 vs 1e-36 denormals at the root reference point (0/0). This is only a display problem; the verdict (~0 PASS) is correct.
- No load path (linear static). All requested fields (U, UR, S, E, SE, SK, SF, SM) were present.
- Optional, to settle the s2/M22 peaks: run both models at a 2.5 mm mesh; the junction/end s2 difference should shrink.
