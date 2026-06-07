# AqionVox Approved Codex Build Skills

Prepared: 2026-05-31

## Purpose

This document records the active Codex skill cleanup performed for AqionVox and defines the current approved build-skill posture.

## Cleanup Policy Applied

Skills were removed from the active global Codex skill root when any of these matched:

- Mentions env, secrets, tokens, credentials, passwords, or common sensitive files.
- Mentions network transfer tools such as `curl`, `wget`, `scp`, `ftp`, `nc`, or `socat`.
- Mentions privilege or permission mutation patterns such as `sudo`, `chmod`, or `chown`.
- Includes `curl | bash` or similar pipe-to-shell installer patterns.
- Mentions `rm -rf`.
- Has `risk: critical`, `risk: offensive`, or `risk: unknown`.

The cleanup intentionally quarantined matching skills instead of permanently deleting them.

## Scope

Cleaned:

- `/Users/user/.codex/skills`, excluding `.system`

Not cleaned:

- `/Users/user/.codex/skills/.system`
- `/Users/user/.codex/plugins/cache/openai-curated`
- `/Users/user/.agents/skills`
- `/Users/user/Documents/AqionVoxUAECompliant/.codex/skills`

Reason: system and plugin skill folders are managed by Codex/plugin installation flows and should not be modified as part of a bulk third-party skill cleanup.

## Results

- Skills scanned in active global root, excluding `.system`: `2359`
- Skills quarantined: `1917`
- Already absent due to parent-directory moves: `7`
- Skills remaining active in global root, excluding `.system`: `432`
- Remaining flagged skills after verification: `0`

Remaining active global skills by risk metadata:

| Risk | Count |
|---|---:|
| safe | 340 |
| none | 13 |
| missing | 79 |

The `missing` risk group remains active only because it did not match the removal patterns and was not explicitly included in the removal rule. Treat those as usable only after local inspection.

## Audit Artifacts

- Removal manifest: `/Users/user/.codex/skill-audits/20260531-011358/remove-manifest.json`
- Keep manifest: `/Users/user/.codex/skill-audits/20260531-011358/keep-manifest.json`
- Quarantine result manifest: `/Users/user/.codex/skill-audits/20260531-011358/quarantine-results.json`
- Quarantine root: `/Users/user/.codex/quarantined-skills/20260531-011358`

## Current AqionVox Approved Core

These active skills are approved for AqionVox planning and implementation support under the current strict policy:

| Skill | Use |
|---|---|
| `architecture` | Architecture decisions, trade-offs, ADR-style reasoning. |
| `architecture-patterns` | Backend pattern selection and module boundaries. |
| `ai-agent-development` | Agent workflow design at a safe, non-operational level. |
| `product-manager` | MVP, roadmap, prioritization, and SaaS product judgment. |
| `workflow-patterns` | Task execution discipline and verification workflow guidance. |
| `accessibility-compliance-accessibility-audit` | Accessibility review support. |
| `aws-cost-cleanup` | Cost hygiene guidance without broad deployment authority. |
| `aws-cost-optimizer` | Cost baseline and optimization guidance. |
| `bash-defensive-patterns` | Defensive shell guidance. Inspect before using for executable changes. |
| `code-review-excellence` | Review posture and quality checks. |
| `dashboard-design` if present | Dashboard UX/product layout guidance. |

Project-local skill:

| Skill | Path | Use |
|---|---|---|
| `ui-ux-pro-max` | `/Users/user/Documents/AqionVoxUAECompliant/.codex/skills/ui-ux-pro-max/SKILL.md` | AqionVox UI and UX guidance. |

Plugin skills remain available through plugin-managed roots and should be preferred for official Vercel, Supabase, GitHub, security, and web-app workflows when the plugin is active.

## Important Removed Skills

Several previously used high-level AqionVox planning skills were removed because they matched the strict criteria, usually due to `risk: unknown` or secret/tool references:

- `autonomous-agents`
- `ai-agents-architect`
- `ai-engineer`
- `ai-engineering-toolkit`
- `backend-architect`
- `backend-dev-guidelines`
- `backend-development-feature-development`
- `data-engineer`
- `deployment-engineer`
- `deployment-procedures`
- `deployment-pipeline-design`
- `evaluation`
- `frontend-developer`
- `full-stack-orchestration-full-stack-feature`
- `kaizen`
- `plan-writing`
- `product-manager-toolkit`
- `project-development`
- `parallel-agents`
- `saas-mvp-launcher`
- `test-driven-development`
- `vibe-code-auditor`
- `voice-ai-development`
- `voice-ai-engine-development`
- `voice-agents`
- `workflow-automation`
- `workflow-orchestration-patterns`
- `whatsapp-automation`

Do not restore these in bulk. Restore only one skill at a time after reviewing its `SKILL.md` for risky commands, credentials handling, and operational scope.

## Restoration Policy

If a quarantined skill is needed later:

1. Read its `SKILL.md`.
2. Confirm it does not ask for raw secrets in chat.
3. Confirm it does not instruct unmanaged installer or destructive shell commands.
4. Confirm its risk classification is acceptable for the task.
5. Restore only that skill directory from the quarantine root.
6. Re-run the static scan against the restored skill.

## Operating Rule For AqionVox

Use active skills as advisory context only. Any cloud mutation, production credential work, WhatsApp send, webhook activation, or deployment action still requires:

- Narrow scope.
- Dry run or preview where supported.
- Human approval.
- Idempotency key where applicable.
- Written handoff with commands run and evidence.
