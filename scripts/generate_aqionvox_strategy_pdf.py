from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    BaseDocTemplate,
    Frame,
    Image,
    NextPageTemplate,
    PageBreak,
    PageTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)


ROOT = Path("/Users/user/Documents/AqionVoxUAECompliant")
OUTPUT = ROOT / "output" / "pdf" / "AqionVox_UAE_Strategy_Brief.pdf"
COVER_IMAGE = ROOT / "assets" / "aqionvox-cover-art.png"

PAGE_WIDTH, PAGE_HEIGHT = A4

NAVY = colors.HexColor("#050A18")
NAVY_2 = colors.HexColor("#0B1221")
SLATE = colors.HexColor("#1E293B")
INDIGO = colors.HexColor("#6366F1")
CYAN = colors.HexColor("#69E2FF")
MINT = colors.HexColor("#8BF3D5")
TEXT = colors.HexColor("#DCE7F5")
TEXT_DARK = colors.HexColor("#182235")
SOFT = colors.HexColor("#EAF2FF")
PAPER = colors.HexColor("#F6F9FC")
LINE = colors.HexColor("#D7E1F1")


def build_styles():
    styles = getSampleStyleSheet()
    styles.add(
        ParagraphStyle(
            name="Body",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9.2,
            leading=14,
            textColor=TEXT_DARK,
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="BodySmall",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=8,
            leading=12,
            textColor=TEXT_DARK,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SectionKicker",
            parent=styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=8,
            leading=10,
            textColor=INDIGO,
            spaceAfter=5,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SectionTitle",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=20,
            leading=24,
            textColor=NAVY,
            spaceAfter=10,
        )
    )
    styles.add(
        ParagraphStyle(
            name="SubTitle",
            parent=styles["Heading2"],
            fontName="Helvetica-Bold",
            fontSize=12,
            leading=15,
            textColor=NAVY,
            spaceBefore=8,
            spaceAfter=6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="AqionBullet",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=9.1,
            leading=13.5,
            leftIndent=12,
            firstLineIndent=-8,
            bulletIndent=0,
            textColor=TEXT_DARK,
            spaceAfter=3,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CalloutTitle",
            parent=styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=10,
            leading=12,
            textColor=NAVY,
            spaceAfter=4,
        )
    )
    styles.add(
        ParagraphStyle(
            name="CalloutBody",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=8.6,
            leading=12.2,
            textColor=TEXT_DARK,
            spaceAfter=0,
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
            tracking=0.6,
        )
    )
    styles.add(
        ParagraphStyle(
            name="AqionCoverTitle",
            parent=styles["Heading1"],
            fontName="Helvetica-Bold",
            fontSize=28,
            leading=32,
            textColor=colors.white,
            alignment=TA_LEFT,
            spaceAfter=10,
        )
    )
    styles.add(
        ParagraphStyle(
            name="AqionCoverBody",
            parent=styles["BodyText"],
            fontName="Helvetica",
            fontSize=11,
            leading=16,
            textColor=TEXT,
            spaceAfter=8,
        )
    )
    styles.add(
        ParagraphStyle(
            name="AqionCoverMeta",
            parent=styles["BodyText"],
            fontName="Helvetica-Bold",
            fontSize=8.5,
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
    canvas.setFillColor(colors.Color(5 / 255, 10 / 255, 24 / 255, alpha=0.68))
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
    canvas.setStrokeColor(colors.Color(99 / 255, 102 / 255, 241 / 255, alpha=0.15))
    step = 22 * mm
    x = 18 * mm
    while x < PAGE_WIDTH:
        canvas.line(x, 0, x, PAGE_HEIGHT)
        x += step
    y = 18 * mm
    while y < PAGE_HEIGHT:
        canvas.line(0, y, PAGE_WIDTH, y)
        y += step
    canvas.setFillColor(colors.Color(255, 255, 255, alpha=0))
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(SLATE)
    canvas.drawRightString(PAGE_WIDTH - 18 * mm, 10 * mm, f"{doc.page}")
    canvas.restoreState()


class BoxedParagraph:
    def __init__(self, title, body, width=78 * mm):
        self.title = title
        self.body = body
        self.width = width

    def to_table(self, styles):
        content = [
            [Paragraph(self.title, styles["CalloutTitle"])],
            [Paragraph(self.body, styles["CalloutBody"])],
        ]
        table = Table(content, colWidths=[self.width])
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
                    ("BOTTOMPADDING", (0, 1), (-1, 1), 10),
                ]
            )
        )
        return table


def bullets(items, styles):
    return [Paragraph(f"&bull; {item}", styles["AqionBullet"]) for item in items]


def two_col_callouts(left, right, styles):
    left_table = left.to_table(styles)
    right_table = right.to_table(styles)
    wrapper = Table([[left_table, right_table]], colWidths=[86 * mm, 86 * mm], hAlign="LEFT")
    wrapper.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0)]))
    return wrapper


def section_intro(kicker, title, intro, styles):
    story = [
        Paragraph(kicker, styles["SectionKicker"]),
        Paragraph(title, styles["SectionTitle"]),
        Paragraph(intro, styles["Body"]),
        Spacer(1, 3 * mm),
    ]
    return story


def stack_table(styles):
    data = [
        [
            Paragraph("<b>Critical layer</b>", styles["BodySmall"]),
            Paragraph("<b>Global standard</b>", styles["BodySmall"]),
            Paragraph("<b>UAE-compliant localized alternative</b>", styles["BodySmall"]),
            Paragraph("<b>Build-own rating and rationale</b>", styles["BodySmall"]),
            Paragraph("<b>Recommendation</b>", styles["BodySmall"]),
        ],
        [
            Paragraph("<b>Telephony / SIP / Voice</b>", styles["BodySmall"]),
            Paragraph("Twilio, Telnyx, Vonage, Plivo, Vapi", styles["BodySmall"]),
            Paragraph("e& / Etisalat or du Business SIP trunk with UAE numbering, licensed telecom rails, and UAE-hosted PBX or SBC.", styles["BodySmall"]),
            Paragraph("<b>Medium.</b> AqionVox can own the orchestration, recording, routing, and consent layers, but not the telecom license layer.", styles["BodySmall"]),
            Paragraph("Build the AI control plane above licensed UAE telephony.", styles["BodySmall"]),
        ],
        [
            Paragraph("<b>LLM API / Orchestration</b>", styles["BodySmall"]),
            Paragraph("OpenAI, Anthropic, Gemini, Azure OpenAI", styles["BodySmall"]),
            Paragraph("Core42 AI Cloud, Jais, Falcon family, Azure UAE, OCI UAE, or private UAE GPU clusters.", styles["BodySmall"]),
            Paragraph("<b>High.</b> Orchestration, routing, policy, RAG, evals, and tenant controls are defensible product IP.", styles["BodySmall"]),
            Paragraph("Own the orchestration layer now, localize model hosting progressively.", styles["BodySmall"]),
        ],
        [
            Paragraph("<b>STT / ASR</b>", styles["BodySmall"]),
            Paragraph("Whisper, Deepgram, AssemblyAI, Google Speech, Azure Speech", styles["BodySmall"]),
            Paragraph("Self-host faster-whisper, NVIDIA Riva, or UAE-hosted Arabic and bilingual ASR on sovereign compute.", styles["BodySmall"]),
            Paragraph("<b>Medium-High.</b> Hosting is straightforward, but Gulf Arabic quality needs labeled calls, diarization, and tuning loops.", styles["BodySmall"]),
            Paragraph("Start with UAE-hosted Whisper-grade ASR and build a proprietary Gulf dataset.", styles["BodySmall"]),
        ],
        [
            Paragraph("<b>TTS / Voice Synthesis</b>", styles["BodySmall"]),
            Paragraph("ElevenLabs, PlayHT, Azure Neural Voice, Google TTS", styles["BodySmall"]),
            Paragraph("UAE-hosted open or licensed TTS stack with controlled Arabic and English enterprise voices.", styles["BodySmall"]),
            Paragraph("<b>Medium.</b> Basic TTS is available; premium bilingual emotional quality and cloning governance are the hard parts.", styles["BodySmall"]),
            Paragraph("Use UAE-hosted TTS for regulated tenants and keep cloning heavily permissioned.", styles["BodySmall"]),
        ],
        [
            Paragraph("<b>Database / CRM</b>", styles["BodySmall"]),
            Paragraph("Salesforce, HubSpot, Postgres, MongoDB Atlas", styles["BodySmall"]),
            Paragraph("Salesforce Hyperforce UAE, Microsoft Dynamics on UAE Azure, Oracle OCI UAE, Zoho regional hosting, or self-hosted Postgres in UAE.", styles["BodySmall"]),
            Paragraph("<b>High for core data, Low for CRM.</b> Own memory, audit, consent, and workflow data; integrate with CRM rather than rebuilding it.", styles["BodySmall"]),
            Paragraph("Own regulated data infrastructure; integrate outward with residency-aware connectors.", styles["BodySmall"]),
        ],
    ]
    table = Table(
        data,
        colWidths=[28 * mm, 28 * mm, 48 * mm, 45 * mm, 28 * mm],
        repeatRows=1,
        hAlign="LEFT",
    )
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("BACKGROUND", (0, 1), (-1, -1), colors.white),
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


def sources_table(styles):
    rows = [
        ["UAE PDPL and Data Office", "Federal Decree-Law No. 45 of 2021 and official data-protection portals."],
        ["Telecom and outreach", "TDRA regulations, Internet guidelines, and UAE telemarketing and DNCR rules."],
        ["Investor access", "Hub71 Access Programme, Dubai Future District Fund, Dubai Angel Investors."],
        ["India structure", "Startup India DPIIT recognition guidance, KSUM seed support materials, RBI foreign investment rules."],
        ["Sovereign infrastructure", "Core42 sovereign cloud materials, AWS UAE Region, Microsoft UAE cloud, Oracle OCI region documentation."],
    ]
    data = [[Paragraph("<b>Source area</b>", styles["BodySmall"]), Paragraph("<b>Validation basis</b>", styles["BodySmall"])]]
    for left, right in rows:
        data.append([Paragraph(left, styles["BodySmall"]), Paragraph(right, styles["BodySmall"])])
    table = Table(data, colWidths=[45 * mm, 125 * mm], repeatRows=1, hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), NAVY_2),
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
    story = []

    story.extend(
        [
            Spacer(1, 28 * mm),
            Paragraph("AQIONLABS FZ-LLC", styles["CoverEyebrow"]),
            Spacer(1, 4 * mm),
            Paragraph("AqionVox UAE Investor and Sovereign AI Strategy Brief", styles["AqionCoverTitle"]),
            Paragraph(
                "Executive briefing for fundraising, GTM execution, corporate structure, and a phased transition to UAE-sovereign conversational AI infrastructure.",
                styles["AqionCoverBody"],
            ),
            Spacer(1, 120 * mm),
            Paragraph("Prepared May 2026 for founder review", styles["AqionCoverMeta"]),
            Paragraph("Brand palette anchored to AqionLabs navy #050A18 with indigo and cyan accents", styles["AqionCoverMeta"]),
            NextPageTemplate("body"),
            PageBreak(),
        ]
    )

    story.extend(
        section_intro(
            "TASK 1",
            "Investor traction should come from precision outreach, not broad social posting.",
            "For the next 45 days, AqionVox should behave like a UAE-regulated infrastructure company with a live product and a clear design-partner conversion plan. The pitch is strongest when framed around sovereign voice AI, compliance readiness, and a short path to paid pilots.",
            styles,
        )
    )
    story.extend(
        bullets(
            [
                "Instagram and organic content help founder legitimacy, but they are weak primary fundraising channels for pre-seed B2B infrastructure in the UAE.",
                "Hyper-targeted cold email and warm intros are the highest-yield channels because they create direct access to angels, family offices, seed funds, and corporate innovation leaders.",
                "Official routes like Hub71, Dubai Future District Fund, and angel networks matter as credibility amplifiers and ecosystem entry points, but they work best after the deck, data room, and design-partner story are already tight.",
                "Allocate 80 percent of executive focus to investor and design-partner outreach, 15 percent to formal ecosystem applications, and 5 percent to public proof-of-work content.",
            ],
            styles,
        )
    )
    story.append(Spacer(1, 4 * mm))
    story.append(
        two_col_callouts(
            BoxedParagraph(
                "45-day operating focus",
                "Build an 80-name investor CRM, send 15 to 20 highly personalized emails per day, secure 3 to 5 UAE design partners, and aim to convert meetings into a small SAFE or note syndicate before the end of June 2026.",
            ),
            BoxedParagraph(
                "Fundraising narrative",
                "AqionVox is not just another automation layer. The strongest story is a UAE-first AI voice stack with compliant telephony, bilingual orchestration, and a visible path from compliant MVP to sovereign deployment.",
            ),
            styles,
        )
    )
    story.append(Spacer(1, 6 * mm))
    story.append(Paragraph("High-converting cold email", styles["SubTitle"]))
    story.append(
        BoxedParagraph(
            "Email template",
            "Hi [Name], I am [Founder], founder of AQIONLABS FZ-LLC in RAKEZ, building AqionVox, a UAE-first conversational voice and WhatsApp automation platform for regulated businesses that need Arabic and English AI agents with TDRA-aligned telephony and UAE data residency controls.<br/><br/>The MVP dashboard is live, and we are opening a [amount] pre-seed to convert [number] UAE design partners across [sector] into paid pilots before [date].<br/><br/>Could I send you a 7-slide deck and 3-minute demo, or meet in Dubai or Abu Dhabi the week of [date] to discuss why this can become the sovereign voice-AI orchestration layer for the GCC?",
            width=172 * mm,
        ).to_table(styles)
    )

    story.append(PageBreak())
    story.extend(
        section_intro(
            "TASK 1",
            "A disciplined collateral stack increases conversion more than extra outreach volume.",
            "Investor meetings in the UAE move faster when the founder can immediately forward a clean deck, demo, compliance note, and structured data room. The absence of those materials usually creates drag even when interest is real.",
            styles,
        )
    )
    story.append(
        two_col_callouts(
            BoxedParagraph(
                "Core investor pack",
                "7-slide deck, 3-minute product demo, one-page compliance note, customer discovery summary, pricing model, and 18-month use-of-funds view.",
            ),
            BoxedParagraph(
                "Data room essentials",
                "Trade license, shareholder register, cap table, founder IDs, IP assignment documents, vendor map, security architecture, pilot proposal, and sample MSA or DPA.",
            ),
            styles,
        )
    )
    story.append(Spacer(1, 5 * mm))
    story.extend(
        bullets(
            [
                "The demo should show live workflow, bilingual orchestration, CRM handoff, consent handling, and analytics rather than abstract product claims.",
                "The compliance pack should make UAE PDPL, telephony routing, call-recording controls, and data-residency choices feel operational rather than aspirational.",
                "The founder should track outreach like a sales pipeline: investor stage, thesis fit, intro source, design-partner overlap, and next meeting date.",
            ],
            styles,
        )
    )

    story.append(PageBreak())
    story.extend(
        section_intro(
            "TASK 2",
            "India should support UAE execution, not compete with it.",
            "While the founder is in Kerala for 30 days, the safest move is to keep the UAE entity as the commercial anchor and use India only for ecosystem access, R and D, or hiring support. Investors get uneasy when IP, revenue, and equity logic are split across mirrored entities too early.",
            styles,
        )
    )
    story.extend(
        bullets(
            [
                "KSUM is useful for local network access, credibility, workspace, mentor introductions, and potentially grant pathways.",
                "A mirrored India operating startup is the wrong move for this phase because it can muddy IP ownership, revenue routing, and the investor cap-table story.",
                "A narrow India private limited subsidiary is viable if immediate hiring, payroll, or R and D contracting is needed.",
                "DPIIT or KSUM-linked benefits should be treated as optional upside only after counsel confirms that the chosen India entity is eligible and contract structure stays clean.",
            ],
            styles,
        )
    )
    story.append(Spacer(1, 4 * mm))
    story.append(
        two_col_callouts(
            BoxedParagraph(
                "Recommended structure",
                "Future investor-friendly UAE HoldCo above the existing RAKEZ operating company, with any India company restricted to services, engineering, or support. IP should live with the UAE fundraising entity, and India work product should assign back through formal intercompany agreements.",
            ),
            BoxedParagraph(
                "Funding friction to avoid",
                "Do not let the India entity own product IP, sign strategic contracts, or create a separate founder-equity story. Those are the main reasons cross-border early-stage funding gets delayed.",
            ),
            styles,
        )
    )

    story.append(PageBreak())
    story.extend(
        section_intro(
            "TASK 2",
            "The Kerala month should produce clarity, not structural sprawl.",
            "The highest-value output from the next 30 days is a clean entity decision, investor-ready documentation, and a disciplined handoff back to UAE execution.",
            styles,
        )
    )
    decision_rows = [
        ["KSUM community or profile registration", "Do now", "Low-risk ecosystem access if available without cap-table or IP confusion."],
        ["KSUM grant or seed application", "Defer", "Pursue only after India entity scope and IP assignment are legally clean."],
        ["New India private limited company", "Conditional", "Form only if R and D hiring or payroll cannot wait."],
        ["Mirrored India operating company", "Reject", "Creates unnecessary investor friction and ownership ambiguity."],
        ["DPIIT recognition", "Defer", "Useful only after entity structure is fixed and eligibility is confirmed."],
        ["UAE investor outreach", "Do now", "This remains the main operating priority during the Kerala month."],
    ]
    decision_data = [
        [
            Paragraph("<b>Decision area</b>", styles["BodySmall"]),
            Paragraph("<b>Status</b>", styles["BodySmall"]),
            Paragraph("<b>Why</b>", styles["BodySmall"]),
        ]
    ]
    for area, status, why in decision_rows:
        decision_data.append([Paragraph(area, styles["BodySmall"]), Paragraph(status, styles["BodySmall"]), Paragraph(why, styles["BodySmall"])])
    decision_table = Table(decision_data, colWidths=[63 * mm, 27 * mm, 90 * mm], repeatRows=1, hAlign="LEFT")
    decision_table.setStyle(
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
    story.append(decision_table)

    story.append(PageBreak())
    story.extend(
        section_intro(
            "TASK 3",
            "The product moat sits above telecom licensing and below enterprise trust.",
            "For a UAE-scale conversational voice platform, the technology strategy should be selective: buy the pieces that are commodity, localize the parts that affect sovereignty, and build the orchestration, audit, consent, and routing layers that become defensible enterprise software.",
            styles,
        )
    )
    story.append(stack_table(styles))

    story.append(PageBreak())
    story.extend(
        section_intro(
            "TASK 4",
            "A sovereign AI roadmap should move in controlled layers, not as a single leap.",
            "The right transition path is from compliant MVP, to UAE-hosted voice data plane, to sovereign retrieval and orchestration, and finally to local model and speech services for regulated enterprise deployments.",
            styles,
        )
    )
    phases = [
        ("Phase 0: Compliance foundation", "Classify audio, transcripts, CRM fields, embeddings, and logs. Add recording consent, outbound DNCR controls, subprocessors, retention rules, and a real audit trail."),
        ("Phase 1: UAE-compliant MVP", "Keep the dashboard and commercial workflow live, but route UAE customers through UAE-hosted application, storage, and database layers. Limit offshore model use to non-regulated tenants or contractually disclosed scenarios."),
        ("Phase 2: UAE-hosted voice data plane", "Deploy PBX or SBC and media services inside UAE infrastructure, then stream RTP into local ASR, orchestration, and TTS components with encrypted recording and key management."),
        ("Phase 3: Sovereign RAG and policy engine", "Localize embeddings, vector storage, document retrieval, redaction, action controls, and tenant-level prompt governance."),
        ("Phase 4: Sovereign STT and TTS", "Fine-tune Arabic and bilingual speech systems on consented regional call data, improve latency, diarization, code-switching, and enterprise voice governance."),
        ("Phase 5: Sovereign LLM deployment", "Run Jais, Falcon, or other open-weight stacks on Core42, Azure UAE, OCI UAE, or dedicated private GPU, with retrieval-first architecture and no-training-by-default controls."),
        ("Phase 6: Enterprise sovereign edition", "Package three delivery modes: UAE SaaS, dedicated tenant, and private-cloud or on-prem deployment for government, healthcare, finance, and large enterprise clients."),
    ]
    for title, body in phases:
        story.append(BoxedParagraph(title, body, width=172 * mm).to_table(styles))
        story.append(Spacer(1, 3 * mm))

    story.append(PageBreak())
    story.extend(
        section_intro(
            "EXECUTIVE CLOSE",
            "AqionVox should raise as the sovereign voice AI control layer for the GCC.",
            "The strongest investor thesis is not that the company has a nice dashboard. It is that UAE businesses increasingly want AI voice automation, but regulated sectors cannot stay dependent on opaque offshore voice stacks forever. AqionVox can become the layer that makes deployment commercially useful, locally compliant, and ultimately sovereign.",
            styles,
        )
    )
    story.append(
        BoxedParagraph(
            "What the next 45 days must achieve",
            "One investor-ready narrative, one clean entity story, three to five UAE design partners, and visible progress from compliant MVP to sovereign roadmap. That combination is materially more fundable than a broader but blurrier startup story.",
            width=172 * mm,
        ).to_table(styles)
    )
    story.append(Spacer(1, 8 * mm))
    story.append(Paragraph("Validation sources used in the underlying strategy research", styles["SubTitle"]))
    story.append(sources_table(styles))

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
        title="AqionVox UAE Strategy Brief",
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
