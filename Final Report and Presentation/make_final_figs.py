"""Plots for the final presentation, redrawn from the Lab Report 4 data at the size they take on the slides,
in Calibri, with every label at least 16 pt on the slide (outline: minimum font sizes).

Run with any Python that has matplotlib and numpy:
    python "Final Report and Presentation/make_final_figs.py"   -> Final Report and Presentation/figs/*.png
Inputs: Lab Report 4/prescreen/first_fail_counts.json (test case 3 pre-screen), the ledger of test case 3
(masses, sections, outcomes, as in its design_space_plots.py), the OpenSeesPy path-B buckling histories of
it006/it007 and the Abaqus Riks extract of it006 (as in Lab Report 4/make_lab4_figs.py).
Each figure is saved at exactly its figsize (no tight bbox), so the build script places it at that width and
the font sizes below are the sizes on the slide.
"""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
OUT = HERE / "figs"
OUT.mkdir(exist_ok=True)
TARA = ROOT / "Code for Project" / "11-17-26 (Tara)" / "boom_1m_lat50N_k25_tors1deg_hub100"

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


# ------------------------------------------------------------------ 1. pre-screen of test case 3 (slide 7)
d = json.load(open(ROOT / "Lab Report 4" / "prescreen" / "first_fail_counts.json", encoding="utf-8"))["tara"]
ff = d["first_fail"]
LAB = {"F_flat >= 1": "Coiling: Fails flattened", "F_hub >= 1": "Coiling: Fails on hub",
       "stiffness estimate": "Bending stiffness low", "buckling estimate": "Buckling load low",
       "torsion estimate": "Torsional stiffness low"}
order = [k for k in LAB if k in ff]
labels = [LAB[k] for k in order] + ["Pass every check"]
vals = [ff[k] for k in order] + [d["screen_ok"]]
fig, ax = plt.subplots(figsize=(7.4, 3.75), facecolor=SURF)
y = list(range(len(vals)))[::-1]
ax.barh(y, vals, color=[ORANGE] * len(order) + [GREEN], height=0.65)
ax.set_xscale("log")
ax.set_xlim(10, 2e7)
for yi, v in zip(y, vals):
    ax.text(v * 1.2, yi, f"{v:,}", va="center", fontsize=FS, color=INK)
ax.set_yticks(y)
ax.set_yticklabels(labels, fontsize=FS, color=INK)
ax.set_xlabel("Number of designs (log scale)", color=INK2)
style(ax)
fig.subplots_adjust(left=0.40, right=0.98, top=0.97, bottom=0.21)
save(fig, "prescreen_tc3.png")

# ------------------------------------------------------------------ 2. iteration history (slide 9)
IT = []
with open(TARA / "ledger.csv", encoding="utf-8") as f:
    for r in csv.DictReader(f):
        i = int(r["iter"])
        IT.append({"i": i, "mass": float(r["mass_kg"]) * 1000, "geo": r["geometry"]})
# outcomes under the final (strict) buckling criterion, as in design_space_plots.py / REPORT.md
OUTC = {**{i: "flex" for i in (1, 3, 10)}, **{i: "feas" for i in (4, 5, 6, 13, 14, 15)},
        **{i: "abq" for i in (7, 8)}}
STY = {"flex": ("Too flexible (< 25 N/mm)", GREY, "v"),
       "buck": ("Buckles below 50 kN·mm", GREEN, "s"),
       "feas": ("Meets every requirement", BLUE, "o"),
       "abq": ("Fails Abaqus buckling check", ORANGE, "D")}
fig, ax = plt.subplots(figsize=(7.7, 5.55), facecolor=SURF)
best, bx, by = None, [], []
for it in IT:
    if OUTC.get(it["i"]) == "feas" and (best is None or it["mass"] < best):
        best = it["mass"]
    bx.append(it["i"]); by.append(best if best is not None else np.nan)
ax.step(bx, by, where="post", color=INK2, lw=1.6, label="Best design so far")
seen = set()
for it in IT:
    o = OUTC.get(it["i"], "buck")
    lab, c, mk = STY[o]
    ax.scatter(it["i"], it["mass"], s=90, c=c, marker=mk, edgecolors="white", linewidths=1.2, zorder=5,
               label=None if o in seen else lab)
    seen.add(o)
    ax.annotate(it["geo"], (it["i"], it["mass"]), xytext=(0, 9), textcoords="offset points", ha="center",
                va="bottom", rotation=90, fontsize=TS, color=INK2)
m6 = [it["mass"] for it in IT if it["i"] == 6][0]
ax.scatter(6, m6, s=420, marker="*", c="none", edgecolors=INK, linewidths=1.3, zorder=7, label="Final design")
ax.set_xticks(range(1, 21))
ax.set_xticklabels([str(i) if i % 2 == 0 or i == 1 else "" for i in range(1, 21)])
ax.set_xlim(0.3, 20.7)
ax.set_xlabel("Iteration", color=INK2)
ax.set_ylabel("Mass (g)", color=INK2)
ax.set_ylim(55, 165)
style(ax, "both")
h, l = ax.get_legend_handles_labels()
ax.legend(h, l, loc="upper center", bbox_to_anchor=(0.45, -0.17), ncol=2, frameon=False, fontsize=TS,
          labelcolor=INK2, columnspacing=1.0, handletextpad=0.3)
fig.subplots_adjust(left=0.12, right=0.98, top=0.98, bottom=0.36)
save(fig, "iteration_history_tc3.png")


# ------------------------------------------------------------------ 3. buckling paths it6 vs it7 (slide 10)
def path_b(it_dir):
    js = sorted((it_dir / "buckling").glob("*_buck.json"))[0]
    h = json.load(open(js, encoding="utf-8"))["B"]["history"]
    return [p[0] * 1000 for p in h], [p[1] / 1000 for p in h]


x6, y6 = path_b(TARA / "iterations" / "it006")
x7, y7 = path_b(TARA / "iterations" / "it007")
fig, ax = plt.subplots(figsize=(7.0, 4.7), facecolor=SURF)
ax.plot(x6, y6, "-o", color=BLUE, lw=2.4, ms=7, label="it6 [60/0/0/60], 104.9 g")
ax.plot(x7, y7, "-s", color=ORANGE, lw=2.4, ms=7, label="it7 [45/0/0/45], 102.2 g")
ax.axhline(50, color=RED, lw=2.0)
ax.text(2.25, 50.6, "Requirement: 50", color=RED, fontsize=FS, ha="center", va="bottom")
ax.axhline(56.397, color=BLUE, lw=1.6, ls="--")
ax.text(0.08, 57.0, "it6 Abaqus LBA 56.4: Passes", color=BLUE, fontsize=FS, ha="left", va="bottom")
ax.axhline(49.457, color=ORANGE, lw=1.6, ls="--")
ax.text(0.08, 48.6, "it7 Abaqus LBA 49.5: Fails", color=ORANGE, fontsize=FS, ha="left", va="top")
ax.set_xlim(0, 4.0)
ax.set_ylim(0, 68)
ax.legend(title="OpenSeesPy imperfect path", frameon=True, facecolor=SURF, edgecolor=GRID, loc="lower right",
          labelcolor=INK2, fontsize=TS, title_fontsize=TS)
ax.set_xlabel("End rotation (mrad)", color=INK2)
ax.set_ylabel("End moment (kN·mm)", color=INK2)
style(ax, "both")
fig.subplots_adjust(left=0.13, right=0.96, top=0.97, bottom=0.17)
save(fig, "buckling_it6_it7.png")

# ------------------------------------------------------------------ 4. final design: OpenSeesPy vs Abaqus (slide 11)
dz = np.load(TARA / "iterations" / "it006" / "it006_L011_Y026_C008_buc_RIKS_odb.npz", allow_pickle=True)
Mref = 52209.746088827764                                     # moment of load factor 1 (abaqus_buckling_case.json)
rot = dz["asm_UR"][:, 1, 2] * 1000
mom = dz["LPF"][:, 1] * Mref / 1000
fig, ax = plt.subplots(figsize=(4.55, 2.9), facecolor=SURF)
ax.plot(rot, mom, "-", color=ORANGE, lw=2.4, label="Abaqus Riks")
ax.plot(x6, y6, "o", color=BLUE, ms=8, label="OpenSeesPy")
ax.axhline(56.397, color=INK2, lw=1.6, ls="--", label="Abaqus linear buckling: 56.4")
ax.axhline(50, color=RED, lw=2.0, label="Requirement: 50")
ax.set_xlim(0, 7.8)
ax.set_ylim(0, 185)
ax.set_yticks([0, 50, 100, 150])
ax.set_xticks([0, 2, 4, 6])
ax.legend(frameon=False, loc="upper left", labelcolor=INK2, fontsize=TS, handlelength=1.4, borderaxespad=0.1)
ax.set_xlabel("End rotation (mrad)", color=INK2)
ax.set_ylabel("Moment (kN·mm)", color=INK2)
style(ax, "both")
fig.subplots_adjust(left=0.2, right=0.97, top=0.97, bottom=0.235)
save(fig, "moment_rotation_it6.png")

# ------------------------------------------------------------------ 5. baseline: 27 sandboxed designs (slide 6)
# data and markers as in Lab Report 3/make_narrative_figs.py (from ts_toy_minmass_REPORT.pdf, sections 4.1 and 5)
from matplotlib.lines import Line2D
mass = [0.01042, 0.001042, 0.1042, 0.03474, 0.003474, 0.3474, 0.01042, 0.001042, 0.1042,
        10.42, 1.042, 104.2, 34.74, 3.474, 347.4, 10.42, 1.042, 104.2,
        0.01042, 0.001042, 0.1042, 0.03474, 0.003474, 0.3474, 0.01042, 0.001042, 0.1042]
fe = {1: 1, 3: 2, 10: 3, 9: 4, 6: 5, 12: 6, 18: 7, 15: 8}
stiff_only = {7, 16}
fig, ax = plt.subplots(figsize=(6.4, 4.55), facecolor=SURF)
for k in range(1, 28):
    xk, yk = k, mass[k - 1]
    if k == 1:
        ax.scatter(xk, yk, marker="D", s=110, color="#d1495b", zorder=4)
    elif k in fe:
        ax.scatter(xk, yk, marker="o", s=70, color=BLUE, zorder=3)
        ax.annotate(str(fe[k]), (xk, yk), xytext=(0, 6), textcoords="offset points", ha="center", va="bottom",
                    fontsize=TS, color=BLUE)
    elif k in stiff_only:
        ax.scatter(xk, yk, marker="+", s=110, color="#555555", lw=2, zorder=2)
    else:
        ax.scatter(xk, yk, marker="x", s=60, color=GREY, lw=1.8, zorder=2)
ax.set_yscale("log")
ax.set_ylim(5e-4, 3e3)
ax.set_xlim(0.3, 27.7)
ax.set_xticks([5, 14, 23])
ax.set_xticklabels(["L001", "L002\n1000 × density", "L003\nStrengths × 0.001"], fontsize=TS, color=INK2)
ax.tick_params(axis="x", length=0)
for xb in (9.5, 18.5):
    ax.axvline(xb, color="#bbbbbb", lw=1.0)
ax.set_ylabel("Boom mass (kg)", color=INK2)
style(ax, "y")
h = [Line2D([], [], marker="D", ls="", color="#d1495b", ms=9, label="Optimum (FE iteration 1)"),
     Line2D([], [], marker="o", ls="", color=BLUE, ms=8, label="Feasible: FE iteration #"),
     Line2D([], [], marker="x", ls="", color=GREY, ms=8, mew=1.8, label="Rejected: Coiling"),
     Line2D([], [], marker="+", ls="", color="#555555", ms=10, mew=2, label="Rejected: Stiffness")]
ax.legend(handles=h, fontsize=TS, loc="lower center", ncol=2, frameon=False, bbox_to_anchor=(0.45, 1.0),
          labelcolor=INK2, columnspacing=0.8, handletextpad=0.2)
fig.subplots_adjust(left=0.15, right=0.98, top=0.8, bottom=0.14)
save(fig, "screening_27_designs.png")
