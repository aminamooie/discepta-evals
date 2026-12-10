"""3. Two scripted rater families: deterministic, blind to position, able to disagree."""

from __future__ import annotations

from dataclasses import replace

import pytest

from demo.blinding import Packet, blind
from demo.raters import RatingError, quote_found, rate
from demo.settings import DEFAULT, RaterFamily
from demo.synthetic import Finding, generate

PASSAGES = [
    "The notice period is 30 days.",
    "The service fee is 4 percent.",
    "The renewal term is 12 months.",
]
DOCUMENT = "\n".join(PASSAGES)
SWAPPED = {"A": "B", "B": "A", "even": "even"}


def perfect(family: RaterFamily) -> RaterFamily:
    """The same family with no blind spots, so that only its weights differ."""
    return replace(family, sees_spurious=1.0, sees_harm=1.0, checks_quote=1.0, sees_weight=1.0)


def test_the_families_can_disagree_on_the_same_pair() -> None:
    # A raises three serious, real problems, but every suggested edit would do harm;
    # B raises one of them, safely.
    a = tuple(Finding(passage, True, True, True) for passage in PASSAGES)
    b = (Finding(PASSAGES[0], True, True, False),)
    packet = Packet("item-01", DOCUMENT, a, b)
    strict_on_harm, strict_on_completeness = (perfect(family) for family in DEFAULT.families)
    assert rate(packet, strict_on_harm).prefers == "B"
    assert rate(packet, strict_on_completeness).prefers == "A"


def test_a_rating_depends_only_on_what_the_rater_is_shown() -> None:
    packets, _ = blind(generate(DEFAULT), DEFAULT.arm_names, DEFAULT.salt)
    for packet in packets[:10]:
        for family in DEFAULT.families:
            if packet.size <= family.input_limit:
                assert rate(packet, family) == rate(packet, family)


def test_swapping_a_and_b_swaps_the_preference() -> None:
    packets, _ = blind(generate(DEFAULT), DEFAULT.arm_names, DEFAULT.salt)
    for packet in packets:
        swapped = Packet(packet.item_id, packet.document, packet.b, packet.a)
        for family in DEFAULT.families:
            if packet.size > family.input_limit:
                continue
            first, second = rate(packet, family), rate(swapped, family)
            assert second.prefers == SWAPPED[first.prefers]
            assert second.quotes_found == first.quotes_found[::-1]


def test_a_packet_over_the_rater_limit_fails_with_its_reason() -> None:
    packet = Packet("item-01", DOCUMENT, (), ())
    family = replace(DEFAULT.families[1], input_limit=10)
    with pytest.raises(RatingError, match="over the rater's limit of 10"):
        rate(packet, family)


def test_the_quote_script_wants_the_exact_words() -> None:
    assert quote_found("The service fee is 4 percent.", DOCUMENT)
    assert not quote_found("The service fee is 11 percent.", DOCUMENT)
    assert not quote_found("the service fee is 4 percent.", DOCUMENT)
