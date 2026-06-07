# AqionVox Remote Workspace

This project is stored in the private GitHub repository:

https://github.com/jafernazeer/AqionVoxUAECompliant

## Continue From Another Computer

1. Sign in to GitHub as `jafernazeer`.
2. Install Git and the Codex app or Codex CLI.
3. Clone the private repository:

```bash
git clone https://github.com/jafernazeer/AqionVoxUAECompliant.git
cd AqionVoxUAECompliant
```

4. Open this directory as the Codex project.
5. Read these files before continuing:

```text
AGENTS.md
docs/CHAT_CONTINUITY.md
docs/AqionVox_Final_MVP_Architecture_and_Agent_Automation_Plan.md
vendor_onboarding/AqionVox_Vendor_Onboarding_Matrix.md
```

6. Create the local environment file:

```bash
cp .env.example .env.local
```

7. Populate `.env.local` from the approved password manager or vendor
   consoles. Never commit it.
8. Validate the workspace:

```bash
python3 -m agent_os.cli status
python3 -m agent_os.cli credentials
python3 -m compileall -q agent_os aqionvox_security scripts
```

If `pytest` is installed:

```bash
python3 -m pytest -q
```

## Secret Handling

GitHub contains every project artifact needed to understand and build the MVP,
but it intentionally excludes live credentials. The following must remain in a
password manager, vendor secret store, or local `.env.local`:

- OpenAI, AWS, Vercel, Retell, Vapi, Deepgram, Jais/Core42, and ElevenLabs keys
- Supabase service-role and JWT secrets
- n8n, WhatsApp provider, Cal.com, and Vantage tokens
- Webhook signing secrets

The names and expected storage locations are documented in `.env.example` and
the vendor onboarding matrix.

## Normal Cross-Computer Workflow

Before changing computers:

```bash
git status
git add -A
git commit -m "Describe the completed work"
git push
```

On the other computer:

```bash
git pull --ff-only
```

At the start of a new Codex chat, use:

```text
Open this repository and read AGENTS.md, docs/CHAT_CONTINUITY.md, and
docs/REMOTE_WORKSPACE.md. Continue the current AqionVox vendor onboarding task
from the recorded next action. Do not expose or commit secrets.
```
