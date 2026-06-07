# Webhook Contracts

Owner agents: Supabase CRM Agent, YepCode Integration Agent, Observability Agent.

## Use Case

Normalize Retell, Vapi, WhatsApp, and workflow events into the CRM timeline with idempotency and clear failure handling.

## Required Founder Fields

```text
APP_BASE_URL:
RETELL_WEBHOOK_SECRET:
VAPI_WEBHOOK_SECRET:
WHATSAPP_WEBHOOK_SECRET:
N8N_WEBHOOK_SECRET:
SUPABASE_SERVICE_ROLE_KEY:
```

## Endpoints

- `POST /api/webhooks/retell`
- `POST /api/webhooks/vapi`
- `POST /api/webhooks/whatsapp`
- `POST /api/webhooks/n8n`

## Required Behavior

- Verify provider secret or HMAC signature with `aqionvox_security.verify_webhook_request`.
- For signed requests, require a Unix timestamp header and reject events outside a 5-minute replay window.
- Reject missing idempotency key.
- Validate provider schema before writing to Supabase:
  - Retell: `call_id`, `event`, `idempotency_key`
  - Vapi: `message.call.id`, `message.type`, `idempotency_key`
  - WhatsApp: `provider_message_id`, `status`, `idempotency_key`
  - n8n: `workflow_name`, `event`, `idempotency_key`
- Insert raw event into `call_events` or `whatsapp_logs`.
- Update `conversations`, `transcripts`, `recording_refs`, `booking_events`, or `workflow_runs`.
- Return quickly and delegate slow work to n8n or a durable workflow.

## Verification Middleware Contract

Python handlers should call:

```python
from aqionvox_security import verify_webhook_request

verified = verify_webhook_request(
    provider="retell",
    raw_body=request_body,
    headers=request_headers,
    secret=RETELL_WEBHOOK_SECRET,
)
```

Only `verified.payload`, `verified.idempotency_key`, and `verified.event_type` should be passed to ingestion logic.
