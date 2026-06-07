# OpenAI Platform Onboarding Agent

Vendor: OpenAI Platform
Owner agent: AqionOps Supervisor Agent
Login email to use: Jaferm@aqionlabs.com
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

Use browser-assisted setup to create or configure the OpenAI Platform account for AqionVox, generate the required identifiers/API keys where permitted, and stop at human-gated steps.

## Account Links

- Signup URL: https://platform.openai.com/
- Docs URL: https://developers.openai.com/api/docs/guides/agents

## Required Plan / Region

Standard platform account; billing enabled.

## Automation Steps

- [ ] Create/own account
- [ ] Enable billing
- [ ] Complete 2FA if prompted
- [ ] Generate project-scoped API key
- [ ] Navigate to dashboard/settings/API-key area after account access is available.
- [ ] Generate the required API key or token only if the vendor permits it before payment/KYC.
- [ ] Store secret values in the approved vault/Vercel env/n8n credential store, not in this file.
- [ ] Record only non-secret identifiers and status fields below.
- [ ] Run validation checks listed in this document.

## Stop And Ask Founder

- [ ] OTP or email verification
- [ ] CAPTCHA or bot challenge
- [ ] Credit-card entry or payment authorization
- [ ] KYC, business verification, legal acceptance, or production access approval
- [ ] Any prompt requesting a raw secret to be pasted into chat

## Required API Scopes / Permissions

- [ ] Model access for selected agent model
- [ ] Access to Agents SDK-compatible APIs

## Webhook / Callback URLs

- [ ] Not required for this vendor.

## Validation Checks

- [ ] Run `python3 -m agent_os.cli status` locally
- [ ] Later: run agent smoke test without printing key

## Blockers

- [ ] No live agent execution until OPENAI_API_KEY exists in the approved vault/env store.

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
OPENAI_API_KEY: 
AQION_AGENT_MODEL: 
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure OpenAI Platform account and credentials
OWNER: OpenAI Platform Onboarding Agent
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: OPENAI_API_KEY, AQION_AGENT_MODEL
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
