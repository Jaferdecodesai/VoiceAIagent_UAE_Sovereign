from __future__ import annotations

from dataclasses import dataclass

from agent_os.accounts import VENDOR_ACCOUNTS, VendorAccountChecklist


ACCOUNT_EMAIL = "Jaferm@aqionlabs.com"


@dataclass(frozen=True)
class VendorOnboardingAgent:
    vendor: str
    agent_name: str
    mission: str
    stop_points: tuple[str, ...]
    output_file: str


DEFAULT_STOP_POINTS = (
    "OTP or email verification",
    "CAPTCHA or bot challenge",
    "Credit-card entry or payment authorization",
    "KYC, business verification, legal acceptance, or production access approval",
    "Any prompt requesting a raw secret to be pasted into chat",
)


def agent_for_account(account: VendorAccountChecklist) -> VendorOnboardingAgent:
    normalized = account.vendor.lower().replace("/", "-").replace(" ", "-")
    return VendorOnboardingAgent(
        vendor=account.vendor,
        agent_name=f"{account.vendor} Onboarding Agent",
        mission=(
            f"Use browser-assisted setup to create or configure the {account.vendor} account for AqionVox, "
            "generate the required identifiers/API keys where permitted, and stop at human-gated steps."
        ),
        stop_points=DEFAULT_STOP_POINTS,
        output_file=f"vendor_onboarding/{normalized}.md",
    )


def all_vendor_agents() -> tuple[VendorOnboardingAgent, ...]:
    return tuple(agent_for_account(account) for account in VENDOR_ACCOUNTS)
