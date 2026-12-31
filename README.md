# recordlint

Checks short text records, such as endpoint notes, alert definitions, or rollout plans, against small sets of rules.

It comes with 95 rule sets, and you can write your own in a TOML file. It has no dependencies.

## Install

Requires Python 3.11 or newer.

```bash
git clone https://github.com/mertefekurt/recordlint.git
cd recordlint
python -m pip install .
```

## Use

Find a rule set and see what it checks:

```bash
recordlint list timeout
recordlint show api-timeout-check
```

Then check a file:

```bash
recordlint check api-timeout-check examples/endpoints.txt
```

```text
line 1  high    missing-timeout: Timeout is missing. Set endpoint timeout.
line 1  medium  missing-deadline: Deadline is missing. Propagate request deadline.
line 1  low     unknown-cancel: Cancellation behavior unclear. Document cancellation semantics.
```

The input can be plain text with one record per line, CSV, JSON, or JSONL. Add `--json` for machine-readable output.

The exit code is `1` when a finding is at or above `--fail-on` (default: `high`), and `2` when the input or rule set cannot be read.

## Write your own rules

```toml
description = "Notes that are not finished."

[[rules]]
code = "todo"
severity = "low"
pattern = '\bTODO\b'
message = "Unfinished note"
fix = "Finish or remove it"
```

```bash
recordlint check notes.toml notes.txt --fail-on low
```

Patterns are regular expressions and ignore case. All built-in rule sets are listed in [RULESETS.md](RULESETS.md).

## Limitations

The rules match wording. They do not parse real configuration files or source code, so "No problems found" only means that no rule matched.

## Development

```bash
python -m pip install -e ".[dev]"
pytest
ruff check .
```

## License

[MIT](LICENSE)
