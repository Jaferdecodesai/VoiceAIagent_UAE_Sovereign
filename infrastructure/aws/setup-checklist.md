# AWS UAE Recording Storage Setup

Owner agent: Cloud Infrastructure Agent.

## Use Case

Store call recordings, transcript exports, and signed URL references for AqionVox pilots in a UAE/Middle East AWS region where available.

## Required Founder Fields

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

## Implementation Steps

- Confirm AWS account ownership, billing, and MFA.
- Confirm `AWS_REGION`, default `me-central-1` if available for required services.
- Create private recordings bucket.
- Enable block public access.
- Enable bucket versioning.
- Create or select a KMS key for recordings and transcripts.
- Enable server-side encryption with KMS.
- Apply `recordings-bucket-policy.json`.
- Apply `recordings-lifecycle.json`.
- Enable access logs or CloudTrail object-level logging.
- Create least-privilege server-side role for `recordings/{TENANT_ID}/*` and `transcripts/{TENANT_ID}/*`.
- Do not grant runtime `s3:DeleteObject`; deletion must be an audited admin workflow.
- Store resulting env vars outside the repo.

## Validation

- Public access block is enabled.
- Test encrypted object upload succeeds through least-privilege role.
- Test unencrypted object upload fails.
- Test cross-tenant prefix upload fails.
- Test runtime object delete fails.
- Unsigned public object URL fails.
- Signed URL expires as expected.
- Lifecycle policy is attached.
