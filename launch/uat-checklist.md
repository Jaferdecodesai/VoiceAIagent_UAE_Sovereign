# End-to-End UAT Checklist

Owner agent: Pilot Launch Agent.

## Required Founder Fields

```text
PILOT_CUSTOMER_NAME:
PILOT_VERTICAL:
PILOT_PHONE_NUMBER:
PILOT_PBX_OWNER:
PILOT_GO_LIVE_DATE:
FOUNDER_GO_LIVE_APPROVAL:
```

## Checks

- Live call reaches AI agent.
- STT transcript is usable.
- Jais response follows vertical prompt.
- ElevenLabs voice is approved.
- Recording reference lands in AWS S3.
- CRM timeline is complete.
- n8n workflow runs.
- WhatsApp follow-up is delivered.
- Escalation path works.
- Cost/security/observability gates pass.
