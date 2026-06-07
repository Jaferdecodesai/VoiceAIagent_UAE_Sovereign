from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path
import sys
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import BaseDocTemplate, Frame, NextPageTemplate, PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from agent_os.accounts import VENDOR_ACCOUNTS, VendorAccountChecklist


REPORT_MD = ROOT / "vendor_onboarding" / "AqionVox_Vendor_Onboarding_Matrix.md"
REPORT_CSV = ROOT / "vendor_onboarding" / "AqionVox_Vendor_Onboarding_Matrix.csv"
REPORT_PDF = ROOT / "output" / "pdf" / "AqionVox_Vendor_Onboarding_Matrix.pdf"

NAVY = colors.HexColor("#050A18")
INK = colors.HexColor("#102033")
MUTED = colors.HexColor("#5C677D")
CYAN = colors.HexColor("#22D3EE")
INDIGO = colors.HexColor("#4F46E5")
PANEL = colors.HexColor("#F7FAFC")
LINE = colors.HexColor("#D8E1EA")
GREEN = colors.HexColor("#10B981")
AMBER = colors.HexColor("#F59E0B")


@dataclass(frozen=True)
class VendorRow:
    vendor: str
    done: str
    founder_actions: str
    required_fields: str


NAVIGATION: dict[str, str] = {
    "OpenAI Platform": (
        "Visit https://platform.openai.com/ -> Settings -> Projects -> select project -> API keys. "
        "Output needed: project-scoped key status and model access. Key already created locally as aqionvox-mvp-agent-os."
    ),
    "AWS": (
        "Visit https://console.aws.amazon.com/ -> Billing first -> IAM Identity Center/IAM -> S3 -> create bucket in me-central-1 where available -> KMS -> CloudTrail. "
        "Output needed: account ID, bucket, KMS key ARN, runtime role ARN, access key status."
    ),
    "Vercel": (
        "Visit https://vercel.com/signup -> Dashboard -> Add New Project -> Settings -> Environment Variables -> Account Settings -> Tokens. "
        "Output needed: project ID, team ID, app URL, automation token status."
    ),
    "Retell AI": (
        "Visit https://www.retellai.com/ -> Dashboard -> API Keys -> Agents -> Phone/SIP or Telephony -> Webhooks. "
        "Output needed: API key status, webhook secret, SIP endpoint, production agent ID."
    ),
    "Vapi": (
        "Visit https://vapi.ai/ -> Dashboard -> API Keys -> Assistants -> Server URL/Webhook settings. "
        "Output needed: API key status, test assistant ID, webhook secret."
    ),
    "Deepgram": (
        "Visit https://console.deepgram.com/ -> Projects -> API Keys -> Usage/Billing. "
        "Output needed: API key status, project ID/name, billing/trial status."
    ),
    "Jais/Core42": (
        "Visit https://www.core42.ai/ -> Contact/Sales or platform access channel -> request Jais API access. "
        "Output needed: base URL, API key status, auth header format, commercial/KYC status."
    ),
    "ElevenLabs": (
        "Visit https://elevenlabs.io/ -> Profile/Workspace -> API Keys -> Voices/Voice Library -> Billing. "
        "Output needed: API key status, selected voice IDs, billing status, tone approval."
    ),
    "Supabase": (
        "Visit https://supabase.com/dashboard -> New Project -> Project Settings -> API -> SQL Editor -> Authentication/RLS. "
        "Output needed: URL, anon key status, service role key status, JWT secret status, project ref, region."
    ),
    "n8n": (
        "Visit https://n8n.io/ or self-hosted URL -> Settings -> API -> Credentials -> Workflows -> Webhooks. "
        "Output needed: base URL, API key status, webhook secret, workflow import status."
    ),
    "WhatsApp Provider": (
        "Visit Unifonic https://www.unifonic.com/ or 360dialog https://360dialog.com/whatsapp-api -> Business verification -> Sender/Number -> Templates -> Webhooks/API keys. "
        "Output needed: provider, API key status, sender ID, webhook secret, template approval status, opt-in policy."
    ),
    "Cal.com": (
        "Visit https://cal.com/signup -> Settings -> Developer/API Keys -> Event Types -> Webhooks -> Calendar Connections. "
        "Output needed: API key status, webhook secret, event type ID, calendar owner, timezone."
    ),
    "Vantage": (
        "Visit https://console.vantage.sh/ -> Settings -> Integrations -> API Tokens -> Budgets/Alerts. "
        "Output needed: API token status, monthly budget AED, weekly alert threshold AED, connected billing sources."
    ),
}

DONE: dict[str, str] = {
    "OpenAI Platform": (
        "Connector-created key aqionvox-mvp-agent-os exists for connected Aqionlabs org/project. "
        "Decrypted key stored only in .env.local, which is Git-ignored."
    ),
    "AWS": "Setup checklist, hardened S3 bucket policy, lifecycle policy, and required founder fields are prepared.",
    "Vercel": "Environment variable guide and credential registry are prepared; no live project metadata supplied yet.",
    "Retell AI": "Retell/Vapi config guide, webhook contract, and verifier middleware are prepared.",
    "Vapi": "R&D voice lane config guide, webhook contract, and verifier middleware are prepared.",
    "Deepgram": "Bilingual STT configuration file and QA expectations are prepared.",
    "Jais/Core42": "Vertical prompt packs and expected base URL/API key fields are prepared.",
    "ElevenLabs": "Voice plan and tone approval process are prepared.",
    "Supabase": "CRM schema migration plus security hardening/RLS migration are prepared.",
    "n8n": "Workflow specs, retry/dead-letter policy, and webhook verification contract are prepared.",
    "WhatsApp Provider": "Template pack, opt-in gating, delivery webhook sample, and CRM gating requirements are prepared.",
    "Cal.com": "Scheduling integration guide and booking workflow expectations are prepared.",
    "Vantage": "Cost baseline guide and budget field requirements are prepared.",
}


def make_row(account: VendorAccountChecklist) -> VendorRow:
    callback_text = "; ".join(account.webhook_or_callback_urls) if account.webhook_or_callback_urls else "No callback URL required at this stage"
    founder_actions = (
        f"URL/navigation: {NAVIGATION[account.vendor]} "
        f"Founder must complete: {', '.join(account.human_steps)}. "
        f"Stop at OTP, CAPTCHA, payment card, KYC, legal terms, or production access approval. "
        f"Webhook/callback: {callback_text}."
    )
    required_fields = (
        "Return these exact fields, using STATUS for secret values rather than pasting raw keys: "
        + "; ".join(account.env_vars)
        + "; ACCOUNT_STATUS; PAYMENT_STATUS; OTP_REQUIRED; KYC_REQUIRED; LEGAL_TERMS_ACCEPTED_BY_FOUNDER; "
        + "SECRET_STORAGE_LOCATION; NON_SECRET_IDS; VALIDATION_RESULT; NEXT_BLOCKER."
    )
    return VendorRow(
        vendor=account.vendor,
        done=DONE.get(account.vendor, "Vendor onboarding document prepared."),
        founder_actions=founder_actions,
        required_fields=required_fields,
    )


def styles():
    base = getSampleStyleSheet()
    return {
        "cover_kicker": ParagraphStyle("cover_kicker", parent=base["Normal"], fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=CYAN, alignment=TA_CENTER),
        "cover_title": ParagraphStyle("cover_title", parent=base["Title"], fontName="Helvetica-Bold", fontSize=26, leading=31, textColor=colors.white, alignment=TA_CENTER, spaceAfter=10),
        "cover_meta": ParagraphStyle("cover_meta", parent=base["Normal"], fontName="Helvetica", fontSize=9, leading=13, textColor=colors.HexColor("#B6C4D6"), alignment=TA_CENTER),
        "h1": ParagraphStyle("h1", parent=base["Heading1"], fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=NAVY, spaceAfter=8),
        "body": ParagraphStyle("body", parent=base["BodyText"], fontName="Helvetica", fontSize=8, leading=10.5, textColor=INK),
        "small": ParagraphStyle("small", parent=base["BodyText"], fontName="Helvetica", fontSize=6.2, leading=7.7, textColor=INK),
        "head": ParagraphStyle("head", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=7, leading=8.4, textColor=colors.white),
    }


def p(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(escape(text).replace("; ", ";<br/>").replace(" -> ", " -> "), style)


def cover_page(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    canvas.setFillColor(INDIGO)
    canvas.rect(0, 0, A4[0], 42 * mm, fill=1, stroke=0)
    canvas.setFillColor(CYAN)
    canvas.rect(0, 42 * mm, A4[0], 2 * mm, fill=1, stroke=0)
    canvas.setFont("Helvetica-Bold", 8)
    canvas.setFillColor(colors.white)
    canvas.drawString(16 * mm, A4[1] - 15 * mm, "AQIONLABS FZ-LLC")
    canvas.restoreState()


def page_bg(canvas, doc):
    canvas.saveState()
    width, height = landscape(A4)
    canvas.setFillColor(colors.white)
    canvas.rect(0, 0, width, height, fill=1, stroke=0)
    canvas.setFillColor(NAVY)
    canvas.rect(0, height - 10 * mm, width, 10 * mm, fill=1, stroke=0)
    canvas.setFillColor(CYAN)
    canvas.rect(0, height - 10.8 * mm, width, 0.8 * mm, fill=1, stroke=0)
    canvas.setFont("Helvetica-Bold", 7)
    canvas.setFillColor(colors.white)
    canvas.drawString(10 * mm, height - 6.5 * mm, "AQIONVOX VENDOR ONBOARDING MATRIX")
    canvas.drawRightString(width - 10 * mm, height - 6.5 * mm, f"Page {doc.page}")
    canvas.restoreState()


def make_matrix(rows: list[VendorRow], st):
    data = [
        [
            p("Vendor name", st["head"]),
            p("What has already been done", st["head"]),
            p("Founder action: URL and navigation", st["head"]),
            p("API keys / exact information required", st["head"]),
        ]
    ]
    for row in rows:
        data.append([p(row.vendor, st["small"]), p(row.done, st["small"]), p(row.founder_actions, st["small"]), p(row.required_fields, st["small"])])
    table = Table(data, colWidths=[32 * mm, 61 * mm, 105 * mm, 77 * mm], repeatRows=1)
    commands = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("GRID", (0, 0), (-1, -1), 0.25, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    for idx in range(1, len(data)):
        commands.append(("BACKGROUND", (0, idx), (-1, idx), colors.white if idx % 2 else PANEL))
    table.setStyle(TableStyle(commands))
    return table


def build_pdf(rows: list[VendorRow]) -> None:
    REPORT_PDF.parent.mkdir(parents=True, exist_ok=True)
    st = styles()
    doc = BaseDocTemplate(str(REPORT_PDF), pagesize=landscape(A4), rightMargin=10 * mm, leftMargin=10 * mm, topMargin=15 * mm, bottomMargin=10 * mm)
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="landscape")
    cover_frame = Frame(15 * mm, 15 * mm, A4[0] - 30 * mm, A4[1] - 30 * mm, id="cover")
    doc.addPageTemplates([
        PageTemplate(id="Cover", pagesize=A4, frames=[cover_frame], onPage=cover_page),
        PageTemplate(id="Landscape", pagesize=landscape(A4), frames=[frame], onPage=page_bg),
    ])
    story = [
        Spacer(1, 78 * mm),
        Paragraph("FOUNDER ACTION DOCUMENT", st["cover_kicker"]),
        Paragraph("AqionVox Vendor Onboarding Matrix", st["cover_title"]),
        Paragraph("Vendor status, account navigation, API key fields, and MVP deployment inputs", st["cover_meta"]),
        Spacer(1, 72 * mm),
        Paragraph(f"Prepared {date.today().isoformat()} | Do not paste raw secret values into shared docs", st["cover_meta"]),
        NextPageTemplate("Landscape"),
        PageBreak(),
        Paragraph("Vendor Onboarding Matrix", st["h1"]),
        p("Founder should complete payment, OTP, CAPTCHA, KYC, legal terms, sender approval, and production access approvals directly. For secrets, enter only status and storage location unless handing them to Codex through an approved local vault/env file.", st["body"]),
        Spacer(1, 4 * mm),
        make_matrix(rows, st),
    ]
    doc.build(story)


def build_markdown(rows: list[VendorRow]) -> None:
    REPORT_MD.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# AqionVox Vendor Onboarding Matrix",
        "",
        f"Prepared: {date.today().isoformat()}",
        "",
        "Do not paste raw secret values into this document. For API keys, provide status and storage location unless using an approved local vault/env file.",
        "",
        "| Vendor name | What has already been done | Founder action: URL and navigation | API keys / exact information required |",
        "|---|---|---|---|",
    ]
    for row in rows:
        lines.append(f"| {row.vendor} | {row.done} | {row.founder_actions} | `{row.required_fields}` |")
    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_csv(rows: list[VendorRow]) -> None:
    REPORT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with REPORT_CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["vendor_name", "what_has_already_been_done", "founder_action_url_and_navigation", "api_keys_and_exact_information_required"])
        for row in rows:
            writer.writerow([row.vendor, row.done, row.founder_actions, row.required_fields])


def main() -> None:
    rows = [make_row(account) for account in VENDOR_ACCOUNTS]
    build_markdown(rows)
    build_csv(rows)
    build_pdf(rows)
    print(REPORT_MD)
    print(REPORT_CSV)
    print(REPORT_PDF)


if __name__ == "__main__":
    main()
