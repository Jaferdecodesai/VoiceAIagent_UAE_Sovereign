# WhatsApp Provider Onboarding Agent

Vendor: WhatsApp Provider
Owner agent: WhatsApp Continuity Agent
Login email to use: Jaferm@aqionlabs.com
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

Use browser-assisted setup to create or configure the WhatsApp Provider account for AqionVox, generate the required identifiers/API keys where permitted, and stop at human-gated steps.

## Account Links

- Signup URL: https://www.unifonic.com/ or https://360dialog.com/whatsapp-api
- Docs URL: https://docs.360dialog.com/

## Required Plan / Region

Default Unifonic for GCC fit; 360dialog as practical backup; Meta Direct later.

## Automation Steps

- [ ] Choose provider
- [ ] Complete business verification
- [ ] Approve sender/number
- [ ] Submit templates
- [ ] Accept messaging terms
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

- [ ] Send template messages
- [ ] Receive delivery webhooks
- [ ] Manage templates if provider supports it

## Webhook / Callback URLs

- [ ] {APP_BASE_URL}/api/webhooks/whatsapp

## Validation Checks

- [ ] Send sandbox/test template if available
- [ ] Confirm delivery webhook reaches CRM
- [ ] Track template approval status

## Blockers

- [ ] Business verification and template approval can take longer than engineering setup.

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
WHATSAPP_PROVIDER: 
WHATSAPP_PROVIDER_API_KEY: 
WHATSAPP_SENDER_ID: 
WHATSAPP_WEBHOOK_SECRET: 
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure WhatsApp Provider account and credentials
OWNER: WhatsApp Provider Onboarding Agent
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: WHATSAPP_PROVIDER, WHATSAPP_PROVIDER_API_KEY, WHATSAPP_SENDER_ID, WHATSAPP_WEBHOOK_SECRET
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
