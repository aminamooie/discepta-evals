"""Shared fixtures. The equal-arms check is the slow part, so it runs once per session."""

from __future__ import annotations

from pathlib import Path

import pytest

from demo.freeze import build_manifest, freeze
from demo.settings import DEFAULT
from demo.simulate import FalseAlarms, equal_arms


@pytest.fixture(scope="session")
def equal_arms_check() -> FalseAlarms:
    """The equal-arms check exactly as frozen: the default settings and seed."""
    return equal_arms(DEFAULT)


@pytest.fixture
def frozen_dir(tmp_path: Path, equal_arms_check: FalseAlarms) -> Path:
    """A folder holding a freshly frozen default manifest and nothing else."""
    freeze(build_manifest(DEFAULT, equal_arms_check), tmp_path)
    return tmp_path
