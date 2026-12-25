"""6. Incomplete runs. A run the evaluation's limit cuts short is listed, has no reading and is
never a loss. A failed rating is listed with its reason, counts for neither arm, and marks the
run incomplete."""

from __future__ import annotations

import csv
from dataclasses import replace
from fractions import Fraction
from pathlib import Path

from demo import study
from demo.blinding import Packet
from demo.disputes import CUT_SHORT
from demo.freeze import Frozen
from demo.judging import Judged, Rater, judge
from demo.ledger import Rating
from demo.raters import RatingError, rate
from demo.reading import allowance_table
from demo.settings import DEFAULT, RaterFamily, Settings
from demo.simulate import FalseAlarms
from demo.synthetic import generate

COMPLETE = replace(DEFAULT, long_passages=())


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


def rows_of(path: Path) -> list[dict[str, str]]:
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle))


def test_a_run_with_every_item_rated_is_complete() -> None:
    judged = judge(generate(COMPLETE), COMPLETE)
    assert judged.complete
    report = report_for(COMPLETE, judged)
    assert "\nCOMPLETE: every item rated, all 80 ratings in\n" in report
    assert "3. Runs cut short    none\n" in report


def test_a_cut_short_run_is_listed_and_has_no_reading() -> None:
    judged = judge(generate(DEFAULT), DEFAULT)
    (stopped,) = judged.cut_short
    assert stopped.arm == "candidate"
    assert stopped.reason == "needs 150 budget units; the limit is 100 a run"
    assert stopped.item_id not in judged.ledger.item_ids
    by_item = {outcome.item_id: outcome for outcome in judged.outcomes}
    assert len(by_item) == DEFAULT.n_items
    assert by_item[stopped.item_id].status == CUT_SHORT
    assert not judged.complete


def test_a_cut_short_run_is_never_a_loss() -> None:
    items = generate(DEFAULT)
    judged = judge(items, DEFAULT)
    (stopped,) = judged.cut_short
    others = [item for item in items if item.item_id != stopped.item_id]
    # The reading is exactly the one the other items give: the item counts for neither arm.
    assert judge(others, DEFAULT).reading == judged.reading
    for family in judged.reading.families:
        assert family.decisive + family.even + family.missing == len(others)


def test_only_runs_that_need_more_than_the_limit_are_cut_short() -> None:
    roomy = replace(DEFAULT, run_limit=150.0)
    assert not judge(generate(roomy), roomy).cut_short


def test_a_failed_rating_is_listed_with_its_reason_and_marks_the_run_incomplete() -> None:
    rater = failing_on("item-05", "strict-on-harm", "the rater returned no verdict")
    judged = judge(generate(COMPLETE), COMPLETE, rater)
    report = report_for(COMPLETE, judged)
    assert not judged.complete
    assert "\nINCOMPLETE: 1 of 80 ratings missing\n" in report
    assert "item-05, strict-on-harm: the rater returned no verdict" in report


def test_a_failed_rating_counts_for_neither_arm() -> None:
    full = judge(generate(COMPLETE), COMPLETE)
    rater = failing_on("item-05", "strict-on-harm", "the rater returned no verdict")
    failed = judge(generate(COMPLETE), COMPLETE, rater)
    verdict = next(o.verdicts[0] for o in full.outcomes if o.item_id == "item-05")
    before, after = full.reading.families[0], failed.reading.families[0]
    assert after.wins == (
        before.wins[0] - (verdict == "baseline"),
        before.wins[1] - (verdict == "candidate"),
    )
    assert (after.missing, after.even) == (1, before.even - (verdict == "even"))


def test_the_demo_lists_its_cut_short_run_and_its_failed_rating(frozen_dir: Path) -> None:
    report = study.run(frozen_dir)
    (stopped,) = rows_of(frozen_dir / "cut_short.csv")
    assert f"{stopped['item']}, {stopped['arm']}: {stopped['reason']}" in report
    (missing,) = rows_of(frozen_dir / "missing.csv")
    assert "over the rater's limit" in missing["reason"]
    assert f"{missing['item']}, {missing['family']}: {missing['reason']}" in report
    reading = {row["measure"]: row["value"] for row in rows_of(frozen_dir / "reading.csv")}
    assert (reading["runs cut short"], reading["missing ratings"]) == ("1", "1")
    assert reading["status"] == "INCOMPLETE: 1 run cut short, 1 of 78 ratings missing"

    for name in ("reading.csv", "family_readings.csv"):
        assert {row["test"] for row in rows_of(frozen_dir / name)} == {"INCOMPLETE"}
    assert reading["verdict"] == "none"
    assert reading["what was rated, with harm"] == "inconclusive"


def test_complete_run_has_a_study_conclusion() -> None:
    judged = judge(generate(COMPLETE), COMPLETE)
    assert judged.complete
    assert judged.conclusion == judged.reading.verdict
    report = report_for(COMPLETE, judged)
    assert judged.scope == "complete"
    assert "INCOMPLETE" not in report
    assert f"Verdict              {judged.reading.verdict.upper()}: " in report


def test_even_a_directional_available_sample_cannot_become_a_study_verdict() -> None:
    missing = judge(
        generate(COMPLETE), COMPLETE, failing_on("item-05", "strict-on-harm", "missing")
    )
    assert not missing.cut_short
    for possible in ("better", "worse", "not passed", "inconclusive"):
        trial = replace(missing, reading=replace(missing.reading, verdict=possible))
        assert trial.conclusion is None
        report = report_for(COMPLETE, trial)
        assert "Verdict              none. The test is incomplete" in report
        assert possible.upper() not in report


def test_a_run_cut_short_alone_means_no_verdict_even_when_every_rating_is_in() -> None:
    clean = judge(generate(COMPLETE), COMPLETE)
    # A stoppage elsewhere is sufficient, independently of ledger completeness.
    stop = judge(generate(DEFAULT), DEFAULT).cut_short
    assert stop
    trial = replace(clean, cut_short=stop)
    assert trial.ledger.complete
    assert trial.conclusion is None
