"""Generate scannable QR codes and a complete 4-page CS3414 Lab Record PDF."""

from pathlib import Path
import qrcode
from pypdf import PdfReader, PdfWriter
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

BASE_DIR = Path(__file__).resolve().parent
QR_DIR = BASE_DIR / "qr_codes"
HEADER_IMG = BASE_DIR / "assets" / "saveetha_header.jpg"
TOC_PDF_PATH = BASE_DIR / "CS3414-Table-of-Contents-with-QR.pdf"
COMPLETE_PDF_PATH = BASE_DIR / "CS3414-Lab-Record-Complete.pdf"

ORIGINAL_PDF = Path(
    r"C:\Users\acer\.gemini\antigravity\brain\e4fa598d-73da-448b-b931-20c5db8c2ac4"
    r"\.user_uploaded\media_1797614536545_00278f4d.pdf"
)

REPO_BASE = "https://github.com/gauthamcse08/cs3414-webapp-lab/blob/main"

EXPERIMENTS = [
    (1, "5/10/2026", "Ex 01 - Simple Webserver", "Ex01-Simple-Webserver/README.md"),
    (2, "15/10/2026", "Ex 02 - ORM Web Application", "Ex02-ORM-Web-Application/README.md"),
    (3, "25/10/2026", "Ex 03 - CRUD Web Application Development Using Django", "Ex03-CRUD-Django/README.md"),
    (4, "5/11/2026", "Ex 04 - Slot Time Table", "Ex04-Slot-Time-Table/README.md"),
    (5, "23/11/2026", "Ex 05 - Complex Problem: Restaurant Website", "Ex05-Restaurant-Website/README.md"),
    (6, "26/11/2026", "Ex 06 - JavaScript Calculator", "Ex06-JavaScript-Calculator/README.md"),
    (7, "30/11/2026", "Ex 07 - JavaScript Drawing Application", "Ex07-JavaScript-Drawing-App/README.md"),
    (8, "3/12/2026", "Ex 08 - Responsive Web Design using Bootstrap", "Ex08-Responsive-Bootstrap-Schedule/README.md"),
    (9, "7/12/2026", "Ex 09 - Event Registration using Figma", "Ex09-Event-Registration-Figma/README.md"),
]


def generate_qr(url: str, out_path: Path) -> None:
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=2,
    )
    qr.add_data(url)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    img.save(out_path)


def build_table(rows_data, styles, include_blank_row=False):
    header_style = ParagraphStyle(
        "HeaderCell",
        parent=styles["Normal"],
        fontName="Times-Bold",
        fontSize=10,
        alignment=1,
        leading=12,
    )
    center_style = ParagraphStyle(
        "CenterCell",
        parent=styles["Normal"],
        fontName="Times-Roman",
        fontSize=9.5,
        alignment=1,
        leading=12,
    )
    title_style = ParagraphStyle(
        "TitleCell",
        parent=styles["Normal"],
        fontName="Times-Roman",
        fontSize=9.2,
        leading=11.5,
    )

    data = [[
        Paragraph("Exp.<br/>No.", header_style),
        Paragraph("Date", header_style),
        Paragraph("Experiment Title", header_style),
        Paragraph("QR Code", header_style),
        Paragraph("Marks", header_style),
        Paragraph("Sign", header_style),
    ]]

    for exp_no, date, title, rel_path in rows_data:
        url = f"{REPO_BASE}/{rel_path}"
        qr_path = QR_DIR / f"ex{exp_no:02d}.png"
        generate_qr(url, qr_path)

        display_url = (
            "https://github.com/gauthamcse08/cs3414-webapp-lab/<br/>"
            f"blob/main/{rel_path}"
        )
        cell_html = (
            f"{title}<br/><br/>"
            f"<font size='7.8' color='#000000'><link href='{url}'>{display_url}</link></font>"
        )
        data.append([
            Paragraph(str(exp_no), center_style),
            Paragraph(date, center_style),
            Paragraph(cell_html, title_style),
            Image(str(qr_path), width=23 * mm, height=23 * mm),
            "",
            "",
        ])

    if include_blank_row:
        data.append(["", "", "", "", "", ""])

    col_widths = [13 * mm, 23 * mm, 79 * mm, 28 * mm, 16 * mm, 16 * mm]
    row_heights = [13 * mm] + [27.5 * mm] * (len(data) - 1)

    table = Table(data, colWidths=col_widths, rowHeights=row_heights, repeatRows=1)
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.75, colors.black),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("ALIGN", (0, 0), (1, -1), "CENTER"),
        ("ALIGN", (3, 0), (-1, -1), "CENTER"),
        ("LEFTPADDING", (2, 1), (2, -1), 6),
        ("RIGHTPADDING", (2, 1), (2, -1), 6),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    return table


def build_toc_pdf():
    QR_DIR.mkdir(exist_ok=True)
    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(
        str(TOC_PDF_PATH),
        pagesize=A4,
        leftMargin=17 * mm,
        rightMargin=17 * mm,
        topMargin=12 * mm,
        bottomMargin=12 * mm,
        title="CS3414 - Table of Contents with QR Codes",
    )

    heading_style = ParagraphStyle(
        "Heading",
        parent=styles["Normal"],
        fontName="Times-Roman",
        fontSize=15,
        alignment=1,
        leading=19,
    )
    course_style = ParagraphStyle(
        "Course",
        parent=styles["Normal"],
        fontName="Times-Roman",
        fontSize=14,
        alignment=1,
        leading=18,
    )
    decl_style = ParagraphStyle(
        "Decl",
        parent=styles["Normal"],
        fontName="Times-Roman",
        fontSize=10.5,
        leading=16,
    )

    story = []
    if HEADER_IMG.exists():
        # Preserve original 828x133 aspect ratio
        header_w = 112 * mm
        header_h = header_w * (133 / 828)
        banner = Image(str(HEADER_IMG), width=header_w, height=header_h)
        banner.hAlign = "CENTER"
        story.append(banner)
        story.append(Spacer(1, 5 * mm))
    else:
        story.append(Paragraph("SAVEETHA ENGINEERING COLLEGE (AUTONOMOUS)", heading_style))
        story.append(Spacer(1, 3 * mm))

    story.extend([
        Paragraph("Table of Contents", heading_style),
        Paragraph("CS3414 - Fundamentals of Web Application Development", course_style),
        Spacer(1, 5 * mm),
        build_table(EXPERIMENTS[:7], styles, include_blank_row=False),
        PageBreak(),
        Spacer(1, 4 * mm),
        build_table(EXPERIMENTS[7:], styles, include_blank_row=True),
        Spacer(1, 14 * mm),
        Paragraph(
            "I confirm that the experiments and GitHub links provided are entirely my own work.",
            decl_style,
        ),
        Spacer(1, 10 * mm),
    ])

    sign_table = Table(
        [
            [
                Paragraph("Name: ____________________________", decl_style),
                Paragraph("Register Number: ____________________", decl_style),
            ],
            [
                Paragraph("Date: ____________________________", decl_style),
                Paragraph("Learner Signature: ___________________", decl_style),
            ],
        ],
        colWidths=[92 * mm, 83 * mm],
        rowHeights=[11 * mm, 11 * mm],
    )
    sign_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ]))
    story.append(sign_table)

    doc.build(story)
    print(f"Generated TOC PDF: {TOC_PDF_PATH}")


def build_complete_pdf():
    if not ORIGINAL_PDF.exists():
        print("Original PDF not found; skipping 4-page merge.")
        return

    orig = PdfReader(str(ORIGINAL_PDF))
    toc = PdfReader(str(TOC_PDF_PATH))
    writer = PdfWriter()

    # Original Pages 1 & 2 (Cover Page + Bonafide Certificate)
    writer.add_page(orig.pages[0])
    writer.add_page(orig.pages[1])

    # New Pages 3 & 4 (Table of Contents with user's GitHub links & QR codes)
    for page in toc.pages:
        writer.add_page(page)

    with open(COMPLETE_PDF_PATH, "wb") as f:
        writer.write(f)

    print(f"Generated complete 4-page PDF: {COMPLETE_PDF_PATH}")


if __name__ == "__main__":
    build_toc_pdf()
    build_complete_pdf()
