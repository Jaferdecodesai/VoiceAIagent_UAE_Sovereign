# AqionVox Agent OS

This repository contains the implementation control layer for the AqionVox 8-week fast-GTM MVP. It does not create vendor accounts or store secrets. It gives the founder and AI agents a shared operating model: who owns each task, which tools they should use, which credentials are required, how handoffs are formatted, and when human approval is mandatory.

## Quick Start

The private online repository is:

https://github.com/jafernazeer/AqionVoxUAECompliant

For cross-computer setup and conversation continuity, read:

- `docs/REMOTE_WORKSPACE.md`
- `docs/CHAT_CONTINUITY.md`

```bash
python3 -m agent_os.cli status
python3 -m agent_os.cli week 1
python3 -m agent_os.cli agent "AqionOps Supervisor Agent"
python3 -m agent_os.cli credentials
python3 -m agent_os.cli handoff
```

Founder-fillable inputs live at `docs/Founder_Input_Form.md`. The generated implementation status table is available as Markdown, CSV, and PDF under `docs/` and `output/pdf/`.

Optional local checks:

```bash
python3 -m pytest
```

## What Is Implemented

- Agent roster with reusable system prompts and tool ownership.
- 8-week task map across AWS, Retell, Vapi, Deepgram, Jais/Core42, ElevenLabs, n8n, Supabase, WhatsApp, CRM, Vercel, Vantage, and security.
- Credential registry with env var names, storage targets, rotation expectations, and human-gated setup notes.
- Handoff protocol generator so every agent reports in the same format.
- Supabase CRM timeline SQL migration for the MVP data model.
- n8n workflow specs for missed-call recovery, booking confirmation, escalation, and delivery sync.
- Documentation for account onboarding, security gates, and agent execution.

## Human-Gated Actions

Agents may prepare checklists, validate configuration, create scripts, and report status. The founder must complete billing, KYC, CAPTCHA, 2FA, legal terms, WhatsApp sender approval, production cutover, and final voice/tone approval.
