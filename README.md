# From Repair Dossiers to Document Agents: What Our Evaluations Changed

**[Watch The Other Side (3:55)](https://discepta.com/)** · The film follows a fictional deal through
Discepta. The studies below report what we measured.

We built Discepta to stress-test consequential documents, propose repairs, and help authors carry
their decisions through successive revisions. Would a strong model do just as well in a plain chat?
I ran comparisons against the same models, tracked repairs and harm separately, and changed the
product when the evidence called for it. In this record, “we” means me and my AI agents.

**[Read the findings](FINDINGS.md)** · [Try a repair decision](#which-edits-would-you-deliver) · [Run the offline demo](#quick-start) · [See all 43 milestones](tables/product_timeline.md)

<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="tables/product_timeline-small-dark.svg">
  <source media="(max-width: 600px)" srcset="tables/product_timeline-small.svg">
  <source media="(prefers-color-scheme: dark)" srcset="tables/product_timeline-dark.svg">
  <img src="tables/product_timeline.svg" alt="Timeline of what each evaluation changed in Discepta, August to December 2026, in date order. Of the 14 evaluations shown, 7 changed the product, 5 held something back or dropped it, 1 changed how we test and 1 recorded no change. Aug–Sep, a five-stage review pipeline. Aug 21–24: 34 attempts to finish one review: none finished. Product changed: Checkpoint built; IDs and hashes moved to code. Sep 13: Rescue run: stopped at its $30 cap, no signed review. Held back or dropped: Pipeline retired as the route to launch (Nov 10). Oct–Nov 10, a staged review-and-repair engine. Oct 26: Three-call review vs one prompt, same model: first on 6 of 6. Product changed: Three-call review became the engine's core. by Oct 26: Script applying edits vs a chat: 27 of 59 harmful vs 6 of 108. Testing changed: Repairs and harm counted separately. Oct 27: Repair loop vs single and iterated chat: rules not met. Held back or dropped: Applying repairs held back. Oct 31: Two extra detection passes: gains of 1 and 0, 3 needed. Held back or dropped: That kind of detection work stopped. Nov 3: Discepta's safety screen: cut 2 harmful edits and 2 repairs. No change recorded: None tied to it; overall verdict undetermined. Nov 9–10: Staged engine vs plain agents, 5 held-out sets: no advantage. Held back or dropped: Staged engine dropped; one agent loop instead. Nov 10–Dec 9, one agent loop in a workspace. Nov 10–12: Checks against public web sources: 11 of 12 right, 0 wrong. Product changed: Grounding passed; deal words in searches marked. Nov 20–29: Author as user, Discepta vs an Opus chat: no reading, leaned to chat. Product changed: A rescue plan for the product adopted. Dec 4: Re-checking returned drafts: 8 and 9 of 9 caught, no false alarms. Product changed: Narrow wording adopted; broader one rejected. Dec 5: Discepta vs chat, same model: Opus chat led 8–1, GPT unreadable. Held back or dropped: No model chosen; new drafting step kept optional. Dec 6: One harmful edit traced: accept-all took a model's choice. Product changed: Accept-all leaves model-only choices to the author. Dec 8: Answering objections vs a chat, same model: The test detected no large shortfall. Raters favored the Opus skill and the GPT chat. Product changed: Push back built; its quotes checked in code. Showing 14 of the 43 rows in data/product_timeline.csv. All rows, with their sources: tables/product_timeline.md.">
</picture>

[The full timeline](tables/product_timeline.md) lists all 43 rows. The figure shows 14 milestones from August through December 2026.

## What the evaluations found

| Result | What changed |
|---|---|
| **[Better-framed reviews](tables/quality_comparison_v2.md)**. Two blind rater pools ranked a three-call review first on all six documents, ahead of a strong single prompt. Both pools saw the same GPT outputs. | We kept the independent second reading and the check against the source. The two pools counted 0 and 1 false accusations for the combined review, versus 3 and 6 for the single prompt. |
| **[A good suggestion could still damage the draft](tables/harden_v1_totals.md)**. A script that guessed how to apply suggestions and ignored their conditions made 27 harmful changes in 59 edits. The same script applied a chat’s edits with 6 harmful changes in 108. | We began scoring the delivered file. In [one development run](tables/who_finds_who_fixes.md), a safety screen removed two harmful edits and two valid repairs. The missing GPT ratings prevented a joint verdict. |
| **[Fewer harmful edits, fewer repairs](tables/measurement_11.md)**. On three development documents, two Claude raters agreed on 1 harmful edit in 30 for Discepta with GPT, against 18 in 66 for plain GPT. They credited 10 repairs versus 13. | We kept both readings. A revised answer key and a different rating procedure changed the harm counts to 2 in 30 and 23 in 66 on the same work. |
| **[More accurate re-tests](tables/hardening_v2_v21.md)**. Across ten documents, the hardening loop averaged 19.5 re-test errors, versus 42 for a single chat and 46 for an iterated chat. | On [returned drafts](tables/retest_wording.md), we adopted wording that caught 8 and 9 of 9 planted faults with no false alarms, up from 1 and 1. We rejected wording that caught all nine twice but raised false alarms. |
| **[No general advantage over a strong agent](tables/stage_d_sealed.md)**. The staged engine repaired 30 of 33 issues on five sealed sets. The other approaches averaged 28.5 to 30.5. | We retired the stages in favor of a single agent loop in a stateful workspace. A [later comparison](tables/e1_like_for_like.md) favored Opus chat in 8 of 55 comparisons and Discepta in 1. Seven of those nine leads relied on Claude ratings alone. Missing drafts prevented a verdict on the original GPT comparison. |

## Where the product went

Strong frontier models supply the reasoning. Discepta keeps versions, evidence links, author
decisions and unresolved issues together. Agents interpret the words and propose repairs.
Code checks exact quotations and file identity. When an edited draft comes back, the workspace
lets an author trace each decision and see what changed.

In a [returning-author rehearsal](FINDINGS.md#9-returning-authors), Discepta caught both planted
problems and a reversed repair. A continuing chat handled them too. We have yet to establish a
general advantage on large recurring matters or a time saving for professionals.

## Which edits would you deliver?

[Open `examples/repairs.html` locally](examples/repairs.html) after cloning or downloading the
repository. The page starts at the study's original limits. We wanted at least **18 of 22**
problems repaired and **at most 3%** harmful edits. No result met both under the two Claude
raters. Try allowing 3.5%. The unscreened draft clears the new bar with two harmful edits.
Then try requiring zero harm and 16 repairs. Only the delivered revision clears that bar.

These are hypothetical decisions on the same counts. The [two-family result](STUDIES.md#17-line-b-with-opus-inside-discepta)
stays undetermined. Run `python3 -m tools.repair_view --check` to verify the offline page
against the [source CSV](data/who_finds_who_fixes.csv). Use `--write` to rebuild it.

## Quick start

With Python 3.11 or later; no packages, keys or network:

```
python3 -m demo run
python3 tools/regenerate.py --check
```

```
Judging-protocol demo on synthetic data.
It shows the method only and reproduces no historical result.

INCOMPLETE • diagnostic only
INCOMPLETE: 1 run cut short, 1 of 78 ratings missing
...
Verdict      WITHHELD • incomplete synthetic study
...
Tables written to demo/output
All 47 tables and figures match their data.
```

The default run is incomplete on purpose, so it withholds its verdict
([demo/README.md](demo/README.md) explains each step).

## How we evaluated

We used same-model comparisons against plain chat, cross-model detection and repair tests,
and separate Claude and GPT ratings. Some studies used blind packets, repeated ratings,
held-out families and frozen rules. We checked script output and adjudicated disputed
answer keys. [Methods by study](METHODS.md) shows which controls applied.

The [twelve chapters](FINDINGS.md) keep the negative results, incomplete runs, costs and
after-results amendments. All raters were models. Sets were small and development material
was reused. Historical documents and prompts are excluded. Only the synthetic
demonstration and calculations on published aggregates are reproducible from this package.

The [study catalogue](STUDIES.md) gives the populations, costs and caveats behind the results.
The two groups of raters were AI models. No lawyer rated these studies.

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
4. **What the real evaluation found.** Six edits were flagged as harmful by at least one
   rater family. Only change K was called harmful by both, triggering the pre-set rule.
   The invented notice periods above illustrate that decision.
5. **What changed.** The button now leaves out a recorded choice whose own edits cite no
   exact words of the author’s brief. The page tells the author that the choice is waiting.
   An offline replay would change 3 of 12 drafts. [One development rerun](tables/repair_rerun.md)
   then met the harm rule. The rule depends on the choice being recorded. An absent record
   can still leave the decision unprotected.

## What's here

| Path | What it is |
| --- | --- |
| `FINDINGS.md` | The headline results, then the findings in twelve chapters. |
| `STUDIES.md` | Study dates, populations, scoring, registration status, results, costs and limits where recorded. |
| `METHODS.md` | The evaluation methods, how document sets were built from SEC EDGAR filings, and which study used which. |
| `demo/` | An offline demonstration of the judging protocol on synthetic data. Standard library only. [demo/README.md](demo/README.md) explains each step. |
| `demo/output/` | The demo's frozen manifest, its CSV tables and its report, as a fresh run writes them. |
| `data/` | Sanitized aggregate CSVs behind the findings, with population and measurement notes, plus one synthetic example. |
| `tables/` | Markdown tables and SVG figures generated from `data/` and `demo/output/`. Never edited by hand. |
| [`examples/repairs.html`](examples/repairs.html) | Self-contained repair exercise. Open the file in a browser after downloading it. |
| `tools/regenerate.py` | Rebuilds `tables/` and checks it for drift. |
| `tests/` | Tests for each step of the demo and for the table build. |
| `.github/workflows/ci.yml` | Lint, type check, tests, the drift check and the demo, on Python 3.11, 3.12 and 3.13. |

## Run the demo

Use Python 3.11 or later from the repository root. No packages, credentials, model calls or network are needed.

```
python3 -m demo run
```

**Expected result — INCOMPLETE • diagnostic only.** Of 40 synthetic items, one is cut short.
One of 78 rating slots is missing. One family favors the candidate on the available sample.
The combined diagnostic is inconclusive and the study verdict is withheld.
[Read the example report](demo/output/report.txt).

The demo writes to `demo/output/`. A fresh run
reproduces the committed files byte for byte. It shows a freeze before rating, blinding, two rater
families, readings beyond a noise allowance modelled before data, a harm gate, and how missing
ratings and runs cut short are counted. [demo/README.md](demo/README.md) walks through each step. It
names the studies whose registered rules some steps follow, and says which parts are only the demo's
illustration.

## Check a historical result

A frozen comparison read 0–0. Did the arms tie? Run `python3 -m tools.e1` from this folder.
The first line of data shows 55 missing comparisons. [See what changed after the reruns](tables/e1_coverage.svg).
The check uses each draft's reported value to reconstruct the leads and compare them with
two other CSVs. It cannot check the private drafts or the original ratings.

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
- The private records behind each study. STUDIES.md identifies the sources and their scope.
- Document titles and parties, and account or deployment details.
- Sealed test sets.
- Answer keys.
- Rater packets.
- Document texts.

The demo and the change K reenactment are synthetic. The interactive repair exercise uses
published aggregate counts. Its alternative thresholds are hypothetical.

## Licence

- Code: `demo/` (except `demo/README.md`), `tools/`, `tests/`, `.github/` and `pyproject.toml` are
  under the MIT licence, in [LICENSE](LICENSE).
- Prose and tables: this README, `demo/README.md`, `FINDINGS.md`, `STUDIES.md`, `METHODS.md`,
  `data/`, `tables/` and `demo/output/` are under CC BY 4.0, in [LICENSE-docs](LICENSE-docs).

## How it was built

I directed the evaluations and product decisions. I worked with AI coding agents and used a
second model for review. The history here starts with a synthesis of private records. The [methods](METHODS.md) distinguish model ratings,
script checks and adjudication. Professional time savings remain unmeasured.
