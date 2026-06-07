# ElevenLabs Onboarding Agent

Vendor: ElevenLabs
Owner agent: Speech and Arabic Quality Agent
Login email to use: Jaferm@aqionlabs.com
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

Use browser-assisted setup to create or configure the ElevenLabs account for AqionVox, generate the required identifiers/API keys where permitted, and stop at human-gated steps.

## Account Links

- Signup URL: https://elevenlabs.io/
- Docs URL: https://elevenlabs.io/docs/api-reference/quick-start/authentication

## Required Plan / Region

Paid tier likely needed for production voice volume and latency.

## Automation Steps

- [ ] Create/own account
- [ ] Enable billing
- [ ] Generate API key
- [ ] Approve voice/tone usage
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

- [ ] Text-to-speech API
- [ ] Voice library/read access
- [ ] Usage metrics read

## Webhook / Callback URLs

- [ ] Not required for this vendor.

## Validation Checks

- [ ] Authenticate against ElevenLabs API
- [ ] Generate short test voice sample after tone selection

## Blockers

- [ ] Founder approval required before locking Arabic voice persona.

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
ELEVENLABS_API_KEY: 
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure ElevenLabs account and credentials
OWNER: ElevenLabs Onboarding Agent
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: ELEVENLABS_API_KEY
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
