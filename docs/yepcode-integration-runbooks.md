# YepCode Integration Runbooks

YepCode should be used for small, auditable scripts that validate vendor setup and glue systems together. Every script should be idempotent, sandbox-first, and safe to rerun.

## Script Candidates

| Script | Purpose | Inputs | Output |
|---|---|---|---|
| `validate-retell-webhook` | Send signed sample call-complete payload to app webhook | Retell webhook secret, app URL | 2xx response and CRM event |
| `validate-s3-recording-write` | Upload small test object to AWS UAE S3 | AWS role/bucket | Object key and encryption status |
| `sync-whatsapp-delivery` | Normalize provider delivery payload into CRM log | Provider payload | Updated `whatsapp_logs` row |
| `seed-demo-tenant` | Create contacts, conversations, transcript, lead state | Supabase service role | Demo data IDs |
| `replay-call-event` | Replay a captured call event safely | Event JSON, idempotency key | Workflow run status |

## Safety Rules

- Require explicit environment selection: `sandbox`, `staging`, or `production`.
- Refuse production execution unless `PRODUCTION_APPROVAL=true`.
- Never log secret values.
- Use idempotency keys for every write.
