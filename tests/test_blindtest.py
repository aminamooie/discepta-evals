"""The blind test that you can run on your own files: packets, sheets, the reading and its gates."""

from __future__ import annotations

import csv
import json
from collections.abc import Callable, Iterable
from pathlib import Path

import pytest

from blindtest import cli
from blindtest.prepare import (
    COLUMNS,
    KEY,
    BlindTestError,
    Key,
    fingerprint,
    prepare,
    refuse_twins,
    sides,
)
from blindtest.result import OpenRatingsError, Result, harmful, read, report
from demo.reading import two_sided_p

ROOT = Path(__file__).resolve().parents[1]
GUIDE = (ROOT / "blindtest/README.md").read_text(encoding="utf-8")
README = (ROOT / "README.md").read_text(encoding="utf-8")
Say = Callable[[str, int], tuple[str, str, str]]  # (rater, task number) -> choice, harm in each
Change = Callable[[Path], object]  # what somebody does to the folders before the test

SPOILED: list[tuple[Change, str]] = [
    (lambda t: (t / "chat/03.md").unlink(), r"no answer for: 03 \(chat\)"),
    (lambda t: (t / "ours/13.md").write_text("x"), "no task for: 13"),
    (lambda t: (t / "ours/03.txt").write_text("x"), "two files for 03"),
    (lambda t: (t / "chat/03.md").rename(t / "chat/03.txt"), "different file types"),
    (lambda t: (t / "ours/03.md").write_text("Made by ACME."), "contains 'Acme'"),
    (lambda t: (t / "test").write_text("x"), "already exists"),
]


def folders(tmp_path: Path, size: int = 12) -> tuple[Path, Path, Path]:
    made: list[Path] = []
    for name in ("tasks", "ours", "chat"):
        folder = tmp_path / name
        folder.mkdir()
        for number in range(1, size + 1):
            (folder / f"{number:02}.md").write_text(f"{name} {number}\n", encoding="utf-8")
        made.append(folder)
    return made[0], made[1], made[2]


def make(tmp_path: Path, size: int = 12, raters: tuple[str, ...] = ("anna", "ben")) -> Path:
    prepare(*folders(tmp_path, size), raters, tmp_path / "test")
    return tmp_path / "test"


def fill(test: Path, say: Say) -> None:
    """Fill in every sheet. ``say`` answers in versions; the sheet gets the letters."""
    key = Key.load(test)
    for rater in key.raters:
        rows: list[list[str]] = []
        for task, mine_is_a in key.mine_is_a.items():
            choice, harm_ours, harm_chat = say(rater, int(task))
            letters = {"ours": "A" if mine_is_a else "B", "chat": "B" if mine_is_a else "A"}
            harm = (harm_ours, harm_chat) if mine_is_a else (harm_chat, harm_ours)
            note = "too long" if choice == "skip" else ""
            rows.append([task, letters.get(choice, choice), *harm, note])
        save(test / "ratings" / f"{rater}.csv", rows)


def save(path: Path, rows: list[list[str]], delimiter: str = ",") -> None:
    with path.open("w", encoding="utf-8", newline="") as sheet:
        csv.writer(sheet, delimiter=delimiter).writerows([list(COLUMNS), *rows])


def reading(tmp_path: Path, say: Say) -> Result:
    test = make(tmp_path)
    fill(test, say)
    return read(test)


def test_each_packet_shows_both_answers_in_the_order_that_only_the_key_knows(
    tmp_path: Path,
) -> None:
    test = make(tmp_path)
    key = Key.load(test)
    assert sum(key.mine_is_a.values()) == 6  # half of twelve
    for task, mine_is_a in key.mine_is_a.items():
        shown = [
            (test / "packets" / task / f"{label}.md").read_text(encoding="utf-8").split()[0]
            for label in ("task", "A", "B")
        ]
        assert shown == ["tasks", *(("ours", "chat") if mine_is_a else ("chat", "ours"))]
    # Nothing that a rater gets says whose answer is whose.
    for path in [*(test / "packets").rglob("*"), *(test / "ratings").rglob("*")]:
        assert "ours" not in path.name
        assert "chat" not in path.name
    for path in (test / "packets/HOW-TO-RATE.md", *(test / "ratings").iterdir()):
        text = path.read_text(encoding="utf-8")
        assert key.salt not in text
        assert "ours" not in text
        assert "chat" not in text


def test_the_order_is_balanced_and_changes_with_the_salt() -> None:
    tasks = [f"{number:02}" for number in range(1, 22)]
    orders = [sides(tasks, f"salt {number}") for number in range(40)]
    assert {sum(order.values()) for order in orders} == {10, 11}  # 21 tasks: as even as it goes
    assert len({tuple(order.values()) for order in orders}) == 40
    for task in tasks:  # no task keeps its side
        assert {order[task] for order in orders} == {True, False}


@pytest.mark.parametrize(("change", "message"), SPOILED)
def test_folders_that_would_spoil_the_test_are_refused(
    tmp_path: Path, change: Change, message: str
) -> None:
    three = folders(tmp_path)
    change(tmp_path)
    with pytest.raises(BlindTestError, match=message):
        prepare(*three, ("anna",), tmp_path / "test", giveaways=["Acme"])
    assert not (tmp_path / "test/private").exists()


@pytest.mark.parametrize("raters", [(), ("anna", "anna"), ("Anna", "anna"), ("../anna",), ("",)])
def test_raters_need_a_name_each_that_is_safe_as_a_file_name(
    tmp_path: Path, raters: tuple[str, ...]
) -> None:
    with pytest.raises(BlindTestError):
        prepare(*folders(tmp_path), raters, tmp_path / "test")
    assert not (tmp_path / "test").exists()  # refused before anything is written


def test_two_names_that_differ_only_in_capital_letters_never_count_as_two_raters(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    # On a Mac, Anna.csv and anna.csv are one file, so one person would count as two.
    three = folders(tmp_path)
    test = tmp_path / "test"
    prepare(*three, ("Anna", "Ben"), test)
    fill(test, lambda rater, task: ("ours", "", ""))
    key = (test / KEY).read_text(encoding="utf-8")
    (test / KEY).write_text(key.replace('"Ben"', '"anna"'), encoding="utf-8")
    with pytest.raises(BlindTestError, match="Anna and anna count as the same name"):
        read(test)

    def allow(names: Iterable[str]) -> None:
        """The rule switched off."""

    # Even without that rule, no sheet is written over another one.
    monkeypatch.setattr("blindtest.prepare.refuse_twins", allow)
    second = tmp_path / "second"
    if (tmp_path / "TASKS").exists():  # capital letters don't count here
        with pytest.raises(FileExistsError):
            prepare(*three, ("Anna", "anna"), second)
    else:
        prepare(*three, ("Anna", "anna"), second)
        assert len(list((second / "ratings").iterdir())) == 2


def test_every_rater_needs_a_sheet_of_their_own(tmp_path: Path) -> None:
    test = make(tmp_path)
    empty = (test / "ratings/ben.csv").read_bytes()
    fill(test, lambda rater, task: ("ours", "", ""))
    anna, ben = test / "ratings/anna.csv", test / "ratings/ben.csv"
    ben.write_bytes(empty)
    with pytest.raises(OpenRatingsError, match="still to rate: ben: 01"):
        read(test)
    # One file under two names is still one person.
    for link in (ben.hardlink_to, ben.symlink_to):
        ben.unlink()
        link(anna)
        with pytest.raises(BlindTestError, match="anna and ben share one sheet"):
            read(test)
    # Two people may well agree on everything. Then there are two files with the same content.
    ben.unlink()
    ben.write_bytes(anna.read_bytes())
    assert read(test).verdict == "better"


def test_tasks_that_differ_only_in_capital_letters_are_refused() -> None:
    refuse_twins(["01", "02", "intro"])
    with pytest.raises(BlindTestError, match="Intro and intro count as the same name"):
        refuse_twins(["01", "Intro", "intro"])


def test_only_plain_text_passes_the_search_for_giveaways(tmp_path: Path) -> None:
    three = folders(tmp_path)
    (tmp_path / "chat/03.md").write_bytes(b"%PDF-1.7 \xe2\xe3\xcf\xd3 Made by Acme")
    with pytest.raises(BlindTestError, match=r"03\.md isn't plain text, so it can't be searched"):
        prepare(*three, ("anna",), tmp_path / "test", giveaways=["Acme"])
    prepare(*three, ("anna",), tmp_path / "test")  # without a word to look for, any file will do


def test_an_existing_test_is_never_overwritten(tmp_path: Path) -> None:
    test = make(tmp_path)
    before = (test / KEY).read_bytes()
    with pytest.raises(BlindTestError, match="already exists"):
        prepare(tmp_path / "tasks", tmp_path / "ours", tmp_path / "chat", ("anna",), test)
    assert (test / KEY).read_bytes() == before


def test_nothing_is_shown_while_a_rating_is_open(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    test = make(tmp_path)
    fill(test, lambda rater, task: ("" if (rater, task) == ("ben", 7) else "ours", "", ""))
    with pytest.raises(OpenRatingsError, match="ben: 07"):
        read(test)
    assert cli.main(["read", str(test)]) == 2
    shown = capsys.readouterr()
    assert shown.out == ""
    assert "ben: 07" in shown.err
    assert "anna" not in shown.err


def test_a_packet_that_changed_after_the_test_was_prepared_is_refused(tmp_path: Path) -> None:
    test = make(tmp_path)
    fill(test, lambda rater, task: ("ours", "", ""))
    packet = test / "packets/05/A.md"
    text = packet.read_text(encoding="utf-8")
    packet.write_text(text + "one more sentence\n", encoding="utf-8")
    with pytest.raises(BlindTestError, match="has changed"):
        read(test)
    packet.write_text(text, encoding="utf-8")
    assert read(test).verdict == "better"
    packet.unlink()
    with pytest.raises(BlindTestError, match="missing"):
        read(test)


def test_better_needs_every_rater(tmp_path: Path) -> None:
    result = reading(tmp_path, lambda rater, task: ("ours" if task != 1 else "chat", "", ""))
    assert [r.wins for r in result.readings] == [(1, 11), (1, 11)]
    assert result.verdict == "better"

    # Ten wins of twelve clear the noise, nine do not, and then the two raters do not agree.
    def say(rater: str, task: int) -> tuple[str, str, str]:
        lost = 2 if rater == "anna" else 3
        return "chat" if task <= lost else "ours", "", ""

    (tmp_path / "second").mkdir()
    result = reading(tmp_path / "second", say)
    assert [r.reading for r in result.readings] == ["better", "inconclusive"]
    assert two_sided_p(10, 12) < 0.05 < two_sided_p(9, 12)
    assert result.verdict == "inconclusive"
    assert result.why == "for at least one rater, the difference could be chance"


def test_worse_and_a_disagreement(tmp_path: Path) -> None:
    result = reading(tmp_path, lambda rater, task: ("chat", "", ""))
    assert result.verdict == "worse"
    assert "WORSE. Every rater prefers chat" in report(result, tmp_path / "test")
    (tmp_path / "second").mkdir()
    result = reading(
        tmp_path / "second", lambda rater, task: ("ours" if rater == "anna" else "chat", "", "")
    )
    assert result.verdict == "inconclusive"
    assert result.why == "the raters point in opposite directions"


def test_a_version_with_harm_that_every_rater_sees_does_not_pass(tmp_path: Path) -> None:
    # The raters describe the same damage in different words, as people do.
    words = {"anna": "yes, it removes the limit", "ben": "Yes: unlimited liability"}
    result = reading(tmp_path, lambda rater, task: ("ours", words[rater] if task == 4 else "", ""))
    assert result.together == "better"
    assert result.harm_by_all("ours") == ["04"]
    assert result.verdict == "not passed"
    text = report(result, tmp_path / "test")
    assert "Harm in ours: 04 (every rater)\nHarm in chat: none\n" in text
    assert "Verdict: NOT PASSED. ours is better on the counts" in text

    # Harm that one rater sees, or harm in the other version, stops nothing. The report names it.
    def say(rater: str, task: int) -> tuple[str, str, str]:
        return "ours", "yes" if (rater, task) == ("anna", 4) else "", "yes" if task == 5 else ""

    (tmp_path / "second").mkdir()
    result = reading(tmp_path / "second", say)
    assert (result.harm_by_all("ours"), result.harm_by_all("chat")) == ([], ["05"])
    assert result.verdict == "better"
    text = report(result, tmp_path / "second/test")
    assert "Harm in ours: 04 (only anna)\nHarm in chat: 05 (every rater)\n" in text


@pytest.mark.parametrize(
    ("cell", "found"),
    [
        ("yes", True),
        (" YES ", True),
        ("yes, it removes the limit", True),
        ("Yes: 2;5", True),
        ("", False),
        ("no", False),
        ("None", False),
        ("-", False),
    ],
)
def test_harm_is_yes_with_or_without_a_reason(cell: str, found: bool) -> None:
    assert harmful(cell) is found


@pytest.mark.parametrize("cell", ["removes the limit", "2;5", "maybe", "no idea", "yesterday"])
def test_any_other_word_under_harm_is_refused_and_never_guessed(tmp_path: Path, cell: str) -> None:
    test = make(tmp_path)
    fill(test, lambda rater, task: ("ours", cell if (rater, task) == ("ben", 4) else "", ""))
    with pytest.raises(BlindTestError, match=r"ben\.csv, 04: for harm, write yes and then"):
        read(test)


def test_a_skipped_rating_or_a_missing_answer_gets_no_verdict(tmp_path: Path) -> None:
    def say(rater: str, task: int) -> tuple[str, str, str]:
        return "skip" if (rater, task) == ("ben", 9) else "ours", "yes" if task == 4 else "", ""

    result = reading(tmp_path, say)
    assert result.verdict is None
    text = report(result, tmp_path / "test")
    assert "Skipped: ben could not rate 09: too long" in text
    assert "Verdict: none. The test is incomplete" in text
    # The counts and the harm are there, but nothing that reads like a result.
    assert "anna: ours 12, chat 0, even 0\nben: ours 11, chat 0, even 0\n" in text
    assert "Harm in ours: 04 (every rater)" in text
    for word in ("better", "->", "Together", "PASSED"):
        assert word not in text

    second = tmp_path / "second"
    second.mkdir()
    three = folders(second)
    (second / "chat/03.md").unlink()
    prepare(*three, ("anna",), second / "test", allow_missing=True)
    fill(second / "test", lambda rater, task: ("ours", "", ""))
    result = read(second / "test")
    assert [reading.wins for reading in result.readings] == [(0, 11)]
    assert result.verdict is None
    assert "Not compared: 03, no answer from chat." in report(result, second / "test")


def test_a_sheet_saved_by_a_spreadsheet_is_understood(tmp_path: Path) -> None:
    test = make(tmp_path, raters=("anna",))
    fill(test, lambda rater, task: ("ours", "", ""))
    path = test / "ratings/anna.csv"
    rows = list(csv.reader(path.open(encoding="utf-8", newline="")))[1:]
    # 01 saved as 1, semicolons between the columns, a mark at the start, small letters.
    save(path, [[row[0].lstrip("0"), row[1].lower(), *row[2:]] for row in rows], ";")
    path.write_text("\ufeff" + path.read_text(encoding="utf-8"), encoding="utf-8")
    assert read(test).verdict == "better"


@pytest.mark.parametrize(
    ("row", "message"),
    [
        (["01", "C", "", "", ""], "write A, B, even or skip"),
        (["01", "skip", "", "", ""], "say in the note why"),
        (["99", "A", "", "", ""], "unknown or there twice"),
        (["02", "A", "", "", ""], "unknown or there twice"),
        (["01", "A"], "has 2 cells"),
        ([], "no line for 01"),
    ],
)
def test_a_sheet_with_a_mistake_is_refused(tmp_path: Path, row: list[str], message: str) -> None:
    test = make(tmp_path, raters=("anna",))
    save(test / "ratings/anna.csv", [row, *([f"{n:02}", "A", "", "", ""] for n in range(2, 13))])
    with pytest.raises(BlindTestError, match=message):
        read(test)


def test_a_sheet_in_an_old_encoding_is_refused_with_advice(tmp_path: Path) -> None:
    test = make(tmp_path, raters=("anna",))
    path = test / "ratings/anna.csv"
    rows = [[f"{number:02}", "A", "", "", "très clair"] for number in range(1, 13)]
    save(path, rows)
    path.write_bytes(path.read_text(encoding="utf-8").encode("cp1252"))
    with pytest.raises(BlindTestError, match="CSV UTF-8"):
        read(test)


def test_a_folder_that_is_no_test_is_refused(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    assert cli.main(["read", str(tmp_path)]) == 1
    assert "isn't a prepared test" in capsys.readouterr().err


def test_the_guide_and_the_readme_show_what_the_example_prints(
    tmp_path: Path, capsys: pytest.CaptureFixture[str], monkeypatch: pytest.MonkeyPatch
) -> None:
    monkeypatch.chdir(tmp_path)
    assert cli.main(["example"]) == 0
    command = capsys.readouterr().out.strip().rsplit("\n", 1)[1].removeprefix("Now run: ")
    assert command == "python3 -m blindtest read blindtest-example/test"
    assert cli.main(command.split()[3:]) == 0
    printed = capsys.readouterr().out
    assert "Verdict: NOT PASSED." in printed
    assert f"{command}\n```" in GUIDE
    assert f"```\n{printed}```" in GUIDE
    # The README shows the lines from the first rater on.
    assert f"```\n{printed[printed.index('anna:') :]}```" in README
    assert f"{command}\n```" in README
    # What the example says about its two versions is invented, and both pages say so.
    assert "invented" in GUIDE.split(command)[0]
    assert "invented" in README.split(command)[0].rsplit("\n## ", 1)[1]


def test_prepare_from_the_command_line_makes_a_test_that_read_accepts(
    tmp_path: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    folders(tmp_path)
    test = tmp_path / "test"
    names = [
        f"--{name}={tmp_path / folder}" for name, folder in (("mine", "ours"), ("other", "chat"))
    ]
    code = cli.main(
        ["prepare", f"--tasks={tmp_path / 'tasks'}", *names, "--rater=anna", f"--out={test}"]
    )
    assert code == 0
    digest = fingerprint((test / KEY).read_bytes())
    said = capsys.readouterr().out
    assert f"Key: sha256 {digest}" in said
    assert "70% of the time, a rater notices it in 25% of tests with 12 tasks" in said
    fill(test, lambda rater, task: ("ours", "", ""))
    assert cli.main(["read", str(test)]) == 0
    printed = capsys.readouterr().out
    assert f"Key: sha256 {digest}" in printed
    assert "Verdict: BETTER." in printed


def test_the_plan_is_the_guides_table_and_its_figures_are_right() -> None:
    assert cli.plan() in GUIDE
    # The smallest case, written out: nine or ten wins out of ten.
    assert cli.chance_to_notice(10, 70) == pytest.approx(10 * 0.7**9 * 0.3 + 0.7**10)
    # Two raters who judge independently both have to notice it. The guide gives this figure.
    assert f"{cli.chance_to_notice(20, 70):.0%}" == "42%"
    assert f"{cli.chance_to_notice(20, 70) ** 2:.0%}" == "17%"
    assert "only about 17% of the time" in " ".join(GUIDE.split())


def test_a_test_that_can_never_show_a_winner_says_so_before_anyone_rates_it() -> None:
    # Five wins out of five still happen by chance too often; six out of six do not.
    assert two_sided_p(6, 6) < 0.05 < two_sided_p(5, 5)
    assert cli.chance_to_notice(5, 90) == 0.0
    assert cli.outlook(5).startswith("WARNING: 5 tasks can never show a winner")
    assert "You need at least 6." in cli.outlook(5)
    assert "WARNING" not in cli.outlook(6)


def test_the_example_is_complete_and_uses_only_known_choices() -> None:
    entries = json.loads((ROOT / "blindtest/example.json").read_text(encoding="utf-8"))
    assert [entry["item"] for entry in entries] == [f"{number:02}" for number in range(1, 13)]
    for entry in entries:
        for rater in cli.RATERS:
            assert entry[rater][0] in (cli.MINE, cli.OTHER, "even")
