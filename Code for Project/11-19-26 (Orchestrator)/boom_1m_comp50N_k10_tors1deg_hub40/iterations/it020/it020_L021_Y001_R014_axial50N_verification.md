# it020_L021_Y001_R014_axial50N: OpenSeesPy vs Abaqus verification (outputs only)

**Verdict: AGREE.** The 25 CHECK lines all come from small second-order fields (in-plane shear, twist, transverse curvature) near the rigid ends. The model agrees wherever it carries the load.

## Files
- OpenSees: `results/it020_L021_Y001_R014_axial50N.npz`
- Abaqus extract: `it020_L021_Y001_R014_axial50N_S4R_5mm_odb.npz` (ODB `it020_L021_Y001_R014_axial50N_S4R_5mm.odb`, step `Load`, Abaqus/Standard 2026, 2 frames, S4R, 5 mm)
- Tool output: `comparison_axial50N/` (comparison .md/.json and 4 PNGs), from `.claude/verification/compare_results.py` with the default tolerance of 3% (not loosened)

## Matching
- Axis order: Abaqus columns [0,1,2] = global (x,y,z).
- 9648/9648 nodes and 9400/9400 elements. Maximum pairing distance: 4e-6 mm for nodes and 2.4e-6 mm for element centroids (element size is 5 mm). Both models use the **same mesh**.
- Laminates: flange [0/0/0], 8800 facets. Web [0/0/0/0/0/0] (doubled), 600 facets. 18 section points paired.
- Both reference points match their OpenSees nodes within 3.4e-7 mm.

## Key values
| quantity | OpenSees | Abaqus | diff | verdict |
|---|---|---|---|---|
| max \|u\| (node 1000, 65.8, 77.2) | 0.021895 mm | 0.021925 mm | +0.14% | PASS |
| largest component uz (tip) | 0.019528 mm | 0.019560 mm | +0.17% | PASS |
| ux (largest at a node) | -0.0099009 mm | -0.0099034 mm | -0.02% | PASS |
| tip reference point ux | -0.0085681 mm | -0.0085684 mm | -0.00% | PASS |
| tip reference point uz | 0.019528 mm | 0.019560 mm | +0.17% | PASS |
| tip reference point ry | -3.9056e-5 | -3.9121e-5 | -0.17% | PASS |
| root reference point | 0 (all DOF) | 0 | - | PASS |
| exx (membrane) | -9.883e-6 | -9.885e-6 | -0.03% | PASS |
| kxx peak (x=2.5) | 7.11e-6 /mm | 7.20e-6 /mm | +1.24% | PASS |
| kyy peak (x=987.5, web/flange junction) | -1.224e-5 | -1.290e-5 | -5.41% | CHECK, discretization |
| kxy peak (x=992.5) | -5.92e-6 | -6.12e-6 | -3.41% (rms 33%) | CHECK, discretization |
| s1 flange ply 1 bottom (x=997.5) | -2.2501 MPa | -2.2542 MPa | -0.19% | PASS |
| s1 flange ply 3 top (x=7.5) | -2.2277 MPa | -2.2408 MPa | -0.59% | PASS |
| s1 web plies (x=967.5) | -1.5049 MPa | -1.5044 MPa | +0.03% | PASS |
| s2 flange ply 1 bottom | -0.01794 MPa | -0.01793 MPa | +0.08% | PASS |
| t12 flange ply 3 top (x=997.5) | -0.00809 MPa | -0.00686 MPa | +15.2% | CHECK, discretization |
| t12 web plies (x=997.5) | 0.01143 MPa | 0.01069 MPa | -6.5% | CHECK, discretization |
| N11 | -0.31602 N/mm | -0.31592 N/mm | +0.03% | PASS |
| M11 | 1.528e-4 | 1.548e-4 | +1.29% | PASS |
| M22 | -8.87e-6 | -9.36e-6 | -5.48% | CHECK, discretization |

This is a linear static run (2 frames), so there is no load path to compare.

## CHECK lines and judgment
- **rx (rms 9.9%, scale 1.010) and ry (peak +4.0%, rms 2.1%)**: the peaks are at x = 985-995 near the web, and rx is about 1/700 of the tip ry. Correlation is 0.995 or better. Expected S4R vs ASDShellQ4 difference near the loaded rigid end.
- **gxy, N12 and t12 in every ply (peak -6.5% to +15%, rms 17-18%, scale 0.95-1.02, corr 0.985)**: all peaks are at x = 997.5, the element row next to the tip rigid end. The magnitudes are tiny: t12 is about 0.01 MPa against s1 of 2.2 MPa (0.5%), and gxy is 2.5e-6 against exx of 1e-5. No scale is near -1, 2 or 0.5, so this is not a sign or engineering-shear error. Expected: reduced-integration S4R shear near a constraint.
- **kyy and M22 (-5.4%, rms 10%, scale 1.013)**: the peak is at the web/flange junction near x = 987.5. along_x.png shows the kyy curves on top of each other along the whole length, with scatter only within about 20 mm of each end. Expected.
- **kxy and M12 (rms 33%, scale 1.13, corr 0.966)**: twist is near zero in pure compression, so this is the noisiest comparison. The peak is at x = 992.5, and parity.png shows the scatter around 0. Expected.
- **Rigid-end rows**: x0 is fixed in both models and the xL uy/rx values are around 1e-13. These rows are all PASS (~0). The very large "rel. RMS" numbers printed for x0 ux/ry are a **cosmetic tool issue** (0 vs a denormal such as 5e-35 divided by 0) and not a model difference. I have not fixed it.
- **`_results.txt` top-ply s1 CHECK (-1.5044 vs -2.2277, +32%)**: this compares different points. The Abaqus value is section point 18 of the web, and the OpenSees value is the model maximum in the flange ply 3 top. Compared at the same plies, the web s1 differs by +0.03% and the flange ply 3 top by -0.59%. This is not a model difference.

## Pictures (comparison_axial50N/)
- `*_deformed.png`: the OpenSees and Abaqus deformed shapes (x5100) lie on top of each other: axial shortening plus the tip uz from the load offset.
- `*_fields.png`: the \|u\|, kyy and s1 maps look the same. The \|u\| difference is at most 3e-5 mm, and the kyy and s1 differences are only at the end rows.
- `*_parity.png`: displacements and ply stresses lie on the line. Curvatures are on the line, with scatter only for small kxy/kyy.
- `*_along_x.png`: uz, kyy and s1 along x overlap; the end-zone wiggles match up to within about 20 mm of each end.

## Not compared / open
- Every field is present (U, UR, SE, SK, S, SF, SM). The meshes are identical.
- If the shear/twist checks near the ends need to be settled, run both models at 2.5 mm. This is not needed for the design quantities (tip displacement, s1, N11, M11 all within 0.6%).
