# Supabase Onboarding Agent

Vendor: Supabase
Owner agent: Supabase CRM Agent
Login email to use: Jaferm@aqionlabs.com
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

Use browser-assisted setup to create or configure the Supabase account for AqionVox, generate the required identifiers/API keys where permitted, and stop at human-gated steps.

## Account Links

- Signup URL: https://supabase.com/dashboard
- Docs URL: https://supabase.com/docs/guides/getting-started/api-keys

## Required Plan / Region

Project region should be chosen deliberately; use UAE/local region if available, otherwise document residency tradeoff.

## Automation Steps

- [ ] Create/own account
- [ ] Create organization/project
- [ ] Store project URL and service role secret
- [ ] Approve RLS policy posture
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

- [ ] Service role server-only access
- [ ] Anon key only if client app requires it

## Webhook / Callback URLs

- [ ] Not required for this vendor.

## Validation Checks

- [ ] Confirm service role key is server-only
- [ ] Apply CRM migration in staging
- [ ] Confirm RLS enabled before production

## Blockers

- [ ] Do not expose service role key in browser/client code.

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
SUPABASE_URL: 
SUPABASE_ANON_KEY: 
SUPABASE_SERVICE_ROLE_KEY: 
SUPABASE_JWT_SECRET: 
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure Supabase account and credentials
OWNER: Supabase Onboarding Agent
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: SUPABASE_URL, SUPABASE_ANON_KEY, SUPABASE_SERVICE_ROLE_KEY, SUPABASE_JWT_SECRET
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
