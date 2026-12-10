"""Rate and read a frozen manifest, then write the tables and the report.

The steps run in a fixed order: the freeze gate, blinding, ratings, closing the
ledger, unblinding, the dispute rule, the reading. Every table is a CSV file in
the output folder; ``tools/regenerate.py`` turns the registered ones into
Markdown.
"""

from __future__ import annotations

import csv
from collections.abc import Iterable, Sequence
from fractions import Fraction
from pathlib import Path

from demo.blinding import coin, coin_digest
from demo.freeze import Frozen, ManifestError, load_frozen
from demo.judging import Judged, judge
from demo.ledger import Missing, Rating
from demo.raters import script_says_quotes_found
from demo.reading import DISPUTE, INCONCLUSIVE, allowance_table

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
    key = judged.key
    ledger = judged.ledger
    return [
        (
            "allowance.csv",
            ["decided_items", "wins_needed"],
            [[n, "none" if need is None else need] for n, need in frozen.allowance],
        ),
        (
            "false_alarms.csv",
            ["rule", "runs", "false_alarms", "rate", "nominal"],
            _false_alarm_rows(frozen),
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
            ["item", "family", "status", "prefers", "quotes_found_A", "quotes_found_B", "reason"],
            [_rating_row(entry) for entry in ledger.ordered()],
        ),
        (
            "outcomes.csv",
            ["item", first, second, "status", "counted_as", "note"],
            [
                [
                    o.item_id,
                    _verdict(o.verdicts[0]),
                    _verdict(o.verdicts[1]),
                    o.status,
                    o.counted_as or "",
                    o.note,
                ]
                for o in judged.outcomes
            ],
        ),
        (
            "disputes.csv",
            ["item", first, second, "kind"],
            [
                [o.item_id, _verdict(o.verdicts[0]), _verdict(o.verdicts[1]), o.note]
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
        ("reading.csv", ["measure", "value"], _reading_rows(frozen, judged)),
    ]


def _false_alarm_rows(frozen: Frozen) -> list[list[object]]:
    check = frozen.check
    first, second = frozen.settings.family_names
    nominal = frozen.settings.alpha
    rows: list[list[object]] = []
    for label, count in (
        ("two-family rule, as frozen", check.rule),
        (f"{first} alone", check.alone[0]),
        (f"{second} alone", check.alone[1]),
    ):
        rows.append([label, check.runs, count, f"{count / check.runs:.4f}", nominal])
    return rows


def _rating_row(entry: Rating | Missing) -> list[object]:
    if isinstance(entry, Missing):
        return [entry.item_id, entry.family, "missing", "", "", "", entry.reason]
    found_a, found_b = entry.quotes_found
    return [entry.item_id, entry.family, "rated", entry.prefers, _yes(found_a), _yes(found_b), ""]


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
    arms = reading.arms
    rows: list[list[object]] = [
        ["arms", f"{arms[0]}, {arms[1]}"],
        ["items", len(frozen.items)],
        [f"counted for {arms[0]}", reading.wins[0]],
        [f"counted for {arms[1]}", reading.wins[1]],
        ["counted even", reading.evens],
        ["disputes", reading.disputes],
        ["missing", reading.missing],
        ["needed on counted items", _of(reading.needed, reading.decided)],
        ["two-sided p on counted items", _p(reading.p_value)],
    ]
    if reading.leader is not None:
        rows.extend(
            [
                ["leader on counted items", reading.leader],
                ["uncounted items that could go against it", reading.against],
                [
                    "needed if they all do",
                    _of(reading.worst_needed, reading.decided + reading.against),
                ],
            ]
        )
    rows.extend(
        [
            ["reading", reading.verdict],
            ["reason", reading.reason],
            ["run", _run_status(judged)],
        ]
    )
    return rows


def render_report(frozen: Frozen, judged: Judged) -> str:
    settings = frozen.settings
    reading = judged.reading
    ledger = judged.ledger
    arms = settings.arm_names
    items = len(frozen.items)
    slots = items * len(ledger.families)
    shown_first = sum(1 for arm in judged.key.shown_as_a.values() if arm == arms[0])
    check = frozen.check
    lines = [
        "Judging-protocol demo on synthetic data.",
        "It shows the method only and reproduces no historical result.",
        "",
        f"Freeze       manifest sha256 {frozen.digest}",
        f"             settings, {items} synthetic items, allowance and equal-arms check,",
        "             all fixed before any rating; a changed manifest is refused",
        f"Blinding     hash coin on the published salt: {arms[0]} shown as A on {shown_first}"
        f" of {items} items",
        f"             the key was applied after all {slots} rating slots were closed",
    ]
    for index, family in enumerate(ledger.families):
        rated = ledger.rated_count(family)
        label = "Ratings" if index == 0 else ""
        lines.append(f"{label:<13}{family}: {rated} rated, {items - rated} missing")
    alarms = "false alarm" if check.rule == 1 else "false alarms"
    lines += [
        f"Disputes     {reading.disputes} items where the families disagree:"
        " listed, counted for neither arm",
        f"Allowance    exact two-sided sign test at alpha {settings.alpha}, fixed before data",
        f"             equal arms: {check.rule} {alarms} in {check.runs} runs"
        f" ({_percent(check.rule, check.runs)}), nominal {_percent_of(settings.alpha)}",
        f"Reading      counted: {arms[0]} {reading.wins[0]}, {arms[1]} {reading.wins[1]},"
        f" even {reading.evens}; the leader needs {_of(reading.needed, reading.decided)}"
        f" (p = {_p(reading.p_value)})",
    ]
    if reading.leader is not None:
        worst = _of(reading.worst_needed, reading.decided + reading.against)
        lines.append(
            f"             worst case for {reading.leader}: {reading.against} uncounted items"
            f" go against it; it needs {worst}"
        )
    verdict = reading.verdict.upper() if reading.verdict == INCONCLUSIVE else reading.verdict
    lines += [f"             reading: {verdict}", f"             {reading.reason}"]
    for index, row in enumerate(script_check(judged)):
        family, compared, agree = row[0], row[1], row[2]
        label = "Quote check" if index == 0 else ""
        lines.append(f"{label:<13}{family} agrees with the script on {agree} of {compared} outputs")
    lines.append(f"Run          {_run_status(judged)}")
    lines += [f"             {m.item_id}, {m.family}: {m.reason}" for m in ledger.missing]
    return "\n".join(lines) + "\n"


def _run_status(judged: Judged) -> str:
    ledger = judged.ledger
    slots = len(ledger.item_ids) * len(ledger.families)
    if ledger.complete:
        return f"COMPLETE: all {slots} ratings in"
    return f"INCOMPLETE: {len(ledger.missing)} of {slots} ratings missing"


def _verdict(verdict: str | None) -> str:
    return "missing" if verdict is None else verdict


def _yes(flag: bool) -> str:
    return "yes" if flag else "no"


def _of(need: int | None, total: int) -> str:
    return f"none of {total} can" if need is None else f"{need} of {total}"


def _p(value: Fraction) -> str:
    return "< 0.0001" if value < Fraction(1, 10_000) else f"{float(value):.4f}"


def _percent(count: int, total: int) -> str:
    return f"{100 * count / total:.1f}%"


def _percent_of(alpha: str) -> str:
    return f"{100 * float(Fraction(alpha)):.1f}%"
