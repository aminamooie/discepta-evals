# From Repair Dossiers to Document Agents: What Our Evaluations Changed

**[Watch The Other Side (3:55)](https://discepta.com/)** · The film follows a fictional deal through
Discepta. The studies below report what we measured.

> We built Discepta to stress-test consequential documents, propose repairs, and help authors carry
> their decisions through successive revisions. We tested staged pipelines, multi-model reviews,
> repair screens and a general-purpose agent loop against strong plain-agent baselines, with Claude
> and GPT raters read separately. Some components earned their place: better-framed reviews, fewer
> harmful edits in particular comparisons, and more accurate re-test reports. Others added cost,
> discarded useful repairs or failed to outperform the baseline. Those findings shaped today's
> focus: frontier-model reasoning inside a stateful document workspace, with explicit decisions,
> checked files and continuity when an edited draft comes back.

This is Discepta's evaluation record, published as recorded, losses included. "We" means me and my
AI agents.

## What the evaluations found

| Where Discepta's machinery helped | Where it didn't |
| --- | --- |
| **Better-framed reviews.** Two blind rater pools ranked Discepta's three-call review ensemble first on 6 of 6 documents each, over one strong prompt to the same model, with fewer false accusations (0 and 1, against 3 and 6). It became the engine's core. | **No general advantage over a strong plain agent.** The staged engine read "no advantage" on sealed deal sets; the agent loop that replaced it was flagged for harm against the plain agent; an Opus chat led Discepta-Opus like for like. |
| **Fewer harmful edits.** With GPT inside, Discepta made 1 harmful change in 30 against the plain GPT agent's 18 in 66; on Opus's list, both rater families agreed it made fewer harmful changes than plain Opus. It fixed fewer each time. | **Applied suggestions.** Review suggestions that read as safe were often harmful when applied verbatim, and a repair screen removed valid repairs along with the harmful ones. |
| **More accurate re-tests.** The hardening loop's re-test reports had less than half a chat's errors (19.5 against 42 and 46), and a reworded re-test caught 8 and 9 of 9 planted faults in returned files, against 1 and 1, with no false alarm. | **A checker that hurt.** An examining step misruled issues on two of four documents, and the writer obeyed it and damaged the text; a later blind re-test reversed a correct repair. |
| **Continuity in a rehearsal.** On a returned draft, Discepta found and removed both planted problems, flagged a reversed repair and made no untrue claim. | **Returning authors, unranked.** Neither the rehearsal nor my own run of the workflow, T2, ranked Discepta against a chat, and in T2 the chat took about half Discepta's active time. |

The model inside mattered too. Under the same instructions, Opus found 28 of 29 planted problems
against GPT's 22, and with Opus inside, Discepta's repairs rose from 9 to 16 of 22 with no harmful
change, close to plain Opus at the same effort. Every figure above, beside its population and
caveats, opens [FINDINGS.md](FINDINGS.md).

## How we evaluated

A documented program of comparative evaluations that changed the architecture:

- **Same-model comparisons** of the product against a plain chat or agent, and **cross-model**
  detection and repair experiments.
- **Claude and GPT raters, reported separately,** rating blind where the protocol said so, with
  repeated ratings or runs where used.
- **Frozen protocols and held-out sets,** declared before spend, with any later amendment labelled
  as one and the frozen reading kept as the reference.
- **Script checks of the raters,** and adjudication when a literal answer key proved wrong.
- **Repairs, harmful edits and newly introduced problems,** always reported as separate measures.
- **Costs, incomplete runs and after-results amendments** kept in the record.

## The evidence's limits

The record covers August to December 2026, on documents, prompts and rater packets not published
here, so no study can be rerun from this repository; [STUDIES.md](STUDIES.md) names each record.
Every rater was a model, and no lawyer rated anything. Most studies are small, a few documents and
often one run per arm, and some development material was reused. The evaluations show useful
component gains and successful continuity in a limited rehearsal. They have not yet established
professional time savings, or superiority on large, recurring matters. The runnable demo is
synthetic: it shows the judging procedure and reproduces no historical result.

## Where the product went

Strong frontier models supply the reasoning. Discepta supplies the working environment: documents
and versions, the author's decisions, evidence links, controlled changes, re-examination of
returned work, and an inspectable account of what remains unresolved. Deterministic checks handle
what can be established exactly; agents interpret meaning and propose repairs. Simplification kept
what the evaluations had shown worth keeping: exact evidence, edit safeguards, a truthful status,
checkable file identity and verification. The intended advantage on large bundles and long
back-and-forth matters is continuity made explicit, inspectable and dependable. That is the product's
proposition, not yet a measured result.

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

The demo deliberately prints `INCOMPLETE` for one example. A synthetic packet exceeds a fixed
size limit, so the report shows one missing rating out of 78. The command exits successfully.

It takes under a minute and writes its tables and a short report to `demo/output/`. A fresh run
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
