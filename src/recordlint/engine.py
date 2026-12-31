"""Load rule sets and apply them to records."""

from __future__ import annotations

import json
import re
import tomllib
from collections.abc import Iterable
from dataclasses import dataclass
from importlib.resources import files
from pathlib import Path
from typing import Any

SEVERITIES = ("low", "medium", "high")
DEFAULT_TEXT_FIELDS = ("text", "content", "description", "summary", "body", "notes", "message")
DEFAULT_SUBJECT_FIELDS = ("id", "name", "path")


@dataclass(frozen=True)
class Rule:
    code: str
    severity: str
    pattern: re.Pattern[str]
    message: str
    fix: str


@dataclass(frozen=True)
class Ruleset:
    name: str
    description: str
    rules: tuple[Rule, ...]
    text_fields: tuple[str, ...]
    subject_fields: tuple[str, ...]
    failing_example: str
    passing_example: str


@dataclass(frozen=True)
class Finding:
    record: str
    code: str
    severity: str
    message: str
    fix: str


def ruleset_names() -> list[str]:
    """Return the names of the built-in rule sets."""
    folder = files("recordlint") / "rulesets"
    return sorted(
        item.name.removesuffix(".toml") for item in folder.iterdir() if item.name.endswith(".toml")
    )


def load_ruleset(name: str) -> Ruleset:
    """Load a built-in rule set by name, or a custom one from a .toml path."""
    if name.endswith(".toml"):
        path = Path(name)
        return _parse(path.stem, path.read_text(encoding="utf-8"))
    if name not in ruleset_names():
        raise ValueError(f"unknown rule set: {name} (see 'recordlint list')")
    source = files("recordlint") / "rulesets" / f"{name}.toml"
    return _parse(name, source.read_text(encoding="utf-8"))


def check(ruleset: Ruleset, records: Iterable[dict[str, Any]]) -> list[Finding]:
    """Return one finding for each rule that matches a record."""
    findings = []
    for index, record in enumerate(records, start=1):
        parts = [str(record[field]) for field in ruleset.text_fields if record.get(field)]
        text = "\n".join(parts) or json.dumps(record, sort_keys=True, default=str)
        subject = next(
            (str(record[f]).strip() for f in ruleset.subject_fields if _has_text(record.get(f))),
            str(index),
        )
        findings.extend(
            Finding(subject, rule.code, rule.severity, rule.message, rule.fix)
            for rule in ruleset.rules
            if rule.pattern.search(text)
        )
    return findings


def _has_text(value: Any) -> bool:
    return value is not None and bool(str(value).strip())


def _parse(name: str, source: str) -> Ruleset:
    data = tomllib.loads(source)
    try:
        rules = tuple(
            Rule(
                code=item["code"],
                severity=item["severity"],
                pattern=re.compile(item["pattern"], re.IGNORECASE | re.MULTILINE),
                message=item["message"],
                fix=item["fix"],
            )
            for item in data["rules"]
        )
    except KeyError as exc:
        raise ValueError(f"{name}: missing {exc.args[0]!r}") from exc
    except re.error as exc:
        raise ValueError(f"{name}: invalid pattern: {exc}") from exc
    for rule in rules:
        if rule.severity not in SEVERITIES:
            raise ValueError(f"{name}: unknown severity {rule.severity!r}")
    return Ruleset(
        name=name,
        description=data.get("description", ""),
        rules=rules,
        text_fields=tuple(data.get("text_fields", DEFAULT_TEXT_FIELDS)),
        subject_fields=tuple(data.get("subject_fields", DEFAULT_SUBJECT_FIELDS)),
        failing_example=data.get("failing_example", ""),
        passing_example=data.get("passing_example", ""),
    )
