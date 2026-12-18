"""Cross-table checks for the reconstructed aggregate record, independent of rendering."""

from __future__ import annotations

import csv
from collections import Counter
from decimal import Decimal
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"


def rows(name: str) -> list[dict[str, str]]:
    with (DATA / f"{name}.csv").open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(line for line in handle if not line.startswith("#")))


def amount(entries: list[dict[str, str]], key: str = "recorded_liability_usd") -> Decimal:
    return sum((Decimal(r[key]) for r in entries), Decimal(0))


def test_q_attempts_reconcile_by_date_and_separate_submissions_from_meter_events() -> None:
    q = [r for r in rows("v4_paid_runs") if r["label"].startswith("Q")]
    labels = [f"Q{i:02}" for i in range(1, 34)]
    labels.insert(27, "Q27a")
    assert [r["label"] for r in q] == labels
    assert [r["label"] for r in q if int(r["model_submissions"]) == 0] == ["Q06"]
    assert sum(int(r["model_submissions"]) for r in q) == 928
    assert sum(int(r["model_events"]) for r in q) == 933
    assert {r["label"] for r in q if r["model_submissions"] != r["model_events"]} == {
        "Q11",
        "Q17",
        "Q24",
        "Q29",
    }
    assert amount(q, "open_reserve_usd") == Decimal("0.450760")
    assert amount(q, "conservative_part_usd") == Decimal("3.765205")
    assert amount(q, "exact_part_usd") == Decimal("184.318855")
    assert amount(q) == Decimal("188.084060")
    days = rows("v4_spend_by_day")
    assert [int(day["attempts"]) for day in days] == [4, 13, 14, 3, 34]
    assert amount(days[:-1]) == Decimal(days[-1]["recorded_liability_usd"]) == amount(q)
    for day in days[:-1]:
        entries = [r for r in q if r["date_utc"][:10] == day["date_utc"]]
        assert day["runs_list"].split() == [r["label"] for r in entries]
        assert int(day["attempts"]) == len(entries)
        assert Decimal(day["recorded_liability_usd"]) == amount(entries)


def test_primary_causes_partition_q_and_c0_once_with_sensitivity_row_excluded() -> None:
    groups = rows("v4_cause_classes")
    assert groups[-2]["class"] == "total"
    assert groups[-1]["class"].startswith("alternative")
    entries = {
        r["label"]: r
        for r in rows("v4_paid_runs")
        if r["label"].startswith("Q") or r["label"] == "C0"
    }
    assert Counter(k for g in groups[:-2] for k in g["runs"].split()) == Counter(entries.keys())
    for group in groups[:-2]:
        selection = [entries[k] for k in group["runs"].split()]
        assert {e["cause_class"] for e in selection} == {group["class"]}
        assert int(group["count"]) == len(selection)
        assert Decimal(group["recorded_liability_usd"]) == amount(selection)
    assert len(entries) == int(groups[-2]["count"]) == 35
    assert (
        amount(groups[:-2])
        == Decimal(groups[-2]["recorded_liability_usd"])
        == Decimal("207.474340")
    )


def test_liability_includes_latest_cumulative_checkpoint_only_and_no_open_reserve() -> None:
    ledger = rows("v4_paid_runs")
    assert len(ledger) == len({row["label"] for row in ledger}) == 43
    costs = rows("v4_cost_totals")
    assert [r["scope"][0] for r in costs] == list("QCEFR")
    for row in ledger + costs:
        assert Decimal(row["recorded_liability_usd"]) == (
            Decimal(row["exact_part_usd"]) + Decimal(row["conservative_part_usd"])
        )
    for subtotal in costs[:-1]:
        group = [r for r in ledger if r["label"].startswith(subtotal["scope"][0])]
        for key in ["recorded_liability_usd", "exact_part_usd", "conservative_part_usd"]:
            assert amount(group, key) == Decimal(subtotal[key])
    assert [row["recorded_liability_usd"] for row in costs] == [
        "188.084060",
        "49.371620",
        "49.532710",
        "29.526780",
        "316.515170",
    ]
    assert amount(ledger) == amount(costs[:-1]) == Decimal(costs[-1]["recorded_liability_usd"])
    assert amount(ledger, "conservative_part_usd") == Decimal("5.799195")
    assert ledger[-1]["model_submissions"] == "101"
