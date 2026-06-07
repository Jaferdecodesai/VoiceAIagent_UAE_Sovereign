# Vantage Onboarding Agent

Vendor: Vantage
Owner agent: Vantage Cost Agent
Login email to use: Jaferm@aqionlabs.com
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

Use browser-assisted setup to create or configure the Vantage account for AqionVox, generate the required identifiers/API keys where permitted, and stop at human-gated steps.

## Account Links

- Signup URL: https://console.vantage.sh/
- Docs URL: https://docs.vantage.sh/

## Required Plan / Region

Read-only cost monitoring; connect AWS/Vercel/Supabase/vendor billing only after founder approval.

## Automation Steps

- [ ] Create/own account
- [ ] Connect billing sources
- [ ] Generate API token if automation is approved
- [ ] Create budget alerts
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

- [ ] Read-only cost reporting
- [ ] Budget and alert management if approved

## Webhook / Callback URLs

- [ ] Not required for this vendor.

## Validation Checks

- [ ] Confirm read-only scope
- [ ] Create weekly alert threshold
- [ ] Verify cost dashboard access

## Blockers

- [ ] Do not grant write/admin cloud permissions to cost tooling.

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
VANTAGE_API_TOKEN: 
MONTHLY_BUDGET_AED: 
WEEKLY_ALERT_THRESHOLD_AED: 
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure Vantage account and credentials
OWNER: Vantage Onboarding Agent
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: VANTAGE_API_TOKEN, MONTHLY_BUDGET_AED, WEEKLY_ALERT_THRESHOLD_AED
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
