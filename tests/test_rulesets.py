import pytest

from recordlint import check, load_ruleset, ruleset_names


@pytest.mark.parametrize("name", ruleset_names())
def test_examples(name: str) -> None:
    ruleset = load_ruleset(name)
    failing = check(ruleset, [{"text": ruleset.failing_example}])
    assert any(finding.severity == "high" for finding in failing)
    assert check(ruleset, [{"text": ruleset.passing_example}]) == []


def test_unknown_ruleset() -> None:
    with pytest.raises(ValueError, match="unknown rule set"):
        load_ruleset("nope")
