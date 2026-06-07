# Account Onboarding Runbook

Use this runbook for AWS, Retell, Vapi, Deepgram, Jais/Core42, ElevenLabs, n8n, Supabase, WhatsApp, Cal.com, Vercel, Vantage, and OpenAI.

## Agent Responsibilities

- Prepare the account setup checklist.
- Identify required plan tier, region, scopes, API keys, webhook URLs, and callback URLs.
- Ask the founder to complete payment, KYC, CAPTCHA, 2FA, legal terms, and ownership verification.
- Return env var names and validation steps.
- Never request or print secret values in chat.

## Founder Responsibilities

- Own master accounts and billing.
- Complete identity and business verification.
- Store secrets in the approved vault or Vercel/Supabase/n8n secret stores.
- Approve production access.

## Vendor Checklist

```text
VENDOR:
ACCOUNT OWNER:
PLAN / REGION:
HUMAN STEPS DONE:
API SCOPES:
WEBHOOK URLS:
ENV VARS:
SANDBOX STATUS:
PRODUCTION STATUS:
BLOCKERS:
```

## Week 1 Task 1 Output

Run these commands to print the current onboarding packet:

```bash
python3 -m agent_os.cli account all
python3 -m agent_os.cli account AWS
python3 -m agent_os.cli account Supabase
python3 -m agent_os.cli handoff --task W1-T1 --owner "Account Onboarding Agent"
```

The account checklists cover OpenAI Platform, AWS, Vercel, Retell AI, Vapi, Deepgram, Jais/Core42, ElevenLabs, Supabase, n8n, and WhatsApp provider onboarding. The founder remains responsible for account ownership, billing, KYC, CAPTCHA, 2FA, legal terms, sender approval, and production access approval.
