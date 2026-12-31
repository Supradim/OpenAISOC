"""OpenAISOC command line interface."""
from __future__ import annotations

import argparse
import json
import sys

from . import __version__
from .connectors.base import MockConnector
from .core.agent import Agent
from .core.policy import Policy
from .llm.base import MockLLM


def _agent(provider: str) -> Agent:
    if provider != "mock":
        raise SystemExit(f"provider '{provider}' not wired yet (v0.1). Try: --provider mock")
    return Agent(llm=MockLLM(), connectors=[MockConnector()], policy=Policy(auto_approve_max=None))


def cmd_demo(args: argparse.Namespace) -> int:
    agent = _agent(args.provider)
    connector = MockConnector()
    alerts = connector.fetch_alerts(limit=args.limit)
    case, report = agent.run(alerts)
    if args.json:
        print(json.dumps(case.to_dict(), indent=2, ensure_ascii=False))
    else:
        print(report)
        print("\n--- Timeline ---")
        for ev in case.timeline:
            print(f"{ev['ts']}  {ev['event']}  { {k: v for k, v in ev.items() if k not in ('ts', 'event')} }")
    return 0


def cmd_doctor(_: argparse.Namespace) -> int:
    print(f"OpenAISOC {__version__}")
    print("llm providers: mock (available), openai/anthropic/ollama (planned v0.1)")
    print("connectors: mock (available), siem/edr/ti (planned)")
    print("OK: demo runs offline")
    return 0


def cmd_serve(args: argparse.Namespace) -> int:
    print("API/Console server is planned for v0.4.0. See docs/ROADMAP.md", file=sys.stderr)
    return 1


def main(argv: list[str] | None = None) -> int:
    p = argparse.ArgumentParser(prog="openaisoc", description="OpenAISOC - open-source AI SOC")
    p.add_argument("--version", action="version", version=__version__)
    sub = p.add_subparsers(dest="cmd", required=True)

    d = sub.add_parser("demo", help="run the offline end-to-end demo")
    d.add_argument("--provider", default="mock")
    d.add_argument("--limit", type=int, default=10)
    d.add_argument("--json", action="store_true")
    d.set_defaults(func=cmd_demo)

    doc = sub.add_parser("doctor", help="check configuration and dependencies")
    doc.set_defaults(func=cmd_doctor)

    s = sub.add_parser("serve", help="start API + console (planned)")
    s.add_argument("--host", default="127.0.0.1")
    s.add_argument("--port", type=int, default=8000)
    s.set_defaults(func=cmd_serve)

    args = p.parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    raise SystemExit(main())
