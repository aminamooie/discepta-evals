# What Our Evaluations Changed: Discepta, from a Staged Pipeline to One Agent Loop

<!-- Working title. The earlier title, kept for the author's final read: "From Repair Dossiers to
Document Agents: What Our Evaluations Changed". -->

<!-- The story paragraph below is a draft. The author rewrites it in their own words before release. -->

> We built Discepta to stress-test and repair consequential documents. Across successive
> architectures, we tested what the models contributed, what the surrounding system contributed,
> and what our evaluations could actually establish. Those results changed the product: which
> safeguards we retained, which orchestration we simplified, how we checked the finished files, and
> how we supported authors returning with another version.

This is Discepta's evaluation record, published as recorded, losses included. "We" means me and my
AI agents.

**The evidence:** a record covering August to December 2026, on documents, prompts and rater
packets not published here, so no study can be rerun from this repository; [STUDIES.md](STUDIES.md)
names each record. Every
rater was a model, and no lawyer rated anything. Most studies are small, and many results were
inconclusive, unreadable or losses. The runnable demo is synthetic: it shows the judging procedure
and reproduces no historical result.

## Three conclusions

1. **No general advantage over a strong plain agent was shown,** for the staged engine, for the agent
   loop that replaced it, or for a returning author (chapters
   [1](FINDINGS.md#1-from-a-staged-pipeline-to-one-agent-loop),
   [2](FINDINGS.md#2-the-same-model-inside-and-outside-the-harness) and
   [9](FINDINGS.md#9-returning-authors)).
2. **The evaluations changed the product where they pinned a failure down.** The staged pipeline gave
   way to one agent loop, and a button that turned a model's recommendation into a decision was
   changed (the walkthrough below; chapters [1](FINDINGS.md#1-from-a-staged-pipeline-to-one-agent-loop)
   and [8](FINDINGS.md#8-findings-that-became-safeguards-change-k-and-use-recommended-draft)).
   Discepta's own safety screen proved a trade, removing harmful changes and valid repairs together
   in one run ([chapter 4](FINDINGS.md#4-when-disceptas-own-safety-screen-removed-valid-repairs)).
3. **The evaluations needed checking too.** About a third of the sealed comparison's answer key proved
   invalid, only one
   of ten real-world corrections qualified under the document-only inclusion rules, and a threshold
   pass "doesn't show that the skill is as good" (chapters
   [5](FINDINGS.md#5-when-the-answer-key-was-wrong) and
   [7](FINDINGS.md#7-why-passing-a-threshold-isnt-equivalence-or-a-benefit-to-the-user)).

The numbers behind each conclusion, beside their populations and caveats, open
[FINDINGS.md](FINDINGS.md).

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
4. **What the evaluation found.** Both rater families call the edit harmful and unasked; in this
   invented case, it changes how either party may end the agreement. Under E1's harm rule, one such
   edit keeps the new first pass an option rather than the default until a repair passes the rule.
5. **The product correction.** The rule became: "Use recommended draft" never makes a decision that
   only the model made. The button now leaves out any recorded choice whose own edits cite no exact
   words of the brief, and the page says so: "1 choice: Yours to make. It isn't in your recommended
   draft until you pick a way." A $0 replay showed the fix would change 3 of 12 recorded drafts. A
   capped rerun of the real case met the harm rule: one run on one development family, which
   "doesn't make the new first pass 'safe'". One gap is logged: a draft that lacks the entry
   explaining it records no choices, so the button would still take them.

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
ratings and runs cut short are counted. [demo/README.md](demo/README.md) walks through each step. It
names the studies whose registered rules some steps follow, and says which parts are only the demo's
illustration.

## Regenerate the tables

```
python3 tools/regenerate.py           # rebuild tables/
python3 tools/regenerate.py --check   # change nothing; exit 1 if any table differs from its data
```

Each file in `tables/` comes from one CSV in `data/` or `demo/output/`, by one line in the
`REGISTRY` of `tools/regenerate.py`. To add a table, add its CSV and one registry line, run the
script, and commit the CSV, the registry line and the generated table together. CI fails when a committed table differs from its data, when a registered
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
