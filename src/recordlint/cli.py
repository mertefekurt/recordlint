"""Command-line interface."""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

import recordlint
from recordlint.engine import SEVERITIES, check, load_ruleset, ruleset_names
from recordlint.readers import read_records


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="recordlint", description=recordlint.__doc__)
    parser.add_argument("--version", action="version", version=f"%(prog)s {recordlint.__version__}")
    commands = parser.add_subparsers(dest="command", required=True)

    listing = commands.add_parser("list", help="list the built-in rule sets")
    listing.add_argument("search", nargs="?", default="", help="only show matching rule sets")

    show = commands.add_parser("show", help="show the rules in a rule set")
    show.add_argument("ruleset", help="rule set name or path to a .toml file")

    run = commands.add_parser("check", help="check a file")
    run.add_argument("ruleset", help="rule set name or path to a .toml file")
    run.add_argument("input", type=Path, help="text, CSV, JSON, or JSONL file")
    run.add_argument("--format", choices=("text", "csv", "json", "jsonl"), help="input format")
    run.add_argument("--json", action="store_true", help="print findings as JSON")
    run.add_argument(
        "--fail-on",
        choices=SEVERITIES,
        default="high",
        help="lowest severity that returns exit code 1 (default: high)",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.command == "list":
            return _list(args.search.lower())
        if args.command == "show":
            return _show(args.ruleset)
        return _check(args)
    except (OSError, ValueError) as exc:
        print(f"recordlint: {exc}", file=sys.stderr)
        return 2


def _list(search: str) -> int:
    for name in ruleset_names():
        description = load_ruleset(name).description
        if search in name or search in description.lower():
            print(f"{name:<28}{description}")
    return 0


def _show(name: str) -> int:
    ruleset = load_ruleset(name)
    print(ruleset.description)
    for rule in ruleset.rules:
        print(f"\n{rule.severity:<8}{rule.code}\n        {rule.message}. {rule.fix}.")
    if ruleset.failing_example:
        print(f"\nfails:  {ruleset.failing_example}")
    if ruleset.passing_example:
        print(f"passes: {ruleset.passing_example}")
    return 0


def _check(args: argparse.Namespace) -> int:
    findings = check(load_ruleset(args.ruleset), read_records(args.input, args.format))
    if args.json:
        print(json.dumps([asdict(finding) for finding in findings], indent=2))
    elif not findings:
        print("No problems found.")
    else:
        for item in findings:
            print(f"{item.record}  {item.severity:<8}{item.code}: {item.message}. {item.fix}.")
    limit = SEVERITIES.index(args.fail_on)
    return int(any(SEVERITIES.index(finding.severity) >= limit for finding in findings))
