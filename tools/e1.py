"""Reconstruct the E1 comparison from the reported draft values.

Run python3 -m tools.e1 from the checkout. This is an arithmetic check on
published aggregates. No original documents or new model ratings are used.
"""

from __future__ import annotations

import csv
import sys
from collections import Counter
from dataclasses import dataclass
from html import escape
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


def main(root: Path = ROOT) -> int:
    try:
        readings = check(root)
    except (ValueError, KeyError, OSError, csv.Error) as error:
        print(f"E1 comparison failed. {error}", file=sys.stderr)
        return 1
    print("Reading   Ahead (first/second)   Overlap   Missing    Pair")
    for r in readings:
        print(
            f"{r.reading:8}  {r.count('first'):>4} / {r.count('second'):<4} "
            f"{r.count('overlap'):>14} {r.count('missing'):>9}    {r.pair}"
            + ("" if r.deciding else " (descriptive)")
        )
    leads = sum(r.count("first") + r.count("second") for r in readings)
    print(
        f"Matched {leads} recorded leads and {len(readings)} pair summaries. "
        "Missing means at least one draft value was unavailable."
    )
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


@dataclass(frozen=True)
class ComparisonChart:
    """One square per measure, case and reader, in CSV order within each case."""

    source: str
    target: str = "tables/e1_coverage.svg"

    def render(self, root: Path) -> str:
        readings, _ = _reconstruct(root / self.source)
        rows = [r for r in readings if r.deciding]
        rows.sort(key=lambda r: (r.first, r.reading != "frozen"))
        descriptions: list[str] = []
        body: list[str] = []
        for j, r in enumerate(rows):
            y = 108 + 94 * j
            name = r.first.removeprefix("Discepta-") + " · " + r.reading
            counts = f"{r.count('first')} D   {r.count('second')} C"
            missing = r.count("missing")
            descriptions.append(
                f"{name}. Discepta ahead {r.count('first')}, chat ahead {r.count('second')}, "
                f"missing {missing}, overlapping {r.count('overlap')}."
            )
            body.extend(
                [
                    f'<text x="16" y="{y + 16}" font-weight="650">{escape(name)}</text>',
                    f'<text x="16" y="{y + 43}">{counts}</text>',
                    f'<text x="16" y="{y + 66}" fill="#405b68">{missing} missing</text>',
                ]
            )
            for k, case in enumerate(CASES):
                outcomes = [v for c, v in r.outcomes if c == case]
                body.extend(
                    _tile(176 + 104 * k + 18 * (i % 5), y + 18 * (i // 5), outcome)
                    for i, outcome in enumerate(outcomes)
                )
            if j != len(rows) - 1:
                body.append(f'<path d="M16 {y + 82}H472" stroke="#d7dfe3"/>')
        return "\n".join(
            [
                '<svg xmlns="http://www.w3.org/2000/svg" width="488" height="486" '
                'viewBox="0 0 488 486" role="img" aria-labelledby="title desc">',
                '<title id="title">E1 · What the two reruns changed</title>',
                '<desc id="desc">' + escape(" ".join(descriptions)) + "</desc>",
                '<rect width="488" height="486" rx="12" fill="#f8fafb"/>',
                '<g font-family="system-ui,sans-serif" font-size="16" fill="#113643">',
                '<text x="16" y="27" font-size="19" font-weight="700">'
                "E1 · What the two reruns changed</text>",
                _tile(16, 43, "first"),
                '<text x="38" y="57">Discepta</text>',
                _tile(125, 43, "second"),
                '<text x="147" y="57">Chat</text>',
                _tile(201, 43, "overlap"),
                '<text x="224" y="57">Overlap</text>',
                _tile(308, 43, "missing"),
                '<text x="331" y="57">Missing draft</text>',
                '<text x="16" y="94" fill="#405b68">55 cells per row</text>',
                '<g text-anchor="middle"><text x="220" y="94">Dev A</text>'
                '<text x="324" y="94">Dev B</text>'
                '<text x="428" y="94">Fresh</text></g>',
                *body,
                "</g></svg>",
                "",
            ]
        )


if __name__ == "__main__":
    sys.exit(main())
