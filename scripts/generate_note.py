#!/usr/bin/env python3
"""Generate the five-page technical note with ReportLab."""
from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate, Frame, KeepTogether, PageBreak, PageTemplate,
    Paragraph, Spacer, Table, TableStyle,
)

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "note" / "ai-guided-joint-affine-resynthesis-aes29.pdf"

PAGE_W, PAGE_H = A4
NAVY = colors.HexColor("#102A43")
BLUE = colors.HexColor("#1769AA")
PALE = colors.HexColor("#EAF2F8")
INK = colors.HexColor("#17202A")
MUTED = colors.HexColor("#5D6D7E")

styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="PaperTitle", parent=styles["Title"], fontName="Helvetica-Bold",
                          fontSize=21, leading=25, textColor=NAVY, alignment=TA_LEFT,
                          spaceAfter=11))
styles.add(ParagraphStyle(name="Author", parent=styles["Normal"], fontName="Helvetica",
                          fontSize=10, leading=14, textColor=MUTED, spaceAfter=14))
styles.add(ParagraphStyle(name="H1x", parent=styles["Heading1"], fontName="Helvetica-Bold",
                          fontSize=15, leading=18, textColor=NAVY, spaceBefore=4, spaceAfter=8))
styles.add(ParagraphStyle(name="H2x", parent=styles["Heading2"], fontName="Helvetica-Bold",
                          fontSize=11.5, leading=14, textColor=BLUE, spaceBefore=8, spaceAfter=5))
styles.add(ParagraphStyle(name="Bodyx", parent=styles["BodyText"], fontName="Helvetica",
                          fontSize=9.5, leading=13.4, textColor=INK, spaceAfter=7.5))
styles.add(ParagraphStyle(name="Smallx", parent=styles["BodyText"], fontName="Helvetica",
                          fontSize=8.2, leading=11, textColor=MUTED, spaceAfter=5))
styles.add(ParagraphStyle(name="Codex", parent=styles["Code"], fontName="Courier",
                          fontSize=7.6, leading=10.2, leftIndent=7, rightIndent=7,
                          borderColor=colors.HexColor("#D5DBDB"), borderWidth=.5,
                          borderPadding=7, backColor=colors.HexColor("#F8F9F9"),
                          spaceBefore=5, spaceAfter=7))


def P(text: str, style: str = "Bodyx") -> Paragraph:
    return Paragraph(text, styles[style])


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#D5DBDB"))
    canvas.line(20*mm, 15*mm, PAGE_W-20*mm, 15*mm)
    canvas.setFont("Helvetica", 7.5)
    canvas.setFillColor(MUTED)
    canvas.drawString(20*mm, 10.5*mm, "AI-Guided Joint Affine Resynthesis of a 29-AND AES S-box")
    canvas.drawRightString(PAGE_W-20*mm, 10.5*mm, f"{doc.page}")
    canvas.restoreState()


doc = BaseDocTemplate(str(OUT), pagesize=A4, leftMargin=20*mm, rightMargin=20*mm,
                      topMargin=18*mm, bottomMargin=20*mm,
                      title="AI-Guided Joint Affine Resynthesis of a 29-AND AES S-box",
                      author="Nicolas Masselot")
frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="main")
doc.addPageTemplates(PageTemplate(id="paper", frames=[frame], onPage=footer))
story = []

# Page 1: headline and problem.
story += [
    P("AI-Guided Joint Affine Resynthesis of a 29-AND AES S-box", "PaperTitle"),
    P("Nicolas Masselot &nbsp;&nbsp;|&nbsp;&nbsp; 31 July 2026 &nbsp;&nbsp;|&nbsp;&nbsp; Version 1.0", "Author"),
    Table([[P("RESULT", "Smallx"), P("29 AND &nbsp;·&nbsp; 161 XOR &nbsp;·&nbsp; 4 NOT &nbsp;·&nbsp; depth 31", "H2x")]],
          colWidths=[27*mm, 140*mm], style=TableStyle([
              ("BACKGROUND",(0,0),(-1,-1),PALE),("BOX",(0,0),(-1,-1),.6,BLUE),
              ("VALIGN",(0,0),(-1,-1),"MIDDLE"),("LEFTPADDING",(0,0),(-1,-1),8),
              ("RIGHTPADDING",(0,0),(-1,-1),8),("TOPPADDING",(0,0),(-1,-1),8),
              ("BOTTOMPADDING",(0,0),(-1,-1),8)])),
    Spacer(1, 7), P("Abstract", "H1x"),
    P("We give a straight-line implementation of the forward AES S-box with <b>29 AND, 161 XOR, and 4 NOT gates</b>, ordinary depth 31, and AND-depth 6. The released 29-AND construction uses 195 XOR, 4 NOT, ordinary depth 35, and AND-depth 6. Our implementation preserves its exact normalized nonlinear graph and jointly resynthesizes the final eight affine outputs. Seeded common-subexpression extraction followed by depth-aware balancing removes 34 XOR gates and four ordinary depth levels. Exhaustive evaluation covers all 256 inputs; an independent algebraic AES definition and formal XAG normalization provide separate checks."),
    P("1. Problem and previous construction", "H1x"),
    P("NIST measures multiplicative complexity in one-bit circuits over AND, XOR, and NOT. Over GF(2), AND is nonlinear while XOR and NOT are affine. The public construction of 12 July 2026 proves an upper bound of 29 AND gates for the forward AES S-box and releases a 228-instruction implementation: 29 AND, 195 XOR, and 4 NOT. Its ordinary depth is 35 and AND-depth is 6 [1]."),
    P("The normalized certificate represents each affine value by a mask over the constant, eight inputs, and preceding AND results. It fixes 29 ordered factor pairs and eight output masks. Consequently, affine resynthesis can be checked independently of the S-box truth table: realizing the same masks preserves the complete nonlinear graph and schedule."),
    P("Contribution", "H2x"),
    P("This work freezes all computation through the 29th AND and searches the eight final affine outputs <i>jointly</i>. The resulting circuit strictly dominates the released implementation in both affine size and ordinary depth, with identical nonlinear size and depth."),
    PageBreak(),
]

# Page 2: method.
story += [P("2. Joint-output affine resynthesis", "H1x"),
    P("Let B=(1,U0,...,U7,A1,...,A29) be the normalized affine basis. Each published output mask defines an expression as a parity of selected elements of B. Constants are separated and restored as unary NOT gates after homogeneous synthesis."),
    P("2.1 Shared-pair extraction", "H2x"),
    P("At every step the search counts each unordered pair of signals that occurs together in at least two current output expressions. Materializing a pair once costs one XOR and replacing both terms in k expressions saves k XOR occurrences. A pair with k>=2 therefore gives an immediate net saving. When several choices have the same frequency, seeded randomized tie-breaking explores different extraction orders."),
    P("<b>Algorithm 1 - Joint output CSE</b><br/>1. Decode the eight homogeneous output masks as term sets.<br/>2. Count all unordered pairs co-occurring in each set.<br/>3. Select a pair with maximal reusable frequency (seeded tie-break).<br/>4. Emit one XOR for the pair and substitute its new signal in every containing set.<br/>5. Repeat while some pair occurs in at least two sets.<br/>6. Emit the residual expressions as depth-balanced XOR trees.", "Codex"),
    P("2.2 Depth-aware balancing", "H2x"),
    P("A minimum-size XOR expression may still form a long chain. After CSE terminates, each residual parity is emitted as a binary tree. Leaves carry the depths of the existing signals. The emitter repeatedly combines terms to minimize the maximum arrival depth, preserving the XOR count while shortening critical paths. Four output masks contain the affine constant and receive one final NOT gate each."),
    P("2.3 Search protocol", "H2x"),
    P("The population consists of seeded extraction orders. Candidates are generated, emitted as legal straight-line programs, rejected automatically on dependency or normalization failure, and scored by (AND, XOR, NOT, ordinary depth, AND-depth). The winning proposal used seed <b>29000570</b>. A single-proposal replay deterministically regenerates the canonical bytes."),
    P("Why this operator exposed the gain", "H2x"),
    P("The released affine optimizer performs local replacements in the complete circuit. That is effective for individual wires but does not explicitly optimize all output masks as a multi-output linear system. Joint synthesis exposes subexpressions whose only value is reuse across different outputs; balancing then recovers depth without undoing the size gain."),
    PageBreak()]

# Page 3: result.
data = [[P("Metric","Smallx"),P("Public 29-AND","Smallx"),P("This work","Smallx"),P("Change","Smallx")],
        ["AND","29","29","0"],["XOR","195","161","-34"],["NOT","4","4","0"],
        ["Total gates","228","194","-34"],["Ordinary depth","35","31","-4"],["AND-depth","6","6","0"]]
table = Table(data, colWidths=[50*mm,40*mm,38*mm,30*mm], repeatRows=1)
table.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,0),NAVY),("TEXTCOLOR",(0,0),(-1,0),colors.white),
                           ("FONTNAME",(0,0),(-1,0),"Helvetica-Bold"),("FONTNAME",(0,1),(0,-1),"Helvetica-Bold"),
                           ("GRID",(0,0),(-1,-1),.45,colors.HexColor("#CCD1D1")),
                           ("ROWBACKGROUNDS",(0,1),(-1,-1),[colors.white,colors.HexColor("#F7F9F9")]),
                           ("ALIGN",(1,1),(-1,-1),"CENTER"),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
                           ("TOPPADDING",(0,0),(-1,-1),7),("BOTTOMPADDING",(0,0),(-1,-1),7)]))
story += [P("3. New circuit and metrics", "H1x"), table, Spacer(1,10),
    P("The circuit contains 194 total instructions: 29 AND, 161 XOR, and 4 NOT. Relative to the released implementation it saves 34 XOR gates and four ordinary depth levels. It therefore strictly dominates the prior concrete 29-AND implementation in the stated one-bit gate model."),
    P("Canonical artifact", "H2x"),
    P("<font name='Courier'>circuits/aes-sbox-fwd-g194-a29-x161-n4-d31-ad6.slp</font>"),
    P("SHA-256", "H2x"),
    P("<font name='Courier' size='7.5'>229181ee31a6d16b660d18ebbaf700837d6932153cdd52e99abe7c753a87e3c4</font>", "Bodyx"),
    P("Structural identity", "H2x"),
    P("Normalization of the candidate yields the same 29 ordered pairs of affine AND factors and the same eight affine output masks as the published <font name='Courier'>AES29-XAG</font> certificate. Thus the result is not a counting-convention change, basis relabeling, or probabilistic functional match. It is a smaller realization of the same documented graph."),
    P("Scope of the claim", "H2x"),
    P("This note claims an improved upper-bound construction. It does not claim that 29 AND, 161 XOR, or depth 31 is optimal. It makes no new cryptanalytic or security claim about AES."),
    P("Workflow metadata", "H2x"),
    P("The verified candidate appeared 672 seconds after the campaign began. No paid compute service or external collaborator was used; paid compute spend was EUR 0. This timing is reported as reproducible research-workflow metadata, not as part of the circuit theorem."),
    PageBreak()]

# Page 4: verification.
story += [P("4. Reproduction and verification", "H1x"),
    P("The release is designed around one independent command:"),
    P("python3 verify_all.py", "Codex"),
    P("The verifier uses only the Python standard library and performs the following checks."),
    P("1. <b>Container and dependency check.</b> Every instruction has legal arity, every operand is defined earlier, wires are not redefined, and all outputs exist.<br/>2. <b>Metric check.</b> Counts are exactly 29 AND, 161 XOR, and 4 NOT; ordinary depth is 31 and AND-depth is 6.<br/>3. <b>Complete functional check.</b> Every one of the 256 possible input bytes is evaluated and compared with AES inversion in GF(2^8), followed by the FIPS affine map.<br/>4. <b>Normalized graph check.</b> Affine operations are absorbed into masks and all 29 AND-factor pairs and eight output masks are compared with the published certificate.<br/>5. <b>Artifact check.</b> The canonical circuit must match its fixed SHA-256 digest."),
    P("Seeded reconstruction", "H2x"),
    P("python3 scripts/fetch_upstream.py<br/>python3 scripts/output_cse_search.py --trials 1 --seed 29000570 --balanced --out circuits/reproduced.slp<br/>python3 verify_all.py circuits/reproduced.slp", "Codex"),
    P("The fetch step checks out upstream commit <font name='Courier'>8f722b52bc5b0f30f51211457f2b0d03af1b35b8</font> and verifies the source circuit and XAG digests. The winning proposal reproduces the canonical candidate byte for byte."),
    P("Independent replication request", "H2x"),
    P("Replicators need not inspect the search history. Running <font name='Courier'>python3 verify_all.py</font> establishes the stated function, metrics, graph identity, and artifact digest. Reports should include the command output, Python version, platform, and release identifier."),
    PageBreak()]

# Page 5: limitations, contributions, refs.
story += [P("5. Prior-art limitations", "H1x"),
    P("A targeted screen was performed only after the candidate became an apparent improvement. It covered the NIST collection, the public 29-AND source and all visible GitHub state, exact and descriptive web searches, GitHub code search, and older AES multiplicative-complexity references. No 29-AND circuit matching or dominating 161 XOR and depth 31 was located."),
    P("This supports the statement that the implementation was previously unpublished in publicly accessible and indexed sources on 31 July 2026. It cannot prove absence from private, unindexed, or inaccessible artifacts. Archival publication should repeat the search in scholarly databases and invite specialist corrections."),
    P("6. AI and human contributions", "H1x"),
    P("Nicolas Masselot specified the objective, frontier criteria, budget, anti-failure rules, and publication decision. OpenAI Codex using GPT-5.6 built and ran the search and verification workflow. AI agents proposed and executed the successful joint-output CSE and balancing operator. Correctness and metrics are determined by deterministic programs rather than model judgment. No external expert participated before discovery."),
    P("7. Conclusion", "H1x"),
    P("Joint synthesis of the eight final affine masks reduces the concrete 29-AND AES forward S-box from 195 to 161 XOR gates while also reducing ordinary depth from 35 to 31. The result is explicit, seeded, exhaustively verified, normalized against the published nonlinear certificate, and released for one-command replication."),
    P("References", "H1x"),
    P("[1] GPT-5.6 Pro and umizame, “A 29-AND Circuit for the AES S-box,” 12 July 2026. https://umizame.github.io/S-box_29-AND/", "Smallx"),
    P("[2] NIST, “Circuit Complexity: List of Circuits.” https://csrc.nist.gov/Projects/circuit-complexity/list-of-circuits", "Smallx"),
    P("[3] NIST, FIPS 197-upd1, “Advanced Encryption Standard (AES),” May 2023.", "Smallx"),
    P("[4] J. Boyar, P. Matthews, and R. Peralta, “Logic minimization techniques with applications to cryptology,” Journal of Cryptology 26(2), 2013.", "Smallx"),
    Spacer(1,8),
    Table([[P("Release", "Smallx"), P("github.com/NicolasMasselot/ai-guided-aes29-affine-resynthesis", "Smallx")],
           [P("License", "Smallx"), P("MIT", "Smallx")]], colWidths=[28*mm,135*mm],
          style=TableStyle([("BACKGROUND",(0,0),(0,-1),PALE),("BOX",(0,0),(-1,-1),.5,colors.HexColor("#CCD1D1")),
                           ("INNERGRID",(0,0),(-1,-1),.35,colors.HexColor("#E5E7E9")),
                           ("VALIGN",(0,0),(-1,-1),"TOP"),("TOPPADDING",(0,0),(-1,-1),6),
                           ("BOTTOMPADDING",(0,0),(-1,-1),6)])),
]

OUT.parent.mkdir(parents=True, exist_ok=True)
doc.build(story)
print(OUT)

