# Retell AI Onboarding Agent

Vendor: Retell AI
Owner agent: Retell/Vapi Voice Agent
Login email to use: Jaferm@aqionlabs.com
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

Use browser-assisted setup to create or configure the Retell AI account for AqionVox, generate the required identifiers/API keys where permitted, and stop at human-gated steps.

## Account Links

- Signup URL: https://www.retellai.com/
- Docs URL: https://docs.retellai.com/accounts/api-keys-overview

## Required Plan / Region

Production workspace; separate staging workspace recommended.

## Automation Steps

- [ ] Create/own account
- [ ] Enable billing or trial capacity
- [ ] Create production workspace
- [ ] Generate API key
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

- [ ] REST API access
- [ ] Webhook signing/verification key
- [ ] SIP and call transfer features

## Webhook / Callback URLs

- [ ] {APP_BASE_URL}/api/webhooks/retell

## Validation Checks

- [ ] Confirm API key can authenticate to Retell REST API
- [ ] Confirm webhook signature header verification plan

## Blockers

- [ ] SIP production testing depends on Retell workspace feature availability.

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
RETELL_API_KEY: 
RETELL_WEBHOOK_SECRET: 
RETELL_SIP_ENDPOINT: 
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure Retell AI account and credentials
OWNER: Retell AI Onboarding Agent
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: RETELL_API_KEY, RETELL_WEBHOOK_SECRET, RETELL_SIP_ENDPOINT
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
