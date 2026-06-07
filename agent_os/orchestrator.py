from __future__ import annotations

from collections import defaultdict
from dataclasses import asdict
import json

from agent_os.data import AGENTS, CREDENTIALS, HANDOFF_TEMPLATE, TASKS
from agent_os.models import AgentSpec, CredentialSpec, Handoff, TaskSpec


def agents_by_name() -> dict[str, AgentSpec]:
    return {agent.name: agent for agent in AGENTS}


def credentials_by_name() -> dict[str, CredentialSpec]:
    return {credential.name: credential for credential in CREDENTIALS}


def tasks_by_id() -> dict[str, TaskSpec]:
    return {task.id: task for task in TASKS}


def tasks_for_week(week: int) -> list[TaskSpec]:
    return [task for task in TASKS if task.week == week]


def tasks_for_agent(agent_name: str) -> list[TaskSpec]:
    return [task for task in TASKS if agent_name in task.agents]


def validate_plan() -> list[str]:
    errors: list[str] = []
    agent_names = set(agents_by_name())
    credential_names = set(credentials_by_name())
    task_ids = set(tasks_by_id())

    for task in TASKS:
        for agent in task.agents:
            if agent not in agent_names:
                errors.append(f"{task.id} references unknown agent: {agent}")
        for dependency in task.dependencies:
            if dependency not in task_ids:
                errors.append(f"{task.id} references unknown dependency: {dependency}")
        for credential in task.credentials:
            if credential not in credential_names:
                errors.append(f"{task.id} references unknown credential: {credential}")
        for dependency in task.dependencies:
            dependency_week = tasks_by_id()[dependency].week
            if dependency_week > task.week:
                errors.append(f"{task.id} depends on future task {dependency}")
    return errors


def dependency_layers() -> dict[int, list[str]]:
    by_week: dict[int, list[str]] = defaultdict(list)
    for task in TASKS:
        by_week[task.week].append(task.id)
    return dict(sorted(by_week.items()))


def render_agent(agent_name: str) -> str:
    agent = agents_by_name()[agent_name]
    assigned_tasks = tasks_for_agent(agent_name)
    lines = [
        f"# {agent.name}",
        "",
        f"Owns: {agent.owns}",
        f"Primary tools: {', '.join(agent.primary_tools)}",
        f"Human input: {', '.join(agent.human_input)}",
        "",
        "System prompt:",
        agent.prompt,
        "",
        "Assigned tasks:",
    ]
    lines.extend(f"- {task.id} W{task.week}: {task.title}" for task in assigned_tasks)
    return "\n".join(lines)


def render_week(week: int) -> str:
    tasks = tasks_for_week(week)
    lines = [f"# Week {week}", ""]
    for task in tasks:
        lines.extend(
            [
                f"## {task.id}: {task.title}",
                task.description,
                f"Agents: {', '.join(task.agents)}",
                f"Dependencies: {', '.join(task.dependencies) if task.dependencies else 'None'}",
                f"Credentials: {', '.join(task.credentials) if task.credentials else 'None'}",
                f"Human gates: {', '.join(task.human_gates) if task.human_gates else 'None'}",
                f"Required handoff: {task.required_handoff}",
                "Acceptance:",
            ]
        )
        lines.extend(f"- {item}" for item in task.acceptance)
        lines.append("")
    return "\n".join(lines).strip()


def render_credentials() -> str:
    lines = ["# Credential Registry", ""]
    for credential in CREDENTIALS:
        gates = ", ".join(credential.human_gates) if credential.human_gates else "None"
        lines.append(
            f"- {credential.name}: owner={credential.owner_agent}; week={credential.required_by_week}; "
            f"store={credential.storage_target}; rotation={credential.rotation}; gates={gates}; purpose={credential.purpose}"
        )
    return "\n".join(lines)


def render_status() -> str:
    errors = validate_plan()
    lines = [
        "# AqionVox Agent OS Status",
        "",
        f"Agents: {len(AGENTS)}",
        f"Tasks: {len(TASKS)}",
        f"Credentials: {len(CREDENTIALS)}",
        f"Weeks: {', '.join(str(week) for week in dependency_layers())}",
        "",
    ]
    if errors:
        lines.append("Validation errors:")
        lines.extend(f"- {error}" for error in errors)
    else:
        lines.append("Validation: PASS")
    return "\n".join(lines)


def blank_handoff(task_id: str | None = None, owner: str | None = None) -> str:
    if not task_id and not owner:
        return HANDOFF_TEMPLATE
    task = tasks_by_id().get(task_id or "")
    return Handoff(
        task=f"{task.id}: {task.title}" if task else task_id or "",
        owner=owner or (task.agents[0] if task else ""),
        env_vars_required=", ".join(task.credentials) if task else "",
        human_approval_needed=", ".join(task.human_gates) if task and task.human_gates else "",
    ).render()


def next_unblocked_tasks(completed: set[str]) -> list[TaskSpec]:
    unblocked = [
        task
        for task in TASKS
        if task.id not in completed and all(dependency in completed for dependency in task.dependencies)
    ]
    if not unblocked:
        return []
    earliest_week = min(task.week for task in unblocked)
    return [task for task in unblocked if task.week == earliest_week]


def render_next(completed: set[str]) -> str:
    tasks = next_unblocked_tasks(completed)
    lines = ["# Next Unblocked Tasks", ""]
    if not tasks:
        lines.append("No unblocked tasks remain.")
        return "\n".join(lines)
    for task in tasks:
        gates = ", ".join(task.human_gates) if task.human_gates else "None"
        lines.append(f"- {task.id} W{task.week}: {task.title} | agents={', '.join(task.agents)} | human_gates={gates}")
    return "\n".join(lines)


def export_json() -> str:
    payload = {
        "agents": [asdict(agent) for agent in AGENTS],
        "credentials": [asdict(credential) for credential in CREDENTIALS],
        "tasks": [asdict(task) for task in TASKS],
        "handoff_template": HANDOFF_TEMPLATE,
    }
    return json.dumps(payload, indent=2, sort_keys=True)
