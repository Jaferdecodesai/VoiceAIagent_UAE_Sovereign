# AqionVox Repository Instructions

## Project

This repository contains the AqionVox UAE-compliant voice AI MVP architecture,
implementation operating system, security controls, vendor onboarding material,
and generated reports.

## Start Here

Before making changes, read:

1. `docs/CHAT_CONTINUITY.md`
2. `docs/REMOTE_WORKSPACE.md`
3. `docs/AqionVox_Final_MVP_Architecture_and_Agent_Automation_Plan.md`
4. `vendor_onboarding/AqionVox_Vendor_Onboarding_Matrix.md`

## Command Convention

On the original development computer, `/Users/user/.codex/RTK.md` requires shell
commands to be prefixed with `rtk`. If `rtk` is installed, use it. On another
computer where `rtk` is unavailable, run the underlying command directly.

## Security

- Never commit `.env.local`, `.env.*`, API keys, passwords, OTPs, tokens, or
  webhook secrets.
- Record secret status and storage location, not secret values.
- Stop for founder action at payment, CAPTCHA, OTP, MFA, KYC, legal acceptance,
  sender approval, and production cutover.
- Keep service-role keys and provider credentials server-side.
- Preserve tenant isolation, webhook authentication, idempotency, private
  recording storage, and WhatsApp consent controls.

## Engineering

- Follow existing repository patterns and keep changes scoped.
- Use `apply_patch` for manual file edits.
- Do not revert unrelated user changes.
- Add or update tests when behavior changes.
- Run validation before committing.
- Keep generated Markdown/PDF source pairs consistent when changing reports.

## Validation

```bash
python3 -m agent_os.cli status
python3 -m compileall -q agent_os aqionvox_security scripts
python3 -m pytest -q
```

If `pytest` is unavailable, install the development dependencies in an isolated
environment or run the direct test functions as documented in the continuity
file.

## Git

- Default branch: `main`
- Remote: `https://github.com/jafernazeer/AqionVoxUAECompliant`
- Pull before starting work on another computer.
- Commit and push completed work before switching computers.
