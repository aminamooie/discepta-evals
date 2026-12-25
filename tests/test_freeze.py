"""1. The freeze: the manifest is hashed before any rating, and a changed one is refused."""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from demo.cli import REFUSED, main
from demo.freeze import (
    DIGEST,
    MANIFEST,
    ManifestChangedError,
    build_manifest,
    load_frozen,
    manifest_bytes,
)
from demo.settings import DEFAULT
from demo.simulate import FalseAlarms
from demo.synthetic import generate


def test_the_digest_is_the_sha256_of_the_manifest_bytes(frozen_dir: Path) -> None:
    digest = hashlib.sha256((frozen_dir / MANIFEST).read_bytes()).hexdigest()
    assert (frozen_dir / DIGEST).read_text(encoding="utf-8") == f"{digest}  {MANIFEST}\n"


def test_the_manifest_holds_everything_the_rule_needs_and_no_rating(frozen_dir: Path) -> None:
    manifest = json.loads((frozen_dir / MANIFEST).read_text(encoding="utf-8"))
    assert set(manifest) == {"note", "settings", "allowance", "equal_arms_check", "items"}
    assert len(manifest["items"]) == DEFAULT.n_items
    assert {path.name for path in frozen_dir.iterdir()} == {DIGEST, MANIFEST}


def test_a_run_cut_short_is_frozen_with_no_output(frozen_dir: Path) -> None:
    manifest = json.loads((frozen_dir / MANIFEST).read_text(encoding="utf-8"))
    frozen_gaps = [
        (item["id"], arm)
        for item in manifest["items"]
        for arm, output in item["outputs"].items()
        if output is None
    ]
    expected = [
        (item.item_id, arm)
        for item in generate(DEFAULT)
        for arm, output in zip(DEFAULT.arm_names, item.outputs, strict=True)
        if output is None
    ]
    assert frozen_gaps == expected
    assert len(expected) == 1


def test_the_same_settings_freeze_to_the_same_bytes(equal_arms_check: FalseAlarms) -> None:
    first = manifest_bytes(build_manifest(DEFAULT, equal_arms_check))
    assert first == manifest_bytes(build_manifest(DEFAULT, equal_arms_check))


def test_an_unchanged_manifest_passes_and_gives_back_what_was_frozen(frozen_dir: Path) -> None:
    frozen = load_frozen(frozen_dir)
    assert frozen.settings == DEFAULT
    assert frozen.items == generate(DEFAULT)
    assert frozen.digest == (frozen_dir / DIGEST).read_text(encoding="utf-8").split()[0]


def test_a_changed_setting_is_refused(frozen_dir: Path) -> None:
    path = frozen_dir / MANIFEST
    manifest = json.loads(path.read_text(encoding="utf-8"))
    manifest["settings"]["alpha"] = "0.10"
    path.write_bytes(manifest_bytes(manifest))
    with pytest.raises(ManifestChangedError, match="changed since it was locked"):
        load_frozen(frozen_dir)


def test_a_one_byte_change_is_refused(frozen_dir: Path) -> None:
    path = frozen_dir / MANIFEST
    data = path.read_bytes()
    changed = data.replace(b'"item-07"', b'"item-08"', 1)
    assert sum(a != b for a, b in zip(data, changed, strict=True)) == 1
    path.write_bytes(changed)
    with pytest.raises(ManifestChangedError):
        load_frozen(frozen_dir)


def test_a_published_digest_that_does_not_match_is_refused(frozen_dir: Path) -> None:
    with pytest.raises(ManifestChangedError):
        load_frozen(frozen_dir, expected="0" * 64)


def test_rate_refuses_a_changed_manifest_and_rates_nothing(
    frozen_dir: Path, capsys: pytest.CaptureFixture[str]
) -> None:
    path = frozen_dir / MANIFEST
    manifest = json.loads(path.read_text(encoding="utf-8"))
    manifest["items"][0]["document"] += "\nThe fee is 1 percent."
    path.write_bytes(manifest_bytes(manifest))
    assert main(["rate", "--out", str(frozen_dir)]) == REFUSED
    assert "Refused" in capsys.readouterr().err
    assert not (frozen_dir / "ratings.csv").exists()


def test_rate_accepts_the_published_digest(frozen_dir: Path) -> None:
    digest = (frozen_dir / DIGEST).read_text(encoding="utf-8").split()[0]
    assert main(["rate", "--out", str(frozen_dir), "--digest", digest]) == 0
    assert (frozen_dir / "ratings.csv").exists()
