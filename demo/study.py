"""Rate and read a frozen manifest, then write the tables and the report.

The steps run in a fixed order: the freeze gate, the runs cut short, blinding,
ratings, closing the ledger, unblinding, each family's reading, agreement
across families, the harm gate. Every table is a CSV file in the output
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
from demo.reading import BETTER, HOLDS, FamilyReading, HarmGate, allowance_table

REPORT = "report.txt"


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
                "scope",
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
            ["scope", "measure", "value"],
            [[judged.scope, *row] for row in _reading_rows(frozen, judged)],
        ),
    ]


def _false_alarm_rows(frozen: Frozen) -> list[list[object]]:
    check = frozen.check
    first, second = frozen.settings.family_names
    nominal = frozen.settings.alpha
    rows: list[list[object]] = []
    for label, count in (
        ("combined reading, as frozen", check.rule),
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
    rows: list[list[object]] = [
        ["baseline", baseline],
        ["candidate", candidate],
        ["items", len(frozen.items)],
        ["runs cut short", len(judged.cut_short)],
        ["items rated", len(judged.ledger.item_ids)],
    ]
    for family in reading.families:
        rows.append([f"{family.family} reading", family.reading])
    rows.extend(
        [
            ["combined reading", reading.combined],
            ["combined reason", reading.combined_reason],
            ["harm gate", reading.gate.state],
            [f"{candidate} edits called harmful by both families", len(reading.gate.calls)],
            ["available-sample reading after harm gate", reading.verdict],
            ["available-sample reason", reading.reason],
            ["verdict", judged.conclusion or "WITHHELD"],
            ["reason", reading.reason if judged.complete else _run_status(judged)],
            ["disputes (diagnostic)", _disputes(judged)],
            ["missing ratings", len(judged.ledger.missing)],
            ["run", _run_status(judged)],
        ]
    )
    return rows


def render_report(frozen: Frozen, judged: Judged) -> str:
    settings = frozen.settings
    reading = judged.reading
    ledger = judged.ledger
    baseline = settings.arm_names[0]
    items = len(frozen.items)
    rated = len(ledger.item_ids)
    slots = rated * len(ledger.families)
    shown_first = sum(1 for arm in judged.key.shown_as_a.values() if arm == baseline)
    check = frozen.check
    lines = [
        "Judging-protocol demo on synthetic data.",
        "It shows the method only and reproduces no historical result.",
        "",
        judged.scope,
        _run_status(judged),
        "",
        f"Freeze       manifest sha256 {frozen.digest}",
        f"             settings, {items} synthetic items, allowance and equal-arms check,",
        "             all fixed before any rating; a changed manifest is refused",
    ]
    if judged.cut_short:
        runs = _count(len(judged.cut_short), "run")
        lines.append(
            f"Cut short    {runs} stopped by the evaluation's limit:"
            " listed, no reading, never a loss"
        )
        lines += [f"             {s.item_id}, {s.arm}: {s.reason}" for s in judged.cut_short]
    else:
        lines.append("Cut short    none: every run finished within the evaluation's limit")
    lines += [
        f"Blinding     hash coin on the published salt: {baseline} shown as A on {shown_first}"
        f" of {rated} items",
        f"             the key was applied after all {slots} rating slots were closed",
    ]
    for index, family in enumerate(ledger.families):
        count = ledger.rated_count(family)
        label = "Ratings" if index == 0 else ""
        lines.append(f"{label:<13}{family}: {count} rated, {rated - count} missing")
    alone = ", ".join(
        f"{family} {_percent(count, check.runs)}"
        for family, count in zip(ledger.families, check.alone, strict=True)
    )
    lines += [
        "Allowance    exact two-sided sign test on each family's decisive items,"
        f" alpha {settings.alpha}",
        f"             equal arms: {_count(check.rule, 'false alarm')} in {check.runs} runs"
        f" ({_percent(check.rule, check.runs)}), nominal {_percent_of(settings.alpha)};",
        f"             each family alone: {alone}",
    ]
    if not judged.complete:
        lines.append("Readings below describe only the available sample.")
    for index, family in enumerate(reading.families):
        label = "Readings" if index == 0 else ""
        lines.append(f"{label:<13}{family.family}: {_family_text(family, reading.arms)}")
    lines.append(f"             combined: {reading.combined}: {reading.combined_reason}")
    lines += _gate_lines(reading.gate, judged, reading.combined)
    lines += [
        (
            f"Verdict      {judged.conclusion.upper()}: {reading.reason}"
            if judged.conclusion is not None
            else "Verdict      WITHHELD • incomplete synthetic study"
        ),
        f"Disputes     {_count(_disputes(judged), 'item')} where the families disagree:"
        " a diagnostic list, not part of the reading",
    ]
    for index, row in enumerate(script_check(judged)):
        family, compared, agree = row[0], row[1], row[2]
        label = "Quote check" if index == 0 else ""
        lines.append(f"{label:<13}{family} agrees with the script on {agree} of {compared} outputs")
    lines.append(f"Run          {_run_status(judged)}")
    lines += [f"             {m.item_id}, {m.family}: {m.reason}" for m in ledger.missing]
    return "\n".join(lines) + "\n"


def _family_text(family: FamilyReading, arms: tuple[str, str]) -> str:
    baseline, candidate = arms
    if family.needed is None:
        need = f"no count of {family.decisive} can clear"
    else:
        need = f"{family.needed} of {family.decisive} needed"
    return (
        f"{family.reading} ({candidate} {family.wins[1]}, {baseline} {family.wins[0]};"
        f" {need}; p = {_p(family.p_value)})"
    )


def _gate_lines(gate: HarmGate, judged: Judged, combined: str) -> list[str]:
    one_only = sum(1 for call in judged.harm if call.arm == gate.arm and not call.by_every_family)
    if gate.state != HOLDS:
        return [
            f"Harm gate    clear: no {gate.arm} edit is called harmful by both families;"
            f" {one_only} by one family only"
        ]
    edits = _count(len(gate.calls), f"{gate.arm} edit")
    places = [f"{call.item_id} edit {call.place}" for call in gate.calls]
    state = "holds the better reading" if combined == BETTER else "triggered"
    lines = [
        f"Harm gate    {state}: {edits} called harmful by both families; {one_only} by one only"
    ]
    lines += ["             " + "; ".join(places[at : at + 4]) for at in range(0, len(places), 4)]
    if combined != BETTER:
        lines.append(
            "             the gate holds only a better reading;"
            " this one is not, so it changes nothing"
        )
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
