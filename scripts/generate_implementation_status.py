from pathlib import Path
import csv
import sys

from reportlab.lib import colors
from reportlab.lib.pagesizes import landscape, A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, Frame, PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle

ROOT = Path("/Users/user/Documents/AqionVoxUAECompliant")
sys.path.insert(0, str(ROOT))

from agent_os.data import TASKS
from agent_os.status_matrix import FOUNDER_FIELD_GROUPS, STATUS_MATRIX


DOCS_OUT = ROOT / "docs" / "AqionVox_8_Week_Implementation_Status.md"
CSV_OUT = ROOT / "docs" / "AqionVox_8_Week_Implementation_Status.csv"
PDF_OUT = ROOT / "output" / "pdf" / "AqionVox_8_Week_Implementation_Status.pdf"

NAVY = colors.HexColor("#050A18")
INDIGO = colors.HexColor("#6366F1")
PAPER = colors.HexColor("#F6F9FC")
SOFT = colors.HexColor("#EAF2FF")
LINE = colors.HexColor("#D7E1F1")
TEXT = colors.HexColor("#182235")


def task_by_id():
    return {task.id: task for task in TASKS}


def md_escape(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", "<br>")


def write_markdown():
    tasks = task_by_id()
    lines = [
        "# AqionVox 8-Week Implementation Status",
        "",
        "This checklist is founder-fillable. Enter the required fields, then submit the updated document back to Codex so the MVP can move from scaffolded setup to live implementation.",
        "",
        "Status definitions:",
        "- `Scaffold complete`: local implementation artifact exists.",
        "- `Founder input required`: Codex/agents need accounts, credentials, approvals, or business data.",
        "- `Credential blocked`: implementation can continue after keys/secrets are stored outside the repo.",
        "",
        "## Founder Field Capture",
        "",
    ]
    for group, fields in FOUNDER_FIELD_GROUPS.items():
        lines.append(f"### {group}")
        for field in fields:
            lines.append(f"- `{field}`: ______________________________")
        lines.append("")

    headers = [
        "Week",
        "Task",
        "What has been completed",
        "Files created",
        "Use case",
        "Pending from creator/founder",
        "Exact required fields from founder",
    ]
    lines.append("## Detailed Status Table")
    lines.append("")
    lines.append("| " + " | ".join(headers) + " |")
    lines.append("| " + " | ".join(["---"] * len(headers)) + " |")
    for status in STATUS_MATRIX:
        task = tasks[status.task_id]
        row = [
            f"Week {task.week}",
            f"{status.task_id}: {task.title}",
            status.completed,
            "<br>".join(f"`{path}`" for path in status.files_created),
            status.use_case,
            status.pending_creator,
            "<br>".join(f"`{field}`: ______" for field in status.founder_required_fields),
        ]
        lines.append("| " + " | ".join(md_escape(item) for item in row) + " |")
    DOCS_OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")


def write_csv():
    tasks = task_by_id()
    with CSV_OUT.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["week", "task", "status", "completed", "files_created", "use_case", "pending_creator", "founder_required_fields"])
        for status in STATUS_MATRIX:
            task = tasks[status.task_id]
            writer.writerow([
                task.week,
                f"{status.task_id}: {task.title}",
                status.status,
                status.completed,
                "; ".join(status.files_created),
                status.use_case,
                status.pending_creator,
                "; ".join(status.founder_required_fields),
            ])


def body_background(canvas, doc):
    canvas.saveState()
    width, height = landscape(A4)
    canvas.setFillColor(PAPER)
    canvas.rect(0, 0, width, height, fill=1, stroke=0)
    canvas.setFillColor(NAVY)
    canvas.rect(0, height - 12 * mm, width, 12 * mm, fill=1, stroke=0)
    canvas.setFillColor(colors.HexColor("#334155"))
    canvas.setFont("Helvetica", 8)
    canvas.drawRightString(width - 12 * mm, 8 * mm, str(doc.page))
    canvas.restoreState()


def para(text, style):
    return Paragraph(text.replace("&", "&amp;"), style)


def write_pdf():
    PDF_OUT.parent.mkdir(parents=True, exist_ok=True)
    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle(name="Small", fontName="Helvetica", fontSize=6.2, leading=8.2, textColor=TEXT))
    styles.add(ParagraphStyle(name="Tiny", fontName="Helvetica", fontSize=5.4, leading=7.2, textColor=TEXT))
    styles.add(ParagraphStyle(name="TitleAqion", fontName="Helvetica-Bold", fontSize=18, leading=22, textColor=NAVY))
    styles.add(ParagraphStyle(name="Kicker", fontName="Helvetica-Bold", fontSize=8, leading=10, textColor=INDIGO))
    width, height = landscape(A4)
    doc = BaseDocTemplate(str(PDF_OUT), pagesize=landscape(A4), leftMargin=10 * mm, rightMargin=10 * mm, topMargin=17 * mm, bottomMargin=12 * mm)
    frame = Frame(10 * mm, 12 * mm, width - 20 * mm, height - 31 * mm, id="body")
    doc.addPageTemplates([PageTemplate(id="body", frames=[frame], onPage=body_background)])

    story = [
        Paragraph("AQIONVOX MVP", styles["Kicker"]),
        Paragraph("8-Week Implementation Status and Founder Input Checklist", styles["TitleAqion"]),
        Paragraph("Use this PDF to see what Codex has scaffolded locally, what each artifact is for, and exactly which founder fields are still needed to finish the MVP quickly.", styles["Small"]),
        Spacer(1, 4 * mm),
    ]

    field_rows = [[para("<b>Group</b>", styles["Small"]), para("<b>Founder fields to enter</b>", styles["Small"])]]
    for group, fields in FOUNDER_FIELD_GROUPS.items():
        field_rows.append([para(group, styles["Small"]), para("<br/>".join(f"{field}: __________" for field in fields), styles["Tiny"])])
    field_table = Table(field_rows, colWidths=[42 * mm, 230 * mm], repeatRows=1)
    field_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.35, LINE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, SOFT]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 5),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]))
    story.append(field_table)
    story.append(PageBreak())

    tasks = task_by_id()
    headers = ["Week", "Task", "Completed", "Files", "Use case", "Pending founder/creator", "Founder fields"]
    rows = [[para(f"<b>{header}</b>", styles["Tiny"]) for header in headers]]
    for status in STATUS_MATRIX:
        task = tasks[status.task_id]
        rows.append([
            para(f"W{task.week}", styles["Tiny"]),
            para(f"{status.task_id}<br/>{task.title}", styles["Tiny"]),
            para(status.completed, styles["Tiny"]),
            para("<br/>".join(status.files_created), styles["Tiny"]),
            para(status.use_case, styles["Tiny"]),
            para(status.pending_creator, styles["Tiny"]),
            para("<br/>".join(f"{field}: ____" for field in status.founder_required_fields), styles["Tiny"]),
        ])
    table = Table(rows, colWidths=[12 * mm, 31 * mm, 48 * mm, 50 * mm, 42 * mm, 48 * mm, 41 * mm], repeatRows=1)
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.25, LINE),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, SOFT]),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    story.append(table)
    doc.build(story)


def main():
    write_markdown()
    write_csv()
    write_pdf()
    print(DOCS_OUT)
    print(CSV_OUT)
    print(PDF_OUT)


if __name__ == "__main__":
    main()
