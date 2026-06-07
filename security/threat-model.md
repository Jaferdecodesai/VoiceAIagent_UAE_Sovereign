# AqionVox MVP Threat Model

Owner agent: Security and Compliance Agent.

## Assets

- Customer phone numbers.
- Call recordings.
- Transcripts and summaries.
- WhatsApp messages.
- API keys and webhook secrets.
- CRM timeline and lead status.

## High-Risk Paths

- Public recording URLs.
- Client-side Supabase service role exposure.
- Missing webhook verification.
- Over-permissive AWS IAM.
- WhatsApp messages without opt-in/template approval.
- n8n workflow execution without auth.

## Required Founder Fields

```text
SECURITY_APPROVER:
DATA_RETENTION_DAYS:
WHATSAPP_OPT_IN_POLICY:
CALL_RECORDING_CONSENT_COPY:
INCIDENT_CONTACT:
```
