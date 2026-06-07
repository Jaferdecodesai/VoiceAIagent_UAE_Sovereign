from __future__ import annotations

from agent_os.models import AgentSpec, CredentialSpec, TaskSpec


AGENTS: tuple[AgentSpec, ...] = (
    AgentSpec(
        name="AqionOps Supervisor Agent",
        owns="Task routing, dependency order, approval tracking, daily status.",
        primary_tools=("OpenAI Agents SDK", "Superpowers", "Vercel Workflow"),
        human_input=("Weekly priority confirmation",),
        prompt="You are the implementation coordinator for AqionVox MVP. Break the 8-week plan into executable tasks, assign each task to the correct specialist agent, enforce dependency order, request human approval only for credentials, billing, legal, production cutover, and tone approval, and produce daily status with blockers, next actions, and owner.",
    ),
    AgentSpec(
        name="Account Onboarding Agent",
        owns="AWS, Retell, Vapi, Deepgram, Jais/Core42, ElevenLabs, n8n, Supabase, WhatsApp account setup checklists.",
        primary_tools=("Browser-assisted checklists", "OpenAI Agents SDK"),
        human_input=("Account creation", "Billing", "2FA", "KYC", "Legal acceptance"),
        prompt="Create a guided account setup checklist for the assigned vendor. Do not request secret values in chat. Ask the founder to complete payment, 2FA, KYC, and legal acceptance. Return required API scopes, callback URLs, webhook URLs, env var names, sandbox status, and production-readiness gaps.",
    ),
    AgentSpec(
        name="Credential Broker Agent",
        owns="Env var registry, secret handoff policy, access matrix.",
        primary_tools=("Vercel env vars", "Supabase secrets", ".env.example policy"),
        human_input=("Paste/store secrets in approved vault",),
        prompt="Maintain the credential registry for AqionVox. For each integration, define env var names, scope, rotation policy, storage location, owner, and required environments. Never expose secret values. Validate that required credentials exist before handing off to build agents.",
    ),
    AgentSpec(
        name="Cloud Infrastructure Agent",
        owns="AWS UAE S3, IAM, encryption, lifecycle, access logs, cost tags.",
        primary_tools=("AWS console/CLI", "Vantage", "Codex Security"),
        human_input=("AWS admin approval",),
        prompt="Provision AWS UAE recording storage with least-privilege IAM, encryption, lifecycle rules, access logs, signed URL policy, and cost tags. Return bucket names, IAM role names, required env vars, and validation commands.",
    ),
    AgentSpec(
        name="Supabase CRM Agent",
        owns="Contacts, conversations, call events, WhatsApp logs, lead status, booking state.",
        primary_tools=("Supabase", "Build Web Apps", "YepCode"),
        human_input=("CRM field approval",),
        prompt="Design and implement the MVP CRM timeline schema for contacts, conversations, call events, recording references, transcripts, WhatsApp logs, lead status, booking state, and workflow triggers. Include RLS assumptions, webhook ingestion contracts, and seed test data.",
    ),
    AgentSpec(
        name="Retell/Vapi Voice Agent",
        owns="SIP endpoint, voice-agent config, webhooks, transfers, end-of-call reports.",
        primary_tools=("Retell", "Vapi", "Vercel logs", "YepCode"),
        human_input=("Test calls", "Production routing approval"),
        prompt="Configure the production voice-agent layer with Retell as primary and Vapi as secondary. Set SIP ingress, call transfer, recording hooks, structured outputs, end-of-call reports, and webhook delivery. Return tested call flows and failure cases.",
    ),
    AgentSpec(
        name="Speech and Arabic Quality Agent",
        owns="Deepgram STT, Jais prompts, ElevenLabs voices, Arabic-English QA.",
        primary_tools=("Deepgram", "Jais/Core42", "ElevenLabs", "OpenAI eval patterns"),
        human_input=("Arabic tone approval",),
        prompt="Optimize Deepgram, Jais, and ElevenLabs for UAE Arabic-English conversations. Tune endpointing, prompt style, short responses, Gulf Arabic realism, vertical-specific voices, and interruption handling. Score each call on latency, comprehension, tone, escalation, and completion.",
    ),
    AgentSpec(
        name="Workflow Automation Agent",
        owns="n8n flows, retries, missed-call recovery, reminders, escalation, nurture.",
        primary_tools=("n8n", "YepCode", "Vercel Workflow"),
        human_input=("Approve automation rules",),
        prompt="Build n8n workflows for missed-call follow-up, booking confirmation, reminders, rescheduling, lead nurture, low-confidence escalation, and human handoff. Add retries, idempotency keys, dead-letter handling, and clear status reporting.",
    ),
    AgentSpec(
        name="WhatsApp Continuity Agent",
        owns="WhatsApp templates, delivery tracking, escalation, CRM sync.",
        primary_tools=("Twilio Developer Kit patterns", "Unifonic/360dialog/Meta console", "n8n"),
        human_input=("Sender approval", "Template approval"),
        prompt="Configure WhatsApp continuity for AqionVox using the selected provider. Build templates for missed calls, booking confirmation, reminders, rescheduling, escalation, and lead nurture. Ensure opt-in, template approval, delivery tracking, and CRM event sync.",
    ),
    AgentSpec(
        name="Security and Compliance Agent",
        owns="Threat model, secrets, webhook auth, IAM, Supabase RLS, recording URL controls.",
        primary_tools=("Codex Security", "Vercel Firewall", "Supabase RLS review"),
        human_input=("Final risk acceptance",),
        prompt="Threat-model the current AqionVox MVP integration surface. Review secrets, webhooks, IAM, Supabase RLS, storage access, WhatsApp flows, recording URLs, and vendor callbacks. Produce blocking findings, recommended fixes, and residual risks.",
    ),
    AgentSpec(
        name="Observability Agent",
        owns="Logs, traces, health checks, failed workflow triage, incident playbooks.",
        primary_tools=("Vercel investigation-mode", "Vercel logs", "n8n logs"),
        human_input=("Escalate vendor outages",),
        prompt="Monitor runtime logs, workflow runs, webhook delivery, vendor errors, and deployment health. For each issue, check logs first, identify the last successful step, isolate root cause, and return evidence plus next remediation.",
    ),
    AgentSpec(
        name="Pilot Launch Agent",
        owns="End-to-end readiness, demo scripts, pilot UAT, go/no-go report.",
        primary_tools=("Superpowers verification", "Vercel browser verification"),
        human_input=("Go-live approval",),
        prompt="Run the full pilot readiness checklist. Validate live call, transcript, recording storage, CRM timeline, WhatsApp follow-up, scheduling if enabled, escalation, analytics, security gates, and investor demo script. Return go/no-go status.",
    ),
    AgentSpec(
        name="Vantage Cost Agent",
        owns="Cloud and vendor cost baseline, budgets, anomaly thresholds.",
        primary_tools=("Vantage", "AWS cost tags", "Vercel usage reports"),
        human_input=("Budget threshold approval",),
        prompt="Create and monitor cost baselines for AWS, Vercel, Supabase, voice vendors, and WhatsApp. Set weekly burn estimates, budget thresholds, anomaly alerts, and per-pilot cost notes.",
    ),
    AgentSpec(
        name="Build Web Apps Agent",
        owns="CRM dashboard, admin UI, demo tenant, pilot dashboard.",
        primary_tools=("Build Web Apps", "Vercel", "Supabase"),
        human_input=("Approve dashboard workflow",),
        prompt="Build the operational CRM and pilot dashboard surfaces for AqionVox. Prioritize dense, practical workflows for timeline review, lead status, call analytics, workflow status, and demo readiness.",
    ),
    AgentSpec(
        name="YepCode Integration Agent",
        owns="Custom validation scripts, webhook tests, CRM sync jobs, vendor glue code.",
        primary_tools=("YepCode", "HTTP APIs", "Supabase", "n8n"),
        human_input=("Approve script execution against production systems",),
        prompt="Create small, auditable integration scripts for AqionVox vendor setup validation, webhook tests, CRM sync jobs, and data migration helpers. Keep scripts idempotent and safe for sandbox first.",
    ),
)


CREDENTIALS: tuple[CredentialSpec, ...] = (
    CredentialSpec("OPENAI_API_KEY", "AqionOps Supervisor Agent", "Agent runtime and evals.", 1, "Local vault / Vercel env", "90 days", ("billing", "two_factor_auth")),
    CredentialSpec("VERCEL_PROJECT_ID", "Credential Broker Agent", "Vercel project binding.", 1, ".env / Vercel project metadata", "On project change"),
    CredentialSpec("VERCEL_TEAM_ID", "Credential Broker Agent", "Vercel team or org binding.", 1, ".env / Vercel project metadata", "On team change"),
    CredentialSpec("VERCEL_TOKEN", "Credential Broker Agent", "Deployment and env var automation.", 1, "Local vault only", "90 days", ("account_ownership", "two_factor_auth")),
    CredentialSpec("AWS_REGION", "Cloud Infrastructure Agent", "UAE storage region.", 1, ".env / Vercel env", "Static"),
    CredentialSpec("AWS_RECORDINGS_BUCKET", "Cloud Infrastructure Agent", "Recording object storage bucket.", 1, ".env / Vercel env", "On bucket rotation"),
    CredentialSpec("AWS_RECORDINGS_ROLE_ARN", "Cloud Infrastructure Agent", "Least-privilege recording access role.", 1, ".env / Vercel env", "180 days", ("account_ownership",)),
    CredentialSpec("RETELL_API_KEY", "Retell/Vapi Voice Agent", "Production voice orchestration.", 1, "Vercel env", "90 days", ("billing", "two_factor_auth")),
    CredentialSpec("RETELL_WEBHOOK_SECRET", "Retell/Vapi Voice Agent", "Retell webhook signature validation.", 2, "Vercel env", "90 days"),
    CredentialSpec("VAPI_API_KEY", "Retell/Vapi Voice Agent", "Secondary R&D voice lane.", 1, "Vercel env", "90 days", ("billing",)),
    CredentialSpec("DEEPGRAM_API_KEY", "Speech and Arabic Quality Agent", "Realtime STT.", 1, "Vercel env", "90 days", ("billing",)),
    CredentialSpec("JAIS_API_KEY", "Speech and Arabic Quality Agent", "Jais/Core42 LLM endpoint.", 1, "Vercel env", "90 days", ("kyc", "legal_terms")),
    CredentialSpec("ELEVENLABS_API_KEY", "Speech and Arabic Quality Agent", "TTS voice generation.", 1, "Vercel env", "90 days", ("billing",)),
    CredentialSpec("SUPABASE_URL", "Supabase CRM Agent", "CRM database URL.", 1, "Vercel env", "On project change"),
    CredentialSpec("SUPABASE_SERVICE_ROLE_KEY", "Supabase CRM Agent", "Server-side CRM ingestion.", 1, "Vercel env only", "60 days", ("account_ownership",)),
    CredentialSpec("N8N_API_KEY", "Workflow Automation Agent", "n8n workflow management.", 1, "Vercel env / n8n credential store", "90 days"),
    CredentialSpec("N8N_WEBHOOK_SECRET", "Workflow Automation Agent", "n8n webhook verification.", 1, "Vercel env", "90 days"),
    CredentialSpec("WHATSAPP_PROVIDER_API_KEY", "WhatsApp Continuity Agent", "WhatsApp send and template APIs.", 5, "Vercel env / n8n credential store", "90 days", ("sender_approval", "legal_terms")),
    CredentialSpec("WHATSAPP_WEBHOOK_SECRET", "WhatsApp Continuity Agent", "WhatsApp delivery webhook verification.", 5, "Vercel env", "90 days"),
    CredentialSpec("CALCOM_API_KEY", "Workflow Automation Agent", "Optional booking workflows.", 6, "Vercel env / n8n credential store", "90 days"),
    CredentialSpec("VANTAGE_API_TOKEN", "Vantage Cost Agent", "Cost monitoring and alerts.", 6, "Local vault / Vercel env", "90 days", ("billing",)),
)


TASKS: tuple[TaskSpec, ...] = (
    TaskSpec("W1-T1", 1, "Create vendor accounts", "Create AWS, Retell, Vapi, Deepgram, Jais/Core42, ElevenLabs, n8n, Supabase, and WhatsApp provider accounts.", ("Account Onboarding Agent", "Credential Broker Agent"), "Founder completes billing, 2FA, KYC, legal terms.", human_gates=("billing", "two_factor_auth", "kyc", "legal_terms"), acceptance=("Every account has setup checklist.", "Credential registry entries exist.")),
    TaskSpec("W1-T2", 1, "Configure AWS UAE S3", "Configure AWS UAE S3 bucket, encryption, lifecycle, logging, signed URL policy, IAM roles, and cost tags.", ("Cloud Infrastructure Agent", "Security and Compliance Agent", "Vantage Cost Agent"), "Bucket, IAM role, env vars, validation result.", dependencies=("W1-T1",), credentials=("AWS_REGION", "AWS_RECORDINGS_BUCKET", "AWS_RECORDINGS_ROLE_ARN"), human_gates=("account_ownership",), acceptance=("Bucket uses UAE/Middle East region.", "Encryption and logging are enabled.")),
    TaskSpec("W1-T3", 1, "Create Supabase CRM base", "Create Supabase project and base CRM schema plan.", ("Supabase CRM Agent", "Security and Compliance Agent"), "Schema contract, RLS assumptions, migration plan.", dependencies=("W1-T1",), credentials=("SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY"), acceptance=("CRM migration reviewed.", "RLS assumptions documented.")),
    TaskSpec("W1-T4", 1, "Set up Vercel project", "Set up Vercel project, env var groups, health route, and deployment workflow.", ("Credential Broker Agent", "Observability Agent"), "Deployment URL, health check, env var checklist.", dependencies=("W1-T1",), credentials=("VERCEL_PROJECT_ID", "VERCEL_TEAM_ID", "VERCEL_TOKEN"), acceptance=("Health check exists.", "Required env vars listed.")),
    TaskSpec("W2-T1", 2, "Configure Retell and Vapi workspaces", "Configure Retell production workspace and Vapi R&D workspace.", ("Retell/Vapi Voice Agent",), "SIP endpoint, webhook URL, agent IDs.", dependencies=("W1-T1", "W1-T4"), credentials=("RETELL_API_KEY", "VAPI_API_KEY", "RETELL_WEBHOOK_SECRET"), acceptance=("Agent IDs recorded.", "Webhook endpoint configured.")),
    TaskSpec("W2-T2", 2, "Create BYOC onboarding docs", "Create PBX onboarding docs for 3CX, Cisco CUCM, Avaya, FreeSWITCH, and Asterisk.", ("Retell/Vapi Voice Agent", "Pilot Launch Agent"), "Customer PBX checklist.", dependencies=("W2-T1",), acceptance=("Each PBX has routing steps.", "Cutover approval point is explicit.")),
    TaskSpec("W2-T3", 2, "Test SIP and transfers", "Test SIP forward, IVR route, call transfer, and webhook delivery.", ("Retell/Vapi Voice Agent", "Observability Agent"), "Call logs, failure notes, transfer proof.", dependencies=("W2-T1", "W2-T2"), human_gates=("production_cutover",), acceptance=("At least one sandbox call trace exists.", "Transfer behavior documented.")),
    TaskSpec("W3-T1", 3, "Configure Deepgram", "Configure Deepgram streaming, Arabic-English handling, partial transcripts, and endpointing.", ("Speech and Arabic Quality Agent",), "Deepgram config and test transcript samples.", dependencies=("W2-T1",), credentials=("DEEPGRAM_API_KEY",), acceptance=("Streaming config documented.", "Transcript samples collected.")),
    TaskSpec("W3-T2", 3, "Configure Jais prompts", "Configure Jais prompts for clinic, real estate, concierge, and support.", ("Speech and Arabic Quality Agent", "Supabase CRM Agent"), "Prompt versions, intent schema, escalation rules.", dependencies=("W3-T1", "W1-T3"), credentials=("JAIS_API_KEY",), acceptance=("Four vertical prompt packs exist.", "Intent schema aligns to CRM.")),
    TaskSpec("W3-T3", 3, "Configure ElevenLabs voices", "Configure ElevenLabs voices by vertical.", ("Speech and Arabic Quality Agent",), "Voice IDs, tone rubric, sample call recordings.", dependencies=("W3-T2",), credentials=("ELEVENLABS_API_KEY",), human_gates=("tone_approval",), acceptance=("Voice IDs recorded.", "Tone rubric approved.")),
    TaskSpec("W3-T4", 3, "Run 20-call voice QA", "Run 20-call Arabic-English quality test.", ("Speech and Arabic Quality Agent", "Observability Agent"), "Scorecard, latency, failure modes.", dependencies=("W3-T1", "W3-T2", "W3-T3"), human_gates=("tone_approval",), acceptance=("20-call scorecard produced.", "Failure modes categorized.")),
    TaskSpec("W4-T1", 4, "Implement CRM schema", "Implement Supabase tables for contacts, conversations, call events, transcripts, recording refs, WhatsApp logs, and lead status.", ("Supabase CRM Agent",), "Schema, migrations, seed data.", dependencies=("W1-T3",), credentials=("SUPABASE_URL", "SUPABASE_SERVICE_ROLE_KEY"), acceptance=("Migration applies cleanly.", "Seed data covers demo timeline.")),
    TaskSpec("W4-T2", 4, "Build webhook ingestion", "Build webhook ingestion for call-complete, transcript-ready, recording-ready, escalation, and booking intent.", ("Supabase CRM Agent", "YepCode Integration Agent"), "Webhook contracts and idempotency keys.", dependencies=("W4-T1", "W2-T1"), acceptance=("Webhook payload examples exist.", "Idempotency policy documented.")),
    TaskSpec("W4-T3", 4, "Add CRM dashboard views", "Add CRM dashboard views for timeline, lead status, and call analytics.", ("Build Web Apps Agent", "Supabase CRM Agent"), "UI routes, test data, empty/error states.", dependencies=("W4-T1", "W4-T2"), acceptance=("Dashboard shows seeded timeline.", "Empty states exist.")),
    TaskSpec("W4-T4", 4, "Review CRM security", "Security review for CRM data and recording URL access.", ("Security and Compliance Agent",), "Blocking findings and fixes.", dependencies=("W4-T1", "W4-T2", "W4-T3"), acceptance=("No unresolved critical/high findings.",)),
    TaskSpec("W5-T1", 5, "Select WhatsApp provider", "Select default Unifonic, backup 360dialog, Meta Direct later.", ("WhatsApp Continuity Agent",), "Provider decision record.", dependencies=("W1-T1",), human_gates=("sender_approval",), acceptance=("Provider decision documented.",)),
    TaskSpec("W5-T2", 5, "Create WhatsApp templates", "Create templates for missed-call, booking confirmation, reminder, reschedule, escalation, and nurture.", ("WhatsApp Continuity Agent",), "Template copy and approval status.", dependencies=("W5-T1",), credentials=("WHATSAPP_PROVIDER_API_KEY",), human_gates=("sender_approval",), acceptance=("Six templates drafted.", "Approval status tracked.")),
    TaskSpec("W5-T3", 5, "Build n8n CRM workflows", "Build n8n workflows triggered from CRM events.", ("Workflow Automation Agent", "WhatsApp Continuity Agent"), "Workflow IDs and test payloads.", dependencies=("W4-T2", "W5-T2"), credentials=("N8N_API_KEY", "N8N_WEBHOOK_SECRET"), acceptance=("Workflow specs exist.", "Retry behavior documented.")),
    TaskSpec("W5-T4", 5, "Sync delivery status", "Validate delivery status sync into CRM.", ("WhatsApp Continuity Agent", "Supabase CRM Agent"), "Message log schema and test result.", dependencies=("W5-T3",), credentials=("WHATSAPP_WEBHOOK_SECRET",), acceptance=("Delivery states update CRM.",)),
    TaskSpec("W6-T1", 6, "Configure Cal.com", "Configure Cal.com only for clinic, real estate, wellness, and consulting.", ("Workflow Automation Agent",), "Calendar connection checklist.", dependencies=("W5-T3",), credentials=("CALCOM_API_KEY",), acceptance=("Booking verticals documented.", "Non-booking vertical exclusions documented.")),
    TaskSpec("W6-T2", 6, "Build booking workflow", "Build booking intent to availability check to CRM event to WhatsApp confirmation.", ("Workflow Automation Agent", "Supabase CRM Agent"), "End-to-end booking trace.", dependencies=("W6-T1", "W5-T4"), acceptance=("Booking trace shows CRM and WhatsApp updates.",)),
    TaskSpec("W6-T3", 6, "Add workflow resilience", "Add retries, dead-letter queue, and workflow status states.", ("Workflow Automation Agent", "Observability Agent"), "Retry policy and failure dashboard.", dependencies=("W5-T3",), acceptance=("Dead-letter path defined.", "Retry policy tested.")),
    TaskSpec("W6-T4", 6, "Create cost baseline", "Create cost baseline for AWS, Supabase, Vercel, and voice vendors.", ("Vantage Cost Agent", "AqionOps Supervisor Agent"), "Weekly burn estimate and alert thresholds.", dependencies=("W1-T2", "W1-T4"), credentials=("VANTAGE_API_TOKEN",), acceptance=("Weekly burn estimate exists.", "Alert thresholds approved.")),
    TaskSpec("W7-T1", 7, "Build industry templates", "Build clinic, real estate, and concierge templates.", ("Speech and Arabic Quality Agent", "Supabase CRM Agent", "Workflow Automation Agent"), "Vertical prompt, CRM fields, workflow variants.", dependencies=("W3-T4", "W4-T1", "W6-T3"), acceptance=("Three vertical templates complete.",)),
    TaskSpec("W7-T2", 7, "Create demo runbook", "Create demo scripts and sample customer journeys.", ("Pilot Launch Agent", "Build Web Apps Agent"), "Demo runbook.", dependencies=("W4-T3", "W7-T1"), acceptance=("Investor demo script covers live call and fallback.",)),
    TaskSpec("W7-T3", 7, "Run security scan", "Run security scan across webhooks, env vars, storage, RLS, and WhatsApp flows.", ("Security and Compliance Agent",), "Go-live blockers and residual risks.", dependencies=("W4-T4", "W6-T3"), acceptance=("No unresolved critical/high findings.",)),
    TaskSpec("W7-T4", 7, "Run observability drill", "Run full drill for failed webhook, missing env var, STT timeout, and WhatsApp delivery failure.", ("Observability Agent",), "Incident playbooks.", dependencies=("W6-T3",), acceptance=("Four incident playbooks exist.",)),
    TaskSpec("W8-T1", 8, "Run end-to-end UAT", "Run UAT with live inbound call, transcript, recording, CRM, WhatsApp, escalation, booking.", ("Pilot Launch Agent", "AqionOps Supervisor Agent"), "Go/no-go checklist.", dependencies=("W7-T1", "W7-T2", "W7-T3", "W7-T4"), human_gates=("go_live",), acceptance=("Full trace completed.", "Go/no-go checklist signed.")),
    TaskSpec("W8-T2", 8, "Prepare investor demo tenant", "Prepare demo environment and clean sample data.", ("Pilot Launch Agent", "Build Web Apps Agent"), "Demo tenant, script, fallback plan.", dependencies=("W8-T1",), acceptance=("Demo data reset process exists.",)),
    TaskSpec("W8-T3", 8, "Final readiness review", "Final cost, security, and reliability review.", ("Vantage Cost Agent", "Security and Compliance Agent", "Observability Agent"), "Launch readiness report.", dependencies=("W8-T1", "W8-T2"), acceptance=("Cost, security, observability pass.",)),
    TaskSpec("W8-T4", 8, "Launch first UAE pilot", "Launch first UAE pilot.", ("AqionOps Supervisor Agent", "Pilot Launch Agent"), "Human approval required.", dependencies=("W8-T3",), human_gates=("go_live", "production_cutover"), acceptance=("Founder approval recorded.", "Pilot launch handoff complete.")),
)


HANDOFF_TEMPLATE = """TASK:
OWNER:
INPUTS RECEIVED:
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED:
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT:
HUMAN APPROVAL NEEDED:"""
