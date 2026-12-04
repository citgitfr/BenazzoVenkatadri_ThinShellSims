# TRAC shape optimization after the discrete search: implementation plan

Status 2026-12-03 (Federico, with Claude): codes written, **wired into study.py, PROTOCOL.md section 3b,
README, hook card and the requirements template**, and tested live. Study
`12-02-26 (Orchestrator)/trac_shape_test_comp50N_k10_tors1deg_hub40`, shape budget 4:
41.74 g (catalog R014) -> 37.36 g (it005, -10.5%), feasible, converged, Abaqus agree (see 7b).
Sections 5-6 below describe the wiring as built.

## 1. Goal

Today the orchestrator picks the best catalog combination: material L###, layup Y### and
cross-section T/R/M/C###. When that winner is a **TRAC**, a new phase keeps its material and
layup and moves the cross-section continuously to a better TRAC that is not in the catalog. The
two flanges may differ.

    discrete loop (unchanged) --STOP--> shape phase (TRAC only) --> finalize (best of both phases)

## 2. Design variables (asymmetric TRAC)

Catalog convention (make_boom_catalog.build): web from (0, -w) to (0, 0). Flange A leaves the
web tip toward +y and flange B toward -y, both tangent to the web.

    x = (w, R_A, theta_A, R_B, theta_B)      [mm, mm, deg, mm, deg]   5 variables

- `equal_flange_length: true` sets theta_B = s_A / R_B, so 4 variables. Both flanges then
  flatten to the same strip width, the catalog's flatten rule. Default **false**: the two
  stacked tapes still flatten and coil, but with different widths, and the packaged width is
  w + max(s_A, s_B). The user asked for asymmetric flanges, so the flatten rule is relaxed by
  default.
- Default bounds, relative to the discrete winner x0 (overridable in requirements.json):
  w in [max(2, 0.5 w0), 2 w0], R in [0.5 R0, 2 R0], theta in [30, 200] deg.
- Geometric validity (exact, checked for every point): no flange crosses the web plane or the
  other flange, no self-intersection (the make_boom_catalog tests on the polylines), width /
  height limits from requirements.json, R >= R_min_coil. R_min_coil is the smallest radius with
  F_hub < 1 for the fixed laminate, solved once by bisection.
- Values are rounded to 0.01 mm / 0.01 deg before an FE run, as the catalog prints them, so a
  design can be reproduced and built.

## 3. Hybrid optimizer

### Stage 1: gradient-based, on the corrected screen (seconds)
- The screen model is design_screen.py's closed forms on the TRAC built from x (same functions,
  so the calibration stays consistent): mass (exact), k_est (Timoshenko), P_col / P_loc (TRAC
  knockdown), F_flat / F_hub (exact CLT), twist (Vlasov, warping restrained), width / height.
- **Local multiplicative correction at the incumbent** (first-order multi-fidelity correction):
  c_q = q_FE(x0) / q_screen(x0) for k, buckling and twist, from the discrete winner's FE run.
  A buckling value that is only a LOWER BOUND (B path cut at the requirement) gives a
  conservative c_b. The corrected prediction is c_q * q_screen(x).
- Method: SLSQP (scipy), multi-start (incumbent + 15 Latin-hypercube points), finite-difference
  gradients on normalized variables. Objective: the study's objective (mass by default).
  Constraints: the corrected estimates with a safety factor (default 1.05) on k, buckling and
  twist, plus the exact F_flat, F_hub and limits.
- Outputs `shape/stage1.json`: the best x*, its predictions, the active constraints and the
  sensitivities d(obj, g)/dx at x*. It also gives a trust region for stage 2 (bounds
  intersected with x* +- 35% of the range).

### Stage 2: constrained Bayesian optimization on the FE (tens of hours for buckling-bound TRACs)
- Plain FE gradient descent is ruled out: OpenSees has no sensitivities, so each gradient
  costs n+1 FE runs (40 min each when buckling runs), and remeshing makes the response jumpy.
- **Residual GPs (multi-fidelity).** For each FE output q in {k_fe, buckling_fe, twist_fe,
  F_sim, F_loadcases}, a GP models r_q(x) = log(q_FE / q_screen) on normalized x (Matern 5/2,
  ARD length scales, noise term; hyperparameters by maximum marginal likelihood, numpy/scipy
  only, since package installs are not allowed during a study). The screen carries the trend;
  the GP learns where the closed forms are wrong. The prior mean is log c_q.
- **Exact quantities are never modelled:** mass, F_flat, F_hub and geometric limits.
- **Acquisition.** For an exact objective (mass): cEI(x) = max(f_best - f(x), 0) * PoF(x),
  where PoF = product over constraints of P(q_pred meets the requirement). While no feasible
  FE point exists: maximize PoF. For a modelled objective (stiffness or buckling, maximize): EI
  on the log value times PoF. Maximized by multi-start L-BFGS-B over the trust region plus a
  Sobol cloud. Candidates within 1% (normalized) of an evaluated point are rejected.
- **Censored data.** A skipped buckling run (the design already violates another constraint)
  gives no buckling observation. A B LOWER BOUND is used as an observation at the bound, which
  is conservative.
- **Initial set:** the incumbent (already run), the stage-1 optimum, and 3 space-filling
  points in the trust region that the corrected screen predicts feasible.
- **Stop:** shape budget (default 20 FE iterations); max cEI < 0.5% of f_best on 3 consecutive
  suggestions; or best improved < 1% over 8 shape iterations.
- The best shape design then goes through the existing rules: `converge` (mesh x 0.6) and
  `verify --all-cases` (Abaqus) before finalize. Because finalize keeps the overall best, a
  shape design wins only once it is feasible, sane and converged.

## 4. Codes (written)

| file | content |
|---|---|
| `tools/trac_shape.py` | TRACShape family: x <-> geometry dict (boom_data format, id `S###`), validity checks, polylines, screen quantities through design_screen functions, shell-mesh `branched` spec (same chains and flip / web convention as shell_mesh.boom_section TRAC), mesh size, R_min_coil |
| `tools/shape_opt.py` | `stage1` (SLSQP multi-start), GP (Matern 5/2 ARD), residual models, `suggest` (cEI x PoF), CLI: `shape_opt.py stage1|suggest|status <study>`; state in `<study>/shape/` |

## 5. Wiring into study.py (to do, needs the user's OK)
1. requirements.json: optional block
   `"shape_optimization": {"enabled": true, "max_iterations": 20, "equal_flange_length": false,
   "bounds": {...}, "safety": 1.05}`; checked in validate_requirements.
2. `next_action`: when the catalog loop says STOP, shape is enabled, the best is a TRAC and
   the shape phase is not done, the next action is `study.py shape-init`.
3. `shape-init`: requires the stop and the best TRAC to be converged, fixes material / layup /
   x0, runs stage 1, sets `st['shape']`.
4. `candidates` in the shape phase runs `shape_opt.py suggest` and lists the point with its
   predictions. `choose --shape "w,RA,thA,RB,thB" --reason ".."` builds design.json / case.json
   with the branched section (geometry `S###`, type TRAC). Points outside the bounds or
   invalid are refused.
5. `_boom_args` returns [] for shape designs: web facets come from the strip labels, as for
   custom CTM designs. The visualize / failure / objcon / buckling steps are otherwise unchanged.
6. `record`: same ledger; shape iterations skip the per-best convergence (as custom mode);
   shape stop rule; `shape/history.json` is appended for the GPs.
7. `finalize`: refuses while an enabled shape phase is unfinished (unless --force-reason).

## 6. PROTOCOL / docs (to do)
New PROTOCOL.md section 3b (shape phase), README line, hook CARD line, and a Running Log entry.

## 7. Validation (to do)
1. Offline (done with this commit): stage 1 and the GP on study
   `boom_1m_comp50N_k10_tors1deg_hub40` (winner it020, L021 / Y001 / R014). It checks that
   x0 reproduces R014's screen values, that the branched spec reproduces boom_section('R014')
   node for node, and that stage 1 gives a lighter predicted-feasible TRAC.
2. Live: a short study (that prompt, shape budget 8) to run the stage-1 point and some BO
   points through the full FE pipeline, then one Abaqus verification of the best shape design.

## 7a. Offline test results (2026-12-02)
- `trac_shape` at x0 = R014 reproduces it020's screen values exactly, and its branched spec gives
  the same shell-mesh section as boom_section('R014') (same points, flips, labels, b and mesh size).
- Changes made after the first stage-1 run:
  - The first run went to a 20 mm stub flange A with the web at its bound, outside the range where
    the TRAC buckling formula is valid. So stage 1 now stays within +-25% of each range around the
    incumbent (the correction is local), and `min_flange_ratio` (default 0.5) keeps it a TRAC.
  - The screen now includes Iyz for asymmetric sections. design_screen.py ignores Iyz: an open
    point for the asymmetric catalog rows.
- Stage 1: symmetric TRAC, w 23.4, R 68.8 mm, theta 78.3 deg, 38.5 g (-7.9%), with k and buckling
  active. On this problem asymmetry did not pay off at screen level (Iyz lowers the z-stiffness).
- Stage 2 on a synthetic FE (screen x a bias field that penalizes asymmetry and favours a long
  web): feasible 37.4 -> 35.8 -> 34.9 -> 34.5 g in 4 runs, then 3 boundary probes, then the stop.
  The trust region expanded twice along w, to the bound 2 w0 = 34 mm.
- Cost: stage 1 25 s; a suggestion 20-70 s (negligible next to a 40 min buckling FE run).

## 7b. Live test results (2026-12-03)
- Stage-1 point (it002): 38.41 g. The FE matched the corrected screen (k 10.56 vs 10.50, buckling >= 52.1 vs 52.5).
- BO: it003, a long web, stalled at 22.4 N buckling on a linear path (possibly numerical; used as an observation,
  which is conservative). it004 37.60 g; it005 37.36 g (k 10.01 active, buckling >= 52.3 LB). The last acquisition
  was 0.26% of the best.
- it005 converged (dk 0.03%). Abaqus at 1 CPU, static / torsion / axial: all agree.
- Minor issues found: next_action STOP branch shows shape-init before a due verification; shape_choose does not
  block on verification_due; no Abaqus buckling script for pinned ends (pre-existing); STALL handling in the GP.

## 8. Open decisions for the user
- Does the shape phase count against the 100-iteration hard limit, or have its own budget
  (implemented: its own, default 20)?
- Keep equal_flange_length false by default?
- Is the 1.05 stage-1 safety factor acceptable (the stage-2 GP removes most of the bias)?
- min_flange_ratio 0.5 (shorter flange >= half the longer) and the web upper bound 2 w0: keep them?
- Fix the Iyz omission in design_screen.py too (affects the asymmetric catalog TRACs)?
