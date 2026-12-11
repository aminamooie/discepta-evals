# What Our Evaluations Changed: Discepta, from a Staged Pipeline to One Agent Loop

<!-- Working title. The earlier title, kept for the author's final read: "From Repair Dossiers to
Document Agents: What Our Evaluations Changed". -->

<!-- The story paragraph below is a draft. The author rewrites it in their own words before release. -->

> We built Discepta to stress-test and repair consequential documents. Across successive
> architectures, we tested what the models contributed, what the surrounding system contributed,
> and what our evaluations could actually establish. Those results changed the product: which
> safeguards we retained, which orchestration we simplified, how we checked the finished files, and
> how we supported authors returning with another version.

This repository is the evaluation record of Discepta, a product that stress-tests and repairs
consequential documents with AI agents. I built Discepta and evaluated it over successive
architectures; "we" means me and my AI agents. Many of the evaluations said "no" about my own
product. They are published as recorded, losses included; STUDIES.md says which studies were
registered in advance.

## What's here

| Path | What it is |
| --- | --- |
| `FINDINGS.md` | The findings, in twelve chapters, each in the same order: the question, the comparison, the finding, the product decision, and what's still uncertain. |
| `STUDIES.md` | One entry per study, oldest first: dates, set, scoring, freeze hash, registered result, cost and limits. |
| `METHODS.md` | The evaluation methods, how document sets were built from SEC EDGAR filings, and a table of which study used which. |
| `demo/` | An offline demonstration of the judging protocol on synthetic data. Standard library only. |
| `demo/output/` | The demo's frozen manifest, its CSV tables and its report, as a fresh run writes them. |
| `data/` | Sanitized aggregate CSVs behind the findings, each opening with its population and basis, plus one synthetic example. |
| `tables/` | Markdown tables and SVG figures generated from `data/` and `demo/output/`. Never edited by hand. |
| `tools/regenerate.py` | Rebuilds `tables/` and checks it for drift. |
| `tests/` | Tests for each step of the demo and for the table build. |
| `.github/workflows/ci.yml` | Lint, type check, tests, the drift check and the demo, on Python 3.11, 3.12 and 3.13. |

## Findings

[FINDINGS.md](FINDINGS.md) tells the studies that changed the product. [STUDIES.md](STUDIES.md)
has every study in the records I used, and says how they were chosen. [METHODS.md](METHODS.md) has
the methods, and which study used which. The [glossary](FINDINGS.md#glossary) explains the study
names, the reading words and the measures. Every rater was a model: no lawyer or other practitioner
rated anything. Readings are quoted in the records' own words, and harm is two measures, never
blended: harmful changes, and problems a change introduced. Each row below carries its chapter's
main caveats; the chapters have the rest.

| Headline result | Population |
| --- | --- |
| **V4 never documented a finished review.** None of 33 capped qualification runs got past its fourth stage, and no completed dossier is documented in the records I used; the completion action was authorized but never shown to run. Quality was never measured: "No efficacy run has occurred." My sum of recorded liabilities is at least $250.096710, at frozen rates with reserves, not invoices, and without the completion action's spend, if any, which isn't in the records I used. | The qualification runs: one pilot document; the later actions' documents unconfirmed; 2026-08-21 to 2026-09-11 |
| **Stage D: "no advantage".** Discepta's staged engine read "inconclusive" against GPT high and against GPT high plus a check, and "no advantage" against a merge of two models. Discepta cost $9.42 list per sealed run, about 25 times GPT high's $0.37 a run in Stage B (my arithmetic); Stage B's own table gives $0.38, and the records don't reconcile the cent. Capability work on the pipeline stopped, and the product became one agent loop. | Five sealed deal sets; 33 valid sites after 17 of 50 were ruled invalid; Discepta one run per set; the held-out set of real corrections empty |
| **M0: "regression flagged".** The new loop against the plain agent it replaced: sites fixed 44.5 against the baseline's 44, and "regression flagged" on harm, counted as changes the raters called harmful. Against the registered baseline sample alone, the loop's harm was 2 in 14 runs against 1 in 14 (Claude raters) and 1 in 14 against 0 in 14 (GPT rater). I closed the flag "by [my] ruling, not by a rule of this protocol", in an amendment "Written after the data it rests on". | 14 loop runs; a registered baseline sample of 14 plain-agent runs; and 13 rated runs of a registered plain-agent arm on Codex, which an amendment after the flag pooled with the baseline as a second sample |
| **E1, like for like.** The frozen reading is the reference. Discepta-Opus against an Opus chat: 1–8, the chat ahead; seven of those nine cells, six of the chat's and Discepta-Opus's one, rest on the Claude raters alone (my count). Discepta-GPT against a GPT chat: 0–0, but every one of its cells lacks a draft, so the 0–0 is unreadable, not a tie (my count). An amendment written after the data reads Discepta-GPT 4–0, all on one development family, which was used to develop both arms' instructions. Of the 6 edits any rater family called harmful, 4 were Discepta-Opus's and 2 the chats'. On the fresh contract both Discepta-GPT runs stopped at a 120,000-token prompt bound, Discepta's own by my inference, which our planning agent hasn't confirmed (chapter 2 gives the basis): no reading under the frozen rule, and I report it as the product failing to finish, not as no one's loss. The model question: "no reading". | Two development families and one fresh contract; 55 cells per comparison; chance alone gives 13–37 "ahead" cells of 110 (modelled), and run-1 read 9, below that band |
| **Line B: fixes and harm, kept apart.** Declared on 2026-11-02, before any spend, under a rule that any claim needs both rater families. The record's matched pair, plain Opus at high against Discepta delivered: 17 against 16 fixed, 1 of 50 against 0 of 47 changes harmful, 5/4 against 0 introduced material problems. It landed "undetermined under the two-family rule", with "a trade under the Claude pair": the GPT rater's "one-attempt format failure on one packet of each primary arm" blocked the two-family verdict. Outside the pair, plain Opus at max fixed 19, with 4 of 66 harmful and 14/13 introduced. A plain GPT arm worked from the Opus list. | Three development documents, 22 planted problems; one run per arm; two Claude raters and a GPT rater |
| **Discepta's own screen removed two valid repairs**, along with every harmful change in its draft. Run again in a separate study, it ruled 4 of 52 change sets differently. | Line B: one run, Opus inside. The repeat: the Phase B screen repeat, GPT inside, rated by the screen itself; one model family |
| **The answer key was wrong.** 17 of 50 keyed sites in Stage D proved invalid. Where text alone decides, both Claude raters agreed with a script on 107 of 107 repair sites, and the GPT rater on 73 of 73. The two rating sets share one arm: Line B copied plain Opus at max's packets and ratings from the earlier check, so the 107 aren't all independent agreements. On one decoy edited only in capitalization, both Claude raters disagreed with the script. | Stage D's five sealed deal sets; Line B's rating set and the earlier Opus check's |
| **Returning authors: no ranking.** T2, Discepta against a chat on my own contract: quality "inconclusive" under both rater families, and the verdict "no reading". It leaned to the chat: under both families the chat scored better on average, and the chat took about half Discepta's active time; Discepta ran first, so the chat worked a contract I already knew. A proxy rehearsal's two families, one stopped at the rehearsal's own prompt bound, the evaluation's limit and not Discepta's, "support no ranking of the routes". | T2: one contract, one author (me), Discepta and the chat on different models; the rehearsal: two development families |
| **Push back.** F7, against a plain chat on the same model: "a pass on both pairs", which "doesn't show that the skill is as good"; modelled, "a skill that holds 0.30 less often fails only about half the time"; the GPT pair "leans toward the chat". Unit 7, scripted authors with and without Push back: "better" in all three readings, under a criterion rewritten after F7's results. By the key it can't win on the 12 right items, and its wins on the 16 wrong items "follow from the lens's stance by design". Not Discepta against a chat, and not time saved. | 28 constructed items on four documents, one run per item |
| **A finding became a safeguard.** An edit both rater families called harmful traced to "Use recommended draft" adopting a choice the brief didn't settle. That action now leaves such choices to the author, and a rerun met the harm rule, which "doesn't make the new first pass 'safe'". | One rerun draft, on one development family |

## Run the demo

The demo shows the judging method on synthetic data. It does not reproduce the historical results.
Some of its rules follow rules that a study registered before its data, and each step below names
the study. Others are the demo's own illustration: no record names a hash coin, and most records say
only that rating was blind, not how (METHODS.md). It needs Python 3.11 or newer and nothing else:
no packages, no network, no model calls, no cost. From the repository root:

```
python3 -m demo run
```

The run takes under a minute, most of it the equal-arms check. It writes its tables and a short
report to `demo/output/`. It prints the same report, with two lines about the freeze before it and
one line naming the output folder after it. A fresh run reproduces the committed files byte for
byte. `python3 -m demo --help` lists the commands.

Two synthetic arms are compared, a baseline and a candidate. A reading says whether the candidate
is better or worse than the baseline, or that the evidence is inconclusive. What the run shows, in
order:

1. **A freeze.** The protocol settings, the synthetic set of 40 items, the noise allowance and the
   equal-arms check go into `demo/output/manifest.json`, and its sha256 into `manifest.sha256`,
   before any rating. Rating starts only if the manifest still hashes to the frozen digest. To see a
   refusal, run `python3 -m demo freeze --out scratch`, change any byte of
   `scratch/manifest.json`, then run `python3 -m demo rate --out scratch`. The demo stores the
   digest next to the manifest, so anyone who can change one can change both: a freeze proves
   something only if its digest was published, somewhere the raters can't change it, before any
   rating. `python3 -m demo rate --digest <sha256>` checks the manifest against a digest published
   elsewhere.
2. **Runs cut short.** A run that the evaluation's own limit stops has no reading and is never a
   loss for its arm. It is listed with its reason (`cut_short.csv`), never dropped. The synthetic
   set has one such run. A stop at the product's own bound would still have no reading, but I
   would report it as the product failing to finish, not as no one's loss (METHODS.md).
3. **Hash-coin blinding,** the demo's illustration. For each item, a coin taken from the sha256 of
   the published salt and the item id decides which arm is shown as "A". The salt is in the
   manifest, so anyone can recompute every coin (`blinding.csv`). Raters see only a packet: the
   document and two outputs labelled A and B. The key is applied once every rating slot holds a
   rating or a recorded failure, not before.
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
   acts on the families' calls. The scripted raters simulate each family's noisy perception of the
   synthetic truth; blinding hides which arm is which, not the truth.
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
- The private records behind each study. STUDIES.md names each record by file only.
- Document titles and parties, and account or deployment details.
- Sealed test sets.
- Answer keys.
- Rater packets.
- Document texts.

The demo's documents, outputs, raters and arms are synthetic and scripted.

## Licence

- Code: `demo/`, `tools/`, `tests/`, `.github/` and `pyproject.toml` are under the MIT licence, in
  [LICENSE](LICENSE).
- Prose and tables: this README, `FINDINGS.md`, `STUDIES.md`, `METHODS.md`, `data/`, `tables/` and
  `demo/output/` are under CC BY 4.0, in [LICENSE-docs](LICENSE-docs).

## How it was built

Written with AI coding agents under my rules, and reviewed by a second model.
