"""
Hybrid shape optimizer of the TRAC shape phase (plan: .claude/orchestrator/TRAC_SHAPE_PLAN.md).
Written 2026-12-02 (Federico, with Claude). Run with the shells python. State: <study>/shape/.

    shape_opt.py init <study> [--base-iter N] [--equal-flange-length] [--budget 20] [--safety 1.05]
                              [--bounds '{"w": [8, 30], ...}'] [--starts 16]
        fixes material / layup / starting TRAC from the study's best (discrete) iteration, records
        that iteration as the first observation, runs stage 1, writes shape/config.json, stage1.json
    shape_opt.py stage1 <study>             re-run stage 1 (e.g. after changing config.json)
    shape_opt.py observe <study> <iter> [--x "w,RA,thA,RB,thB"]
        adds an evaluated iteration (design.json after study.py record) to shape/history.json
    shape_opt.py suggest <study> [--n-cloud 4000]
        stage 2: next design from the residual GPs (cEI x PoF), written to shape/suggestion.json
    shape_opt.py status <study>             observations, best, stop test

Stage 1 (gradient based, seconds): SLSQP, multi-start, on design_screen's closed forms corrected at the
incumbent by c_q = q_FE(x0) / q_screen(x0) (k, buckling, twist), with a safety factor on those three.
Stage 2 (Bayesian, one FE design per suggestion): for each FE output q a GP (Matern 5/2, ARD) models
r_q(x) = log q_FE - log q_screen(x) (k, buckling, twist) or log q_FE (F_sim, load-case F: no closed form).
Mass, F_flat, F_hub and the geometry are exact and never modelled. Acquisition: exact objective (mass):
cEI = max(f_best - f(x), 0) * PoF(x); no feasible observation yet: PoF; modelled objective (stiffness or
buckling, maximize): EI of log q times PoF of the other constraints.
Units: N, mm, MPa, deg; mass kg.
"""
import argparse
import datetime as dt
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import minimize
from scipy.stats import norm, qmc

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import trac_shape as ts     # noqa: E402

SAFETY = 1.05               # stage 1: corrected estimates must beat the requirement by this factor
F_MAX = 0.98                # exact coiling indices must stay below this (rounding of the FE geometry)
STAGE1_STEP = 0.25          # stage 1 stays within +- this fraction of each range around the incumbent: the
                            # FE/screen correction c_q is local (first-order multi-fidelity correction)
TR_PAD = 0.2                # stage-2 trust region: box of {x0, x*_stage1} padded by this fraction of the range
MIN_DIST = 0.01             # suggestions closer than this (unit space) to an observation are rejected
ACQ_TOL = 0.005             # stop test: max cEI < ACQ_TOL x f_best on STOP_STREAK consecutive suggestions
STOP_STREAK, STOP_WINDOW, STOP_IMPROVE = 3, 8, 0.01
MIN_SHAPE_RUNS = 5          # the acquisition stop test applies only after this many shape FE designs
N_CLOUD = 1024              # Sobol candidates per suggestion (power of 2), then L-BFGS-B polish of the best 8
# prior std of the residual log-ratios (used while the data cannot fit hyperparameters, n < 2 d + 2):
# k: screen/FE ratio 0.92-0.99 over 32 very different designs; twist and buckling estimates are cruder.
PRIOR_STD = {'k': 0.05, 'twist': 0.3, 'buckling': 0.4, 'F': 1.0}
PRIOR_LS, NOISE_STD = 0.5, 0.02


def jload(p):
    return json.loads(Path(p).read_text(encoding='utf-8'))


def jsave(p, d):
    Path(p).write_text(json.dumps(d, indent=1, default=float), encoding='utf-8')


# --- Gaussian process (numpy / scipy only) --------------------------------------------------

def matern52(A, B, ls, sf2):
    d = np.sqrt(np.maximum(((A[:, None, :] - B[None, :, :]) / ls) ** 2, 0).sum(-1))
    r5 = math.sqrt(5.0) * d
    return sf2 * (1 + r5 + r5 ** 2 / 3.0) * np.exp(-r5)


class GP:
    """Zero-mean GP on y - m0 (m0 fixed prior mean), Matern 5/2 ARD kernel, Gaussian noise.
    Hyperparameters by maximum marginal likelihood when n >= 2 d + 2, else the priors."""

    def __init__(self, m0, prior_std, dim):
        self.m0, self.dim = float(m0), dim
        self.ls = np.full(dim, PRIOR_LS)
        self.sf2, self.sn2 = prior_std ** 2, NOISE_STD ** 2
        self.prior_std = prior_std
        self.X = np.zeros((0, dim))
        self.y = np.zeros(0)
        self.fitted = False

    def _nll(self, th):
        ls, sf2, sn2 = np.exp(th[:self.dim]), np.exp(2 * th[self.dim]), np.exp(2 * th[self.dim + 1])
        K = matern52(self.X, self.X, ls, sf2) + (sn2 + 1e-10) * np.eye(len(self.y))
        try:
            Lc = np.linalg.cholesky(K)
        except np.linalg.LinAlgError:
            return 1e10
        a = np.linalg.solve(Lc.T, np.linalg.solve(Lc, self.y - self.m0))
        # weak log-normal prior on the length scales keeps them O(1) with few points
        pen = 0.5 * np.sum((th[:self.dim] - math.log(PRIOR_LS)) ** 2) / 1.0 ** 2
        return 0.5 * (self.y - self.m0) @ a + np.log(np.diag(Lc)).sum() + pen

    def fit(self, X, y):
        self.X, self.y = np.atleast_2d(np.asarray(X, float)), np.asarray(y, float)
        n = len(self.y)
        if n >= 2 * self.dim + 2:
            bounds = [(math.log(0.05), math.log(5.0))] * self.dim + \
                     [(math.log(1e-3), math.log(3.0)), (math.log(1e-3), math.log(0.5))]
            rng = np.random.default_rng(0)
            best = None
            for k in range(6):
                th0 = np.r_[np.log(self.ls) if k == 0 else rng.uniform(math.log(0.1), math.log(2.0), self.dim),
                            math.log(max(np.std(self.y), self.prior_std * 0.3)), math.log(NOISE_STD)]
                r = minimize(self._nll, th0, method='L-BFGS-B', bounds=bounds)
                if best is None or r.fun < best.fun:
                    best = r
            th = best.x
            self.ls, self.sf2, self.sn2 = np.exp(th[:self.dim]), np.exp(2 * th[self.dim]), np.exp(2 * th[self.dim + 1])
            self.fitted = True
        K = matern52(self.X, self.X, self.ls, self.sf2) + (self.sn2 + 1e-10) * np.eye(n)
        self.Lc = np.linalg.cholesky(K)
        self.alpha = np.linalg.solve(self.Lc.T, np.linalg.solve(self.Lc, self.y - self.m0))
        return self

    def predict(self, Xs):
        Xs = np.atleast_2d(Xs)
        if len(self.y) == 0:
            return np.full(len(Xs), self.m0), np.full(len(Xs), self.sf2)
        Ks = matern52(Xs, self.X, self.ls, self.sf2)
        mu = self.m0 + Ks @ self.alpha
        v = np.linalg.solve(self.Lc, Ks.T)
        var = np.maximum(self.sf2 - (v * v).sum(0), 1e-12)
        return mu, var


# --- study context ------------------------------------------------------------------------

class Context:
    """Family, screen model, requirements and the FE-quantity list of one study's shape phase."""

    def __init__(self, sd):
        self.sd = Path(sd)
        self.dir = self.sd / 'shape'
        self.cfg = jload(self.dir / 'config.json')
        self.req = jload(self.sd / 'requirements.clean.json')
        c = self.cfg
        self.fam = ts.TRACFamily(c['g0'], c['bounds'], c['equal_flange_length'],
                                 min_flange_ratio=c.get('min_flange_ratio', ts.MIN_FLANGE_RATIO))
        self.Lm = ts.laminate(c['material'], c['layup'])
        self.model = ts.ScreenModel(self.fam, self.Lm, self.req)
        rq = self.req['requirements']
        self.obj = self.req.get('objective', {'sense': 'minimize', 'quantity': 'mass'})
        # constraints on FE outputs: (name, proxy key in the screen or None, sense, limit)
        q = []
        if (rq.get('bending_stiffness') or {}).get('min_N_per_mm'):
            q.append(('k', 'k_est_N_mm', '>=', float(rq['bending_stiffness']['min_N_per_mm'])))
        if rq.get('buckling'):
            prox = 'buckling_est' if rq['buckling'].get('load') == 'compression' else None
            q.append(('buckling', prox, '>=', float(rq['buckling']['min_value'])))
        if rq.get('torsional_stiffness'):
            q.append(('twist', 'twist_est_deg', '<=', float(rq['torsional_stiffness']['max_twist_deg'])))
        q.append(('F_sim', None, '<', 1.0))
        for lc in (['torsion'] if rq.get('torsional_stiffness') else []) + \
                [c_['name'] for c_ in rq.get('failure_load_cases') or []]:
            q.append((f'F_{lc}', None, '<', 1.0))
        self.quantities = q
        self.R_hub = (rq.get('coiling') or {}).get('hub_radius_mm')

    def history(self):
        f = self.dir / 'history.json'
        return jload(f)['observations'] if f.exists() else []

    def objective_exact(self):
        return self.obj.get('quantity', 'mass') == 'mass'

    def exact(self, x):
        """screen quantities + exact feasibility (geometry, coiling) of x"""
        e = self.model.evaluate(x)
        ok = not e['problems'] and e['F_flat'] < F_MAX and (e['F_hub'] is None or e['F_hub'] < F_MAX)
        return e, ok


def corrections(ctx, obs0):
    """c_q = FE / screen at the incumbent for the quantities with a closed form."""
    e = ctx.model.evaluate(np.array(obs0['x']))
    out = {}
    for name, prox, _, _ in ctx.quantities:
        v = obs0['fe'].get(name)
        if prox and v and e.get(prox):
            out[name] = v / e[prox]
    return out


# --- observations -------------------------------------------------------------------------

def observation(sd, it, x):
    """FE outputs of a recorded iteration (design.json / objcon.json)."""
    idir = Path(sd) / 'iterations' / f'it{it:03d}'
    d = jload(idir / 'design.json')
    oc = jload(idir / 'objcon.json') if (idir / 'objcon.json').exists() else {}
    Q = {k: (v.get('value') if isinstance(v, dict) else v) for k, v in oc.get('quantities', {}).items()}
    fe = {'k': d.get('k_fe'), 'twist': d.get('tip_twist_deg'), 'F_sim': Q.get('F_sim')}
    kind = d.get('buckling_kind', '') or ''
    # skipped runs give no buckling value; a B LOWER BOUND is used at the bound (conservative)
    fe['buckling'] = d.get('buckling_value') if d.get('buckling_value') and not kind.startswith('skipped') else None
    for k, v in (d.get('loadcase_F') or {}).items():
        fe[f'F_{k}'] = v
    return dict(iter=it, x=[float(v) for v in x], fe=fe, buckling_kind=kind, feasible=d.get('feasible'),
                sane=not d.get('sanity'), objective=d.get('objective'), mass=(oc.get('objective') or {}).get('value'),
                geometry=d.get('geometry'))


def add_observation(ctx, ob):
    f = ctx.dir / 'history.json'
    h = jload(f) if f.exists() else {'observations': []}
    h['observations'] = [o for o in h['observations'] if o['iter'] != ob['iter']] + [ob]
    jsave(f, h)


# --- stage 1 ------------------------------------------------------------------------------

def stage1(ctx, starts=16, seed=0):
    fam, c = ctx.fam, ctx.cfg
    corr, safety = c['corrections'], c['safety']
    sgn = 1.0 if ctx.obj.get('sense', 'minimize') == 'minimize' else -1.0
    qn = ctx.obj.get('quantity', 'mass')
    lim = ctx.req.get('limits', {}) or {}

    def ev(u):
        return ctx.model.evaluate(fam.from_unit(np.clip(u, 0, 1)))

    def f(u):
        e = ev(u)
        if qn == 'mass':
            return e['mass_kg'] / c['f_scale']
        key = {'bending_stiffness': ('k', 'k_est_N_mm'), 'buckling': ('buckling', 'buckling_est')}[qn]
        return sgn * corr.get(key[0], 1.0) * (e[key[1]] or 0.0) / c['f_scale']

    def cons(u):
        e = ev(u)
        g = []
        for name, prox, op, limv in ctx.quantities:
            if not prox or e.get(prox) is None:
                continue
            v = corr.get(name, 1.0) * e[prox]
            g.append(v / (safety * limv) - 1 if op == '>=' else limv / (safety * v) - 1)
        g.append(1 - e['F_flat'] / F_MAX)
        if e['F_hub'] is not None:
            g.append(1 - e['F_hub'] / F_MAX)
        if lim.get('max_width_mm'):
            g.append(1 - e['width_mm'] / lim['max_width_mm'])
        if lim.get('max_height_mm'):
            g.append(1 - e['height_mm'] / lim['max_height_mm'])
        if fam.min_ratio:
            g.append(fam.flange_ratio(fam.from_unit(np.clip(u, 0, 1))) / fam.min_ratio - 1)
        if fam.equal:                  # derived theta_B inside its bounds
            tB = fam.full(fam.from_unit(np.clip(u, 0, 1)))[4]
            lo, hi = fam.bounds_full[4]
            g += [(tB - lo) / (hi - lo), (hi - tB) / (hi - lo)]
        return np.array(g)

    u0 = np.clip(fam.to_unit(fam.x0), 0, 1)
    step = c.get('stage1_step', STAGE1_STEP)
    blo, bhi = np.maximum(u0 - step, 0), np.minimum(u0 + step, 1)
    pts = [u0] + list(blo + qmc.LatinHypercube(d=fam.dim, seed=seed).random(starts - 1) * (bhi - blo))
    runs = []
    for k, p in enumerate(pts):
        r = minimize(f, p, method='SLSQP', bounds=list(zip(blo, bhi)),
                     constraints=[{'type': 'ineq', 'fun': cons}],
                     options=dict(maxiter=200, ftol=1e-10, eps=1e-5))
        u = np.clip(r.x, 0, 1)
        x = fam.from_unit(u)
        g = cons(u)
        ok = bool(np.all(g >= -1e-6)) and not fam.check(x, lim)
        runs.append(dict(start=k, x=x.tolist(), f=float(f(u)) * c['f_scale'], feasible=ok, g_min=float(g.min()),
                         nit=int(r.nit), msg=str(r.message)))
    good = [r for r in runs if r['feasible']]
    if not good:
        return dict(ok=False, runs=runs, note='no start reached a predicted-feasible design')
    best = min(good, key=lambda r: r['f'])
    xb = np.array(best['x'])
    e = ctx.model.evaluate(xb)
    ub = fam.to_unit(xb)
    g = cons(ub)
    # sensitivities in physical units (central differences)
    sens = {}
    for j, nm in enumerate(fam.names):
        h = 1e-4
        up, dn = ub.copy(), ub.copy()
        up[j], dn[j] = min(ub[j] + h, 1), max(ub[j] - h, 0)
        dx = (up[j] - dn[j]) * (fam.hi[j] - fam.lo[j])
        sens[nm] = dict(objective=float((f(up) - f(dn)) * c['f_scale'] / dx),
                        constraints=((cons(up) - cons(dn)) / dx).tolist())
    names = [n for n, p, _, _ in ctx.quantities if p and e.get(p) is not None] + ['F_flat'] + \
        (['F_hub'] if e['F_hub'] is not None else []) + (['width'] if lim.get('max_width_mm') else []) + \
        (['height'] if lim.get('max_height_mm') else []) + (['flange_ratio'] if fam.min_ratio else []) +         (['theta_B_lo', 'theta_B_hi'] if fam.equal else [])
    pred = {n: corr.get(n, 1.0) * e[p] for n, p, _, _ in ctx.quantities if p and e.get(p) is not None}
    # trust region for stage 2
    lo = np.minimum(xb, fam.x0) - TR_PAD * (fam.hi - fam.lo)
    hi = np.maximum(xb, fam.x0) + TR_PAD * (fam.hi - fam.lo)
    tr = np.c_[np.maximum(lo, fam.lo), np.minimum(hi, fam.hi)]
    x0e = ctx.model.evaluate(fam.x0)
    at_box = [n for j, n in enumerate(fam.names) if (ub[j] <= blo[j] + 1e-6 and blo[j] > 0)
              or (ub[j] >= bhi[j] - 1e-6 and bhi[j] < 1)]
    return dict(ok=True, x=xb.tolist(), at_stage1_box=at_box, x_rounded=fam.rounded(xb).tolist(), describe=fam.describe(xb),
                objective=best['f'], objective_x0=x0e['mass_kg'] if qn == 'mass' else None,
                predicted=pred, screen=e, constraint_names=names, g=g.tolist(),
                active=[n for n, gv in zip(names, g) if abs(gv) < 1e-3], sensitivities=sens,
                trust_region=dict(zip(fam.names, tr.tolist())), n_feasible_starts=len(good), runs=runs)


# --- stage 2 ------------------------------------------------------------------------------

def models(ctx, obs):
    """One residual GP per FE quantity (unit-space inputs)."""
    fam, corr = ctx.fam, ctx.cfg['corrections']
    out = {}
    for name, prox, op, limv in ctx.quantities:
        X, y = [], []
        for o in obs:
            v = o['fe'].get(name)
            if v is None or not v > 0:
                continue
            e = ctx.model.evaluate(np.array(o['x']))
            if prox and not e.get(prox):
                continue
            X.append(fam.to_unit(o['x']))
            y.append(math.log(v) - (math.log(e[prox]) if prox else 0.0))
        if prox:
            m0 = math.log(corr.get(name, 1.0))
            std = PRIOR_STD.get(name, 0.3)
        else:
            m0 = y[0] if y else math.log(0.5)          # F: centred on the incumbent's value
            std = PRIOR_STD['F']
        gp = GP(m0, std, fam.dim)
        if X:
            gp.fit(np.array(X), np.array(y))
        out[name] = (gp, prox, op, limv)
    return out


def predict(ctx, gps, X):
    """log-mean, log-std of every FE quantity and PoF at unit points X (n, d); exact screen data too."""
    fam = ctx.fam
    n = len(X)
    pof = np.ones(n)
    mu_all, sd_all = {}, {}
    scr = [ctx.exact(fam.from_unit(u)) for u in X]
    valid = np.array([ok for _, ok in scr])
    for name, (gp, prox, op, limv) in gps.items():
        m, v = gp.predict(X)
        base = np.array([math.log(e[prox]) if prox and e.get(prox) else 0.0 for e, _ in scr])
        mu, sd = base + m, np.sqrt(v)
        mu_all[name], sd_all[name] = mu, sd
        z = (mu - math.log(limv)) / sd
        pof *= norm.cdf(z) if op == '>=' else norm.cdf(-z)
    return scr, valid, mu_all, sd_all, pof


def best_feasible(obs, sense='minimize'):
    good = [o for o in obs if o.get('feasible') in (True, 1) and o.get('sane') and o.get('objective') is not None]
    if not good:
        return None
    return (min if sense == 'minimize' else max)(good, key=lambda o: o['objective'])


def acquisition(ctx, gps, U, f_best):
    scr, valid, mu, sd, pof = predict(ctx, gps, U)
    qn = ctx.obj.get('quantity', 'mass')
    if ctx.objective_exact():
        f = np.array([e['mass_kg'] for e, _ in scr])
        a = pof * (np.maximum(f_best - f, 0.0) if f_best is not None else 1.0)
    else:
        key = {'bending_stiffness': 'k', 'buckling': 'buckling'}[qn]
        m, s = mu[key], sd[key]
        best = math.log(f_best) if f_best else m.min()
        z = (m - best) / s
        ei = (m - best) * norm.cdf(z) + s * norm.pdf(z)
        # PoF without the objective's own constraint (it is maximized)
        gp, prox, op, limv = gps[key]
        zz = (m - math.log(limv)) / s
        others = pof / np.maximum(norm.cdf(zz), 1e-300)
        a = ei * others
    a = np.where(valid, a, 0.0)
    return a, scr, mu, sd, pof


def expand_trust_region(ctx, obs):
    """Move a trust-region side out by TR_PAD x the range when the best feasible observation (or, with
    none, the latest suggestion) sits on it and the side is inside the bounds. Returns the sides moved."""
    fam, cfg = ctx.fam, ctx.cfg
    tr = np.array([cfg['trust_region'][n] for n in fam.names])
    bf = best_feasible(obs, ctx.obj.get('sense', 'minimize'))
    if bf is None:
        return []
    x, rng, moved = np.array(bf['x']), fam.hi - fam.lo, []
    for j, n in enumerate(fam.names):
        tol = 0.01 * rng[j]
        if x[j] >= tr[j, 1] - tol and tr[j, 1] < fam.hi[j] - 1e-9:
            tr[j, 1] = min(fam.hi[j], tr[j, 1] + TR_PAD * rng[j])
            moved.append(f'{n} upper -> {tr[j, 1]:.4g}')
        if x[j] <= tr[j, 0] + tol and tr[j, 0] > fam.lo[j] + 1e-9:
            tr[j, 0] = max(fam.lo[j], tr[j, 0] - TR_PAD * rng[j])
            moved.append(f'{n} lower -> {tr[j, 0]:.4g}')
    if moved:
        cfg['trust_region'] = dict(zip(fam.names, tr.tolist()))
        jsave(ctx.dir / 'config.json', cfg)
    return moved


def suggest(ctx, n_cloud=N_CLOUD, seed=None):
    obs = ctx.history()
    if not obs:
        raise SystemExit('no observation yet: run shape_opt.py init first')
    fam = ctx.fam
    gps = models(ctx, obs)
    sense = ctx.obj.get('sense', 'minimize')
    bf = best_feasible(obs, sense)
    f_best = bf['objective'] if bf else None
    if ctx.objective_exact() and bf:
        f_best = ctx.model.evaluate(np.array(bf['x']))['mass_kg']     # compare screen mass with screen mass
    moved = expand_trust_region(ctx, obs)
    tr = np.array([ctx.cfg['trust_region'][n] for n in fam.names])
    ulo, uhi = fam.to_unit(tr[:, 0]), fam.to_unit(tr[:, 1])
    rng = np.random.default_rng(seed if seed is not None else len(obs))
    U = ulo + qmc.Sobol(d=fam.dim, seed=rng).random(n_cloud) * (uhi - ulo)
    s1 = ctx.cfg.get('stage1_x')
    if s1:
        U = np.vstack([fam.to_unit(s1), U])
    Uobs = np.array([fam.to_unit(o['x']) for o in obs])
    far = np.min(np.linalg.norm(U[:, None, :] - Uobs[None], axis=-1), axis=1) > MIN_DIST
    U = U[far]
    mode = 'cEI' if (f_best is not None or not ctx.objective_exact()) else 'PoF'
    a, *_ = acquisition(ctx, gps, U, f_best if mode == 'cEI' else None)
    if mode == 'PoF':       # no feasible point yet: most probably feasible, lighter first among near-ties
        _, scr, _, _, pof = acquisition(ctx, gps, U, None)
        fm = np.array([e['mass_kg'] for e, _ in scr])
        a = pof - 0.05 * (fm - fm.min()) / max(np.ptp(fm), 1e-12)
        a = np.where(pof > 0, a, -1)
    order = np.argsort(-a)[:8]

    def neg(u):
        u = np.clip(u, ulo, uhi)
        if np.min(np.linalg.norm(Uobs - u, axis=1)) <= MIN_DIST:
            return 0.0
        if mode == 'PoF':
            _, scr, _, _, p = acquisition(ctx, gps, u[None], None)
            return -float(p[0])
        return -float(acquisition(ctx, gps, u[None], f_best)[0][0])

    best_u, best_a = U[order[0]], a[order[0]]
    for k in order:
        r = minimize(neg, U[k], method='L-BFGS-B', bounds=list(zip(ulo, uhi)), options=dict(maxiter=60))
        if -r.fun > best_a:
            best_u, best_a = np.clip(r.x, ulo, uhi), -r.fun
    x = fam.rounded(fam.from_unit(best_u))
    _, scr, mu, sd, pof = acquisition(ctx, gps, fam.to_unit(x)[None], f_best)
    e, ok = scr[0]
    pred = {n: dict(mean=float(math.exp(mu[n][0])), lo95=float(math.exp(mu[n][0] - 1.96 * sd[n][0])),
                    hi95=float(math.exp(mu[n][0] + 1.96 * sd[n][0])), limit=gps[n][3], op=gps[n][2]) for n in mu}
    rel_acq = float(best_a / f_best) if (mode == 'cEI' and f_best and ctx.objective_exact()) else None
    out = dict(time=dt.datetime.now().isoformat(timespec='seconds'), mode=mode, x=x.tolist(),
               x_full=fam.full(x).tolist(), describe=fam.describe(x), acquisition=float(best_a),
               acquisition_rel=rel_acq, PoF=float(pof[0]), mass_kg=e['mass_kg'], F_flat=e['F_flat'],
               F_hub=e['F_hub'], valid=ok, predicted=pred, f_best=f_best, n_obs=len(obs), trust_region_moved=moved,
               gp=({n: dict(ls=g.ls.tolist(), sf=math.sqrt(g.sf2), sn=math.sqrt(g.sn2), fitted=g.fitted, n=len(g.y))
                    for n, (g, *_) in gps.items()}))
    log = ctx.dir / 'suggestions.json'
    lg = jload(log) if log.exists() else {'suggestions': []}
    lg['suggestions'].append({k: out[k] for k in ('time', 'mode', 'x', 'acquisition', 'acquisition_rel', 'PoF',
                                                   'mass_kg', 'n_obs')})
    jsave(log, lg)
    jsave(ctx.dir / 'suggestion.json', out)
    return out


def stop_test(ctx):
    """(stop?, why) for the shape phase: budget, small acquisition streak, no improvement."""
    obs = [o for o in ctx.history() if o['iter'] != ctx.cfg['base_iter']]
    if len(obs) >= ctx.cfg['budget']:
        return True, f'shape budget of {ctx.cfg["budget"]} FE designs used'
    # requirements "shape_optimization": {"min_iterations": N} (user request 2026-12-03): no early stop
    # (acquisition streak / no-improvement window) before N shape FE designs; the budget still applies.
    if len(obs) < int((ctx.req.get('shape_optimization') or {}).get('min_iterations', 0) or 0):
        return False, ''
    f = ctx.dir / 'suggestions.json'
    s = jload(f)['suggestions'] if f.exists() else []
    tail = s[-STOP_STREAK:]
    if len(obs) >= MIN_SHAPE_RUNS and len(tail) == STOP_STREAK and all(t.get('acquisition_rel') is not None and t['acquisition_rel'] < ACQ_TOL
                                        for t in tail):
        return True, f'expected improvement < {100 * ACQ_TOL:g}% of the best on {STOP_STREAK} suggestions in a row'
    hist = sorted(ctx.history(), key=lambda o: o['iter'])
    sense = ctx.obj.get('sense', 'minimize')
    if len(hist) > STOP_WINDOW:
        b_now, b_then = best_feasible(hist, sense), best_feasible(hist[:-STOP_WINDOW], sense)
        if b_now and b_then and abs(b_now['objective'] - b_then['objective']) <= STOP_IMPROVE * abs(b_then['objective']):
            return True, f'best improved < {100 * STOP_IMPROVE:g}% over the last {STOP_WINDOW} shape designs'
    return False, ''


# --- CLI ----------------------------------------------------------------------------------

def cmd_init(a):
    initialize(Path(a.study), a.base_iter, json.loads(a.bounds) if a.bounds else {}, a.equal_flange_length,
               a.budget, a.safety, a.min_flange_ratio, a.stage1_step, a.starts)


def initialize(sd, base=None, bounds=None, equal_flange_length=False, budget=20, safety=SAFETY,
               min_flange_ratio=ts.MIN_FLANGE_RATIO, stage1_step=STAGE1_STEP, starts=16):
    """Set up <study>/shape/ from the study's best (or base) iteration, record it, run stage 1."""
    sd = Path(sd)
    st = jload(sd / 'state.json')
    base = base or (st.get('best') or {}).get('iter')
    if not base:
        raise SystemExit('no best design in state.json: give --base-iter')
    d = jload(sd / 'iterations' / f'it{base:03d}' / 'design.json')
    if d.get('type') != 'TRAC':
        raise SystemExit(f'iteration {base} is a {d.get("type")}: the shape phase is implemented for TRAC only')
    sys.path.insert(0, str(ts.BOOMS))
    from boom_data import GEOMETRIES
    g0 = next((g for g in GEOMETRIES if g['id'] == d['geometry']), None) or d.get('shape_geometry')
    if g0 is None:
        raise SystemExit(f'geometry {d["geometry"]} not found')
    bounds = bounds or {}
    fam = ts.TRACFamily(g0, bounds, equal_flange_length, min_flange_ratio=min_flange_ratio)
    out = sd / 'shape'
    out.mkdir(exist_ok=True)
    req = jload(sd / 'requirements.clean.json')
    Lm = ts.laminate(d['material'], d['layup'])
    R_hub = (req['requirements'].get('coiling') or {}).get('hub_radius_mm')
    r_coil = ts.min_coil_radius(Lm, R_hub)
    for j, n in ((1, 'R_A'), (3, 'R_B')):            # radii below the coiling limit are never feasible
        if fam.bounds_full[j, 0] < r_coil * 1.02 and n not in bounds:
            fam.bounds_full[j, 0] = min(r_coil * 1.02, fam.bounds_full[j, 1] * 0.99)
    cfg = dict(created=dt.datetime.now().isoformat(timespec='seconds'), base_iter=base, material=d['material'],
               layup=d['layup'], layup_str=d.get('layup_str'), g0=g0, equal_flange_length=equal_flange_length,
               bounds={n: fam.bounds_full[i].tolist() for i, n in enumerate(ts.VARS)}, budget=budget,
               safety=safety, R_min_coil_mm=r_coil, f_scale=1.0, min_flange_ratio=min_flange_ratio,
               stage1_step=stage1_step)
    jsave(out / 'config.json', cfg)
    ctx = Context(sd)
    ob = observation(sd, base, ctx.fam.x0)
    add_observation(ctx, ob)
    cfg['corrections'] = corrections(ctx, ob)
    e0 = ctx.model.evaluate(ctx.fam.x0)
    cfg['f_scale'] = e0['mass_kg'] if ctx.objective_exact() else 1.0
    jsave(out / 'config.json', cfg)
    print(f'shape phase of {sd.name}: base iteration {base} = {d["material"]}/{d["layup"]}/{d["geometry"]} '
          f'({ctx.fam.describe(ctx.fam.x0)})')
    print(f'free variables {ctx.fam.names}; bounds {cfg["bounds"]}; R_min for coiling {r_coil:.2f} mm')
    print('corrections FE/screen at the incumbent: ' + ', '.join(f'{k} {v:.3f}' for k, v in cfg['corrections'].items())
          + (f'  (buckling: {ob["buckling_kind"][:60]})' if ob['buckling_kind'] else ''))
    return run_stage1(sd, starts)


def propose(ctx, n_cloud=N_CLOUD):
    """Next shape design: the stage-1 point while it has not been run, else the stage-2 suggestion.
    Both are written to shape/suggestion.json (study.py choose --shape accepts only that point
    without --override)."""
    s1 = ctx.cfg.get('stage1_x')
    obs = ctx.history()
    if s1 and not any(np.allclose(o['x'], s1, atol=1e-6) for o in obs):
        x = np.array(s1)
        e, ok = ctx.exact(x)
        r1 = jload(ctx.dir / 'stage1.json')
        out = dict(time=dt.datetime.now().isoformat(timespec='seconds'), mode='stage1', x=list(map(float, x)),
                   x_full=ctx.fam.full(x).tolist(), describe=ctx.fam.describe(x), acquisition=None,
                   acquisition_rel=None, PoF=None, mass_kg=e['mass_kg'], F_flat=e['F_flat'], F_hub=e['F_hub'],
                   valid=ok, predicted={k: dict(mean=v, lo95=None, hi95=None,
                                                limit=next(q[3] for q in ctx.quantities if q[0] == k),
                                                op=next(q[2] for q in ctx.quantities if q[0] == k))
                                        for k, v in r1.get('predicted', {}).items()},
                   f_best=None, n_obs=len(obs), trust_region_moved=[], gp={})
        jsave(ctx.dir / 'suggestion.json', out)
        return out
    return suggest(ctx, n_cloud)


def print_suggestion(s):
    print(f'SUGGESTION ({s["mode"]}, {s["n_obs"]} observations): x = {",".join(f"{v:g}" for v in s["x"])}')
    if s.get('trust_region_moved'):
        print(f'  trust region expanded (best design on its edge): {"; ".join(s["trust_region_moved"])}')
    print(f'  {s["describe"]}')
    extra = '' if s['PoF'] is None else (f', PoF {s["PoF"]:.3f}, acquisition {s["acquisition"]:.3g}' + (
        f' ({100 * s["acquisition_rel"]:.2f}% of best)' if s['acquisition_rel'] is not None else ''))
    print(f'  mass {s["mass_kg"]:.5g} kg (best feasible {s["f_best"]}), F_flat {s["F_flat"]:.3f}, F_hub {s["F_hub"]}'
          + extra)
    for n, p in s['predicted'].items():
        band = f'  [95%: {p["lo95"]:.4g} .. {p["hi95"]:.4g}]' if p.get('lo95') is not None else '  (corrected screen)'
        print(f'  {n:12s} {p["mean"]:.4g}{band}  need {p["op"]} {p["limit"]:g}')


def run_stage1(sd, starts=16):
    ctx = Context(sd)
    r = stage1(ctx, starts)
    jsave(ctx.dir / 'stage1.json', r)
    cfg = ctx.cfg
    if not r['ok']:
        cfg['trust_region'] = {n: b for n, b in zip(ctx.fam.names, np.c_[ctx.fam.lo, ctx.fam.hi].tolist())}
        cfg['stage1_x'] = None
        jsave(ctx.dir / 'config.json', cfg)
        print('STAGE 1: ' + r['note'] + '; stage 2 searches the whole box')
        return r
    cfg['trust_region'], cfg['stage1_x'] = r['trust_region'], r['x_rounded']
    jsave(ctx.dir / 'config.json', cfg)
    print(f'STAGE 1 (SLSQP, {r["n_feasible_starts"]}/{len(r["runs"])} starts predicted feasible): {r["describe"]}')
    if r.get('objective_x0'):
        print(f'  mass {r["objective"]:.5g} kg vs incumbent {r["objective_x0"]:.5g} kg '
              f'({100 * (r["objective"] / r["objective_x0"] - 1):+.1f}%, screen)')
    print('  predicted (corrected): ' + ', '.join(f'{k} {v:.4g}' for k, v in r['predicted'].items())
          + f'; F_flat {r["screen"]["F_flat"]:.3f}, F_hub {r["screen"]["F_hub"]}')
    print(f'  active constraints: {r["active"] or "none"}'
          + (f'; at the stage-1 trust box: {r["at_stage1_box"]} (the screen trend continues: stage 2 may go '
             'further)' if r['at_stage1_box'] else ''))
    print(f'  trust region for stage 2: {r["trust_region"]}')
    print(f'stage-1 point x = {",".join(f"{v:g}" for v in r["x_rounded"])}: in a study, study.py candidates '
          'proposes it first (standalone: run its FE, then shape_opt.py observe / suggest)')
    return r


def cmd_stage1(a):
    run_stage1(Path(a.study), a.starts)


def cmd_observe(a):
    ctx = Context(Path(a.study))
    if a.x:
        x = [float(v) for v in a.x.split(',')]
    else:
        d = jload(Path(a.study) / 'iterations' / f'it{a.iter:03d}' / 'design.json')
        x = d.get('shape_x')
        if x is None:
            raise SystemExit(f'iteration {a.iter} has no shape_x in design.json: give --x')
    if len(x) != ctx.fam.dim:
        raise SystemExit(f'x needs {ctx.fam.dim} values ({", ".join(ctx.fam.names)})')
    ob = observation(a.study, a.iter, x)
    add_observation(ctx, ob)
    print(f'observation {a.iter} added: {ctx.fam.describe(x)}; FE ' +
          ', '.join(f'{k} {v:.4g}' for k, v in ob['fe'].items() if v is not None) + f'; feasible {ob["feasible"]}')


def cmd_suggest(a):
    ctx = Context(Path(a.study))
    s = propose(ctx, a.n_cloud)
    print_suggestion(s)
    stop, why = stop_test(ctx)
    print(f'stop test: {"STOP - " + why if stop else "continue"}')


def cmd_status(a):
    ctx = Context(Path(a.study))
    obs = ctx.history()
    print(f'{len(obs)} observations (base iteration {ctx.cfg["base_iter"]}); variables {ctx.fam.names}')
    for o in sorted(obs, key=lambda o: o['iter']):
        print(f'  it{o["iter"]:03d} x={[round(v, 2) for v in o["x"]]} feasible={o["feasible"]} '
              f'objective={o["objective"]} ' + ' '.join(f'{k}={v:.4g}' for k, v in o['fe'].items() if v is not None))
    b = best_feasible(obs, ctx.obj.get('sense', 'minimize'))
    print(f'best feasible: {b and (b["iter"], b["objective"])}')
    print('stop test: %s' % (lambda s: 'STOP - ' + s[1] if s[0] else 'continue')(stop_test(ctx)))


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = ap.add_subparsers(dest='cmd', required=True)
    p = sp.add_parser('init')
    p.add_argument('study')
    p.add_argument('--base-iter', type=int)
    p.add_argument('--equal-flange-length', action='store_true')
    p.add_argument('--budget', type=int, default=20)
    p.add_argument('--safety', type=float, default=SAFETY)
    p.add_argument('--bounds')
    p.add_argument('--starts', type=int, default=16)
    p.add_argument('--min-flange-ratio', type=float, default=ts.MIN_FLANGE_RATIO)
    p.add_argument('--stage1-step', type=float, default=STAGE1_STEP)
    p.set_defaults(f=cmd_init)
    p = sp.add_parser('stage1')
    p.add_argument('study')
    p.add_argument('--starts', type=int, default=16)
    p.set_defaults(f=cmd_stage1)
    p = sp.add_parser('observe')
    p.add_argument('study')
    p.add_argument('iter', type=int)
    p.add_argument('--x')
    p.set_defaults(f=cmd_observe)
    p = sp.add_parser('suggest')
    p.add_argument('study')
    p.add_argument('--n-cloud', type=int, default=N_CLOUD)
    p.set_defaults(f=cmd_suggest)
    p = sp.add_parser('status')
    p.add_argument('study')
    p.set_defaults(f=cmd_status)
    a = ap.parse_args()
    a.f(a)


if __name__ == '__main__':
    main()
