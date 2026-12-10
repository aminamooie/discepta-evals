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
It follows the judging rules the studies registered before their data: E1, F7, Unit 7, T2 and
Stage D. It needs Python 3.11 or newer and nothing else: no packages, no network, no model calls,
no cost. From the repository root:

```
python3 -m demo run
```

The run takes about ten seconds, most of it the equal-arms check. It prints a short report, the
same text as `demo/output/report.txt`, and writes its tables to `demo/output/`. A fresh run
reproduces the committed files byte for byte. `python3 -m demo --help` lists the commands.

Two synthetic arms are compared, a baseline and a candidate. A reading says whether the candidate
is better or worse than the baseline, or that the evidence is inconclusive. What the run shows, in
order:

1. **A freeze.** The protocol settings, the synthetic set of 40 items, the noise allowance and the
   equal-arms check go into `demo/output/manifest.json`, and its sha256 into `manifest.sha256`,
   before any rating. Rating starts only if the manifest still hashes to the frozen digest. To see a
   refusal, run `python3 -m demo freeze --out scratch`, change any byte of
   `scratch/manifest.json`, then run `python3 -m demo rate --out scratch`.
2. **Runs cut short.** A run that the evaluation's own limit stops has no reading and is never a
   loss for its arm. It is listed with its reason (`cut_short.csv`), never dropped. The synthetic
   set has one such run.
3. **Hash-coin blinding.** For each item, a coin taken from the sha256 of the published salt and the
   item id decides which arm is shown as "A". The salt is in the manifest, so anyone can recompute
   every coin (`blinding.csv`). Raters see only a packet: the document and two outputs labelled A and
   B. The key is applied once every rating slot holds a rating or a recorded failure, not before.
4. **Two rater families.** Two scripted, deterministic raters stand in for two model families. Each
   says which output it prefers, or neither, and separately calls each edit it judges harmful. One
   is stricter on harm and on findings that are not real problems; the other weighs completeness
   more.
5. **Each family's reading.** A family's own verdicts get an exact two-sided sign test on its
   decisive items, those where it prefers one output, at a level fixed in the manifest
   (`allowance.csv`). The family reads "better" or "worse" only beyond that allowance; otherwise its
   reading is "inconclusive" (`family_readings.csv`).
6. **Agreement across families.** As Stage D and Unit 7 registered, the combined reading is
   "better" or "worse" only when every family's reading says so. When the families disagree on
   direction, or one family's reading stays within the allowance, it is "inconclusive". The items
   where the families disagree are listed for re-checking (`disputes.csv`); they do not decide the
   reading.
7. **The harm gate.** As E1 registered, harm is a gate, not a weight: if both families call the same
   candidate edit harmful, a "better" reading is held, whatever the counts (`harm.csv`). The gate
   acts on the families' calls; no rater sees the synthetic truth.
8. **A noise allowance modelled before data.** Before any rating, the whole rule runs on 1,000
   synthetic sets with equal arms, and its false alarms are counted (`false_alarms.csv` and the
   figure below). E1, F7, Unit 7 and T2 each modelled their allowance on equal arms before data.
9. **Incomplete-run accounting.** A rating that fails is listed with its reason (`missing.csv`),
   counts for neither arm, and labels the run INCOMPLETE. The synthetic set includes an over-long
   item, so the demo shows this.
10. **Raters against a script.** Whether every quote appears word for word in the document is
    decided by the text alone. A script answers it exactly, and each family's answers are compared
    with the script's (`script_check.csv`).

The demo makes no change to its rule after its data. Under the registered rules, such an amendment
is labelled as one, and the frozen reading stays the reference.

![Bar chart: the false-alarm rate on equal arms for the combined reading and for each family alone, with a tick at the nominal level. The same numbers are in tables/demo_false_alarms.md.](tables/demo_false_alarms.svg)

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
