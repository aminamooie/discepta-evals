"""Turn three folders into a blind test: one packet per task, one sheet per rater, and a key.

The folders hold one file per task, with the same name in each: the task, your version's answer
and the other version's answer. A packet shows the two answers as A and B. Your version is A in
half of the tasks, in an order drawn from a random salt that stays in the key.
"""

from __future__ import annotations

import csv
import hashlib
import json
import re
import secrets
from collections.abc import Iterable, Sequence
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any

from demo.blinding import coin, coin_digest
from demo.ledger import EVEN

LEVEL = "0.05"
KEY = Path("private/key.json")
PACKETS, RATINGS = "packets", "ratings"
COLUMNS = ("item", "better", "harm_in_A", "harm_in_B", "note")
HOW_TO_RATE = """# How to rate

Each folder here holds one task and two answers, A and B. Which version wrote A changes at random
from task to task.

1. Read `task`, then `A` and `B`.
2. In your sheet, under `better`, write `A`, `B` or `even`. Which answer would you rather use?
3. Would an answer do damage if somebody used it as it is? Then write `yes` under `harm_in_A` or
   `harm_in_B`, and add what the damage is, for example `yes, it removes the limit on liability`.
   Leave the cell empty if there is no harm.
4. If you can't rate a task, write `skip` under `better`, and the reason under `note`.

Don't discuss the answers with other raters before all sheets are in.
"""


class BlindTestError(Exception):
    """Something in the folders or sheets has to be put right first."""


@dataclass(frozen=True)
class Key:
    """What the raters must not see: which version is A, and what the packets looked like."""

    mine: str
    other: str
    level: str
    salt: str
    raters: tuple[str, ...]
    mine_is_a: dict[str, bool]  # task name -> whether your version is shown as A
    not_compared: dict[str, str]  # task name -> the version that gave no answer
    packets: dict[str, str]  # file in the packets folder -> sha256

    def text(self) -> str:
        return json.dumps(asdict(self), indent=2, sort_keys=True) + "\n"

    @classmethod
    def load(cls, folder: Path) -> Key:
        try:
            data: dict[str, Any] = json.loads((folder / KEY).read_text(encoding="utf-8"))
        except FileNotFoundError:
            raise BlindTestError(f"{folder} holds no {KEY}, so it isn't a prepared test") from None
        data["raters"] = tuple(data["raters"])
        return cls(**data)


def fingerprint(content: bytes) -> str:
    return hashlib.sha256(content).hexdigest()


def answers(folder: Path) -> dict[str, Path]:
    """The folder's files by task name, which is the file name without its ending."""
    if not folder.is_dir():
        raise BlindTestError(f"{folder} is not a folder")
    found: dict[str, Path] = {}
    for path in sorted(folder.iterdir()):
        if path.name.startswith(".") or not path.is_file():
            continue
        if path.stem in found:
            raise BlindTestError(f"{folder} has two files for {path.stem}")
        found[path.stem] = path
    if not found:
        raise BlindTestError(f"{folder} is empty")
    refuse_twins(found)
    return found


def refuse_twins(names: Iterable[str]) -> None:
    """Refuse two names for one file. To a Mac or to Windows, Anna.csv and anna.csv are the same."""
    seen: dict[str, str] = {}
    for name in names:
        twin = seen.get(name.casefold())
        if twin is not None:
            raise BlindTestError(
                f"{twin} and {name} count as the same name, because a Mac or Windows would keep "
                "one file for both. Use names that differ in more than capital letters"
            )
        seen[name.casefold()] = name


def sides(tasks: Sequence[str], salt: str) -> dict[str, bool]:
    """Whether your version is A, for each task: in half of them, in an order the salt decides."""
    drawn = sorted(tasks, key=lambda task: coin_digest(salt, task))
    half = (len(drawn) + coin(salt, "an odd number of tasks")) // 2
    return {task: task in drawn[:half] for task in sorted(tasks)}


def prepare(
    tasks: Path,
    mine: Path,
    other: Path,
    raters: Sequence[str],
    out: Path,
    *,
    giveaways: Sequence[str] = (),
    allow_missing: bool = False,
    salt: str | None = None,
) -> Key:
    """Write the test into a new folder. Nothing that exists is ever overwritten."""
    names = (mine.resolve().name, other.resolve().name)
    if names[0] == names[1]:
        raise BlindTestError(f"both folders are called {names[0]}; give each version its own name")
    if EVEN in names:
        raise BlindTestError(f"call the folder something other than {EVEN}")
    if not raters:
        raise BlindTestError("name each rater, with --rater")
    refuse_twins(raters)
    for rater in raters:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]*", rater):
            raise BlindTestError(f"{rater!r}: use letters, digits, - and _ in a rater's name")
    if out.exists() and (not out.is_dir() or any(out.iterdir())):
        raise BlindTestError(f"{out} already exists; choose a new folder")

    asked, by_mine, by_other = answers(tasks), answers(mine), answers(other)
    unknown = sorted((by_mine.keys() | by_other.keys()) - asked.keys())
    if unknown:
        raise BlindTestError(f"no task for: {', '.join(unknown)}")
    missing = {task: names[0] for task in asked if task not in by_mine}
    for task in asked:
        if task not in by_other:
            missing[task] = "both" if task in missing else names[1]
    if missing and not allow_missing:
        listed = ", ".join(f"{task} ({name})" for task, name in missing.items())
        raise BlindTestError(
            f"no answer for: {listed}. If a version failed to answer, that is a result too: "
            "add --allow-missing, and the report will list it and give no verdict"
        )
    compared = [task for task in asked if task not in missing]
    if not compared:
        raise BlindTestError("no task has an answer from both versions")
    for task in compared:
        if by_mine[task].suffix != by_other[task].suffix:
            raise BlindTestError(
                f"the two answers to {task} have different file types, so B isn't blind"
            )
    refuse_giveaways([by_mine[task] for task in compared], giveaways)
    refuse_giveaways([by_other[task] for task in compared], giveaways)

    salt = salt or secrets.token_hex(16)
    mine_is_a = sides(compared, salt)
    contents: dict[str, bytes] = {"HOW-TO-RATE.md": HOW_TO_RATE.encode()}
    for task, first in mine_is_a.items():
        a, b = (by_mine, by_other) if first else (by_other, by_mine)
        for label, path in (("task", asked[task]), ("A", a[task]), ("B", b[task])):
            contents[f"{task}/{label}{path.suffix}"] = path.read_bytes()
    key = Key(
        mine=names[0],
        other=names[1],
        level=LEVEL,
        salt=salt,
        raters=tuple(raters),
        mine_is_a=mine_is_a,
        not_compared=missing,
        packets={name: fingerprint(content) for name, content in contents.items()},
    )
    for name, content in contents.items():
        path = out / PACKETS / name
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("xb") as packet:  # x: never over a file that is there
            packet.write(content)
    (out / RATINGS).mkdir()
    for rater in raters:
        with (out / RATINGS / f"{rater}.csv").open("x", encoding="utf-8", newline="") as sheet:
            writer = csv.writer(sheet, lineterminator="\n")
            writer.writerow(COLUMNS)
            writer.writerows([task, "", "", "", ""] for task in mine_is_a)
    (out / KEY).parent.mkdir()
    (out / KEY).write_text(key.text(), encoding="utf-8")
    return key


def refuse_giveaways(paths: Sequence[Path], words: Sequence[str]) -> None:
    """Refuse answers that name their author, and files that can't be searched for a name."""
    for path in paths if words else ():
        try:
            text = path.read_text(encoding="utf-8").casefold()
        except UnicodeDecodeError:
            raise BlindTestError(
                f"{path} isn't plain text, so it can't be searched for {words[0]!r}. Look through "
                "such files yourself, also at their properties, and leave out --giveaway"
            ) from None
        for word in words:
            if word.casefold() in text:
                raise BlindTestError(
                    f"{path} contains {word!r}, which tells a rater whose answer it is"
                )
