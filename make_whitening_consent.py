# -*- coding: utf-8 -*-
"""Teeth whitening consent form, matching the approved tooth gem consent form."""
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, HRFlowable, Table, TableStyle
from reportlab.lib import colors

OUT = "LuxSmile_Whitening_Consent_Form_DRAFT.pdf"

GOLD = colors.HexColor("#ccb180")
CREAM = colors.HexColor("#f5f0e8")
DARK = colors.HexColor("#1f1d1a")
RULE = colors.HexColor("#80756d")

base = getSampleStyleSheet()["Normal"]
body = ParagraphStyle("Body", parent=base, fontName="Helvetica", fontSize=9.2, leading=11.4,
                      spaceAfter=3, textColor=DARK)
center = ParagraphStyle("Center", parent=body, alignment=TA_CENTER, spaceAfter=2)
brand = ParagraphStyle("Brand", parent=center, leading=24)
h2 = ParagraphStyle("H2", parent=body, fontName="Helvetica-Bold", fontSize=11, leading=13,
                    spaceBefore=3, spaceAfter=2.5)
bullet = ParagraphStyle("Bullet", parent=body, leftIndent=19, firstLineIndent=-10.5, spaceAfter=1.2)
small = ParagraphStyle("Small", parent=body, fontSize=8.2, leading=11,
                       textColor=colors.HexColor("#4e453e"))

BASE_TABLE = [
    ("FONT", (0, 0), (-1, -1), "Helvetica", 9),
    ("TEXTCOLOR", (0, 0), (-1, -1), DARK),
    ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ("RIGHTPADDING", (0, 0), (-1, -1), 8),
]


def b(text):
    return Paragraph("&#8226;&nbsp;&nbsp;" + text, bullet)


c = [
    Paragraph('<font size="20"><b>LuxSmile</b></font>', brand),
    Spacer(1, 3),
    Paragraph('<font size="9">Leili H. Zarrabi, RDH &#8212; Registered Dental Hygienist</font>', center),
    Paragraph('<font size="8">Toronto, Ontario &#8226; 416-994-9669 &#8226; '
              'luxsmiledentalltd@gmail.com &#8226; www.luxsmile.ca</font>', center),
    Spacer(1, 6),
    HRFlowable(width="100%", thickness=1.2, color=GOLD),
    Spacer(1, 9),
    Paragraph('<font size="14"><b>Teeth Whitening &#8212; Informed Consent</b></font>', center),
    Spacer(1, 6),
]

info = Table([["Patient name", "", "Date of birth", ""], ["Fee agreed", "$", "Date", ""],
              ["Base shade", "", "Resulting shade", ""],
              ["Last cleaning", "", "Whitened before?", "Yes  /  No"],
              ["Sensitive teeth?", "None / Mild / Mod. / Severe", "Allergies", ""]],
             colWidths=[1.15 * inch, 2.9 * inch, 1.05 * inch, 1.9 * inch], rowHeights=19)
info.setStyle(TableStyle(BASE_TABLE + [
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("LINEBELOW", (1, 0), (1, -1), 0.6, RULE),
    ("LINEBELOW", (3, 0), (3, -1), 0.6, RULE),
]))
# empty tick boxes, drawn as bordered cells so they print as outlines
strength = Table([["Strength", "", "Standard (18%)", "", "Enhanced (25%)", "", "Maximum (35%)",
                   "hydrogen peroxide"]],
                 colWidths=[w * inch for w in (1.15, 0.13, 1.15, 0.13, 1.15, 0.13, 1.15, 2.01)],
                 rowHeights=[9])
strength.setStyle(TableStyle(BASE_TABLE + [
    ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
    ("TOPPADDING", (0, 0), (-1, -1), 0),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
    ("LEFTPADDING", (2, 0), (-1, 0), 5),
] + [("BOX", (col, 0), (col, 0), 0.8, DARK) for col in (1, 3, 5)]))
c += [info, Spacer(1, 10), strength, Spacer(1, 6)]

c += [Paragraph("The procedure", h2),
      Paragraph("Teeth whitening lightens the natural colour of tooth enamel. My gums and soft tissues are "
                "protected, a whitening gel containing hydrogen peroxide is applied to the teeth, and a "
                "whitening light is used while I wear protective glasses. There are usually 3 to 4 sessions "
                "of about 12 minutes each. This is a cosmetic service. I may also choose not to whiten, or "
                "ask about other options.", body)]

c.append(Paragraph("What I understand", h2))
for line in [
    "Results vary from person to person. No particular shade or length of result is guaranteed.",
    "Temporary tooth sensitivity is common during or after whitening.",
    "If gel touches the gums or lips, they may be temporarily irritated or look white. This usually settles "
    "on its own.",
    "Allergic or sensitivity reactions to the gel or other materials are possible, though uncommon.",
    "Crowns, veneers, fillings and bonding do not whiten and may no longer match. Replacing them is a "
    "separate service with its own cost.",
    "Colour may look uneven at first, and existing white spots may stand out more for a short time. Some "
    "stains respond only a little, or not at all.",
    "Colour gradually returns over time, sooner with coffee, tea, red wine or tobacco. Touch-up sessions "
    "are a separate service.",
    "Whitening may not be recommended, or may need to wait, if I am pregnant or breastfeeding, or have "
    "untreated cavities, gum disease, significant sensitivity or gum recession.",
    "For the best result, a professional cleaning is recommended before whitening, and for most clients it "
    "can be done in the same visit. If I have gum disease, treatment and healing come first, and my "
    "hygienist will advise how long to wait.",
    "If I plan to have fillings, bonding or a tooth gem, it is best to wait about two weeks after whitening.",
]:
    c.append(b(line))

c.append(Paragraph("My declarations", h2))
for line in [
    "I have disclosed my medical history, medications and any allergies.",
    "I am not pregnant or breastfeeding.",
    "I have told my hygienist about any tooth sensitivity, crowns, veneers or fillings I know of.",
    "I have received aftercare guidance, including foods and drinks to limit in the first days.",
    "I have had the opportunity to ask questions and my questions have been answered.",
    "I understand that I may decline, or ask to stop the treatment, at any time.",
]:
    c.append(b(line))

consent = Table([[Paragraph("I consent to teeth whitening as described above.", body)]],
                colWidths=[7.0 * inch])
consent.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), CREAM),
    ("BOX", (0, 0), (-1, -1), 0.8, GOLD),
    ("LEFTPADDING", (0, 0), (-1, -1), 12),
    ("TOPPADDING", (0, 0), (-1, -1), 8),
    ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
]))
c += [Spacer(1, 4), consent, Spacer(1, 3)]

sig = Table([
    ["Patient signature", "", "Date", ""],
    ["", "", "", ""],
    ["Parent / guardian (if under 16)", "", "Date", ""],
    ["", "", "", ""],
    ["Clinician", "Leili H. Zarrabi, RDH", "Date", ""],
], colWidths=[1.9 * inch, 2.9 * inch, 0.5 * inch, 1.7 * inch], rowHeights=[22, 3, 22, 3, 22])
sig.setStyle(TableStyle(BASE_TABLE + [("VALIGN", (0, 0), (-1, -1), "BOTTOM")] + [
    ("LINEBELOW", (col, row), (col, row), 0.6, RULE) for col in (1, 3) for row in (0, 2, 4)
]))
c += [sig, Spacer(1, 5), Paragraph("A signed copy of this form is retained in the patient record.", small)]

SimpleDocTemplate(OUT, pagesize=letter, topMargin=0.4 * inch, bottomMargin=0.3 * inch,
                  leftMargin=0.7 * inch, rightMargin=0.7 * inch,
                  title="Teeth Whitening Informed Consent", author="LuxSmile").build(c)
print("built")
