from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(frozen=True)
class VendorAccountChecklist:
    vendor: str
    owner_agent: str
    signup_url: str
    docs_url: str
    purpose: str
    plan_or_region: str
    human_steps: tuple[str, ...]
    env_vars: tuple[str, ...]
    api_scopes_or_permissions: tuple[str, ...]
    webhook_or_callback_urls: tuple[str, ...] = ()
    validation_checks: tuple[str, ...] = ()
    blockers: tuple[str, ...] = ()
    notes: tuple[str, ...] = field(default_factory=tuple)


VENDOR_ACCOUNTS: tuple[VendorAccountChecklist, ...] = (
    VendorAccountChecklist(
        vendor="OpenAI Platform",
        owner_agent="AqionOps Supervisor Agent",
        signup_url="https://platform.openai.com/",
        docs_url="https://developers.openai.com/api/docs/guides/agents",
        purpose="Agent runtime, supervisor orchestration, evals, and future Agents SDK service.",
        plan_or_region="Standard platform account; billing enabled.",
        human_steps=("Create/own account", "Enable billing", "Complete 2FA if prompted", "Generate project-scoped API key"),
        env_vars=("OPENAI_API_KEY", "AQION_AGENT_MODEL"),
        api_scopes_or_permissions=("Model access for selected agent model", "Access to Agents SDK-compatible APIs"),
        validation_checks=("Run `python3 -m agent_os.cli status` locally", "Later: run agent smoke test without printing key"),
        blockers=("No live agent execution until OPENAI_API_KEY exists in the approved vault/env store.",),
    ),
    VendorAccountChecklist(
        vendor="AWS",
        owner_agent="Cloud Infrastructure Agent",
        signup_url="https://aws.amazon.com/",
        docs_url="https://docs.aws.amazon.com/AmazonS3/latest/userguide/create-bucket-overview.html",
        purpose="Europe (Frankfurt) S3 recording and transcript reference storage.",
        plan_or_region="Use Europe (Frankfurt) region where supported; default env value is eu-central-1.",
        human_steps=("Create/own AWS account", "Add billing method", "Enable MFA on root and admin users", "Approve IAM role creation"),
        env_vars=("AWS_REGION", "AWS_RECORDINGS_BUCKET", "AWS_RECORDINGS_ROLE_ARN", "AWS_ACCESS_KEY_ID", "AWS_SECRET_ACCESS_KEY"),
        api_scopes_or_permissions=("S3 create/read/write for recordings bucket", "IAM role administration during setup", "CloudWatch/logging access"),
        validation_checks=("Confirm selected region before bucket creation", "Confirm S3 encryption, access logs, lifecycle, and public access block"),
        blockers=("Founder must own billing and MFA; agents must not use root credentials.",),
    ),
    VendorAccountChecklist(
        vendor="Vercel",
        owner_agent="Credential Broker Agent",
        signup_url="https://vercel.com/signup",
        docs_url="https://vercel.com/docs/environment-variables",
        purpose="Deployment, environment variables, runtime logs, health checks, and workflow hosting.",
        plan_or_region="Project connected to the AqionVox repo; team/org optional.",
        human_steps=("Create/own account", "Connect Git provider if needed", "Create project", "Generate automation token if CLI/API automation is approved"),
        env_vars=("VERCEL_PROJECT_ID", "VERCEL_TEAM_ID", "VERCEL_TOKEN", "APP_BASE_URL"),
        api_scopes_or_permissions=("Project read/write", "Environment variable management", "Deployment logs read"),
        validation_checks=("Run `vercel env pull` only after founder approval", "Confirm project health URL once app exists"),
        blockers=("Do not store VERCEL_TOKEN in repo or chat.",),
    ),
    VendorAccountChecklist(
        vendor="Retell AI",
        owner_agent="Retell/Vapi Voice Agent",
        signup_url="https://www.retellai.com/",
        docs_url="https://docs.retellai.com/accounts/api-keys-overview",
        purpose="Production voice orchestration, SIP ingress, transfers, call reports, and webhooks.",
        plan_or_region="Production workspace; separate staging workspace recommended.",
        human_steps=("Create/own account", "Enable billing or trial capacity", "Create production workspace", "Generate API key"),
        env_vars=("RETELL_API_KEY", "RETELL_WEBHOOK_SECRET", "RETELL_SIP_ENDPOINT"),
        api_scopes_or_permissions=("REST API access", "Webhook signing/verification key", "SIP and call transfer features"),
        webhook_or_callback_urls=("{APP_BASE_URL}/api/webhooks/retell",),
        validation_checks=("Confirm API key can authenticate to Retell REST API", "Confirm webhook signature header verification plan"),
        blockers=("SIP production testing depends on Retell workspace feature availability.",),
    ),
    VendorAccountChecklist(
        vendor="Vapi",
        owner_agent="Retell/Vapi Voice Agent",
        signup_url="https://vapi.ai/",
        docs_url="https://docs.vapi.ai/server-url/",
        purpose="Secondary R&D voice lane and quick tool-calling experiments.",
        plan_or_region="Sandbox/R&D workspace, not default production.",
        human_steps=("Create/own account", "Enable billing/trial if needed", "Generate API key", "Create test assistant"),
        env_vars=("VAPI_API_KEY", "VAPI_WEBHOOK_SECRET"),
        api_scopes_or_permissions=("Assistant management", "Server URL/webhook access", "Local webhook testing if used"),
        webhook_or_callback_urls=("{APP_BASE_URL}/api/webhooks/vapi",),
        validation_checks=("Confirm server URL auth strategy", "Send one local or staging webhook event"),
        blockers=("Keep Vapi out of production path unless Retell is blocked.",),
    ),
    VendorAccountChecklist(
        vendor="Deepgram",
        owner_agent="Speech and Arabic Quality Agent",
        signup_url="https://console.deepgram.com/",
        docs_url="https://developers.deepgram.com/docs/authenticating",
        purpose="Realtime Arabic-English speech-to-text.",
        plan_or_region="Project for AqionVox staging and production keys.",
        human_steps=("Create/own account", "Enable billing/trial", "Create project", "Generate API key"),
        env_vars=("DEEPGRAM_API_KEY",),
        api_scopes_or_permissions=("Streaming speech-to-text", "Usage/read access for QA and cost review"),
        validation_checks=("Authenticate with Authorization: Token header", "Run short bilingual STT sample once audio harness exists"),
        blockers=("Arabic quality scoring cannot start until a key and sample audio exist.",),
    ),
    VendorAccountChecklist(
        vendor="Jais/Core42",
        owner_agent="Speech and Arabic Quality Agent",
        signup_url="https://www.core42.ai/",
        docs_url="https://www.core42.ai/",
        purpose="Arabic-first LLM reasoning and UAE-aligned investor narrative.",
        plan_or_region="Commercial/API access through Core42/Jais channel; endpoint details may require sales onboarding.",
        human_steps=("Contact Core42/Jais access channel", "Complete business/KYC review if required", "Accept commercial/legal terms", "Request API endpoint and key"),
        env_vars=("JAIS_API_KEY", "JAIS_BASE_URL"),
        api_scopes_or_permissions=("Text generation/chat endpoint", "Rate limit suitable for staging calls"),
        validation_checks=("Confirm base URL and auth header format", "Run prompt smoke test with no customer data"),
        blockers=("Likely founder-led commercial onboarding; agents prepare technical wrapper once access exists.",),
    ),
    VendorAccountChecklist(
        vendor="ElevenLabs",
        owner_agent="Speech and Arabic Quality Agent",
        signup_url="https://elevenlabs.io/",
        docs_url="https://elevenlabs.io/docs/api-reference/quick-start/authentication",
        purpose="Arabic/English TTS and vertical-specific premium voices.",
        plan_or_region="Paid tier likely needed for production voice volume and latency.",
        human_steps=("Create/own account", "Enable billing", "Generate API key", "Approve voice/tone usage"),
        env_vars=("ELEVENLABS_API_KEY",),
        api_scopes_or_permissions=("Text-to-speech API", "Voice library/read access", "Usage metrics read"),
        validation_checks=("Authenticate against ElevenLabs API", "Generate short test voice sample after tone selection"),
        blockers=("Founder approval required before locking Arabic voice persona.",),
    ),
    VendorAccountChecklist(
        vendor="Supabase",
        owner_agent="Supabase CRM Agent",
        signup_url="https://supabase.com/dashboard",
        docs_url="https://supabase.com/docs/guides/getting-started/api-keys",
        purpose="CRM timeline database, call events, transcripts, workflow runs, and WhatsApp logs.",
        plan_or_region="Project region should be chosen deliberately; use UAE/local region if available, otherwise document residency tradeoff.",
        human_steps=("Create/own account", "Create organization/project", "Store project URL and service role secret", "Approve RLS policy posture"),
        env_vars=("SUPABASE_URL", "SUPABASE_ANON_KEY", "SUPABASE_SERVICE_ROLE_KEY", "SUPABASE_JWT_SECRET"),
        api_scopes_or_permissions=("Service role server-only access", "Anon key only if client app requires it"),
        validation_checks=("Confirm service role key is server-only", "Apply CRM migration in staging", "Confirm RLS enabled before production"),
        blockers=("Do not expose service role key in browser/client code.",),
    ),
    VendorAccountChecklist(
        vendor="n8n",
        owner_agent="Workflow Automation Agent",
        signup_url="https://n8n.io/",
        docs_url="https://docs.n8n.io/api/authentication/",
        purpose="Visual automation for missed-call recovery, confirmations, reminders, escalation, and delivery sync.",
        plan_or_region="n8n Cloud or self-hosted staging instance; choose before production.",
        human_steps=("Create/own account or provision self-hosted instance", "Enable API access", "Generate API key", "Approve production workflow execution"),
        env_vars=("N8N_BASE_URL", "N8N_API_KEY", "N8N_WEBHOOK_SECRET"),
        api_scopes_or_permissions=("Workflow read/write", "Execution read", "Webhook trigger access"),
        webhook_or_callback_urls=("{N8N_BASE_URL}/webhook/aqionvox/*",),
        validation_checks=("Authenticate using X-N8N-API-KEY header", "Import one workflow JSON into staging", "Verify production webhook URL, not test URL"),
        blockers=("Self-hosted n8n requires deployment and backup decisions.",),
    ),
    VendorAccountChecklist(
        vendor="WhatsApp Provider",
        owner_agent="WhatsApp Continuity Agent",
        signup_url="https://www.unifonic.com/ or https://360dialog.com/whatsapp-api",
        docs_url="https://docs.360dialog.com/",
        purpose="Missed-call follow-up, booking confirmation, reminders, escalation, and lead nurture.",
        plan_or_region="Default Unifonic for GCC fit; 360dialog as practical backup; Meta Direct later.",
        human_steps=("Choose provider", "Complete business verification", "Approve sender/number", "Submit templates", "Accept messaging terms"),
        env_vars=("WHATSAPP_PROVIDER", "WHATSAPP_PROVIDER_API_KEY", "WHATSAPP_SENDER_ID", "WHATSAPP_WEBHOOK_SECRET"),
        api_scopes_or_permissions=("Send template messages", "Receive delivery webhooks", "Manage templates if provider supports it"),
        webhook_or_callback_urls=("{APP_BASE_URL}/api/webhooks/whatsapp",),
        validation_checks=("Send sandbox/test template if available", "Confirm delivery webhook reaches CRM", "Track template approval status"),
        blockers=("Business verification and template approval can take longer than engineering setup.",),
    ),
    VendorAccountChecklist(
        vendor="Cal.com",
        owner_agent="Workflow Automation Agent",
        signup_url="https://cal.com/signup",
        docs_url="https://cal.com/docs/api-reference/v2/introduction",
        purpose="Optional appointment scheduling for clinic, real estate, wellness, and consulting pilots.",
        plan_or_region="Use only for booking-led verticals; connect a dedicated demo calendar before customer calendars.",
        human_steps=("Create/own account", "Connect calendar after founder approval", "Generate API key", "Create event type"),
        env_vars=("CALCOM_API_KEY", "CALCOM_WEBHOOK_SECRET", "CALCOM_EVENT_TYPE_ID"),
        api_scopes_or_permissions=("Event type read/write", "Booking read/write", "Webhook management"),
        webhook_or_callback_urls=("{APP_BASE_URL}/api/webhooks/calcom",),
        validation_checks=("Confirm event type ID", "Confirm booking timezone", "Create one test booking with demo calendar"),
        blockers=("Do not connect personal or customer calendars until scopes and webhook verification are confirmed.",),
    ),
    VendorAccountChecklist(
        vendor="Vantage",
        owner_agent="Vantage Cost Agent",
        signup_url="https://console.vantage.sh/",
        docs_url="https://docs.vantage.sh/",
        purpose="Cloud and vendor cost monitoring, budgets, anomaly alerts, and weekly burn reporting.",
        plan_or_region="Read-only cost monitoring; connect AWS/Vercel/Supabase/vendor billing only after founder approval.",
        human_steps=("Create/own account", "Connect billing sources", "Generate API token if automation is approved", "Create budget alerts"),
        env_vars=("VANTAGE_API_TOKEN", "MONTHLY_BUDGET_AED", "WEEKLY_ALERT_THRESHOLD_AED"),
        api_scopes_or_permissions=("Read-only cost reporting", "Budget and alert management if approved"),
        validation_checks=("Confirm read-only scope", "Create weekly alert threshold", "Verify cost dashboard access"),
        blockers=("Do not grant write/admin cloud permissions to cost tooling.",),
    ),
)


def accounts_by_vendor() -> dict[str, VendorAccountChecklist]:
    return {account.vendor.lower(): account for account in VENDOR_ACCOUNTS}


def render_account_checklist(account: VendorAccountChecklist) -> str:
    def lines(title: str, values: tuple[str, ...]) -> list[str]:
        return [f"{title}:"] + [f"- {value}" for value in values]

    output = [
        f"# {account.vendor}",
        "",
        f"Owner agent: {account.owner_agent}",
        f"Signup URL: {account.signup_url}",
        f"Docs URL: {account.docs_url}",
        f"Purpose: {account.purpose}",
        f"Plan / region: {account.plan_or_region}",
        "",
        *lines("Human steps", account.human_steps),
        "",
        *lines("Env vars", account.env_vars),
        "",
        *lines("API scopes / permissions", account.api_scopes_or_permissions),
    ]
    if account.webhook_or_callback_urls:
        output.extend(["", *lines("Webhook / callback URLs", account.webhook_or_callback_urls)])
    output.extend(["", *lines("Validation checks", account.validation_checks)])
    if account.blockers:
        output.extend(["", *lines("Blockers", account.blockers)])
    if account.notes:
        output.extend(["", *lines("Notes", account.notes)])
    return "\n".join(output)


def render_all_account_checklists() -> str:
    return "\n\n---\n\n".join(render_account_checklist(account) for account in VENDOR_ACCOUNTS)
