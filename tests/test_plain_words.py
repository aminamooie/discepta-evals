"""The plain words in the tables follow the data: nothing stale, and no number added."""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from tools.cells import CELLS
from tools.headings import HEADINGS
from tools.regenerate import REGISTRY, Table, read_csv

REPO = Path(__file__).resolve().parent.parent
TABLES = {Path(entry.target).stem: entry for entry in REGISTRY if isinstance(entry, Table)}


def numbers(text: str) -> set[str]:
    return {number.strip(",.") for number in re.findall(r"\d[\d,.]*", text)}


@pytest.mark.parametrize("name", sorted(HEADINGS))
def test_every_plain_heading_replaces_a_column(name: str) -> None:
    header, _ = read_csv(REPO / TABLES[name].source)
    assert set(HEADINGS[name]) <= set(header)


def test_every_plain_cell_replaces_something_in_the_data() -> None:
    # Two tables can share a dictionary. Each of its entries must occur in one of them.
    dictionaries: dict[int, dict[str, str]] = {}
    recorded: dict[int, set[str]] = {}
    for name, columns in CELLS.items():
        header, body = read_csv(REPO / TABLES[name].source)
        for column, words in columns.items():
            dictionaries[id(words)] = words
            cells = recorded.setdefault(id(words), set())
            cells.update(row[header.index(column)] for row in body)
    for key, words in dictionaries.items():
        assert set(words) <= recorded[key]


@pytest.mark.parametrize("name", sorted(TABLES))
def test_the_tables_show_no_code_names(name: str) -> None:
    table = TABLES[name]
    header, body = read_csv(REPO / table.source)
    shown = [table.headings(header), *(table.cells(header, row) for row in body)]
    assert not [cell for row in shown for cell in row if re.search(r"[a-z0-9]_[a-z0-9]", cell)]


def test_plain_words_never_add_a_number() -> None:
    for name, columns in CELLS.items():
        for column, words in columns.items():
            for recorded, plain in words.items():
                shown = re.sub(r"\b[Ss]tud(y|ies) \d+[ab]?( (and|to) \d+[ab]?)?", "", plain)
                if (name, column) == ("hardening_v2_v21", "study"):
                    continue  # these cells are the numbers of studies 13 and 14
                assert numbers(shown) <= numbers(recorded), (name, column, plain)
