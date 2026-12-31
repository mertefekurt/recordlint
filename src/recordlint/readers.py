"""Read records from text, CSV, JSON, and JSONL files."""

from __future__ import annotations

import csv
import json
from pathlib import Path
from typing import Any

FORMATS = {".csv": "csv", ".json": "json", ".jsonl": "jsonl", ".ndjson": "jsonl"}


def read_records(path: Path, file_format: str | None = None) -> list[dict[str, Any]]:
    """Read a file, using its extension when no format is given."""
    file_format = file_format or FORMATS.get(path.suffix.lower(), "text")
    if file_format == "csv":
        with path.open(encoding="utf-8", newline="") as handle:
            return list(csv.DictReader(handle))

    content = path.read_text(encoding="utf-8")
    if file_format == "json":
        data = json.loads(content)
        records = data if isinstance(data, list) else [data]
    else:
        lines = [(n, line.strip()) for n, line in enumerate(content.splitlines(), 1)]
        lines = [(n, line) for n, line in lines if line]
        if file_format == "text":
            return [{"id": f"line {n}", "text": line} for n, line in lines]
        records = [json.loads(line) for _, line in lines]
    if not all(isinstance(record, dict) for record in records):
        raise ValueError("every record must be a JSON object")
    return records
