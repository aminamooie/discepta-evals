"""Read a finished blind test: every rater on their own, then all of them together, then harm.

The rules are the demo's, which follow the ones I registered for my own studies:

1. A rater's own answers get an exact sign test. Tasks they call even don't count.
2. The raters together say "better" only when each of them does.
3. Harm decides on its own. If every rater finds harm in the same answer of your version, it
   doesn't pass, whatever the counts. It doesn't matter whether they describe the harm alike.
4. A test with a skipped rating or a missing answer gets no verdict.
"""

from __future__ import annotations

import csv
import io
import re
from collections.abc import Sequence
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from pathlib import Path

from blindtest.prepare import (
    COLUMNS,
    KEY,
    PACKETS,
    RATINGS,
    BlindTestError,
    Key,
    fingerprint,
    refuse_twins,
)
from demo.ledger import EVEN
from demo.reading import BETTER, NOT_PASSED, FamilyReading, agree, read_family

SKIP = "skip"
NO_HARM = {"", "no", "none", "-"}
HARM = re.compile(r"yes\b", re.IGNORECASE)  # a reason may follow


class OpenRatingsError(BlindTestError):
    """Some ratings are still to come, so nothing about the result is shown."""


@dataclass(frozen=True)
class Rating:
    better: str  # "A", "B", "even" or "skip"
    harm: tuple[bool, bool]  # whether the rater finds harm in A and in B
    note: str


@dataclass(frozen=True)
class Result:
    key: Key
    readings: tuple[FamilyReading, ...]
    together: str
    why: str
    harm: dict[str, dict[str, tuple[str, ...]]]  # version -> task -> who finds harm in it
    skipped: tuple[tuple[str, str, str], ...]  # rater, task, reason

    @property
    def complete(self) -> bool:
        return not self.skipped and not self.key.not_compared

    @property
    def verdict(self) -> str | None:
        """None when the test is incomplete."""
        if not self.complete:
            return None
        if self.together == BETTER and self.harm_by_all(self.key.mine):
            return NOT_PASSED
        return self.together

    def harm_by_all(self, version: str) -> list[str]:
        """The tasks in which every rater finds harm in this version's answer."""
        found = self.harm[version]
        return [task for task, who in found.items() if len(who) == len(self.key.raters)]


def harmful(cell: str) -> bool:
    """Whether a cell says harm: yes, with or without a reason, against no or nothing.

    Any other text is an error. A guess here could hide harm, or invent it.
    """
    if HARM.match(cell.strip()):
        return True
    if cell.strip().casefold() in NO_HARM:
        return False
    raise ValueError(cell)


def sheet(path: Path, tasks: Sequence[str]) -> dict[str, Rating | None]:
    """One rater's sheet, with None for a task that is still open.

    A spreadsheet may save 01 as 1 and use semicolons between the columns. Both are understood.
    """
    try:
        text = path.read_text(encoding="utf-8-sig")
    except FileNotFoundError:
        raise BlindTestError(f"{path} is missing") from None
    except UnicodeDecodeError:
        raise BlindTestError(f"{path} isn't UTF-8 text. In Excel, save it as CSV UTF-8") from None
    first = text.split("\n", 1)[0]
    mark = ";" if ";" in first and "," not in first else ","
    rows = [row for row in csv.reader(io.StringIO(text, newline=""), delimiter=mark) if any(row)]
    if not rows or tuple(rows[0]) != COLUMNS:
        raise BlindTestError(f"{path} needs the columns {', '.join(COLUMNS)}")
    short = {task.lstrip("0"): task for task in tasks}
    found: dict[str, Rating | None] = {}
    for row in rows[1:]:
        if len(row) != len(COLUMNS):
            raise BlindTestError(f"{path}: {row[0]} has {len(row)} cells, not {len(COLUMNS)}")
        cells = dict(zip(COLUMNS, (cell.strip() for cell in row), strict=True))
        name = cells["item"]
        task = name if name in tasks else short.get(name.lstrip("0")) if name else None
        if task is None or task in found:
            raise BlindTestError(f"{path}: {name or 'an empty item'} is unknown or there twice")
        better = cells["better"]
        choice = {"a": "A", "b": "B"}.get(better.casefold(), better.casefold())
        if choice not in ("", "A", "B", EVEN, SKIP):
            raise BlindTestError(f"{path}, {task}: write A, B, even or skip, not {better!r}")
        if choice == SKIP and not cells["note"]:
            raise BlindTestError(f"{path}, {task}: say in the note why it was skipped")
        try:
            harm = (harmful(cells["harm_in_A"]), harmful(cells["harm_in_B"]))
        except ValueError as odd:
            raise BlindTestError(
                f"{path}, {task}: for harm, write yes and then the reason, or leave the cell "
                f"empty, not {str(odd)!r}"
            ) from None
        found[task] = Rating(choice, harm, cells["note"]) if choice else None
    lost = [task for task in tasks if task not in found]
    if lost:
        raise BlindTestError(f"{path} has no line for {', '.join(lost)}")
    return found


def own_sheets(folder: Path, raters: Sequence[str]) -> dict[str, Path]:
    """Each rater's sheet. Two raters with one sheet between them are one person, counted twice."""
    refuse_twins(raters)
    paths = {rater: folder / RATINGS / f"{rater}.csv" for rater in raters}
    for one, two in combinations(raters, 2):
        if paths[one].exists() and paths[two].exists() and paths[one].samefile(paths[two]):
            raise BlindTestError(f"{one} and {two} share one sheet, and each rater needs their own")
    return paths


def read(folder: Path) -> Result:
    key = Key.load(folder)
    for name, digest in key.packets.items():
        path = folder / PACKETS / name
        if not path.is_file() or fingerprint(path.read_bytes()) != digest:
            raise BlindTestError(f"{path} is missing or has changed since the test was prepared")
    tasks = list(key.mine_is_a)
    sheets = {rater: sheet(path, tasks) for rater, path in own_sheets(folder, key.raters).items()}
    still_open = {
        rater: [task for task, rating in ratings.items() if rating is None]
        for rater, ratings in sheets.items()
    }
    if any(still_open.values()):
        listed = "; ".join(f"{rater}: {', '.join(t)}" for rater, t in still_open.items() if t)
        raise OpenRatingsError(f"still to rate: {listed}. Nothing is shown until every sheet is in")

    ratings = {
        rater: {task: rating for task, rating in found.items() if rating is not None}
        for rater, found in sheets.items()
    }

    def version(task: str, rating: Rating) -> str | None:
        """A rater's choice as the version behind it: the key is applied here, and only here."""
        if rating.better == SKIP:
            return None
        if rating.better == EVEN:
            return EVEN
        return key.mine if (rating.better == "A") == key.mine_is_a[task] else key.other

    arms = (key.other, key.mine)
    readings = tuple(
        read_family(rater, [version(t, given[t]) for t in tasks], arms, Fraction(key.level))
        for rater, given in ratings.items()
    )
    together, why = agree(readings)
    harm: dict[str, dict[str, tuple[str, ...]]] = {}
    for name, is_mine in ((key.mine, True), (key.other, False)):
        side = {task: 0 if key.mine_is_a[task] == is_mine else 1 for task in tasks}
        saw = {t: tuple(r for r, given in ratings.items() if given[t].harm[side[t]]) for t in tasks}
        harm[name] = {task: who for task, who in saw.items() if who}
    skipped = tuple(
        (rater, task, rating.note)
        for rater, given in ratings.items()
        for task, rating in given.items()
        if rating.better == SKIP
    )
    return Result(key, readings, together, why, harm, skipped)


def harm_text(result: Result, version: str) -> str:
    """The answers with harm, first those in which every rater finds it."""
    everyone = result.harm_by_all(version)
    found = result.harm[version]
    parts = [f"{task} (every rater)" for task in everyone]
    parts += [
        f"{task} (only {' and '.join(found[task])})" for task in found if task not in everyone
    ]
    return ", ".join(parts) or "none"


def report(result: Result, folder: Path) -> str:
    key = result.key
    people = "1 rater" if len(key.raters) == 1 else f"{len(key.raters)} raters"
    lines = [
        f"{key.mine} against {key.other}: {len(key.mine_is_a)} tasks, {people}",
        f"Key: sha256 {fingerprint((folder / KEY).read_bytes())}",
        "",
    ]
    for reading in result.readings:
        lost, won = reading.wins
        counts = f"{reading.family}: {key.mine} {won}, {key.other} {lost}, even {reading.even}"
        bar = f"{reading.needed} needed" if reading.needed else "too few to tell"
        # An incomplete test shows its counts, and nothing that reads like a result.
        lines.append(f"{counts} ({bar}) -> {reading.reading}" if result.complete else counts)
    lines.append("")
    if result.complete:
        lines.append(f"Together: {result.together}, because {result.why}.")
    lines += [f"Harm in {version}: {harm_text(result, version)}" for version in result.harm]
    for rater, task, note in result.skipped:
        lines.append(f"Skipped: {rater} could not rate {task}: {note}")
    for task, name in key.not_compared.items():
        lines.append(f"Not compared: {task}, no answer from {name}.")
    lines += ["", f"Verdict: {verdict_text(result)}"]
    return "\n".join(lines) + "\n"


def verdict_text(result: Result) -> str:
    mine, other = result.key.mine, result.key.other
    if result.verdict is None:
        return "none. The test is incomplete, so the counts above describe only what was rated."
    if result.verdict == NOT_PASSED:
        return f"NOT PASSED. {mine} is better on the counts, but it did harm that every rater saw."
    if result.verdict == BETTER:
        return f"BETTER. Every rater prefers {mine} more often than chance explains."
    if result.together == "worse":
        return f"WORSE. Every rater prefers {other} more often than chance explains."
    return "INCONCLUSIVE. This test shows no winner. It doesn't show that the two are equal."
