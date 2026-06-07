# AqionVox Agent Operating Model

The AqionVox implementation should run as a supervised agent team. The Supervisor Agent owns routing and status, while specialist agents own bounded implementation surfaces. Agents can prepare setup, validate configuration, generate scripts, and report readiness. They do not complete billing, KYC, CAPTCHA, 2FA, legal terms, WhatsApp sender approval, production cutover, or go-live approval.

## Execution Loop

1. Supervisor selects the next unblocked task from the 8-week plan.
2. Credential Broker confirms required env var names exist without exposing values.
3. Specialist agent executes the task in sandbox or staging first.
4. Specialist submits the standard handoff.
5. Security, observability, or cost agents review when required.
6. Supervisor marks the task ready for the next dependency or escalates a human gate.

## Daily Status Format

```text
DATE:
COMPLETED:
IN PROGRESS:
BLOCKED:
HUMAN APPROVAL NEEDED:
NEXT 24 HOURS:
RISKS:
```

## Production Approval Gates

- Security pass.
- Observability pass.
- Cost alert pass.
- Founder go-live approval.
