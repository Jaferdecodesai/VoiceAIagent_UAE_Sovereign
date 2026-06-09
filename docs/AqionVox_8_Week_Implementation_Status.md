# AqionVox 8-Week Implementation Status

This checklist is founder-fillable. Enter the required fields, then submit the updated document back to Codex so the MVP can move from scaffolded setup to live implementation.

Status definitions:
- `Scaffold complete`: local implementation artifact exists.
- `Founder input required`: Codex/agents need accounts, credentials, approvals, or business data.
- `Credential blocked`: implementation can continue after keys/secrets are stored outside the repo.

## Founder Field Capture

### Account ownership
- `OPENAI_API_KEY`: ______________________________
- `AWS_ACCOUNT_ID`: 799093034328
- `VERCEL_PROJECT_ID`: ______________________________
- `RETELL_API_KEY`: ______________________________
- `VAPI_API_KEY`: ______________________________
- `DEEPGRAM_API_KEY`: ______________________________
- `JAIS_API_KEY`: ______________________________
- `ELEVENLABS_API_KEY`: ______________________________
- `SUPABASE_URL`: ______________________________
- `N8N_BASE_URL`: ______________________________
- `WHATSAPP_PROVIDER`: ______________________________

### Cloud and deployment
- `AWS_REGION`: eu-central-1
- `AWS_RECORDINGS_BUCKET`: aqionvox-recordings-eu
- `AWS_RECORDINGS_ROLE_ARN`: arn:aws:iam::799093034328:user/aqionvox-worker
- `VERCEL_TEAM_ID`: ______________________________
- `VERCEL_TOKEN`: ______________________________
- `APP_BASE_URL`: ______________________________
- `PRODUCTION_DOMAIN`: ______________________________

### Voice and language
- `RETELL_SIP_ENDPOINT`: ______________________________
- `TARGET_ARABIC_DIALECT`: ______________________________
- `CLINIC_VOICE_ID`: ______________________________
- `REAL_ESTATE_VOICE_ID`: ______________________________
- `CONCIERGE_VOICE_ID`: ______________________________
- `SUPPORT_VOICE_ID`: ______________________________
- `TONE_APPROVAL_STATUS`: ______________________________

### CRM and workflows
- `TENANT_ID`: ______________________________
- `LEAD_STATUS_VALUES`: ______________________________
- `DASHBOARD_ADMIN_EMAILS`: ______________________________
- `N8N_WEBHOOK_SECRET`: ______________________________
- `CALCOM_EVENT_TYPE_ID`: ______________________________
- `BOOKING_TIMEZONE`: ______________________________

### WhatsApp and launch
- `WHATSAPP_SENDER_ID`: ______________________________
- `TEMPLATE_APPROVAL_STATUS`: ______________________________
- `OPT_IN_POLICY`: ______________________________
- `PILOT_CUSTOMER_NAME`: ______________________________
- `PILOT_PHONE_NUMBER`: ______________________________
- `FOUNDER_GO_LIVE_APPROVAL`: ______________________________

## Detailed Status Table

| Week | Task | What has been completed | Files created | Use case | Pending from creator/founder | Exact required fields from founder |
| --- | --- | --- | --- | --- | --- | --- |
| Week 1 | W1-T1: Create vendor accounts | Vendor onboarding packet, account checklists, and handoff created. | `agent_os/accounts.py`<br>`docs/week-1-task-1-account-onboarding.md`<br>`docs/handoffs/W1-T1-account-onboarding-handoff.md` | Guides account creation and credential capture without exposing secrets. | Founder must create/own accounts and complete billing, KYC, 2FA, legal terms, sender approval. | `OPENAI_API_KEY`: ______<br>`AWS_ACCOUNT_ID`: ______<br>`RETELL_API_KEY`: ______<br>`VAPI_API_KEY`: ______<br>`DEEPGRAM_API_KEY`: ______<br>`JAIS_API_KEY`: ______<br>`ELEVENLABS_API_KEY`: ______<br>`SUPABASE_URL`: ______<br>`N8N_BASE_URL`: ______<br>`WHATSAPP_PROVIDER`: ______ |
| Week 1 | W1-T2: Configure AWS UAE S3 | AWS bucket policy, lifecycle policy, and setup checklist created. | `infrastructure/aws/setup-checklist.md`<br>`infrastructure/aws/recordings-bucket-policy.json`<br>`infrastructure/aws/recordings-lifecycle.json` | Prepares UAE/Middle East recording storage. | Founder must provide AWS account details, approve IAM role, and complete MFA/billing. | `AWS_ACCOUNT_ID`: 799093034328<br>`AWS_REGION`: eu-central-1<br>`AWS_RECORDINGS_BUCKET`: aqionvox-recordings-eu<br>`AWS_RECORDINGS_ROLE_ARN`: arn:aws:iam::799093034328:user/aqionvox-worker<br>`BILLING_ALERT_EMAIL`: ______<br>`RETENTION_DAYS`: ______ |
| Week 1 | W1-T3: Create Supabase CRM base | Supabase CRM migration exists with core timeline tables and RLS enabled. | `supabase/migrations/001_crm_timeline.sql` | Creates CRM timeline foundation for calls, transcripts, recordings, WhatsApp logs, workflows. | Founder must create Supabase project and provide project URL/service role secret. | `SUPABASE_URL`: ______<br>`SUPABASE_ANON_KEY`: ______<br>`SUPABASE_SERVICE_ROLE_KEY`: ______<br>`SUPABASE_JWT_SECRET`: ______<br>`SUPABASE_PROJECT_REGION`: ______ |
| Week 1 | W1-T4: Set up Vercel project | Vercel environment group guide and credential registry created. | `vercel/environment-groups.md`<br>`.env.example` | Defines deployment and env var setup for app/webhooks. | Founder must create Vercel project/token and provide project metadata. | `VERCEL_PROJECT_ID`: ______<br>`VERCEL_TEAM_ID`: ______<br>`VERCEL_TOKEN`: ______<br>`APP_BASE_URL`: ______<br>`PRODUCTION_DOMAIN`: ______ |
| Week 2 | W2-T1: Configure Retell and Vapi workspaces | Retell/Vapi configuration guide created. | `telephony/retell-vapi-config.md` | Defines production Retell and R&D Vapi setup. | Founder must provide API keys, workspace IDs, SIP endpoint, and webhook secrets. | `RETELL_AGENT_NAME`: ______<br>`RETELL_API_KEY`: ______<br>`RETELL_WEBHOOK_SECRET`: ______<br>`RETELL_SIP_ENDPOINT`: ______<br>`VAPI_ASSISTANT_ID`: ______<br>`VAPI_API_KEY`: ______<br>`VAPI_WEBHOOK_SECRET`: ______ |
| Week 2 | W2-T2: Create BYOC onboarding docs | BYOC PBX onboarding checklist created. | `telephony/byoc-pbx-onboarding.md` | Guides customer PBX/SIP routing into AqionVox. | Founder/customer must provide PBX owner, DID numbers, SIP provider, IVR flow, escalation number. | `CUSTOMER_NAME`: ______<br>`PBX_SYSTEM`: ______<br>`DID_NUMBERS`: ______<br>`SIP_TRUNK_PROVIDER`: ______<br>`CURRENT_IVR_FLOW`: ______<br>`ESCALATION_NUMBER`: ______ |
| Week 2 | W2-T3: Test SIP and transfers | Call test plan created. | `telephony/call-test-plan.md` | Defines SIP, transfer, webhook, and call failure tests. | Founder must provide test caller numbers and approve production cutover. | `TEST_CALLER_PHONE`: ______<br>`TEST_VERTICAL`: ______<br>`EXPECTED_INTENT`: ______<br>`EXPECTED_TRANSFER_TARGET`: ______<br>`PRODUCTION_CUTOVER_APPROVAL`: ______ |
| Week 3 | W3-T1: Configure Deepgram | Deepgram config created. | `voice/deepgram-config.json` | Defines bilingual realtime STT settings and validation. | Founder must provide Deepgram key and test audio. | `DEEPGRAM_API_KEY`: ______<br>`TARGET_ARABIC_DIALECT`: ______<br>`TEST_AUDIO_FILES`: ______<br>`ACCEPTABLE_LATENCY_MS`: ______ |
| Week 3 | W3-T2: Configure Jais prompts | Jais prompt packs for clinic, real estate, concierge, support created. | `voice/jais-prompts/clinic-agent.md`<br>`voice/jais-prompts/real-estate-agent.md`<br>`voice/jais-prompts/concierge-agent.md`<br>`voice/jais-prompts/support-agent.md` | Defines vertical-specific Arabic conversation behavior. | Founder must provide Jais endpoint/key and business content per vertical. | `JAIS_API_KEY`: ______<br>`JAIS_BASE_URL`: ______<br>`CLINIC_SERVICES`: ______<br>`TARGET_AREAS`: ______<br>`CONCIERGE_SERVICES`: ______<br>`SUPPORT_CATEGORIES`: ______ |
| Week 3 | W3-T3: Configure ElevenLabs voices | ElevenLabs voice plan created. | `voice/elevenlabs-voice-plan.md` | Defines TTS voices and tone approval process. | Founder must provide voice IDs and approve tone. | `ELEVENLABS_API_KEY`: ______<br>`CLINIC_VOICE_ID`: ______<br>`REAL_ESTATE_VOICE_ID`: ______<br>`CONCIERGE_VOICE_ID`: ______<br>`SUPPORT_VOICE_ID`: ______<br>`TONE_APPROVAL_STATUS`: ______ |
| Week 3 | W3-T4: Run 20-call voice QA | Arabic voice quality scorecard created. | `voice/arabic-quality-scorecard.csv` | Tracks 20-call QA across latency, STT, LLM, TTS, interruption, escalation. | Founder must provide/approve test calls and score samples. | `TEST_CALL_RECORDINGS`: ______<br>`FOUNDER_TONE_APPROVER`: ______<br>`MINIMUM_ACCEPTABLE_SCORE`: ______ |
| Week 4 | W4-T1: Implement CRM schema | CRM migration creates contacts, conversations, call events, transcripts, recording refs, booking events, WhatsApp logs, workflow runs. | `supabase/migrations/001_crm_timeline.sql` | Database foundation for the MVP CRM timeline. | Founder must create Supabase project and confirm tenant fields. | `TENANT_ID`: ______<br>`LEAD_STATUS_VALUES`: ______<br>`PILOT_VERTICALS`: ______ |
| Week 4 | W4-T2: Build webhook ingestion | Webhook contracts and sample payloads created. | `api/webhooks/webhook-contracts.md`<br>`api/webhooks/retell-call-complete.sample.json`<br>`api/webhooks/vapi-call-complete.sample.json`<br>`api/webhooks/whatsapp-delivery.sample.json` | Normalizes provider events into CRM. | Founder must supply live webhook base URL and secrets. | `APP_BASE_URL`: ______<br>`RETELL_WEBHOOK_SECRET`: ______<br>`VAPI_WEBHOOK_SECRET`: ______<br>`WHATSAPP_WEBHOOK_SECRET`: ______<br>`N8N_WEBHOOK_SECRET`: ______ |
| Week 4 | W4-T3: Add CRM dashboard views | CRM dashboard product spec created. | `dashboard/crm-dashboard-spec.md` | Guides CRM/admin UI build. | Founder must provide admin users, tenant name, and lead statuses. | `DASHBOARD_ADMIN_EMAILS`: ______<br>`TENANT_NAME`: ______<br>`PILOT_VERTICAL`: ______<br>`LEAD_STATUS_VALUES`: ______ |
| Week 4 | W4-T4: Review CRM security | CRM/security gate docs created. | `security/threat-model.md`<br>`docs/security-and-compliance-gates.md` | Defines CRM data and recording URL security review. | Founder must approve retention, consent copy, and incident contact. | `SECURITY_APPROVER`: ______<br>`DATA_RETENTION_DAYS`: ______<br>`CALL_RECORDING_CONSENT_COPY`: ______<br>`INCIDENT_CONTACT`: ______ |
| Week 5 | W5-T1: Select WhatsApp provider | WhatsApp provider direction documented. | `docs/whatsapp-template-pack.md` | Defaults provider selection to Unifonic with 360dialog backup. | Founder must choose provider and complete sender approval. | `WHATSAPP_PROVIDER`: ______<br>`WHATSAPP_SENDER_ID`: ______<br>`SENDER_APPROVAL_STATUS`: ______ |
| Week 5 | W5-T2: Create WhatsApp templates | WhatsApp templates drafted. | `docs/whatsapp-template-pack.md` | Supports missed-call, booking, reminder, reschedule, escalation, nurture. | Founder must submit templates and record approval status. | `WHATSAPP_PROVIDER_API_KEY`: ______<br>`TEMPLATE_APPROVAL_STATUS`: ______<br>`OPT_IN_POLICY`: ______ |
| Week 5 | W5-T3: Build n8n CRM workflows | n8n workflow JSON specs created. | `workflows/n8n/missed-call-recovery.json`<br>`workflows/n8n/booking-confirmation.json`<br>`workflows/n8n/escalation-to-human.json`<br>`workflows/n8n/retry-and-dead-letter-policy.md` | Defines CRM-triggered automations. | Founder must provide n8n base URL/API key and approve automation rules. | `N8N_BASE_URL`: ______<br>`N8N_API_KEY`: ______<br>`N8N_WEBHOOK_SECRET`: ______<br>`MAX_RETRY_ATTEMPTS`: ______ |
| Week 5 | W5-T4: Sync delivery status | WhatsApp delivery sync workflow created. | `workflows/n8n/whatsapp-delivery-sync.json`<br>`api/webhooks/whatsapp-delivery.sample.json` | Syncs WhatsApp delivery status into CRM. | Founder must provide provider webhook secret and sender details. | `WHATSAPP_WEBHOOK_SECRET`: ______<br>`WHATSAPP_SENDER_ID`: ______<br>`DELIVERY_WEBHOOK_URL`: ______ |
| Week 6 | W6-T1: Configure Cal.com | Cal.com integration guide created. | `scheduling/calcom-integration.md` | Adds optional booking for booking-led verticals. | Founder must provide Cal.com API key and event type IDs. | `CALCOM_API_KEY`: ______<br>`CALCOM_EVENT_TYPE_ID`: ______<br>`CALENDAR_OWNER_EMAIL`: ______<br>`BOOKING_TIMEZONE`: ______ |
| Week 6 | W6-T2: Build booking workflow | Booking flow documented through Cal.com, CRM, WhatsApp. | `scheduling/calcom-integration.md`<br>`workflows/n8n/booking-confirmation.json` | Connects booking intent to confirmation. | Founder must approve booking policy and calendar access. | `BOOKING_BUFFER_MINUTES`: ______<br>`RESCHEDULE_POLICY`: ______<br>`CALENDAR_OWNER_EMAIL`: ______ |
| Week 6 | W6-T3: Add workflow resilience | Retry/dead-letter policy created. | `workflows/n8n/retry-and-dead-letter-policy.md`<br>`observability/incident-playbooks.md` | Makes workflows more reliable and observable. | Founder must provide alert contacts and retry limits. | `ALERT_EMAIL`: ______<br>`ALERT_WHATSAPP_NUMBER`: ______<br>`MAX_RETRY_ATTEMPTS`: ______ |
| Week 6 | W6-T4: Create cost baseline | Vantage cost baseline guide created. | `cost/vantage-cost-baseline.md` | Tracks weekly burn and budget alerts. | Founder must provide Vantage token and budget thresholds. | `VANTAGE_API_TOKEN`: ______<br>`MONTHLY_BUDGET_AED`: ______<br>`WEEKLY_ALERT_THRESHOLD_AED`: ______<br>`EXPECTED_CALLS_PER_WEEK`: ______ |
| Week 7 | W7-T1: Build industry templates | Clinic, real estate, and concierge templates created. | `industry-templates/clinic-template.md`<br>`industry-templates/real-estate-template.md`<br>`industry-templates/concierge-template.md` | Packages vertical prompts, CRM fields, workflow variants. | Founder must fill vertical-specific business facts. | `CLINIC_NAME`: ______<br>`AGENCY_NAME`: ______<br>`VENUE_NAME`: ______<br>`BUSINESS_HOURS`: ______<br>`ESCALATION_CONTACTS`: ______ |
| Week 7 | W7-T2: Create demo runbook | Investor demo runbook created. | `launch/demo-runbook.md` | Defines investor demo flow and fallback. | Founder must provide demo tenant and meeting details. | `DEMO_TENANT_NAME`: ______<br>`DEMO_VERTICAL`: ______<br>`DEMO_CALLER_PHONE`: ______<br>`INVESTOR_MEETING_DATE`: ______ |
| Week 7 | W7-T3: Run security scan | Threat model and security gates created. | `security/threat-model.md`<br>`docs/security-and-compliance-gates.md` | Defines launch-blocking security findings. | Founder must approve residual risk and security owner. | `SECURITY_APPROVER`: ______<br>`RESIDUAL_RISK_ACCEPTED`: ______<br>`CALL_RECORDING_CONSENT_COPY`: ______ |
| Week 7 | W7-T4: Run observability drill | Incident playbooks created. | `observability/incident-playbooks.md` | Guides debugging for webhook, env var, STT, WhatsApp failures. | Founder must provide alert contacts and project refs. | `ALERT_EMAIL`: ______<br>`ALERT_PHONE`: ______<br>`VERCEL_PROJECT_URL`: ______<br>`N8N_ADMIN_URL`: ______<br>`SUPABASE_PROJECT_REF`: ______ |
| Week 8 | W8-T1: Run end-to-end UAT | End-to-end UAT checklist created. | `launch/uat-checklist.md` | Defines go/no-go validation for pilot. | Founder must provide pilot customer and go-live fields. | `PILOT_CUSTOMER_NAME`: ______<br>`PILOT_PHONE_NUMBER`: ______<br>`PILOT_GO_LIVE_DATE`: ______<br>`FOUNDER_GO_LIVE_APPROVAL`: ______ |
| Week 8 | W8-T2: Prepare investor demo tenant | Demo runbook and CRM seed expectations documented. | `launch/demo-runbook.md`<br>`dashboard/crm-dashboard-spec.md` | Prepares investor demo environment. | Founder must provide demo identity and fallback contacts. | `DEMO_TENANT_NAME`: ______<br>`DEMO_WHATSAPP_NUMBER`: ______<br>`DEMO_ESCALATION_CONTACT`: ______ |
| Week 8 | W8-T3: Final readiness review | Final readiness review doc created. | `launch/final-readiness-review.md` | Combines cost, security, reliability, and founder approvals. | Founder must provide approvers and residual risk acceptance. | `SECURITY_APPROVER`: ______<br>`OBSERVABILITY_APPROVER`: ______<br>`COST_APPROVER`: ______<br>`FOUNDER_GO_LIVE_APPROVER`: ______<br>`RESIDUAL_RISK_ACCEPTED`: ______ |
| Week 8 | W8-T4: Launch first UAE pilot | Pilot launch checklist and final readiness gate created. | `launch/uat-checklist.md`<br>`launch/final-readiness-review.md` | Defines final pilot launch approval. | Founder must approve go-live and production cutover. | `FOUNDER_GO_LIVE_APPROVAL`: ______<br>`PRODUCTION_CUTOVER_APPROVAL`: ______<br>`LAUNCH_DATE`: ______ |
