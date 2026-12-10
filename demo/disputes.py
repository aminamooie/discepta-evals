"""Where the two rater families part ways, item by item: a diagnostic.

Once the key is applied, each item's pair of verdicts is compared. The
families agree, on an arm or on neither; or they dispute the item, one
preferring an arm and the other neither, or each preferring a different arm;
or a rating is missing. An item whose run was cut short has no verdicts at all.

The list shows where the families disagree and which items to look at again.
It does not decide the reading: that comes from each family's own reading and
their agreement, in ``demo.reading``.
"""

from __future__ import annotations

from dataclasses import dataclass

from demo.blinding import Verdicts
from demo.ledger import EVEN

AGREE = "agree"
DISPUTE = "dispute"
MISSING = "missing"
CUT_SHORT = "cut short"
ONE_SIDED = "one family prefers an arm, the other neither"
OPPOSITE = "the families prefer opposite arms"


@dataclass(frozen=True)
class Outcome:
    """One item's pair of verdicts, compared."""

    item_id: str
    verdicts: Verdicts
    status: str  # agree, dispute, missing or cut short
    note: str


def compare(item_id: str, verdicts: Verdicts) -> Outcome:
    """Compare the two families' verdicts on one rated item."""
    first, second = verdicts
    if first is None and second is None:
        return Outcome(item_id, verdicts, MISSING, "both ratings missing")
    if first is None or second is None:
        return Outcome(item_id, verdicts, MISSING, "one rating missing")
    if first == second:
        return Outcome(item_id, verdicts, AGREE, "")
    if EVEN in verdicts:
        return Outcome(item_id, verdicts, DISPUTE, ONE_SIDED)
    return Outcome(item_id, verdicts, DISPUTE, OPPOSITE)


def not_rated(item_id: str) -> Outcome:
    """An item with a run cut short: listed, with no verdicts."""
    return Outcome(item_id, (None, None), CUT_SHORT, "a run was cut short, so it was not rated")
