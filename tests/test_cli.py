import json
from pathlib import Path

import pytest

from recordlint.cli import main

BAD = "endpoint /export timeout none deadline missing cancellation unknown"
CUSTOM = """
[[rules]]
code = "todo"
severity = "low"
pattern = '\\bTODO\\b'
message = "Unfinished note"
fix = "Finish or remove it"
"""


@pytest.mark.parametrize(
    ("filename", "content"),
    [
        ("a.txt", BAD),
        ("a.csv", f"id,text\nexport,{BAD}\n"),
        ("a.json", json.dumps([{"id": "export", "text": BAD}])),
        ("a.jsonl", json.dumps({"id": "export", "text": BAD}) + "\n"),
    ],
)
def test_check_formats(tmp_path: Path, capsys, filename: str, content: str) -> None:
    path = tmp_path / filename
    path.write_text(content)
    assert main(["check", "api-timeout-check", str(path), "--json"]) == 1
    codes = [item["code"] for item in json.loads(capsys.readouterr().out)]
    assert codes == ["missing-timeout", "missing-deadline", "unknown-cancel"]


def test_custom_ruleset_and_threshold(tmp_path: Path) -> None:
    rules = tmp_path / "notes.toml"
    rules.write_text(CUSTOM)
    notes = tmp_path / "notes.txt"
    notes.write_text("TODO write this")
    assert main(["check", str(rules), str(notes)]) == 0
    assert main(["check", str(rules), str(notes), "--fail-on", "low"]) == 1


@pytest.mark.parametrize("content", ["[1]", "{"])
def test_bad_input(tmp_path: Path, capsys, content: str) -> None:
    path = tmp_path / "bad.json"
    path.write_text(content)
    assert main(["check", "api-timeout-check", str(path)]) == 2
    assert "recordlint:" in capsys.readouterr().err


def test_list_and_show(capsys) -> None:
    assert main(["list", "timeout"]) == 0
    assert main(["show", "api-timeout-check"]) == 0
    assert "missing-deadline" in capsys.readouterr().out
