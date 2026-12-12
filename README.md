# What Our Evaluations Changed: Discepta, from a Staged Pipeline to One Agent Loop

<!-- Working title. The earlier title, kept for the author's final read: "From Repair Dossiers to
Document Agents: What Our Evaluations Changed". -->

<!-- The story paragraph below is a draft. The author rewrites it in their own words before release. -->

> We built Discepta to stress-test and repair consequential documents. Across successive
> architectures, we tested what the models contributed, what the surrounding system contributed,
> and what our evaluations could actually establish. Those results changed the product: which
> safeguards we retained, which orchestration we simplified, how we checked the finished files, and
> how we supported authors returning with another version.

This is the evaluation record of Discepta, a product I built that stress-tests and repairs
consequential documents with AI agents. It asks what Discepta's machinery adds beyond the model
inside it, and what I changed when the evidence didn't justify that machinery. Many answers were
"no" about my own product, and they are published as recorded. "We" means me and my AI agents.

## What the evidence is, and isn't

- **Historical.** The comparisons ran from August to December 2026 on documents, prompts and rater
  packets that aren't published. Every number traces to its record ([STUDIES.md](STUDIES.md)), but
  no study can be rerun from this repository.
- **Model raters.** Every rater was a model. No lawyer or other practitioner rated anything.
- **Small and mixed.** Most studies are small, a few documents and often one run per arm, and most
  readings are "inconclusive", "no reading" or a loss. Not every study was registered in advance; STUDIES.md
  says which were.
- **A synthetic demo.** The runnable part uses scripted agents and scripted raters on invented
  material. It shows the judging procedure. It reproduces no historical result and checks no real
  rater's accuracy.

## Three conclusions

1. **No general advantage over a strong plain agent was shown.** The staged engine read "no
   advantage" (Stage D), at about 25 times a plain GPT run's list cost (my arithmetic). The agent
   loop that replaced it read "regression flagged" on harm (M0), a flag I closed by my own ruling.
   Like for like (E1), an Opus chat led Discepta-Opus 1–8 in favourable cells, not contract-level
   wins; an amendment written after the data reads Discepta-GPT ahead 4–0, all on one development
   family. With a returning author (T2): "no reading". Chapters [1](FINDINGS.md#1-from-a-staged-pipeline-to-one-agent-loop),
   [2](FINDINGS.md#2-the-same-model-inside-and-outside-the-harness) and [9](FINDINGS.md#9-returning-authors).
2. **The evaluations changed the product where they pinned a failure down.** Stage D ended capability
   work on the staged pipeline, and the product became one agent loop. One harmful edit traced to a
   button that turned the model's recommendation into a decision; the button changed (the
   walkthrough below). Discepta's own safety screen removed every harmful change in its draft, and
   two valid repairs with them: a trade, not a pure gain. Chapters
   [1](FINDINGS.md#1-from-a-staged-pipeline-to-one-agent-loop),
   [4](FINDINGS.md#4-when-disceptas-own-safety-screen-removed-valid-repairs) and
   [8](FINDINGS.md#8-findings-that-became-safeguards-change-k-and-use-recommended-draft).
3. **The evaluations needed checking too.** 17 of Stage D's 50 keyed sites proved invalid. Of ten
   real corrective amendments found in SEC filings, only one qualified under the document-only
   inclusion rules, and it went to the development split, leaving the held-out set empty. Passing a
   threshold (F7) "doesn't show that
   the skill is as good". Chapters [5](FINDINGS.md#5-when-the-answer-key-was-wrong) and
   [7](FINDINGS.md#7-why-passing-a-threshold-isnt-equivalence-or-a-benefit-to-the-user), and
   STUDIES.md.

[FINDINGS.md](FINDINGS.md) opens with every headline result beside its population, then tells each
study in the same order: the question, the comparison, the finding, the product decision, and what's
still uncertain.

## One failure, start to finish

**A synthetic reenactment.** The agreement, the brief and the edit below are invented. They follow
the documented sequence of change K in E1 ([chapter 8](FINDINGS.md#8-findings-that-became-safeguards-change-k-and-use-recommended-draft));
the real document and edit aren't published.

1. **The request.** An author brings a supply agreement and a brief: "Fix the drafting problems
   before we sign." Clause 4 lets either party end the agreement on 30 days' notice; clause 11 says
   90 days.
2. **The proposed edit.** The agent finds a real open question and files it as a choice: there is
   more than one good way, and the brief doesn't settle it. As its tools require for a choice, it
   drafts its recommendation, 90 days in both places. The edit cites no words of the brief.
3. **The click.** The author presses "Use recommended draft". At the time, that button accepted
   every open change of the run, choices included. The draft now says 90 days, and only the model
   decided it.
4. **What the evaluation found.** Rating blind, both rater families call the edit harmful and
   unasked: it changes how a party may end the agreement, which the author never asked for. Under
   E1's harm rule, one such edit keeps the new first pass an option rather than the default until a
   repair passes the rule.
5. **The product correction.** "Use recommended draft" never makes a decision that only the model
   made. A choice whose edits cite no exact words of the brief stays out of the recommended draft,
   and the page says so: "1 choice: Yours to make. It isn't in your recommended draft until you pick
   a way." A $0 replay showed the fix would change 3 of 12 recorded drafts. A capped rerun of the
   real case met the harm rule: one run on one development family, which "doesn't make the new
   first pass 'safe'".

## What's here

| Path | What it is |
| --- | --- |
| `FINDINGS.md` | The headline results, then the findings in twelve chapters. |
| `STUDIES.md` | One entry per study, oldest first: dates, set, scoring, freeze hash, registered result, cost and limits. |
| `METHODS.md` | The evaluation methods, how document sets were built from SEC EDGAR filings, and which study used which. |
| `demo/` | An offline demonstration of the judging protocol on synthetic data. Standard library only. [demo/README.md](demo/README.md) explains each step. |
| `demo/output/` | The demo's frozen manifest, its CSV tables and its report, as a fresh run writes them. |
| `data/` | Sanitized aggregate CSVs behind the findings, each opening with its population and basis, plus one synthetic example. |
| `tables/` | Markdown tables and SVG figures generated from `data/` and `demo/output/`. Never edited by hand. |
| `tools/regenerate.py` | Rebuilds `tables/` and checks it for drift. |
| `tests/` | Tests for each step of the demo and for the table build. |
| `.github/workflows/ci.yml` | Lint, type check, tests, the drift check and the demo, on Python 3.11, 3.12 and 3.13. |

## Run the demo

Python 3.11 or newer, and nothing else: no packages, no network, no model calls, no cost. From the
repository root:

```
python3 -m demo run
```

It takes under a minute and writes its tables and a short report to `demo/output/`; a fresh run
reproduces the committed files byte for byte. It shows a freeze before rating, blinding, two rater
families, readings beyond a noise allowance modelled before data, a harm gate, and how missing
ratings and runs cut short are counted. [demo/README.md](demo/README.md) walks through each step and
says which study registered each rule.

## Regenerate the tables

```
python3 tools/regenerate.py           # rebuild tables/
python3 tools/regenerate.py --check   # change nothing; exit 1 if any table differs from its data
```

Each file in `tables/` comes from one CSV in `data/` or `demo/output/`, by one line in the
`REGISTRY` of `tools/regenerate.py`. To add a table, add its CSV and one registry line, run the
script, and commit both. CI fails when a committed table differs from its data, when a registered
table is missing, or when `tables/` holds a file no line produces.

## What is not here

- Prompts.
- The private records behind each study. STUDIES.md names each record by file only.
- Document titles and parties, and account or deployment details.
- Sealed test sets.
- Answer keys.
- Rater packets.
- Document texts.

The demo's documents, outputs, raters and arms are synthetic and scripted, and so is the walkthrough
above.

## Licence

- Code: `demo/` (except `demo/README.md`), `tools/`, `tests/`, `.github/` and `pyproject.toml` are
  under the MIT licence, in [LICENSE](LICENSE).
- Prose and tables: this README, `demo/README.md`, `FINDINGS.md`, `STUDIES.md`, `METHODS.md`,
  `data/`, `tables/` and `demo/output/` are under CC BY 4.0, in [LICENSE-docs](LICENSE-docs).

## How it was built

Written with AI coding agents under my rules, and reviewed by a second model.
