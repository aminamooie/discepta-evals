"""Deterministic draws, the same on every platform and Python version.

``Stream(*parts)`` is a Mersenne Twister seeded from the sha256 of its parts and
used only through ``random()``, whose sequence Python keeps the same across
versions for the same seed. ``block(key)`` gives four uniform numbers taken
straight from one sha256, for the places that need a few draws keyed by
content. Equal parts always give equal draws, so every random choice in the
demo can be replayed and audited.
"""

from __future__ import annotations

import hashlib
import random
import struct

_SCALE = 1.0 / (1 << 53)


def _digest(parts: tuple[object, ...]) -> bytes:
    return hashlib.sha256("\x1f".join(str(part) for part in parts).encode()).digest()


class Stream:
    """A seeded stream of uniform numbers in [0, 1), with a few helpers on top."""

    __slots__ = ("random",)

    def __init__(self, *parts: object) -> None:
        self.random = random.Random(int.from_bytes(_digest(parts)[:8], "big")).random

    def chance(self, probability: float) -> bool:
        return self.random() < probability

    def between(self, low: int, high: int) -> int:
        """A whole number from low to high inclusive."""
        return low + int(self.random() * (high - low + 1))

    def choose(self, count: int, population: int) -> list[int]:
        """``count`` distinct indices below ``population``, in ascending order."""
        pool = list(range(population))
        for position in range(count):
            pick = position + int(self.random() * (population - position))
            pool[position], pool[pick] = pool[pick], pool[position]
        return sorted(pool[:count])


def key_of(*parts: object) -> bytes:
    """A 32-byte key naming a source of draws."""
    return _digest(parts)


def block(key: bytes) -> tuple[float, float, float, float]:
    """Four uniform numbers in [0, 1), 53 bits each, from one sha256 of the key."""
    first, second, third, fourth = struct.unpack(">4Q", hashlib.sha256(key).digest())
    return (
        (first >> 11) * _SCALE,
        (second >> 11) * _SCALE,
        (third >> 11) * _SCALE,
        (fourth >> 11) * _SCALE,
    )
