# W1-T1 Handoff - Create Vendor Accounts

TASK: W1-T1: Create vendor accounts

OWNER: Account Onboarding Agent

INPUTS RECEIVED: AqionVox 8-week agentic implementation plan, credential registry, Week 1 task map, and MVP stack requirements.

ACTIONS COMPLETED:
- Added vendor account onboarding data model and CLI support.
- Created account checklists for OpenAI Platform, AWS, Vercel, Retell AI, Vapi, Deepgram, Jais/Core42, ElevenLabs, Supabase, n8n, and WhatsApp provider.
- Mapped each vendor to owner agent, signup URL, docs URL, purpose, region/plan notes, human-only setup steps, env vars, permissions, webhook URLs, validation checks, and blockers.
- Updated the Account Onboarding runbook with Week 1 Task 1 commands.
- Added a focused Week 1 Task 1 onboarding guide.

ARTIFACTS CREATED:
- `agent_os/accounts.py`
- `docs/week-1-task-1-account-onboarding.md`
- `docs/account-onboarding.md`
- `docs/handoffs/W1-T1-account-onboarding-handoff.md`

ENV VARS REQUIRED:
- `OPENAI_API_KEY`
- `VERCEL_PROJECT_ID`
- `VERCEL_TEAM_ID`
- `VERCEL_TOKEN`
- `APP_BASE_URL`
- `AWS_REGION`
- `AWS_RECORDINGS_BUCKET`
- `AWS_RECORDINGS_ROLE_ARN`
- `AWS_ACCESS_KEY_ID`
- `AWS_SECRET_ACCESS_KEY`
- `RETELL_API_KEY`
- `RETELL_WEBHOOK_SECRET`
- `RETELL_SIP_ENDPOINT`
- `VAPI_API_KEY`
- `VAPI_WEBHOOK_SECRET`
- `DEEPGRAM_API_KEY`
- `JAIS_API_KEY`
- `JAIS_BASE_URL`
- `ELEVENLABS_API_KEY`
- `SUPABASE_URL`
- `SUPABASE_ANON_KEY`
- `SUPABASE_SERVICE_ROLE_KEY`
- `SUPABASE_JWT_SECRET`
- `N8N_BASE_URL`
- `N8N_API_KEY`
- `N8N_WEBHOOK_SECRET`
- `WHATSAPP_PROVIDER`
- `WHATSAPP_PROVIDER_API_KEY`
- `WHATSAPP_SENDER_ID`
- `WHATSAPP_WEBHOOK_SECRET`

TESTS RUN:
- `python3 -m agent_os.cli account AWS`
- `python3 -m agent_os.cli handoff --task W1-T1 --owner "Account Onboarding Agent"`
- `python3 -m py_compile agent_os/*.py`
- Manual Python test harness for `tests/test_orchestrator.py`

RISKS / BLOCKERS:
- Founder must complete account ownership, billing, KYC, CAPTCHA, 2FA, legal terms, WhatsApp sender approval, and production access approval.
- Jais/Core42 API access may require commercial onboarding before the integration can be validated.
- WhatsApp provider onboarding and template approval may take longer than engineering setup.
- No secret values should be written into repo files or chat.

NEXT AGENT:
- Credential Broker Agent for secret storage policy and env var completion tracking.
- Cloud Infrastructure Agent for W1-T2 AWS UAE S3 setup.
- Supabase CRM Agent for W1-T3 CRM base setup.
- Observability Agent and Credential Broker Agent for W1-T4 Vercel setup.

HUMAN APPROVAL NEEDED:
- billing
- two_factor_auth
- kyc
- legal_terms
- sender_approval
- account_ownership
