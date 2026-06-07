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

### OpenAI Checkpoint

Confirm these statuses without returning the secret value:

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
MODEL_ACCESS_STATUS:
PROJECT_NAME:
PROJECT_ID:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

### Next Outstanding Vendor: AWS

Start at:

https://console.aws.amazon.com/

Required founder actions:

1. Confirm account ownership and billing.
2. Enable MFA for root and administrator access.
3. Select the UAE region, normally `me-central-1`.
4. Create a private recordings bucket.
5. Enable S3 Block Public Access and versioning.
6. Create or select a KMS key.
7. Configure default SSE-KMS encryption.
8. Create a least-privilege runtime role.
9. Apply the repository bucket and lifecycle policies after substituting the
   approved resource identifiers.
10. Enable access logging or CloudTrail data events.

Required non-secret outputs:

```text
AWS_ACCOUNT_ID:
AWS_REGION:
AWS_RECORDINGS_BUCKET:
AWS_RECORDINGS_ROLE_ARN:
AWS_KMS_KEY_ARN:
TENANT_ID:
AWS_ADMIN_USER_EMAIL:
BILLING_ALERT_EMAIL:
RETENTION_DAYS:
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
the AqionVox vendor onboarding workflow from AWS. Guide me through founder-only
console steps, record only non-secret identifiers and statuses, and implement
all repository-side configuration and validation that can be completed safely.
```
