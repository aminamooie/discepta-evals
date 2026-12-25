"""Draw repairs against harm for the five setups of study 17, beside the goal set in advance.

The counts come from the same rows as examples/repairs.html. The figure's title says that no
setup reached the goal, so a row that does reach it is refused.
"""

from __future__ import annotations

import sys
from dataclasses import dataclass
from html import escape
from pathlib import Path

if __package__:
    from .repair_view import Arm, load
else:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
    from tools.repair_view import Arm, load

GOAL_REPAIRS, GOAL_TENTHS = 18, 30  # at least 18 of 22 repaired, at most 3.0% harmful
PLANTED = 22
# Each setup's name in the wide figure, its short name for a phone, and whether it is Discepta.
NAMES = {
    "GPT agent": ("GPT agent", "GPT agent", False),
    "Opus agent, maximum effort": (
        "Claude Opus agent, maximum effort",
        "Claude, max effort",
        False,
    ),
    "Discepta, before its safety check": (
        "Discepta, before its safety check",
        "Discepta, before check",
        True,
    ),
    "Opus agent, high effort": ("Claude Opus agent, high effort", "Claude, high effort", False),
    "Discepta, final draft": ("Discepta, final draft", "Discepta, final", True),
}
TITLE = "Repairing more and harming less are separate goals"
FONT = "system-ui,-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
# Light and dark: the page, the frame, two inks, the grid, Discepta, the agents and the goal. The
# two series colours were checked for colour-vision separation; every dot also has its name.
COLOURS = {
    False: ("#ffffff", "#d1d9e0", "#1f2328", "#59636e", "#e4e8ec", "#257de0", "#f47230", "#0a7d1c"),
    True: ("#0d1117", "#3d444d", "#e6edf3", "#9198a1", "#272d35", "#338ced", "#e76624", "#3fb950"),
}
LOW, HIGH = 13, PLANTED  # the range of the repairs axis
TOP = 14  # per cent at the top of the harm axis


@dataclass(frozen=True)
class Layout:
    """Where the plot sits, in pixels."""

    width: int
    height: int
    left: int
    right: int
    top: int
    bottom: int

    def x(self, repairs: float) -> float:
        return self.left + (repairs - LOW) * (self.right - self.left) / (HIGH - LOW)

    def y(self, per_cent: float) -> float:
        return self.bottom - per_cent * (self.bottom - self.top) / TOP


WIDE = Layout(960, 612, 74, 926, 130, 524)
SMALL = Layout(400, 684, 46, 384, 166, 466)


def harm(arm: Arm) -> float:
    return arm.harmful * 100 / arm.applied


def _per_cent(arm: Arm) -> str:
    return f"{harm(arm):.1f}".removesuffix(".0") + "%"


def _line(x: float, y: float, text: str, size: float, fill: str, extra: str = "") -> str:
    return f'<text x="{x:g}" y="{y:g}" font-size="{size:g}" fill="{fill}"{extra}>{text}</text>'


@dataclass(frozen=True)
class GoalChart:
    """One dot per setup, with the area that the goal allows. Light or dark, wide or for a phone."""

    source: str
    dark: bool = False
    small: bool = False

    @property
    def target(self) -> str:
        name = f"tables/{Path(self.source).stem}"
        return name + ("-small" if self.small else "") + ("-dark" if self.dark else "") + ".svg"

    def arms(self, root: Path) -> list[Arm]:
        arms = load(root / self.source)
        for arm in arms:
            if arm.result(GOAL_REPAIRS, GOAL_TENTHS) == "Meets both":
                raise ValueError(f"{arm.label} reaches the goal, so the figure's words are wrong")
            if not LOW < arm.fixed <= HIGH or harm(arm) > TOP:
                raise ValueError(f"{arm.label} lies outside the axes")
        order = list(NAMES)
        return sorted(arms, key=lambda arm: order.index(arm.label))

    def words(self, root: Path) -> str:
        """The figure in words, for a reader who cannot see it; the README's alt text."""
        parts = [
            f"{NAMES[arm.label][0]}: {arm.fixed} of {PLANTED} planted problems repaired, "
            f"{arm.harmful} of {arm.applied} edits harmful ({_per_cent(arm)})."
            for arm in self.arms(root)
        ]
        return (
            f"{TITLE}. Five AI setups worked from the same list of problems in the same three "
            f"documents. The goal was at least {GOAL_REPAIRS} repairs with at most "
            f"{GOAL_TENTHS / 10:g}% harmful edits, and no setup reached it. {' '.join(parts)}"
        )

    def render(self, root: Path) -> str:
        arms = self.arms(root)
        surface, frame, ink, muted, grid, ours, others, goal = COLOURS[self.dark]
        at = SMALL if self.small else WIDE
        size = 13 if self.small else 14
        bold = ' font-weight="650"'
        middle, end = ' text-anchor="middle"', ' text-anchor="end"'
        body: list[str] = []

        # The title, what is compared, and the two kinds of dot.
        if self.small:
            body += [
                _line(20, 34, "Repairing more and harming less", 18, ink, bold),
                _line(20, 57, "are separate goals", 18, ink, bold),
                _line(20, 84, "Five AI setups, one list of problems.", size, muted),
                _line(20, 102, "None of them reached the goal.", size, muted),
            ]
            legend_y, legend_x = 128, (26, 118)
        else:
            body += [
                _line(24, 38, TITLE, 21, ink, bold),
                _line(
                    24,
                    64,
                    "Five AI setups worked from the same list of problems in the same three "
                    "documents. None of them reached the goal.",
                    size,
                    muted,
                ),
            ]
            legend_y, legend_x = 92, (31, 128)
        for x, colour, name in zip(
            legend_x, (ours, others), ("Discepta", "General-purpose agent"), strict=True
        ):
            body.append(f'<circle cx="{x}" cy="{legend_y - 4.5:g}" r="6" fill="{colour}"/>')
            body.append(_line(x + 13, legend_y, name, size, ink))

        # The axes, with a light grid, and the area of the goal.
        for per_cent in range(0, TOP + 1, 5):
            y = at.y(per_cent)
            colour = muted if per_cent == 0 else grid
            body.append(f'<path d="M{at.left} {y:g}H{at.right}" stroke="{colour}"/>')
            body.append(_line(at.left - 8, y + 4.5, f"{per_cent}%", 13, muted, end))
        for repairs in range(LOW, HIGH + 1):
            body.append(_line(at.x(repairs), at.bottom + 20, str(repairs), 13, muted, middle))
        x, y = at.x(GOAL_REPAIRS), at.y(GOAL_TENTHS / 10)
        body.append(
            f'<rect x="{x:g}" y="{y:g}" width="{at.right - x:g}" height="{at.bottom - y:g}" '
            f'fill="{goal}" fill-opacity="0.13" stroke="{goal}" stroke-dasharray="5 4"/>'
        )
        if self.small:
            lines = ["The goal", f"{GOAL_REPAIRS} or more repaired,", "3% or less harmful"]
        else:
            lines = [
                "The goal, still empty",
                f"at least {GOAL_REPAIRS} problems repaired,",
                f"at most {GOAL_TENTHS / 10:g}% of the edits harmful",
            ]
        step = 17 if self.small else 20
        first = (y + at.bottom) / 2 - step + 4.5
        for number, text in enumerate(lines):
            extra = middle + (bold if number == 0 else "")
            body.append(_line((x + at.right) / 2, first + step * number, text, size, ink, extra))
        body.append(_line(at.left, at.top - 12, "Harmful edits, share of all edits", 13, muted))
        body.append(
            _line(at.right, at.bottom + 42, f"Problems repaired, of {PLANTED}", 13, muted, end)
        )

        # One dot per setup, with its name and counts to the left.
        for arm in arms:
            name, short, discepta = NAMES[arm.label]
            x, y = at.x(arm.fixed), at.y(harm(arm))
            body.append(
                f'<circle cx="{x:g}" cy="{y:g}" r="{7 if self.small else 8}" '
                f'fill="{ours if discepta else others}" stroke="{surface}" stroke-width="2"/>'
            )
            left = x - (12 if self.small else 16)
            if self.small:
                rise = 5 if arm.harmful == 0 else -4.5
                body.append(_line(left, y - rise, short, size, ink, end + bold))
                continue
            top = y - 22 if arm.harmful == 0 else y - 4
            counts = f"{arm.fixed} repaired, {arm.harmful} of {arm.applied} edits harmful"
            body.append(_line(left, top, name, size, ink, end + bold))
            body.append(_line(left, top + 17, counts, size, muted, end))

        # The exact counts on a phone, and what stands behind them.
        if self.small:
            y = at.bottom + 72
            body.append(_line(20, y, "Setup", 13, muted))
            body.append(_line(258, y, "Repaired", 13, muted, end))
            body.append(_line(380, y, "Harmful edits", 13, muted, end))
            for arm in arms:
                y += 21
                body.append(_line(20, y, NAMES[arm.label][1], 13, ink))
                body.append(_line(258, y, f"{arm.fixed} of {PLANTED}", 13, ink, end))
                body.append(_line(380, y, f"{arm.harmful} of {arm.applied}", 13, ink, end))
            body.append(_line(20, y + 29, "One run each, judged by two Claude raters.", 13, muted))
        else:
            body.append(
                _line(
                    24,
                    at.height - 18,
                    "One run each, on development documents. An edit is harmful if both Claude "
                    f"raters say so. Source: {self.source}",
                    13,
                    muted,
                )
            )
        return "\n".join(
            [
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{at.width}" '
                f'height="{at.height}" viewBox="0 0 {at.width} {at.height}" role="img" '
                'aria-labelledby="title desc">',
                f'<title id="title">{escape(TITLE)}</title>',
                f'<desc id="desc">{escape(self.words(root))}</desc>',
                f'<rect x="0.5" y="0.5" width="{at.width - 1}" height="{at.height - 1}" rx="8" '
                f'fill="{surface}" stroke="{frame}"/>',
                f'<g font-family="{FONT}">',
                *body,
                "</g></svg>",
                "",
            ]
        )
