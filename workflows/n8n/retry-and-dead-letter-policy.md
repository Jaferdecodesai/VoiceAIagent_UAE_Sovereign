# n8n Retry and Dead-Letter Policy

Owner agents: Workflow Automation Agent and Observability Agent.

## Use Case

Make missed-call, booking, escalation, and WhatsApp workflows reliable enough for UAE pilots.

## Required Founder Fields

```text
N8N_BASE_URL:
N8N_API_KEY:
N8N_WEBHOOK_SECRET:
ALERT_EMAIL:
ALERT_WHATSAPP_NUMBER:
MAX_RETRY_ATTEMPTS:
```

## Policy

- Use idempotency key on every inbound workflow.
- Retry transient failures up to 3 times.
- Store failed workflow state in `workflow_runs`.
- Escalate persistent failures to human review.
- Never retry messages that fail because of opt-in or policy violations.
