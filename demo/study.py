"""Rate a locked manifest, then write the tables and the report.

The order never changes: check the lock, set aside runs that were cut short,
hide whose output is whose, rate, close the ratings, bring the names back,
read each rater alone, read them together, look at harm. The report numbers
its steps as demo/README.md does. Every table is a CSV file in the output
folder; ``tools/regenerate.py`` turns the registered ones into Markdown.
"""

from __future__ import annotations

import csv
from collections.abc import Iterable, Sequence
from fractions import Fraction
from pathlib import Path

from demo.blinding import coin, coin_digest
from demo.disputes import CUT_SHORT, DISPUTE, Outcome
from demo.freeze import Frozen, ManifestError, load_frozen
from demo.judging import Judged, judge
from demo.ledger import Missing, Rating
from demo.raters import script_says_quotes_found
from demo.reading import FamilyReading, allowance_table

REPORT = "report.txt"
Step = tuple[str, list[str]]  # what the step does, and the lines the report prints for it


def run(out_dir: Path, expected_digest: str | None = None) -> str:
    """Rate the frozen manifest in ``out_dir``, write the tables, return the report."""
    frozen = load_frozen(out_dir, expected_digest)
    settings = frozen.settings
    if list(frozen.allowance) != allowance_table(settings.n_items, Fraction(settings.alpha)):
        raise ManifestError("the allowance computed now differs from the frozen allowance")
    judged = judge(frozen.items, settings)
    for name, header, rows in tables(frozen, judged):
        write_csv(out_dir / name, header, rows)
    report = render_report(frozen, judged)
    (out_dir / REPORT).write_bytes(report.encode())
    return report


def write_csv(path: Path, header: Sequence[str], rows: Iterable[Sequence[object]]) -> None:
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.writer(handle, lineterminator="\n")
        writer.writerow(header)
        writer.writerows(rows)


Table = tuple[str, list[str], list[list[object]]]


def tables(frozen: Frozen, judged: Judged) -> list[Table]:
    settings = frozen.settings
    first, second = settings.family_names
    baseline, candidate = settings.arm_names
    key = judged.key
    ledger = judged.ledger
    return [
        (
            "allowance.csv",
            ["decisive_items", "wins_needed"],
            [[n, "none" if need is None else need] for n, need in frozen.allowance],
        ),
        (
            "false_alarms.csv",
            ["rule", "runs", "false_alarms", "rate", "nominal"],
            _false_alarm_rows(frozen),
        ),
        (
            "cut_short.csv",
            ["item", "arm", "reason"],
            [[stop.item_id, stop.arm, stop.reason] for stop in judged.cut_short],
        ),
        (
            "blinding.csv",
            ["item", "coin_sha256", "coin", "shown_as_A", "shown_as_B"],
            [
                [
                    item_id,
                    coin_digest(settings.salt, item_id),
                    coin(settings.salt, item_id),
                    key.arm_for(item_id, "A"),
                    key.arm_for(item_id, "B"),
                ]
                for item_id in ledger.item_ids
            ],
        ),
        (
            "ratings.csv",
            [
                "item",
                "family",
                "status",
                "prefers",
                "quotes_found_A",
                "quotes_found_B",
                "harmful_A",
                "harmful_B",
                "reason",
            ],
            [_rating_row(entry) for entry in ledger.ordered()],
        ),
        (
            "outcomes.csv",
            ["item", first, second, "status", "note"],
            [[o.item_id, *_verdict_cells(o), o.status, o.note] for o in judged.outcomes],
        ),
        (
            "disputes.csv",
            ["item", first, second, "kind"],
            [
                [o.item_id, *_verdict_cells(o), o.note]
                for o in judged.outcomes
                if o.status == DISPUTE
            ],
        ),
        (
            "missing.csv",
            ["item", "family", "reason"],
            [[m.item_id, m.family, m.reason] for m in ledger.missing],
        ),
        (
            "family_readings.csv",
            [
                "test",
                "family",
                "decisive_items",
                f"{baseline}_wins",
                f"{candidate}_wins",
                "even",
                "missing",
                "wins_needed",
                "two_sided_p",
                "reading",
                "reason",
            ],
            [[judged.scope, *_family_row(reading)] for reading in judged.reading.families],
        ),
        (
            "harm.csv",
            ["item", "arm", "edit", "quote", first, second, "both"],
            [
                [
                    call.item_id,
                    call.arm,
                    call.place,
                    call.quote,
                    _yes(call.called_by[0]),
                    _yes(call.called_by[1]),
                    _yes(call.by_every_family),
                ]
                for call in judged.harm
            ],
        ),
        (
            "script_check.csv",
            [
                "family",
                "outputs_compared",
                "agree",
                "missed_bad_quote",
                "flagged_good_quote",
                "outputs_not_rated",
            ],
            script_check(judged),
        ),
        (
            "reading.csv",
            ["test", "measure", "value"],
            [[judged.scope, *row] for row in _reading_rows(frozen, judged)],
        ),
    ]


def _false_alarm_rows(frozen: Frozen) -> list[list[object]]:
    check = frozen.check
    first, second = frozen.settings.family_names
    nominal = frozen.settings.alpha
    rows: list[list[object]] = []
    for label, count in (
        ("both raters together", check.rule),
        (f"{first} alone", check.alone[0]),
        (f"{second} alone", check.alone[1]),
    ):
        rows.append([label, check.runs, count, f"{count / check.runs:.4f}", nominal])
    return rows


def _rating_row(entry: Rating | Missing) -> list[object]:
    if isinstance(entry, Missing):
        return [entry.item_id, entry.family, "missing", "", "", "", "", "", entry.reason]
    found_a, found_b = entry.quotes_found
    harmful_a, harmful_b = (";".join(str(place) for place in places) for places in entry.harmful)
    return [
        entry.item_id,
        entry.family,
        "rated",
        entry.prefers,
        _yes(found_a),
        _yes(found_b),
        harmful_a,
        harmful_b,
        "",
    ]


def _family_row(reading: FamilyReading) -> list[object]:
    return [
        reading.family,
        reading.decisive,
        reading.wins[0],
        reading.wins[1],
        reading.even,
        reading.missing,
        "none" if reading.needed is None else reading.needed,
        _p(reading.p_value),
        reading.reading,
        reading.reason,
    ]


def script_check(judged: Judged) -> list[list[object]]:
    """Each family's answer on the quotes against the script's, output by output.

    Whether every quote appears word for word in the document is decided by the
    text alone, so a script answers it exactly. Per family: outputs compared,
    agreements, bad quotes the family missed, good quotes it flagged, and
    outputs it did not rate.
    """
    rows: list[list[object]] = []
    for family in judged.ledger.families:
        compared = agree = missed = flagged = not_rated = 0
        for packet in judged.packets:
            entry = judged.ledger.entry(packet.item_id, family)
            if not isinstance(entry, Rating):
                not_rated += 2
                continue
            for said, findings in zip(entry.quotes_found, (packet.a, packet.b), strict=True):
                truth = script_says_quotes_found(packet.document, findings)
                compared += 1
                if said == truth:
                    agree += 1
                elif said:
                    missed += 1
                else:
                    flagged += 1
        rows.append([family, compared, agree, missed, flagged, not_rated])
    return rows


def _reading_rows(frozen: Frozen, judged: Judged) -> list[list[object]]:
    reading = judged.reading
    baseline, candidate = reading.arms
    return [
        ["old version", baseline],
        ["new version", candidate],
        ["documents", len(frozen.items)],
        ["runs cut short", len(judged.cut_short)],
        ["documents rated", len(judged.ledger.item_ids)],
        ["missing ratings", len(judged.ledger.missing)],
        *([f"{family.family} alone", family.reading] for family in reading.families),
        ["both raters together", reading.combined],
        ["why", reading.combined_reason],
        ["documents they disagree on", _disputes(judged)],
        [f"edits of {candidate} that both call harmful", len(reading.gate.calls)],
        ["what was rated, with harm", reading.verdict],
        ["why, with harm", reading.reason],
        ["verdict", judged.conclusion or "none"],
        ["status", _run_status(judged)],
    ]


def render_report(frozen: Frozen, judged: Judged) -> str:
    """The printed report. demo/README.md explains each step under the same number."""
    lines = [
        "A whole blind test on invented data.",
        "It shows the method and reproduces none of my studies.",
        "",
        _run_status(judged),
    ]
    if not judged.complete:
        lines.append("Everything below describes only what was rated.")
    lines.append("")
    for number, (title, said) in enumerate(_steps(frozen, judged), start=1):
        lines += _beside(f"{number}. {title}", said)
    lines += ["", *_beside("Verdict", [verdict_text(judged)])]
    return "\n".join(lines) + "\n"


def verdict_text(judged: Judged) -> str:
    if judged.conclusion is None:
        return "none. The test is incomplete, so the counts above describe only what was rated."
    return f"{judged.conclusion.upper()}: {judged.reading.reason}"


def _steps(frozen: Frozen, judged: Judged) -> list[Step]:
    check, reading, ledger = frozen.check, judged.reading, judged.ledger
    baseline, candidate = reading.arms
    rated = len(ledger.item_ids)
    baseline_as_a = sum(1 for arm in judged.key.shown_as_a.values() if arm == baseline)
    alone = ", ".join(
        f"{family} {_percent(count, check.runs)}"
        for family, count in zip(ledger.families, check.alone, strict=True)
    )
    return [
        (
            "Rules locked",
            [
                f"manifest.json, sha256 {frozen.digest}",
                f"It holds all settings and all {len(frozen.items)} documents. "
                "If it changes, nothing is rated.",
            ],
        ),
        (
            "Rule checked",
            [
                f"In {check.runs} tests between two equal versions, the rule found a difference in "
                f"{check.rule} ({_percent(check.rule, check.runs)}).",
                f"One rater alone: {alone}. Allowed: {_percent_of(frozen.settings.alpha)}.",
            ],
        ),
        (
            "Runs cut short",
            [
                f"{_count(len(judged.cut_short), 'run')}. A run that was cut short isn't a loss.",
                *(f"{stop.item_id}, {stop.arm}: {stop.reason}" for stop in judged.cut_short),
            ]
            if judged.cut_short
            else ["none"],
        ),
        (
            "Names hidden",
            [
                f"A coin showed {baseline} as A for {baseline_as_a} of {rated} documents.",
                "The names came back after the ratings were closed.",
            ],
        ),
        (
            "Ratings",
            [
                *(
                    f"{family}: {ledger.rated_count(family)} rated, "
                    f"{rated - ledger.rated_count(family)} missing"
                    for family in ledger.families
                ),
                *(f"{gap.item_id}, {gap.family}: {gap.reason}" for gap in ledger.missing),
            ],
        ),
        ("Each rater alone", [_family_text(family, reading.arms) for family in reading.families]),
        (
            "Both together",
            [
                f"{reading.combined}: {reading.combined_reason}",
                f"They disagree on {_count(_disputes(judged), 'document')}.",
            ],
        ),
        ("Harm", _harm_lines(judged, candidate)),
        (
            "Raters checked",
            [
                f"{family} is right about the quotes in {agree} of {compared} results"
                for family, compared, agree, *_ in script_check(judged)
            ],
        ),
    ]


def _beside(label: str, lines: Sequence[str]) -> list[str]:
    """The lines with the label beside the first one."""
    return [f"{label if row == 0 else '':<21}{line}" for row, line in enumerate(lines)]


def _family_text(family: FamilyReading, arms: tuple[str, str]) -> str:
    baseline, candidate = arms
    counts = f"{family.family}: {candidate} {family.wins[1]}, {baseline} {family.wins[0]}"
    need = f"{family.needed} of {family.decisive} needed" if family.needed else "too few to tell"
    return f"{counts} ({need}, p = {_p(family.p_value)}) -> {family.reading}"


def _harm_lines(judged: Judged, candidate: str) -> list[str]:
    """The new version's harmful edits. One that both raters see is enough to fail it."""
    both = judged.reading.gate.calls
    one = sum(1 for call in judged.harm if call.arm == candidate) - len(both)
    lines = [f"Edits of {candidate} that both raters call harmful: {len(both)}. Only one: {one}."]
    places = [f"{call.item_id} edit {call.place}" for call in both]
    lines += ["; ".join(places[at : at + 4]) for at in range(0, len(places), 4)]
    if both:
        lines.append(f"With one of those, {candidate} can't pass, whatever the counts.")
    return lines


def _disputes(judged: Judged) -> int:
    return sum(1 for outcome in judged.outcomes if outcome.status == DISPUTE)


def _run_status(judged: Judged) -> str:
    ledger = judged.ledger
    slots = len(ledger.item_ids) * len(ledger.families)
    if judged.complete:
        return f"COMPLETE: every item rated, all {slots} ratings in"
    gaps: list[str] = []
    if judged.cut_short:
        gaps.append(f"{_count(len(judged.cut_short), 'run')} cut short")
    if not ledger.complete:
        gaps.append(f"{len(ledger.missing)} of {slots} ratings missing")
    return "INCOMPLETE: " + ", ".join(gaps)


def _verdict_cells(outcome: Outcome) -> list[str]:
    if outcome.status == CUT_SHORT:
        return ["not rated", "not rated"]
    return ["missing" if verdict is None else verdict for verdict in outcome.verdicts]


def _count(number: int, noun: str) -> str:
    return f"{number} {noun}" if number == 1 else f"{number} {noun}s"


def _yes(flag: bool) -> str:
    return "yes" if flag else "no"


def _p(value: Fraction) -> str:
    return "< 0.0001" if value < Fraction(1, 10_000) else f"{float(value):.4f}"


def _percent(count: int, total: int) -> str:
    return f"{100 * count / total:.1f}%"


def _percent_of(alpha: str) -> str:
    return f"{100 * float(Fraction(alpha)):.1f}%"
