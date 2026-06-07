from __future__ import annotations

from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from agent_os.accounts import VENDOR_ACCOUNTS, VendorAccountChecklist
from agent_os.vendor_onboarding_agents import ACCOUNT_EMAIL, DEFAULT_STOP_POINTS, agent_for_account

OUT_DIR = ROOT / "vendor_onboarding"


def checkbox(items: tuple[str, ...]) -> str:
    return "\n".join(f"- [ ] {item}" for item in items)


def field_block(fields: tuple[str, ...]) -> str:
    return "\n".join(f"{field}: " for field in fields)


def render_vendor_doc(account: VendorAccountChecklist) -> str:
    agent = agent_for_account(account)
    return f"""# {agent.agent_name}

Vendor: {account.vendor}
Owner agent: {account.owner_agent}
Login email to use: {ACCOUNT_EMAIL}
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

{agent.mission}

## Account Links

- Signup URL: {account.signup_url}
- Docs URL: {account.docs_url}

## Required Plan / Region

{account.plan_or_region}

## Automation Steps

{checkbox(account.human_steps)}
- [ ] Navigate to dashboard/settings/API-key area after account access is available.
- [ ] Generate the required API key or token only if the vendor permits it before payment/KYC.
- [ ] Store secret values in the approved vault/Vercel env/n8n credential store, not in this file.
- [ ] Record only non-secret identifiers and status fields below.
- [ ] Run validation checks listed in this document.

## Stop And Ask Founder

{checkbox(DEFAULT_STOP_POINTS)}

## Required API Scopes / Permissions

{checkbox(account.api_scopes_or_permissions)}

## Webhook / Callback URLs

{checkbox(account.webhook_or_callback_urls or ("Not required for this vendor.",))}

## Validation Checks

{checkbox(account.validation_checks)}

## Blockers

{checkbox(account.blockers or ("No vendor-specific blocker identified beyond the standard stop points.",))}

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
{field_block(account.env_vars)}
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure {account.vendor} account and credentials
OWNER: {agent.agent_name}
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: {", ".join(account.env_vars)}
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
"""


def render_master_doc() -> str:
    rows = [
        "| Vendor | Agent | Output doc | API/env vars | Human stop points |",
        "|---|---|---|---|---|",
    ]
    for account in VENDOR_ACCOUNTS:
        agent = agent_for_account(account)
        rows.append(
            f"| {account.vendor} | {agent.agent_name} | `{agent.output_file}` | `{', '.join(account.env_vars)}` | OTP, CAPTCHA, payment, KYC/legal |"
        )
    return """# AqionVox Vendor Onboarding Agent Pack

This pack assigns one AI onboarding agent per vendor integration. Agents may navigate setup, prepare account configuration, generate keys when allowed, and validate non-secret identifiers. They must stop for OTP, CAPTCHA, payment card entry, KYC, legal terms, and production access approval.

Do not write the founder-provided password into any generated document, repository file, screenshot, or chat message.

## Vendor Agent Map

""" + "\n".join(rows) + """

## OpenAI Platform Status

The OpenAI Platform key `aqionvox-mvp-agent-os` was created through the OpenAI Platform connector for the connected Aqionlabs organization/project. The local decrypted key was written to `.env.local`, which is ignored by Git.

## Execution Order

1. OpenAI Platform
2. AWS
3. Vercel
4. Supabase
5. Retell AI
6. Vapi
7. Deepgram
8. Jais/Core42
9. ElevenLabs
10. n8n
11. WhatsApp Provider
12. Cal.com if scheduling pilots are active
13. Vantage when cost monitoring is ready

## Founder OTP / Payment Log

```text
VENDOR:
OTP_CODE:
OTP_EXPIRES_AT:
PAYMENT_STEP_REACHED:
FOUNDER_PAYMENT_COMPLETED:
KYC_STEP_REACHED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
NOTES:
```
"""


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    for account in VENDOR_ACCOUNTS:
        agent = agent_for_account(account)
        (ROOT / agent.output_file).write_text(render_vendor_doc(account), encoding="utf-8")
    (OUT_DIR / "README.md").write_text(render_master_doc(), encoding="utf-8")
    print(OUT_DIR)


if __name__ == "__main__":
    main()
