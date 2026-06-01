from __future__ import annotations

import argparse
import sys

from .core import analyze, render_brief, plan


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="patchpilot", description="Tiny maintainer briefs from issue text and failing logs")
    sub = parser.add_subparsers(dest="cmd", required=True)

    analyze_p = sub.add_parser("analyze", help="Analyze issue text or a failure log")
    analyze_p.add_argument("text", help="Issue text, stack trace, or failure log")

    plan_p = sub.add_parser("plan", help="Turn analysis into a short repair checklist")
    plan_p.add_argument("text", help="Issue text, stack trace, or failure log")

    emit_p = sub.add_parser("emit", help="Emit a markdown maintainer brief")
    emit_p.add_argument("text", help="Issue text, stack trace, or failure log")
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    if args.cmd == "analyze":
        result = analyze(args.text)
        print(result)
        return 0
    if args.cmd == "plan":
        result = analyze(args.text)
        for item in plan(result):
            print(f"- {item}")
        return 0
    if args.cmd == "emit":
        result = analyze(args.text)
        print(render_brief(result))
        return 0
    return 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
