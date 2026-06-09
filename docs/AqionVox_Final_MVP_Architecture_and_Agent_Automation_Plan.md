# AqionVox Final MVP Architecture and Agent Automation Plan

Prepared: 2026-05-21  
Scope: UAE MVP architecture, tech stack validation, master Claude Code agent validation, and agent-based implementation automation.

## Executive Decision

AqionVox should launch the MVP as a managed, modular UAE-first conversational workflow platform, not as a fully self-hosted sovereign infrastructure stack on day one.

The strongest MVP architecture is:

- BYOC telephony through the customer's PBX/SIP estate.
- Retell as the production voice orchestration layer, with Vapi retained as a sandbox and fallback lane.
- Deepgram for bilingual realtime STT.
- Jais/Core42 as the preferred Arabic-first LLM where access is available, behind an LLM adapter with OpenAI fallback for implementation speed and resilience.
- ElevenLabs for premium bilingual TTS during demos and pilots.
- AWS UAE S3 for private recordings and transcript object storage.
- Supabase Postgres as the CRM timeline, consent, workflow, and audit system of record.
- Vercel for fast public HTTPS webhook/API/dashboard delivery during MVP.
- n8n for visual workflow automation, with a future migration path to self-hosted n8n, Inngest, or Temporal when workflows become mission-critical.
- WhatsApp provider rails through Unifonic first, 360dialog backup, and Meta Direct later if operational capacity justifies it.
- Cal.com only for booking-led verticals, never as a mandatory core dependency.

This gives AqionVox the shortest path to a UAE pilot while preserving a credible future migration to Core42, AWS UAE, Azure UAE, OCI UAE, self-hosted Postgres, self-hosted n8n/Temporal, and self-hosted speech or LLM models.

## Documents Reviewed

- `AqionVox_Master_Claude_Code_Prompts.pdf`
- `output/pdf/AqionVox_Vendor_Strategy_Brief.pdf`
- `output/pdf/AqionVox_MVP_Security_Vulnerability_Report.pdf`
- `output/pdf/AqionVox_CodexFinalMVP_Implementation_Plan.pdf`
- `output/pdf/AqionVox_8_Week_Implementation_Status.pdf`
- `output/pdf/AqionVox_UAE_Strategy_Brief.pdf`
- Repository implementation artifacts in `agent_os/`, `supabase/migrations/`, `aqionvox_security/`, `api/webhooks/`, `workflows/n8n/`, `voice/`, `telephony/`, `dashboard/`, `launch/`, and `security/`.

## Architecture Validation

### Validated As Strong For MVP

| Area | Verdict | Rationale |
|---|---|---|
| BYOC telephony | Keep | Reduces telecom, numbering, and change-management friction. AqionVox becomes the AI endpoint and workflow layer rather than a carrier replacement. |
| Retell primary, Vapi secondary | Keep | Retell is better positioned for production SIP, transfers, call lifecycle, and webhooks. Vapi is useful for fast prompt/tool experiments. |
| Deepgram STT | Keep | Low-latency streaming, partial transcripts, endpointing, and bilingual handling are essential to the voice UX. |
| Jais/Core42 with fallback adapter | Keep with abstraction | Strong UAE and Arabic-first positioning, but commercial/API access may lag engineering. The code should support Jais, OpenAI, and future self-hosted vLLM behind one interface. |
| ElevenLabs TTS | Keep for pilots | Voice quality matters for investor demos and premium UAE verticals. Add retention and data-use controls before real customer traffic. |
| AWS UAE S3 | Keep | Best immediate storage choice for encrypted recordings and signed URL references in a UAE region. |
| Supabase CRM timeline | Keep | The real product moat is memory, lead state, consent, workflow history, and analytics. Supabase gives fast Postgres iteration with a clear self-hosted Postgres path. |
| Vercel control plane | Keep for MVP | Fastest way to expose webhook endpoints and dashboard UI. Move regulated enterprise webhook/API workloads to UAE-hosted infra later. |
| n8n workflow automation | Keep with gates | Visual workflow iteration is ideal for pilot automation. Add webhook auth, credential isolation, idempotency, retries, dead-letter handling, and audit logs. |
| WhatsApp continuity | Keep as core | In the UAE, post-call WhatsApp continuity is not optional. It should be treated as a first-class conversion and retention layer. |

### Validated But Still Blocked Before Live Production

| Area | Current state | Required before live customers |
|---|---|---|
| Supabase tenancy | Base schema and security hardening migration exist. | Apply migrations, confirm JWT `tenant_id`, add dashboard-specific read views, and test cross-tenant denial against a real Supabase project. |
| Webhook security | `aqionvox_security.verify_webhook_request` exists with HMAC/shared-secret validation and tests. | Wire it into real Vercel/FastAPI/Next.js endpoints, enforce payload size limits, persist before returning 2xx, and add provider-specific signature compatibility checks. |
| WhatsApp compliance | `can_send_whatsapp` gate and template registry migration exist. | Enforce gate before every outbound send, verify delivery webhooks, store template approval status, and block sends without opt-in. |
| AWS recording storage | Bucket policies and lifecycle docs exist. | Create real KMS key, split read/write roles, enforce tenant prefixes, enable logs/versioning, and remove runtime delete permissions. |
| Voice data governance | Prompt packs and configs exist. | Disable vendor training/retention where possible, avoid raw transcript logs, keep per-call vendor data-processing records, and define retention by pilot. |
| n8n reliability | Workflow JSON specs and retry policy exist. | Import into a real n8n workspace, use credential store only, require signed webhooks, and add dead-letter alerts. |
| Observability | Incident playbooks exist. | Add Sentry, structured request IDs, webhook event IDs, n8n run IDs, voice latency metrics, and WhatsApp delivery metrics. |

## Master Claude Code Prompt Validation

The master Claude Code prompt document is useful, but it should not be used unchanged for the immediate AqionVox MVP.

### What It Gets Right

- It decomposes the implementation into specialist agents.
- It makes human checkpoints explicit.
- It emphasizes AWS `eu-central-1`, UAE data residency, secrets, and handoff reports.
- It covers infrastructure, schema, voice, backend, workflows, prompts, and booking.
- It treats Claude Code as an implementation worker, not just a writing assistant.

### What Must Change

| Finding | Impact | Required change |
|---|---|---|
| It provisions VPC, ECS, RDS, ECR, self-hosted Supabase, and self-hosted n8n in weeks 1-2. | Too much operational surface for a fast MVP. Slows pilot launch and creates DevOps burden before product risk is retired. | Recast this as Phase 2 sovereignty infrastructure. MVP should use managed Supabase, Vercel, n8n Cloud or lightweight hosted n8n, and AWS UAE S3. |
| It asks for AdministratorAccess IAM credentials. | Excessive blast radius for agentic work. | Use least-privilege scoped roles and explicit approval before cloud mutation. No raw secret values in chat. |
| It assumes a single long Claude Code session per agent. | Fragile context model. Long sessions lose traceability and make review harder. | Use small task plans, one worker per task, written handoffs, tests, and restartable checkpoints. |
| It lacks strong TDD and contract-test gates. | Agents can produce working-looking infrastructure without executable proof. | Every implementation agent needs a failing test, schema validation, smoke check, or dry-run artifact before code/infra changes are accepted. |
| It treats self-hosting as the default sovereignty answer. | Sovereignty is valid but premature for first pilot. | Preserve a migration path, but prove commercial workflow value first. |
| It does not define tool allowlists per agent. | Autonomous workers may overreach. | Each agent must have a scoped tool list, forbidden actions, approval triggers, and audit output. |

### Reframed Use Of The Master Prompt Document

Use the master prompt PDF as a Phase 2/3 infrastructure and agent prompt library, not as the immediate MVP build script.

For the current MVP, convert it into shorter, restartable agent cards:

- One mission.
- One bounded write scope.
- One approval policy.
- One test or verification command.
- One handoff template.
- No broad admin credentials.
- No production mutation without a dry run and human approval.

## Final Target Architecture

```mermaid
flowchart LR
  Caller["Caller / Customer PBX / SIP"] --> BYOC["BYOC SIP routing"]
  BYOC --> Retell["Retell production voice orchestration"]
  BYOC -.sandbox.-> Vapi["Vapi R&D / fallback lane"]

  Retell --> STT["Deepgram realtime STT"]
  Vapi -.experiments.-> STT
  STT --> LLM["LLM adapter: Jais primary, OpenAI fallback, future vLLM"]
  LLM --> TTS["ElevenLabs TTS"]
  TTS --> Retell

  Retell --> Webhooks["Webhook/API control plane on Vercel"]
  Vapi --> Webhooks
  Webhooks --> Verify["HMAC/shared-secret verification, replay window, schema validation"]
  Verify --> CRM["Supabase Postgres CRM timeline"]
  Verify --> S3["AWS UAE S3 recordings and transcript objects"]

  CRM --> N8N["n8n workflow automation"]
  N8N --> WhatsApp["WhatsApp BSP: Unifonic primary, 360dialog backup"]
  N8N --> Cal["Cal.com optional booking adapter"]
  WhatsApp --> CRM
  Cal --> CRM

  CRM --> Dashboard["AqionVox operator dashboard"]
  Webhooks --> Obs["Sentry / logs / metrics / incident playbooks"]
  N8N --> Obs
  Retell --> Obs
```

## Recommended Backend Boundaries

Use a small modular monolith for the MVP. Do not start with microservices.

| Module | Responsibility |
|---|---|
| `voice-ingestion` | Retell/Vapi webhook verification, call event normalization, transcript/recording references. |
| `crm-timeline` | Contacts, conversations, call events, transcripts, recording refs, lead status, workflow runs. |
| `consent-and-whatsapp` | Opt-in checks, template registry, send gates, delivery webhook sync. |
| `workflow-dispatch` | Emits n8n events, stores idempotency keys, tracks retries and dead-letter status. |
| `booking-adapter` | Cal.com integration only for booking verticals. |
| `llm-voice-config` | Jais/OpenAI model routing, prompt packs, voice QA scorecards, latency metrics. |
| `admin-dashboard` | Operator-facing dense CRM timeline and pilot readiness views. |
| `security-observability` | Webhook auth, request IDs, Sentry capture, audit events, incident playbooks. |

Dependency rule:

```text
Routes / webhook endpoints -> controllers -> services -> repositories -> Supabase/Postgres
```

No route handler should contain business logic. No browser code should ever receive `SUPABASE_SERVICE_ROLE_KEY`, provider API keys, AWS secrets, or webhook secrets.

## Data Model Additions To Prioritize

The existing schema is a good foundation. Add or confirm these before live traffic:

- `contacts.whatsapp_opt_in`, `whatsapp_opt_in_source`, `whatsapp_opt_in_at`.
- `whatsapp_template_registry` with approval status.
- Tenant-scoped RLS policies based on JWT `tenant_id`.
- Idempotency uniqueness for provider events and workflows.
- Recording references only, not long-lived public recording URLs.
- Audit table for agent actions and production workflow mutations.
- Cost attribution fields by tenant, pilot, vendor, and call.

## Voice Architecture Requirements

For pilot quality, measure and optimize:

| Metric | MVP target |
|---|---|
| End-to-end voice response | Under 800 ms where provider path allows it. |
| STT partial transcript latency | Under 250 ms target. |
| TTS time to first audio | Under 200 ms target. |
| Barge-in handling | Stop current TTS within 200 ms of user interruption. |
| Voice response length | Under 30 words by default. |
| Voice QA score | Minimum founder-approved score across 20-call Arabic-English test. |

Voice prompts must be spoken-output prompts, not chat prompts:

- No markdown.
- No long lists.
- Confirm critical names, phone numbers, booking times, and payments.
- Use short responses and progressive disclosure.
- Escalate when confidence is low.
- Cite no unsupported business facts in the conversation.

## Agent Factory Method For Fast MVP Implementation

Create implementation agents as constrained workers, not open-ended autonomous operators.

### Agent Card Template

```markdown
# [Agent Name]

Mission:
[One sentence.]

Owned scope:
- Files/modules:
- Vendors:
- Data tables:

Allowed tools:
- Read:
- Write:
- Execute:

Forbidden actions:
- No raw secrets in chat.
- No production mutation without explicit approval.
- No broad admin credentials.
- No outbound WhatsApp send unless opt-in and template approval are verified.

Inputs required:
- Env vars:
- Founder approvals:
- Test fixtures:

Implementation protocol:
1. Read the relevant source docs.
2. Write or update the smallest failing test/validation artifact.
3. Implement the smallest passing change.
4. Run focused tests.
5. Produce handoff with files changed, tests run, blockers, next agent.

Completion gate:
- [Exact command or live verification.]
```

### Recommended MVP Agent Set

| Agent | Owns | First output |
|---|---|---|
| AqionOps Supervisor Agent | Task routing, dependency graph, approval tracking, daily status. | Daily implementation board with blockers and next agent. |
| Credential Broker Agent | Env registry, secret scope, rotation, storage location. | `.env.example` audit and Vercel/Supabase/n8n env map. |
| CRM Schema Agent | Supabase migrations, RLS, seed/demo data, timeline model. | Migration tests and tenant access proof. |
| Webhook Ingestion Agent | Retell, Vapi, WhatsApp, n8n callback endpoints. | Verified endpoint handlers with HMAC/replay/idempotency tests. |
| Voice Orchestration Agent | Retell production config and Vapi sandbox config. | Call flow trace and webhook payload fixtures. |
| Speech Quality Agent | Deepgram, Jais, ElevenLabs, Arabic-English QA. | 20-call scorecard and prompt/voice revisions. |
| Workflow Automation Agent | n8n missed-call, booking, escalation, retries, dead letter. | Imported workflow IDs and failure-path test payloads. |
| WhatsApp Continuity Agent | Templates, consent gate, delivery sync. | Approved template registry and blocked-send proof. |
| Dashboard Agent | CRM timeline dashboard, lead status, workflow state. | Operator dashboard with seeded demo tenant. |
| Security and Compliance Agent | Threat model, secrets, RLS, IAM, recordings, consent. | Go-live blocker report with pass/fail gates. |
| Observability Agent | Logs, metrics, Sentry, incident playbooks, cost signals. | Health dashboard and drill evidence. |
| Pilot Launch Agent | End-to-end UAT, investor demo tenant, go/no-go. | Signed readiness report and fallback plan. |

## Agent Orchestration Pattern

Use supervisor plus specialist workers.

```mermaid
flowchart TD
  Supervisor["AqionOps Supervisor"] --> Credential["Credential Broker"]
  Supervisor --> CRM["CRM Schema Agent"]
  Supervisor --> Voice["Voice Orchestration Agent"]
  Supervisor --> Webhook["Webhook Ingestion Agent"]
  Supervisor --> Workflow["Workflow Automation Agent"]
  Supervisor --> WhatsApp["WhatsApp Continuity Agent"]
  Supervisor --> Dashboard["Dashboard Agent"]
  Supervisor --> Security["Security Agent"]
  Supervisor --> Launch["Pilot Launch Agent"]

  Credential --> Voice
  Credential --> CRM
  Credential --> Workflow
  CRM --> Webhook
  Voice --> Webhook
  Webhook --> Workflow
  Workflow --> WhatsApp
  CRM --> Dashboard
  Security --> Launch
  Dashboard --> Launch
  WhatsApp --> Launch
```

Rules:

- One active implementation task per agent.
- Agents can read broadly but write narrowly.
- Every external action uses idempotency keys where possible.
- Every provider webhook is verified before persistence.
- Every long-running workflow has retries, timeout, failure handler, and dead-letter path.
- Every production mutation requires a handoff artifact and approval.
- Supervisor aggregates; specialists do not self-expand scope.

## Implementation Sequence

### Phase 1: Prove The Secure Control Plane

1. Apply and test Supabase migrations `001_crm_timeline.sql` and `002_security_hardening.sql`.
2. Implement actual webhook routes for Retell, Vapi, WhatsApp, and n8n using `aqionvox_security.verify_webhook_request`.
3. Add request IDs, payload size limits, idempotency persistence, and schema tests.
4. Configure AWS UAE S3 KMS, tenant prefixes, versioning, lifecycle, and signed URL expiry.
5. Confirm no privileged secrets are exposed to browser bundles.

### Phase 2: Prove The Voice Loop

1. Configure Retell SIP ingress and webhook callbacks.
2. Keep Vapi as a sandbox, not the main pilot route.
3. Configure Deepgram streaming with Arabic-English endpointing and partial transcripts.
4. Route LLM through the adapter: Jais if available, OpenAI fallback if blocked.
5. Configure ElevenLabs voices by vertical and run founder tone approval.
6. Run 20-call QA with latency, interruption, comprehension, and escalation scoring.

### Phase 3: Prove CRM Memory And WhatsApp Continuity

1. Persist call event, transcript, summary, recording reference, lead status, and workflow status into the CRM timeline.
2. Enforce WhatsApp opt-in and template approval before every outbound workflow.
3. Import n8n workflows for missed call, booking confirmation, escalation, and delivery sync.
4. Add dead-letter handling and alerts for failed workflows.
5. Build operator dashboard views for timeline, calls, WhatsApp, workflow state, and launch readiness.

### Phase 4: Prove Pilot Readiness

1. Run end-to-end UAT: inbound call, transcript, recording reference, CRM timeline, WhatsApp follow-up, optional booking, escalation.
2. Run security go/no-go: RLS, secrets, webhooks, IAM, recording URLs, consent, n8n auth.
3. Run observability drill: missing env var, STT timeout, webhook replay, WhatsApp provider failure.
4. Prepare investor demo tenant with deterministic seed data and fallback recordings.
5. Launch only after founder go-live and production cutover approval.

## Evaluation Framework

Use multi-dimensional evaluation rather than a single "works" verdict.

| Dimension | Pass condition |
|---|---|
| Voice quality | 20-call scorecard passes Arabic-English comprehension, tone, interruption, escalation, and completion thresholds. |
| Security | No unresolved critical/high findings for RLS, secrets, IAM, webhooks, consent, or n8n public access. |
| Reliability | Webhooks are idempotent, workflows retry safely, and dead-letter paths alert humans. |
| Product value | CRM timeline shows the full call-to-WhatsApp-to-workflow journey. |
| Deployment | Preview and production env vars are separated; rollback path is documented. |
| Cost | Per-pilot vendor cost baseline exists with weekly alert thresholds. |

## Deployment Recommendation

For MVP:

- Deploy dashboard and webhook/API control plane on Vercel.
- Use managed Supabase for Postgres.
- Use AWS UAE S3 for recordings.
- Use hosted n8n or a small self-hosted n8n only if credential isolation and backups are ready.
- Use feature flags for booking and WhatsApp automation variants.
- Use preview deployments for demo and staging.
- Keep production cutover manually approved.

For Phase 2/3:

- Move webhook/API runtime to AWS UAE App Runner/ECS, Azure UAE App Service, Core42, or OCI UAE.
- Migrate Supabase to self-hosted Postgres plus PostgREST/Auth where enterprise requirements demand it.
- Move n8n to self-hosted n8n, Inngest, or Temporal for mission-critical workflows.
- Benchmark self-hosted Whisper/Riva and vLLM/Jais once real call samples and GPU budget exist.

## Final Go/No-Go Criteria

Do not launch a real pilot until all of these are true:

- Founder-owned vendor accounts are active.
- No raw secrets are stored in repo or chat.
- Webhook endpoints verify HMAC/shared secrets and reject replay.
- Supabase RLS is applied and cross-tenant reads fail.
- WhatsApp sends require opt-in and approved template state.
- AWS S3 recording access is tenant-prefixed, encrypted, logged, and signed URL based.
- Retell test call reaches AI agent and returns webhook events.
- Deepgram, Jais/OpenAI fallback, and ElevenLabs complete the voice loop.
- n8n workflows have auth, retries, and dead-letter alerts.
- Dashboard shows seeded and live CRM timeline events.
- Security, observability, and cost reviews are signed off.
- Founder approves production cutover.

## Bottom Line

The AqionVox architecture is valid if the MVP remains focused on the product moat: voice AI, CRM memory, WhatsApp continuity, workflow automation, and Arabic-first UAE positioning.

The architecture becomes too heavy if it starts by self-hosting the whole sovereign stack. Sovereignty should be a staged migration path, not the first milestone. The fastest credible path is a secure managed MVP with clean adapters, strict webhook/consent/security gates, and agentic implementation workers that are scoped, test-driven, restartable, and human-approved at the right points.
