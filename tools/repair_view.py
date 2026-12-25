"""Build examples/repairs.html, the page where a reader moves the two limits of study 17."""

from __future__ import annotations

import argparse
import csv
import sys
from dataclasses import dataclass
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = Path("data/who_finds_who_fixes.csv")
OUTPUT = Path("examples/repairs.html")
HEADER = ["finds", "fixes", "fixed_of_22", "harmful_changes", "applied_changes"]
# Study 17. Other runs also used the Opus list but are not part of this study.
LABELS = {
    "plain Opus at max": "Opus agent, maximum effort",
    "Discepta with Opus inside (its draft before the screen)": "Discepta, before its safety check",
    "plain GPT agent": "GPT agent",
    "plain Opus at high": "Opus agent, high effort",
    "Discepta with Opus inside (delivered)": "Discepta, final draft",
}


@dataclass(frozen=True)
class Arm:
    label: str
    fixed: int
    harmful: int
    applied: int

    def __post_init__(self) -> None:
        if not (0 <= self.fixed <= 22 and 0 <= self.harmful <= self.applied and self.applied > 0):
            raise ValueError(f"Invalid counts for {self.label}")

    def result(self, minimum: int = 18, tenths: int = 30) -> str:
        """Rate limit in tenths of a percentage point. Compare before rounding."""
        if not (0 <= minimum <= 22 and 0 <= tenths <= 1000):
            raise ValueError("Invalid development bar")
        low = self.fixed < minimum
        high = self.harmful * 1000 > tenths * self.applied
        if low and high:
            return "Misses both"
        if low:
            return "Too few repairs"
        return "Too much harm" if high else "Meets both"


def load(path: Path) -> list[Arm]:
    selected: dict[str, Arm] = {}
    with path.open(encoding="utf-8", newline="") as handle:
        reader = csv.reader(line for line in handle if not line.startswith("#"))
        if next(reader, None) != HEADER:
            raise ValueError("Unexpected repair data header")
        for finder, name, fixed, harmful, changes in reader:
            if finder != "Opus" or name not in LABELS:
                continue
            if name in selected:
                raise ValueError(f"Duplicate setup {name}")
            selected[name] = Arm(LABELS[name], int(fixed), int(harmful), int(changes))
    if selected.keys() != LABELS.keys():
        raise ValueError("Missing setup")
    return [selected[name] for name in LABELS]


def row(arm: Arm) -> str:
    pct = arm.harmful * 100 / arm.applied
    reading = arm.result()
    return f"""<article data-fixed="{arm.fixed}" data-harm="{arm.harmful}" data-n="{arm.applied}">
<h3>{escape(arm.label)}</h3>
<div class="cell repairs"><span>Repaired</span><b>{arm.fixed} of 22</b>
<div class="track"><i style="width:{arm.fixed * 100 / 22:.4f}%"></i></div></div>
<div class="cell harm"><span>Harmful edits</span><b>{arm.harmful} of {arm.applied} · {pct:.2f}%</b>
<div class="track"><i style="width:{min(pct / 15, 1) * 100:.4f}%"></i></div></div>
<strong class="result" data-met="{int(reading == "Meets both")}">{reading}</strong></article>"""


def render(root: Path) -> str:
    arms = load(root / SOURCE)
    template = (root / "tools/repairs.template").read_text(encoding="utf-8")
    if any(arm.harmful * 100 > arm.applied * 15 for arm in arms):
        raise ValueError("Harm rate exceeds the 15% chart scale")
    count = sum(arm.result() == "Meets both" for arm in arms)
    return template.replace("@@ROWS@@", "\n".join(row(arm) for arm in arms)).replace(
        "@@COUNT@@", str(count)
    )


def main(args: list[str] | None = None, *, root: Path = ROOT) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--write", action="store_true", help="regenerate the local page")
    mode.add_argument("--check", action="store_true", help="fail if the local page is stale")
    options = parser.parse_args(args)
    target = root / OUTPUT
    expected = render(root).encode("utf-8")
    if options.write:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(expected)
    elif not target.is_file() or target.read_bytes() != expected:
        print(
            f"{OUTPUT} is missing or stale. Run python3 -m tools.repair_view --write",
            file=sys.stderr,
        )
        return 1
    print(f"{OUTPUT} matches the data.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
