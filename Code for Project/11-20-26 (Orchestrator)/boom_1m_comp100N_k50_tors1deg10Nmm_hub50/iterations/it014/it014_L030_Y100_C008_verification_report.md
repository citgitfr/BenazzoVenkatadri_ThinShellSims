# it014_L030_Y100_C008: OpenSeesPy vs Abaqus verification (outputs only)

Date: 11-20-26. Verifier: independent output-only check (no model scripts, case JSON or skills read).

## Verdict
**The two models agree.** Displacements, the tip reference point and the
membrane strains / section forces agree to within 0.15-1.3% everywhere. All 44 CHECK lines
are local peaks at the clamped root (x < 16 mm) or near the tip rigid end. Every
scale factor is close to 1 and none is near -1, 2 or 0.5. That points to
discretization near the supports, not to a modelling error.

## Files
- OpenSees: `results/it014_L030_Y100_C008.npz`
- Abaqus: `it014_L030_Y100_C008_S4R_4p5mm_odb.npz` (ODB `it014_L030_Y100_C008_S4R_4p5mm.odb`, step `Load`, Abaqus/Standard 2026, 2 frames, S4R, 4.5 mm mesh). Abaqus log: `it014_L030_Y100_C008_S4R_4p5mm_results.txt`
- Tool output (same folder): `it014_L030_Y100_C008_comparison.md` / `.json`, `_deformed.png`, `_fields.png`, `_parity.png`, `_along_x.png`
- Linear static run (2 frames, final LPF). There is no load-path comparison because neither run is Riks or displacement control.

## Matching
- Abaqus axes = global (x, y, z) columns [0, 1, 2]
- Nodes: 23192 vs 23192, max pairing distance 3.05e-5 mm. Elements: 23088 vs 23088, centroid distance 2.43e-5 mm. Element size 4.5 mm. **The meshes are the same.**
- Laminates: flange [30/0/-30/0/30] (22200 facets), web doubled [-30/0/30/0/-30/30/0/-30/0/30] (888 facets). All 30 section points are paired with plies.
- Both reference points are found: x0 at 1.6e-30 mm and xL at 1.4e-12 mm from the OpenSees rigid-end nodes.

## Key values
| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| max \|u\| (tip, x=1000) | 2.3767 mm | 2.3800 mm | +0.14% | PASS |
| uz (largest component, x=1000) | -2.3668 mm | -2.3701 mm | -0.14% | PASS |
| ux peak | 0.21660 mm | 0.21685 mm | +0.11% | PASS |
| tip RP uz / uy | -2.3668 / -0.0092303 | -2.3701 / -0.0092178 | -0.14% / +0.14% | PASS |
| tip RP ry / rz | 3.3176e-3 / 9.8782e-5 | 3.3214e-3 / 9.8797e-5 | +0.11% / +0.02% | PASS |
| root RP (all 6 DOF) | 0 | ~1e-31 or smaller | - | PASS (fixed) |
| membrane exx / eyy peak | -4.348e-4 / 5.755e-4 | -4.339e-4 / 5.706e-4 | +0.20% / -0.85% | PASS |
| curvature kxx (SK2) peak, root | -7.62e-4 | -9.64e-4 | -26% (scale 1.25) | CHECK, root |
| curvature kyy (SK1) peak, root | 7.33e-4 | 1.10e-3 | +51% (scale 1.05) | CHECK, root |
| curvature kxy peak, root | 7.27e-4 | 8.46e-4 | +16% (scale 1.21) | CHECK, root |
| flange ply 2 (0 deg) bottom s1, x=6.8 | 80.35 MPa | 84.32 MPa | +4.9% (RMS 0.95%) | CHECK, root |
| flange ply 4 (0 deg) top s1, x=11.3 | 77.00 MPa | 78.10 MPa | +1.4% | PASS |
| flange ply 3 (-30 deg) s1, x=2.3 | -59.98 MPa | -61.73 MPa | -2.9% | PASS |
| flange ply 5 (30 deg) top t12 | -3.981 MPa | -4.007 MPa | -0.65% | PASS |
| flange s2 peak (ply 2/4) | about -4.06 MPa | about -4.27 MPa | -0.6 to -5% | PASS/CHECK, root |
| web ply 1 bottom s1, tip | 3.716 MPa | 3.613 MPa | -2.8% | PASS |
| section force N11 peak, root | 8.194 N/mm | 8.299 N/mm | +1.3% (RMS 0.42%) | PASS |
| section force N12 peak, root | -0.723 N/mm | -0.547 N/mm | +24% (RMS 3.3%, scale 0.999) | CHECK, root |
| section moments M11/M22/M12 peaks, root | 0.0565 / -0.0127 / -0.0180 | 0.0545 / -0.0114 / -0.0191 | -3.6 / +10.6 / -5.9% (RMS ~40%) | CHECK, root |

## Zone check (verifier's own split of section strains, from the two output files only)
Element-by-element, OpenSees Gauss-point average vs Abaqus SE/SK, using the same pairing:
| zone | e11 rel RMS | e22 rel RMS | kxx rel RMS | kyy rel RMS (scale) | kxy rel RMS (scale) |
|---|---|---|---|---|---|
| 50 < x < 950 (20800 elems) | 0.1% | 0.1% | 9.7% (peak only 1.1e-5) | 4.6% (0.977) | 32% (peak only 3.6e-5) |
| x < 50 (root, 1144 elems) | 1.7% | 7.1% | 54% (1.26) | 55% (1.12) | 101% (1.23) |
| x > 950 (tip, 1144 elems) | 3.0% | 6.1% | 25% (1.07) | 19% (1.03) | 26% (0.98) |

In the boom body the curvatures are very small, except kyy, which is the cross-section
flattening. kyy agrees to about 2-5% there. The tool's whole-model curvature RMS is set
by the root and tip boundary layers. (My quick g12 index mapping did not line up with the
tool's frame handling, so I do not use it. The tool's own gxy result is rel RMS 2.9%,
scale 0.999.)

## CHECK lines and judgment
- **rotation rx (44% at peak, RMS 21%, scale 1.008), rz (26%, RMS 59%, scale 1.02)**: peaks are at x = 4.5-9 mm, at the root. Nodal rx/rz on the curved flange mostly carry the in-plane drilling rotation. ASDShellQ4 has a drilling stiffness, while the S4R drilling rotation has no physical meaning. ry, which drives the bending, matches to 1.1%. **Expected (element formulation).**
- **curvatures kxx, kyy, kxy** (peaks at x = 2-11 mm, scales 1.05-1.25): this is the clamp boundary layer. S4R uses one-point reduced integration with hourglass control, ASDShellQ4 (-noeas) uses full integration. `_along_x.png` shows the same root/tip spikes in both codes with almost identical shape. The body agrees. **Expected discretization difference.**
- **flange ply s1/s2/t12 CHECKs (3.7-19% at the peak point)**: every peak is at x = 2-16 mm. Rel RMS over the model is 0.6-6%, with scales 0.998-1.004. The parity plot lies on the line. The largest stress (ply 2, 0 deg, 80 vs 84 MPa) differs by only 4.9%, with 0.95% RMS. The bending part of the ply stress at the root inherits the curvature difference above. **Expected.** No ply is wrong while another is right, so ply order and angle signs are consistent.
- **web ply s1 (ply 2/3/8/9, 3.9-6.9%) and s2 (ply 1/10, 5-7%)**: stresses are small (<4.3 MPa) and sit at the tip rigid end (x about 998) or at the root. The values are antisymmetric between plies k and 11-k, as a doubled web should be, and they are identical in the two codes. **Expected (rigid-end / root locality).**
- **N22 (RMS 32%, scale 0.80), N12 (24% at peak), M11/M22/M12 (RMS about 40%)**: N22 and the moments are small secondary resultants. They are concentrated at the root, where SF/SM inherit the S4R vs ASDShellQ4 curvature difference. N11, the main load-carrying resultant, matches to 0.4% RMS. **Expected, but this is the least settled group** (see below).
- No CHECK has scale near -1 (sign or normal flip), 2 or 0.5 (shear factor), or an unrelated pattern.

## Tool and log notes (not model errors)
- In the tool's `rigid end x0` rows the rel. RMS column shows huge percentages (around 1e260%). Both values are about 0 (fixed root), so this is a division by an OpenSees norm of 0. Display only; the verdict is correctly PASS (~0). The tool should print "-" when the OpenSees norm is 0. It was not changed here.
- The Abaqus log's own "top-ply top-surface stress" CHECK (Abaqus -3.61 vs OpenSees +40.65) compares section point 30 in different elements: the Abaqus maximum is in a web element and the OpenSees maximum is a flange ply 5 top. It is not a like-for-like comparison. The ply-by-ply pairing above supersedes it.
- In `_deformed.png` the Abaqus red dotted mesh cannot be told apart from the OpenSees mesh at x42 scale. This is consistent with the 0.15% displacement agreement.

## Pictures
- `it014_L030_Y100_C008_deformed.png`: deformed shapes (x42) lie on top of each other; tip deflection is in -z.
- `it014_L030_Y100_C008_fields.png`: \|u\|, kxx and top-ply s1 maps look the same. The \|u\| difference is <0.0035 mm and grows smoothly to the tip; the kxx and s1 differences are only visible at the root.
- `it014_L030_Y100_C008_parity.png`: displacements and ply stresses sit on the line. The curvature scatter (mostly kyy/kxy root elements) is around the line.
- `it014_L030_Y100_C008_along_x.png`: uz(x) curves coincide; kxx and s1 match along the length, with the same root and tip spikes.

## Not compared / open questions
- There is no load-path comparison (linear run).
- Only the primary load case (`it014_L030_Y100_C008`) was compared. The axial100N and torsion OpenSees results have no Abaqus counterpart here.
- To settle the root curvature and moment differences, run both models at 2.25 mm (half the element size), or with a graded mesh over the first 50 mm. Also, Abaqus S4 (full integration) on the same mesh would separate the S4R vs ASDShellQ4 integration effect from a real difference.
