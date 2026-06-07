# Cal.com Onboarding Agent

Vendor: Cal.com
Owner agent: Workflow Automation Agent
Login email to use: Jaferm@aqionlabs.com
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

Use browser-assisted setup to create or configure the Cal.com account for AqionVox, generate the required identifiers/API keys where permitted, and stop at human-gated steps.

## Account Links

- Signup URL: https://cal.com/signup
- Docs URL: https://cal.com/docs/api-reference/v2/introduction

## Required Plan / Region

Use only for booking-led verticals; connect a dedicated demo calendar before customer calendars.

## Automation Steps

- [ ] Create/own account
- [ ] Connect calendar after founder approval
- [ ] Generate API key
- [ ] Create event type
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

- [ ] Event type read/write
- [ ] Booking read/write
- [ ] Webhook management

## Webhook / Callback URLs

- [ ] {APP_BASE_URL}/api/webhooks/calcom

## Validation Checks

- [ ] Confirm event type ID
- [ ] Confirm booking timezone
- [ ] Create one test booking with demo calendar

## Blockers

- [ ] Do not connect personal or customer calendars until scopes and webhook verification are confirmed.

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
CALCOM_API_KEY: 
CALCOM_WEBHOOK_SECRET: 
CALCOM_EVENT_TYPE_ID: 
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure Cal.com account and credentials
OWNER: Cal.com Onboarding Agent
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: CALCOM_API_KEY, CALCOM_WEBHOOK_SECRET, CALCOM_EVENT_TYPE_ID
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
