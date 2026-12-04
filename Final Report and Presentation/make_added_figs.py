"""Figures added to the final presentation on 12-04-26 (Federico), in the style of make_final_figs.py.

Run with the shells env (matplotlib, numpy, PyVista; Mesa OpenGL is preloaded through shell_visualize):
    C:/Users/fbenazzo/Desktop/ME295/envs/shells312/Scripts/python.exe "Final Report and Presentation/make_added_figs.py"
Outputs (Final Report and Presentation/figs/):
  torsion_omega_it1.png      OpenSeesPy twist of iteration 1 of test case 3 (L028 [0/0/0] omega M006, later
                             rejected as too flexible) under the 100 N mm torque, coloured by the section twist angle,
                             viewed from the tip (merged slide 8)
  trac_sections.png          cross-sections picked in the TRAC shape study trac_1m_comp25N_k1_hub35 (slide 11)
  trac_shape_history.png     mass of each iteration of that study, catalog then shape phase (slide 11)
Each figure is saved at exactly its figsize (200 dpi, no tight bbox), so build_final_deck.py places it at that
width and the font sizes below are the sizes on the slide.
"""
import csv
import io
import json
import math
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
import numpy as np  # noqa: E402

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "figs"
OUT.mkdir(exist_ok=True)
TARA = ROOT / "Code for Project" / "11-17-26 (Tara)" / "boom_1m_lat50N_k25_tors1deg_hub100"
TRAC = ROOT / "Code for Project" / "12-03-26 (Orchestrator)" / "trac_1m_comp25N_k1_hub35"
sys.path.insert(0, str(ROOT / ".claude" / "skills" / "shell-visualize"))

for f in ("calibri.ttf", "calibrib.ttf"):
    font_manager.fontManager.addfont(f"C:/Windows/Fonts/{f}")
FS = 18      # labels and annotations
TS = 16      # tick labels (minimum)
plt.rcParams.update({"font.family": "Calibri", "font.size": FS, "axes.labelsize": FS, "xtick.labelsize": TS,
                     "ytick.labelsize": TS, "legend.fontsize": TS})
INK, INK2, GRID, SURF = "#0b0b0b", "#52514e", "#e4e3df", "#ffffff"
BLUE, ORANGE, GREEN, RED, GREY = "#2a78d6", "#eb6834", "#1baf7a", "#c00000", "#9a9893"


def style(ax, grid="x"):
    ax.set_facecolor(SURF)
    ax.grid(axis=grid, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color(GRID)
    ax.tick_params(colors=INK2)


def save(fig, name):
    fig.savefig(OUT / name, dpi=200, facecolor=SURF)
    plt.close(fig)
    print("wrote", OUT / name)


# ------------------------------------------------------------------ 1. torsion of an omega boom (merged slide 8)
def torsion_fig(it, stem, boom, out_name, ticks):
    import shell_visualize as sv          # preloads Mesa OpenGL before VTK
    import pyvista as pv
    res = sv.bc.load_results(str(TARA / "iterations" / it / "results" / f"{stem}_torsion.npz"))
    mesh = sv.to_polydata(res, boom)
    disp = np.column_stack([mesh.point_data[c] for c in ("ux", "uy", "uz")])
    y, z = mesh.points[:, 1], mesh.points[:, 2]
    # section twist angle about the boom axis (doubly symmetric closed section: shear centre = y-z origin)
    phi = np.degrees((y * disp[:, 2] - z * disp[:, 1]) / np.maximum(y ** 2 + z ** 2, 1e-9)) * 1e3   # 10^-3 deg
    mesh.point_data["phi"] = phi
    tip = phi[mesh.points[:, 0] > mesh.points[:, 0].max() - 1e-6].mean()
    scale = 25.0 / (tip * 1e-3)            # tip twist drawn as ~25 deg
    deformed = mesh.copy()
    deformed.points = mesh.points + scale * disp
    edges = dict(boundary_edges=True, feature_edges=False, manifold_edges=False)
    xmax = mesh.points[:, 0].max()
    pl = pv.Plotter(off_screen=True, window_size=(1400, 1400))
    pl.set_background("white")
    pl.add_mesh(mesh.extract_feature_edges(**edges), color="#bdbcb8", line_width=2)
    pl.add_mesh(deformed, scalars="phi", cmap="coolwarm", clim=(0, tip), show_scalar_bar=False, smooth_shading=True)
    pl.add_mesh(deformed.extract_feature_edges(**edges), color="black", line_width=3)
    pl.enable_parallel_projection()
    pl.camera.position = (xmax + 1500, 650, 500)        # look down the boom from beyond the tip
    pl.camera.focal_point = (xmax / 2, 0, 0)
    pl.camera.up = (0, 0, 1)
    pl.reset_camera()
    shot = pl.screenshot(return_img=True)
    pl.close()
    m = np.where((shot < 250).any(axis=2))            # crop the white margin
    shot = shot[max(m[0].min() - 10, 0):m[0].max() + 10, max(m[1].min() - 10, 0):m[1].max() + 10]

    fig = plt.figure(figsize=(3.2, 3.55), facecolor=SURF)
    ax = fig.add_axes([0.0, 0.25, 1.0, 0.75])
    ax.imshow(shot, interpolation="lanczos")
    ax.set_axis_off()
    cax = fig.add_axes([0.08, 0.13, 0.84, 0.045])
    sm = matplotlib.cm.ScalarMappable(cmap="coolwarm", norm=matplotlib.colors.Normalize(0, tip))
    cb = fig.colorbar(sm, cax=cax, orientation="horizontal")
    cb.outline.set_visible(False)
    cb.set_ticks(list(ticks) + [tip])
    cb.set_ticklabels([f"{t:g}" for t in ticks] + [f"{tip:.0f}" if tip >= 10 else f"{tip:.1f}"])
    cb.ax.tick_params(labelsize=TS, colors=INK2, length=0)
    fig.text(0.5, 0.005, f"Twist (10⁻³ °), drawn ×{scale:,.0f}", ha="center", va="bottom", fontsize=TS,
             color=INK2)
    save(fig, out_name)
    print(f"  {stem} torsion 100 N mm: tip twist {tip * 1e-3:.5f} deg, drawn x{scale:.0f}")


# ------------------------------------------------------------------ 2. TRAC cross-sections (slide 11)
def flange(R, th, side, n=80):
    """TRAC flange leaving the web tip (0, 0) along +z, curling toward +y (side +1) or -y (side -1)."""
    p = np.linspace(0, math.radians(th), n)
    return side * R * (1 - np.cos(p)), R * np.sin(p)


def trac_sections():
    cfg = json.load(open(TRAC / "shape" / "config.json", encoding="utf-8"))
    g0 = cfg["g0"]
    x0 = (g0["w"], g0["A"][0][0], g0["A"][0][1], g0["B"][0][0], g0["B"][0][1])
    led = {int(r["iter"]): r for r in csv.DictReader(open(TRAC / "ledger.csv", encoding="utf-8"))}

    def x_of(i):
        return json.load(open(TRAC / "iterations" / f"it{i:03d}" / "design.json", encoding="utf-8"))["shape_x"]

    picks = [(1, x0, "Best catalog\nTRAC (R013)", INK2, "15.21 g"),
             (21, x_of(21), "Stage 1\n(it21)", BLUE, f"{float(led[21]['mass_kg']) * 1e3:.2f} g"),
             (27, x_of(27), "Asymmetric\n(it27)", GREY, "Too flexible"),
             (35, x_of(35), "Final shape\n(it35)", GREEN, f"{float(led[35]['mass_kg']) * 1e3:.2f} g")]
    fig, axs = plt.subplots(1, 4, figsize=(6.6, 2.25), facecolor=SURF, sharey=True)
    for ax, (i, x, name, c, lab) in zip(axs, picks):
        w, RA, thA, RB, thB = x
        ax.plot([0, 0], [-w, 0], color=c, lw=5.0, solid_capstyle="butt")          # bonded web (double laminate)
        for R, th, sd in ((RA, thA, 1), (RB, thB, -1)):
            y, z = flange(R, th, sd)
            ax.plot(y, z, color=c, lw=2.6)
        ax.set_aspect("equal")
        ax.set_xlim(-21, 21)
        ax.set_ylim(-14, 39)
        ax.set_axis_off()
        ax.set_title(name, fontsize=TS, color=INK, pad=2, linespacing=1.0)
        ax.text(0, -13.5, lab, ha="center", va="bottom", fontsize=TS, color=RED if lab == "Too flexible" else INK,
                fontweight="bold")
    axs[0].plot([-20, -10], [-6, -6], color=INK2, lw=1.5)
    axs[0].text(-15, -4.5, "10 mm", ha="center", va="bottom", fontsize=13, color=INK2)
    fig.subplots_adjust(left=0.0, right=1.0, top=0.76, bottom=0.0, wspace=0.05)
    save(fig, "trac_sections.png")


# ------------------------------------------------------------------ 3. TRAC study mass history (slide 11)
def trac_history():
    IT = []
    for r in csv.DictReader(open(TRAC / "ledger.csv", encoding="utf-8")):
        k = float(r["k_fe"]) if r["k_fe"] else None
        feas = r["feasible"] == "True"
        o = "feas" if feas else ("flex" if (k is not None and k < 1.0) else "buck")
        IT.append({"i": int(r["iter"]), "mass": float(r["mass_kg"]) * 1000, "o": o})
    STY = {"flex": ("Too flexible (k < 1 N/mm)", GREY, "v"),
           "buck": ("Buckles below 25 N", GREEN, "s"),
           "feas": ("Meets every requirement", BLUE, "o")}
    fig, ax = plt.subplots(figsize=(6.6, 2.9), facecolor=SURF)
    ax.axvspan(0.3, 20.5, color="#f3f2ef", zorder=0)
    ax.text(10.4, 22.6, "Catalog search", ha="center", va="top", fontsize=TS, color=INK2)
    ax.text(35.5, 22.6, "Shape optimization", ha="center", va="top", fontsize=TS, color=INK2)
    best, bx, by = None, [], []
    for it in IT:
        if it["o"] == "feas" and (best is None or it["mass"] < best):
            best = it["mass"]
        bx.append(it["i"]); by.append(best)
    ax.step(bx, by, where="post", color=INK2, lw=1.6, label="Best design so far", zorder=3)
    seen = set()
    for it in IT:
        lab, c, mk = STY[it["o"]]
        ax.scatter(it["i"], it["mass"], s=55, c=c, marker=mk, edgecolors="white", linewidths=0.9, zorder=5,
                   label=None if it["o"] in seen else lab)
        seen.add(it["o"])
    m35 = [it["mass"] for it in IT if it["i"] == 35][0]
    ax.scatter(35, m35, s=330, marker="*", c="none", edgecolors=INK, linewidths=1.3, zorder=7)
    ax.annotate("13.79 g (−9.3%)", (35, m35), xytext=(31, 18.6), fontsize=FS, color=INK, ha="center",
                arrowprops=dict(arrowstyle="-", color=INK2, lw=1.0))
    ax.set_xlim(0.3, 50.7)
    ax.set_ylim(12.5, 26)
    ax.set_xlabel("Iteration", color=INK2, labelpad=2)
    ax.set_ylabel("Mass (g)", color=INK2)
    style(ax, "y")
    h, l = ax.get_legend_handles_labels()
    ax.legend(h, l, loc="upper center", bbox_to_anchor=(0.45, -0.3), ncol=2, frameon=False, fontsize=TS,
              labelcolor=INK2, columnspacing=1.0, handletextpad=0.2, labelspacing=0.25)
    fig.subplots_adjust(left=0.10, right=0.99, top=0.97, bottom=0.45)
    save(fig, "trac_shape_history.png")


if __name__ == "__main__":
    trac_sections()
    trac_history()
    torsion_fig("it001", "it001_L028_Y001_M006", "M006", "torsion_omega_it1.png", (0, 10, 20))
