# AWS Onboarding Agent

Vendor: AWS
Owner agent: Cloud Infrastructure Agent
Login email to use: Jaferm@aqionlabs.com
Password handling: use the founder-provided password only in the browser session; do not paste it into docs, chat, screenshots, or logs.

## Mission

Use browser-assisted setup to create or configure the AWS account for AqionVox, generate the required identifiers/API keys where permitted, and stop at human-gated steps.

## Account Links

- Signup URL: https://aws.amazon.com/
- Docs URL: https://docs.aws.amazon.com/AmazonS3/latest/userguide/create-bucket-overview.html

## Required Plan / Region

Use Europe (Frankfurt) region where supported; default env value is eu-central-1.

## Automation Steps

- [ ] Create/own AWS account
- [ ] Add billing method
- [ ] Enable MFA on root and admin users
- [ ] Approve IAM role creation
- [ ] Navigate to dashboard/settings/API-key area after account access is available.
- [ ] Generate the required API key or token only if the vendor permits it before payment/KYC.
- [ ] Store secret values in the approved vault/Vercel env/n8n credential store, not in this file.
- [ ] Record only non-secret identifiers and status fields below.
- [ ] Run validation checks listed in this document.

## Stop And Ask Founder

- [ ] OTP or email verification
- [ ] CAPTCHA or bot challenge
- [ ] Credit-card entry or payment authorization
- [ ] KYC, business verification, legal acceptance, or production access approval
- [ ] Any prompt requesting a raw secret to be pasted into chat

## Required API Scopes / Permissions

- [ ] S3 create/read/write for recordings bucket
- [ ] IAM role administration during setup
- [ ] CloudWatch/logging access

## Webhook / Callback URLs

- [ ] Not required for this vendor.

## Validation Checks

- [ ] Confirm selected region before bucket creation
- [ ] Confirm S3 encryption, access logs, lifecycle, and public access block

## Blockers

- [ ] Founder must own billing and MFA; agents must not use root credentials.

## Founder Fields To Return

```text
ACCOUNT_STATUS:
PAYMENT_STATUS:
OTP_REQUIRED:
KYC_REQUIRED:
LEGAL_TERMS_ACCEPTED_BY_FOUNDER:
API_KEY_STATUS:
SECRET_STORAGE_LOCATION:
AWS_REGION: 
AWS_RECORDINGS_BUCKET: 
AWS_RECORDINGS_ROLE_ARN: 
AWS_ACCESS_KEY_ID: 
AWS_SECRET_ACCESS_KEY: 
NON_SECRET_IDS:
VALIDATION_RESULT:
NEXT_BLOCKER:
```

## Agent Handoff

```text
TASK: Create/configure AWS account and credentials
OWNER: AWS Onboarding Agent
INPUTS RECEIVED: Founder login email, founder-provided password, signup/docs URLs, required env vars
ACTIONS COMPLETED:
ARTIFACTS CREATED:
ENV VARS REQUIRED: AWS_REGION, AWS_RECORDINGS_BUCKET, AWS_RECORDINGS_ROLE_ARN, AWS_ACCESS_KEY_ID, AWS_SECRET_ACCESS_KEY
TESTS RUN:
RISKS / BLOCKERS:
NEXT AGENT: Credential Broker Agent
HUMAN APPROVAL NEEDED: OTP/payment/KYC/legal/production access if triggered
```
