# Vercel Environment Setup

Owner agents: Credential Broker Agent and Observability Agent.

## Use Case

Centralize runtime configuration for the AqionVox MVP app, webhooks, CRM dashboard, workflow integrations, and health checks.

## Required Founder Fields

```text
VERCEL_PROJECT_ID:
VERCEL_TEAM_ID:
VERCEL_TOKEN:
APP_BASE_URL:
GITHUB_REPO_URL:
PRODUCTION_DOMAIN:
```

## Environment Groups

- `development`: local and preview testing.
- `preview`: staging tenant and webhook testing.
- `production`: pilot customer traffic only after approval.

## Required Checks

- `APP_BASE_URL` points to the correct deployment.
- Webhook URLs use HTTPS.
- Secrets are added through Vercel env vars, not committed to git.
- Health endpoint returns `200`.
- Deployment logs are readable by the Observability Agent.
