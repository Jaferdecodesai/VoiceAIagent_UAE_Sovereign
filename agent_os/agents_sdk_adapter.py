from __future__ import annotations

from agent_os.data import AGENTS


def build_agents_sdk_prompt_bundle() -> dict[str, str]:
    """Return agent instructions for use in an OpenAI Agents SDK app.

    The project can run without the optional `openai-agents` dependency; this
    adapter keeps the runtime prompt bundle deterministic and easy to import
    when the live agent service is wired later.
    """

    return {agent.name: agent.prompt for agent in AGENTS}


def recommended_handoff_policy() -> str:
    return (
        "Use the handoff template exactly. Do not include secret values. "
        "Escalate only for account ownership, billing, KYC, CAPTCHA, 2FA, "
        "legal terms, WhatsApp sender approval, production cutover, tone "
        "approval, and go-live approval."
    )
