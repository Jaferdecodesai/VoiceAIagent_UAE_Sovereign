from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal


HumanGate = Literal[
    "account_ownership",
    "billing",
    "kyc",
    "captcha",
    "two_factor_auth",
    "legal_terms",
    "production_cutover",
    "tone_approval",
    "sender_approval",
    "go_live",
]


@dataclass(frozen=True)
class AgentSpec:
    name: str
    owns: str
    primary_tools: tuple[str, ...]
    human_input: tuple[str, ...]
    prompt: str


@dataclass(frozen=True)
class CredentialSpec:
    name: str
    owner_agent: str
    purpose: str
    required_by_week: int
    storage_target: str
    rotation: str
    human_gates: tuple[HumanGate, ...] = ()


@dataclass(frozen=True)
class TaskSpec:
    id: str
    week: int
    title: str
    description: str
    agents: tuple[str, ...]
    required_handoff: str
    dependencies: tuple[str, ...] = ()
    credentials: tuple[str, ...] = ()
    human_gates: tuple[HumanGate, ...] = ()
    acceptance: tuple[str, ...] = field(default_factory=tuple)


@dataclass(frozen=True)
class Handoff:
    task: str
    owner: str
    inputs_received: str = ""
    actions_completed: str = ""
    artifacts_created: str = ""
    env_vars_required: str = ""
    tests_run: str = ""
    risks_or_blockers: str = ""
    next_agent: str = ""
    human_approval_needed: str = ""

    def render(self) -> str:
        return "\n".join(
            [
                f"TASK: {self.task}",
                f"OWNER: {self.owner}",
                f"INPUTS RECEIVED: {self.inputs_received}",
                f"ACTIONS COMPLETED: {self.actions_completed}",
                f"ARTIFACTS CREATED: {self.artifacts_created}",
                f"ENV VARS REQUIRED: {self.env_vars_required}",
                f"TESTS RUN: {self.tests_run}",
                f"RISKS / BLOCKERS: {self.risks_or_blockers}",
                f"NEXT AGENT: {self.next_agent}",
                f"HUMAN APPROVAL NEEDED: {self.human_approval_needed}",
            ]
        )
