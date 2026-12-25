"""Work out who leads in study 28 (E1) from the published counts of each draft.

Run python3 -m tools.e1 from the checkout. It repeats the arithmetic on the published
counts. It doesn't need the documents, and no model rates anything again.
"""

from __future__ import annotations

import csv
import sys
from collections import Counter
from collections.abc import Iterable
from dataclasses import dataclass
from fractions import Fraction
from html import escape
from itertools import combinations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CASES = {"dev family A": 20, "dev family B": 20, "E1 fresh contract": 15}
ARMS = {
    "Discepta-GPT": "dgpt",
    "the GPT chat": "gptchat",
    "Discepta-Opus": "dopus",
    "the Opus chat": "opuschat",
}
# Only the first two pairs informed the like-for-like decision.
PAIRS = (
    ("Discepta-GPT", "the GPT chat", True),
    ("Discepta-Opus", "the Opus chat", True),
    ("the GPT chat", "the Opus chat", False),
    ("Discepta-GPT", "the Opus chat", False),
    ("Discepta-Opus", "the GPT chat", False),
)
NAMES = {"frozen": "first", "amended": "repeated"}
Row = dict[str, str]


def _load(path: Path) -> list[Row]:
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(line for line in f if not line.startswith("#"))
        header = reader.fieldnames
        if not header or len(set(header)) != len(header):
            raise ValueError(f"{path.name} requires unique column names")
        rows = list(reader)
    if not rows or any(len(row) != len(header) or any(not v for v in row.values()) for row in rows):
        raise ValueError(f"{path.name} has missing or extra values")
    return rows


def _drafts(row: Row, arm: str, reading: str) -> tuple[str, str]:
    col = ARMS[arm]
    suffix = "_amended" if col == "gptchat" and reading == "amended" else ""
    return row[f"{col}_r1{suffix}"], row[f"{col}_r2{suffix}"]


def compare(direction: str, left: tuple[str, str], right: tuple[str, str]) -> str:
    """Both drafts must strictly beat both other drafts. A missing draft is its own outcome."""
    if direction not in ("higher", "lower"):
        raise ValueError(f"Unknown comparison direction {direction!r}")
    values = left + right
    if any(v != "NA" and not (v.isascii() and v.isdecimal()) for v in values):
        raise ValueError("All E1 deciding values must be nonnegative counts or NA")
    if "NA" in values:
        return "missing"
    factor = 1 if direction == "higher" else -1
    a, b, c, d = (int(v) * factor for v in values)
    if min(a, b) > max(c, d):
        return "first"
    if min(c, d) > max(a, b):
        return "second"
    return "overlap"


@dataclass(frozen=True)
class Reading:
    reading: str
    first: str
    second: str
    deciding: bool
    outcomes: tuple[tuple[str, str], ...]

    @property
    def pair(self) -> str:
        return f"{self.first} against {self.second}"

    def count(self, outcome: str) -> int:
        return sum(value == outcome for _, value in self.outcomes)

    def summary(self) -> Row:
        return dict(
            reading=self.reading,
            comparison=self.pair,
            deciding="yes" if self.deciding else "no",
            cells=str(len(self.outcomes)),
            ahead_first_named=str(self.count("first")),
            ahead_second_named=str(self.count("second")),
        )


def _measures(source_path: Path) -> list[Row]:
    source = _load(source_path)
    cells: list[Row] = []
    for row in source:
        # The amendment filled missing values from two second drafts on development cases.
        # A change anywhere else could silently rewrite the frozen comparison.
        for j in ("gptchat_r1", "gptchat_r2"):
            amended = row[j + "_amended"]
            if row[j] != amended and not (
                j == "gptchat_r2"
                and row["case"] in ("dev family A", "dev family B")
                and row[j] == "NA"
            ):
                raise ValueError("E1 amendment changes data outside the two missing drafts")
        if row["direction"] in ("descriptive", "reported; never deciding"):
            continue
        if row["direction"] not in ("higher", "lower"):
            raise ValueError("Unknown measure direction")
        cells.append(row)
    keys = {(r["case"], r["measure"], r["reader"]) for r in cells}
    if len(keys) != len(cells) or Counter(r["case"] for r in cells) != CASES:
        raise ValueError("Expected 55 distinct deciding cells across the three E1 cases")
    if any(row["gptchat_r2_amended"] == "NA" for row in cells):
        raise ValueError("Missing amended GPT chat value on a deciding cell")
    return cells


def _reconstruct(source_path: Path) -> tuple[list[Reading], list[Row]]:
    cells = _measures(source_path)
    readings: list[Reading] = []
    ahead: list[Row] = []
    for reading in ("frozen", "amended"):
        for first, second, deciding in PAIRS:
            outcomes: list[tuple[str, str]] = []
            for row in cells:
                left = _drafts(row, first, reading)
                right = _drafts(row, second, reading)
                result = compare(row["direction"], left, right)
                outcomes.append((row["case"], result))
                if result in ("first", "second"):
                    ahead.append(
                        {
                            "reading": reading,
                            "set": "like-for-like (deciding)"
                            if deciding
                            else "across runtimes (never deciding)",
                            "comparison": f"{first} against {second}",
                            "arm_ahead": first if result == "first" else second,
                            "measure": row["measure"],
                            "case": row["case"],
                            "reader": row["reader"],
                            "values": " ".join(left) + " against " + " ".join(right),
                        }
                    )
            readings.append(Reading(reading, first, second, deciding, tuple(outcomes)))
    return readings, ahead


@dataclass(frozen=True)
class Chance:
    """What comes out when the recorded drafts are dealt out again between the two sides."""

    ways: int
    first: int  # how many leads the side named first really has
    second: int  # how many the other side really has
    as_large: int  # in how many ways one side, either one, is ahead by at least that much
    leads: Fraction  # the leads of both sides in an average way


def by_chance(cells: Iterable[tuple[str, str, tuple[str, str, str, str]]]) -> Chance:
    """If both sides were equally good, how often would one of them lead by this much?

    Then each draft could just as well have come from the other side. So the four drafts of a
    set are dealt out again, two to each side. There are six ways to do that for each set. A
    deal counts for every measure of its set, because they all describe the same four drafts.
    Each cell is a set, a direction and the four drafts, the first side's two before the other's.
    """
    deals = tuple(combinations(range(4), 2))  # the first one, (0, 1), is what really happened
    sets: dict[str, list[Counter[str]]] = {}
    for case, direction, drafts in cells:
        tallies = sets.setdefault(case, [Counter() for _ in deals])
        for tally, (a, b) in zip(tallies, deals, strict=True):
            c, d = (i for i in range(4) if i not in (a, b))
            tally[compare(direction, (drafts[a], drafts[b]), (drafts[c], drafts[d]))] += 1
    ways = [
        (sum(t["first"] for t in way), sum(t["second"] for t in way))
        for way in product(*sets.values())
    ]
    gaps = [abs(first - second) for first, second in ways]
    return Chance(
        ways=len(ways),
        first=ways[0][0],
        second=ways[0][1],
        as_large=sum(gap >= gaps[0] for gap in gaps),
        leads=Fraction(sum(first + second for first, second in ways), len(ways)),
    )


def same_numbers(cells: Iterable[Row]) -> list[list[str]]:
    """The measures in groups. Those in one group have the same numbers for every draft."""
    rows: dict[str, list[tuple[str, ...]]] = {}
    for cell in cells:
        numbers = tuple(value for name, value in cell.items() if name != "measure")
        rows.setdefault(cell["measure"], []).append(numbers)
    groups: dict[frozenset[tuple[str, ...]], list[str]] = {}
    for measure, numbers in rows.items():
        groups.setdefault(frozenset(numbers), []).append(measure)
    return list(groups.values())


def chances(root: Path = ROOT, *, once: bool = False) -> dict[str, Chance]:
    """By Discepta's model: Opus as first read, and GPT with the two lost chat runs repeated.

    Measures that always have the same numbers may see one thing under several names. With
    ``once``, such a group counts as one measure.
    """
    cells = _measures(root / "data/e1_measures.csv")
    if once:
        kept = {group[0] for group in same_numbers(cells)}
        cells = [cell for cell in cells if cell["measure"] in kept]
    return {
        first: by_chance(
            (r["case"], r["direction"], _drafts(r, first, reading) + _drafts(r, second, reading))
            for r in cells
        )
        for first, second, reading in (
            ("Discepta-Opus", "the Opus chat", "frozen"),
            ("Discepta-GPT", "the GPT chat", "amended"),
        )
    }


def _match(path: Path, expected: list[Row]) -> None:
    def keys(rows: list[Row]) -> Counter[tuple[tuple[str, str], ...]]:
        return Counter(tuple(sorted(row.items())) for row in rows)

    actual = keys(_load(path))
    wanted = keys(expected)
    if actual != wanted:
        example = next(iter((wanted - actual) or (actual - wanted)))
        raise ValueError(f"{path.name} differs from the draft counts near {dict(example)}")


def check(root: Path = ROOT) -> list[Reading]:
    """Check identities, directions, complete values and multiplicities, including repeat rows."""
    readings, ahead = _reconstruct(root / "data/e1_measures.csv")
    _match(root / "data/e1_ahead_cells.csv", ahead)
    _match(root / "data/e1_like_for_like.csv", [r.summary() for r in readings])
    return readings


def _print_chances(by_model: dict[str, Chance]) -> None:
    for first, pair in (
        ("Discepta-Opus", "Discepta-Opus against the Opus chat"),
        ("Discepta-GPT", "Discepta-GPT against the GPT chat, repeated"),
    ):
        c = by_model[first]
        share = f"{float(100 * c.as_large / c.ways):.0f}%"
        print(f"  {pair}: {c.first} to {c.second}, a gap as large in {c.as_large} ways ({share})")


def main(root: Path = ROOT) -> int:
    try:
        readings = check(root)
    except (ValueError, KeyError, OSError, csv.Error) as error:
        print(f"E1 comparison failed. {error}", file=sys.stderr)
        return 1
    print("Who leads, in 55 comparisons per pair")
    print("Reading    First  Second  No lead  Missing  Pair (first against second)")
    for r in readings:
        print(
            f"{NAMES[r.reading]:9}{r.count('first'):>7}{r.count('second'):>8}"
            f"{r.count('overlap'):>9}{r.count('missing'):>9}  {r.pair}"
            + ("" if r.deciding else " (different models)")
        )
    leads = sum(r.count("first") + r.count("second") for r in readings)
    print(
        f"Matched {leads} recorded leads and {len(readings)} pair summaries.\n"
        "First is the reading fixed before the test. Repeated includes two chat runs that I\n"
        "ran again later. Missing means that at least one of the four drafts has no value."
    )
    planned = chances(root)
    print(
        "\nHow often would chance alone give such a gap? The four drafts of each set, dealt out\n"
        f"again between the two sides, in all {planned['Discepta-Opus'].ways} ways:"
    )
    _print_chances(planned)
    matching = [g for g in same_numbers(_measures(root / "data/e1_measures.csv")) if len(g) > 1]
    print("The same, with measures that have the same numbers for every draft counted once")
    print(f"({'; '.join(', '.join(group) for group in matching)}):")
    _print_chances(chances(root, once=True))
    return 0


def _tile(x: int, y: int, outcome: str) -> str:
    color, mark = {
        "first": ("#006e63", "D"),
        "second": ("#883b17", "C"),
        "overlap": ("#c9d9e3", ""),
        "missing": ("#ffffff", ""),
    }[outcome]
    stroke = "#84939d" if outcome == "missing" else color
    tile = f'<rect x="{x}" y="{y}" width="16" height="16" fill="{color}" stroke="{stroke}" rx="2"/>'
    if outcome == "missing":
        return tile + f'<path d="M{x + 2} {y + 14}l12 -12" stroke="#778c9a"/>'
    if mark:
        return (
            tile + f'<text x="{x + 8}" y="{y + 12}" text-anchor="middle" font-size="12" '
            f'font-weight="700" fill="white">{mark}</text>'
        )
    return tile


COLUMNS = ("Set A", "Set B", "New contract")
ROW_NAMES = {
    ("Discepta-GPT", "frozen"): ("GPT", "first reading"),
    ("Discepta-GPT", "amended"): ("GPT", "two chat runs repeated"),
    ("Discepta-Opus", "frozen"): ("Opus", "both readings"),
}


@dataclass(frozen=True)
class ComparisonChart:
    """One square per measure, case and rater family, in CSV order within each case."""

    source: str
    target: str = "tables/e1_coverage.svg"

    def render(self, root: Path) -> str:
        readings, _ = _reconstruct(root / self.source)
        rows = {(r.first, r.reading): r for r in readings if r.deciding}
        # The repeated chat runs were GPT runs, so the Opus pair is drawn once.
        if rows["Discepta-Opus", "amended"].outcomes != rows["Discepta-Opus", "frozen"].outcomes:
            raise ValueError("The Opus comparison differs between the two readings")
        title = "Same model on both sides: who leads?"
        descriptions: list[str] = []
        body: list[str] = []
        for j, (key, (model, note)) in enumerate(ROW_NAMES.items()):
            r = rows[key]
            y = 112 + 98 * j
            lead = f"Discepta {r.count('first')}, chat {r.count('second')}"
            missing = r.count("missing")
            descriptions.append(
                f"{model}, {note}. Discepta leads {r.count('first')}, chat leads "
                f"{r.count('second')}, draft missing {missing}, no clear lead {r.count('overlap')}."
            )
            body.extend(
                [
                    f'<text x="16" y="{y + 14}" font-weight="700">{escape(model)}</text>',
                    f'<text x="16" y="{y + 34}" font-size="13" fill="#405b68">{note}</text>',
                    f'<text x="16" y="{y + 58}" font-size="14">{lead}</text>',
                ]
            )
            for k, case in enumerate(CASES):
                outcomes = [v for c, v in r.outcomes if c == case]
                body.extend(
                    _tile(184 + 104 * k + 18 * (i % 5), y + 18 * (i // 5), outcome)
                    for i, outcome in enumerate(outcomes)
                )
            if j != len(ROW_NAMES) - 1:
                body.append(f'<path d="M16 {y + 84}H480" stroke="#d7dfe3"/>')
        heads = "".join(
            f'<text x="{228 + 104 * k}" y="100">{name}</text>' for k, name in enumerate(COLUMNS)
        )
        return "\n".join(
            [
                '<svg xmlns="http://www.w3.org/2000/svg" width="496" height="400" '
                'viewBox="0 0 496 400" role="img" aria-labelledby="title desc">',
                f'<title id="title">{title}</title>',
                '<desc id="desc">' + escape(" ".join(descriptions)) + "</desc>",
                '<rect width="496" height="400" rx="12" fill="#f8fafb"/>',
                '<g font-family="system-ui,sans-serif" font-size="16" fill="#113643">',
                f'<text x="16" y="28" font-size="19" font-weight="700">{title}</text>',
                '<g font-size="13">',
                _tile(16, 44, "first"),
                '<text x="38" y="57">Discepta leads</text>',
                _tile(142, 44, "second"),
                '<text x="164" y="57">Chat leads</text>',
                _tile(242, 44, "overlap"),
                '<text x="264" y="57">No clear lead</text>',
                _tile(362, 44, "missing"),
                '<text x="384" y="57">Draft missing</text></g>',
                '<text x="16" y="100" font-size="13" fill="#405b68">55 comparisons each</text>',
                f'<g text-anchor="middle" font-size="13" fill="#405b68">{heads}</g>',
                *body,
                "</g></svg>",
                "",
            ]
        )


if __name__ == "__main__":
    sys.exit(main())
