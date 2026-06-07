from __future__ import annotations

import argparse
import sys

from agent_os.data import AGENTS
from agent_os.accounts import VENDOR_ACCOUNTS, accounts_by_vendor, render_account_checklist, render_all_account_checklists
from agent_os.orchestrator import (
    blank_handoff,
    export_json,
    render_agent,
    render_credentials,
    render_next,
    render_status,
    render_week,
)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="AqionVox agent implementation OS")
    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("status", help="Validate and summarize the agent OS")

    week_parser = subparsers.add_parser("week", help="Render tasks for a week")
    week_parser.add_argument("week", type=int, choices=range(1, 9))

    agent_parser = subparsers.add_parser("agent", help="Render one agent brief")
    agent_parser.add_argument("name", choices=[agent.name for agent in AGENTS])

    subparsers.add_parser("credentials", help="Render credential registry")

    next_parser = subparsers.add_parser("next", help="Render unblocked tasks after completed task IDs")
    next_parser.add_argument("--completed", nargs="*", default=[])

    subparsers.add_parser("export-json", help="Export agents, credentials, tasks, and handoff template as JSON")

    account_parser = subparsers.add_parser("account", help="Render vendor account onboarding checklist")
    account_parser.add_argument("vendor", nargs="?", default="all", help="Vendor name, or all")

    handoff_parser = subparsers.add_parser("handoff", help="Render blank or task-specific handoff")
    handoff_parser.add_argument("--task", default=None)
    handoff_parser.add_argument("--owner", default=None)

    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.command == "status":
        print(render_status())
    elif args.command == "week":
        print(render_week(args.week))
    elif args.command == "agent":
        print(render_agent(args.name))
    elif args.command == "credentials":
        print(render_credentials())
    elif args.command == "next":
        print(render_next(set(args.completed)))
    elif args.command == "export-json":
        print(export_json())
    elif args.command == "account":
        if args.vendor == "all":
            print(render_all_account_checklists())
        else:
            account = accounts_by_vendor().get(args.vendor.lower())
            if account is None:
                choices = ", ".join(account.vendor for account in VENDOR_ACCOUNTS)
                raise SystemExit(f"Unknown vendor {args.vendor!r}. Choices: {choices}")
            print(render_account_checklist(account))
    elif args.command == "handoff":
        print(blank_handoff(args.task, args.owner))
    else:
        return 2
    return 0


if __name__ == "__main__":
    sys.exit(main())
