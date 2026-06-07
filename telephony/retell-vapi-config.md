# Retell and Vapi Voice Configuration

Owner agent: Retell/Vapi Voice Agent.

## Retell Production Defaults

```text
RETELL_AGENT_NAME:
RETELL_API_KEY:
RETELL_WEBHOOK_SECRET:
RETELL_SIP_ENDPOINT:
RETELL_TRANSFER_NUMBER:
RETELL_WEBHOOK_URL={APP_BASE_URL}/api/webhooks/retell
```

Required features:

- SIP ingress.
- Call transfer.
- Recording hooks.
- Structured outputs.
- End-of-call report.
- Webhook signature verification.

## Vapi R&D Defaults

```text
VAPI_ASSISTANT_ID:
VAPI_API_KEY:
VAPI_WEBHOOK_SECRET:
VAPI_WEBHOOK_URL={APP_BASE_URL}/api/webhooks/vapi
```

Use Vapi for fast experimental tools and prompt trials, not default production routing.
