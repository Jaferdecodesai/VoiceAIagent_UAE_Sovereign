# Vapi Onboarding Agent

Vendor: Vapi
Owner agent: Retell/Vapi Voice Agent
Login email to use: Jaferm@aqionlabs.com
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

Use browser-assisted setup to create or configure the Vapi account for AqionVox, generate the required identifiers/API keys where permitted, and stop at human-gated steps.

## Account Links

- Signup URL: https://vapi.ai/
- Docs URL: https://docs.vapi.ai/server-url/

## Required Plan / Region

Sandbox/R&D workspace, not default production.

## Automation Steps

- [ ] Create/own account
- [ ] Enable billing/trial if needed
- [ ] Generate API key
- [ ] Create test assistant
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

- [ ] Assistant management
- [ ] Server URL/webhook access
- [ ] Local webhook testing if used

## Webhook / Callback URLs

- [ ] {APP_BASE_URL}/api/webhooks/vapi

## Validation Checks

- [ ] Confirm server URL auth strategy
- [ ] Send one local or staging webhook event

## Blockers

- [ ] Keep Vapi out of production path unless Retell is blocked.

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
VAPI_API_KEY: 
VAPI_WEBHOOK_SECRET: 
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure Vapi account and credentials
OWNER: Vapi Onboarding Agent
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: VAPI_API_KEY, VAPI_WEBHOOK_SECRET
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
