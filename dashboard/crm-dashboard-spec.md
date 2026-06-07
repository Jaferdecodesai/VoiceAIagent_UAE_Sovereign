# CRM Dashboard Spec

Owner agents: Build Web Apps Agent and Supabase CRM Agent.

## Use Case

Let operators inspect contacts, conversation timelines, lead status, call analytics, workflow status, WhatsApp logs, and escalation state.

## Required Founder Fields

```text
DASHBOARD_ADMIN_EMAILS:
TENANT_NAME:
PILOT_VERTICAL:
LEAD_STATUS_VALUES:
ESCALATION_OWNER_EMAIL:
```

## Views

- Contacts list.
- Contact detail with conversation timeline.
- Call analytics dashboard.
- Lead status board.
- Workflow run monitor.
- WhatsApp delivery log.
- Escalation queue.

## Acceptance

- Empty states exist.
- Demo tenant has seed data.
- Service role key is never exposed to client code.
