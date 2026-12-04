# it001_L028_Y001_R013: OpenSeesPy vs Abaqus verification (12-03-26)

**Verdict: the two models agree.** Displacements, rigid-end motion, membrane strains, bending curvatures, ply s1 and section moments match within 0.5-1.6%. All CHECK lines are in small secondary quantities (kxy, s2, web t12, N22, N12), and the largest differences are at the clamped root (x = 1.5-4.5 mm) and next to the tip rigid end. Away from the ends these quantities agree to 0.4-4.5%. These are expected S4R vs ASDShellQ4 discretization differences, not modelling errors.

## Files
- OpenSees: `results/it001_L028_Y001_R013.npz` (ASDShellQ4, linear, cantilever clamped at rigid end x0, -5 N in z at rigid end xL)
- Abaqus: `it001_L028_Y001_R013_S4R_3mm_odb.npz` (S4R, 3 mm mesh, step Load, Abaqus/Standard 2026, 2 frames), plus `it001_L028_Y001_R013_S4R_3mm_results.txt`
- Tool: `.claude/verification/compare_results.py` with the default tolerance of 3% (not loosened). Its output is in this folder: `it001_L028_Y001_R013_comparison.md` / `.json` and four PNGs.

## Matching
- Axis order: Abaqus columns [0, 1, 2] = (x, y, z).
- 9686 nodes and 9324 elements on each side. Largest node pairing distance 3.0e-5 mm, largest element-centroid distance 2.4e-5 mm (element size 3 mm): **same mesh**.
- Both reference points paired 3.7e-7 mm from the OpenSees rigid-end nodes.
- Laminates: flange [0/0/0] on 8658 facets; web (doubled, mirror) [0/0/0/0/0/0] on 666 facets. 18 section points paired by layer.

## Key values

| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| max \|u\| (node at x=1000, z=-6) | 4.6408 mm | 4.6605 mm | +0.42% | PASS |
| uz tip, rigid end xL (largest component) | -4.6387 mm | -4.6584 mm | -0.42% | PASS |
| ux tip, rigid end xL | 0.0085378 mm | 0.0085751 mm | +0.44% | PASS |
| ry tip, rigid end xL | 0.0066358 | 0.0066648 | +0.44% | PASS |
| rigid end x0 (all 6 dof) | 0 | ~1e-33 | - | PASS (clamped) |
| kxx peak (x=1.5, flange) | -2.4501e-4 /mm | -2.4390e-4 /mm | +0.45% | PASS |
| kyy peak (x=49.6, flange near web) | 5.7753e-4 /mm | 5.6825e-4 /mm | -1.61% | PASS |
| kxy peak (x=4.5, flange edge, root) | 1.930e-4 /mm | 2.198e-4 /mm | +13.9% (rel. RMS 8.3%) | CHECK, root discretization |
| s1, flange ply 1 bottom (x=1.5, root) | 70.74 MPa | 70.80 MPa | +0.09% | PASS |
| s1, web plies (x=1.5, z=-4.5, root) | -84.52 MPa | -85.40 MPa | -1.05% | PASS |
| s2, flange ply 3 top (x=1.5, root) | 0.318 MPa | 0.338 MPa | +6.2% | CHECK, root discretization |
| s2, web plies (x=1.5, root) | -0.344 MPa | -0.368 MPa | -7.0% (rel. RMS 13.6%) | CHECK, root and tip |
| t12, flange (x=497, y=-3.6) | -0.912 MPa | -0.913 MPa | -0.14% | PASS |
| t12, web (x=1.5, root) | -0.733 MPa | -0.671 MPa | +8.4% (rel. RMS 3.4%) | CHECK, root discretization |
| N11 web (root) | -17.75 N/mm | -17.93 N/mm | -1.05% | PASS |
| M11 (x=1.5) | -7.340e-3 N | -7.311e-3 N | +0.40% | PASS |
| M22 (x=49.6) | 3.811e-4 N | 3.750e-4 N | -1.60% | PASS |
| load factor / load path | linear analysis | 1 increment | - | not applicable |

Overall: 51 of 84 PASS and 33 CHECK. Of the 33 CHECKs, 30 are the same s2 / t12 values repeated for every ply. The plies are all 0 deg and through-thickness gradients are tiny, so these 30 come down to 3 independent quantities.

## CHECK lines and judgment
- **kxy (SK3), +13.9% at the peak, rel. RMS 8.3%, scale 1.013.** The peak is at x = 4.5 mm, at the free flange edge next to the clamp. In the parity plot the kxy scatter is only near zero. My regional check on the flange gives rel. RMS 15% for x < 15 mm, 3.6% for 15-60 mm and 4.5% for 60-940 mm, with scale 0.99-1.01. The scale is not near -1 or 2, so this is neither a sign error nor a factor-2 error. Judgment: discretization at the root.
- **s2 (S22) in flange plies (+3.4 to +6.2%) and web plies (-7.0%, rel. RMS 13.6%); N22 web -7.0%.** All peaks are at x = 1.5 mm. The transverse strain eyy in the interior (60-940 mm) has scale 1.004 and rel. RMS 0.4% on both flange and web. On the web it rises to 5.8% at the root and to 9-16% within 15 mm of the tip rigid end. s2 is about 0.5% of s1, a secondary quantity driven by the Poisson effect and the rigid-end constraint. Judgment: discretization near the supports and rigid ends.
- **t12 web (+8.4%, rel. RMS 3.4%, scale 0.99); N12 web (+8.4%, rel. RMS 0.9%).** The peak is again at the root element. The field-wide rel. RMS and scale are good. Judgment: discretization at the root.
- **Abaqus results.txt, "t12 -173.53%".** This compares the largest-magnitude value on each side, which fall at mirror points (+0.913 at y=+3.6 against -0.91 at y=-3.6; the section is symmetric). At the same point the two values agree to 0.15% (see the table above). It is not an error.

No likely-error signatures:
- no field has scale near -1, 2 or 0.5;
- displacements agree everywhere to about 0.4%: Abaqus is 0.4% more flexible, uniformly;
- s1 is right in every ply;
- the tip reference point moves like the OpenSees rigid end.

## Pictures (this folder)
- `it001_L028_Y001_R013_deformed.png`: deformed shapes x21. OpenSees and Abaqus lie on top of each other (tip deflection 4.6 mm).
- `it001_L028_Y001_R013_fields.png`: |u|, kyy and top-ply s1 on the mesh. The two models show the same maps. The differences are 0.02 mm (growing linearly to the tip), up to 4e-5 /mm (at the root and tip ends only) and up to 0.8 MPa (along the root/web edges).
- `it001_L028_Y001_R013_parity.png`: displacements and ply stresses lie on the line. The curvatures are on the line too, except for small kxy/kyy scatter near zero (the end elements).
- `it001_L028_Y001_R013_along_x.png`: uz, kyy and s1 along x overlap. kyy differs slightly near its extremes at x of about 100 and 880 mm, where Abaqus is a little lower.

## Not compared / open points
- There is no load-path comparison: the analysis is linear.
- **Tool display defect (not fixed).** In `compare_results.py`, the rel. RMS column for the "rigid end x0" rows prints overflowed percentages (e.g. 2e270 %). OpenSees is exactly 0 there and the tool divides by that zero norm. The verdicts (PASS ~0) are correct; only the printed number is meaningless. Worth fixing so the column prints blank or n/a when the OpenSees norm is 0.
- To confirm the root/tip CHECKs are discretization: run both models at 1.5 mm. The kxy, s2 and t12 differences at the ends should shrink while the interior stays the same.
