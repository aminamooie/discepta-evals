"""Hash-coin blinding.

For each item a coin decides which arm is shown as "A": the low bit of the
first byte of sha256(salt, a newline, the item id). The salt is published in
the manifest, so anyone can recompute every coin afterwards. Raters receive
only packets: never the salt, the coins or the arm names. The key is applied
only to a closed ledger, that is, after all ratings are in.
"""

from __future__ import annotations

import hashlib
from collections.abc import Iterable, Mapping, Sequence
from dataclasses import dataclass
from functools import cached_property

from demo.ledger import EVEN, A, B, ClosedLedger, Entry, Rating
from demo.synthetic import Finding, Item

Verdicts = tuple[str | None, str | None]
"""Per family, in arm terms: an arm name, "even", or None when the rating is missing."""


def coin_digest(salt: str, item_id: str) -> str:
    return hashlib.sha256(f"{salt}\n{item_id}".encode()).hexdigest()


def coin(salt: str, item_id: str) -> int:
    """0 when the first arm is shown as A, 1 when the second arm is."""
    return int(coin_digest(salt, item_id)[:2], 16) & 1


@dataclass(frozen=True)
class Packet:
    """Everything a rater sees: the document and two outputs under neutral labels."""

    item_id: str
    document: str
    a: tuple[Finding, ...]
    b: tuple[Finding, ...]

    @cached_property
    def size(self) -> int:
        """Characters a rater has to read."""
        return len(self.document) + sum(len(finding.quote) for finding in (*self.a, *self.b))


@dataclass(frozen=True)
class Key:
    """Which arm was shown as A on each item."""

    arms: tuple[str, str]
    shown_as_a: Mapping[str, str]

    def arm_for(self, item_id: str, label: str) -> str:
        first = self.shown_as_a[item_id]
        if label == A:
            return first
        return self.arms[1] if first == self.arms[0] else self.arms[0]


@dataclass(frozen=True)
class HarmCall:
    """An edit that at least one family calls harmful, in arm terms."""

    item_id: str
    arm: str
    place: int  # the edit's place in that arm's output, counted from 1
    quote: str
    called_by: tuple[bool, bool]  # per family, in the ledger's order

    @property
    def by_every_family(self) -> bool:
        return all(self.called_by)


def blind(
    items: Iterable[Item], arms: tuple[str, str], salt: str
) -> tuple[tuple[Packet, ...], Key]:
    """One packet per item. Every item must have both outputs: a run cut short is not rated."""
    packets: list[Packet] = []
    shown_as_a: dict[str, str] = {}
    for item in items:
        first, second = item.outputs
        if first is None or second is None:
            raise ValueError(f"{item.item_id}: a run was cut short, so there is no pair to rate")
        if coin(salt, item.item_id) == 0:
            shown_as_a[item.item_id] = arms[0]
            a, b = first, second
        else:
            shown_as_a[item.item_id] = arms[1]
            a, b = second, first
        packets.append(Packet(item_id=item.item_id, document=item.document, a=a, b=b))
    return tuple(packets), Key(arms=arms, shown_as_a=shown_as_a)


def unblind(ledger: ClosedLedger, key: Key) -> dict[str, Verdicts]:
    """Each family's verdict on each item, in arm names.

    Takes only a closed ledger: the key is applied once every rating slot holds a
    rating or a recorded failure, never earlier.
    """
    if set(ledger.item_ids) != set(key.shown_as_a):
        raise ValueError("the key and the ledger cover different items")
    first, second = ledger.families
    return {
        item_id: (
            _in_arm_terms(ledger.entry(item_id, first), key),
            _in_arm_terms(ledger.entry(item_id, second), key),
        )
        for item_id in ledger.item_ids
    }


def unblind_harm(ledger: ClosedLedger, key: Key, packets: Sequence[Packet]) -> tuple[HarmCall, ...]:
    """Every edit some family calls harmful, in arm terms, by item, arm and place.

    Like ``unblind``, it takes only a closed ledger.
    """
    if {packet.item_id for packet in packets} != set(key.shown_as_a):
        raise ValueError("the key and the packets cover different items")
    first, second = ledger.families
    calls: list[HarmCall] = []
    for packet in packets:
        found: list[HarmCall] = []
        for index, (label, findings) in enumerate(((A, packet.a), (B, packet.b))):
            by_first = _called(ledger.entry(packet.item_id, first), index)
            by_second = _called(ledger.entry(packet.item_id, second), index)
            arm = key.arm_for(packet.item_id, label)
            found += [
                HarmCall(
                    item_id=packet.item_id,
                    arm=arm,
                    place=place,
                    quote=findings[place - 1].quote,
                    called_by=(place in by_first, place in by_second),
                )
                for place in sorted(by_first | by_second)
            ]
        calls += sorted(found, key=lambda call: (key.arms.index(call.arm), call.place))
    return tuple(calls)


def _called(entry: Entry, index: int) -> frozenset[int]:
    return frozenset(entry.harmful[index]) if isinstance(entry, Rating) else frozenset()


def _in_arm_terms(entry: Entry, key: Key) -> str | None:
    if not isinstance(entry, Rating):
        return None
    if entry.prefers == EVEN:
        return EVEN
    return key.arm_for(entry.item_id, entry.prefers)
