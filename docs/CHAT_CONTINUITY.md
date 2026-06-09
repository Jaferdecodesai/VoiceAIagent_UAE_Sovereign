# AqionVox Chat Continuity

Updated: 2026-06-07

This file preserves the actionable context of the current Codex conversation
so work can continue from another computer or a new thread. It is not a raw
chat transcript and contains no passwords, tokens, or API keys.

## Objective

Build the final AqionVox UAE MVP using the validated architecture, vendor
onboarding matrix, agent operating model, security controls, and implementation
plan contained in this repository.

## Decisions Made

- The GitHub project is private:
  `https://github.com/jafernazeer/AqionVoxUAECompliant`.
- `main` is the working branch.
- Live secrets must never be committed or pasted into chat.
- `.env.local` is local-only and ignored by Git.
- OpenAI onboarding is locally configured; billing and model access still need
  founder confirmation in the OpenAI console.
- The first outstanding vendor onboarding implementation task is AWS.
- AWS recording storage should use `me-central-1` where the required services
  are available.
- Runtime recording access must be tenant-prefixed, KMS-encrypted, private,
  logged, and unable to delete objects.
- Founder-only gates include payment, OTP, CAPTCHA, MFA, KYC, legal acceptance,
  production approval, and WhatsApp sender approval.

## Work Completed

- Created the vendor onboarding matrix in Markdown, CSV, and PDF.
- Created account-specific onboarding runbooks.
- Created the final MVP architecture and agent automation plan.
- Added webhook verification and WhatsApp opt-in/template security gates.
- Added Supabase CRM and security-hardening migrations.
- Added AWS bucket policy, lifecycle, and setup documentation.
- Ran the repository's 19 direct Python tests successfully.
- Scanned the repository for common credential patterns.
- Strengthened `.gitignore` for environment files, caches, logs, swap files,
  and OS metadata.
- Created and pushed the initial Git commit.

## Current Repository State

Repository:

```text
https://github.com/jafernazeer/AqionVoxUAECompliant
```

Initial project commit:

```text
c64e4d1 Initial AqionVox UAE MVP workspace
```

## Current Task

Continue Week 1 vendor onboarding.

### AWS Checkpoint (Completed)

AWS S3, KMS, and IAM user `aqionvox-worker` have been created in `eu-central-1`.
Bucket policy and lifecycle policies have been updated and applied.

### Next Outstanding Vendor: Supabase

Start at:

https://supabase.com/dashboard

Required founder actions:

1. Create a new organization and project.
2. Select the `eu-central-1` (Frankfurt) region to match AWS.
3. Save the `SUPABASE_SERVICE_ROLE_KEY` and `SUPABASE_JWT_SECRET` in `.env.local`.

Required non-secret outputs:

```text
SUPABASE_URL:
SUPABASE_ANON_KEY:
SUPABASE_PROJECT_REGION:
```

Secret values belong only in the approved secret store or `.env.local`.

## Primary Files

- `vendor_onboarding/AqionVox_Vendor_Onboarding_Matrix.md`
- `output/pdf/AqionVox_Vendor_Onboarding_Matrix.pdf`
- `docs/AqionVox_Final_MVP_Architecture_and_Agent_Automation_Plan.md`
- `output/pdf/AqionVox_Final_MVP_Architecture_and_Agent_Automation_Plan.pdf`
- `infrastructure/aws/setup-checklist.md`
- `infrastructure/aws/recordings-bucket-policy.json`
- `infrastructure/aws/recordings-runtime-role-policy.json`
- `infrastructure/aws/recordings-lifecycle.json`
- `docs/handoffs/W1-T2-aws-recording-storage-handoff.md`
- `docs/Founder_Input_Form.md`

## Resume Prompt

```text
Read AGENTS.md, docs/CHAT_CONTINUITY.md, and docs/REMOTE_WORKSPACE.md. Continue
the AqionVox vendor onboarding workflow from Supabase. Guide me through founder-only
console steps, record only non-secret identifiers and statuses, and implement
all repository-side configuration and validation that can be completed safely.
```
