# it007_L030_Y032_C005: OpenSeesPy vs Abaqus S4R (4.5 mm), verification from outputs only

Date 11-20-26. Checker: output-only verification agent (I did not read the model scripts or JSON files).

## Verdict
**The two results agree.** Displacements, bending rotations, rigid-end reference point, membrane strains, kyy, all
flange ply stresses that carry load, and section forces match within 0.1-1.3 %. The 52 CHECK lines are
expected discretization differences or tiny secondary quantities at the rigid ends. No sign, factor-2, ply-order
or BC/load error shows up.

## Files
- OpenSees: `results/it007_L030_Y032_C005.npz`
- Abaqus: `it007_L030_Y032_C005_S4R_4p5mm_odb.npz` (ODB `it007_L030_Y032_C005_S4R_4p5mm.odb`, step Load, Abaqus/Standard 2026, 2 frames, linear)
- Tool output: `verification_S4R_4p5mm/` (comparison .md/.json and 4 PNGs), from `.claude/verification/compare_results.py`, default tol 3 %

## Matching
- Abaqus axis order [0,1,2] = (x,y,z). 22746 nodes / 22644 elements on both sides. Node pairing max 3.0e-5 mm, element centroids 2.4e-5 mm (element size 4.5 mm): **same mesh**.
- Laminates: flange [0/0/30/0/0] (21756 facets), web doubled [0/0/-30/0/0/0/0/30/0/0] (888 facets); all 30 Abaqus section points paired with plies.
- Both rigid-end reference points found (x0 at 4.6e-23 mm, xL at 1e-12 mm from the OpenSees nodes).

## Key values
| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| max abs(u) (tip, x=1000) | 2.2669 mm | 2.2691 mm | +0.10 % | PASS |
| uz (largest component, tip) | -2.2600 mm | -2.2622 mm | -0.10 % | PASS |
| tip RP uy | -0.025397 mm | -0.025382 mm | +0.06 % | PASS |
| tip RP ry | 2.7170e-3 | 2.7188e-3 | +0.07 % | PASS |
| tip RP rz | 2.6716e-4 | 2.6773e-4 | +0.21 % | PASS |
| root RP | 0 | 0 (<1e-30) | - | PASS |
| exx peak (root, x=6.8) | -3.630e-4 | -3.649e-4 | -0.52 % | PASS |
| kyy peak (x=930) | 5.035e-4 /mm | 5.030e-4 /mm | -0.11 % | PASS |
| kxx peak (root element, x=2.25) | -2.874e-4 /mm | -3.062e-4 /mm | -6.6 % (RMS 15 %, scale 1.085) | CHECK, discretization |
| kxy peak (root element, x=2.25) | -3.186e-4 /mm | -3.747e-4 /mm | -17.6 % (RMS 20 %, scale 0.985) | CHECK, discretization |
| flange ply 1 bottom s1 (0 deg, root crown) | 66.02 MPa | 66.66 MPa | +0.97 % | PASS |
| flange ply 3 s1 (30 deg, root) | -28.68 MPa | -28.56 MPa | +0.41 % | PASS |
| flange ply 3 t12 (root) | 2.575 MPa | 2.609 MPa | +1.3 % | PASS |
| flange ply 1 s2 / t12 | 1.451 / -1.921 MPa | 1.457 / -1.915 MPa | +0.4 / +0.3 % | PASS |
| web ply 10 top s1 (x=997.7) | -10.19 MPa | -10.08 MPa | +1.2 % | PASS |
| N11 (root) | -9.327 N/mm | -9.318 N/mm | +0.10 % | PASS |
| N12 (tip) | 0.568 N/mm | 0.561 N/mm | -1.3 % | PASS |
| M11 (web, root) | 0.1372 N | 0.1357 N | -1.1 % | PASS |

Static linear step: no load path to compare (2 frames).

## CHECK lines and judgment
- **rz (global) -18 %, RMS 26 %, scale 0.92**: rz is the smallest rotation (peak 1.2e-3 vs 4.7e-3 for rx, ry), absolute max diff 3e-4. Splitting each node's rotation into the drilling component (about the shell normal) and the bending component: bending rotation RMS 1.3 % (0.9 % for 50<x<950), drilling 3.7 %. Global rz mixes these on the curved flanges; the difference comes from the drilling DOF (ASDShellQ4 drilling stiffness vs S4R's weak drilling rotation). Expected, not an error.
- **kxx, kxy CHECK**: peaks at the first element row at the root (x=2.25), next to the rigid end; scales 1.085 and 0.985 (not -1, 2 or 0.5). The kyy map and the along-x plot agree away from the ends; the kyy difference map is near zero except at both ends. Expected S4R vs ASDShellQ4 difference at the rigid end.
- **eyy +4.6 % (RMS 1.2 %)**, **N22 -3.9 % (RMS 17 %, scale 0.93)**, **M22 +3.1 %**, **M12 -9 % (RMS 3.7 %)**: transverse, secondary quantities, peaks at the root or tip element rows. Expected.
- **Flange s2, 0 deg plies, -4.5 to -7.5 % at x=11.3 (RMS ~1.5 %, scale 1.003)**: root, transverse stress ~1.4 MPa vs s1 66 MPa. Expected.
- **Web s1, 30 deg plies 3/8, +-3.1 to 3.7 % at x=997.7 (RMS < 2.4 %)**: last element next to the tip rigid end. Expected.
- **Web s2 (up to 31 %) and t12 (up to 22 %), 0 deg plies**: values are 0.1-0.35 MPa (under 0.6 % of the peak flange s1), at x=993-998 or x=2.25 next to the rigid ends; RMS 3-10 %, scale 1.00-1.03. Small transverse stresses in the narrow web at the rigid ends. Expected.
- **Section point 30 lines in `it007_L030_Y032_C005_S4R_4p5mm_results.txt`** (s1 -115 %, s2 +76 %, t12 +89 %): these come from the run's own summary, not from this comparison. Abaqus section point 30 exists only in the 10-ply web, but it was compared with the OpenSees flange top-ply peak (65.9 MPa); the Abaqus value is the web top ply (-10.08 MPa, which matches OpenSees web ply 10 top, -10.19 MPa, +1.2 %). This is a problem with the summary in the run script, not a model difference; whoever maintains run_abaqus/the Abaqus script should fix it.

## Pictures (verification_S4R_4p5mm/)
- `it007_L030_Y032_C005_deformed.png`: deformed shapes (x44) on top of each other; downward tip deflection, no visible difference.
- `it007_L030_Y032_C005_fields.png`: abs(u), kyy, s1 top ply maps match; abs(u) difference at most 2.4e-3 mm and smooth (Abaqus 0.1 % softer); kyy and s1 differences only at the two ends.
- `it007_L030_Y032_C005_parity.png`: displacements and ply stresses on the line; curvatures on the line with scatter from end elements.
- `it007_L030_Y032_C005_along_x.png`: uz, kyy, s1 along x at (y,z)=(48.2,11.1) overlap; differences only at x<25 and x>975.

## Not compared and open points
- All requested fields were there (U, UR, S, E at 30 section points, SE, SK, SF, SM).
- The CHECKs at the ends can only be settled by refining the mesh: run both models at half the element size (2.25 mm), or refine only near the rigid ends, and check that kxx/kxy and the web s2/t12 peaks get closer.
