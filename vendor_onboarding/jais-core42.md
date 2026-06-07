# Jais/Core42 Onboarding Agent

Vendor: Jais/Core42
Owner agent: Speech and Arabic Quality Agent
Login email to use: Jaferm@aqionlabs.com
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

Use browser-assisted setup to create or configure the Jais/Core42 account for AqionVox, generate the required identifiers/API keys where permitted, and stop at human-gated steps.

## Account Links

- Signup URL: https://www.core42.ai/
- Docs URL: https://www.core42.ai/

## Required Plan / Region

Commercial/API access through Core42/Jais channel; endpoint details may require sales onboarding.

## Automation Steps

- [ ] Contact Core42/Jais access channel
- [ ] Complete business/KYC review if required
- [ ] Accept commercial/legal terms
- [ ] Request API endpoint and key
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

- [ ] Text generation/chat endpoint
- [ ] Rate limit suitable for staging calls

## Webhook / Callback URLs

- [ ] Not required for this vendor.

## Validation Checks

- [ ] Confirm base URL and auth header format
- [ ] Run prompt smoke test with no customer data

## Blockers

- [ ] Likely founder-led commercial onboarding; agents prepare technical wrapper once access exists.

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
JAIS_API_KEY: 
JAIS_BASE_URL: 
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure Jais/Core42 account and credentials
OWNER: Jais/Core42 Onboarding Agent
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: JAIS_API_KEY, JAIS_BASE_URL
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
