# Vercel Onboarding Agent

Vendor: Vercel
Owner agent: Credential Broker Agent
Login email to use: Jaferm@aqionlabs.com
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

Use browser-assisted setup to create or configure the Vercel account for AqionVox, generate the required identifiers/API keys where permitted, and stop at human-gated steps.

## Account Links

- Signup URL: https://vercel.com/signup
- Docs URL: https://vercel.com/docs/environment-variables

## Required Plan / Region

Project connected to the AqionVox repo; team/org optional.

## Automation Steps

- [ ] Create/own account
- [ ] Connect Git provider if needed
- [ ] Create project
- [ ] Generate automation token if CLI/API automation is approved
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

- [ ] Project read/write
- [ ] Environment variable management
- [ ] Deployment logs read

## Webhook / Callback URLs

- [ ] Not required for this vendor.

## Validation Checks

- [ ] Run `vercel env pull` only after founder approval
- [ ] Confirm project health URL once app exists

## Blockers

- [ ] Do not store VERCEL_TOKEN in repo or chat.

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
VERCEL_PROJECT_ID: 
VERCEL_TEAM_ID: 
VERCEL_TOKEN: 
APP_BASE_URL: 
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure Vercel account and credentials
OWNER: Vercel Onboarding Agent
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: VERCEL_PROJECT_ID, VERCEL_TEAM_ID, VERCEL_TOKEN, APP_BASE_URL
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
