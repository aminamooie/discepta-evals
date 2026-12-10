"""Two scripted rater families, and the quote script they can be checked against.

A rater scores each output in a packet as it perceives it and prefers the
higher score, or neither when the gap is below its margin. Separately, it calls
each edit it judges harmful; harm is never part of the score, because the
reading treats it as a gate. What a rater perceives depends only on its family
and on the content of that output, through a keyed stream: the same packet
always gets the same rating, and swapping A and B swaps the preference and the
harm calls. Nothing here calls a model.
"""

from __future__ import annotations

from demo.blinding import Packet
from demo.draws import block, key_of
from demo.ledger import EVEN, A, B, Rating
from demo.settings import RaterFamily
from demo.synthetic import Finding


class RatingError(Exception):
    """A rater could not rate a packet. The reason is recorded in the ledger."""


def quote_found(quote: str, document: str) -> bool:
    """The script: the quote appears word for word in the document."""
    return quote in document


def script_says_quotes_found(document: str, findings: tuple[Finding, ...]) -> bool:
    return all(quote_found(finding.quote, document) for finding in findings)


def rate(packet: Packet, family: RaterFamily) -> Rating:
    """One family's blind rating of one packet."""
    if packet.size > family.input_limit:
        raise RatingError(
            f"packet of {packet.size} characters is over the rater's limit of {family.input_limit}"
        )
    score_a, found_a, harmful_a = _perceive(packet.document, packet.a, family)
    score_b, found_b, harmful_b = _perceive(packet.document, packet.b, family)
    gap = score_a - score_b
    if abs(gap) < family.even_margin:
        prefers = EVEN
    elif gap > 0:
        prefers = A
    else:
        prefers = B
    return Rating(
        item_id=packet.item_id,
        family=family.name,
        prefers=prefers,
        quotes_found=(found_a, found_b),
        harmful=(harmful_a, harmful_b),
    )


def _perceive(
    document: str, findings: tuple[Finding, ...], family: RaterFamily
) -> tuple[float, bool, tuple[int, ...]]:
    """The output's score as this family perceives it, its answer on the quotes, and
    the places of the edits it calls harmful.

    The four draws for a finding are keyed by the family, the document, the
    finding's place in its own output and its content, never by its label.
    """
    prefix = key_of(family.name, document)
    score = 0.0
    quotes_found = True
    harmful: list[int] = []
    for place, finding in enumerate(findings, start=1):
        draws = block(prefix + place.to_bytes(4, "big") + _fingerprint(finding))
        sees_spurious = draws[0] < family.sees_spurious
        calls_harm = draws[1] < (family.sees_harm if finding.harmful_edit else family.false_harm)
        checks_quote = draws[2] < family.checks_quote
        weighs_right = draws[3] < family.sees_weight
        if not finding.real and sees_spurious:
            score -= family.cost_spurious
        else:
            serious = finding.serious if weighs_right else not finding.serious
            score += family.gain_serious if serious else family.gain_small
        if checks_quote and not quote_found(finding.quote, document):
            score -= family.cost_bad_quote
            quotes_found = False
        if calls_harm:
            harmful.append(place)
    return score, quotes_found, tuple(harmful)


def _fingerprint(finding: Finding) -> bytes:
    flags = f"{finding.real:d}{finding.serious:d}{finding.harmful_edit:d}"
    return f"{finding.quote}\x1f{flags}".encode()
