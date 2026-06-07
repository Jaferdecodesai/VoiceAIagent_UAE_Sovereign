from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path("/Users/user/Documents/AqionVoxUAECompliant")
OUTPUT = ROOT / "output" / "pdf" / "AqionVox_MVP_Implementation_Plan.pdf"
COVER_IMAGE = ROOT / "assets" / "aqionvox-cover-art.png"

PAGE_WIDTH, PAGE_HEIGHT = A4

NAVY = colors.HexColor("#050A18")
NAVY_2 = colors.HexColor("#0B1221")
SLATE = colors.HexColor("#1E293B")
INDIGO = colors.HexColor("#6366F1")
CYAN = colors.HexColor("#69E2FF")
TEXT = colors.HexColor("#DCE7F5")
TEXT_DARK = colors.HexColor("#182235")
SOFT = colors.HexColor("#EAF2FF")
PAPER = colors.HexColor("#F6F9FC")
LINE = colors.HexColor("#D7E1F1")
MINT = colors.HexColor("#8BF3D5")


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="Body",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9.1,
            leading=13.6,
            textColor=TEXT_DARK,
            spaceAfter=7,
        )
    )
    styles.add(
        ParagraphStyle(
            name="BodySmall",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=7.9,
            leading=11.4,
            textColor=TEXT_DARK,
            spaceAfter=5,
        )
    )
    styles.add(
        ParagraphStyle(
            name="AqionBullet",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=8.8,
            leading=13,
            leftIndent=12,
            firstLineIndent=-8,
            textColor=TEXT_DARK,
            spaceAfter=2.5,
        )
    )
    styles.add(
        ParagraphStyle(
            name="Kicker",
            parent=styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=8,
            leading=10,
            textColor=INDIGO,
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="AqionTitle",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=20,
            leading=24,
            textColor=NAVY,
            spaceAfter=9,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SubTitle",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=11.5,
            leading=14,
            textColor=NAVY,
            spaceBefore=6,
            spaceAfter=5,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CalloutTitle",
            parent=styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=9.6,
            leading=12,
            textColor=NAVY,
            spaceAfter=3,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CalloutBody",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=8.3,
            leading=11.8,
            textColor=TEXT_DARK,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CoverEyebrow",
            parent=styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=10,
            leading=12,
            textColor=CYAN,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CoverTitle",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=27,
            leading=31,
            textColor=colors.white,
            alignment=TA_LEFT,
            spaceAfter=10,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CoverBody",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=10.8,
            leading=15.4,
            textColor=TEXT,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CoverMeta",
            parent=styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=8.4,
            leading=12,
            textColor=colors.white,
        )
    )
    return styles


def cover_background(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(NAVY)
    canvas.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=1, stroke=0)
    if COVER_IMAGE.exists():
        canvas.drawImage(
            str(COVER_IMAGE),
            0,
            0,
            width=PAGE_WIDTH,
            height=PAGE_HEIGHT,
            preserveAspectRatio=True,
            anchor="c",
            mask="auto",
        )
    canvas.setFillColor(colors.Color(5 / 255, 10 / 255, 24 / 255, alpha=0.72))
    canvas.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=1, stroke=0)
    canvas.setFillColor(colors.Color(99 / 255, 102 / 255, 241 / 255, alpha=0.12))
    canvas.rect(14 * mm, 20 * mm, PAGE_WIDTH - 28 * mm, PAGE_HEIGHT - 40 * mm, fill=1, stroke=0)
    canvas.restoreState()


def body_background(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(PAPER)
    canvas.rect(0, 0, PAGE_WIDTH, PAGE_HEIGHT, fill=1, stroke=0)
    canvas.setFillColor(NAVY)
    canvas.rect(0, PAGE_HEIGHT - 13 * mm, PAGE_WIDTH, 13 * mm, fill=1, stroke=0)
    canvas.setStrokeColor(colors.Color(99 / 255, 102 / 255, 241 / 255, alpha=0.12))
    step = 22 * mm
    x = 18 * mm
    while x < PAGE_WIDTH:
        canvas.line(x, 0, x, PAGE_HEIGHT)
        x += step
    y = 18 * mm
    while y < PAGE_HEIGHT:
        canvas.line(0, y, PAGE_WIDTH, y)
        y += step
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(SLATE)
    canvas.drawRightString(PAGE_WIDTH - 18 * mm, 10 * mm, f"{doc.page}")
    canvas.restoreState()


class BoxedParagraph:
    def __init__(self, title, body, width=82 * mm):
        self.title = title
        self.body = body
        self.width = width

    def to_table(self, styles):
        table = Table(
            [
                [Paragraph(self.title, styles["CalloutTitle"])],
                [Paragraph(self.body, styles["CalloutBody"])],
            ],
            colWidths=[self.width],
        )
        table.setStyle(
            TableStyle(
                [
                    ("BACKGROUND", (0, 0), (-1, -1), colors.white),
                    ("BOX", (0, 0), (-1, -1), 0.75, LINE),
                    ("LINEBELOW", (0, 0), (-1, 0), 0.75, colors.HexColor("#CFDBEE")),
                    ("LEFTPADDING", (0, 0), (-1, -1), 9),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 9),
                    ("TOPPADDING", (0, 0), (-1, 0), 9),
                    ("BOTTOMPADDING", (0, 0), (-1, 0), 5),
                    ("TOPPADDING", (0, 1), (-1, 1), 7),
                    ("BOTTOMPADDING", (0, 1), (-1, 1), 9),
                ]
            )
        )
        return table


def bullets(items, styles):
    return [Paragraph(f"&bull; {item}", styles["AqionBullet"]) for item in items]


def two_col(left, right):
    wrapper = Table([[left, right]], colWidths=[86 * mm, 86 * mm], hAlign="LEFT")
    wrapper.setStyle(
        TableStyle(
            [
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), 0),
            ]
        )
    )
    return wrapper


def section_header(kicker, title, intro, styles):
    return [
        Paragraph(kicker, styles["Kicker"]),
        Paragraph(title, styles["AqionTitle"]),
        Paragraph(intro, styles["Body"]),
        Spacer(1, 3 * mm),
    ]


def architecture_table(styles):
    data = [
        [Paragraph("<b>Layer</b>", styles["BodySmall"]), Paragraph("<b>Selected tool</b>", styles["BodySmall"]), Paragraph("<b>Why it is in the MVP</b>", styles["BodySmall"])],
        [Paragraph("Telephony ingress", styles["BodySmall"]), Paragraph("Customer SIP/PBX with BYOC", styles["BodySmall"]), Paragraph("Fastest route into UAE pilots because customers keep their DID, PBX, and telecom relationship.", styles["BodySmall"])],
        [Paragraph("Realtime voice orchestration", styles["BodySmall"]), Paragraph("Retell primary, Vapi secondary", styles["BodySmall"]), Paragraph("Retell gives stronger SIP maturity, transfer behavior, webhooks, and production stability. Vapi stays useful for faster prototyping.", styles["BodySmall"])],
        [Paragraph("Speech to text", styles["BodySmall"]), Paragraph("Deepgram", styles["BodySmall"]), Paragraph("Best blend of bilingual Arabic-English streaming quality, interruption handling, and low latency.", styles["BodySmall"])],
        [Paragraph("LLM reasoning", styles["BodySmall"]), Paragraph("Jais", styles["BodySmall"]), Paragraph("Arabic-native positioning, UAE strategic alignment, and a future-friendly sovereign narrative.", styles["BodySmall"])],
        [Paragraph("Text to speech", styles["BodySmall"]), Paragraph("ElevenLabs", styles["BodySmall"]), Paragraph("Premium Arabic tone and warmth for hospitality, clinics, real estate, and concierge workflows.", styles["BodySmall"])],
        [Paragraph("Recording and transcript storage", styles["BodySmall"]), Paragraph("AWS UAE S3", styles["BodySmall"]), Paragraph("Keeps storage simple now while remaining region-specific, encrypted, and enterprise-compliant.", styles["BodySmall"])],
        [Paragraph("System of record", styles["BodySmall"]), Paragraph("AqionVox CRM Timeline Engine", styles["BodySmall"]), Paragraph("This is the actual moat: memory, conversation context, lead state, workflow continuity, and analytics.", styles["BodySmall"])],
        [Paragraph("Workflow automation", styles["BodySmall"]), Paragraph("n8n", styles["BodySmall"]), Paragraph("Self-hostable later, visual automation now, clean webhook pattern for WhatsApp and CRM actions.", styles["BodySmall"])],
        [Paragraph("Appointment scheduling", styles["BodySmall"]), Paragraph("Cal.com optional", styles["BodySmall"]), Paragraph("Useful only for booking-led verticals. It should stay modular, not mandatory.", styles["BodySmall"])],
        [Paragraph("Post-call continuity", styles["BodySmall"]), Paragraph("WhatsApp automation", styles["BodySmall"]), Paragraph("Critical to UAE conversion and customer retention. Often more important than the booking step itself.", styles["BodySmall"])],
    ]
    table = Table(data, colWidths=[35 * mm, 42 * mm, 99 * mm], repeatRows=1, hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, SOFT]),
                ("GRID", (0, 0), (-1, -1), 0.45, LINE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return table


def vendor_table(styles):
    data = [
        [Paragraph("<b>Domain</b>", styles["BodySmall"]), Paragraph("<b>Required features / settings</b>", styles["BodySmall"]), Paragraph("<b>Implementation notes</b>", styles["BodySmall"])],
        [Paragraph("Retell", styles["BodySmall"]), Paragraph("SIP ingress, webhooks, call transfer, recording hooks, structured outputs, end-of-call reports", styles["BodySmall"]), Paragraph("Default production engine. Keep Vapi available as a faster R and D surface for experimental tools.", styles["BodySmall"])],
        [Paragraph("Deepgram", styles["BodySmall"]), Paragraph("Arabic and English streaming, partial transcripts, aggressive endpointing, noise suppression", styles["BodySmall"]), Paragraph("Tune for Gulf Arabic and bilingual switching. Optimize for low latency and interruption recovery.", styles["BodySmall"])],
        [Paragraph("Jais", styles["BodySmall"]), Paragraph("Short-answer prompting, conversational Arabic, business-specific prompts, escalation rules", styles["BodySmall"]), Paragraph("Start with clinic, real-estate, concierge, and support agent templates.", styles["BodySmall"])],
        [Paragraph("ElevenLabs", styles["BodySmall"]), Paragraph("Streaming enabled, latency optimization on, stability medium, similarity medium-high", styles["BodySmall"]), Paragraph("Use different voice personalities by vertical, but keep a premium and natural tone baseline.", styles["BodySmall"])],
        [Paragraph("AWS UAE S3", styles["BodySmall"]), Paragraph("UAE-only region, AES-256 encryption, lifecycle policies, access logs, signed URLs", styles["BodySmall"]), Paragraph("Recordings and transcripts should land in region-specific storage after call-complete webhook events.", styles["BodySmall"])],
    ]
    table = Table(data, colWidths=[26 * mm, 64 * mm, 86 * mm], repeatRows=1, hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY_2),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, SOFT]),
                ("GRID", (0, 0), (-1, -1), 0.45, LINE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 6),
                ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                ("TOPPADDING", (0, 0), (-1, -1), 6),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return table


def pbx_table(styles):
    rows = [
        ["3CX", "High"],
        ["Cisco CUCM", "High"],
        ["Avaya", "High"],
        ["FreeSWITCH", "High"],
        ["Asterisk", "High"],
        ["Genesys", "Medium"],
        ["Microsoft Teams", "Medium"],
    ]
    data = [[Paragraph("<b>Supported customer system</b>", styles["BodySmall"]), Paragraph("<b>Priority</b>", styles["BodySmall"])]]
    for name, priority in rows:
        data.append([Paragraph(name, styles["BodySmall"]), Paragraph(priority, styles["BodySmall"])])
    table = Table(data, colWidths=[110 * mm, 60 * mm], repeatRows=1, hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, SOFT]),
                ("GRID", (0, 0), (-1, -1), 0.45, LINE),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return table


def timeline_table(styles):
    weeks = [
        ("Week 1", "Core infrastructure", "AWS UAE setup, CRM database, webhook framework, Retell or Vapi accounts, Deepgram, ElevenLabs."),
        ("Week 2", "SIP integration", "Customer PBX integration, SIP routing, call testing, webhook testing."),
        ("Week 3", "AI pipeline", "Deepgram streaming, Jais prompts, ElevenLabs voices, interruption handling."),
        ("Week 4", "CRM timeline engine", "Transcript storage, recording links, lead workflows, analytics foundations."),
        ("Week 5", "WhatsApp automation", "Provider integration, reminders, missed-call recovery, escalation workflows."),
        ("Week 6", "Scheduling layer", "Cal.com integration, booking workflows, confirmations, reminders."),
        ("Week 7", "Industry templates", "Clinic template, real-estate template, concierge template."),
        ("Week 8", "Pilot launch", "UAE pilot go-live, investor demo, tuning, analytics review."),
    ]
    data = [[Paragraph("<b>Window</b>", styles["BodySmall"]), Paragraph("<b>Focus</b>", styles["BodySmall"]), Paragraph("<b>Scope</b>", styles["BodySmall"])]]
    for a, b, c in weeks:
        data.append([Paragraph(a, styles["BodySmall"]), Paragraph(b, styles["BodySmall"]), Paragraph(c, styles["BodySmall"])])
    table = Table(data, colWidths=[23 * mm, 40 * mm, 107 * mm], repeatRows=1, hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, SOFT]),
                ("GRID", (0, 0), (-1, -1), 0.45, LINE),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 7),
                ("RIGHTPADDING", (0, 0), (-1, -1), 7),
                ("TOPPADDING", (0, 0), (-1, -1), 7),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return table


def build_story():
    styles = build_styles()
    story = [
        Spacer(1, 28 * mm),
        Paragraph("AQIONLABS FZ-LLC", styles["CoverEyebrow"]),
        Spacer(1, 4 * mm),
        Paragraph("AqionVox MVP Implementation Plan", styles["CoverTitle"]),
        Paragraph(
            "Production-ready fast GTM version for the UAE: optimized for deployment speed, investor demo readiness, Arabic conversational quality, enterprise onboarding simplicity, and future sovereign migration without premature infrastructure rebuilding.",
            styles["CoverBody"],
        ),
        Spacer(1, 121 * mm),
        Paragraph("Prepared May 17, 2026", styles["CoverMeta"]),
        Paragraph("Built around AqionLabs brand navy #050A18 with indigo and cyan accents", styles["CoverMeta"]),
        NextPageTemplate("body"),
        PageBreak(),
    ]

    story.extend(
        section_header(
            "EXECUTIVE OVERVIEW",
            "The MVP should ship a reliable UAE conversational workflow engine, not a premature sovereign stack.",
            "This plan intentionally optimizes for fastest UAE deployment, investor-friendly product clarity, strong Arabic voice quality, and low operational complexity. The goal is to prove commercial workflow value first, then migrate the infrastructure surface toward sovereignty in later phases.",
            styles,
        )
    )
    story.extend(
        bullets(
            [
                "The real MVP moat is voice AI plus CRM memory plus WhatsApp continuity plus workflow automation plus Arabic conversations.",
                "Customer telephony stays with the customer through BYOC. AqionVox owns AI routing, orchestration, workflow automation, and memory.",
                "Retell is the production default. Vapi stays as a secondary experimentation surface rather than the main enterprise path.",
                "The architecture is modular enough for future sovereign migration, but it avoids rebuilding telephony, speech, or hosting layers too early.",
            ],
            styles,
        )
    )
    story.append(Spacer(1, 3 * mm))
    story.append(
        two_col(
            BoxedParagraph(
                "Target architecture",
                "Customer SIP or PBX to Retell or Vapi to Deepgram STT to Jais to ElevenLabs to AWS UAE recording storage to AqionVox CRM timeline engine to conditional workflow layer with optional Cal.com and WhatsApp automation.",
            ).to_table(styles),
            BoxedParagraph(
                "Positioning statement",
                "AqionVox is not appointment-booking software. It is conversational AI workflow infrastructure for UAE businesses, with voice, memory, automation, and continuity built into one operating layer.",
            ).to_table(styles),
        )
    )

    story.append(PageBreak())
    story.extend(
        section_header(
            "ARCHITECTURE",
            "The selected stack balances speed, quality, investor confidence, and enterprise readiness.",
            "Each tool in the stack serves the shortest path to production while preserving optionality for vertical templates, post-call workflows, and later localization of infrastructure components.",
            styles,
        )
    )
    story.append(architecture_table(styles))

    story.append(PageBreak())
    story.extend(
        section_header(
            "TELEPHONY MODEL",
            "BYOC keeps deployment fast because AqionVox avoids replacing the customer's telecom estate.",
            "Most UAE buyers already have numbers, PBX infrastructure, SIP trunks, and telecom relationships. AqionVox should enter by becoming the AI endpoint and workflow layer, not by asking the customer to replatform telephony on day one.",
            styles,
        )
    )
    story.extend(
        bullets(
            [
                "Customer PBX routes calls through SIP forward or IVR routing into the Retell or Vapi SIP endpoint, then into the AI agent.",
                "This model reduces legal, operational, and change-management friction because the customer keeps their carrier and numbering strategy.",
                "Human escalation can use SIP transfer, WhatsApp escalation, and CRM notifications without a parallel telephony rebuild.",
            ],
            styles,
        )
    )
    story.append(Spacer(1, 3 * mm))
    story.append(Paragraph("Supported customer systems", styles["SubTitle"]))
    story.append(pbx_table(styles))

    story.append(PageBreak())
    story.extend(
        section_header(
            "VOICE AND AI",
            "Retell, Deepgram, Jais, and ElevenLabs form the highest-quality fast-GTM voice path.",
            "This combination is strong because it separates concerns cleanly: SIP and call control, speech recognition, language reasoning, and natural voice output each have a clear owner with minimal glue complexity.",
            styles,
        )
    )
    story.append(vendor_table(styles))
    story.append(Spacer(1, 4 * mm))
    story.append(
        two_col(
            BoxedParagraph(
                "Prompting rules for Jais",
                "Keep replies short for latency, use conversational Arabic rather than formal MSA, optimize prompts by business vertical, and add explicit escalation logic for complexity, anger, payment issues, silence, or uncertainty.",
            ).to_table(styles),
            BoxedParagraph(
                "Voice personality strategy",
                "Use calm and professional tone for clinics, warm premium tone for real estate, concierge tone for hospitality, and concise corporate tone for support. This keeps the product premium without flattening every use case into one voice.",
            ).to_table(styles),
        )
    )

    story.append(PageBreak())
    story.extend(
        section_header(
            "CRM AND AUTOMATION",
            "The CRM timeline engine is the real product moat because it turns calls into usable operating memory.",
            "Every conversation should produce structured state that can trigger human follow-up, reminders, rescheduling, lead nurturing, escalation, and analytics. This is the system buyers will continue paying for even as underlying model vendors evolve.",
            styles,
        )
    )
    story.extend(
        bullets(
            [
                "Each interaction should capture customer identity, call ID, intent, transcript, recording URL, booking status, WhatsApp follow-up state, and an agent summary.",
                "Core CRM modules for the MVP are contacts, conversation timeline, call analytics, lead status, workflow triggers, and WhatsApp logs.",
                "n8n should drive missed-call recovery, booking reminders, low-confidence escalation, lead follow-up, and qualified-lead nurture sequences.",
                "WhatsApp continuity is critical in the UAE. Prioritize missed-call follow-up, confirmations, reminders, rescheduling, human escalation, and lead nurture flows.",
            ],
            styles,
        )
    )
    story.append(Spacer(1, 3 * mm))
    story.append(
        two_col(
            BoxedParagraph(
                "Scheduling rule",
                "Cal.com stays optional and workflow-based. It should be active only for healthcare, real estate, wellness, and consulting. Do not force scheduling into support, banking, e-commerce, or logistics flows.",
            ).to_table(styles),
            BoxedParagraph(
                "WhatsApp provider direction",
                "Unifonic is the best GCC-first option for the MVP, 360dialog is a practical backup, Meta direct can come later, and Twilio WhatsApp is lower priority for this exact GTM motion.",
            ).to_table(styles),
        )
    )

    story.append(PageBreak())
    story.extend(
        section_header(
            "DELIVERY PLAN",
            "The eight-week sequence is designed to produce a pilotable system without infrastructure sprawl.",
            "The implementation order intentionally moves from stable foundations into routing, AI quality, CRM memory, automation, and vertical packaging. That keeps the team focused on deployment velocity and demo quality rather than parallel platform work.",
            styles,
        )
    )
    story.append(timeline_table(styles))
    story.append(Spacer(1, 4 * mm))
    story.append(
        two_col(
            BoxedParagraph(
                "Investor demo requirements",
                "Show a live inbound call, structured CRM timeline, WhatsApp continuation, one escalation path, and one booking workflow. The demo should prove reliability, workflow value, and bilingual realism in one pass.",
            ).to_table(styles),
            BoxedParagraph(
                "Pilot launch quality bar",
                "Before go-live, validate call duration, booking rate, escalation rate, conversion rate, missed-call recovery, and WhatsApp engagement. These are the metrics that turn a demo into a credible commercial story.",
            ).to_table(styles),
        )
    )

    story.append(PageBreak())
    story.extend(
        section_header(
            "FINAL POSITIONING",
            "AqionVox should be sold as conversational AI workflow infrastructure for UAE businesses.",
            "That framing is stronger commercially, technically, and for investors because it describes the system buyers actually adopt: a voice entry point connected to memory, messaging continuity, operational triggers, and human escalation.",
            styles,
        )
    )
    story.extend(
        bullets(
            [
                "Use Retell as the production voice layer and keep Vapi as a testing lane.",
                "Use Deepgram for speech recognition, Jais for reasoning, ElevenLabs for premium voice output, and AWS UAE S3 for region-specific storage.",
                "Concentrate engineering effort on the AqionVox CRM timeline engine, workflow layer, and WhatsApp continuity because those are the sticky product surfaces.",
                "Delay sovereign rebuilding until the workflow engine is commercially validated and pilot data shows where localization creates the most value.",
            ],
            styles,
        )
    )
    story.append(Spacer(1, 4 * mm))
    story.append(
        BoxedParagraph(
            "Recommended final stack",
            "Customer SIP or PBX -> Retell primary or Vapi secondary -> Deepgram -> Jais -> ElevenLabs -> AWS UAE recordings -> AqionVox CRM timeline -> n8n workflows -> Cal.com optional -> WhatsApp automation. This is the right 2026 balance of speed, quality, enterprise fit, and UAE GTM focus.",
            width=172 * mm,
        ).to_table(styles)
    )
    return story


def main():
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    doc = BaseDocTemplate(
        str(OUTPUT),
        pagesize=A4,
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=20 * mm,
        bottomMargin=16 * mm,
        title="AqionVox MVP Implementation Plan",
        author="OpenAI Codex",
    )
    cover_frame = Frame(18 * mm, 18 * mm, PAGE_WIDTH - 36 * mm, PAGE_HEIGHT - 36 * mm, id="cover")
    body_frame = Frame(18 * mm, 18 * mm, PAGE_WIDTH - 36 * mm, PAGE_HEIGHT - 42 * mm, id="body")
    doc.addPageTemplates(
        [
            PageTemplate(id="cover", frames=[cover_frame], onPage=cover_background),
            PageTemplate(id="body", frames=[body_frame], onPage=body_background),
        ]
    )
    doc.build(build_story())
    print(OUTPUT)


if __name__ == "__main__":
    main()
