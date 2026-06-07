from agent_os.data import AGENTS, TASKS
from agent_os.accounts import VENDOR_ACCOUNTS, render_account_checklist
from agent_os.orchestrator import blank_handoff, export_json, next_unblocked_tasks, render_week, tasks_for_agent, validate_plan


def test_plan_validates():
    assert validate_plan() == []


def test_every_agent_has_task_or_is_coordination_ready():
    agent_names = {agent.name for agent in AGENTS}
    task_agents = {agent for task in TASKS for agent in task.agents}
    assert task_agents <= agent_names


def test_week_render_includes_week_one_task():
    rendered = render_week(1)
    assert "W1-T1" in rendered
    assert "Create vendor accounts" in rendered


def test_agent_task_lookup():
    tasks = tasks_for_agent("Supabase CRM Agent")
    assert any(task.id == "W4-T1" for task in tasks)


def test_task_handoff_prefills_credentials():
    rendered = blank_handoff("W3-T1")
    assert "DEEPGRAM_API_KEY" in rendered
    assert "Speech and Arabic Quality Agent" in rendered


def test_next_unblocked_tasks_after_week_one_accounts():
    tasks = next_unblocked_tasks({"W1-T1"})
    task_ids = {task.id for task in tasks}
    assert {"W1-T2", "W1-T3", "W1-T4"}.issubset(task_ids)
    assert "W2-T1" not in task_ids


def test_export_json_contains_agents():
    exported = export_json()
    assert "AqionOps Supervisor Agent" in exported
    assert "handoff_template" in exported


def test_vendor_account_checklists_have_env_vars():
    assert all(account.env_vars for account in VENDOR_ACCOUNTS)
    rendered = render_account_checklist(VENDOR_ACCOUNTS[0])
    assert "Human steps" in rendered
    assert "Env vars" in rendered
