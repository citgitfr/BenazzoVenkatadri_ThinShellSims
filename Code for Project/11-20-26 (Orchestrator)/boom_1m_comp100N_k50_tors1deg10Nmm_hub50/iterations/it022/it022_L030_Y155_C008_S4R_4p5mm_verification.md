# it022_L030_Y155_C008: OpenSeesPy vs Abaqus S4R (4.5 mm), verification from outputs only

Date: 11-20-26. Verifier: verification agent (outputs only; the scripts, code pieces and JSON inputs that built the models were not read).

## Verdict
**The models agree.** Displacements match to 0.1% (max |u| 2.2645 vs 2.2666 mm), the tip rigid end to 0.2%, membrane strains to 1.6%, and ply stresses away from the two ends to under 3% (rel. RMS 0.2 to 3% for every flange ply). The 45 CHECK lines are all (a) at the clamped root (x < 12 mm) or the tip rigid end (x > 975 mm), (b) small secondary quantities (global rz, web s2 and t12 below 0.35 MPa), or (c) curvature and moment peaks in the end elements. None looks like a sign, factor-2, ply-order or BC error.

## Files
- OpenSees: `iterations\it022\results\it022_L030_Y155_C008.npz`
- Abaqus: `iterations\it022\it022_L030_Y155_C008_S4R_4p5mm_odb.npz` (from `it022_L030_Y155_C008_S4R_4p5mm.odb`, step Load, Abaqus/Standard 2026, 2 frames, S4R, 4.5 mm mesh)
- Tool output (full table, JSON, pictures): `iterations\it022\verification_S4R_4p5mm\` (`compare_results.py`, default `--tol 0.03`)

## Matching
- Abaqus axes = global (x, y, z) in column order [0, 1, 2].
- 23192 shell nodes and 23088 elements in both. Max pairing distance: 3.1e-5 mm for nodes, 2.4e-5 mm for element centroids (element size 4.5 mm). **Same mesh.**
- Both rigid-end reference points found (x0 at 1.6e-30 mm, xL at 1.4e-12 mm from the OpenSees nodes).
- Laminates: flange [-30/0/0/0/-30] on 22200 facets, web (doubled) [30/0/0/0/30/-30/0/0/0/-30] on 888 facets. 30 Abaqus section points paired with plies.

## Key values
| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| max |u| (node at x = 1000) | 2.2645 mm | 2.2666 mm | +0.09% | PASS |
| largest component uz (tip) | -2.2561 mm | -2.2582 mm | -0.09% | PASS |
| tip reference point uy / uz | 0.035511 / -2.2561 mm | 0.035446 / -2.2582 mm | -0.18% / -0.09% | PASS |
| tip reference point ry / rz | 2.9382e-3 / -3.4329e-4 | 2.9404e-3 / -3.4388e-4 | +0.07% / +0.17% | PASS |
| root reference point | 0 (fixed) | ~1e-31 | - | PASS |
| exx peak (root, bottom) | -3.905e-4 | -3.929e-4 | -0.62% | PASS |
| gxy peak | -5.310e-4 | -5.395e-4 | -1.60% | PASS |
| kyy peak (x = 169) | 5.000e-4 /mm | 4.995e-4 /mm | -0.10% (RMS 13.8%) | CHECK, see below |
| kxx peak (root element) | 3.46e-4 /mm | 4.26e-4 /mm | +23% (RMS 40%) | CHECK, root element |
| flange ply 2 (0 deg) bottom s1, root | -69.63 MPa | -70.29 MPa | -0.96% (RMS 0.35%) | PASS |
| flange ply 3 (0 deg) top s1, root | -68.38 MPa | -68.84 MPa | -0.67% | PASS |
| flange ply 1 (-30) bottom s1 | -22.61 MPa | -22.26 MPa | +1.5% | PASS |
| flange ply 5 (-30) top s1, root (x = 2.25) | -22.79 MPa | -24.75 MPa | -8.6% (RMS 1.6%) | CHECK, root element |
| flange s2 peak (ply 1 bottom) | 2.699 MPa | 2.656 MPa | -1.6% | PASS |
| flange t12 peak (ply 5 top) | -3.033 MPa | -3.043 MPa | -0.34% | PASS |
| section force N11 peak (root) | -8.035 N/mm | -8.127 N/mm | -1.15% | PASS |
| section moment M11 peak (tip web) | -0.0807 N | -0.0754 N | +6.6% (RMS 17.5%) | CHECK, tip element |
| load factor | 1 frame (linear static) | final frame | - | no load path to compare |

Totals from the tool: 75/120 PASS, 45 CHECK.

## CHECK lines and judgment
- **Rotation rz** (peak +32.7%, RMS 25%, scale 0.94; peak at the root, x = 4.5). rz is small (interior max 5e-4 against ry 4.4e-3) and the spread is similar where rz is the drilling rotation (top and bottom, RMS 26%) and where it is a bending rotation (sides, RMS 31%). Its RMS is 56% in the first 25 mm and 21 to 23% elsewhere. Displacements agree to 0.1 to 0.3% everywhere, so this is how each element treats its nodal rotations (S4R drilling penalty and hourglass control vs ASDShellQ4 drilling). **Expected element difference, not a model error.** rx (RMS 5.3%) and ry (2.3%) pass.
- **Curvatures kxx, kyy, kxy** (RMS 40%, 14%, 56%). An invariant curvature magnitude sqrt(k11^2 + k22^2 + k12^2/2), checked separately, gives RMS 4.2% and scale 0.98 for 25 < x < 975, but 52% (scale 1.37) in the first 10 mm and 48% (scale 1.34) in the last 10 mm. The parity plot shows a dense band on the line plus scatter. The along-x plot shows the same element-to-element zig-zag in both codes, with the only visible separation at x < 20 and x > 900. **Discretization at the clamp and the rigid end** (S4R one-point curvature vs ASDShellQ4 -noeas). No scale near -1, 2 or 0.5.
- **Flange ply stresses** ply 1 top s1 (-13%), ply 5 bottom and top s1 (-6.3%, -8.6%), ply 4 top s2 (+6.2%), and t12 in plies 1 and 2 (+3.0 to +3.7%). All are peaks in the first 1 to 3 elements at the root (x = 2.25 to 11.3), and every flange series has rel. RMS 0.2 to 2.8% with scale 1.000 to 1.003. **Root discretization.** Signs agree, and ply order and angle signs are right: the symmetric ply pairs match.
- **Web ply stresses** s2 (+4 to +17%, at x = 980 to 993), t12 in the 0-deg plies (+36 to +37%, at x = 2.25), s1 in plies 5 and 6 (+-8%, at x = 997.7). These values are tiny (s2 at most 0.33 MPa, t12 at most 0.18 MPa, against 70 MPa in the flange) and sit in the elements next to the rigid ends. The web s1 that carries load passes (0.4 to 2.6%). The web is antisymmetric through its doubled thickness in both codes (ply k matches ply 11-k with the opposite sign). **Expected end effect.**
- **Section resultants** N22 (+23%, RMS 31%, scale 0.82), N12 (+10%), M11 (+6.6%, RMS 17.5%), M22 (RMS 15%). Peaks are at the root (N22, N12) or in the tip elements (M11, M22). N22 and the moments are secondary here (N22 is about 4% of N11, M is about 0.08 N). N11 passes (RMS 0.27%). **End discretization.** A finer mesh would confirm it.

## Notes on other outputs
- The run's own `it022_L030_Y155_C008_S4R_4p5mm_results.txt` lists three CHECK lines, "Top-ply top-surface stress (section point 30)", at +66 to +90%. That summary pairs Abaqus section point 30, which only the 10-ply web has (Abaqus -7.83 MPa = web ply 10 top), with the OpenSees largest top-ply stress over the whole model, which is flange ply 5 top (-22.79 MPa). Those are different plies, so **this is a pairing problem in that summary, not a model difference.** With the right pairing, web ply 10 top s1 is -7.899 vs -7.827 (PASS) and flange ply 5 top s1 is -22.79 vs -24.75 (root element, see above). Whoever owns the Abaqus run report should look at it.
- `compare_results.py` prints astronomically large "rel. RMS" percentages for the root reference point, because the OpenSees values are exactly 0 and it divides by them. The verdict (PASS ~0) is right, so this is display only. The tool was not edited.

## Pictures (in `verification_S4R_4p5mm\`)
- `it022_L030_Y155_C008_deformed.png`: deformed shapes (x44). The Abaqus outline lies on top of the OpenSees one.
- `it022_L030_Y155_C008_fields.png`: |u|, kyy and s1 top ply for both codes and their difference. The maps look the same, the |u| difference is at most 2e-3 mm, and the kyy and s1 differences show only at the two ends.
- `it022_L030_Y155_C008_parity.png`: displacements and ply stresses on the line. Curvatures form a band on the line, with scatter from the end elements.
- `it022_L030_Y155_C008_along_x.png`: uz, kyy and s1 along x at (y, z) = (-58.4, 7.84). The curves overlap, and kyy and s1 separate only near the root and the tip.

## Not compared / open
- This is a linear static run (one load frame), so there is no load path to compare.
- To settle the end-zone differences in curvature, rz and resultants, run both models at about half the element size (about 2.25 mm, at least near x < 50 and x > 950), or run Abaqus with S4 instead of S4R. The interior agreement does not depend on this.
