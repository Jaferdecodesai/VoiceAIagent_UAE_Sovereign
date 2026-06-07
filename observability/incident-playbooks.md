# Incident Playbooks

Owner agent: Observability Agent.

## Required Founder Fields

```text
ALERT_EMAIL:
ALERT_PHONE:
VERCEL_PROJECT_URL:
N8N_ADMIN_URL:
SUPABASE_PROJECT_REF:
```

## Playbooks

### Failed Webhook

Check runtime logs, verify signature/secret, inspect payload shape, check idempotency, replay sample event in staging.

### Missing Env Var

Check Vercel env group, confirm variable name, redeploy if required, rerun health check.

### STT Timeout

Check Deepgram status, request latency, audio stream format, retry behavior, and fallback path.

### WhatsApp Delivery Failure

Check provider logs, template approval, opt-in, phone format, delivery webhook, and CRM sync status.
