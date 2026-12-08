"""Build the ME 295 final presentation (10 min) in the template of the 11-11-26 group meeting deck.

Run with any Python that has python-pptx, python-docx, Pillow (and matplotlib for the figures):
    python "Final Report and Presentation/make_final_figs.py"
    python "Final Report and Presentation/build_final_deck.py"
Content follows "Final Presentation Outline.docx" and the 12-03-26 review comments. Template, theme, title
background, Caltech logo and slide helpers come from the 11-11-26 deck through Lab Report 3/build_demo_deck.py;
the agent diagram is the simplified 11-11 diagram (redrawn at 18 pt) with the Lab Report 3 Abaqus loop; figures
come from figs/ (make_final_figs.py), Lab Report 3 and Lab Report 4.
Formatting: Calibri; 36 pt bold headers; 24 pt bullets; 22 pt sub-bullets (circular); 18 pt figure titles,
tables and diagram text; 12 pt references and page numbers; no full sentences; capital letter after a colon.
Output: "Final Report and Presentation/AI Agents for Optimization of Thin-Shell Composites (Final).pptx".
"""
import io
import os
import re
import sys

from PIL import Image, ImageFont
from pptx import Presentation
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_CONNECTOR, MSO_SHAPE
from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
from pptx.oxml.ns import qn
from pptx.util import Inches, Pt

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "Lab Report 3"))
import build_demo_deck as L3  # noqa: E402  (11-11 template helpers)

from build_demo_deck import (BORDER, GREEN_BG, GREEN_LN, GREY_TXT, ORANGE, PEACH, RED_BG,  # noqa: E402
                             BLACK, WHITE, _runs, add_box, add_pic, add_table, add_text)

OUT = os.path.join(HERE, "AI Agents for Optimization of Thin-Shell Composites (Final).pptx")
FIGS = os.path.join(HERE, "figs")
L4FIG = os.path.join(ROOT, "Lab Report 4", "figs")
SCREEN27 = os.path.join(ROOT, "Lab Report 3", "narrative_figs", "fig3_screening_27_designs.png")

X = 0.3            # left margin (11-11 template)
R = 13.03          # right edge of the content area
H0 = 24            # bullets
H1 = 22            # sub-bullets
FT = 18            # figure titles, tables, diagram
RF = 12            # references
RED_LN = L3.RED_TXT
BLUE_BG = RGBColor(0xE8, 0xEE, 0xF9)
BLUE_LN = RGBColor(0x1F, 0x5F, 0xBF)

REFS = {
    "murphey15": "Murphey, T. W., et al. (2015). High strain composites. 2nd AIAA Spacecraft Structures Conference.",
    "fernandez17": "Fernandez, J. M. (2017). Advanced deployable shell-based composite booms for small satellite "
                   "structural applications including solar sails. ISSS 2017.",
    "murphey26": "Murphey, T. W., et al. (2026). Performance comparison of flattenable and rollable booms. "
                 "AIAA SciTech 2026 Forum.",
    "liu23": "Liu, T.-W., et al. (2023). Folding behavior of the thin-walled lenticular deployable composite boom. "
             "Mech. Adv. Mater. Struct.",
    "liu26": "Liu, J., et al. (2026). A large language model-empowered agent for reliable and robust structural "
             "analysis. Struct. Infrastruct. Eng.",
    "zhu18": "Zhu, M., et al. (2018). OpenSeesPy: Python library for the OpenSees finite element framework. "
             "SoftwareX.",
    "hashin80": "Hashin, Z. (1980). Failure criteria for unidirectional fiber composites. J. Appl. Mech.",
    "palmeri24": "Palmeri, F., and Laurenzi, S. (2024). Neural network-based surrogate modeling for buckling "
                 "performance optimization of lightweight-composite collapsible tubular masts. Biomimetics.",
}
REFS["logg12"] = ("Logg, A., Mardal, K.-A., and Wells, G. N. (Eds.) (2012). Automated solution of differential "
                  "equations by the finite element method: The FEniCS book. Springer.")
ORDER = ["murphey15", "fernandez17", "murphey26", "liu23", "liu26", "zhu18", "hashin80", "palmeri24", "logg12"]
NUM = {k: i + 1 for i, k in enumerate(ORDER)}
# full citations for the references slide (authors, venue, volume/pages, DOI from the PDFs in Literature/ or the
# publisher/NTRS/proceedings listings; Murphey 2015 authors given by the user)
FULL = {
    "murphey15": "Murphey, T. W., Francis, W., Davis, B., and Mejia-Ariza, J. M. (2015). High strain composites. "
                 "2nd AIAA Spacecraft Structures Conference, AIAA SciTech Forum, Kissimmee, FL. AIAA 2015-0942.",
    "fernandez17": "Fernandez, J. M. (2017). Advanced deployable shell-based composite booms for small satellite "
                   "structural applications including solar sails. 4th International Symposium on Solar Sailing "
                   "(ISSS 2017), Kyoto, Japan. NASA NTRS 20170001569.",
    "murphey26": "Murphey, T. W., Hunt, D., Browning, D., and Folkers, M. W. (2026). Performance comparison of "
                 "flattenable and rollable booms. AIAA SciTech 2026 Forum, Orlando, FL. AIAA 2026-0802.",
    "liu23": "Liu, T.-W., Bai, J.-B., and Fantuzzi, N. (2023). Folding behavior of the thin-walled lenticular "
             "deployable composite boom: Analytical analysis and many-objective optimization. Mechanics of Advanced "
             "Materials and Structures, 30(11). doi:10.1080/15376494.2022.2053766",
    "liu26": "Liu, J., Geng, Z., Cao, R., Cheng, L., Bocchini, P., and Cheng, M. (2026). A large language "
             "model-empowered agent for reliable and robust structural analysis. Structure and Infrastructure "
             "Engineering. doi:10.1080/15732479.2026.2630123",
    "zhu18": "Zhu, M., McKenna, F., and Scott, M. H. (2018). OpenSeesPy: Python library for the OpenSees finite "
             "element framework. SoftwareX, 7, 6-11. doi:10.1016/j.softx.2017.10.009",
    "hashin80": "Hashin, Z. (1980). Failure criteria for unidirectional fiber composites. Journal of Applied "
                "Mechanics, 47(2), 329-334. doi:10.1115/1.3153664",
    "palmeri24": "Palmeri, F., and Laurenzi, S. (2024). Neural network-based surrogate modeling for buckling "
                 "performance optimization of lightweight-composite collapsible tubular masts. Biomimetics, 9(8), "
                 "494. doi:10.3390/biomimetics9080494",
    "logg12": "Logg, A., Mardal, K.-A., and Wells, G. N. (Eds.) (2012). Automated solution of differential "
              "equations by the finite element method: The FEniCS book. Lecture Notes in Computational Science and "
              "Engineering, 84. Springer. doi:10.1007/978-3-642-23099-8",
}
NB = "\u00a0"      # no-break space: keeps a citation on the line of the word before it


def cite(*keys):
    return NB + "[" + ("," + NB).join(str(NUM[k]) for k in keys) + "]"


def refs(s, keys, bottom=7.45):
    lines = [f"[{NUM[k]}] {REFS[k]}" for k in keys]
    h = text_h([(-1, ln) for ln in lines], 11.45, 0.05, RF, 0) + 0.12
    add_text(s, 0.1, bottom - h, 11.45, h, lines, size=RF, space_after=0, name="References")
    return bottom - h


def img(path):
    with open(path, "rb") as f:
        return f.read()


def pic_fit(s, blob, x, y, maxw, maxh, name=None, border=False):
    im = Image.open(io.BytesIO(blob))
    ar = im.size[1] / im.size[0]
    w = min(maxw, maxh / ar)
    _, w, h = add_pic(s, blob, x, y, w=w, border=border, name=name)
    return w, h


def fig(s, name, x, y):
    """figure from make_final_figs.py at its native size (200 dpi), so its fonts keep their sizes"""
    blob = img(os.path.join(FIGS, name))
    im = Image.open(io.BytesIO(blob))
    _, w, h = add_pic(s, blob, x, y, w=im.size[0] / 200, border=False, name=name)
    return w, h


def B(t):
    return (t, {"bold": True})


def N(t):
    return (t, {})


def G(t):
    return (t, {"color": GREY_TXT})


# ------------------------------------------------------------------ text: bullets with two levels
# A paragraph is (level, runs): -1 = no bullet (24 pt), 0 = bullet (24 pt), 1 = circular sub-bullet (22 pt),
# "h" = bold heading (24 pt), "hc" = centered bold heading. runs: str, (text, opts) or list of (text, opts).
IND = {0: 0.3, 1: 0.58}
LH = 1.22          # Calibri line height / font size in PowerPoint
WRAP = 0.97        # wrap a little earlier than the Pillow metrics, as PowerPoint does
_F = {}


def _font(size, bold):
    k = (size, bold)
    if k not in _F:
        _F[k] = ImageFont.truetype("C:/Windows/Fonts/" + ("calibrib.ttf" if bold else "calibri.ttf"),
                                   int(round(size * 100 / 72)))
    return _F[k]


def _size(level, size=None):
    if size:
        return size if level != 1 else size - 2
    return H1 if level == 1 else H0


def _norm(runs):
    if isinstance(runs, str):
        return [(runs, {})]
    if isinstance(runs, tuple):
        return [runs]
    return runs


def text_h(paras, w, inset=0.05, size=None, space_after=6):
    total = 0.0
    for level, runs in paras:
        sz = _size(level, size)
        avail = (w - 2 * inset - IND.get(level, 0)) * 100 * WRAP
        cur, lines, big = 0.0, 1, sz
        for t, o in _norm(runs):
            rs = o.get("size", sz)
            big = max(big, rs)
            f = _font(rs, o.get("bold", level in ("h", "hc")))
            words = re.sub(r"_\{([^}]*)\}", r"\1", t).split(" ")
            for wd in words:
                wl = f.getlength(wd + " ")
                if cur + wl > avail + f.getlength(" ") and cur > 0:
                    lines, cur = lines + 1, wl
                else:
                    cur += wl
        total += lines * big * LH / 72 + space_after / 72
    return total


def _ppr(p, level, space_after):
    """paragraph properties in schema order: lnSpc, spcBef, spcAft, buFont, buChar / buNone"""
    pPr = p._p.get_or_add_pPr()
    for e in list(pPr):
        pPr.remove(e)
    ln = pPr.makeelement(qn("a:lnSpc"), {})
    ln.append(ln.makeelement(qn("a:spcPct"), {"val": "100000"}))
    pPr.append(ln)
    sb = pPr.makeelement(qn("a:spcBef"), {})
    sb.append(sb.makeelement(qn("a:spcPts"), {"val": "0"}))
    pPr.append(sb)
    sa = pPr.makeelement(qn("a:spcAft"), {})
    sa.append(sa.makeelement(qn("a:spcPts"), {"val": str(int(space_after * 100))}))
    pPr.append(sa)
    if level in IND:
        pPr.set("marL", str(int(Inches(IND[level]))))
        pPr.set("indent", str(-int(Inches(0.3))))
        pPr.append(pPr.makeelement(qn("a:buFont"), {"typeface": "Arial"}))
        pPr.append(pPr.makeelement(qn("a:buChar"), {"char": "•"}))
    else:
        pPr.append(pPr.makeelement(qn("a:buNone"), {}))


def fill_tf(tf, paras, size=None, space_after=6, color=BLACK, align=PP_ALIGN.LEFT):
    for i, (level, runs) in enumerate(paras):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = PP_ALIGN.CENTER if level == "hc" else align
        _ppr(p, level, space_after)
        _runs(p, _norm(runs), _size(level, size), level in ("h", "hc"), color)


def bullets(s, x, y, w, paras, size=None, space_after=6, name=None):
    h = text_h(paras, w, 0.05, size, space_after) + 0.15
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    if name:
        tb.name = name
    tf = tb.text_frame
    tf.word_wrap = True
    tf.auto_size = None
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.05)
    fill_tf(tf, paras, size, space_after)
    return h


def box(s, x, y, w, paras, fill=WHITE, line=BORDER, size=None, space_after=4, inset=0.15, h=None,
        dash=False, anchor=MSO_ANCHOR.TOP, name=None):
    """rounded box as tall as its text, with slack for PowerPoint (unless h is given)"""
    if fill == WHITE and line == BORDER:
        line = ORANGE
    hh = text_h(paras, w, inset, size, space_after) + 0.22
    h = h or hh
    sh = add_box(s, x, y, w, h, None, fill=fill, line=line, anchor=anchor, dash=dash, adj=0.06)
    if name:
        sh.name = name
    tf = sh.text_frame
    tf.margin_left = tf.margin_right = Inches(inset)
    tf.margin_top = tf.margin_bottom = Inches(0.08)
    tf.vertical_anchor = anchor
    fill_tf(tf, paras, size, space_after)
    return h


def fig_title(s, x, y, w, text, align=PP_ALIGN.CENTER):
    add_text(s, x, y, w, 0.42, [[N(text)]], size=FT, space_after=0, align=align, name="Figure title")
    return 0.42


def line(s, x1, y1, x2, y2, color=BLACK, w=1.5, arrow=False):
    c = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    c.line.color.rgb = color
    c.line.width = Pt(w)
    if arrow:
        ln = c.line._get_or_add_ln()
        ln.append(ln.makeelement(qn("a:tailEnd"), {"type": "triangle", "w": "med", "len": "med"}))
    return c


def path(s, pts, arrow=True, color=BLACK, w=1.5):
    for i in range(len(pts) - 1):
        line(s, *pts[i], *pts[i + 1], color=color, w=w, arrow=arrow and i == len(pts) - 2)


# 11-11 diagram colors: (fill, line)
KIND = {"agent": (RGBColor(0xFD, 0xEC, 0xEC), RGBColor(0xC6, 0x28, 0x28)),
        "tool": (BLUE_BG, BLUE_LN),
        "lib": (RGBColor(0xE8, 0xF3, 0xE8), RGBColor(0x2E, 0x7D, 0x32)),
        "human": (RGBColor(0xF3, 0xE8, 0xF7), RGBColor(0x6A, 0x2C, 0x9A)),
        "code": (RGBColor(0xFF, 0xF4, 0xE0), RGBColor(0xE0, 0xA0, 0x10))}


def dbox(s, x, y, w, h, text, kind, bold=False):
    fill, ln = KIND[kind]
    sh = add_box(s, x, y, w, h, [[(text, {"bold": bold})]], fill=fill, line=ln, line_w=2, size=FT, adj=0.16,
                 inset=0.04)
    sh.text_frame.margin_top = sh.text_frame.margin_bottom = Inches(0.02)
    return sh


# ======================================================================================== deck

def main():
    prs = Presentation(L3.BASE)
    media = L3.base_media(prs)
    logo = media["caltech_logo.png"]
    sldIdLst = prs.slides._sldIdLst
    for sldId in list(sldIdLst):
        prs.part.drop_rel(sldId.rId)
        sldIdLst.remove(sldId)
    blank = [lay for lay in prs.slide_layouts if lay.name == "Blank"][0]

    def new_slide(title=None, notes=None):
        s = prs.slides.add_slide(blank)
        if title:
            L3.header(s, title, len(prs.slides), logo)
        # notes text is kept in this script for reference only; no speaker notes are written to the deck
        return s

    # 1 ----------------------------------------------------------------------------- title
    s = new_slide()
    s.shapes.add_picture(io.BytesIO(media["title_bg.png"]), 0, 0, prs.slide_width, prs.slide_height)
    add_text(s, 1.2, 2.3, 10.93, 1.55, ["AI Agents for Optimization of", "Thin-Shell Composites"],
             size=42, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=0)
    add_text(s, 2.4, 3.95, 8.53, 2.6,
             ["Federico Benazzo and Tara Venkatadri",
              "ME 295 Final Presentation",
              "December 9th, 2026",
              [("Disclaimer: These slides were generated by Claude Opus 5.5 (Anthropic) based on an outline "
                "provided by the authors.", {"size": 16, "color": GREY_TXT, "italic": True})]],
             size=24, align=PP_ALIGN.CENTER, space_after=8)

    # 2 ----------------------------------------------------------------------------- background
    s = new_slide("Why Coilable Composite Booms Are Hard to Design",
                  "Thin-shell CFRP booms flatten and coil around a hub for launch, then deploy solar arrays, antennas "
                  "and solar sails. Each load case (bending, torsion, buckling, coiling) is best met by a different "
                  "material, layup and cross-section, and the lightest design has to meet all of them at once.")
    y = 0.85
    y += bullets(s, X, y, 7.1,
                 [(0, "Deploy solar arrays, antennas, solar sails" + cite("murphey15", "fernandez17")),
                  (1, "Flatten and coil on a hub for launch"),
                  (0, "Minimum mass under several loading conditions"),
                  (1, "Compression, bending, torsion"),
                  (0, "Each load case suits a different design" + cite("murphey26")),
                  (1, "Material choice, layup, cross-section geometry")], space_after=8)
    box(s, X, y + 0.15, 7.0,
        [("hc", "Complex optimization problem"),
         (0, "Many coupled variables"),
         (0, "Nontrivial iteration process")], fill=PEACH, line=ORANGE)
    fig_title(s, 7.78, 0.76, 5.08, "Lenticular composite boom" + cite("liu23"))
    add_pic(s, media["liu_fig1a.png"], 7.78, 1.2, w=5.08, border=False, name="liu_fig1a")
    add_pic(s, media["liu_fig1b.png"], 7.79, 4.16, w=5.06, border=False, name="liu_fig1b")
    refs(s, ["murphey15", "fernandez17", "murphey26", "liu23"])

    # 3 ----------------------------------------------------------------------------- problem and goal
    s = new_slide("Problem and Goal",
                  "No established method optimizes thin-shell composites for minimum mass under the desired loads. "
                  "A fixed FE script cannot simply take new input parameters: a new geometry needs a new mesh, a new "
                  "layup a new number of layers through the shell thickness, so every material/layup/geometry needs a "
                  "new FE model. Published boom optimizations vary one variable (e.g. the cross-section geometry of a "
                  "lenticular boom, Liu et al. 2023). An LLM chatbot alone cannot run FEA; it needs tool calls "
                  "(Liu et al. 2026). The agent loop (thought, tool call, observation) is well-suited to the iterative "
                  "design process. OpenSeesPy (Zhu et al. 2018) keeps the model open source; Abaqus, better suited to "
                  "thin-shell composites, verifies it.")
    y = 0.8
    y += box(s, X, y, R - X, [(-1, [B("Problem: "), N("No minimum-mass optimization method for thin-shell "
                                                      "composites under specified loads")])],
             fill=RED_BG, line=RED_LN) + 0.12
    add_text(s, X, y, R - X, 0.5, [[B("Existing methods are insufficient")]], size=H0, space_after=0,
             align=PP_ALIGN.CENTER)
    y += 0.5
    cws = [5.0, 3.75, R - X - 0.4 - 5.0 - 3.75]     # widest column for the longest text
    cols = [[("h", "Fixed FE script"), (1, "New FE model per design"), (1, "Adjusting design parameters requires revising mesh, loading location, etc.")],
            [("h", "Existing optimizers" + cite("liu23")), (1, "One variable (geometry)"),
             (1, "Not multidimensional")],
            [("h", "LLM chatbot alone" + cite("liu26")), (1, "Cannot run FEA itself"),
             (1, "Needs tool calls")]]
    ch = max(text_h(c, w, 0.15, None, 4) for c, w in zip(cols, cws)) + 0.22
    xc = X
    for c, w in zip(cols, cws):
        box(s, xc, y, w, c, h=ch)
        xc += w + 0.2
    y += ch + 0.2
    wg = 8.2
    b1 = [(-1, [B("Goal: "), N("Use a team of AI agents to find the minimum-mass boom under specified loads")]),
          (1, "Agent loop well-suited to iterative design process")]
    b2 = [(-1, [B("OpenSeesPy" + cite("zhu18") + ": "), N("Open source, no license required")]),
          (-1, [B("Abaqus: "), N("Verification")])]
    bh = max(text_h(b1, wg, 0.15, None, 4), text_h(b2, R - X - wg - 0.2, 0.15, None, 4)) + 0.28
    box(s, X, y, wg, b1, fill=GREEN_BG, line=GREEN_LN, h=bh)
    box(s, X + wg + 0.2, y, R - X - wg - 0.2, b2, fill=PEACH, line=ORANGE, h=bh)
    refs(s, ["liu23", "liu26", "zhu18"])

    # 4 ----------------------------------------------------------------------------- agent system
    s = new_slide("Agent System",
                  "Simplified 11/11 diagram with the Abaqus loop as of Lab Report 3: Claude runs on the lab server that "
                  "has Abaqus, so the translated Abaqus script runs there directly (at most 8 CPUs) and the comparison "
                  "agent reads the ODB; no files move by hand. Three LLM agents make the decisions that need judgment; "
                  "every step a script can do is a deterministic Python tool, each verified by hand and by a regression "
                  "suite (395 checks). The results comparison agent sees only the outputs of the OpenSeesPy and Abaqus "
                  "runs, never the code that built them, so the agent that verifies a model is not the one that "
                  "created it.")
    # legend
    lx = 0.25
    for kind, lab, w in (("agent", "Agent (LLM)", 1.35), ("tool", "Tool", 0.6), ("lib", "Library", 0.85),
                         ("human", "Human", 0.8), ("code", "Code run", 1.05)):
        fill, ln = KIND[kind]
        add_box(s, lx, 0.82, 0.35, 0.22, None, fill=fill, line=ln, line_w=1.5, adj=0.3)
        add_text(s, lx + 0.4, 0.72, w + 0.1, 0.4, [[N(lab)]], size=FT, space_after=0, wrap=False)
        lx += 0.4 + w + 0.3
    # diagram rows spread vertically to fill the slide: y positions and box heights scaled by K about the legend
    K, Y0 = 1.13, 0.72

    def Y(v):
        return Y0 + (v - Y0) * K

    def DB(x, y, w, h, *a, **k):
        return dbox(s, x, Y(y), w, h * K, *a, **k)

    def LN(x1, y1, x2, y2, **k):
        return line(s, x1, Y(y1), x2, Y(y2), **k)

    def PT(pts, **k):
        return path(s, [(x, Y(y)) for x, y in pts], **k)

    # librarian and catalogs
    DB(1.6, 1.17, 4.15, 0.45, "Librarian agent", "agent", bold=True)
    for (x, w, t) in ((1.6, 1.25, "Materials"), (2.95, 1.1, "Layups"), (4.15, 1.6, "Cross-sections")):
        DB(x, 1.87, w, 0.45, t, "lib")
        LN(x + w / 2, 1.62, x + w / 2, 1.87, arrow=True)
        LN(x + w / 2, 2.32, x + w / 2, 2.6, arrow=True)
    # orchestrator row
    DB(0.25, 2.6, 1.15, 0.7, "User input", "human")
    DB(1.6, 2.6, 4.15, 0.7, "Optimization orchestrator agent", "agent", bold=True)
    DB(5.95, 2.6, 1.15, 0.7, "User output", "human")
    DB(7.25, 2.6, 1.55, 0.7, "User reviews comparison", "human")
    LN(1.4, 2.95, 1.6, 2.95, arrow=True)
    LN(5.75, 2.95, 5.95, 2.95, arrow=True)
    PT([(8.025, 2.6), (8.025, 2.47), (5.45, 2.47), (5.45, 2.6)])
    # OpenSeesPy tools
    for (x, w, t) in ((0.25, 1.65, "Ply/layup code"), (2.0, 1.35, "Mesh code"), (3.45, 1.6, "Load/BC code")):
        DB(x, 3.6, w, 0.45, t, "tool")
        LN(x + w / 2, 4.05, x + w / 2, 4.25, arrow=True)
    LN(2.675, 3.3, 2.675, 3.6, arrow=True)
    LN(1.075, 3.45, 4.25, 3.45)
    LN(1.075, 3.45, 1.075, 3.6, arrow=True)
    LN(4.25, 3.45, 4.25, 3.6, arrow=True)
    DB(0.25, 4.25, 4.8, 0.45, "Aggregator: One standalone script", "tool")
    LN(2.55, 4.7, 2.55, 4.9, arrow=True)
    DB(1.2, 4.9, 2.7, 0.45, "OpenSeesPy run", "code")
    LN(2.55, 5.35, 2.55, 5.45)
    LN(1.5, 5.45, 4.0, 5.45)
    LN(1.5, 5.45, 1.5, 5.55, arrow=True)
    LN(4.0, 5.45, 4.0, 5.55, arrow=True)
    DB(0.25, 5.55, 2.5, 0.45, "Objective/constraints", "tool")
    DB(2.95, 5.55, 2.1, 0.45, "Visualizer", "tool")
    LN(1.5, 6.0, 1.5, 6.15)
    LN(4.0, 6.0, 4.0, 6.15)
    PT([(1.5, 6.15), (5.3, 6.15), (5.3, 3.3)])
    # Abaqus verification loop (Lab Report 3: runs on the lab server, comparison agent reads the ODB)
    PT([(5.65, 3.3), (5.65, 3.45), (7.075, 3.45), (7.075, 3.6)])
    DB(5.85, 3.6, 2.45, 0.45, "Abaqus translator", "tool")
    PT([(5.05, 4.47), (5.55, 4.47), (5.55, 3.82), (5.85, 3.82)])
    LN(7.075, 4.05, 7.075, 4.25, arrow=True)
    DB(5.85, 4.25, 2.45, 0.45, "Abaqus run", "code")
    LN(7.075, 4.7, 7.075, 4.95, arrow=True)
    DB(5.85, 4.95, 2.7, 0.7, "Results comparison agent", "agent", bold=True)
    LN(3.9, 5.12, 5.85, 5.12, arrow=True)
    LN(8.45, 4.95, 8.45, 3.3, arrow=True)
    # key points
    xr, wr = 9.0, R - 9.0
    y = 0.85
    y += box(s, xr, y, wr, [("h", "Deterministic Python tools"), (1, "Each manually verified"),
                             (1, "Write, run, analyze FE")], fill=BLUE_BG, line=BLUE_LN) + 0.25
    y += box(s, xr, y, wr, [("h", "Agents split by"),
                             (1, [B("Permissions: "), N("Only librarian has web access")]),
                             (1, [B("Information: "), N("Verifier sees only Abaqus and OpenSeesPy outputs")])],
             fill=RED_BG, line=RED_LN, space_after=6) + 0.2
    box(s, xr, y, wr, [(-1, [B("→ Prevents hallucinations")])], fill=PEACH, line=ORANGE)

    # 5 ----------------------------------------------------------------------------- baseline setup
    s = new_slide("Baseline: Sandboxed Tape-Spring Catalogs",
                  "Lab Report 3 baseline: sandbox copies of the three catalogs with 3 materials, 3 layups and 3 tape-"
                  "spring radii (27 designs), so that the optimum is known to the user. L001 is the IM7/8552 row of the "
                  "real material catalog. Every tape spring subtends 180 deg; only the radius changes. Doctored entries: "
                  "1000x density, a 10-ply [0]10 layup (3.3x thicker) and R = 200 mm only add mass; strengths x 0.001 "
                  "trigger Hashin failure; [90/90/90] and R = 2 mm miss the 2 cm deflection limit (I scales as R^3), and "
                  "R = 2 mm also fails coiling. The real catalogs were not touched.")
    add_table(s, X, 0.85, [2.1, 2.25, 1.5, 1.25],
              [["Role", "Material", "Layup", "Radius"],
               ["Should be optimal", "L001 IM7/8552", "[0/0/0]", "20 mm"],
               ["Heavier", "1000 × density", "[0]_{10}", "200 mm"],
               ["Should fail", "Strengths × 0.001", "[90/90/90]", "2 mm"]],
              size=FT, row_h=0.55, first_col_bold=True,
              fills={(1, None): GREEN_BG, (3, None): RED_BG})
    y = 0.85 + 4 * 0.55 + 0.3
    add_text(s, X, y, 7.1, 0.5, [[B("Why each doctored entry should lose")]], size=H0, space_after=0)
    y += 0.55 + bullets(s, X, y + 0.55, 7.1,
            [(0, "Increased density and thickness, R = 200 mm: More mass"),
             (0, "Strengths × 0.001: Hashin failure" + cite("hashin80")),
             (0, "[90/90/90], R = 2 mm: Too flexible")], space_after=8)
    xr, wr = 7.75, R - 7.75
    y = 0.85
    y += box(s, xr, y, wr, [(-1, [B("Objective: "), N("Minimum mass")])]) + 0.15
    # constraints as pictures (make_load_case_figs.py): geometry and each load case with its supports
    add_text(s, xr, y, wr, 0.5, [[B("Constraints")]], size=H0, space_after=0)
    y += 0.55
    cw = (wr - 0.08) / 2
    for k, (name, title) in enumerate([("lc_geometry.png", "Geometry"), ("lc_axial.png", "Axial load"),
                                       ("lc_tip.png", "Transverse tip load"), ("lc_coiling.png", "Coiling")]):
        cx, cy = xr + (k % 2) * (cw + 0.08), y + (k // 2) * 2.37
        fig_title(s, cx, cy, cw, title)
        fig(s, name, cx, cy + 0.42)
    box(s, X, 5.95, 7.1, [(-1, [("3 × 3 × 3 = 27 ", {"bold": True, "size": 32, "color": ORANGE}),
                               G("possible designs")])], fill=PEACH, line=ORANGE, anchor=MSO_ANCHOR.MIDDLE, h=0.75)
    refs(s, ["hashin80"])

    # 6 ----------------------------------------------------------------------------- baseline result
    s = new_slide("Baseline: Orchestrator Finds the Known Optimum",
                  "The pre-screen (exact CLT coiling index, beam-theory stiffness, no FE) rejected 19 of the 27 "
                  "designs, so only 8 FE iterations were needed. The feasible designs were run in order of increasing "
                  "mass, so the optimum came first (iteration 1); the other 7 feasible designs were heavier. The "
                  "tools-only baseline (no agent loop, 2.5 mm mesh) and the orchestrator (5 mm mesh) agree; the small "
                  "differences come from the mesh size. Abaqus agreed within ~3%.")
    fw, _ = fig(s, "screening_27_designs.png", X, 1.17)
    fig_title(s, X, 0.78, fw, "27 designs: Pre-screen and FE iterations")
    xr, wr = 6.95, R - 6.95
    add_table(s, xr, 0.85, [2.95, 1.55, 1.58],
              [["Quantity", "Tools only", "Orchestrator"],
               ["Mass (g)", "10.42", "10.40"],
               ["Tip deflection (mm)", "8.52", "8.60"],
               ["F, 1 N tip load", "4.2×10⁻⁴", "3.7×10⁻⁴"],
               ["F, 10 N axial", "4.0×10⁻⁷", "3.9×10⁻⁷"],
               ["F, coiling", "0.183", "0.183"]],
              size=FT, row_h=0.42, first_col_bold=True)
    y = 0.85 + 6 * 0.42 + 0.05
    add_text(s, xr, y, wr, 0.4, [[G("F: Hashin failure index")]], size=FT, space_after=0)
    bullets(s, xr, y + 0.45, wr,
            [(0, "Good agreement: Orchestrator vs. tools only (differences from mesh size)"),
             (0, "Pre-screen rejected 19 of 27 before FE"),
             (0, "Feasible designs run from lowest mass"),
             (1, "Optimum at iteration 1")], space_after=4)
    box(s, X, 5.8, 6.4,
        [(-1, [B("Finds the known answer "), N("→ Trusted for problems without an intuitive answer")])],
        fill=GREEN_BG, line=GREEN_LN)

    # 7 ----------------------------------------------------------------------------- full catalog: requirements
    s = new_slide("Full Catalog: Requirements and Pre-Screen",
                  "Test Case 3 of Lab Report 4, the most complex case. Full catalogs: 36 materials with complete data, "
                  "199 layups and 100 cross-sections (tape springs, TRAC, omega, corrugated) = 716,400 designs. The "
                  "50 N lateral load on the 1 m cantilever is checked as a uniform 50 kN mm end moment (conservative). "
                  "The pre-screen (closed-form estimates, ~20 s) leaves 3,322 designs; torsion removes every open "
                  "section: the best tape spring and TRAC reach 0.24% and 0.86% of the required GJ. Survivors: 9 "
                  "closed sections (C005-C008, C016, M005, M006, M021, M022), 26 materials, 165 layups.")
    req = [("h", "Requirements"), (0, "Minimum mass"), (0, "1 m cantilever"),
           (0, "Any catalog design"), (1, "36 materials × 199 layups × 100 cross-sections"),
           (0, "Tip stiffness ≥ 25 N/mm"), (0, "No buckling, 50 N lateral load"), (0, "Twist ≤ 1°, 100 N·mm"),
           (0, "Coils on hub of 100 mm radius"), (0, "No Hashin failure")]
    sa = 3
    while text_h(req, 5.0, 0.15, None, sa + 1) + 0.22 <= 5.85:    # spread the list down to ~6.7 in
        sa += 1
    box(s, X, 0.85, 5.0, req, space_after=sa, h=5.85)
    xr = 5.6
    fw, fh = fig(s, "prescreen_tc3.png", xr, 1.25)
    fig_title(s, xr, 0.78, fw, "Pre-screen of all 716,400 designs: First failed check")
    bullets(s, xr, 1.45 + fh, 11.6 - xr,
            [(0, "3,322 pass (0.5%)"),
             (0, "Pre-screening algorithm modified many times to allow borderline designs")], space_after=8)

    # 8 ----------------------------------------------------------------------------- grid search + path (12-04-26:
    #   former slides 8 and 9 merged; pre-screen table dropped, iteration comments shortened, OpenSeesPy deformed
    #   twist of an omega boom (iteration 1) under the 100 N mm torque added)
    s = new_slide("Calibrated Grid Search Through the Design Space",
                  "The pre-screen survivors are run in FE in order of increasing mass. After each FE run the study "
                  "tool multiplies the closed-form estimates by the measured FE/estimate ratio and re-ranks the "
                  "candidates, dropping designs that are now unlikely to pass or heavier than the best feasible "
                  "design. it1-3 exposed pre-screen gaps (shear term, closed-boom buckling); it4-6 are the first "
                  "feasible designs and it6 is the final design (104.9 g); it7-8 are 2.6% lighter C008 designs that "
                  "pass in OpenSeesPy but fail the Abaqus buckling check (next slide); it9-20 are calibration probes "
                  "to reach the 20-iteration minimum and improve future pre-screens. Right: OpenSeesPy twist of it1 "
                  "(L028 [0/0/0] omega M006, the lightest pre-screen candidate, later too flexible in bending) under "
                  "the 100 N mm tip torque (linear): 0.031 deg at the tip vs. the 1 deg limit, drawn x806; the grey "
                  "lines are the undeformed edges.")
    # left: the four steps of the loop
    wl = 3.75
    steps = ["Sort survivors by mass", "FE model of next lightest", "Calibrate: FE / estimate ratio",
             "Drop unlikely or heavier designs"]
    y = 0.9
    for i, st in enumerate(steps):
        sh = add_box(s, X, y, 0.5, 0.5, [[B(str(i + 1))]], fill=ORANGE, line=None, size=H1, color=WHITE,
                     shape=MSO_SHAPE.OVAL, inset=0)
        sh.text_frame.margin_top = sh.text_frame.margin_bottom = 0
        bh = box(s, X + 0.62, y - 0.05, wl - 0.62, [(-1, st)], anchor=MSO_ANCHOR.MIDDLE, size=H1)
        cy = y + max(bh, 0.5)
        if i < len(steps) - 1:
            line(s, X + 0.25, y + 0.5, X + 0.25, cy + 0.22, color=ORANGE, w=2.25, arrow=True)
        y = cy + 0.22
    box(s, X, y + 0.05, wl, [(-1, [B("Repeat "), N("for ≥ 20 iterations, until no lighter design can pass")])],
        fill=GREEN_BG, line=GREEN_LN, size=H1)
    # middle: mass history of the 20 FE iterations
    xm = X + wl + 0.2
    fw, _ = fig(s, "iteration_history_tc3.png", xm, 1.2)
    fig_title(s, xm, 0.78, fw, "Mass and outcome of each FE iteration")
    # right: OpenSeesPy deformed shape of the final design, then the iterations in brief
    xr = xm + fw + 0.15
    wr = R - xr
    add_text(s, xr, 0.78, wr, 0.75, [[N("Omega boom (it1): Torsion")], [N("OpenSeesPy, 100 N·mm")]],
             size=FT, space_after=0, align=PP_ALIGN.CENTER, name="Figure title")
    _, dh = pic_fit(s, img(os.path.join(FIGS, "torsion_omega_it1.png")), xr, 1.5, wr, 3.5,
                    name="torsion_omega_it1")
    bullets(s, xr, 1.6 + dh, wr,
            [(0, [B("it6: "), N("Final, 104.9 g")]),
             (0, [B("it7-8: "), N("Fail Abaqus")]),
             (0, [B("it9-20: "), N("Calibration")])], size=H1, space_after=4)

    # 10 ---------------------------------------------------------------------------- abaqus caught it7, it8
    s = new_slide("Abaqus Verification Caught a False Optimum",
                  "it7 and it8 (L006 IM7 [+-45/0/0/+-45] C008, 102.2 g, 2.6% lighter than it6) passed in OpenSeesPy: "
                  "the imperfect load path kept rising to 51.0 kN mm. The all-load-case Abaqus check found a local "
                  "buckling mode on the compressed side at 49.5 kN mm (linear buckling analysis), below the 50 kN mm "
                  "requirement, so both were rejected. it6 (104.9 g) has its first Abaqus buckling at 56.4 kN mm and is "
                  "the final design. OpenSeesPy is fast and open source for the search; Abaqus, better suited to thin "
                  "shells but more expensive, confirms the final design.")
    fw, _ = fig(s, "buckling_it6_it7.png", 0.2, 1.2)
    fig_title(s, 0.2, 0.78, fw, "OpenSeesPy path vs. Abaqus linear buckling analysis (LBA)")
    xr, wr = 7.6, R - 7.6
    bullets(s, xr, 0.85, wr,
            [(0, "OpenSeesPy: Fast"),
             (1, "Initial analysis, quick iteration"),
             (0, "it7, it8: 2.6% lighter"),
             (1, "Pass in OpenSeesPy"),
             (0, "Abaqus: Local buckling"),
             (1, "49.5 < 50 kN·mm"),
             (1, "it7, it8 rejected"),
             (0, "it6: Abaqus 56.4 kN·mm"),
             (1, "Final design, 104.9 g")], space_after=6)
    box(s, X, 6.05, R - X - 1.7,
        [(-1, [B("OpenSeesPy for the search, "), N("Abaqus to confirm the final design")])],
        fill=GREEN_BG, line=GREEN_LN)

    # 11 ---------------------------------------------------------------------------- final design
    s = new_slide("Final Design: [60/0/0/60] Corrugated Boom, 104.9 g",
                  "Iteration 6: material L011 (T1100G carbon/epoxy), layup [60/0/0/60], closed corrugated section C008 "
                  "(R 9 mm). Fraction of constraint = demand/capacity (< 1 = met). Buckling is the OpenSeesPy imperfect "
                  "path, stopped at 52.2 kN mm while still rising (lower bound); the Abaqus linear buckling analysis "
                  "gives 56.4 kN mm (+8%) and the Abaqus Riks path keeps rising to 2x the requirement. Abaqus vs. "
                  "OpenSeesPy for the linear cases: tip -0.12%, twist +0.36%, lateral +0.11%. Coiling is a closed-form "
                  "CLT + Hashin check, not an FE run. Mesh convergence 4.5 -> 2.7 mm: k 0.24%, Hashin F 3.2%.")
    uw, _ = pic_fit(s, img(os.path.join(L4FIG, "uz_tara.png")), X, 1.2, 4.0, 2.85, name="uz")
    fig_title(s, X - 0.1, 0.78, uw + 0.2, "Deformation, 25 N tip load (× 111)")
    fw, _ = fig(s, "moment_rotation_it6.png", 4.45, 1.17)
    fig_title(s, 4.45, 0.78, fw, "Lateral bending: Moment vs. rotation")
    xr, wr = 9.2, R - 9.2
    dpar = [("h", "Design"), (1, "T1100G carbon/epoxy"), (1, "[60/0/0/60], 0.14 mm"),
            (1, "Closed corrugated"), (1, "Mesh converged")]
    dh = text_h(dpar, wr, 0.15, None, 6) + 0.22
    box(s, xr, (0.78 + 4.07 - dh) / 2, wr, dpar, space_after=6)
    add_table(s, (13.333 - 9.9) / 2, 4.14, [3.0, 1.75, 0.85, 1.4, 2.9],
              [["Load case", "OpenSeesPy", "Limit", "Fraction of constraint", "Abaqus difference"],
               ["Tip stiffness, 25 N", "27.8 N/mm", "≥ 25", "0.90", "−0.12%"],
               ["Buckling, 50 N lateral load", "≥ 52.2 kN·mm", "≥ 50", "0.96", "+8% (linear buckling)"],
               ["Twist, 100 N·mm", "0.0037°", "≤ 1°", "0.004", "+0.36%"],
               ["Hashin F, 50 N lateral load", "0.0015", "< 1", "0.002", "+0.11% (u_{y})"],
               ["Hashin F, tip load", "0.38", "< 1", "0.38", "—"],
               ["Hashin F, coiled on hub", "0.45", "< 1", "0.45", "Closed form"]],
              size=FT, row_h=[0.7] + [0.4] * 6, first_col_bold=True,
              fills={(1, 3): PEACH, (2, 3): PEACH})

    # 11b --------------------------------------------------------------------------- geometry optimization (12-04-26)
    s = new_slide("Ongoing: Continuous TRAC Shape Optimization",
                  "Study trac_1m_comp25N_k1_hub35 (12-03-26): 1 m TRAC, 25 N compression with pinned ends, tip "
                  "stiffness >= 1 N/mm (5 N, <= 5 mm), coils on a 35 mm hub. Catalog phase: 20 catalog TRACs, best "
                  "R013 with L028 (M55JB) [0/0/0], 15.21 g. Shape phase: material and layup fixed, cross-section "
                  "x = (web w, flange radii R_A, R_B, flange angles theta_A, theta_B). Stage 1: SLSQP on the closed-form "
                  "screen corrected by the FE/estimate ratios of the catalog winner (seconds). Stage 2: constrained "
                  "Bayesian optimization; Gaussian processes model the log FE/estimate residual of each constraint, "
                  "acquisition = expected improvement x probability of feasibility. it21-23 walked the mass down; "
                  "the asymmetric points it24-27 lost 10-35% of the stiffness to shear-centre twist (Abaqus confirmed "
                  "it27), so from it28 the designs were symmetric by user decision. Best: it35, web 8 mm, 30 deg flanges "
                  "of R 62.63 mm, 13.79 g (-9.3%), stiffness and buckling active; Abaqus agrees on the bending case "
                  "(pinned-end buckling cannot be exported to Abaqus yet).")
    wl = 6.0
    y = 0.85
    y += box(s, X, y, wl,
             [("h", "Hybrid optimizer"),
              (0, "Start: Best catalog TRAC"),
              (0, "5 variables: Web, flange radii, angles"),
              (0, "Stage 1: Gradient-based (SLSQP)"),
              (1, "Calibrated closed forms"),
              (0, "Stage 2: Bayesian optimization"),
              (1, "Learns FE vs. closed-form error")], line=ORANGE, space_after=6) + 0.2
    box(s, X, y, wl,
        [(-1, [B("15.21 → 13.79 g (−9.3%)")]),
         (1, "Asymmetric flanges: Too flexible"),
         (1, "Abaqus agrees (bending)")], fill=GREEN_BG, line=GREEN_LN, space_after=4)
    xr = X + wl + 0.3
    fw, fh = fig(s, "trac_sections.png", xr, 1.2)
    fig_title(s, xr, 0.78, fw, "Cross-sections chosen by the optimizer (same scale)")
    y2 = 1.2 + fh + 0.05
    fig_title(s, xr, y2, fw, "Mass: 1 m TRAC, 25 N buckling, ≥ 1 N/mm")
    fig(s, "trac_shape_history.png", xr, y2 + 0.42)

    # 12 ---------------------------------------------------------------------------- conclusion
    s = new_slide("Conclusion and Future Work")
    half = (R - X - 0.3) / 2
    top = 0.85
    bottom = refs(s, ["palmeri24", "logg12"], bottom=7.5) - 0.06   # references lower, boxes end above them
    box(s, X, top, half,
        [("h", "Summary"),
         (0, "Agent system for lightweight thin-shell composite booms"),
         (1, "Agents split by permissions and information"),
         (0, "Baseline: Finds the known optimum"),
         (0, "Full catalog (beyond intuitive design): 716,400 designs, 20 FE runs"),
         (0, "Abaqus verification pipeline caught and corrected a false optimum")], line=ORANGE, space_after=14, h=bottom - top)
    xr = X + half + 0.3
    box(s, xr, top, half,
        [("h", "Future work"),
         (0, "Continuous geometry optimization" + cite("palmeri24")),
         (1, "Ongoing: TRAC shape optimizer"),
         (0, "Other open-source FE software, e.g., FEniCS" + cite("logg12")),
         (1, "Smaller errors vs. Abaqus"),
         (1, "Shorter simulation times"),
         (0, "More complex analyses"),
         (1, "Coiling on the hub, folding with contact")], line=ORANGE, space_after=14, h=bottom - top)

    # 13 ---------------------------------------------------------------------------- references
    s = new_slide("References")
    tb = s.shapes.add_textbox(Inches(X), Inches(0.8), Inches(R - X), Inches(6.0))
    tb.name = "Full references"
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = Inches(0.05)
    for i, k in enumerate(ORDER):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        _ppr(p, -1, 7)
        p._p.pPr.set("marL", str(int(Inches(0.5))))
        p._p.pPr.set("indent", str(-int(Inches(0.5))))
        _runs(p, [(f"[{NUM[k]}]\t", {}), (FULL[k], {})], 16, False, BLACK)

    # 14 ---------------------------------------------------------------------------- questions
    s = new_slide()
    s.shapes.add_picture(io.BytesIO(media["title_bg.png"]), 0, 0, prs.slide_width, prs.slide_height)
    add_text(s, 1.2, 2.5, 10.93, 2.2, ["Thank you!", "Questions?"],
             size=42, bold=True, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, space_after=8)

    prs.save(OUT)
    print("wrote", OUT, len(prs.slides), "slides")


if __name__ == "__main__":
    main()
