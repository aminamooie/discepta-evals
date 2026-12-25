"""Command line for the demo: ``python3 -m demo run``.

``run`` freezes the manifest and then rates it. ``freeze`` and ``rate`` do the
two halves separately, so that a manifest can be changed in between and seen
to be refused.
"""

from __future__ import annotations

import argparse
import sys
from collections.abc import Sequence
from pathlib import Path

from demo import study
from demo.freeze import MANIFEST, ManifestChangedError, build_manifest, freeze
from demo.settings import DEFAULT

DEFAULT_OUT = Path(__file__).resolve().parent / "output"
REFUSED = 3

COMMANDS = (
    ("run", "the whole test: lock the rules and documents, rate them, print the report"),
    ("freeze", "only lock the rules and documents: write manifest.json and its sha256"),
    ("rate", "only rate a locked manifest.json, and refuse it if it has changed"),
)


def display(path: Path) -> str:
    """The path relative to the working folder when it lies inside it."""
    try:
        return str(path.resolve().relative_to(Path.cwd().resolve()))
    except ValueError:
        return str(path)


def main(argv: Sequence[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python3 -m demo",
        description="A whole blind test on invented data. No model is called.",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    for name, text in COMMANDS:
        command = commands.add_parser(name, help=text, description=text)
        command.add_argument(
            "--out", type=Path, default=DEFAULT_OUT, help="output folder (default: demo/output)"
        )
        if name == "rate":
            command.add_argument(
                "--digest", help="the published sha256 to check (default: manifest.sha256)"
            )
    args = parser.parse_args(argv)
    out: Path = args.out
    digest: str | None = None
    try:
        if args.command in ("run", "freeze"):
            print(f"Trying the rule on {DEFAULT.sim_runs} tests between two equal versions first.")
            digest = freeze(build_manifest(DEFAULT), out)
            print(f"Locked {display(out / MANIFEST)}, sha256 {digest}")
            if args.command == "freeze":
                return 0
        else:
            digest = args.digest
        report = study.run(out, digest)
    except ManifestChangedError as refusal:
        print(f"Refused: {refusal}", file=sys.stderr)
        return REFUSED
    print()
    print(report, end="")
    print(f"\nTables written to {display(out)}")
    return 0
