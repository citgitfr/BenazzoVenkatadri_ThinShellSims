"""Schematics for slide 5 (baseline constraints): tape-spring geometry and the three load cases with their
boundary conditions, drawn at the size they take on the slide (2.6 x 1.75 in, 200 dpi) with 16 pt labels.

Run with any Python that has matplotlib and numpy:
    python "Final Report and Presentation/make_load_case_figs.py"   -> figs/lc_*.png
Lab Report 3 baseline: 1 m cantilever (root clamped to a wall, free tip), 180 deg arc; 10 N axial extension (no
failure); 1 N opposite-sense tip load (edges in tension; tip deflection <= 2 cm, no failure); flattened and
coiled on a 4 cm radius hub (no failure). Not to scale.
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.patches import Arc, Circle, FancyArrowPatch, Polygon
import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "figs"
OUT.mkdir(exist_ok=True)
for f in ("calibri.ttf", "calibrib.ttf"):
    font_manager.fontManager.addfont(f"C:/Windows/Fonts/{f}")
FS = 16
plt.rcParams.update({"font.family": "Calibri", "font.size": FS, "hatch.linewidth": 1.2})
INK, SURF, EDGE, LOAD, GREY = "#0b0b0b", "#cfe0f6", "#1f5fbf", "#c00000", "#7f7f7f"
W, H = 2.6, 1.75
RR = 0.6                     # drawn arc radius (schematic, not to scale)
KX, KZ = 0.5, 0.38            # oblique projection of the section coordinate y
PHI = np.linspace(-np.pi / 2, np.pi / 2, 61)


def proj(x, y, z):
    return x + KX * y, z + KZ * y


def section(x0, dz=0.0):
    """U-shaped 180 deg arc (edges up) at axial position x0, moved down by dz"""
    y, z = RR * np.sin(PHI), -RR * np.cos(PHI) - dz
    return proj(x0, y, z)


def new(x0, x1, zc):
    """figure W x H in, equal scale, x range [x0, x1], vertical centre zc"""
    fig = plt.figure(figsize=(W, H), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.axis("off")
    hz = (x1 - x0) * H / W / 2
    ax.set_xlim(x0, x1)
    ax.set_ylim(zc - hz, zc + hz)
    return fig, ax


def boom(ax, L, ls="-", fill=True, defl=None):
    xs = np.linspace(0, L, 41)
    dz = np.zeros_like(xs) if defl is None else defl(xs)
    if fill:
        X0, Z0 = section(0)
        X1, Z1 = section(L)
        for i in range(len(PHI) - 1):   # swept surface as quads
            ax.fill([X0[i], X0[i + 1], X1[i + 1], X1[i]], [Z0[i], Z0[i + 1], Z1[i + 1], Z1[i]],
                    color=SURF, lw=0, zorder=1)
    for x, d in ((0, dz[0]), (L, dz[-1])):
        X, Z = section(x, d)
        ax.plot(X, Z, ls=ls, color=EDGE, lw=1.6, zorder=3)
    for yy in (-RR, RR):                 # free edges
        X, Z = proj(xs, yy, -dz)
        ax.plot(X, Z, ls=ls, color=EDGE, lw=1.6, zorder=3)
    X, Z = section(0.0)
    i = int(np.argmin(Z))                # bottom silhouette
    ax.plot(xs + X[i], Z[i] - dz, ls=ls, color=EDGE, lw=1.6, zorder=3)


def clamp(ax):
    """wall in the same oblique view as the boom, its face in the root plane x = 0 with the root section
    clamped against it; the wall extends to x < 0"""
    ya, za, zt, t = RR + 0.25, -RR - 0.3, 0.3, 0.14

    def face(pts, fc, hatch=None):
        X, Z = zip(*[proj(*p) for p in pts])
        ax.add_patch(Polygon(list(zip(X, Z)), closed=True, facecolor=fc, edgecolor=INK, lw=1.2,
                             hatch=hatch, zorder=0.5))
    face([(-t, -ya, za), (0, -ya, za), (0, -ya, zt), (-t, -ya, zt)], "#9e9e9e")      # near side
    face([(-t, -ya, zt), (0, -ya, zt), (0, ya, zt), (-t, ya, zt)], "#c8c8c8")         # top
    face([(0, -ya, za), (0, ya, za), (0, ya, zt), (0, -ya, zt)], "#ececec", "///")   # face the boom is clamped to


def arrow(ax, p0, p1, color=LOAD, lw=2.2):
    ax.add_patch(FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=16, lw=lw, color=color, zorder=5))


X0 = -(RR + 0.25) * KX - 0.14 - 0.04   # left edge of every boom panel (wall at the left border)
ZB = section(0.0)[1].min()

# geometry: length and 180 deg section
fig, ax = new(X0, 3.75, -0.62)
Lg = 1.95
boom(ax, Lg)
clamp(ax)
X, _ = section(0.0)
zd = ZB - 0.6
ax.annotate("", (X.min(), zd), (Lg + X.max(), zd), arrowprops=dict(arrowstyle="<->", lw=1.3, color=INK))
ax.text((Lg + X.max() + X.min()) / 2, zd - 0.04, "1 m", ha="center", va="top")
cx, cz, r = 3.22, 0.0, 0.5          # end view of the section
t = np.linspace(np.pi, 2 * np.pi, 61)
ax.plot(cx + r * np.cos(t), cz + r * np.sin(t), color=EDGE, lw=2.2)
ax.plot([cx - r, cx + r], [cz, cz], color=GREY, lw=1.0, ls="--")
ax.plot(cx, cz, "o", color=INK, ms=3)
ax.add_patch(Arc((cx, cz), 0.34, 0.34, theta1=180, theta2=360, color=INK, lw=1.2))
ax.text(cx, cz + 0.06, "180°", ha="center", va="bottom")
ax.text(cx, cz - r - 0.06, "Section", ha="center", va="top", color=GREY)
fig.savefig(OUT / "lc_geometry.png", dpi=200)
plt.close(fig)

# 10 N axial extension
L = 2.35
fig, ax = new(X0, 3.75, -0.62)
boom(ax, L)
clamp(ax)
xm, zm = proj(L, 0, -RR)
arrow(ax, (xm + 0.02, zm), (xm + 0.8, zm))
ax.text(xm + 0.45, zm - 0.08, "10 N", ha="center", va="top", color=LOAD, weight="bold")
ax.text(2.2, ZB - 0.5, "No failure", ha="center", va="top")
fig.savefig(OUT / "lc_axial.png", dpi=200)
plt.close(fig)

# 1 N opposite-sense tip load (edges in tension), clamped root, free tip
D = 0.55
fig, ax = new(X0, 3.75, -0.6)
defl = lambda x: D * (x / L) ** 2 * (3 - x / L) / 2
boom(ax, L, ls=(0, (3, 2)), fill=False, defl=defl)
boom(ax, L)
clamp(ax)
xt, zt = proj(L, 0, 0.0)
arrow(ax, (xt, zt + 0.62), (xt, zt + 0.02))
ax.text(xt - 0.1, zt + 0.42, "1 N", ha="right", va="center", color=LOAD, weight="bold")
xe, ze = proj(L, RR, 0)
ax.annotate("", (xe + 0.12, ze + 0.02), (xe + 0.12, ze - D - 0.02),
            arrowprops=dict(arrowstyle="<->", lw=1.2, color=INK, shrinkA=0, shrinkB=0))
ax.text(xe + 0.2, ze - D / 2, "δ ≤\n2 cm", ha="left", va="center", linespacing=0.95)
ax.text(1.4, ZB - D - 0.12, "No failure", ha="center", va="top")
fig.savefig(OUT / "lc_tip.png", dpi=200)
plt.close(fig)

# flattened and coiled on a 4 cm radius hub
fig, ax = new(-1.12, 2.35, 0.1)
rh = 0.78
ax.add_patch(Circle((0, 0), rh, facecolor="#e6e6e6", edgecolor=INK, lw=1.4, zorder=2))
th = np.linspace(np.pi / 2, np.pi / 2 + np.radians(240), 200)   # one layer, part of a turn: no overlap
rs = np.full_like(th, rh + 0.04)
ax.plot(rs * np.cos(th), rs * np.sin(th), color=EDGE, lw=2.6, zorder=3)
ang = np.radians(180)
ax.plot([0, rh * np.cos(ang)], [0, rh * np.sin(ang)], color=INK, lw=1.2, zorder=4)
ax.plot(0, 0, "o", color=INK, ms=3, zorder=4)
ax.text(-0.39, 0.04, "4 cm", ha="center", va="bottom")
ax.plot([0.0, 1.9], [rh + 0.04, rh + 0.04], color=EDGE, lw=2.6, zorder=3)   # flattened tail
ax.text(1.2, rh + 0.12, "Flattened", ha="center", va="bottom")
ax.text(1.12, -0.15, "No failure", ha="left", va="center")
fig.savefig(OUT / "lc_coiling.png", dpi=200)
plt.close(fig)
print("ok")
