# Boom design study: trac_1m_comp25N_k1_hub35

## Prompt

> of length 1 m with only TRAC cross-section so that it withstands 25 N of compression load without buckling when pinned on both ends. Should not deflect by more than 5 mm under a 5N lateral force under bending when constrained as a cantilever beam at the root. Find the most optimal geometry from the list of geometries and then optimize the cross-section further using the hybrid optimizer to get the most lightweight design. Check 20 designs minimum among the catalog and then do at least 30 further analysis fine-tuning the cross-section to get the most lightweight design that passes the test cases

User answers 2026-12-03: hub radius 35 mm; the 5 N lateral force is along z (web plane, stiff axis), downwards; add a min_iterations key so the shape phase runs at least 30 designs.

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
   "text": "should not deflect by more than 5 mm under a 5N lateral force under bending when constrained as a cantilever beam at the root (tip load along -z, web plane, user answer 2026-12-03): k >= 5 N / 5 mm = 1 N/mm",
   "expr": "abs(force_z) / abs(tip_uz)",
   "op": ">=",
   "limit": 1.0,
   "units": "N/mm"
  },
  {
   "name": "buckling",
   "text": "withstands 25 N of compression load without buckling when pinned on both ends",
   "expr": "buckling_load",
   "op": ">=",
   "limit": 25.0,
   "units": "N"
  },
  {
   "name": "coiling on hub",
   "text": "coils on a 35 mm radius hub (user answer 2026-12-03)",
   "expr": "F_hub",
   "op": "<",
   "limit": 1,
   "units": "-"
  }
 ]
}
```

## Result

- Best design: **L028/Y001/TRAC(8,62.63,30,62.63,30)** (iteration 35): material L028, layup Y001 = [0/0/0] (h = 0.10499999999999998 mm), geometry S035 (R 62.63 mm, flattened width 73.59 mm), L 1000 mm; TRAC shape phase design w 8.00 mm, R_A 62.63 mm, theta_A 30.00 deg, R_B 62.63 mm, theta_B 30.00 deg (s_A 32.79, s_B 32.79 mm) (base iteration 1)
- Objective (minimize mass): 0.0137911
- Tip stiffness FE 1.000029417363425 N/mm (beam theory 1.006); buckling 25.000882616421084 (B LOWER BOUND: path passed the cutoff 25 (= 1 x requirement) on the 3.1 mm B mesh still rising; stopped there by design); F_governing / F_hub: see objcon.json

## Verification records

- iteration 1 L028/Y001/R013: done, verdict agree Code for Project/12-03-26 (Orchestrator)/trac_1m_comp25N_k1_hub35/iterations/it001/it001_L028_Y001_R013_verification_report.md
- iteration 13 L021/Y033/R013: done, verdict agree Code for Project/12-03-26 (Orchestrator)/trac_1m_comp25N_k1_hub35/iterations/it013/it013_L021_Y033_R013_comparison.md
- iteration 21 L028/Y001/TRAC(8.25,43.98,44.7,43.98,44.7): done, verdict agree Code for Project/12-03-26 (Orchestrator)/trac_1m_comp25N_k1_hub35/iterations/it021/it021_L028_Y001_S021_comparison.md
- iteration 27 L028/Y001/TRAC(9.21,26.69,52.11,66.06,30.48): done, verdict agree Code for Project/12-03-26 (Orchestrator)/trac_1m_comp25N_k1_hub35/iterations/it027/it027_L028_Y001_S027_comparison.md
- iteration 39 L028/Y001/TRAC(5,43.21,50,43.21,50): done, verdict agree Code for Project/12-03-26 (Orchestrator)/trac_1m_comp25N_k1_hub35/iterations/it039/comparison/it039_L028_Y001_S039_comparison.md
- iteration 35 L028/Y001/TRAC(8,62.63,30,62.63,30): done, verdict agree Code for Project/12-03-26 (Orchestrator)/trac_1m_comp25N_k1_hub35/iterations/it035/comparison/it035_L028_Y001_S035_comparison.md
- iteration 35 L028/Y001/TRAC(8,62.63,30,62.63,30): done, verdict agree Code for Project/12-03-26 (Orchestrator)/trac_1m_comp25N_k1_hub35/iterations/it035/comparison_allcases/it035_L028_Y001_S035_comparison.md

## Convergence

```json
{
 "1": {
  "ok": true,
  "size": 3.0,
  "fine": 1.8,
  "dk": 0.0006468908024936937,
  "dF": 0.05703002988774064,
  "F_coarse": 0.012648565758078007,
  "F_fine": 0.013369913841298249,
  "F_floor": 0.5,
  "F_low": true
 },
 "35": {
  "ok": true,
  "size": 3.1,
  "fine": 1.86,
  "dk": 0.00014991369399153243,
  "dF": 0.04551902528892127,
  "F_coarse": 0.013846770969008349,
  "F_fine": 0.01447706248691654,
  "F_floor": 0.5,
  "F_low": true
 }
}
```

Best design in words: a 1 m TRAC of L028 (Toray Cetex TC1225, M55JB fibre) [0/0/0] (h 0.105 mm, the web is the bonded double laminate), web 8 mm, two symmetric 30 deg flanges of radius 62.63 mm. Mass 13.791 g; tip stiffness 1.00003 N/mm (limit 1 N/mm); buckling >= 25.0009 N (lower bound, limit 25 N); F_governing 0.0203, F_hub 0.3358 on the 35 mm hub. All constraints are active at their limits (stiffness and buckling), so the design sits on the edge of feasibility by construction.

## History of the search (ledger.csv)

**Catalog phase (iterations 1-20, 20 catalog designs as asked).** Only TRAC geometries (R IDs) were screened. All 20 were feasible. The lightest was iteration 1, L028/Y001/R013: 15.210 g, k 1.078 N/mm, buckling >= 32.77 N. Thicker layups (Y016, Y031-Y035) and other materials (L021, L006, L009, L011, L002, L017, L030) were all heavier (19.65-25.04 g). Abaqus verified iterations 1 and 13 (agree).

**Shape phase (iterations 21-50, 30 designs as asked).** TRAC shape optimizer (hybrid BO) on x = (w, R_A, theta_A, R_B, theta_B) from the best catalog design, laminate fixed at L028/Y001.
- it021-it023: the optimizer's symmetric points walked the mass down to 13.874 g (it023), all feasible.
- it024-it027: the optimizer moved to asymmetric flanges (R_A != R_B, theta_A != theta_B). The beam-theory screen predicted k >= 1, but the FE lost 10-24% of the stiffness (k 0.654-0.883 N/mm): the shear centre moves off the load line and the tip twists. Abaqus confirmed the it027 result (agree). Four consecutive suggestions had probability of feasibility 0.000.
- From it028 on, by user decision (2026-12-03), the designs are hand-picked **symmetric** overrides (recorded with --override): R from a beam-theory bisection on k_cal = 0.994 k_screen >= 1 (the symmetric FE/beam ratio is 0.9940 throughout), w and theta swept.
- What the sweep taught: the pinned-pinned buckling is governed by the web/flange local mode, and the longest web that still passes 25 N grows with the flange angle:

| theta | web that passes | web that fails | lightest feasible |
|---|---|---|---|
| 30 deg | 7, 8 (narrow window) | 7.5, 8.15, 8.25, 8.5, 9 | **13.791 g (it035)** |
| 31 deg | - | 9 | - |
| 32.5 deg | 10 | 11, 12 | 13.814 g (it040) |
| 33.75 deg | 11 | - | 13.819 g (it049) |
| 35 deg | 10, 11 | 12 | 13.844 g (it047) |
| 37.5 deg | 12 | - | 13.872 g (it048) |
| 40 deg | 12 (and 6) | - | 13.924 g (it045) |

  With the web capped at w <= 12 mm (variable bound), every steeper flange is heavier, so the theta = 30 deg lower bound with w = 8 mm (it035) is the optimum found. theta < 30 deg is outside the variable bounds. The screen predicted masses to about 0.001 g.
- Mass saving of the shape phase: 15.210 g -> 13.791 g (-9.3%).

**Mesh convergence:** iterations 1 and 35 converged (it035: 3.1 -> 1.86 mm, tip stiffness 0.01%, F 4.6%).

## Limitations

- **Buckling values are lower bounds.** The fast pipeline stops the path at the cutoff (25-28 N) by design; it035's 25.0009 N means "no buckling up to 25 N", not the buckling load. Margin above 25 N is not known and is likely small (the neighbours w 7.5 and 8.15 stall at 24.55 and 24.97 N).
- **Stalls treated as failures.** "B STALL" designs (no convergence beyond a load, limit point not traced) were counted as infeasible, conservatively; some may be numerical. Several stalls are within 0.1-2% of 25 N, so the true feasible region may be slightly larger.
- **No Abaqus buckling check.** The Abaqus export cannot map pinned-pinned ends ("pinned ends are not mapped"), so all 7 Abaqus verifications (it001, it013, it021, it027, it039, it035 x2, all agree) cover the cantilever bending case only. The buckling constraint rests on OpenSees alone.
- **Stiffness is active.** FE k 1.00003 N/mm; Abaqus gives a 0.5% more flexible tip (5.025 vs 5.000 mm), i.e. about 0.995 N/mm. In Abaqus the design misses the 5 mm limit by 0.025 mm; build margin in (e.g. R 62.8 mm) before manufacture.
- **Asymmetric TRACs** lose 10-24% of k to shear-centre twist under a z tip load; the beam-theory screen does not see this. Keep TRACs symmetric for tip-load stiffness requirements.
- Perfect geometry otherwise (imperfection seeded only for the buckling path), linear-elastic material, no bonding/web delamination model, no coiling dynamics; coiling check is the Hashin index of the flattened-and-coiled laminate on the 35 mm hub (F_hub 0.336).
- Tool change made during the study (uncommitted, regression tests not run): `min_iterations` key in requirements.json, read by shape_opt.py stop_test and validated in study.py (also requirements_template.json, PROTOCOL.md 3b).

## Pending

- Optional: an Abaqus Riks buckling check of it035 with pinned ends (needs a pinned-end mapping in the export tool; not available).
- Optional: re-run the near-25 N stalls (it036 w 8.15, it042, it050) with a finer path to see whether the stalls are physical.
- Run regression-tests before committing the min_iterations tool change (separate commit).
