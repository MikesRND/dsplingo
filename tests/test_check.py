"""Break a copy of the reference and confirm that the checker reports it."""

import pytest

from scripts.check import ROOT, WORD_LIMIT, check_rules, check_terms, count_words

REFERENCE = (ROOT / "dsplingo.md").read_text(encoding="utf-8")
LAG_ROW = "| lag $\\ell$ | [DSP-CORR-001](#dsp-corr-001) |\n"


def test_reference_passes():
    """Repeated ordinary uses of a defined term are valid."""
    assert check_terms(REFERENCE) == check_rules(REFERENCE) == []


@pytest.mark.parametrize(
    ("old", "new", "message"),
    [
        ("Express **frequency**", "Express **lag** and **frequency**", "'lag' is defined in both"),
        (LAG_ROW, "", "missing 'lag'"),
        (LAG_ROW, LAG_ROW + LAG_ROW, "alphabetical without duplicates"),
        (LAG_ROW, "| lag time | [DSP-CORR-001](#dsp-corr-001) |\n" + LAG_ROW, "No convention defines 'lag time'"),
        ("Express **frequency**", "Express **Lag** and **frequency**", "'lag' is defined in both"),
        (LAG_ROW, LAG_ROW.replace("lag", "Lag") + LAG_ROW, "alphabetical without duplicates"),
        ("| dBFS |", "| zdBFS |", "alphabetical"),
        # The opening bracket of an interval must not hide the link after it.
        ("Express **frequency**", "On $[0,1)$ see [lag](#dsp-conv-001). Express **frequency**", "go to #dsp-corr-001"),
        ("| Term | Defined in |\n|---|---|\n", "| Term | Defined in |\n", "Missing or malformed"),
        ("| Term | Defined in |\n|---|---|\n", "| Term | Defined in |\n| a | b |\n", "Missing or malformed"),
        ("| correlation sum $r_{yx}", "| correlation sum $R_{yx}", "gives 'correlation sum'"),
        (LAG_ROW, LAG_ROW.replace("corr-001", "corr-003").replace("CORR-001", "CORR-003"), "gives 'lag'"),
    ],
)
def test_broken_terms(old, new, message):
    """Each change leaves valid Markdown with inconsistent terms."""
    assert REFERENCE.count(old) == 1
    assert any(message in error for error in check_terms(REFERENCE.replace(old, new)))


def test_word_count_excludes_only_the_indexes():
    """Text after an index still counts toward the limit."""
    words = "word " * WORD_LIMIT
    indexes = "## Defined Terms\n\n| a | b |\n\n## Convention Index\n\n| c | d |\n"
    assert count_words(f"{words}\n{indexes}") == (WORD_LIMIT, 16)
    assert count_words(f"{indexes}\n## More\n\nword\n")[0] == 3
