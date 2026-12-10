"""7. The rater-against-script check on the one question text alone decides: whether every
quote appears word for word in the document."""

from __future__ import annotations

from dataclasses import replace

from demo.judging import judge
from demo.raters import script_says_quotes_found
from demo.settings import DEFAULT
from demo.study import script_check
from demo.synthetic import generate

FIRST, SECOND = DEFAULT.arms
CHECKER, SKIPPER = DEFAULT.families

# Arms that misquote often, and two families: one checks every quote, one checks none.
SETTINGS = replace(
    DEFAULT,
    long_passages=(),
    arms=(replace(FIRST, bad_quote_rate=0.3), replace(SECOND, bad_quote_rate=0.3)),
    families=(replace(CHECKER, checks_quote=1.0), replace(SKIPPER, checks_quote=0.0)),
)


def test_agreement_counts_against_the_quote_script() -> None:
    judged = judge(generate(SETTINGS), SETTINGS)
    outputs = [
        (packet.document, findings)
        for packet in judged.packets
        for findings in (packet.a, packet.b)
    ]
    bad = sum(
        1 for document, findings in outputs if not script_says_quotes_found(document, findings)
    )
    assert bad > 0
    checker, skipper = script_check(judged)
    assert checker == [CHECKER.name, len(outputs), len(outputs), 0, 0, 0]
    assert skipper == [SKIPPER.name, len(outputs), len(outputs) - bad, bad, 0, 0]
