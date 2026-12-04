# Boom design study: trac_shape_test_comp50N_k10_tors1deg_hub40

## Prompt

> Test run of the TRAC shape phase (user request 2026-12-02, Federico): 'once done, do a test run optimization if all looks good, on very low CPU usage for abaqus verification'. Requirements copied from study boom_1m_comp50N_k10_tors1deg_hub40, whose original prompt was: 1 m long, any cross-section, 50 N under compression buckling load pin-pin, transverse bending stiffness such that no more than 5 mm deflection under 50 N, torsional stiffness such that it will not rotate more than 1 degrees under 1 Nmm torque, include any layups and materials, coil on 40 mm hub, ensure to check no material failure throughout the simulation runs.

-do not modify any files outside of the current folder
-do not use more than 16 CPUs with abaqus anlaysis
-give me an update every 3 hours

## Requirements as formulas

```json
{
 "constraints": [
  {
   "name": "boom length",
   "text": "boom length 1000 mm (requirements.json)",
   "expr": "L",
   "op": "==",
   "limit": 1000,
   "tol": 0.01,
   "units": "mm"
  },
  {
   "name": "bending stiffness",
   "text": "transverse bending stiffness such that no more than 5 mm deflection under 50 N (cantilever, tip load along z, user answer 2026-11-19): k >= 50 N / 5 mm = 10 N/mm",
   "expr": "abs(force_z) / abs(tip_uz)",
   "op": ">=",
   "limit": 10.0,
   "units": "N/mm"
  },
  {
   "name": "buckling",
   "text": "50 N under compression buckling load pin-pin",
   "expr": "buckling_load",
   "op": ">=",
   "limit": 50.0,
   "units": "N"
  },
  {
   "name": "torsional stiffness",
   "text": "torsional stiffness such that it will not rotate more than 1 degrees under 1 Nmm torque",
   "expr": "tip_twist_deg",
   "op": "<=",
   "limit": 1.0,
   "units": "deg"
  },
  {
   "name": "no failure under the torque",
   "text": "Hashin F < 1 under the 1 N mm torque (study step loadcases)",
   "expr": "F_torsion",
   "op": "<",
   "limit": 1,
   "units": "-"
  },
  {
   "name": "no failure: axial50N",
   "text": "ensure to check no material failure throughout the simulation runs: Hashin F < 1 under a 50 N axial compression tip load, linear, cantilever (user answer 2026-11-19)",
   "expr": "F_axial50N",
   "op": "<",
   "limit": 1,
   "units": "-"
  },
  {
   "name": "coiling on hub",
   "text": "coil on 40 mm hub (radius, user answer 2026-11-19)",
   "expr": "F_hub",
   "op": "<",
   "limit": 1,
   "units": "-"
  }
 ]
}
```

## Result

- Best design: **L021/Y001/TRAC(22.29,69.64,75.55,69.64,75.45)** (iteration 5): material L021, layup Y001 = [0/0/0] (h = 0.10499999999999998 mm), geometry S005 (R 69.64 mm, flattened width 205.8 mm), L 1000 mm; TRAC shape phase design w 22.29 mm, R_A 69.64 mm, theta_A 75.55 deg, R_B 69.64 mm, theta_B 75.45 deg (s_A 91.83, s_B 91.71 mm) (base iteration 1)
- Objective (minimize mass): 0.0373581
- Tip stiffness FE 10.012306287964684 N/mm (beam theory 10.23); buckling 52.308834403555814 (B LOWER BOUND: path passed the cutoff 50 (= 1 x requirement) on the 5 mm B mesh still rising; stopped there by design); F_governing / F_hub: see objcon.json

## Verification records

- iteration 1 L021/Y001/R014: done, verdict agree Code for Project/12-02-26 (Orchestrator)/trac_shape_test_comp50N_k10_tors1deg_hub40/iterations/it001/comparison_static/it001_L021_Y001_R014_comparison.md
- iteration 5 L021/Y001/TRAC(22.29,69.64,75.55,69.64,75.45): done, verdict agree Code for Project/12-02-26 (Orchestrator)/trac_shape_test_comp50N_k10_tors1deg_hub40/iterations/it005/comparison_static/it005_L021_Y001_S005_comparison.md

## Convergence

```json
{
 "1": {
  "ok": true,
  "size": 5.0,
  "fine": 3.0,
  "dk": 0.00022289982902945482,
  "dF": 0.11535365721240654,
  "F_coarse": 0.019894699457308443,
  "F_fine": 0.02218962579885065,
  "F_floor": 0.5,
  "F_low": true
 },
 "5": {
  "ok": true,
  "size": 5.0,
  "fine": 3.0,
  "dk": 0.0003327966870259047,
  "dF": 0.10053791788058941,
  "F_coarse": 0.0257522870793994,
  "F_fine": 0.02834136840302542,
  "F_floor": 0.5,
  "F_low": true
 }
}
```

## History of the search (ledger.csv)

This is a short test of the TRAC shape phase (PROTOCOL.md section 3b). The catalog was restricted to
the 11-19 winner (L021 / Y001 / R014) and the shape budget was 4 FE designs.

| it | design | mass [g] | k_FE [N/mm] | buckling [N] | twist [deg] | feasible | role |
|---|---|---|---|---|---|---|---|
| 1 | R014 (catalog) | 41.74 | 12.03 | >= 50.31 (LB) | 0.038 | yes | discrete winner, converged, Abaqus agree |
| 2 | TRAC(23.38, 68.96, 78, 68.96, 78) | 38.41 | 10.56 | >= 52.07 (LB) | 0.085 | yes | stage-1 point (SLSQP on the corrected screen) |
| 3 | TRAC(28.48, 68.16, 69.96, 68.16, 69.96) | 36.59 | 10.38 | 22.37 (STALL) | 0.184 | no | stage-2 cEI, long web at the trust-region edge |
| 4 | TRAC(22.14, 70.32, 75.49, 70.32, 75.49) | 37.60 | 10.17 | >= 50.32 (LB) | 0.096 | yes | stage-2 cEI (PoF 0.75) |
| 5 | TRAC(22.29, 69.64, 75.55, 69.64, 75.45) | **37.36** | 10.01 | >= 52.31 (LB) | 0.100 | yes | stage-2 cEI (PoF 0.41), **final** |

- **Stage 1:** the screen with the it001 correction predicted 38.41 g with k and buckling active.
  The FE gave 38.41 g, k 10.56 (predicted 10.50) and buckling >= 52.07 (predicted 52.5).
  That is -8.0% against the catalog winner.
- **Stage 2:** three GP suggestions.
  - The first (it003) tested a longer web. The B path stopped converging at 22.4 N while still
    linear: its axial stiffness was about 5,020 N/mm against 5,070 for it002, with no softening.
    This may be a solver stall rather than a physical limit point (Abaqus Riks to confirm). It was
    recorded as a buckling value, which is conservative: it moves the GP away from long webs.
  - The GP then refined around it002: 37.60 g, then 37.36 g.
  - The last acquisition was 0.26% of the best, so the search had nearly converged when the
    budget ran out.
- **Final design:** -10.5% mass against the catalog winner (41.74 -> 37.36 g).
  - The section stayed symmetric: asymmetry did not pay, as the screen had predicted, because
    Iyz lowers the z-stiffness.
  - k is active (10.01 vs 10). Buckling is a lower bound at the 50 N cutoff, so the true margin is
    unknown but >= 4.6%.
- **Calibration:** the FE/screen twist ratio was 1.25-1.31 (FE softer in torsion than the Vlasov
  estimate). The twist limit is far from active, so this does not matter here.

## Limitations

- **Buckling:** every buckling value of a feasible design is a B LOWER BOUND (path cut at the
  requirement), and there is no Abaqus buckling check. The Abaqus export does not map pinned
  ends ("supports differ at the root"); this was already the case before the shape phase.
- **it003's STALL** is unconfirmed (see above). If it was numerical, longer-web TRACs could be
  lighter, and the GP has been steered away from them.
- **Only 4 shape designs** (a test budget): the GP was still improving slightly, and a full study
  (default budget 20) could find a little more.
- **Iyz:** design_screen.py ignores Iyz for asymmetric catalog TRACs. trac_shape.py includes it.

## Verifications

- 2 done (min 1, max 3): it001 (static) and it005 (static, torsion, axial 50 N), all **agree**.
  - it005: static max|u| +0.23% and ply s1 within 1.3%. Torsion: Abaqus uniformly 1.4% softer.
    Axial: within 0.25%. Every Abaqus run used 1 CPU through run_abaqus.py.
  - Remaining CHECK lines: small quantities at the rigid ends (web s2/t12, M22) or near-zero
    scatter (kxy).
- The t12 / s1 CHECK lines in the in-run `*_results.txt` quick check are an artifact. That check
  pairs Abaqus section point 18 (the top of web ply 6) with the top flange ply.
  compare_results.py pairs plies per element and finds agreement. compare_results.py also prints
  a huge rel. RMS for the clamped reference point, where the reference is 0 (cosmetic).
- Nothing pending. Optional: an Abaqus Riks buckling run of it003 and it005, once the export
  supports pinned ends.
