# From Repair Dossiers to Document Agents: What Our Evaluations Changed

This repository is the evaluation record of Discepta, an AI document-repair product, written by
its builder. The findings sections are still being written. Until they land, their placeholder
below stays empty on purpose: nothing in this repository is yet a finding about Discepta.

## What's here

| Path | What it is |
| --- | --- |
| `demo/` | An offline demonstration of the judging protocol on synthetic data. Standard library only. |
| `demo/output/` | The demo's frozen manifest, its CSV tables and its report, as a fresh run writes them. |
| `data/` | Source CSVs for the record's tables. For now, one synthetic example. |
| `tables/` | Markdown tables and SVG figures generated from `data/` and `demo/output/`. Never edited by hand. |
| `tools/regenerate.py` | Rebuilds `tables/` and checks it for drift. |
| `tests/` | Tests for each step of the demo and for the table build. |
| `.github/workflows/ci.yml` | Lint, type check, tests, the drift check and the demo, on Python 3.11, 3.12 and 3.13. |

## Findings

<!-- PLACEHOLDER: the findings sections go here. -->

> **Placeholder.** The findings sections are being written. Nothing here is a finding yet.

## Run the demo

The demo shows the judging method on synthetic data. It does not reproduce the historical results.
It needs Python 3.11 or newer and nothing else: no packages, no network, no model calls, no cost.
From the repository root:

```
python3 -m demo run
```

The run takes about ten seconds, most of it the equal-arms check. It prints a short report, the
same text as `demo/output/report.txt`, and writes its tables to `demo/output/`. A fresh run
reproduces the committed files byte for byte. `python3 -m demo --help` lists the commands.

What the run shows, in order:

1. **A freeze.** The protocol settings, the synthetic set of 40 items, the noise allowance and the
   equal-arms check go into `demo/output/manifest.json`, and its sha256 into `manifest.sha256`,
   before any rating. Rating starts only if the manifest still hashes to the frozen digest. To see a
   refusal, run `python3 -m demo freeze --out scratch`, change any byte of
   `scratch/manifest.json`, then run `python3 -m demo rate --out scratch`.
2. **Hash-coin blinding.** For each item, a coin taken from the sha256 of the published salt and the
   item id decides which arm is shown as "A". The salt is in the manifest, so anyone can recompute
   every coin (`blinding.csv`). Raters see only a packet: the document and two outputs labelled A and
   B. The key is applied once every rating slot holds a rating or a recorded failure, not before.
3. **Two rater families that can disagree.** Two scripted, deterministic raters stand in for two
   model families. One is stricter on harm (findings that are not real problems, edits that would do
   harm); the other is stricter on completeness. Each perceives a finding through its own blind
   spots.
4. **The dispute rule.** An item counts only when both families agree, on an arm or on neither. When
   they disagree, the item is a dispute: it is listed with both verdicts (`disputes.csv`) and counted
   for neither arm. A difference is claimed only if it would survive each dispute being settled the
   way of the family less favourable to the leading arm, and each item with a missing rating going
   against it. Otherwise the reading is "inconclusive", and the uncounted items are named for
   re-checking.
5. **A noise allowance set before data.** An exact two-sided sign test on the counted items that have
   a preference, at a level fixed in the manifest, with the wins needed for every possible count
   (`allowance.csv`). Before any rating, the whole rule runs on 1,000 synthetic sets with equal arms,
   and the false alarms are counted (`false_alarms.csv` and the figure below). A difference is
   reported only beyond the allowance.
6. **Incomplete-run accounting.** A rating that fails is listed with its reason (`missing.csv`) and
   counted as missing, never dropped. A run with any missing rating is labelled INCOMPLETE. The
   synthetic set includes one over-long item, so the demo shows this.
7. **Raters against a script.** Whether every quote appears word for word in the document is decided
   by the text alone. A script answers it exactly, and each family's answers are compared with the
   script's (`script_check.csv`).

![Bar chart: the false-alarm rate on equal arms for each rule, with a tick at the nominal level. The same numbers are in tables/demo_false_alarms.md.](tables/demo_false_alarms.svg)

## How the tables are regenerated

Each file in `tables/` is generated from one CSV by one line in the `REGISTRY` of
`tools/regenerate.py`:

| Source | Generated |
| --- | --- |
| `data/<name>.csv` | `tables/<name>.md`, or `tables/<name>.svg` for a figure |
| `demo/output/<name>.csv` | `tables/demo_<name>.md`, or `tables/demo_<name>.svg` |

```
python3 tools/regenerate.py           # rebuild tables/
python3 tools/regenerate.py --check   # change nothing; exit 1 if any table differs from its data
```

To add a table, put its CSV in `data/`, add one line to the registry, for example
`Table("data/<name>.csv", "<title>"),`, run `python3 tools/regenerate.py`, and commit the CSV and
the table together. The check fails when a committed table differs from what its data produce, when
a registered table is missing, and when `tables/` holds a file that no line produces. CI runs it on
every push.

## What is not here

- Prompts.
- Sealed test sets.
- Answer keys.
- Rater packets.
- Document texts.

The demo's documents, outputs, raters and arms are synthetic and scripted.

## Licence

- Code: `demo/`, `tools/`, `tests/`, `.github/` and `pyproject.toml` are under the MIT licence, in
  [LICENSE](LICENSE).
- Prose and tables: this README, `data/`, `tables/` and `demo/output/` are under CC BY 4.0, in
  [LICENSE-docs](LICENSE-docs).

## How it was built

Written with AI coding agents under the author's rules, and reviewed by a second model.
