# AqionVox Vendor Onboarding Agent Pack

This pack assigns one AI onboarding agent per vendor integration. Agents may navigate setup, prepare account configuration, generate keys when allowed, and validate non-secret identifiers. They must stop for OTP, CAPTCHA, payment card entry, KYC, legal terms, and production access approval.

Do not write the founder-provided password into any generated document, repository file, screenshot, or chat message.

## Vendor Agent Map

| Vendor | Agent | Output doc | API/env vars | Human stop points |
|---|---|---|---|---|
| OpenAI Platform | OpenAI Platform Onboarding Agent | `vendor_onboarding/openai-platform.md` | `OPENAI_API_KEY, AQION_AGENT_MODEL` | OTP, CAPTCHA, payment, KYC/legal |
| AWS | AWS Onboarding Agent | `vendor_onboarding/aws.md` | `AWS_REGION, AWS_RECORDINGS_BUCKET, AWS_RECORDINGS_ROLE_ARN, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY` | OTP, CAPTCHA, payment, KYC/legal |
| Vercel | Vercel Onboarding Agent | `vendor_onboarding/vercel.md` | `VERCEL_PROJECT_ID, VERCEL_TEAM_ID, VERCEL_TOKEN, APP_BASE_URL` | OTP, CAPTCHA, payment, KYC/legal |
| Retell AI | Retell AI Onboarding Agent | `vendor_onboarding/retell-ai.md` | `RETELL_API_KEY, RETELL_WEBHOOK_SECRET, RETELL_SIP_ENDPOINT` | OTP, CAPTCHA, payment, KYC/legal |
| Vapi | Vapi Onboarding Agent | `vendor_onboarding/vapi.md` | `VAPI_API_KEY, VAPI_WEBHOOK_SECRET` | OTP, CAPTCHA, payment, KYC/legal |
| Deepgram | Deepgram Onboarding Agent | `vendor_onboarding/deepgram.md` | `DEEPGRAM_API_KEY` | OTP, CAPTCHA, payment, KYC/legal |
| Jais/Core42 | Jais/Core42 Onboarding Agent | `vendor_onboarding/jais-core42.md` | `JAIS_API_KEY, JAIS_BASE_URL` | OTP, CAPTCHA, payment, KYC/legal |
| ElevenLabs | ElevenLabs Onboarding Agent | `vendor_onboarding/elevenlabs.md` | `ELEVENLABS_API_KEY` | OTP, CAPTCHA, payment, KYC/legal |
| Supabase | Supabase Onboarding Agent | `vendor_onboarding/supabase.md` | `SUPABASE_URL, SUPABASE_ANON_KEY, SUPABASE_SERVICE_ROLE_KEY, SUPABASE_JWT_SECRET` | OTP, CAPTCHA, payment, KYC/legal |
| n8n | n8n Onboarding Agent | `vendor_onboarding/n8n.md` | `N8N_BASE_URL, N8N_API_KEY, N8N_WEBHOOK_SECRET` | OTP, CAPTCHA, payment, KYC/legal |
| WhatsApp Provider | WhatsApp Provider Onboarding Agent | `vendor_onboarding/whatsapp-provider.md` | `WHATSAPP_PROVIDER, WHATSAPP_PROVIDER_API_KEY, WHATSAPP_SENDER_ID, WHATSAPP_WEBHOOK_SECRET` | OTP, CAPTCHA, payment, KYC/legal |
| Cal.com | Cal.com Onboarding Agent | `vendor_onboarding/cal.com.md` | `CALCOM_API_KEY, CALCOM_WEBHOOK_SECRET, CALCOM_EVENT_TYPE_ID` | OTP, CAPTCHA, payment, KYC/legal |
| Vantage | Vantage Onboarding Agent | `vendor_onboarding/vantage.md` | `VANTAGE_API_TOKEN, MONTHLY_BUDGET_AED, WEEKLY_ALERT_THRESHOLD_AED` | OTP, CAPTCHA, payment, KYC/legal |

## OpenAI Platform Status

The OpenAI Platform key `aqionvox-mvp-agent-os` was created through the OpenAI Platform connector for the connected Aqionlabs organization/project. The local decrypted key was written to `.env.local`, which is ignored by Git.

## Execution Order

1. OpenAI Platform
2. AWS
3. Vercel
4. Supabase
5. Retell AI
6. Vapi
7. Deepgram
8. Jais/Core42
9. ElevenLabs
10. n8n
11. WhatsApp Provider
12. Cal.com if scheduling pilots are active
13. Vantage when cost monitoring is ready

## Founder OTP / Payment Log

```text
VENDOR:
OTP_CODE:
OTP_EXPIRES_AT:
PAYMENT_STEP_REACHED:
FOUNDER_PAYMENT_COMPLETED:
KYC_STEP_REACHED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
NOTES:
```
