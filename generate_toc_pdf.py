"""Generate scannable QR codes and a print-ready Table of Contents PDF for CS3414."""

from pathlib import Path
import qrcode
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
)

BASE_DIR = Path(__file__).resolve().parent
QR_DIR = BASE_DIR / "qr_codes"
PDF_PATH = BASE_DIR / "CS3414-Table-of-Contents-with-QR.pdf"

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
        Paragraph("Experiment Title &amp; GitHub Link", header_style),
        Paragraph("QR Code", header_style),
        Paragraph("Marks", header_style),
        Paragraph("Sign", header_style),
    ]]

    for exp_no, date, title, rel_path in rows_data:
        url = f"{REPO_BASE}/{rel_path}"
        qr_path = QR_DIR / f"ex{exp_no:02d}.png"
        generate_qr(url, qr_path)

        display_url = (
            f"https://github.com/gauthamcse08/cs3414-webapp-lab/<br/>"
            f"blob/main/{rel_path}"
        )
        cell_html = (
            f"<b>{title}</b><br/><br/>"
            f"<font size='7.8' color='#1e3a8a'><link href='{url}'>{display_url}</link></font>"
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
    row_heights = [13 * mm] + [28 * mm] * (len(data) - 1)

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
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f8fafc")),
    ]))
    return table


def build_pdf():
    QR_DIR.mkdir(exist_ok=True)
    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(
        str(PDF_PATH),
        pagesize=A4,
        leftMargin=17 * mm,
        rightMargin=17 * mm,
        topMargin=14 * mm,
        bottomMargin=14 * mm,
        title="CS3414 - Table of Contents with QR Codes",
    )

    college_style = ParagraphStyle(
        "College",
        parent=styles["Normal"],
        fontName="Times-Bold",
        fontSize=15,
        textColor=colors.HexColor("#1e3a8a"),
        alignment=1,
        leading=19,
    )
    sub_college_style = ParagraphStyle(
        "SubCollege",
        parent=styles["Normal"],
        fontName="Times-Roman",
        fontSize=9.5,
        textColor=colors.HexColor("#0f766e"),
        alignment=1,
        leading=13,
    )
    heading_style = ParagraphStyle(
        "Heading",
        parent=styles["Normal"],
        fontName="Times-Roman",
        fontSize=14,
        alignment=1,
        leading=18,
    )
    course_style = ParagraphStyle(
        "Course",
        parent=styles["Normal"],
        fontName="Times-Bold",
        fontSize=13,
        alignment=1,
        leading=17,
    )
    decl_style = ParagraphStyle(
        "Decl",
        parent=styles["Normal"],
        fontName="Times-Roman",
        fontSize=10.5,
        leading=16,
    )

    story = [
        Paragraph("SAVEETHA ENGINEERING COLLEGE (AUTONOMOUS)", college_style),
        Paragraph("Affiliated to Anna University | Approved by AICTE", sub_college_style),
        Spacer(1, 5 * mm),
        Paragraph("Table of Contents", heading_style),
        Paragraph("CS3414 - Fundamentals of Web Application Development", course_style),
        Spacer(1, 5 * mm),
        build_table(EXPERIMENTS[:7], styles, include_blank_row=False),
        PageBreak(),
        Paragraph("Table of Contents (Continued)", heading_style),
        Spacer(1, 4 * mm),
        build_table(EXPERIMENTS[7:], styles, include_blank_row=True),
        Spacer(1, 14 * mm),
        Paragraph(
            "I confirm that the experiments and GitHub links provided are entirely my own work.",
            decl_style,
        ),
        Spacer(1, 10 * mm),
    ]

    sign_table = Table(
        [
            [
                Paragraph("Name: __________________________________", decl_style),
                Paragraph("Register Number: _______________________", decl_style),
            ],
            [
                Paragraph("Date: __________________________________", decl_style),
                Paragraph("Learner Signature: ______________________", decl_style),
            ],
        ],
        colWidths=[92 * mm, 83 * mm],
        rowHeights=[12 * mm, 12 * mm],
    )
    sign_table.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
    ]))
    story.append(sign_table)

    doc.build(story)
    print(f"Generated {len(EXPERIMENTS)} QR codes in {QR_DIR}")
    print(f"Generated PDF: {PDF_PATH}")


if __name__ == "__main__":
    build_pdf()
