"""Seeded generator for the synthetic set.

Each item is a short synthetic document, one passage per line, with a few
planted problems, plus one output per arm. An output is a list of findings.
A finding quotes a passage and carries the truth a rater has to perceive:
whether the problem is real, whether it is serious, and whether its suggested
edit would do harm. Some quotes are altered so that they no longer appear in
the document, which a script can detect from the text alone.

Each arm's run spends budget on every passage it reads. A run that needs more
than the evaluation's limit is cut short and leaves no output. That limit is
the evaluation's, not the arm's: the run has no reading and is never counted
as a loss.

Each item draws from its own seeded stream: first the document, then the
first arm's output, then the second arm's. An output is drawn even when its
run is cut short, so that the limit never moves the other draws. One seed
gives one set on every platform and Python version.
"""

from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass

from demo.draws import Stream
from demo.settings import ArmProfile, Settings

SUBJECTS: tuple[tuple[str, str], ...] = (
    ("notice period", "days"),
    ("service fee", "percent"),
    ("renewal term", "months"),
    ("late charge", "percent"),
    ("review window", "days"),
    ("security deposit", "percent"),
    ("response time", "hours"),
    ("payment window", "days"),
    ("trial period", "days"),
    ("warranty period", "months"),
    ("delivery window", "days"),
    ("support cover", "hours"),
    ("refund window", "days"),
    ("price cap", "percent"),
    ("grace period", "days"),
    ("credit limit", "units"),
)


@dataclass(frozen=True)
class Finding:
    """One point an output raises: a quote, and the truth behind it."""

    quote: str
    real: bool  # the problem exists in the document
    serious: bool  # the problem matters (as claimed, when it is not real)
    harmful_edit: bool  # the suggested fix would do harm


Output = tuple[Finding, ...]


@dataclass(frozen=True)
class Item:
    """A synthetic document and one output per arm, in the order of the settings' arms.

    An output is None when the evaluation's limit cut that arm's run short.
    """

    item_id: str
    document: str
    outputs: tuple[Output | None, Output | None]

    @property
    def passages(self) -> int:
        return self.document.count("\n") + 1

    @property
    def rateable(self) -> bool:
        """Both runs finished, so there is a pair of outputs to compare."""
        return self.outputs[0] is not None and self.outputs[1] is not None


def item_ids(count: int) -> tuple[str, ...]:
    return tuple(f"item-{number:02d}" for number in range(1, count + 1))


def run_cost(arm: ArmProfile, passages: int) -> float:
    """Budget units an arm's run needs to read a document of this many passages."""
    return arm.cost_per_passage * passages


def generate(settings: Settings, key: Sequence[object] | None = None) -> tuple[Item, ...]:
    """The synthetic set for these settings.

    ``key`` names another set of the same design; the equal-arms check uses one
    per run. By default the set is keyed by the settings' seed.
    """
    parts = tuple(key) if key is not None else (settings.seed,)
    ids = item_ids(settings.n_items)
    places = Stream(*parts, "long items").choose(len(settings.long_passages), len(ids))
    long_ones = dict(zip(places, settings.long_passages, strict=True))
    return tuple(
        _item(settings, Stream(*parts, item_id), item_id, long_ones.get(index))
        for index, item_id in enumerate(ids)
    )


def _item(settings: Settings, draws: Stream, item_id: str, long: int | None) -> Item:
    if long is not None:
        count = long
    else:
        count = draws.between(settings.min_passages, settings.max_passages)
    passages: list[str] = []
    for _ in range(count):
        subject, measure = SUBJECTS[int(draws.random() * len(SUBJECTS))]
        passages.append(f"The {subject} is {draws.between(1, 90)} {measure}.")
    document = "\n".join(passages)
    planted = min(count, draws.between(settings.min_problems, settings.max_problems))
    problems = {
        index: draws.chance(settings.serious_share) for index in draws.choose(planted, count)
    }
    first, second = settings.arms
    share = settings.serious_share
    drawn = (
        _output(first, draws, passages, document, problems, share),
        _output(second, draws, passages, document, problems, share),
    )
    return Item(
        item_id=item_id,
        document=document,
        outputs=(
            _within_limit(first, count, settings.run_limit, drawn[0]),
            _within_limit(second, count, settings.run_limit, drawn[1]),
        ),
    )


def _within_limit(arm: ArmProfile, passages: int, limit: float, output: Output) -> Output | None:
    """The output, or None when the run needs more than the evaluation's limit."""
    return output if run_cost(arm, passages) <= limit else None


def _output(
    arm: ArmProfile,
    draws: Stream,
    passages: list[str],
    document: str,
    problems: dict[int, bool],
    serious_share: float,
) -> Output:
    """One arm's findings."""
    findings: list[Finding] = []
    for index, passage in enumerate(passages):
        if index in problems:
            if not draws.chance(arm.find_rate):
                continue
            real, serious = True, problems[index]
        else:
            if not draws.chance(arm.spurious_rate):
                continue
            real, serious = False, draws.chance(serious_share)
        harmful = draws.chance(arm.harmful_edit_rate)
        quote = _misquote(passage, document) if draws.chance(arm.bad_quote_rate) else passage
        findings.append(Finding(quote=quote, real=real, serious=serious, harmful_edit=harmful))
    return tuple(findings)


def _misquote(passage: str, document: str) -> str:
    """The passage with its number changed, so that the quote is not in the document."""
    head, _, tail = passage.rpartition(" is ")
    number, _, measure = tail.partition(" ")
    shift = 7
    while True:
        altered = f"{head} is {int(number) + shift} {measure}"
        if altered not in document:
            return altered
        shift += 7
