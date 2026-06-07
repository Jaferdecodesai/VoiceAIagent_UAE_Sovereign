# Deepgram Onboarding Agent

Vendor: Deepgram
Owner agent: Speech and Arabic Quality Agent
Login email to use: Jaferm@aqionlabs.com
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

Use browser-assisted setup to create or configure the Deepgram account for AqionVox, generate the required identifiers/API keys where permitted, and stop at human-gated steps.

## Account Links

- Signup URL: https://console.deepgram.com/
- Docs URL: https://developers.deepgram.com/docs/authenticating

## Required Plan / Region

Project for AqionVox staging and production keys.

## Automation Steps

- [ ] Create/own account
- [ ] Enable billing/trial
- [ ] Create project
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

- [ ] Streaming speech-to-text
- [ ] Usage/read access for QA and cost review

## Webhook / Callback URLs

- [ ] Not required for this vendor.

## Validation Checks

- [ ] Authenticate with Authorization: Token header
- [ ] Run short bilingual STT sample once audio harness exists

## Blockers

- [ ] Arabic quality scoring cannot start until a key and sample audio exist.

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
DEEPGRAM_API_KEY: 
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure Deepgram account and credentials
OWNER: Deepgram Onboarding Agent
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: DEEPGRAM_API_KEY
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
