"""The freeze.

Before any rating, the protocol settings, the synthetic set, the allowance and
the equal-arms check are written to one manifest, and the manifest's sha256 is
recorded. Rating starts only from a manifest whose bytes still hash to the
frozen digest; any change, even one byte, is refused. The run then uses only
what the manifest says.
"""

from __future__ import annotations

import hashlib
import json
from dataclasses import asdict, dataclass
from fractions import Fraction
from pathlib import Path
from typing import cast

from demo.reading import allowance_table
from demo.settings import ArmProfile, RaterFamily, Settings
from demo.simulate import FalseAlarms, equal_arms
from demo.synthetic import Finding, Item, Output, generate

MANIFEST = "manifest.json"
DIGEST = "manifest.sha256"
NOTE = "Synthetic demonstration data, frozen before any rating. Not a historical result."


class ManifestChangedError(Exception):
    """The manifest no longer hashes to its frozen digest."""


class ManifestError(Exception):
    """The manifest cannot be read as a demo manifest."""


@dataclass(frozen=True)
class Frozen:
    """What a run may use: everything in the manifest, and the digest it was checked against."""

    digest: str
    settings: Settings
    allowance: tuple[tuple[int, int | None], ...]
    check: FalseAlarms
    items: tuple[Item, ...]


def build_manifest(settings: Settings, check: FalseAlarms | None = None) -> dict[str, object]:
    """The manifest for these settings. Runs the equal-arms check unless one is given."""
    alarms = equal_arms(settings) if check is None else check
    first, second = settings.arm_names
    alpha = Fraction(settings.alpha)
    return {
        "note": NOTE,
        "settings": asdict(settings),
        "allowance": {
            "test": "exact two-sided sign test on each family's decisive items",
            "alpha": settings.alpha,
            "needed": [[n, need] for n, need in allowance_table(settings.n_items, alpha)],
        },
        "equal_arms_check": {
            "runs": alarms.runs,
            "rule": alarms.rule,
            "alone": list(alarms.alone),
        },
        "items": [
            {
                "id": item.item_id,
                "document": item.document,
                "outputs": {
                    first: _output_record(item.outputs[0]),
                    second: _output_record(item.outputs[1]),
                },
            }
            for item in generate(settings)
        ],
    }


def _output_record(output: Output | None) -> list[dict[str, object]] | None:
    """An output's findings; null for a run the evaluation's limit cut short."""
    return None if output is None else [asdict(finding) for finding in output]


def manifest_bytes(manifest: dict[str, object]) -> bytes:
    return (json.dumps(manifest, indent=1, sort_keys=True, ensure_ascii=True) + "\n").encode()


def freeze(manifest: dict[str, object], out_dir: Path) -> str:
    """Write the manifest and its digest; return the digest."""
    data = manifest_bytes(manifest)
    digest = hashlib.sha256(data).hexdigest()
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / MANIFEST).write_bytes(data)
    (out_dir / DIGEST).write_bytes(f"{digest}  {MANIFEST}\n".encode())
    return digest


def recorded_digest(out_dir: Path) -> str:
    words = (out_dir / DIGEST).read_text(encoding="utf-8").split()
    if not words:
        raise ManifestError(f"{DIGEST} is empty")
    return words[0].lower()


def load_frozen(out_dir: Path, expected: str | None = None) -> Frozen:
    """The frozen manifest, refused unless its bytes hash to the frozen digest.

    ``expected`` is the published digest; by default the one in manifest.sha256.
    """
    frozen_digest = (expected or recorded_digest(out_dir)).lower()
    data = (out_dir / MANIFEST).read_bytes()
    actual = hashlib.sha256(data).hexdigest()
    if actual != frozen_digest:
        raise ManifestChangedError(
            f"{MANIFEST} has changed since it was locked, so nothing is rated. Its sha256 is "
            f"{actual[:16]}..., and {frozen_digest[:16]}... was recorded."
        )
    return _parse(json.loads(data), actual)


def _parse(raw: object, digest: str) -> Frozen:
    top = _obj(raw, "manifest")
    settings = _settings(_obj(top.get("settings"), "settings"))
    allowance = _obj(top.get("allowance"), "allowance")
    table = tuple(_pair(row) for row in _list(allowance.get("needed"), "allowance.needed"))
    check = _obj(top.get("equal_arms_check"), "equal_arms_check")
    alone = [_as_int(count, "alone") for count in _list(check.get("alone"), "alone")]
    if len(alone) != 2:
        raise ManifestError("equal_arms_check.alone: two counts are expected")
    alarms = FalseAlarms(
        runs=_int(check, "runs"), rule=_int(check, "rule"), alone=(alone[0], alone[1])
    )
    items = tuple(
        _item(_obj(entry, "item"), settings.arm_names) for entry in _list(top.get("items"), "items")
    )
    return Frozen(digest, settings, table, alarms, items)


def _settings(raw: dict[str, object]) -> Settings:
    arms = [_arm(_obj(entry, "arm")) for entry in _list(raw.get("arms"), "settings.arms")]
    families = [_family(_obj(entry, "family")) for entry in _list(raw.get("families"), "families")]
    if len(arms) != 2 or len(families) != 2:
        raise ManifestError("settings: two arms and two rater families are expected")
    return Settings(
        seed=_int(raw, "seed"),
        n_items=_int(raw, "n_items"),
        min_passages=_int(raw, "min_passages"),
        max_passages=_int(raw, "max_passages"),
        min_problems=_int(raw, "min_problems"),
        max_problems=_int(raw, "max_problems"),
        serious_share=_float(raw, "serious_share"),
        long_passages=tuple(
            _as_int(count, "long_passages") for count in _list(raw.get("long_passages"), "long")
        ),
        run_limit=_float(raw, "run_limit"),
        arms=(arms[0], arms[1]),
        families=(families[0], families[1]),
        salt=_str(raw, "salt"),
        alpha=_str(raw, "alpha"),
        sim_runs=_int(raw, "sim_runs"),
        sim_seed=_int(raw, "sim_seed"),
    )


def _arm(raw: dict[str, object]) -> ArmProfile:
    return ArmProfile(
        name=_str(raw, "name"),
        find_rate=_float(raw, "find_rate"),
        spurious_rate=_float(raw, "spurious_rate"),
        harmful_edit_rate=_float(raw, "harmful_edit_rate"),
        bad_quote_rate=_float(raw, "bad_quote_rate"),
        cost_per_passage=_float(raw, "cost_per_passage"),
    )


def _family(raw: dict[str, object]) -> RaterFamily:
    return RaterFamily(
        name=_str(raw, "name"),
        gain_serious=_float(raw, "gain_serious"),
        gain_small=_float(raw, "gain_small"),
        cost_spurious=_float(raw, "cost_spurious"),
        cost_bad_quote=_float(raw, "cost_bad_quote"),
        sees_spurious=_float(raw, "sees_spurious"),
        sees_harm=_float(raw, "sees_harm"),
        false_harm=_float(raw, "false_harm"),
        checks_quote=_float(raw, "checks_quote"),
        sees_weight=_float(raw, "sees_weight"),
        even_margin=_float(raw, "even_margin"),
        input_limit=_int(raw, "input_limit"),
    )


def _item(raw: dict[str, object], arms: tuple[str, str]) -> Item:
    outputs = _obj(raw.get("outputs"), "item outputs")
    first, second = (_output(outputs, arm) for arm in arms)
    return Item(item_id=_str(raw, "id"), document=_str(raw, "document"), outputs=(first, second))


def _output(outputs: dict[str, object], arm: str) -> Output | None:
    if arm not in outputs:
        raise ManifestError(f"item outputs: no entry for {arm}")
    value = outputs[arm]
    if value is None:
        return None
    return tuple(_finding(_obj(entry, "finding")) for entry in _list(value, arm))


def _pair(row: object) -> tuple[int, int | None]:
    values = _list(row, "allowance row")
    if len(values) != 2:
        raise ManifestError("allowance row: two values are expected")
    n, need = values
    return _as_int(n, "allowance row"), None if need is None else _as_int(need, "allowance row")


def _finding(raw: dict[str, object]) -> Finding:
    return Finding(
        quote=_str(raw, "quote"),
        real=_bool(raw, "real"),
        serious=_bool(raw, "serious"),
        harmful_edit=_bool(raw, "harmful_edit"),
    )


def _obj(value: object, where: str) -> dict[str, object]:
    if not isinstance(value, dict):
        raise ManifestError(f"{where}: an object is expected")
    return cast("dict[str, object]", value)


def _list(value: object, where: str) -> list[object]:
    if not isinstance(value, list):
        raise ManifestError(f"{where}: a list is expected")
    return cast("list[object]", value)


def _as_int(value: object, where: str) -> int:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ManifestError(f"{where}: a whole number is expected")
    return value


def _int(raw: dict[str, object], key: str) -> int:
    return _as_int(raw.get(key), key)


def _float(raw: dict[str, object], key: str) -> float:
    value = raw.get(key)
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ManifestError(f"{key}: a number is expected")
    return float(value)


def _str(raw: dict[str, object], key: str) -> str:
    value = raw.get(key)
    if not isinstance(value, str):
        raise ManifestError(f"{key}: text is expected")
    return value


def _bool(raw: dict[str, object], key: str) -> bool:
    value = raw.get(key)
    if not isinstance(value, bool):
        raise ManifestError(f"{key}: true or false is expected")
    return value
