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
from reportlab.platypus import BaseDocTemplate, Frame, NextPageTemplate, PageBreak, PageTemplate, Paragraph, Spacer, Table, TableStyle


ROOT = Path(__file__).resolve().parents[1]
REPORT_MD = ROOT / "vendor_onboarding" / "AqionVox_Vendor_Strategy_Brief.md"
REPORT_CSV = ROOT / "vendor_onboarding" / "AqionVox_Vendor_Strategy_Brief.csv"
REPORT_PDF = ROOT / "output" / "pdf" / "AqionVox_Vendor_Strategy_Brief.pdf"

NAVY = colors.HexColor("#050A18")
INK = colors.HexColor("#102033")
MUTED = colors.HexColor("#5C677D")
CYAN = colors.HexColor("#22D3EE")
INDIGO = colors.HexColor("#4F46E5")
PANEL = colors.HexColor("#F7FAFC")
LINE = colors.HexColor("#D8E1EA")


@dataclass(frozen=True)
class VendorBrief:
    vendor: str
    mvp_layer: str
    why_used: str
    alternatives: str
    self_hosting: str
    recommendation: str


VENDORS = [
    VendorBrief(
        "OpenAI Platform",
        "Agent implementation operating system, supervisor agents, evals, and internal automation.",
        "Used to coordinate implementation work, not as the default production call LLM. It accelerates vendor onboarding, handoff generation, QA review, security review, and tool-calling workflows while Jais remains the UAE-aligned conversational engine.",
        "LangGraph, CrewAI, AutoGen, Semantic Kernel, Google ADK, custom Python orchestrator, or direct model APIs through OpenRouter/Together/Anthropic.",
        "Self-host the orchestration layer with LangGraph or a custom worker queue; pair it with vLLM/Ollama on UAE compute for local models. This is feasible later, but slower than using OpenAI for implementation automation now.",
        "Keep for internal agents and implementation velocity. Do not position it as the sovereign production LLM.",
    ),
    VendorBrief(
        "AWS UAE S3",
        "Recording/transcript object storage and signed URL references.",
        "Used because recordings and transcripts need private, encrypted, region-specific object storage. AWS Europe (Frankfurt) is appropriate for a fast MVP when configured with KMS, lifecycle, access logs, private buckets, and least-privilege runtime roles.",
        "Azure UAE Blob Storage, Oracle OCI UAE Object Storage, Core42 sovereign cloud storage, Google Cloud region alternatives where acceptable, or Supabase Storage for low-risk demos.",
        "MinIO or Ceph on UAE-hosted VMs/Kubernetes. Viable for sovereignty, but needs backup, replication, lifecycle, IAM, observability, and operational ownership.",
        "Use AWS UAE S3 for MVP storage with hardened policy; migrate regulated enterprise tenants to Core42/Azure/OCI/self-hosted storage if required.",
    ),
    VendorBrief(
        "Vercel",
        "Web/API control plane for webhook endpoints, dashboard deployment, environment variables, preview deployments, and logs.",
        "Used to ship the MVP control plane quickly: Retell/Vapi/WhatsApp/Cal.com/n8n callbacks need public HTTPS endpoints, and investors need a stable demo dashboard. Vercel also simplifies environment variable management and deployment previews.",
        "AWS Lambda/API Gateway, AWS App Runner, Cloudflare Workers/Pages, Render, Railway, Fly.io, Azure App Service, or a VPS with Nginx.",
        "Self-host Next.js or FastAPI on AWS UAE ECS/App Runner/EC2, Azure UAE App Service, Core42, or Kubernetes. Gives control and residency, but increases DevOps load.",
        "Use Vercel for fast GTM and demos; move webhook/API workloads to UAE-hosted infrastructure for sovereign enterprise deployments.",
    ),
    VendorBrief(
        "Retell AI",
        "Primary voice orchestration, SIP ingress, transfers, call events, recordings hooks, and production call control.",
        "Used because the MVP needs stable phone-call orchestration faster than building media infrastructure. Retell is the production-oriented layer for SIP/BYOC routing, interruption handling, call lifecycle events, and transfer flows.",
        "Vapi, Bland AI, Twilio ConversationRelay/Media Streams, SignalWire, LiveKit Agents, or custom telephony built around FreeSWITCH/Asterisk.",
        "FreeSWITCH or Asterisk for SIP/media, plus LiveKit/Pipecat for realtime agent media, plus custom interruption, transfer, recording, webhook, and observability logic.",
        "Use Retell as production MVP default. Treat self-hosted telephony as a Phase 2/3 sovereignty project.",
    ),
    VendorBrief(
        "Vapi",
        "Secondary R&D voice-agent lane and rapid tool-calling experiments.",
        "Used as a fast experimentation surface for assistant behavior, tool calls, webhook handling, and alternate voice-agent flows without risking the production Retell path.",
        "Retell, Bland AI, LiveKit Agents, Pipecat, Twilio media stack, SignalWire, or custom WebRTC/SIP orchestration.",
        "Same path as Retell replacement: Asterisk/FreeSWITCH, LiveKit or Pipecat, custom state engine, and self-hosted STT/LLM/TTS adapters.",
        "Keep Vapi as an R&D sandbox only unless Retell becomes blocked or cost/performance requires switching.",
    ),
    VendorBrief(
        "Deepgram",
        "Realtime speech-to-text for Arabic-English conversations.",
        "Used because the MVP needs low-latency streaming transcription, endpointing, partial transcripts, noise handling, and bilingual behavior. This is a major determinant of conversational quality.",
        "Azure Speech, Google Speech-to-Text, AssemblyAI, Speechmatics, OpenAI transcription, or AWS Transcribe where language/latency is acceptable.",
        "faster-whisper, WhisperX, NVIDIA Riva, Vosk, or NeMo ASR on UAE GPU/CPU infrastructure. This gives residency but requires tuning, diarization, noise testing, scaling, and QA data.",
        "Use Deepgram for fast pilot quality; build a self-hosted Whisper/Riva benchmark in parallel once real Gulf Arabic samples exist.",
    ),
    VendorBrief(
        "Jais/Core42",
        "Arabic-first LLM reasoning, intent routing, escalation decisions, and UAE-aligned AI positioning.",
        "Used because it supports the UAE narrative and Arabic-first positioning. Jais/Core42 also creates a credible migration path toward sovereign AI infrastructure.",
        "Falcon, Llama, Qwen, Mistral, OpenAI, Anthropic, Gemini, Azure OpenAI UAE where available, or Core42 Compass multi-model access.",
        "Deploy Jais/Falcon/Llama/Mistral via vLLM/TGI on Core42, AWS UAE, Azure UAE, OCI UAE, or private UAE GPUs. Requires GPU ops, prompt safety, evals, autoscaling, and monitoring.",
        "Use Jais when access is available; keep an abstraction layer so the LLM can switch between Jais, OpenAI fallback, and self-hosted vLLM.",
    ),
    VendorBrief(
        "ElevenLabs",
        "Text-to-speech for premium Arabic/English voice output.",
        "Used because caller perception depends heavily on natural voice, latency, and emotional tone. ElevenLabs is useful for investor demos and premium UAE verticals such as hospitality, real estate, and clinics.",
        "Azure Neural TTS, Google TTS, Amazon Polly, PlayHT, Cartesia, Deepgram TTS, Resemble AI, or regional voice providers.",
        "Piper, Coqui XTTS, StyleTTS2, OpenVoice, or licensed on-prem speech synthesis on UAE GPUs/CPUs. Self-hosting is possible but premium bilingual tone and low latency require significant tuning.",
        "Use ElevenLabs for demo/pilot quality; evaluate Azure/Deepgram/self-hosted voices for regulated tenants.",
    ),
    VendorBrief(
        "Supabase",
        "CRM timeline database, call events, transcripts, recording references, WhatsApp logs, workflow state, and dashboard data.",
        "Used because it gives managed Postgres, API access, RLS, auth-adjacent tooling, and fast schema iteration. The MVP needs a relational CRM memory layer more than a generic CRM.",
        "AWS RDS/Postgres, Neon, Firebase, MongoDB Atlas, Hasura, PlanetScale, Airtable for demos, HubSpot/Salesforce for external CRM integration.",
        "Postgres + PostgREST + GoTrue/Keycloak + pg_cron + backups on UAE infrastructure. This is the natural sovereign path but needs database operations and security ownership.",
        "Use Supabase for MVP speed with strict service-role handling and RLS; plan a self-hosted Postgres migration path for enterprise sovereignty.",
    ),
    VendorBrief(
        "n8n",
        "Workflow automation for missed calls, WhatsApp follow-up, reminders, escalation, booking confirmations, and retry/dead-letter behavior.",
        "Used because visual workflows let the team iterate business automation without rebuilding backend code for every customer journey. It is also self-hostable later.",
        "Make, Zapier, Pipedream, Temporal, Trigger.dev, Windmill, Prefect, Airflow, or custom queue workers.",
        "Self-host n8n, Temporal, Windmill, or a custom worker system on UAE infrastructure. Self-hosting is practical, but credential security, patching, backups, and execution isolation are mandatory.",
        "Use n8n for MVP workflow speed; self-host or replace with Temporal/custom workers when workflows become mission-critical.",
    ),
    VendorBrief(
        "WhatsApp Provider",
        "Post-call continuity, delivery status, missed-call recovery, confirmations, reminders, escalation, and lead nurture.",
        "Used because UAE customers expect WhatsApp continuity. Voice alone is insufficient; the moat is call memory plus messaging follow-up plus workflow automation.",
        "Unifonic, 360dialog, Meta Cloud API direct, Twilio WhatsApp, Infobip, MessageBird, WATI, Respond.io, or Gupshup.",
        "The official WhatsApp network cannot be self-hosted. AqionVox can self-host the orchestration, consent, template registry, audit logs, and webhook processor, but must use Meta/BSP rails.",
        "Default to Unifonic for GCC fit, keep 360dialog as backup, and use Meta Direct later if the team can absorb operational complexity.",
    ),
    VendorBrief(
        "Cal.com",
        "Optional appointment scheduling for booking-led verticals.",
        "Used only where booking is central: clinics, real estate, wellness, consulting. It should not become a mandatory dependency for support, logistics, banking, or general concierge flows.",
        "Calendly, Cronofy, Google Calendar API, Microsoft Graph Calendar, SavvyCal, Acuity, Setmore, or custom scheduling logic.",
        "Self-host Cal.com or build a simple availability/booking service backed by Postgres and calendar APIs. Self-hosting is feasible and aligns with sovereignty if scheduling becomes core.",
        "Use Cal.com for booking-led pilots only; keep it modular behind a scheduling adapter.",
    ),
    VendorBrief(
        "Vantage",
        "Cost monitoring, budget alerts, vendor/cloud spend visibility, and anomaly reporting.",
        "Used so the founder can understand burn across voice orchestration, STT, TTS, hosting, database, storage, WhatsApp, and AI usage before pilot costs drift.",
        "AWS Cost Explorer/Budgets, Azure Cost Management, GCP Billing, CloudHealth, Finout, Kubecost/OpenCost, CloudZero, or custom billing dashboards.",
        "OpenCost/Kubecost for Kubernetes plus Prometheus/Grafana and custom vendor-usage ingestion. Fully self-hosted FinOps is possible but incomplete for SaaS API spend unless usage is pulled from each vendor.",
        "Use Vantage or native cloud budgets for pilot governance; add self-hosted usage metering inside AqionVox for per-customer profitability.",
    ),
]

SOURCES = [
    "OpenAI Agents SDK: https://platform.openai.com/docs/guides/agents-sdk",
    "Retell webhooks/SIP docs: https://docs.retellai.com/features/webhook-overview and https://docs.retellai.com/build/telephony/sip-headers",
    "Vapi server URL docs: https://vapi.mintlify.app/server-url",
    "Deepgram streaming docs: https://developers.deepgram.com/docs/live-streaming-audio",
    "ElevenLabs streaming TTS docs: https://elevenlabs.io/docs/api-reference/text-to-speech/stream",
    "Core42/Jais positioning: https://www.core42.ai/",
    "Supabase API keys/RLS docs: https://supabase.com/docs/guides/getting-started/api-keys and https://supabase-supabase.mintlify.app/security/row-level-security",
    "n8n API docs: https://docs.n8n.io/api/",
    "AWS UAE region: https://aws.amazon.com/blogs/aws/now-open-aws-region-in-the-united-arab-emirates-uae/",
    "Vercel environment variables: https://examples.vercel.com/kb/guide/how-to-add-vercel-environment-variables",
    "Cal.com API/self-hosting docs: https://cal.com/docs and https://cal.com/docs/self-hosting",
    "WhatsApp BSP references: https://www.unifonic.com/en/channels/whatsapp and https://docs.360dialog.com/",
    "Vantage API/budgets docs: https://docs.vantage.sh/api and https://docs.vantage.sh/budgets/",
]


def styles():
    base = getSampleStyleSheet()
    return {
        "cover_kicker": ParagraphStyle("cover_kicker", parent=base["Normal"], fontName="Helvetica-Bold", fontSize=10, leading=13, textColor=CYAN, alignment=TA_CENTER),
        "cover_title": ParagraphStyle("cover_title", parent=base["Title"], fontName="Helvetica-Bold", fontSize=26, leading=31, textColor=colors.white, alignment=TA_CENTER, spaceAfter=10),
        "cover_meta": ParagraphStyle("cover_meta", parent=base["Normal"], fontName="Helvetica", fontSize=9, leading=13, textColor=colors.HexColor("#B6C4D6"), alignment=TA_CENTER),
        "h1": ParagraphStyle("h1", parent=base["Heading1"], fontName="Helvetica-Bold", fontSize=16, leading=20, textColor=NAVY, spaceAfter=8),
        "body": ParagraphStyle("body", parent=base["BodyText"], fontName="Helvetica", fontSize=8, leading=10.3, textColor=INK),
        "small": ParagraphStyle("small", parent=base["BodyText"], fontName="Helvetica", fontSize=6.3, leading=7.8, textColor=INK),
        "head": ParagraphStyle("head", parent=base["BodyText"], fontName="Helvetica-Bold", fontSize=7, leading=8.5, textColor=colors.white),
        "source": ParagraphStyle("source", parent=base["BodyText"], fontName="Helvetica", fontSize=6.8, leading=8.8, textColor=MUTED),
    }


def p(text: str, style: ParagraphStyle) -> Paragraph:
    return Paragraph(escape(text).replace("; ", ";<br/>"), style)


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
    canvas.drawString(10 * mm, height - 6.5 * mm, "AQIONVOX VENDOR STRATEGY BRIEF")
    canvas.drawRightString(width - 10 * mm, height - 6.5 * mm, f"Page {doc.page}")
    canvas.restoreState()


def make_table(st):
    data = [[p("Vendor", st["head"]), p("MVP layer", st["head"]), p("Why used", st["head"]), p("Alternatives", st["head"]), p("Self-hosting option", st["head"]), p("Recommendation", st["head"])]]
    for vendor in VENDORS:
        data.append([
            p(vendor.vendor, st["small"]),
            p(vendor.mvp_layer, st["small"]),
            p(vendor.why_used, st["small"]),
            p(vendor.alternatives, st["small"]),
            p(vendor.self_hosting, st["small"]),
            p(vendor.recommendation, st["small"]),
        ])
    table = Table(data, colWidths=[28 * mm, 45 * mm, 56 * mm, 50 * mm, 55 * mm, 41 * mm], repeatRows=1)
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


def build_pdf() -> None:
    REPORT_PDF.parent.mkdir(parents=True, exist_ok=True)
    st = styles()
    doc = BaseDocTemplate(str(REPORT_PDF), pagesize=landscape(A4), rightMargin=10 * mm, leftMargin=10 * mm, topMargin=15 * mm, bottomMargin=10 * mm)
    landscape_frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id="landscape")
    cover_frame = Frame(15 * mm, 15 * mm, A4[0] - 30 * mm, A4[1] - 30 * mm, id="cover")
    doc.addPageTemplates([
        PageTemplate(id="Cover", pagesize=A4, frames=[cover_frame], onPage=cover_page),
        PageTemplate(id="Landscape", pagesize=landscape(A4), frames=[landscape_frame], onPage=page_bg),
    ])
    story = [
        Spacer(1, 74 * mm),
        Paragraph("MVP ARCHITECTURE DOCUMENT", st["cover_kicker"]),
        Paragraph("AqionVox Vendor Strategy Brief", st["cover_title"]),
        Paragraph("Why each vendor is used, credible alternatives, and self-hosting paths", st["cover_meta"]),
        Spacer(1, 72 * mm),
        Paragraph(f"Prepared {date.today().isoformat()} | Fast GTM now, sovereign migration later", st["cover_meta"]),
        NextPageTemplate("Landscape"),
        PageBreak(),
        Paragraph("Vendor Strategy Matrix", st["h1"]),
        p(
            "The MVP deliberately uses managed vendors where they remove deployment risk, latency risk, or operational complexity. Self-hosting is treated as a migration path, not a Week 1 requirement.",
            st["body"],
        ),
        Spacer(1, 3 * mm),
        make_table(st),
        PageBreak(),
        Paragraph("Source Notes", st["h1"]),
    ]
    for source in SOURCES:
        story.append(p(source, st["source"]))
        story.append(Spacer(1, 1.2 * mm))
    doc.build(story)


def build_markdown() -> None:
    REPORT_MD.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        "# AqionVox Vendor Strategy Brief",
        "",
        f"Prepared: {date.today().isoformat()}",
        "",
        "| Vendor | MVP layer | Why used | Alternatives | Self-hosting option | Recommendation |",
        "|---|---|---|---|---|---|",
    ]
    for vendor in VENDORS:
        lines.append(f"| {vendor.vendor} | {vendor.mvp_layer} | {vendor.why_used} | {vendor.alternatives} | {vendor.self_hosting} | {vendor.recommendation} |")
    lines.extend(["", "## Source Notes", ""])
    lines.extend(f"- {source}" for source in SOURCES)
    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def build_csv() -> None:
    REPORT_CSV.parent.mkdir(parents=True, exist_ok=True)
    with REPORT_CSV.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["vendor", "mvp_layer", "why_used", "alternatives", "self_hosting_option", "recommendation"])
        for vendor in VENDORS:
            writer.writerow([vendor.vendor, vendor.mvp_layer, vendor.why_used, vendor.alternatives, vendor.self_hosting, vendor.recommendation])


def main() -> None:
    build_markdown()
    build_csv()
    build_pdf()
    print(REPORT_MD)
    print(REPORT_CSV)
    print(REPORT_PDF)


if __name__ == "__main__":
    main()
