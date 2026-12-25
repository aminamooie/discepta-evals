"""The commands: ``example``, ``plan``, ``prepare`` and ``read``."""

from __future__ import annotations

import argparse
import csv
import json
import sys
from collections.abc import Sequence
from fractions import Fraction
from math import comb
from pathlib import Path

from blindtest.prepare import (
    COLUMNS,
    KEY,
    LEVEL,
    RATINGS,
    BlindTestError,
    Key,
    fingerprint,
    prepare,
)
from blindtest.result import OpenRatingsError, read, report
from demo.reading import needed

EXAMPLE = Path(__file__).resolve().parent / "example.json"
MINE, OTHER, RATERS = "my-product", "plain-chat", ("anna", "ben")
SIZES = (10, 20, 30, 50, 100)
SHARES = (60, 70, 80, 90)  # how often your version really wins, in per cent


def chance_to_notice(size: int, share: int) -> float:
    """How often a rater reads "better" when your version wins ``share``% of the time."""
    wins = needed(size, Fraction(LEVEL))
    if wins is None:
        return 0.0
    p = share / 100
    return sum(comb(size, k) * p**k * (1 - p) ** (size - k) for k in range(wins, size + 1))


def plan() -> str:
    """How many tasks a test needs, as a Markdown table."""
    lines = [
        "| Tasks with a winner | Wins needed | "
        + " | ".join(f"It really wins {share}%" for share in SHARES)
        + " |",
        "| ---: | ---: |" + " ---: |" * len(SHARES),
    ]
    for size in SIZES:
        chances = " | ".join(f"{chance_to_notice(size, share):.0%}" for share in SHARES)
        lines.append(f"| {size} | {needed(size, Fraction(LEVEL))} | {chances} |")
    return "\n".join(lines) + "\n"


def outlook(size: int) -> str:
    """What a test of this size can show, said before anyone spends time on it."""
    if needed(size, Fraction(LEVEL)) is None:
        return (
            f"WARNING: {size} tasks can never show a winner, not even if every rater prefers the "
            f"same version in all of them. You need at least {smallest()}."
        )
    return (
        f"If your version really wins 70% of the time, a rater notices it in "
        f"{chance_to_notice(size, 70):.0%} of tests with {size} tasks. "
        "More about this: python3 -m blindtest plan"
    )


def smallest() -> int:
    """The fewest tasks with which a rater can read anything but "inconclusive"."""
    return next(size for size in range(1, 100) if needed(size, Fraction(LEVEL)))


def write_example(out: Path) -> Key:
    """The three folders you would bring, the test made from them, and two filled-in sheets."""
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise BlindTestError(f"{out} already exists; choose a new folder")
    items: list[dict[str, str]] = []
    choices: dict[str, dict[str, list[str]]] = {rater: {} for rater in RATERS}
    for entry in json.loads(EXAMPLE.read_text(encoding="utf-8")):
        items.append({name: entry[name] for name in ("item", "task", MINE, OTHER)})
        for rater in RATERS:
            choices[rater][entry["item"]] = entry[rater]
    for folder, field in (("tasks", "task"), (MINE, MINE), (OTHER, OTHER)):
        (out / folder).mkdir(parents=True)
        for item in items:
            (out / folder / f"{item['item']}.md").write_text(item[field] + "\n", encoding="utf-8")
    test = out / "test"
    key = prepare(out / "tasks", out / MINE, out / OTHER, RATERS, test, salt="example")
    for rater in RATERS:
        with (test / RATINGS / f"{rater}.csv").open("w", encoding="utf-8", newline="") as sheet:
            writer = csv.writer(sheet, lineterminator="\n")
            writer.writerow(COLUMNS)
            for task, mine_is_a in key.mine_is_a.items():
                choice, harm_mine, harm_other = choices[rater][task]
                label = {MINE: "A" if mine_is_a else "B", OTHER: "B" if mine_is_a else "A"}
                harm = (harm_mine, harm_other) if mine_is_a else (harm_other, harm_mine)
                writer.writerow([task, label.get(choice, choice), *harm, ""])
    return key


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python3 -m blindtest",
        description="Compare your version with another one, without knowing whose answer is whose.",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    example = commands.add_parser("example", help="write an invented test with filled-in sheets")
    example.add_argument("--out", type=Path, default=Path("blindtest-example"))
    commands.add_parser("plan", help="show how many tasks a test needs")
    new = commands.add_parser("prepare", help="make packets, rating sheets and a key")
    new.add_argument("--tasks", type=Path, required=True, help="folder with one file per task")
    new.add_argument("--mine", type=Path, required=True, help="folder with your version's answers")
    new.add_argument("--other", type=Path, required=True, help="folder with the other answers")
    new.add_argument("--rater", action="append", default=[], help="repeat for each rater")
    new.add_argument("--out", type=Path, required=True, help="a new folder for the test")
    new.add_argument(
        "--giveaway", action="append", default=[], help="a word that no answer may contain"
    )
    new.add_argument("--allow-missing", action="store_true", help="accept tasks without an answer")
    result = commands.add_parser("read", help="read a test when every sheet is filled in")
    result.add_argument("test", type=Path, help="the folder that prepare made")
    args = parser.parse_args(argv)
    try:
        if args.command == "example":
            write_example(args.out)
            print(f"Wrote an invented test to {args.out}. Two raters have filled in their sheets.")
            print(f"Now run: python3 -m blindtest read {args.out / 'test'}")
        elif args.command == "plan":
            print(plan(), end="")
        elif args.command == "prepare":
            key = prepare(
                args.tasks,
                args.mine,
                args.other,
                args.rater,
                args.out,
                giveaways=args.giveaway,
                allow_missing=args.allow_missing,
            )
            digest = fingerprint((args.out / KEY).read_bytes())
            print(f"{len(key.mine_is_a)} tasks are ready in {args.out}.")
            print(outlook(len(key.mine_is_a)))
            print("Give every rater the packets folder and their own sheet from ratings.")
            print("Keep the private folder to yourself: it says whose answer is whose.")
            print(f"Key: sha256 {digest}")
            print("Send that line to someone before the rating starts, and you can show later that")
            print("neither the key nor the answers were changed.")
        else:
            print(report(read(args.test), args.test), end="")
    except OpenRatingsError as error:
        print(f"Not finished: {error}.", file=sys.stderr)
        return 2
    except (BlindTestError, OSError) as error:
        print(f"Can't do that: {error}.", file=sys.stderr)
        return 1
    return 0
