# n8n Onboarding Agent

Vendor: n8n
Owner agent: Workflow Automation Agent
Login email to use: Jaferm@aqionlabs.com
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

Use browser-assisted setup to create or configure the n8n account for AqionVox, generate the required identifiers/API keys where permitted, and stop at human-gated steps.

## Account Links

- Signup URL: https://n8n.io/
- Docs URL: https://docs.n8n.io/api/authentication/

## Required Plan / Region

n8n Cloud or self-hosted staging instance; choose before production.

## Automation Steps

- [ ] Create/own account or provision self-hosted instance
- [ ] Enable API access
- [ ] Generate API key
- [ ] Approve production workflow execution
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

- [ ] Workflow read/write
- [ ] Execution read
- [ ] Webhook trigger access

## Webhook / Callback URLs

- [ ] {N8N_BASE_URL}/webhook/aqionvox/*

## Validation Checks

- [ ] Authenticate using X-N8N-API-KEY header
- [ ] Import one workflow JSON into staging
- [ ] Verify production webhook URL, not test URL

## Blockers

- [ ] Self-hosted n8n requires deployment and backup decisions.

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
N8N_BASE_URL: 
N8N_API_KEY: 
N8N_WEBHOOK_SECRET: 
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure n8n account and credentials
OWNER: n8n Onboarding Agent
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: N8N_BASE_URL, N8N_API_KEY, N8N_WEBHOOK_SECRET
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
