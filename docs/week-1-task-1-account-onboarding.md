# Week 1 Task 1 - Vendor Account Onboarding

Owner agents: Account Onboarding Agent and Credential Broker Agent.

Goal: prepare every vendor account needed for the AqionVox MVP without exposing secrets or asking agents to bypass founder-only account controls.

## Founder Actions

- Create or own the master account for each vendor.
- Complete billing, KYC, CAPTCHA, 2FA, legal terms, sender approval, and production access approval.
- Store secrets only in the approved vault, Vercel environment variables, Supabase secrets, or n8n credential store.
- Never paste secret values into chat or docs.

## Vendors

- OpenAI Platform for agent runtime.
- AWS for UAE/Middle East recording storage.
- Vercel for deployment and environment management.
- Retell AI for production voice orchestration.
- Vapi for R&D voice experiments.
- Deepgram for realtime Arabic-English STT.
- Jais/Core42 for Arabic-first LLM reasoning.
- ElevenLabs for premium TTS.
- Supabase for CRM timeline storage.
- n8n for workflow automation.
- WhatsApp provider, defaulting to Unifonic with 360dialog as backup.

## Commands

```bash
python3 -m agent_os.cli account all
python3 -m agent_os.cli credentials
python3 -m agent_os.cli handoff --task W1-T1 --owner "Account Onboarding Agent"
python3 -m agent_os.cli next --completed W1-T1
```

## Completion Criteria

- Every vendor has a setup checklist.
- Required env var names are known.
- Human-only setup gates are explicit.
- No secret values are written to repository files.
- The next execution wave is W1-T2, W1-T3, and W1-T4.

## Source Notes

- Retell documents API keys and webhook signing under its API key and webhook docs.
- Vapi documents server URLs, server authentication, and local webhook testing.
- Deepgram documents API key authentication with the `Authorization: Token` header.
- ElevenLabs documents API key authentication with `ELEVENLABS_API_KEY`.
- Supabase documents project API keys and service role key behavior.
- n8n documents API authentication with `X-N8N-API-KEY` and webhook node behavior.
- Vercel documents environment variable management and API/CLI env workflows.
- 360dialog documents WhatsApp sandbox/API onboarding and can be used as the backup WhatsApp provider.
