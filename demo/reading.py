"""The dispute rule, the noise allowance and the reading.

Dispute rule, per item, once the key is applied:

- both families rated the item and agree, on an arm or on neither: the item is
  counted with that verdict;
- both rated it and disagree: the item is a dispute. It is listed with both
  verdicts and counted for neither arm, because one family's verdict is never
  taken as fact;
- a rating is missing: the item is listed as missing and counted for neither.

Noise allowance, fixed before any data: an exact two-sided sign test on the
counted items that have a preference. Counted "even" items are set aside, as
the sign test does with ties. An arm clears the allowance only if its count
reaches the number the test needs at the frozen level.

Reading: a difference is claimed only if it still clears the allowance when
every uncounted item takes its least favourable value for the leading arm:
on a dispute, the verdict of the family less favourable to it; on a missing
rating, the other arm, since the rating could have said anything. So a claim
never depends on which family is right about a disputed item. Anything else is
"inconclusive", and the uncounted items are named for re-checking.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, replace
from fractions import Fraction
from functools import cache
from math import comb

from demo.blinding import Verdicts
from demo.ledger import EVEN

COUNTED = "counted"
DISPUTE = "dispute"
MISSING = "missing"
INCONCLUSIVE = "inconclusive"
ONE_SIDED = "one family prefers an arm, the other neither"
OPPOSITE = "the families prefer opposite arms"


@dataclass(frozen=True)
class Outcome:
    """One item after the dispute rule."""

    item_id: str
    verdicts: Verdicts
    status: str  # counted, dispute or missing
    counted_as: str | None  # an arm name or "even" when counted
    note: str


def combine(item_id: str, verdicts: Verdicts) -> Outcome:
    """Apply the dispute rule to the two families' verdicts on one item."""
    first, second = verdicts
    if first is None and second is None:
        return Outcome(item_id, verdicts, MISSING, None, "both ratings missing")
    if first is None or second is None:
        return Outcome(item_id, verdicts, MISSING, None, "one rating missing")
    if first == second:
        return Outcome(item_id, verdicts, COUNTED, first, "")
    if EVEN in verdicts:
        return Outcome(item_id, verdicts, DISPUTE, None, ONE_SIDED)
    return Outcome(item_id, verdicts, DISPUTE, None, OPPOSITE)


def goes_against(outcome: Outcome, leader: str) -> bool:
    """Whether an uncounted item's least favourable value is a win for the other arm.

    Only a dispute between the leader and "even" cannot go against the leader:
    both families agree there that the other arm is not better.
    """
    if outcome.status == COUNTED:
        return False
    if outcome.status == MISSING:
        return True
    return set(outcome.verdicts) != {leader, EVEN}


def _tail(n: int, k: int) -> int:
    """How many of the 2**n sign patterns have at least k wins."""
    return sum(comb(n, wins) for wins in range(k, n + 1))


def two_sided_p(wins: int, n: int) -> Fraction:
    """Exact two-sided sign-test p-value for ``wins`` out of ``n`` decided items."""
    if n == 0:
        return Fraction(1)
    extreme = max(wins, n - wins)
    return min(Fraction(1), Fraction(2 * _tail(n, extreme), 2**n))


@cache
def needed(n: int, alpha: Fraction) -> int | None:
    """Fewest wins out of ``n`` that clear the allowance, or None if no count does."""
    for wins in range(n // 2 + 1, n + 1):
        if Fraction(2 * _tail(n, wins), 2**n) <= alpha:
            return wins
    return None


def allowance_table(n_max: int, alpha: Fraction) -> list[tuple[int, int | None]]:
    """The needed count for every possible number of decided items, fixed before data."""
    return [(n, needed(n, alpha)) for n in range(1, n_max + 1)]


@dataclass(frozen=True)
class Reading:
    arms: tuple[str, str]
    wins: tuple[int, int]  # counted items each arm won
    evens: int  # counted items with no preference
    disputes: int
    missing: int
    needed: int | None  # wins needed out of the decided counted items
    p_value: Fraction  # sign test on the counted items
    leader: str | None  # the arm with more counted wins, when it clears the allowance
    against: int  # uncounted items whose least favourable value goes to the other arm
    worst_needed: int | None  # wins the leader needs once those items go against it
    verdict: str  # "<arm> ahead" or "inconclusive"
    reason: str

    @property
    def decided(self) -> int:
        return self.wins[0] + self.wins[1]

    @property
    def uncounted(self) -> int:
        return self.disputes + self.missing


def read(outcomes: Sequence[Outcome], arms: tuple[str, str], alpha: Fraction) -> Reading:
    """Form the reading from the outcomes of the dispute rule."""
    wins = (
        sum(1 for outcome in outcomes if outcome.counted_as == arms[0]),
        sum(1 for outcome in outcomes if outcome.counted_as == arms[1]),
    )
    decided = wins[0] + wins[1]
    need = needed(decided, alpha)
    base = Reading(
        arms=arms,
        wins=wins,
        evens=sum(1 for outcome in outcomes if outcome.counted_as == EVEN),
        disputes=sum(1 for outcome in outcomes if outcome.status == DISPUTE),
        missing=sum(1 for outcome in outcomes if outcome.status == MISSING),
        needed=need,
        p_value=two_sided_p(max(wins), decided),
        leader=None,
        against=0,
        worst_needed=None,
        verdict=INCONCLUSIVE,
        reason="",
    )
    if need is None:
        reason = f"no count out of {decided} decided items can clear the allowance"
        return replace(base, reason=reason)
    lead = 0 if wins[0] >= wins[1] else 1
    if wins[lead] < need:
        reason = f"within the allowance: {wins[lead]} of {decided}, where {need} are needed"
        return replace(base, reason=reason)
    leader = arms[lead]
    against = sum(1 for outcome in outcomes if goes_against(outcome, leader))
    worst_needed = needed(decided + against, alpha)
    base = replace(base, leader=leader, against=against, worst_needed=worst_needed)
    if worst_needed is None or wins[lead] < worst_needed:
        reason = (
            f"{leader} leads on counted items only; the {base.uncounted} disputed or"
            " missing items could reverse it"
        )
        return replace(base, reason=reason)
    reason = "it holds whichever family is right on each disputed or missing item"
    return replace(base, verdict=f"{leader} ahead", reason=reason)
