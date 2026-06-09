# AWS UAE Recording Storage Setup

Owner agent: Cloud Infrastructure Agent.

## Use Case

Store call recordings, transcript exports, and signed URL references for AqionVox pilots in a Europe (Frankfurt) AWS region where available.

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
- Confirm `AWS_REGION`, default `eu-central-1` if available for required services.
- Create private recordings bucket.
- Enable block public access.
- Enable bucket versioning.
- Create or select a KMS key for recordings and transcripts.
- Enable server-side encryption with KMS.
- Apply `recordings-bucket-policy.json`.
- Apply `recordings-lifecycle.json`.
- Enable access logs or CloudTrail object-level logging.
- Create a server-side runtime role with a trust policy restricted to the
  approved deployment workload. Do not use a wildcard principal or create
  long-lived access keys for this role.
- Attach `recordings-runtime-role-policy.json` to allow only tenant-prefixed S3
  access and KMS use through S3 in the approved region.
- Do not grant runtime `s3:DeleteObject`; deletion must be an audited admin workflow.
- Store resulting env vars outside the repo.

## Policy Substitution

Replace every placeholder before applying a policy:

```text
${AWS_REGION}
${AWS_RECORDINGS_BUCKET}
${AWS_RECORDINGS_ROLE_ARN}
${AWS_KMS_KEY_ARN}
${TENANT_ID}
```

Validate the rendered JSON and inspect the final IAM simulation before
attaching it. Never commit rendered policies containing account identifiers.

## Runtime Authentication

Prefer temporary credentials obtained through workload identity:

- AWS-hosted runtime: use an ECS task role, Lambda execution role, or EC2
  instance profile.
- External CI or hosting: use an OIDC-federated IAM role restricted by issuer,
  audience, project, and branch or environment claims.

Only create an IAM user and access key if the selected host cannot use workload
identity. Treat that as a temporary exception, scope the user to the same
runtime policy, and record a rotation deadline.

## Validation

- Public access block is enabled.
- Test encrypted object upload succeeds through least-privilege role.
- Test unencrypted object upload fails.
- Test cross-tenant prefix upload fails.
- Test runtime object delete fails.
- Test KMS use outside S3 or outside `AWS_REGION` fails.
- Unsigned public object URL fails.
- Signed URL expires as expected.
- Lifecycle policy is attached.
