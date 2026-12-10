"""2. Hash-coin blinding: deterministic, balanced, and applied only after all ratings."""

from __future__ import annotations

import hashlib
from dataclasses import fields

import pytest

from demo.blinding import blind, coin, unblind
from demo.ledger import EVEN, Ledger, LedgerOpenError, Missing, Rating
from demo.settings import DEFAULT
from demo.synthetic import generate, item_ids


def test_the_coin_is_a_hash_of_the_salt_and_the_item_id() -> None:
    assert coin("salt", "item-07") == hashlib.sha256(b"salt\nitem-07").digest()[0] & 1


def test_the_coin_is_deterministic_and_depends_on_the_salt() -> None:
    ids = item_ids(200)
    first = [coin("salt one", item_id) for item_id in ids]
    assert first == [coin("salt one", item_id) for item_id in ids]
    assert first != [coin("salt two", item_id) for item_id in ids]


def test_the_coin_is_balanced() -> None:
    # 20,000 fair coins have a standard deviation of 0.0035 around one half.
    ids = [f"item-{number}" for number in range(20_000)]
    share = sum(coin(DEFAULT.salt, item_id) for item_id in ids) / len(ids)
    assert abs(share - 0.5) < 0.015


def test_the_demo_split_is_within_binomial_bounds() -> None:
    # For 40 fair coins, a split outside 10..30 has a chance below 0.2%.
    ones = sum(coin(DEFAULT.salt, item_id) for item_id in item_ids(DEFAULT.n_items))
    assert 10 <= ones <= 30


def test_packets_carry_no_arm_names_and_the_key_maps_back() -> None:
    items = generate(DEFAULT)
    packets, key = blind(items, DEFAULT.arm_names, DEFAULT.salt)
    for item, packet in zip(items, packets, strict=True):
        assert [field.name for field in fields(packet)] == ["item_id", "document", "a", "b"]
        assert not any(arm in repr(packet) for arm in DEFAULT.arm_names)
        by_arm = dict(zip(DEFAULT.arm_names, item.outputs, strict=True))
        assert packet.a == by_arm[key.arm_for(item.item_id, "A")]
        assert packet.b == by_arm[key.arm_for(item.item_id, "B")]
        assert key.arm_for(item.item_id, "A") != key.arm_for(item.item_id, "B")
        first_shown = DEFAULT.arm_names[coin(DEFAULT.salt, item.item_id)]
        assert key.shown_as_a[item.item_id] == first_shown


def test_the_ledger_will_not_close_while_a_rating_is_outstanding() -> None:
    ledger = Ledger(["item-01", "item-02"], ("x", "y"))
    ledger.record(Rating("item-01", "x", "A", (True, True)))
    ledger.record(Rating("item-01", "y", "B", (True, True)))
    ledger.record(Missing("item-02", "x", "timed out"))
    with pytest.raises(LedgerOpenError, match="item-02 / y"):
        ledger.close()


def test_a_slot_cannot_be_filled_twice() -> None:
    ledger = Ledger(["item-01"], ("x", "y"))
    ledger.record(Rating("item-01", "x", "A", (True, True)))
    with pytest.raises(ValueError, match="already filled"):
        ledger.record(Rating("item-01", "x", "B", (True, True)))


def test_unblinding_turns_labels_into_arms_after_the_ledger_closes() -> None:
    items = generate(DEFAULT)[:3]
    packets, key = blind(items, DEFAULT.arm_names, DEFAULT.salt)
    ledger = Ledger([packet.item_id for packet in packets], ("x", "y"))
    for packet in packets:
        ledger.record(Rating(packet.item_id, "x", "A", (True, True)))
        if packet.item_id == "item-03":
            ledger.record(Missing(packet.item_id, "y", "no answer"))
        else:
            ledger.record(Rating(packet.item_id, "y", EVEN, (True, True)))
    verdicts = unblind(ledger.close(), key)
    assert verdicts["item-01"] == (key.arm_for("item-01", "A"), EVEN)
    assert verdicts["item-03"] == (key.arm_for("item-03", "A"), None)
