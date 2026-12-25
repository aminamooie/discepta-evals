"""Assert study populations and decisions directly, including adverse comparisons."""

from __future__ import annotations

import csv
from pathlib import Path
from xml.etree import ElementTree

from tools.regenerate import ReturnChart

ROOT = Path(__file__).resolve().parents[1]


def data(name: str) -> list[dict[str, str]]:
    with (ROOT / "data" / f"{name}.csv").open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(line for line in f if not line.startswith("#")))


def test_hardening_has_separate_single_and_iterated_controls() -> None:
    rows = data("hardening_v2_v21")
    for prefix, want in [
        ("repair progress (all ten", ["0.212", "0.347", "0.392"]),
        ("repair progress (held-out", ["0.153", "0.105", "0.152"]),
        ("re-test errors (all ten", ["19.5", "42", "46"]),
    ]:
        selected = [r for r in rows if r["measure"].startswith(prefix)]
        assert [r["arm_or_pass"] for r in selected] == [
            "D2 (the hardening loop)",
            "C (the single chat)",
            "C-iter (the iterated chat)",
        ]
        assert [r["value"] for r in selected] == want


def test_same_generated_reviews_have_two_rating_pools_and_later_round_has_five() -> None:
    rows = data("quality_comparison_v2")
    ranked = [r for r in rows if r["measure"].startswith("ranked first")]
    assert [(r["round"], r["B_baseline"], r["E_ensemble"]) for r in ranked] == [
        ("2 (rater pool 1)", "0", "6"),
        ("2 (rater pool 2)", "0", "6"),
        ("3 (5 documents)", "0", "3"),
        ("4", "0", "4"),
    ]
    assert [
        (r["B_baseline"], r["E_ensemble"])
        for r in rows
        if r["round"].startswith("2 ") and r["measure"] == "false accusations"
    ] == [("3", "0"), ("6", "1")]


def test_each_return_round_has_its_own_controls_and_catches_do_not_imply_adoption() -> None:
    rows = data("retest_wording")
    for group, version, expected in [("1", "v11", "reject"), ("2", "v12", "adopt")]:
        both = [r for r in rows if r["comparison"] == group]
        assert [r["wording"] for r in both] == ["v10", "v10", version, version]
        control, candidate = both[:2], both[2:]
        best = max(int(r["caught_of_9"]) for r in control)
        cap = min(int(r["false_alarms_of_6"]) for r in control)
        passed = all(
            int(r["caught_of_9"]) > best and int(r["false_alarms_of_6"]) <= cap for r in candidate
        )
        assert ("adopt" if passed else "reject") == expected
        assert {r["decision"] for r in candidate} == {expected}
    assert rows[6]["caught_of_9"] == "8"
    assert rows[6]["fixed_of_9"] == "9"
    graphic = ElementTree.fromstring(ReturnChart("data/retest_wording.csv").render(ROOT))
    text = " ".join(graphic.itertext())
    for phrase in ("8  and  9", "Rejected", "Adopted", "2  and  2"):
        assert phrase in text


def test_same_work_different_key_and_different_harm_ratings() -> None:
    rows = data("measurement_11")
    assert [(r["sites_fixed"], r["repair_sites"], r["harmful_changes"]) for r in rows] == [
        ("10", "23", "1"),
        ("13", "23", "18"),
        ("10", "22", "2"),
        ("13", "22", "23"),
    ]
    assert [r["rating_basis"] for r in rows[2:]] == ["existing A4-form ratings", "fresh ratings"]


def test_grounding_samples_are_not_pooled() -> None:
    rows = data("grounding")
    assert [(r["count"], r["denominator"]) for r in rows] == [
        ("11", "12"),
        ("0", "12"),
        ("1", "12"),
        ("12", "14"),
        ("12", "14"),
        ("13", "14"),
    ]


def test_push_back_readings_include_all_ties_and_preference_direction() -> None:
    comparisons = [r for r in data("f7_pushback") if r["measure"].startswith("floor")]
    assert [(r["skill"], r["chat"], r["ties"]) for r in comparisons] == [
        ("4", "8", "16"),
        ("6", "10", "12"),
        ("11", "3", "14"),
        ("6", "2", "20"),
    ]
    for row in comparisons:
        assert sum(int(row[k]) for k in ("skill", "chat", "ties")) == 28
        assert int(row["chat"]) - int(row["skill"]) == int(row["shortfall_chat_minus_skill"])


def test_frozen_and_amended_comparisons_keep_their_own_counts() -> None:
    pairs = [r for r in data("e1_like_for_like") if r["deciding"] == "yes"]
    assert [(r["reading"], r["ahead_first_named"], r["ahead_second_named"]) for r in pairs] == [
        ("frozen", "0", "0"),
        ("frozen", "1", "8"),
        ("amended", "4", "0"),
        ("amended", "1", "8"),
    ]


def test_hardening_counts_reconcile_across_familiar_and_held_out_documents() -> None:
    from decimal import Decimal

    rows = data("hardening_v2_v21")

    def values(prefix: str, group: str) -> list[Decimal]:
        subset = [
            r
            for r in rows
            if r["study"] == "V2" and r["measure"].startswith(prefix) and group in r["measure"]
        ]
        assert [r["arm_or_pass"].split(" ")[0] for r in subset] == ["D2", "C", "C-iter"]
        return [Decimal(r["value"]) for r in subset]

    for measure, expected in [
        ("modelled interactions", ["120", "30", "62"]),
        ("new material problems", ["0", "12", "13"]),
        ("re-test errors", ["19.5", "42", "46"]),
        ("harmful changes", ["1.5", "12.5", "17.5"]),
    ]:
        # Progress is a pooled ratio. Only totals may be added this way.
        a = values(measure, "familiar six")
        b = values(measure, "held-out four")
        full = values(measure, "whole revisions" if measure == "harmful changes" else "all ten")
        assert [x + y for x, y in zip(a, b, strict=True)] == full == [Decimal(x) for x in expected]
    preferred = [r for r in rows if r["measure"].startswith("documents ")]
    assert [r["value"] for r in preferred] == ["8 of 10", "5 of 6", "3 of 4"]
    assert all("C-iter" in r["measure"] for r in preferred)
