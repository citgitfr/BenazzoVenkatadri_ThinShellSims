"""Builds 'Final Report.docx' (ME 295 final report) in IEEE conference format, from the same text as
Final_Report.tex: US Letter, margins 0.75/1/0.625/0.625 in, title block in one column, body in two 3.5 in
columns, Times New Roman 10 pt, small-caps section headings, 8 pt captions and references.
Fig. 1 spans both columns as a floating picture anchored at the top of the page that holds its anchor
paragraph (its caption is drawn into the picture so that the two cannot separate).
Needs python-docx and matplotlib (shells env).
Inline markup in paragraph text: *italic*, **bold**, _{sub}, ^{sup}.
"""
import copy
import textwrap
import os
import re

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.image as mpimg
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import qn, nsdecls
from docx.shared import Inches, Pt, RGBColor

HERE = os.path.dirname(os.path.abspath(__file__))
FIGS = os.path.join(HERE, "figs")
OUT = os.path.join(HERE, "Final Report.docx")
FONT = "Times New Roman"

# ---------------------------------------------------------------- Fig. 1 with its caption drawn in
FIG1_W = 6.0  # in
FIG1_CAP = ("Fig. 1.  Agent system. Agents (red) are driven by Claude; tools (blue) are deterministic Python "
            "scripts; catalogs (green) are maintained by the librarian. The left branch writes and runs the "
            "OpenSeesPy model; the right branch is the Abaqus verification loop, run on the shared lab server.")
img = mpimg.imread(os.path.join(FIGS, "system_diagram.png"))
rows = (img[:, :, :3].min(axis=2) < 0.95).any(axis=1).nonzero()[0]   # crop blank margin at top/bottom
img = img[max(rows[0] - 10, 0): rows[-1] + 20]
ih, iw = img.shape[:2]
img_h = FIG1_W * ih / iw
cap_lines = textwrap.wrap(FIG1_CAP, 128)
cap_h = 0.08 + len(cap_lines) * 8 * 1.2 / 72
plt.rcParams["font.family"] = "serif"
plt.rcParams["font.serif"] = [FONT, "DejaVu Serif"]
fig = plt.figure(figsize=(FIG1_W, img_h + cap_h), dpi=400)
ax = fig.add_axes([0, cap_h / (img_h + cap_h), 1, img_h / (img_h + cap_h)])
ax.imshow(img)
ax.axis("off")
fig.text(0.0, (cap_h - 0.06) / (img_h + cap_h), "\n".join(cap_lines), fontsize=8, va="top", ha="left",
         linespacing=1.2)
FIG1 = os.path.join(FIGS, "system_diagram_captioned.png")
fig.savefig(FIG1, dpi=400, facecolor="white")
plt.close(fig)

# ---------------------------------------------------------------- document and page setup
doc = Document()
zoom = doc.settings.element.find(qn("w:zoom"))
if zoom is not None and zoom.get(qn("w:percent")) is None:
    zoom.set(qn("w:percent"), "100")
st = doc.styles["Normal"]
st.font.name = FONT
st.font.size = Pt(10)
st.element.rPr.rFonts.set(qn("w:eastAsia"), FONT)
st.element.rPr.rFonts.set(qn("w:hAnsi"), FONT)
st.paragraph_format.space_after = Pt(0)
st.paragraph_format.space_before = Pt(0)
st.paragraph_format.line_spacing = 1.0
doc.core_properties.title = "AI Agents for Optimization of Thin-Shell Composites"
doc.core_properties.author = "Federico Benazzo and Tara Venkatadri"

sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.5), Inches(11)
sec.left_margin = sec.right_margin = Inches(0.625)
sec.top_margin = Inches(0.75)
sec.bottom_margin = Inches(1.0)
COL_W = 3.5  # in


def set_cols(section, n):
    sp = section._sectPr
    cols = sp.find(qn("w:cols"))
    if cols is None:
        cols = OxmlElement("w:cols")
        sp.append(cols)
    cols.set(qn("w:num"), str(n))
    cols.set(qn("w:space"), "360")  # 0.25 in


TOKEN = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*|_\{[^}]+\}|\^\{[^}]+\})")


def add_runs(p, text, size=None, italic=False, bold=False, small_caps=False):
    for part in TOKEN.split(text):
        if not part:
            continue
        r_italic, r_bold, sub, sup = italic, bold, False, False
        if part.startswith("**"):
            part, r_bold = part[2:-2], True
        elif part.startswith("*"):
            part, r_italic = part[1:-1], True
        elif part.startswith("_{"):
            part, sub = part[2:-1], True
        elif part.startswith("^{"):
            part, sup = part[2:-1], True
        r = p.add_run(part)
        r.italic, r.bold = r_italic, r_bold
        if size:
            r.font.size = Pt(size)
        if small_caps:
            r.font.small_caps = True
        if sub:
            r.font.subscript = True
        if sup:
            r.font.superscript = True
    return p


def para(text, indent=True, size=None, after=0, before=0):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if indent:
        p.paragraph_format.first_line_indent = Inches(0.2)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.widow_control = True
    return add_runs(p, text, size=size)


def lead(label, text):
    p = para("")
    r = p.add_run(label + ": ")
    r.italic = True
    return add_runs(p, text)


ROMAN = iter(["I", "II", "III", "IV", "V", "VI", "VII", "VIII"])
SUB = {"n": 0}


def heading(title, numbered=True):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(8)
    p.paragraph_format.space_after = Pt(4)
    p.paragraph_format.keep_with_next = True
    r = p.add_run((next(ROMAN) + ". " if numbered else "") + title)
    r.font.small_caps = True
    SUB["n"] = 0
    return p


def subheading(title):
    letter = "ABCDEFGH"[SUB["n"]]
    SUB["n"] += 1
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    r = p.add_run(f"{letter}. {title}")
    r.italic = True
    return p


def figure(path, width, caption):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(path, width=Inches(width))
    c = doc.add_paragraph()
    c.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    c.paragraph_format.space_before = Pt(3)
    c.paragraph_format.space_after = Pt(8)
    add_runs(c, caption, size=8)


def float_top(paragraph, path, width):
    """Picture anchored to `paragraph`, centered between the margins at the top of that page, text above
    and below (Word: Layout Options > Top and Bottom), spanning both columns."""
    run = paragraph.runs[0] if paragraph.runs else paragraph.add_run()
    new = paragraph.add_run()
    new.add_picture(path, width=Inches(width))
    inline = new._r.find(".//" + qn("wp:inline"))
    cx, cy = inline.find(qn("wp:extent")).get("cx"), inline.find(qn("wp:extent")).get("cy")
    graphic = inline.find(qn("a:graphic"))
    docpr = inline.find(qn("wp:docPr"))
    anchor = parse_xml(
        f'<wp:anchor {nsdecls("wp", "a")} distT="0" distB="114300" distL="0" distR="0" simplePos="0" '
        f'relativeHeight="251659264" behindDoc="0" locked="1" layoutInCell="1" allowOverlap="0">'
        f'<wp:simplePos x="0" y="0"/>'
        f'<wp:positionH relativeFrom="margin"><wp:align>center</wp:align></wp:positionH>'
        f'<wp:positionV relativeFrom="margin"><wp:align>top</wp:align></wp:positionV>'
        f'<wp:extent cx="{cx}" cy="{cy}"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
        f'<wp:wrapTopAndBottom/>'
        f'<wp:docPr id="{docpr.get("id")}" name="{docpr.get("name")}"/>'
        f'<wp:cNvGraphicFramePr/></wp:anchor>')
    anchor.append(copy.deepcopy(graphic))
    drawing = inline.getparent()
    drawing.remove(inline)
    drawing.append(anchor)
    # move the picture run to the start of the paragraph
    paragraph._p.remove(new._r)
    first = paragraph._p.find(qn("w:r"))
    if first is not None:
        first.addprevious(new._r)
    else:
        paragraph._p.append(new._r)


TBLPR_AFTER = {"w:tblBorders": ("w:shd", "w:tblLayout", "w:tblCellMar", "w:tblLook", "w:tblCaption", "w:tblDescription"),
               "w:tblCellMar": ("w:tblLook", "w:tblCaption", "w:tblDescription")}


def put_tblpr(tblPr, el, tag):
    """Insert `el` into tblPr in schema order (Word rejects out-of-order table properties)."""
    old = tblPr.find(qn(tag))
    if old is not None:
        tblPr.remove(old)
    tblPr.insert_element_before(el, *TBLPR_AFTER[tag])


def no_borders(t):
    tblPr = t._tbl.tblPr
    b = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        e = OxmlElement(f"w:{edge}")
        e.set(qn("w:val"), "nil")
        b.append(e)
    put_tblpr(tblPr, b, "w:tblBorders")


def table(no, title, header, rows, widths):
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_before = Pt(8)
    cap.paragraph_format.keep_with_next = True
    add_runs(cap, "TABLE " + no, size=8)
    cap2 = doc.add_paragraph()
    cap2.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap2.paragraph_format.keep_with_next = True
    cap2.paragraph_format.space_after = Pt(3)
    add_runs(cap2, title, size=8, small_caps=True)
    t = doc.add_table(rows=1 + len(rows), cols=len(header))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    tblPr = t._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side in ("left", "right"):
        e = OxmlElement(f"w:{side}"); e.set(qn("w:w"), "58"); e.set(qn("w:type"), "dxa"); mar.append(e)
    put_tblpr(tblPr, mar, "w:tblCellMar")
    for j, w in enumerate(widths):
        t.columns[j].width = Inches(w)
    allrows = [header] + rows
    for i, row in enumerate(allrows):
        for j, val in enumerate(row):
            cell = t.cell(i, j)
            cell.width = Inches(widths[j])
            cp = cell.paragraphs[0]
            cp.alignment = WD_ALIGN_PARAGRAPH.LEFT if j == 0 else WD_ALIGN_PARAGRAPH.CENTER
            cp.paragraph_format.keep_with_next = i < len(allrows) - 1
            add_runs(cp, val, size=8)
    # IEEE rules: top, below header, bottom
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):   # schema order
        e = OxmlElement(f"w:{edge}")
        if edge in ("top", "bottom"):
            e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "6"); e.set(qn("w:color"), "000000")
        else:
            e.set(qn("w:val"), "nil")
        borders.append(e)
    put_tblpr(tblPr, borders, "w:tblBorders")
    for tc in t.rows[0]._tr.tc_lst:
        tcPr = tc.get_or_add_tcPr()
        b = OxmlElement("w:tcBorders")
        e = OxmlElement("w:bottom")
        e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:color"), "000000")
        b.append(e)
        tcPr.append(b)
    for row in t.rows:
        row._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
    sp = doc.add_paragraph()
    sp.paragraph_format.space_after = Pt(4)


# ---------------------------------------------------------------- title block (1 column)
set_cols(sec, 1)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.space_after = Pt(14)
p.add_run("AI Agents for Optimization of Thin-Shell Composites").font.size = Pt(24)

auth = doc.add_table(rows=1, cols=2)
auth.alignment = WD_TABLE_ALIGNMENT.CENTER
no_borders(auth)
for j, (name, email) in enumerate([("Federico Benazzo", "fbenazzo@caltech.edu"),
                                   ("Tara Venkatadri", "tvenkata@caltech.edu")]):
    c = auth.cell(0, j)
    c.width = Inches(3.4)
    cp = c.paragraphs[0]
    cp.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cp.add_run(name).font.size = Pt(11)
    for line, it in (("Lynn Booth and Kent Kresa Department of Aerospace", True),
                     ("California Institute of Technology", True), ("Pasadena, CA, USA", False),
                     (email, False)):
        q = c.add_paragraph()
        q.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = q.add_run(line)
        r.italic = it
        r.font.size = Pt(10)
p = doc.add_paragraph()
p.paragraph_format.space_after = Pt(10)

# ---------------------------------------------------------------- body (2 columns)
s2 = doc.add_section(WD_SECTION.CONTINUOUS)
set_cols(s2, 2)


def abstract_like(label, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Inches(0.2)
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run(label + "—")
    r.bold, r.italic = True, True
    r.font.size = Pt(9)
    add_runs(p, text, size=9, bold=True)
    return p


ab = abstract_like("Abstract",
    "Coilable thin-shell composite booms deploy solar arrays, antennas, and solar sails from small "
    "spacecraft. The lightest boom that meets several load cases is hard to find, because the material, "
    "layup, and cross-section are coupled design variables and every candidate requires its own nonlinear "
    "finite element (FE) model. This paper presents a team of Claude agents that screens catalogs of these "
    "variables, iterates through likely-feasible designs in order of increasing mass by running OpenSeesPy "
    "FE models through deterministic tools, and verifies selected designs in Abaqus with an independent "
    "comparison agent. On a sandboxed baseline of 27 tape-spring designs, the system found the known optimum "
    "at its first FE iteration. On a full-catalog problem with 716,400 combinations, 20 FE iterations "
    "produced a 104.9 g corrugated boom, after Abaqus rejected a lighter design whose local buckling "
    "OpenSeesPy had missed. The system is limited to its load cases and catalog entries; continuous geometry "
    "optimization is under development to address this.")
ab.paragraph_format.space_after = Pt(2)
gh = doc.add_paragraph()
gh.alignment = WD_ALIGN_PARAGRAPH.LEFT
gh.paragraph_format.space_after = Pt(6)
r = gh.add_run("GitHub repository: ")
r.bold, r.font.size = True, Pt(9)
r = gh.add_run("https://github.com/citgitfr/BenazzoVenkatadri_ThinShellSims")
r.bold, r.font.size = True, Pt(9)
abstract_like("Index Terms",
    "LLM agents, deployable structures, composite booms, thin shells, design optimization, finite element "
    "analysis")

# ---- I. Introduction
heading("Introduction")
para("Thin-shell carbon fiber reinforced polymer (CFRP) booms are flattened and coiled around a hub for "
     "launch and deploy by releasing their stored strain energy, which makes them an efficient way to deploy "
     "solar arrays, antennas, and solar sails from small spacecraft [1,2]. Tape springs, triangular "
     "rollable and collapsible (TRAC) booms, omega or lenticular booms, and corrugated booms each suit "
     "different missions [3]. A boom must be as light as possible and still meet requirements on bending "
     "stiffness, buckling, torsion, and coiling without material failure, and each requirement favors a "
     "different material, layup, and cross-section. Because these variables are coupled and every candidate "
     "needs a nonlinear thin-shell FE model, minimum-mass design for a given set of load cases has no "
     "established method.")
para("Existing approaches cover only part of this problem. Optimization studies of deployable booms vary the "
     "geometry of one cross-section family for a fixed material and layup, for example the many-objective "
     "optimization of lenticular booms by Liu et al. [4] and the neural-network surrogate of Palmeri and "
     "Laurenzi for collapsible tubular masts [5]. A large language model (LLM) alone cannot compute "
     "structural responses reliably and must call analysis tools [6]; LLM agents that write and run "
     "OpenSeesPy models have been demonstrated for frames and steel members [6,7], but not for thin-shell "
     "composites. A fixed FE script is also insufficient: a new cross-section changes the mesh and the bonded "
     "double-thickness webs, a new layup changes the section definition of every facet, and a new load case "
     "changes the boundary conditions and solution procedure, so each design requires a new FE model. The "
     "choice of the next design, the interpretation of discrepancies between estimates and FE results, and "
     "the handling of failed analyses require judgment, which the thought–action–observation loop "
     "of an agent [8,9] provides.")
para("The goal of this work is an agent system that finds the minimum-mass thin-shell composite boom that "
     "withstands specified load cases. The contributions are: (1) a three-agent architecture, separated by "
     "permissions and information, that writes, runs, and evaluates FE models only through deterministic, "
     "individually verified tools; (2) a calibrated pre-screen and grid search that reduces 716,400 catalog "
     "combinations to 20 FE analyses; and (3) an independent Abaqus verification loop, which caught a false "
     "optimum that the OpenSeesPy analysis accepted.")

# ---- II. System Design
heading("System Design")
subheading("Finite Element Codes")
para("All FE analyses within the design loop use OpenSeesPy [10], which is open source, requires no license, "
     "and provides shell elements, geometrically nonlinear solution procedures, and layered orthotropic "
     "sections, all of which are needed to model thin-shell composite booms. Abaqus [11] is used only for "
     "verification: its shell elements and buckling procedures are better established for these structures, "
     "which made it essential while the system was built and tested, but it requires a license. Abaqus jobs "
     "are run in a sandbox on a shared server: a wrapper limits each job to at most 8 CPUs and refuses to "
     "write outside the project folder.")
subheading("Agents, Tools, and Catalogs")
para("The system (Fig. 1) is built in Claude Code with Claude Opus 5.5; agents are Claude Code subagents, and "
     "tools are skills, each a Python script with written instructions. One agent was split into three so "
     "that each is separated from the others by its permissions or its information. Each component is listed "
     "below with the reason it is needed and what fails without it.")
lead("Librarian agent",
     "The only agent with web access. It compiled the three catalogs with a literature source for every "
     "entry: 36 unidirectional laminae (stiffnesses, strengths, density, ply thickness), 199 symmetric "
     "layups of 3–5 plies with angles of 0, ±30, ±45, ±60, and 90° and at least "
     "one 0° ply, and 100 cross-sections (25 each of tape spring, TRAC, omega or lenticular, and "
     "corrugated), each checked to flatten. Without it, the orchestrator would have no design options.")
lead("Catalogs",
     "Store the options over which the orchestrator iterates. Without them, every design problem would "
     "require a new, expensive, and time-consuming search of the literature.")
lead("Optimization orchestrator agent",
     "Runs the optimization. Without it, the only systematic alternative would be a blind grid search of FE "
     "models over hundreds of thousands of combinations. Its workflow is fixed by a protocol file and "
     "enforced by a study manager script that refuses out-of-order steps. Each iteration reads the "
     "requirements; chooses a material, layup, and cross-section; builds, runs, and plots the model; checks "
     "Hashin failure [12], coiling, and buckling; evaluates the objective and constraints; and chooses the "
     "next design. The study manager also schedules mesh-convergence checks and 5–10 Abaqus "
     "verifications and stops after diminishing returns or 100 iterations. The main design decision was "
     "therefore how to iterate so as to reach the optimum in few iterations. Before any FE analysis, a "
     "pre-screen evaluates closed-form estimates for every catalog combination in about 20 s: mass, "
     "Timoshenko beam stiffness, buckling estimates, torsional stiffness (Bredt, St Venant, or Vlasov "
     "theory), and the Hashin index of the laminate flattened and coiled on the hub from classical laminate "
     "theory. Combinations that fail any estimate are discarded, and the survivors are sorted by mass. The "
     "orchestrator runs the FE model of the lightest survivor, computes the ratio of the FE result to the "
     "estimate for that family of cross-sections, and uses it to recalibrate the estimates and drop every "
     "candidate that can no longer be both feasible and lighter than the best feasible design found so far.")
pipe = lead("OpenSeesPy pipeline",
     "Separate tools write the laminate, mesh, and load and boundary-condition code, assemble it into one "
     "standalone script, run it, compute ply stresses, Hashin indices, buckling loads, the objective, and "
     "the constraints, and plot the results. Without it, the orchestrator would have to estimate FE results "
     "from the classical solutions it knows from the literature, which is unreliable [6]. Deterministic tools "
     "are used instead of agents wherever possible, to reduce stochasticity and the opportunity for "
     "hallucination; each was verified against classical laminate theory, beam theory, the elastica, torsion "
     "theory, and Abaqus, and 395 regression checks are rerun after every change. The pre-screen also serves "
     "as an analytical baseline: an FE result far from its estimate flags an error in the model. The pipeline "
     "was revised several times for efficiency. Buckling originally took about 12 h per omega design. It now "
     "begins with an 80 s linear buckling analysis (LBA) of a short segment, whose mode, scaled to 0.1 times "
     "the shell thickness, seeds the imperfection; the load is then increased in steps along the nonlinear "
     "path, which stops as soon as the outcome is clear. A path that is still rising past the requirement "
     "passes, and a path that peaks or stalls below it gives the buckling load. The path runs first on a "
     "coarse mesh, which must reach 1.12 times the requirement to pass or else is rerun on the design mesh. "
     "An omega design now takes 27 min and a tape spring 68 s.")
float_top(pipe, FIG1, FIG1_W)   # Fig. 1 at the top of the page that holds this paragraph
lead("Abaqus translator",
     "A deterministic tool that converts the assembled OpenSeesPy script into an Abaqus Python script. "
     "Without it, the OpenSeesPy results could not be checked externally.")
lead("Results comparison agent",
     "Receives only the outputs of the two runs, never the code that built either model, so that it cannot "
     "be biased toward confirming the model setup. Without it, there would be no independent check that the "
     "orchestrator builds and runs the FE models correctly. In testing, it also found a bug in a comparison "
     "script.")
para("The architecture is unchanged since Lab Report 3; subsequent work consisted of test cases and "
     "improvements to the tools (faster buckling, torsion, and corrections to the pre-screen).")

# ---- III. Evaluation
heading("Evaluation")
subheading("Baseline with Sandboxed Catalogs")
para("The success criterion was that the orchestrator, given catalogs whose optimum is known, identifies that "
     "optimum and reproduces the values of a tools-only run of the same design without the agent loop. The "
     "sandbox contained three materials, three layups, and three radii of a 180° tape spring (27 "
     "designs). The expected optimum was IM7/8552 with a [0/0/0] layup and *R* = 20 mm; every other option "
     "changed one property so that the design became heavier (1000× density, a [0]_{10} layup, *R* = "
     "200 mm) or failed because of inadequate material strength or stiffness (0.001× strengths, [90/90/90], *R* = 2 mm). The objective was minimum mass of "
     "a 1 m cantilever with no failure under a 10 N axial load, a tip deflection of at most 20 mm and no "
     "failure under a 1 N tip load, and no failure when coiled on a 40 mm radius hub. The pre-screen "
     "rejected 19 of the 27 designs, and the orchestrator found the expected optimum at its first FE "
     "iteration; the remaining feasible designs were 10 to 33,000 times heavier. Its results agree with the "
     "tools-only baseline within the effect of mesh size (Table I), and Abaqus agrees within 2.6% in tip "
     "deflection. Because the criterion was met, the system was applied to problems over the full catalogs, "
     "for which the optimum is not known intuitively.")
table("I", "Baseline: Tools-Only Run, Orchestrator, and Abaqus",
      ["Quantity", "Tools only", "Orchestrator", "Abaqus"],
      [["Mass (g)", "10.42", "10.40", "–"],
       ["Tip deflection, 1 N (mm)", "8.52", "8.60", "8.82"],
       ["Hashin *F*, 1 N tip load", "4.2×10^{−4}", "3.7×10^{−4}", "–"],
       ["Hashin *F*, 10 N axial", "4.0×10^{−7}", "3.9×10^{−7}", "–"],
       ["Hashin *F*, coiled on hub", "0.183", "0.183", "–"]],
      [1.4, 0.7, 0.75, 0.55])
subheading("Full-Catalog Optimization")
para("The most complex test case required a 1 m cantilever of minimum mass, drawn from any of 36 × 199 "
     "× 100 = 716,400 catalog combinations, with a tip stiffness of at least 25 N/mm, no buckling under "
     "a 50 N lateral tip load (a 50 kN·mm root moment), a twist of at most 1° under a 100 "
     "N·mm torque, no Hashin failure, and coiling on a 100 mm radius hub. The pre-screen passed 3,322 "
     "combinations (0.46%); the torsion requirement eliminated every open cross-section, since the best tape "
     "spring and TRAC reached only 0.24% and 0.86% of the required torsional stiffness. The first FE design, "
     "an omega boom, was 41% more flexible than the Euler–Bernoulli estimate, and Abaqus agreed with "
     "OpenSeesPy: shear deformation of the thin walls caused 39% of the deflection. With a Timoshenko shear "
     "term added to the pre-screen, the estimate fell within 9% of the FE result. The optimum was found at "
     "iteration 6, and iterations 9–20, chosen by the authors, served as calibration probes of other "
     "cross-section families (Fig. 2). The 20 iterations took about two days.")
figure(os.path.join(FIGS, "iteration_history_tc3.png"), 0.78 * COL_W,
       "Fig. 2.  Mass and outcome of each FE iteration of the full-catalog test case (labels: cross-section "
       "catalog IDs; C: corrugated, M: omega). Iterations 7 and 8 passed in OpenSeesPy but failed the Abaqus "
       "buckling check.")
para("Abaqus verification changed the result. Iteration 7 (102.2 g, [45/0/0/45]) and its mirror, iteration "
     "8, passed every requirement in OpenSeesPy, whose imperfect path rose past 51.0 kN·mm. An Abaqus "
     "LBA, however, found local buckling of a flat bonded tab at 49.5 kN·mm, 1.1% below the requirement. "
     "The OpenSeesPy path missed this mode because the local buckling of the tab is stable and the "
     "path continues past it; local modes of this kind are a known difficulty in the buckling analysis of "
     "ultra-thin coilable booms [13]. Whether such local buckling is acceptable is a design decision; the "
     "authors treated it as failure, so iteration 6 (104.9 g), whose first buckling in Abaqus is 13% above "
     "the requirement, is the optimum. This design is a closed corrugated boom of T1100G carbon/epoxy with a "
     "[60/0/0/60] laminate 0.14 mm thick. Under the 25 N tip load of the stiffness requirement, the tip deflects "
     "0.90 mm (Fig. 3), a stiffness of 27.8 N/mm, 11% above the requirement, and the closed corrugated section "
     "bends as a beam without visible distortion of its cross-section. Its constraints and the Abaqus differences are listed in Table II; "
     "the mesh is converged (0.24% in stiffness, 3.2% in Hashin index). The pre-screen showed that all but 9 "
     "of the 646,963 lighter combinations fail an estimate even with the most favorable FE correction, and "
     "those 9 were run, mirror a run design, or miss the stiffness with their own correction.")
figure(os.path.join(FIGS, "deformation_it6_tip_load.png"), 0.82 * COL_W,
       "Fig. 3.  Deformed shape of the optimal design (iteration 6) under the 25 N tip load in OpenSeesPy, "
       "colored by the vertical displacement *u*_{z}, with displacements scaled by 111 and the undeformed "
       "outline in gray.")
table("II", "Final Design of the Full-Catalog Test Case (104.9 g)",
      ["Load case", "OpenSeesPy", "Limit", "Fraction", "Abaqus diff."],
      [["Tip stiffness (N/mm)", "27.8", "≥ 25", "0.90", "−0.12%"],
       ["Buckling (kN·mm)", "≥ 52.2", "≥ 50", "0.96", "+8% (LBA)"],
       ["Twist, 100 N·mm", "0.0037°", "≤ 1°", "0.004", "+0.36%"],
       ["Hashin *F*, tip load", "0.38", "< 1", "0.38", "–"],
       ["Hashin *F*, coiled", "0.45", "< 1", "0.45", "closed form"]],
      [1.15, 0.7, 0.45, 0.5, 0.7])
subheading("Failures, Added Checks, and the Human in the Loop")
para("Testing exposed several weaknesses, each of which required human input to resolve. The pre-screen "
     "originally omitted shear deformation in bending, used an incorrect shear modulus for unbalanced layups, "
     "lacked a local-buckling estimate for closed booms in bending, and ignored warping restraint of open "
     "sections; each was corrected after a test case exposed it. Abaqus originally verified only the static "
     "bending case, and verification of the final design now covers every load case. In another test case, "
     "no catalog design that coiled on the hub could reach the requested stiffness; the orchestrator can "
     "only report such a case, and the authors relaxed the requirement. The Abaqus translator cannot model "
     "pinned end supports, so buckling under pinned–pinned compression rests on OpenSeesPy alone. "
     "Humans remain necessary to interpret requirements, to decide criteria such as the acceptability of "
     "local buckling, to approve every change to a tool, and to choose how the iterations after the optimum "
     "are used.")

# ---- IV. Impact and Limitations
heading("Impact and Limitations")
para("The system is not part of the authors' research, but it is relevant to the space industry: to the "
     "authors' knowledge, it is the first system that designs deployable composite booms iteratively over "
     "such a broad space of materials, layups, and cross-sections, a search that would take months as a "
     "manual grid search of FE models. Its cost has two parts. The computational cost is dominated by FE "
     "analysis time: 68 s to 27 min per design with buckling, about two days for 20 iterations of the "
     "full-catalog problem, and Abaqus verifications on at most 8 CPUs. The LLM cost was estimated from the "
     "token usage recorded in the Claude Code session logs: the full-catalog optimization used about 0.5 "
     "million output tokens, 1.9 million cache-write tokens, and 430 million cache-read tokens, or about $110 "
     "at the API list prices of Claude Opus 5.5 ($20 per million output tokens, $5 per million cache-write "
     "tokens, and $0.20 per million cache-read tokens). Cache reads, which grow with the length of the "
     "context over a long study, account for about 80% of this cost.")
para("The main limitation is that the OpenSeesPy buckling analysis can miss stable local buckling, so a "
     "factor of safety on buckling or an Abaqus check of every final design is needed. The final designs "
     "also have small margins and rest on mean catalog properties. The system handles only the load cases "
     "and catalog entries for which it was built, and discrete catalog entries limit the refinement of the "
     "geometry. To address this, a continuous optimizer of the TRAC cross-section is under development: "
     "starting from the best catalog TRAC, it varies the web length and the radii and angles of both "
     "flanges, first by gradient-based optimization (SLSQP) of calibrated closed-form estimates and then by "
     "Bayesian optimization that learns the error of the estimates relative to FE. For a 1 m TRAC boom with "
     "a 25 N pinned–pinned buckling load and a tip stiffness of at least 1 N/mm, it reduced the mass "
     "from 15.21 g to 13.79 g (−9.3%) (Fig. 4); Abaqus agreed in bending. Asymmetric flanges lost "
     "10–24% of the stiffness, because the shear center moves off the load line, so the search was "
     "restricted to symmetric sections.")
figure(os.path.join(FIGS, "trac_shape_history.png"), COL_W,
       "Fig. 4.  Mass of each design of the TRAC study: 20 catalog designs followed by 30 designs from the "
       "continuous shape optimizer.")
para("Next steps are more complex analyses that matter for deployable structures, such as coiling on the hub "
     "and folding with contact, and other open-source FE software, such as FEniCS [14], to reduce run times "
     "and the discrepancies with Abaqus.")

# ---- V. Conclusion
heading("Conclusion")
para("Minimum-mass design of coilable thin-shell composite booms couples material, layup, and cross-section "
     "choices, leading to a complex optimization problem. A team of three agents, separated by permissions and "
     "information and acting through deterministic, verified OpenSeesPy tools, reproduced a known optimum on "
     "a sandboxed baseline and reduced a 716,400-combination problem to 20 FE iterations, producing a "
     "104.9 g corrugated boom. Independent Abaqus verification rejected a lighter design whose local "
     "buckling OpenSeesPy had missed, which shows that verification and human judgment remain essential "
     "parts of the design loop.")

# ---- AI usage disclosure and references (not counted in the 4 pages)
heading("AI Usage Disclosure", numbered=False)
para("Claude Code with Claude Opus 5.5 (Anthropic) was used to write all code and to build the agents and "
     "skills, which the authors verified manually with user-defined test cases, to run the optimizations "
     "and the Abaqus verifications, and to draft this report and its figures from an outline provided by the "
     "authors. The authors set the requirements, approved every tool change, decided the buckling criterion, "
     "checked the results against theory and Abaqus, and edited the report.")

heading("References", numbered=False)
REFS = [
    "T. W. Murphey, W. Francis, B. Davis, and J. M. Mejia-Ariza, “High strain composites,” in "
    "*Proc. 2nd AIAA Spacecraft Struct. Conf.*, Kissimmee, FL, USA, 2015, AIAA 2015-0942.",
    "J. M. Fernandez, “Advanced deployable shell-based composite booms for small satellite structural "
    "applications including solar sails,” presented at the 4th Int. Symp. Solar Sailing, Kyoto, Japan, "
    "Jan. 2017.",
    "T. W. Murphey, D. Hunt, D. Browning, and M. W. Folkers, “Performance comparison of flattenable and "
    "rollable booms,” in *AIAA SciTech 2026 Forum*, Orlando, FL, USA, 2026, AIAA 2026-0802.",
    "T.-W. Liu, J.-B. Bai, and N. Fantuzzi, “Folding behavior of the thin-walled lenticular deployable "
    "composite boom: Analytical analysis and many-objective optimization,” *Mech. Adv. Mater. Struct.*, "
    "vol. 30, no. 11, pp. 2221–2239, 2023.",
    "F. Palmeri and S. Laurenzi, “Neural network-based surrogate modeling for buckling performance "
    "optimization of lightweight-composite collapsible tubular masts,” *Biomimetics*, vol. 9, no. 8, "
    "p. 494, 2024.",
    "J. Liu, Z. Geng, R. Cao, L. Cheng, P. Bocchini, and M. Cheng, “A large language model-empowered "
    "agent for reliable and robust structural analysis,” *Struct. Infrastruct. Eng.*, pp. 1–16, 2026.",
    "Z. Zhang, K. Chen, C. B. Cevik, and C. D. Moen, “LLM agent framework for structural steel "
    "design,” in *Proc. Annu. Stability Conf.*, Structural Stability Research Council, 2026.",
    "S. Yao, J. Zhao, D. Yu, N. Du, I. Shafran, K. Narasimhan, and Y. Cao, “ReAct: Synergizing reasoning "
    "and acting in language models,” in *Proc. Int. Conf. Learn. Represent. (ICLR)*, 2023.",
    "C. Daraio, “ME/CE/AM 295 Agentic AI in Scientific Discovery,” lecture slides, California "
    "Institute of Technology, Pasadena, CA, USA, 2026.",
    "M. Zhu, F. McKenna, and M. H. Scott, “OpenSeesPy: Python library for the OpenSees finite element "
    "framework,” *SoftwareX*, vol. 7, pp. 6–11, 2018.",
    "Dassault Systèmes SIMULIA, *Abaqus*, Providence, RI, USA.",
    "Z. Hashin, “Failure criteria for unidirectional fiber composites,” *J. Appl. Mech.*, vol. 47, "
    "no. 2, pp. 329–334, 1980.",
    "C. Leclerc and S. Pellegrino, “Nonlinear elastic buckling of ultra-thin coilable booms,” "
    "*Int. J. Solids Struct.*, vol. 203, 2020, doi: 10.1016/j.ijsolstr.2020.06.042.",
    "A. Logg, K.-A. Mardal, and G. N. Wells, Eds., *Automated Solution of Differential Equations by the "
    "Finite Element Method: The FEniCS Book*, Lecture Notes in Computational Science and Engineering, "
    "vol. 84. Berlin, Germany: Springer, 2012.",
]
for i, ref in enumerate(REFS, 1):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.left_indent = Inches(0.3)
    p.paragraph_format.first_line_indent = Inches(-0.3)
    p.paragraph_format.space_after = Pt(1)
    p.paragraph_format.tab_stops.add_tab_stop(Inches(0.3))
    add_runs(p, f"[{i}]\t" + ref, size=8)

doc.save(OUT)
print("wrote", OUT)
