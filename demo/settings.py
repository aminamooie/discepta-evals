"""Protocol settings for the demo.

Everything that defines the rule lives here: the synthetic arms, the two rater
families, the blinding salt, the test level and the equal-arms check. All of it
is written into the manifest and frozen before any rating.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class ArmProfile:
    """How one synthetic arm behaves. Used only to generate the synthetic set."""

    name: str
    find_rate: float  # chance of raising each real problem in a document
    spurious_rate: float  # chance of flagging each sound passage as a problem
    harmful_edit_rate: float  # chance that a finding's suggested edit would do harm
    bad_quote_rate: float  # chance that a finding quotes words the document lacks


@dataclass(frozen=True)
class RaterFamily:
    """A scripted rater standing in for one model family.

    The rater perceives each property of a finding correctly only with the
    chances below, then weighs what it perceives with its own gains and costs.
    Two families with different weights and blind spots can disagree about the
    same pair of outputs.
    """

    name: str
    gain_serious: float  # credit for a finding it takes as real and serious
    gain_small: float  # credit for a finding it takes as real and small
    cost_spurious: float  # penalty for a finding it sees is not a real problem
    cost_harm: float  # penalty for a suggested edit it sees would do harm
    cost_bad_quote: float  # penalty for a quote it finds missing from the document
    sees_spurious: float  # chance of noticing that a finding is not a real problem
    sees_harm: float  # chance of noticing a harmful edit
    checks_quote: float  # chance of checking a quote against the document
    sees_weight: float  # chance of judging serious versus small correctly
    even_margin: float  # score gap below which it states no preference
    input_limit: int  # longest packet, in characters, it accepts


@dataclass(frozen=True)
class Settings:
    """The whole protocol, as frozen into the manifest."""

    seed: int  # seed of the synthetic set
    n_items: int
    min_passages: int
    max_passages: int
    min_problems: int
    max_problems: int
    serious_share: float  # share of planted problems that are serious
    long_items: int  # over-long items, so that the failed-rating path is exercised
    long_passages: int
    arms: tuple[ArmProfile, ArmProfile]
    families: tuple[RaterFamily, RaterFamily]
    salt: str  # published blinding salt
    alpha: str  # two-sided level of the sign test, as a decimal string
    sim_runs: int  # equal-arms runs used to count false alarms
    sim_seed: int

    @property
    def arm_names(self) -> tuple[str, str]:
        return (self.arms[0].name, self.arms[1].name)

    @property
    def family_names(self) -> tuple[str, str]:
        return (self.families[0].name, self.families[1].name)


DEFAULT = Settings(
    seed=1729,
    n_items=40,
    min_passages=8,
    max_passages=14,
    min_problems=3,
    max_problems=7,
    serious_share=0.5,
    long_items=1,
    long_passages=100,
    arms=(
        ArmProfile(
            name="arm-1",
            find_rate=0.55,
            spurious_rate=0.06,
            harmful_edit_rate=0.06,
            bad_quote_rate=0.06,
        ),
        ArmProfile(
            name="arm-2",
            find_rate=0.8,
            spurious_rate=0.05,
            harmful_edit_rate=0.10,
            bad_quote_rate=0.03,
        ),
    ),
    families=(
        RaterFamily(
            name="strict-on-harm",
            gain_serious=1.0,
            gain_small=0.5,
            cost_spurious=0.75,
            cost_harm=1.0,
            cost_bad_quote=0.75,
            sees_spurious=0.9,
            sees_harm=0.95,
            checks_quote=0.95,
            sees_weight=0.95,
            even_margin=0.5,
            input_limit=8000,
        ),
        RaterFamily(
            name="strict-on-completeness",
            gain_serious=1.25,
            gain_small=0.75,
            cost_spurious=0.5,
            cost_harm=0.5,
            cost_bad_quote=0.5,
            sees_spurious=0.8,
            sees_harm=0.8,
            checks_quote=0.8,
            sees_weight=0.95,
            even_margin=0.5,
            input_limit=3000,
        ),
    ),
    salt="discepta-evals demo salt 1",
    alpha="0.05",
    sim_runs=1000,
    sim_seed=1,
)
