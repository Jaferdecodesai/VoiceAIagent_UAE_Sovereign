# Investor Demo Runbook

Owner agents: Pilot Launch Agent and Build Web Apps Agent.

## Required Founder Fields

```text
DEMO_TENANT_NAME:
DEMO_VERTICAL:
DEMO_CALLER_PHONE:
DEMO_WHATSAPP_NUMBER:
DEMO_ESCALATION_CONTACT:
INVESTOR_MEETING_DATE:
```

## Demo Flow

1. Place inbound test call.
2. AI agent handles request in Arabic-English.
3. Transcript appears in CRM timeline.
4. Recording reference appears in CRM.
5. Workflow triggers WhatsApp follow-up.
6. Escalation or booking path is shown.
7. Analytics dashboard shows call and conversion metrics.

## Fallback

Use seeded demo tenant and known-good transcript if live vendor fails during investor meeting.
