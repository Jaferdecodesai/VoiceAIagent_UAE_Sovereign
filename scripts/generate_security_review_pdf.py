from __future__ import annotations

import csv
from dataclasses import dataclass
from datetime import date
from pathlib import Path
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    KeepTogether,
    ListFlowable,
    ListItem,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path(__file__).resolve().parents[1]
REPORT_MD = ROOT / "security" / "reports" / "AqionVox_MVP_Security_Review.md"
REPORT_CSV = ROOT / "security" / "reports" / "AqionVox_MVP_Security_Findings.csv"
REPORT_PDF = ROOT / "output" / "pdf" / "AqionVox_MVP_Security_Vulnerability_Report.pdf"

NAVY = colors.HexColor("#050A18")
INK = colors.HexColor("#102033")
MUTED = colors.HexColor("#5C677D")
CYAN = colors.HexColor("#22D3EE")
INDIGO = colors.HexColor("#4F46E5")
GREEN = colors.HexColor("#10B981")
AMBER = colors.HexColor("#F59E0B")
RED = colors.HexColor("#EF4444")
PANEL = colors.HexColor("#F7FAFC")
LINE = colors.HexColor("#D8E1EA")


@dataclass(frozen=True)
class Finding:
    id: str
    integration: str
    severity: str
    status: str
    evidence: str
    vulnerability: str
    impact: str
    mitigation: str
    founder_fields: str


FINDINGS = [
    Finding(
        "AQV-SEC-001",
        "Supabase CRM",
        "High",
        "Blocking before production",
        "supabase/migrations/001_crm_timeline.sql:108",
        "RLS is enabled, but no tenant-scoped policies are defined yet. The service role key is required for ingestion, which is correct server-side, but dangerous if copied into browser code.",
        "A client mistake could either block all legitimate CRM access or expose tenant data if future policies are added loosely. Service-role leakage would bypass RLS entirely.",
        "Add explicit tenant_id policies for authenticated admin users, keep service role only in server/Vercel env, create read-only views for dashboards, and add a migration test proving cross-tenant denial.",
        "SUPABASE_URL; SUPABASE_ANON_KEY; SUPABASE_SERVICE_ROLE_KEY stored outside repo; TENANT_ID; SUPABASE_PROJECT_REGION",
    ),
    Finding(
        "AQV-SEC-002",
        "AWS UAE S3 Recordings",
        "High",
        "Blocking before production",
        "infrastructure/aws/recordings-bucket-policy.json:25",
        "The bucket policy allows GetObject, PutObject, and DeleteObject for the recorder role across all objects, but does not enforce server-side encryption, KMS key usage, object prefix isolation, versioning, or object-lock posture.",
        "A compromised recorder role could delete evidence or access recordings outside its tenant/pilot scope. Unencrypted or incorrectly encrypted uploads could violate enterprise requirements.",
        "Split write/read/delete roles, remove DeleteObject from runtime role, require aws:kms or AES256 on PutObject, restrict prefixes by tenant, enable versioning, access logs, lifecycle, and signed URL expiry under 15 minutes.",
        "AWS_ACCOUNT_ID; AWS_REGION=me-central-1; AWS_RECORDINGS_BUCKET; AWS_RECORDINGS_ROLE_ARN; AWS_KMS_KEY_ARN; RETENTION_DAYS",
    ),
    Finding(
        "AQV-SEC-003",
        "Retell / Vapi Webhooks",
        "High",
        "Blocking before live calls",
        "api/webhooks/webhook-contracts.md:27",
        "Webhook contracts require signature or shared-secret verification, but no executable verifier exists in the repo yet for Retell/Vapi callbacks.",
        "Forged call-complete, transcript, recording, escalation, or booking-intent events could poison CRM records, trigger WhatsApp messages, or create false analytics.",
        "Implement per-provider signature verification, timestamp replay window, idempotency key enforcement, payload size limits, structured schema validation, and 2xx-only-after-persist behavior.",
        "APP_BASE_URL; RETELL_WEBHOOK_SECRET; VAPI_WEBHOOK_SECRET; RETELL_AGENT_ID; VAPI_ASSISTANT_ID",
    ),
    Finding(
        "AQV-SEC-004",
        "WhatsApp Continuity",
        "High",
        "Blocking before customer messaging",
        "docs/security-and-compliance-gates.md:13",
        "WhatsApp opt-in and template approval are documented as gates, but delivery webhooks and outbound workflow authorization are not yet implemented.",
        "Unapproved or non-consented outbound messaging can create provider bans, regulatory complaints, and reputational damage during UAE pilots.",
        "Require opt-in state on the contact record before every outbound workflow, verify delivery webhook signatures, store template approval status, and block n8n sends when opt-in or template status is missing.",
        "WHATSAPP_PROVIDER; WHATSAPP_PROVIDER_API_KEY; WHATSAPP_WEBHOOK_SECRET; WHATSAPP_SENDER_ID; OPT_IN_POLICY; TEMPLATE_APPROVAL_STATUS",
    ),
    Finding(
        "AQV-SEC-005",
        "n8n Automation",
        "High",
        "Blocking before workflow import",
        "workflows/n8n/retry-and-dead-letter-policy.md:16",
        "The n8n workflow files are conceptual specs. They mention N8N_WEBHOOK_SECRET, but do not yet prove production webhook auth, credential-store usage, role separation, or disabled public editor exposure.",
        "Anyone who obtains a workflow URL or admin session could trigger WhatsApp sends, change CRM status, or create noisy retry loops.",
        "Use production webhook URLs only, require shared-secret or HMAC validation, store vendor credentials in n8n credentials, disable anonymous/public editor access, add IP restrictions where possible, and send failures to a dead-letter workflow.",
        "N8N_BASE_URL; N8N_API_KEY; N8N_WEBHOOK_SECRET; ALERT_EMAIL; ALERT_WHATSAPP_NUMBER; MAX_RETRY_ATTEMPTS",
    ),
    Finding(
        "AQV-SEC-006",
        "Vercel Runtime / Env Vars",
        "Medium",
        "Required before deployment",
        ".env.example:1",
        "The env template correctly contains no secret values, but it includes highly privileged keys such as SUPABASE_SERVICE_ROLE_KEY, AWS_SECRET_ACCESS_KEY, provider API keys, and VERCEL_TOKEN.",
        "Incorrect environment scoping or verbose logs could leak credentials or customer PII from webhook payloads.",
        "Use separate preview/production env groups, never expose service keys to client bundles, redact request bodies in logs, rotate all production keys every 60-90 days, and pin least-privilege Vercel tokens.",
        "VERCEL_PROJECT_ID; VERCEL_TEAM_ID; VERCEL_TOKEN; APP_BASE_URL; PRODUCTION_DOMAIN; secret storage confirmation",
    ),
    Finding(
        "AQV-SEC-007",
        "Deepgram / Jais / ElevenLabs Voice Pipeline",
        "Medium",
        "Required before quality testing with real callers",
        "voice/deepgram-config.json:1",
        "The STT, LLM, and TTS plans optimize quality, but production data minimization, retention, prompt logging, and vendor data-use restrictions are not yet codified.",
        "Audio, transcripts, prompts, and generated responses may contain phone numbers, health, real-estate, or payment-adjacent data that should not persist in vendor logs beyond agreed terms.",
        "Disable training/data retention where vendors support it, avoid logging raw transcripts in app logs, send only minimum context to each API, and maintain a vendor data-processing record for pilot customers.",
        "DEEPGRAM_API_KEY; JAIS_API_KEY; JAIS_BASE_URL; ELEVENLABS_API_KEY; VENDOR_RETENTION_STATUS; TARGET_ARABIC_DIALECT",
    ),
    Finding(
        "AQV-SEC-008",
        "Cal.com Scheduling",
        "Medium",
        "Required before booking pilots",
        "scheduling/calcom-integration.md:1",
        "Scheduling is optional, but webhook signatures, calendar scope limits, and booking PII retention are not enforced in code yet.",
        "Forged booking events or over-scoped calendar access could create false appointments or expose founder/customer calendar data.",
        "Use minimal calendar scopes, verify Cal.com webhooks, store only booking references needed for the CRM timeline, and isolate demo calendars from personal calendars.",
        "CALCOM_API_KEY; CALCOM_WEBHOOK_SECRET; CALCOM_EVENT_TYPE_ID; CALENDAR_OWNER_EMAIL; BOOKING_TIMEZONE",
    ),
    Finding(
        "AQV-SEC-009",
        "OpenAI Agents / Supervisor OS",
        "Medium",
        "Required before autonomous execution",
        "agent_os/data.py:1",
        "The agent OS is currently a planning/orchestration scaffold. It has safe prompts around credentials, but does not yet include tool allowlists, execution approval rules, or action audit logs.",
        "A future autonomous agent could over-perform changes, use credentials in the wrong environment, or execute account actions without the founder's intended approval.",
        "Add tool-level allowlists by specialist agent, require human approval for billing/KYC/legal/production cutover, log every external action, and prevent agents from requesting raw secrets in chat.",
        "OPENAI_API_KEY; AQION_AGENT_MODEL; APPROVAL_OWNER; ACTION_LOG_LOCATION",
    ),
    Finding(
        "AQV-SEC-010",
        "Vantage Cost Monitoring",
        "Low",
        "Required before scale pilot",
        "cost/vantage-cost-baseline.md:1",
        "Cost monitoring is documented but not connected. Vantage should be read-only and scoped to billing/cost metadata.",
        "Over-scoped cost tokens could expose cloud account metadata or create avoidable operational blast radius.",
        "Use read-only cost integrations, weekly burn alerts, anomaly thresholds per vendor, and isolate cost tokens from runtime app secrets.",
        "VANTAGE_API_TOKEN; MONTHLY_BUDGET_AED; WEEKLY_ALERT_THRESHOLD_AED; EXPECTED_CALLS_PER_WEEK",
    ),
]

STABILITY_FINDINGS = [
    (
        "STAB-001",
        "Medium",
        "The MVP repo is primarily scaffold/docs with Python CLI helpers. Live webhook handlers and integration clients are not implemented yet, so runtime stability cannot be fully validated.",
        "Implement the first executable webhook route and contract tests before connecting live vendor callbacks.",
    ),
    (
        "STAB-002",
        "Medium",
        "Existing tests cover plan validation and CLI rendering, but not PDF generation, migration validity, webhook schema validation, or n8n workflow importability.",
        "Add tests for generated artifacts, SQL migration parsing, provider payload schemas, and workflow JSON conformance.",
    ),
    (
        "STAB-003",
        "Low",
        "Older PDF generator scripts previously used hard-coded local paths; the security generator uses a repo-relative root to avoid that portability issue.",
        "Refactor all generator scripts to use Path(__file__).resolve().parents[1].",
    ),
]


def styles():
    base = getSampleStyleSheet()
    return {
        "cover_kicker": ParagraphStyle(
            "cover_kicker",
            parent=base["Normal"],
            fontName="Helvetica-Bold",
            fontSize=10,
            leading=13,
            textColor=CYAN,
            alignment=TA_CENTER,
        ),
        "cover_title": ParagraphStyle(
            "cover_title",
            parent=base["Title"],
            fontName="Helvetica-Bold",
            fontSize=26,
            leading=31,
            textColor=colors.white,
            alignment=TA_CENTER,
            spaceAfter=10,
        ),
        "cover_meta": ParagraphStyle(
            "cover_meta",
            parent=base["Normal"],
            fontName="Helvetica",
            fontSize=9,
            leading=13,
            textColor=colors.HexColor("#B6C4D6"),
            alignment=TA_CENTER,
        ),
        "h1": ParagraphStyle(
            "h1",
            parent=base["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=18,
            leading=23,
            textColor=NAVY,
            spaceAfter=8,
        ),
        "h2": ParagraphStyle(
            "h2",
            parent=base["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=16,
            textColor=INDIGO,
            spaceBefore=8,
            spaceAfter=5,
        ),
        "body": ParagraphStyle(
            "body",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=8.2,
            leading=11.2,
            textColor=INK,
        ),
        "small": ParagraphStyle(
            "small",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=7,
            leading=9.2,
            textColor=INK,
        ),
        "muted": ParagraphStyle(
            "muted",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=7.5,
            leading=10,
            textColor=MUTED,
        ),
        "table_head": ParagraphStyle(
            "table_head",
            parent=base["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=7,
            leading=8.5,
            textColor=colors.white,
        ),
        "table": ParagraphStyle(
            "table",
            parent=base["BodyText"],
            fontName="Helvetica",
            fontSize=6.4,
            leading=8,
            textColor=INK,
        ),
    }


def p(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(escape(text).replace("; ", ";<br/>").replace("\n", "<br/>"), style)


def page_bg(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.white)
    canvas.rect(0, 0, A4[0], A4[1], fill=1, stroke=0)
    canvas.setFillColor(NAVY)
    canvas.rect(0, A4[1] - 12 * mm, A4[0], 12 * mm, fill=1, stroke=0)
    canvas.setFillColor(CYAN)
    canvas.rect(0, A4[1] - 12.8 * mm, A4[0], 0.8 * mm, fill=1, stroke=0)
    canvas.setFont("Helvetica-Bold", 7)
    canvas.setFillColor(colors.white)
    canvas.drawString(15 * mm, A4[1] - 8 * mm, "AQIONVOX MVP SECURITY REVIEW")
    canvas.setFont("Helvetica", 7)
    canvas.drawRightString(A4[0] - 15 * mm, A4[1] - 8 * mm, f"Page {doc.page}")
    canvas.restoreState()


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


def severity_color(severity: str):
    return {"High": RED, "Medium": AMBER, "Low": GREEN}.get(severity, MUTED)


def make_summary_table(st):
    counts = {level: sum(1 for finding in FINDINGS if finding.severity == level) for level in ("High", "Medium", "Low")}
    rows = [
        [p("Severity", st["table_head"]), p("Count", st["table_head"]), p("Launch meaning", st["table_head"])],
        [p("High", st["table"]), p(str(counts["High"]), st["table"]), p("Fix before production calls, production data, or customer messaging.", st["table"])],
        [p("Medium", st["table"]), p(str(counts["Medium"]), st["table"]), p("Fix before scale pilot or investor demo with real customer data.", st["table"])],
        [p("Low", st["table"]), p(str(counts["Low"]), st["table"]), p("Track as operational hardening before scale.", st["table"])],
    ]
    table = Table(rows, colWidths=[28 * mm, 20 * mm, 122 * mm], hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("GRID", (0, 0), (-1, -1), 0.25, LINE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("BACKGROUND", (0, 1), (-1, -1), PANEL),
                ("TEXTCOLOR", (0, 1), (0, 1), RED),
                ("TEXTCOLOR", (0, 2), (0, 2), AMBER),
                ("TEXTCOLOR", (0, 3), (0, 3), GREEN),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    return table


def make_findings_matrix(st):
    rows = [
        [
            p("ID / Integration", st["table_head"]),
            p("Severity / Status", st["table_head"]),
            p("Vulnerability", st["table_head"]),
            p("Required mitigation", st["table_head"]),
            p("Founder fields", st["table_head"]),
        ]
    ]
    for finding in FINDINGS:
        rows.append(
            [
                p(f"{finding.id}\n{finding.integration}\nEvidence: {finding.evidence}", st["table"]),
                p(f"{finding.severity}\n{finding.status}", st["table"]),
                p(finding.vulnerability + "\n\nImpact: " + finding.impact, st["table"]),
                p(finding.mitigation, st["table"]),
                p(finding.founder_fields, st["table"]),
            ]
        )
    table = Table(rows, colWidths=[31 * mm, 25 * mm, 43 * mm, 50 * mm, 31 * mm], repeatRows=1)
    commands = [
        ("BACKGROUND", (0, 0), (-1, 0), NAVY),
        ("GRID", (0, 0), (-1, -1), 0.25, LINE),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4),
        ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
    ]
    for idx, finding in enumerate(FINDINGS, start=1):
        commands.append(("BACKGROUND", (0, idx), (-1, idx), colors.white if idx % 2 else PANEL))
        commands.append(("TEXTCOLOR", (1, idx), (1, idx), severity_color(finding.severity)))
    table.setStyle(TableStyle(commands))
    return table


def make_stability_table(st):
    rows = [[p("ID", st["table_head"]), p("Severity", st["table_head"]), p("Stability risk", st["table_head"]), p("Recommendation", st["table_head"])]]
    for item in STABILITY_FINDINGS:
        rows.append([p(item[0], st["table"]), p(item[1], st["table"]), p(item[2], st["table"]), p(item[3], st["table"])])
    table = Table(rows, colWidths=[25 * mm, 25 * mm, 70 * mm, 70 * mm])
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("GRID", (0, 0), (-1, -1), 0.25, LINE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("BACKGROUND", (0, 1), (-1, -1), PANEL),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    return table


def build_pdf():
    REPORT_PDF.parent.mkdir(parents=True, exist_ok=True)
    st = styles()
    doc = BaseDocTemplate(
        str(REPORT_PDF),
        pagesize=A4,
        rightMargin=15 * mm,
        leftMargin=15 * mm,
        topMargin=20 * mm,
        bottomMargin=15 * mm,
        title="AqionVox MVP Security Vulnerability Report",
        author="Codex Security Review",
    )
    portrait_frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="portrait")
    landscape_frame = Frame(10 * mm, 10 * mm, landscape(A4)[0] - 20 * mm, landscape(A4)[1] - 20 * mm, id="landscape")
    doc.addPageTemplates(
        [
            PageTemplate(id="Cover", frames=[portrait_frame], onPage=cover_page),
            PageTemplate(id="Portrait", frames=[portrait_frame], onPage=page_bg),
            PageTemplate(id="Landscape", pagesize=landscape(A4), frames=[landscape_frame], onPage=page_bg),
        ]
    )

    story = [
        Spacer(1, 78 * mm),
        Paragraph("SECURITY AND STABILITY REVIEW", st["cover_kicker"]),
        Paragraph("AqionVox MVP Vulnerability Report", st["cover_title"]),
        Paragraph("Integration-by-integration findings, founder-required fields, and production blockers", st["cover_meta"]),
        Spacer(1, 72 * mm),
        Paragraph(f"Prepared {date.today().isoformat()} | Palette: AqionLabs navy, indigo, cyan", st["cover_meta"]),
        PageBreak(),
        Paragraph("Executive Decision", st["h1"]),
        p(
            "The repository is a strong MVP implementation scaffold, but it is not production-safe until executable security controls are added around CRM tenancy, storage permissions, webhooks, messaging consent, and workflow execution. Treat all High findings as launch blockers for real customer calls or WhatsApp sends.",
            st["body"],
        ),
        Spacer(1, 5 * mm),
        make_summary_table(st),
        Spacer(1, 6 * mm),
        Paragraph("Security Review Phases Completed", st["h2"]),
        ListFlowable(
            [
                ListItem(p("Threat model: reviewed assets, trust boundaries, and high-risk paths for recordings, transcripts, webhooks, Supabase, WhatsApp, n8n, and agent actions.", st["body"])),
                ListItem(p("Finding discovery: scanned source, config, SQL migrations, workflow specs, env templates, security docs, and generated implementation docs.", st["body"])),
                ListItem(p("Validation: confirmed no secret values in .env.example, verified RLS is enabled but policy definitions are missing, and confirmed S3 policy scope/encryption gaps.", st["body"])),
                ListItem(p("Attack-path analysis: mapped forged webhook, service-role leakage, over-permissive recorder role, and unapproved WhatsApp sends to concrete mitigations.", st["body"])),
            ],
            bulletType="bullet",
            leftIndent=12,
        ),
        Spacer(1, 5 * mm),
        Paragraph("CodeRabbit Status", st["h2"]),
        p(
            "CodeRabbit CLI was installed, but the agent review remains blocked until browser authentication is completed. This report is a Codex Security review and does not claim CodeRabbit findings.",
            st["body"],
        ),
        PageBreak(),
        Paragraph("Stability Review", st["h1"]),
        p(
            "Current stability risk is mostly execution-readiness rather than broken code: the Python agent OS validates, but live integration handlers still need to be implemented and tested.",
            st["body"],
        ),
        Spacer(1, 4 * mm),
        make_stability_table(st),
        PageBreak(),
    ]

    story.append(Paragraph("Integration Vulnerability Matrix", st["h1"]))
    story.append(p("Use this table as the security backlog before real UAE pilot traffic. The founder-fields column is designed to be filled and returned to Codex without pasting raw secret values into chat.", st["body"]))
    story.append(Spacer(1, 4 * mm))
    story.append(make_findings_matrix(st))
    story.append(PageBreak())
    story.extend(
        [
            Paragraph("Go-Live Security Gate", st["h1"]),
            p("Production handoff requires all four approvals below. Do not launch live customer traffic until each row has an accountable owner and evidence link.", st["body"]),
            Spacer(1, 4 * mm),
        ]
    )
    gate_rows = [
        [p("Gate", st["table_head"]), p("Minimum evidence", st["table_head"]), p("Approval owner", st["table_head"])],
        [p("Security pass", st["table"]), p("No unresolved High findings; Supabase policies, S3 encryption, webhook verification, WhatsApp consent, and n8n auth implemented.", st["table"]), p("Security and Compliance Agent + founder", st["table"])],
        [p("Observability pass", st["table"]), p("Failed webhook, missing env var, STT timeout, and WhatsApp delivery failure drills produce usable incident evidence.", st["table"]), p("Observability Agent", st["table"])],
        [p("Cost alert pass", st["table"]), p("Vantage or equivalent alerts exist for AWS, Vercel, Supabase, Retell/Vapi, Deepgram, ElevenLabs, WhatsApp, and Jais/Core42.", st["table"]), p("Vantage Cost Agent", st["table"])],
        [p("Founder go-live", st["table"]), p("Account ownership, billing, 2FA, KYC, legal terms, template approval, consent copy, and production cutover are approved.", st["table"]), p("Founder", st["table"])],
    ]
    gate_table = Table(gate_rows, colWidths=[40 * mm, 105 * mm, 45 * mm])
    gate_table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("GRID", (0, 0), (-1, -1), 0.25, LINE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("BACKGROUND", (0, 1), (-1, -1), PANEL),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ]
        )
    )
    story.append(gate_table)
    story.append(Spacer(1, 5 * mm))
    story.append(KeepTogether([Paragraph("Immediate Next Fix Order", st["h2"]), ListFlowable([ListItem(p(item, st["body"])) for item in [
        "Implement webhook verifier middleware and schema validation first; it protects Retell, Vapi, WhatsApp, and n8n in one move.",
        "Add Supabase tenant policies and tests before connecting a browser CRM dashboard to real records.",
        "Tighten S3 runtime permissions before pushing any call recordings into AWS.",
        "Add WhatsApp opt-in checks and template-state gating before outbound automation is enabled.",
    ]], bulletType="1", leftIndent=16)]))
    doc.build(story)


def build_markdown():
    REPORT_MD.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# AqionVox MVP Security and Stability Review",
        "",
        f"Prepared: {date.today().isoformat()}",
        "",
        "## Executive Decision",
        "",
        "The repository is a strong MVP implementation scaffold, but it is not production-safe until executable security controls are added around CRM tenancy, storage permissions, webhooks, messaging consent, and workflow execution.",
        "",
        "## CodeRabbit Status",
        "",
        "CodeRabbit CLI was installed, but the agent review is blocked until browser authentication is completed. This report is a Codex Security review and does not claim CodeRabbit findings.",
        "",
        "## Findings",
        "",
        "| ID | Integration | Severity | Status | Evidence | Vulnerability | Required mitigation | Founder fields |",
        "|---|---|---|---|---|---|---|---|",
    ]
    for f in FINDINGS:
        lines.append(
            f"| {f.id} | {f.integration} | {f.severity} | {f.status} | `{f.evidence}` | {f.vulnerability} Impact: {f.impact} | {f.mitigation} | `{f.founder_fields}` |"
        )
    lines.extend(
        [
            "",
            "## Stability Findings",
            "",
            "| ID | Severity | Risk | Recommendation |",
            "|---|---|---|---|",
        ]
    )
    for item in STABILITY_FINDINGS:
        lines.append(f"| {item[0]} | {item[1]} | {item[2]} | {item[3]} |")
    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_csv():
    REPORT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with REPORT_CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["id", "integration", "severity", "status", "evidence", "vulnerability", "impact", "mitigation", "founder_fields"])
        for f in FINDINGS:
            writer.writerow([f.id, f.integration, f.severity, f.status, f.evidence, f.vulnerability, f.impact, f.mitigation, f.founder_fields])


def main():
    build_markdown()
    build_csv()
    build_pdf()
    print(REPORT_MD)
    print(REPORT_CSV)
    print(REPORT_PDF)


if __name__ == "__main__":
    main()
