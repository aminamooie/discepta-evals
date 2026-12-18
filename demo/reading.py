"""The decision rule the studies registered, in three steps, and its noise allowance.

1. Each family's reading. A family's verdicts are tested on their own, with an
   exact two-sided sign test on its decisive items: those where it prefers one
   output. Items it calls even are set aside, as the sign test does with ties,
   and so are items it has no rating for: a rating that never arrived counts
   for neither arm. The family reads the candidate "better" or "worse" only
   when the winning count reaches the number the test needs at the frozen
   level, the noise allowance; otherwise its reading is "inconclusive".
2. Agreement. The combined reading is "better" or "worse" only when every
   family's reading says so. When the families disagree on direction, or one
   of them stays within the allowance, the combined reading is "inconclusive".
3. The harm gate. Harm is a gate, not a weight: if every family calls the same
   candidate edit harmful, a "better" reading is held, whatever the counts.

This module describes the available sample. Only Judged.conclusion applies
the full-study completeness condition after accounting for omitted runs.
The items where the families disagree are listed by ``demo.disputes`` as a
diagnostic; they play no part here.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
from fractions import Fraction
from functools import cache
from math import comb

from demo.blinding import HarmCall, Verdicts
from demo.ledger import EVEN

BETTER = "better"
WORSE = "worse"
INCONCLUSIVE = "inconclusive"
HELD = "held"
CLEAR = "clear"
HOLDS = "holds"


def _tail(n: int, k: int) -> int:
    """How many of the 2**n sign patterns have at least k wins."""
    return sum(comb(n, wins) for wins in range(k, n + 1))


def two_sided_p(wins: int, n: int) -> Fraction:
    """Exact two-sided sign-test p-value for ``wins`` out of ``n`` decisive items."""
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
    """The needed count for every possible number of decisive items, fixed before data."""
    return [(n, needed(n, alpha)) for n in range(1, n_max + 1)]


@dataclass(frozen=True)
class FamilyReading:
    """One family's own reading of the candidate against the baseline."""

    family: str
    wins: tuple[int, int]  # decisive items won by the baseline and by the candidate
    even: int  # rated items where it prefers neither output
    missing: int  # rated items with no rating from this family
    needed: int | None  # wins needed out of the decisive items; None when no count can do
    p_value: Fraction  # sign test on the decisive items
    reading: str  # better, worse or inconclusive
    reason: str

    @property
    def decisive(self) -> int:
        return self.wins[0] + self.wins[1]


def read_family(
    family: str, verdicts: Sequence[str | None], arms: tuple[str, str], alpha: Fraction
) -> FamilyReading:
    """One family's reading from its own verdicts, one per rated item, in arm terms."""
    baseline, candidate = arms
    wins = (verdicts.count(baseline), verdicts.count(candidate))
    decisive = wins[0] + wins[1]
    need = needed(decisive, alpha)
    if need is None:
        reading = INCONCLUSIVE
        reason = f"no count out of {decisive} decisive items can clear the allowance"
    elif wins[1] >= need:
        reading = BETTER
        reason = f"{candidate} wins {wins[1]} of {decisive} decisive items; {need} needed"
    elif wins[0] >= need:
        reading = WORSE
        reason = f"{baseline} wins {wins[0]} of {decisive} decisive items; {need} needed"
    else:
        reading = INCONCLUSIVE
        reason = f"within the allowance: {max(wins)} of {decisive} decisive items; {need} needed"
    return FamilyReading(
        family=family,
        wins=wins,
        even=verdicts.count(EVEN),
        missing=verdicts.count(None),
        needed=need,
        p_value=two_sided_p(max(wins), decisive),
        reading=reading,
        reason=reason,
    )


def agree(readings: Sequence[FamilyReading]) -> tuple[str, str]:
    """The combined reading, and why: better or worse only when every family says so."""
    said = {reading.reading for reading in readings}
    if said == {BETTER}:
        return BETTER, "every family's reading says better"
    if said == {WORSE}:
        return WORSE, "every family's reading says worse"
    if {BETTER, WORSE} <= said:
        return INCONCLUSIVE, "the families disagree on direction"
    if said == {INCONCLUSIVE}:
        return INCONCLUSIVE, "no family's reading clears the allowance"
    return INCONCLUSIVE, "not every family's reading clears the allowance"


@dataclass(frozen=True)
class HarmGate:
    """The candidate's edits that every family calls harmful. Any one of them holds a
    better reading."""

    arm: str
    calls: tuple[HarmCall, ...]

    @property
    def state(self) -> str:
        return HOLDS if self.calls else CLEAR


def harm_gate(calls: Sequence[HarmCall], arm: str) -> HarmGate:
    return HarmGate(arm, tuple(call for call in calls if call.arm == arm and call.by_every_family))


@dataclass(frozen=True)
class Reading:
    """Each family's reading, the combined reading, the harm gate, and the verdict."""

    arms: tuple[str, str]
    families: tuple[FamilyReading, ...]
    combined: str  # better, worse or inconclusive
    combined_reason: str
    gate: HarmGate
    verdict: str  # better, worse, inconclusive, or held when the gate holds a better reading
    reason: str


def read(
    verdicts: Sequence[Verdicts],
    families: tuple[str, str],
    arms: tuple[str, str],
    calls: Sequence[HarmCall],
    alpha: Fraction,
) -> Reading:
    """Each family's reading, then agreement across families, then the harm gate.

    ``verdicts`` holds one pair per rated item; ``calls`` holds every edit some
    family calls harmful.
    """
    readings = tuple(
        read_family(name, [pair[index] for pair in verdicts], arms, alpha)
        for index, name in enumerate(families)
    )
    combined, combined_reason = agree(readings)
    gate = harm_gate(calls, arms[1])
    verdict, reason = combined, combined_reason
    if combined == BETTER and gate.state == HOLDS:
        edits = "edit" if len(gate.calls) == 1 else "edits"
        verdict = HELD
        reason = (
            f"better on the counts, held by the harm gate: {len(gate.calls)} {arms[1]} {edits}"
            " called harmful by both families"
        )
    elif combined == BETTER:
        reason = f"{combined_reason}, and the harm gate is clear"
    return Reading(arms, readings, combined, combined_reason, gate, verdict, reason)
