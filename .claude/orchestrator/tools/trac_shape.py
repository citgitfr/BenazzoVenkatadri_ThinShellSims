"""
Continuous, asymmetric TRAC cross-section family for the shape phase of the ThinShellOrchestrator
(plan: .claude/orchestrator/TRAC_SHAPE_PLAN.md). Written 2026-12-02 (Federico, with Claude).

Design vector (catalog conventions of make_boom_catalog.build / shell_mesh.boom_section):

    x = (w, R_A, theta_A, R_B, theta_B)    [mm, mm, deg, mm, deg]

web (0, -w)..(0, 0); flange A leaves the web tip toward +y, flange B toward -y, both tangent to the
web. With equal_flange_length=True, theta_B = s_A / R_B is derived (4 free variables) and both
flanges flatten to the same strip width (the catalog's flatten rule).

What it gives the optimizer (shape_opt.py) and study.py:
  TRACFamily.geometry(x)      boom_data-style dict {'id', 'type': 'TRAC', 'A', 'B', 'w'}
  TRACFamily.check(x)         list of geometric problems (empty = valid)
  screen_geo(g)               the per-geometry record design_screen.geometries() builds
  ScreenModel.evaluate(x)     closed-form quantities of design_screen (mass, k_est, P_col, P_loc,
                              buckling_est, F_flat, F_hub, twist_est, width, height) for the fixed
                              material / layup of the discrete winner
  fe_section(g)               shell-mesh 'branched' spec, identical to shell_mesh.boom_section(g)
                              (web + flange A flipped + flange B), so no catalog row is needed
  branched_mesh_size(g, b)    study.py's element-size rule
  min_coil_radius(...)        smallest flange radius with F_hub (or F_flat) < 1, by bisection
Units: N, mm, MPa, deg; mass kg.
"""
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CLAUDE = HERE.parents[1]
SKILLS = CLAUDE / 'skills'
BOOMS = CLAUDE / 'memory.boom_geometry_catalog'
for d in (HERE, BOOMS, SKILLS / 'laminate-properties', SKILLS / 'failure-check', SKILLS / 'shell-buckling',
          SKILLS / 'shell-mesh', SKILLS / 'shell-bc-load'):
    if str(d) not in sys.path:
        sys.path.insert(0, str(d))
import design_screen as ds          # noqa: E402
import laminate_properties as lp    # noqa: E402
from boom_geometry import walk, arc_length   # noqa: E402
import make_boom_catalog as mbc     # noqa: E402

VARS = ('w', 'R_A', 'theta_A', 'R_B', 'theta_B')
UNITS = ('mm', 'mm', 'deg', 'mm', 'deg')
THETA_BOUNDS = (30.0, 200.0)        # deg, default flange-angle range
MIN_FLANGE_RATIO = 0.5              # default: shorter flange arc length >= 0.5 x the longer one (a TRAC, not
                                    # a tape spring on a web, where the TRAC buckling estimate does not apply)
N_WALK = 40                         # points per arc of the screen polylines (as make_boom_catalog)


# --- family ------------------------------------------------------------------------------------

class TRACFamily:
    """Asymmetric TRAC family around a discrete winner g0 (a boom_data TRAC row)."""

    def __init__(self, g0, bounds=None, equal_flange_length=False, round_digits=2,
                 min_flange_ratio=MIN_FLANGE_RATIO):
        if g0['type'] != 'TRAC':
            raise ValueError(f'{g0.get("id")}: shape phase is implemented for TRAC only (type {g0["type"]})')
        (RA, tA), (RB, tB) = g0['A'][0], g0['B'][0]
        self.g0 = g0
        self.equal = bool(equal_flange_length)
        self.min_ratio = float(min_flange_ratio or 0.0)
        self.digits = round_digits
        self.x0_full = np.array([float(g0['w']), RA, tA, RB, tB])
        w0 = self.x0_full[0]
        default = {'w': [max(2.0, 0.5 * w0), 2.0 * w0], 'R_A': [0.5 * RA, 2.0 * RA], 'theta_A': list(THETA_BOUNDS),
                   'R_B': [0.5 * RB, 2.0 * RB], 'theta_B': list(THETA_BOUNDS)}
        for k, v in (bounds or {}).items():
            if k not in default:
                raise ValueError(f'shape bounds: unknown variable {k!r} (use {", ".join(VARS)})')
            default[k] = [float(v[0]), float(v[1])]
        self.bounds_full = np.array([default[k] for k in VARS])
        self.free = [0, 1, 2, 3] if self.equal else [0, 1, 2, 3, 4]
        self.names = [VARS[i] for i in self.free]
        self.lo, self.hi = self.bounds_full[self.free, 0], self.bounds_full[self.free, 1]
        if np.any(self.lo >= self.hi) or np.any(self.lo <= 0):
            raise ValueError(f'shape bounds must be positive with lower < upper: {dict(zip(self.names, self.bounds_full[self.free].tolist()))}')
        self.x0 = self.x0_full[self.free].copy()
        self.dim = len(self.free)

    # vector helpers
    def full(self, x):
        """free vector -> (w, R_A, theta_A, R_B, theta_B)"""
        x = np.asarray(x, float)
        if not self.equal:
            return x.copy()
        w, RA, tA, RB = x
        return np.array([w, RA, tA, RB, math.degrees(RA * math.radians(tA) / RB)])

    def to_unit(self, x):
        return (np.asarray(x, float) - self.lo) / (self.hi - self.lo)

    def from_unit(self, u):
        return self.lo + np.asarray(u, float) * (self.hi - self.lo)

    def rounded(self, x):
        return np.round(np.asarray(x, float), self.digits)

    def in_bounds(self, x, tol=1e-9):
        x = np.asarray(x, float)
        bad = [f'{n} = {v:g} outside [{lo:g}, {hi:g}]' for n, v, lo, hi in zip(self.names, x, self.lo, self.hi)
               if v < lo - tol or v > hi + tol]
        if self.equal:     # derived theta_B must respect its own bounds
            tB = self.full(x)[4]
            lo, hi = self.bounds_full[4]
            if tB < lo - tol or tB > hi + tol:
                bad.append(f'theta_B = {tB:g} (derived, s_B = s_A) outside [{lo:g}, {hi:g}]')
        return bad

    def geometry(self, x, gid='S000'):
        w, RA, tA, RB, tB = (float(v) for v in self.full(x))
        return dict(id=gid, type='TRAC', A=[(RA, tA)], B=[(RB, tB)], w=w, origin='shape-optimized',
                    source='TRAC shape phase', note=f'continuous TRAC from {self.g0["id"]}')

    def check(self, x, limits=None):
        """Geometric problems of design x (empty list = valid): bounds, crossings, limits."""
        probs = self.in_bounds(x)
        g = self.geometry(x)
        b = build(g)
        probs += b['problems']
        if self.flange_ratio(x) < self.min_ratio - 1e-9:
            probs.append(f'flange arc-length ratio {self.flange_ratio(x):.3f} < {self.min_ratio:g}')
        lim = limits or {}
        y0, y1, z0, z1 = b['bbox']
        if lim.get('max_width_mm') and y1 - y0 > lim['max_width_mm']:
            probs.append(f'width {y1 - y0:.2f} mm > limit {lim["max_width_mm"]}')
        if lim.get('max_height_mm') and z1 - z0 > lim['max_height_mm']:
            probs.append(f'height {z1 - z0:.2f} mm > limit {lim["max_height_mm"]}')
        return probs

    def flange_ratio(self, x):
        f = self.full(x)
        sA, sB = f[1] * f[2], f[3] * f[4]
        return min(sA, sB) / max(sA, sB)

    def describe(self, x):
        f = self.full(x)
        s = ', '.join(f'{n} {v:.2f} {u}' for n, v, u in zip(VARS, f, UNITS))
        sA, sB = f[1] * math.radians(f[2]), f[3] * math.radians(f[4])
        return f'{s} (s_A {sA:.2f}, s_B {sB:.2f} mm)'


# --- geometry ----------------------------------------------------------------------------------

def build(g):
    """make_boom_catalog.build for a TRAC row WITHOUT the equal-arc-length rule (asymmetric flanges
    may flatten to different widths): polylines, webs, bbox and problems."""
    w, A, B = g['w'], g['A'], g['B']
    out = dict(lines=[], webs=[[(0.0, -w), (0.0, 0.0)]], s_A=arc_length(A), s_B=arc_length(B), problems=[])
    a, _ = walk([(R, -math.radians(th)) for R, th in A], heading=math.pi / 2, n=N_WALK)
    b, _ = walk([(R, math.radians(th)) for R, th in B], heading=math.pi / 2, n=N_WALK)
    out['lines'] += [a, b]
    if any(y < -1e-9 for y, _ in a[1:]) or any(y > 1e-9 for y, _ in b[1:]):
        out['problems'].append('a flange crosses the web plane')
    if any(mbc.self_crossing(ln) for ln in out['lines']) or mbc.lines_cross(a, b):
        out['problems'].append('the section intersects itself')
    web = out['webs'][0]
    for ln in out['lines']:          # a flange curling back over 180 deg must not hit the web
        if mbc.lines_cross(ln[1:], web):
            out['problems'].append('a flange hits the web')
            break
    pts = [p for ln in out['lines'] + out['webs'] for p in ln]
    ys, zs = [p[0] for p in pts], [p[1] for p in pts]
    out['bbox'] = (min(ys), max(ys), min(zs), max(zs))
    return out


def screen_geo(g):
    """The record design_screen.geometries() builds for one geometry (same functions)."""
    b = build(g)
    parts = [(np.array(p), 1.0) for p in b['lines']] + [(np.array(p), 2.0) for p in b['webs']]
    radii = [abs(R) for R, _ in g['A'] + g['B']]
    y0, y1, z0, z1 = b['bbox']
    geo = dict(g=g, parts=parts, r_min=min(radii), width=y1 - y0, height=z1 - z0,
               s_total=sum(ds._len(p) * m for p, m in parts), fe_supported=True,
               I1=section_inertia_full(parts, 1.0), props1=None, problems=b['problems'])
    geo['tors'] = ds.torsion_geometry(parts)
    geo['tors']['Cw1'] = ds.open_warping_constant(parts) if not geo['tors']['A_cell'] else None
    geo['shear'] = ds.shear_geometry(parts)
    return geo


def section_inertia_full(parts, t):
    """design_screen.section_inertia plus the product of inertia Iyz = int y z dA and the principal
    moments I1 >= I2 (centroidal). Asymmetric TRACs have Iyz != 0: a tip load along z then also deflects
    the tip along y, and the weakest Euler axis is a principal axis, not y or z."""
    out = ds.section_inertia(parts, t)
    yc, zc, Iyz = out['yc'], out['zc'], 0.0
    for P, m in parts:
        for a, b in zip(P[:-1], P[1:]):
            dA = math.hypot(*(b - a)) * t * m
            ya, yb, za, zb = a[0] - yc, b[0] - yc, a[1] - zc, b[1] - zc
            Iyz += dA * (2 * ya * za + ya * zb + yb * za + 2 * yb * zb) / 6
    c, r = (out['Iyy'] + out['Izz']) / 2, math.hypot((out['Iyy'] - out['Izz']) / 2, Iyz)
    out.update(Iyz=Iyz, I_1=c + r, I_2=c - r)
    return out


def _arcs(part, sign):
    """as shell_mesh._arcs: catalog (R, theta) arcs -> ['arc', signed R, length] segments"""
    return [['arc', sign * R * math.copysign(1, th), R * math.radians(abs(th))] for R, th in part]


def fe_section(g, web_stack='mirror'):
    """shell-mesh 'branched' spec of TRAC g, identical to shell_mesh.boom_section(g): web (laminate
    'web', doubled mirror stack), flange A (flipped) and flange B, both from the web tip, heading +z.
    Returns (spec, smallest radius, total mid-line length b)."""
    w = float(g['w'])
    spec = {'type': 'branched', 'web_stack': web_stack,
            'branches': [{'section': {'type': 'segments', 'segments': [['line', w]], 'start': [0.0, -w],
                                      'heading': 90.0}, 'laminate': 'web'},
                         {'section': {'type': 'segments', 'segments': _arcs(g['A'], -1), 'start': [0.0, 0.0],
                                      'heading': 90.0}, 'laminate': 'flange', 'flip': True},
                         {'section': {'type': 'segments', 'segments': _arcs(g['B'], +1), 'start': [0.0, 0.0],
                                      'heading': 90.0}, 'laminate': 'flange'}]}
    b = w + arc_length(g['A']) + arc_length(g['B'])
    return spec, min(abs(R) for R, _ in g['A'] + g['B']), b


def branched_mesh_size(g, b):
    """study.branched_mesh_size: ~24 elements over b, >= 6 across the shortest flange, >= 2 across the
    web, 0.5-5 mm."""
    flange = min(arc_length(g['A']), arc_length(g['B']))
    s = min(5.0, b / 24.0, flange / 6.0, g.get('w', 1e9) / 2.0)
    return max(0.5, round(s, 1))


# --- laminate and screen model ----------------------------------------------------------------

def laminate(material_id, layup_id):
    """design_screen.Lam of a catalog material and layup (with density, as design_screen.materials)."""
    p, _ = lp.catalog_material(material_id)
    rho, _ = lp._cell(lp.read_catalog(ds.MAT_CATALOG)[material_id]['rho_kg/m3'])
    if rho is None:
        raise ValueError(f'{material_id}: no density in the catalog')
    p['rho_kg_m3'] = rho
    lay = ds.layups({'layups': {'allow': [layup_id]}})
    if layup_id not in lay:
        raise ValueError(f'{layup_id} not in the layup catalog')
    return ds.Lam(p, lay[layup_id])


class ScreenModel:
    """design_screen closed forms for TRAC shapes of one family, one laminate, one requirements set."""

    def __init__(self, family, Lm, req):
        self.fam, self.Lm, self.req = family, Lm, req
        self.L = float(req['length_mm'])
        rq = req.get('requirements', {})
        self.stiff, self.buck = rq.get('bending_stiffness'), rq.get('buckling')
        self.tors, coil = rq.get('torsional_stiffness'), rq.get('coiling')
        self.R_hub = coil.get('hub_radius_mm') if coil else None
        self.limits = req.get('limits', {}) or {}
        self._cache = {}

    def evaluate(self, x):
        key = tuple(np.round(np.asarray(x, float), 10))
        if key in self._cache:
            return self._cache[key]
        g = self.fam.geometry(x)
        geo = screen_geo(g)
        out = self.evaluate_geo(geo)
        out['problems'] = self.fam.check(x, self.limits)
        self._cache[key] = out
        return out

    def evaluate_geo(self, geo):
        """Same formulas and order as design_screen.screen for one (material, layup, geometry)."""
        Lm, L = self.Lm, self.L
        Ff, Fh = ds.coiling_indices(Lm, [geo['r_min']], self.R_hub)
        out = dict(F_flat=float(Ff[0]), F_hub=None if Fh is None else float(Fh[0]),
                   width_mm=geo['width'], height_mm=geo['height'], r_min_mm=geo['r_min'],
                   s_total_mm=geo['s_total'])
        # tip load along one axis, deflection measured along it (the FE k): with Iyz != 0 the effective
        # moment is I - Iyz^2 / I_other (design_screen ignores Iyz; exact for symmetric sections)
        I1 = geo['I1']
        Iyz2 = I1.get('Iyz', 0.0) ** 2
        EIz = Lm.Ex * Lm.h * (I1['Iyy'] - Iyz2 / I1['Izz'])
        EIy = Lm.Ex * Lm.h * (I1['Izz'] - Iyz2 / I1['Iyy'])
        kGAz, kGAy = Lm.A66 * geo['shear']['z'], Lm.A66 * geo['shear']['y']
        out.update(EIz_Nmm2=EIz, EIy_Nmm2=EIy, kGAz_N=kGAz, kGAy_N=kGAy, Ex_MPa=Lm.Ex, h_mm=Lm.h)
        dz = (self.stiff or {}).get('direction', 'z') == 'z'
        out['k_est_N_mm'] = ds.tip_stiffness(EIz if dz else EIy, kGAz if dz else kGAy, L)
        P_col, P_loc, M_opp, M_eq = ds.buckling_estimates(Lm, geo, L, self.buck)
        if P_col is not None and I1.get('I_2') is not None:     # Euler about the weakest principal axis
            K = 0.5 if self.buck.get('ends', 'clamped') == 'clamped' else 1.0
            P_col = math.pi ** 2 * Lm.Ex * Lm.h * I1['I_2'] / (K * L) ** 2
        b_est = None
        if self.buck and self.buck['load'] == 'compression' and P_col is not None:
            b_est = min(P_col, P_loc)
        out.update(P_col=P_col, P_loc=P_loc, buckling_est=b_est)
        GJ_est = GJ_stv = ds.torsion_GJ(Lm, geo['tors'])
        twist = None
        if self.tors:
            twist = math.degrees(self.tors['torque_Nmm'] * L / GJ_est)
            phi = ds.open_twist(Lm, geo['tors'], self.tors['torque_Nmm'], L)
            if phi:
                twist, GJ_est = math.degrees(phi), self.tors['torque_Nmm'] * L / phi
        out.update(GJ_est_Nmm2=GJ_est, GJ_stvenant_Nmm2=GJ_stv, twist_est_deg=twist)
        mpl = Lm.areal * geo['s_total'] * 1e-3
        out.update(mass_per_length_kg_m=mpl, mass_kg=mpl * L * 1e-3)
        return out


def min_coil_radius(Lm, R_hub, lo=0.5, hi=1e4):
    """Smallest flange radius [mm] whose flattening (and hub bending, if R_hub) gives Hashin < 1.
    F decreases with the radius (curvature 1/r), so bisection on log r."""
    def F(r):
        Ff, Fh = ds.coiling_indices(Lm, [r], R_hub)
        return float(Fh[0]) if Fh is not None else float(Ff[0])
    if F(hi) >= 1:
        return math.inf           # the hub alone fails the laminate
    if F(lo) < 1:
        return lo
    for _ in range(60):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if F(mid) >= 1 else (lo, mid)
    return hi
