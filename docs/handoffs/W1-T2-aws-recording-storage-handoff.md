# W1-T2 AWS UAE Recording Storage Handoff

## Current Status

Repository-side policy hardening is complete. AWS resource creation is blocked
at the founder-owned AWS sign-in, MFA, billing, and account-approval gate.

Start at:

https://console.aws.amazon.com/

## Founder Navigation

1. Sign in with the approved administrator identity and complete MFA.
2. Open the region selector and choose **Europe (Frankfurt) `eu-central-1`**.
3. Open **S3 > Buckets > Create bucket**.
4. Create a globally unique bucket with Block Public Access enabled.
5. Open the bucket and enable **Properties > Bucket Versioning**.
6. Open **KMS > Customer managed keys > Create key**.
7. Create a symmetric encrypt/decrypt key for recordings and note its ARN.
8. Return to **S3 > bucket > Properties > Default encryption** and select
   SSE-KMS with the approved key.
9. Open **IAM > Roles > Create role** and select the trust type for the actual
   deployment workload.
10. Attach the rendered `recordings-runtime-role-policy.json`.
11. Apply the rendered `recordings-bucket-policy.json` under
    **S3 > bucket > Permissions > Bucket policy**.
12. Apply `recordings-lifecycle.json` under
    **S3 > bucket > Management > Lifecycle rules**.
13. Enable CloudTrail S3 data events or approved access logging.

Do not create a wildcard role trust policy. Do not create long-lived access
keys when the deployment host supports workload identity.

## Required Non-Secret Outputs

```text
AWS_ACCOUNT_ID:
AWS_REGION: eu-central-1
AWS_RECORDINGS_BUCKET:
AWS_RECORDINGS_ROLE_ARN:
AWS_KMS_KEY_ARN:
TENANT_ID:
AWS_ADMIN_USER_EMAIL:
BILLING_ALERT_EMAIL:
RETENTION_DAYS:
RUNTIME_HOST:
RUNTIME_IDENTITY_TYPE:
```

## Repository Policies

- `infrastructure/aws/recordings-bucket-policy.json`
- `infrastructure/aws/recordings-runtime-role-policy.json`
- `infrastructure/aws/recordings-lifecycle.json`
- `infrastructure/aws/setup-checklist.md`

Replace placeholders locally, validate the rendered JSON, and apply it through
the approved administrator session. Do not commit rendered account identifiers
or secrets.

## Completion Evidence

- Public access block enabled.
- Versioning enabled.
- Default SSE-KMS uses the approved customer-managed key.
- Encrypted tenant-prefix upload succeeds.
- Unencrypted and wrong-key uploads fail.
- Cross-tenant list, read, and write fail.
- Runtime delete fails.
- KMS use outside S3 or the approved region fails.
- Lifecycle configuration is attached.
- CloudTrail S3 data events or approved access logging is enabled.
