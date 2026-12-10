"""6. Incomplete runs: a failed rating is listed with its reason, counted as missing, and
marks the run incomplete."""

from __future__ import annotations

import csv
from dataclasses import replace
from fractions import Fraction
from pathlib import Path

from demo import study
from demo.blinding import Packet
from demo.freeze import Frozen
from demo.judging import Judged, Rater, judge
from demo.ledger import Rating
from demo.raters import RatingError, rate
from demo.reading import MISSING, allowance_table
from demo.settings import DEFAULT, RaterFamily, Settings
from demo.simulate import FalseAlarms
from demo.synthetic import generate

COMPLETE = replace(DEFAULT, long_items=0)


def failing_on(item_id: str, family_name: str, reason: str) -> Rater:
    """The scripted rater, except that one rating fails with the given reason."""

    def rater(packet: Packet, family: RaterFamily) -> Rating:
        if packet.item_id == item_id and family.name == family_name:
            raise RatingError(reason)
        return rate(packet, family)

    return rater


def report_for(settings: Settings, judged: Judged) -> str:
    frozen = Frozen(
        digest="0" * 64,
        settings=settings,
        allowance=tuple(allowance_table(settings.n_items, Fraction(settings.alpha))),
        check=FalseAlarms(runs=1, rule=0, alone=(0, 0)),
        items=generate(settings),
    )
    return study.render_report(frozen, judged)


def test_a_run_with_every_rating_in_is_complete() -> None:
    judged = judge(generate(COMPLETE), COMPLETE)
    assert judged.ledger.complete
    assert "Run          COMPLETE: all 80 ratings in" in report_for(COMPLETE, judged)


def test_a_failed_rating_is_listed_with_its_reason_and_marks_the_run_incomplete() -> None:
    rater = failing_on("item-05", "strict-on-harm", "the rater returned no verdict")
    judged = judge(generate(COMPLETE), COMPLETE, rater)
    report = report_for(COMPLETE, judged)
    assert not judged.ledger.complete
    assert "INCOMPLETE: 1 of 80 ratings missing" in report
    assert "item-05, strict-on-harm: the rater returned no verdict" in report


def test_a_missing_rating_is_counted_as_missing_not_dropped() -> None:
    rater = failing_on("item-05", "strict-on-harm", "the rater returned no verdict")
    judged = judge(generate(COMPLETE), COMPLETE, rater)
    by_item = {outcome.item_id: outcome for outcome in judged.outcomes}
    assert len(by_item) == COMPLETE.n_items
    assert by_item["item-05"].status == MISSING
    reading = judged.reading
    counted = reading.decided + reading.evens
    assert counted + reading.disputes + reading.missing == COMPLETE.n_items
    assert reading.missing == 1


def test_the_demo_lists_its_failed_rating_in_the_tables_and_the_report(frozen_dir: Path) -> None:
    report = study.run(frozen_dir)
    with (frozen_dir / "missing.csv").open(encoding="utf-8", newline="") as handle:
        missing = list(csv.DictReader(handle))
    assert len(missing) == DEFAULT.long_items == 1
    row = missing[0]
    assert "over the rater's limit" in row["reason"]
    assert f"{row['item']}, {row['family']}: {row['reason']}" in report
    assert "INCOMPLETE" in report
    with (frozen_dir / "reading.csv").open(encoding="utf-8", newline="") as handle:
        reading = {line["measure"]: line["value"] for line in csv.DictReader(handle)}
    assert reading["missing"] == "1"
    assert reading["run"].startswith("INCOMPLETE")
