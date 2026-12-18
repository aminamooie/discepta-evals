# From Repair Dossiers to Document Agents: What Our Evaluations Changed

> We built Discepta to stress-test consequential documents, propose repairs, and help authors carry
> their decisions through successive revisions. We tested staged pipelines, multi-model reviews,
> repair screens and a general-purpose agent loop against strong plain-agent baselines, with Claude
> and GPT raters read separately. Some components earned their place: better-framed reviews, fewer
> harmful edits in particular comparisons, and more accurate re-test reports. Others added cost,
> discarded useful repairs or failed to outperform the baseline. Those findings shaped today's
> focus: frontier-model reasoning inside a stateful document workspace, with explicit decisions,
> checked files and continuity when an edited draft comes back.

"We" means me and my AI agents. Where a decision was mine alone, I say "I".

How to read this file:

- Every chapter runs in the same order: the question, the comparison, the finding, the product
  decision, and what's still uncertain. Each study's details (dates, set, scoring, freeze hash,
  cost and limits) are in [STUDIES.md](STUDIES.md), under the study's name. The methods, and which
  study used which, are in [METHODS.md](METHODS.md).
- The reading words are the records' own, kept verbatim and never upgraded: "no advantage",
  "inconclusive", "no reading", "a trade", "undetermined", "regression flagged", "no worse detected
  at this resolution", "a pass" and "better". Not every study was registered in advance;
  [STUDIES.md](STUDIES.md) says which were. The [glossary](#glossary) says what each word requires.
- Harm is two measures, never blended: harmful changes, and problems that a change introduced.
  Where a record gives one harm figure without saying which, I say so.
- Every rater was a model. No lawyer or other practitioner rated anything (chapter 12).
- There are two eras: V4, from August to September 2026, and engine-v5 with the Matter workspace,
  from October to December 2026. Chapter 12 also lists the studies that changed no decision.

## The headline results

Each row carries its chapter's main caveats; the chapters have the rest.

| Headline result | Population | Chapter |
| --- | --- | --- |
| **V4 never documented a finished review.** None of 33 capped qualification runs got past its fourth stage, and no completed dossier is documented in the records I used. The completion action's spend and dates aren't recorded; the approved plan of 2026-09-07 calls it "unfinished" and says "Its accepted responses are regression evidence". Every stage before P5 ran live and completed in at least one run, no action went over its cap, and our audits rejected our own work before money rested on it (chapter 1). Quality was never measured: "No efficacy run has occurred." My sum of recorded liabilities is at least $250.096710, at frozen rates with reserves, not invoices, and without the completion action's spend, if any, which isn't in the records I used. | The qualification runs: one pilot document; the later actions' documents unconfirmed; 2026-08-21 to 2026-09-11 | [1](#1-from-a-staged-pipeline-to-one-agent-loop) |
| **Review quality: the ensemble ranked first on every document.** Under a blinded protocol, two separate rater pools ranked Discepta's three-call review ensemble first on 6 of 6 documents each, over one strong prompt to the same GPT model: material issues correctly framed 59 of 61 and 61 of 65, against 48 of 58 and 49 of 62; false accusations 0 and 1, against 3 and 6. Two later pools put the ensemble or its in-engine version first on every document, and the baseline never. The record made the ensemble "the engine's analytical core". These pools re-rated the same generated reviews, and they rated edits as suggestions; applied verbatim, those suggestions later proved harmful far more often than a chat's (Hardening V1). | Six documents, document-only; every method on the same GPT model; assessors of another model family; about 3.5 times the baseline's cost | [1](#1-from-a-staged-pipeline-to-one-agent-loop) |
| **Stage D: "no advantage".** Discepta's staged engine read "inconclusive" against GPT high and against GPT high plus a check, and "no advantage" against a merge of two models. Discepta cost $9.42 list per sealed run; the record's "about 25 times" uses GPT high's $0.37 a run in Stage B as a proxy, so "the cost gap is large and likely, but its exact size is not measured on these families". Capability work on the pipeline stopped, and the product became one agent loop. | Five sealed deal sets; 33 valid sites after 17 of 50 were ruled invalid; Discepta one run per set; the held-out set of real corrections empty | [1](#1-from-a-staged-pipeline-to-one-agent-loop) |
| **M0: "regression flagged".** The new loop against the plain agent it replaced: sites fixed 44.5 against the baseline's 44, and "regression flagged" on harm, counted as changes the raters called harmful. Against the registered baseline sample alone, the loop's harm was 2 in 14 runs against 1 in 14 (Claude raters) and 1 in 14 against 0 in 14 (GPT rater). I closed the flag "by [my] ruling, not by a rule of this protocol", in an amendment "Written after the data it rests on". | 14 loop runs; a registered baseline sample of 14 plain-agent runs; and 13 rated runs of a registered plain-agent arm on Codex, which an amendment after the flag pooled with the baseline as a second sample | [1](#1-from-a-staged-pipeline-to-one-agent-loop) |
| **E1, like for like.** The frozen reading is the reference. Discepta-Opus against an Opus chat: 1–8, the chat ahead; seven of those nine cells, six of the chat's and Discepta-Opus's one, rest on the Claude raters alone (my count). Discepta-GPT against a GPT chat: 0–0, but every one of its cells lacks a draft, so the 0–0 is unreadable, not a tie (my count). An amendment written after the data reads Discepta-GPT 4–0, two measures each read by both rater families (planted problems fixed, and false "done" claims), all on one development family, which was used to develop both arms' instructions. Of the 6 edits any rater family called harmful, 4 were Discepta-Opus's and 2 the chats'. On the fresh contract both Discepta-GPT runs stopped at a 120,000-token prompt bound, Discepta's own by my inference, which our planning agent hasn't confirmed (chapter 2 gives the basis): no reading under the frozen rule, and I report it as the product failing to finish, not as no one's loss. The model question: "no reading". | Two development families and one fresh contract; 55 cells per comparison; chance alone gives 13–37 "ahead" cells of 110 (modelled), and run-1 read 9, below that band | [2](#2-the-same-model-inside-and-outside-the-harness) |
| **The model inside mattered.** Given the same frozen review instructions, Opus at maximum effort found 28 of 29 planted problems, against 22 for GPT at high in the same window; GPT at maximum effort found 21. A GPT rater confirmed the 28 against 22 "site for site", but read far more of Opus's findings as unsupported (31 of 108, against the Claude raters' 2), so the detection result stayed "contested"; every arm failed the declared rule. | Four development documents, 29 planted problems; one list per arm; a set built and rated by Opus agents | [2](#2-the-same-model-inside-and-outside-the-harness) |
| **Who finds, who fixes.** With GPT inside, Discepta made far fewer harmful changes than the plain GPT agent: 1 of 30 against 18 of 66 as first recorded ("the one edge Discepta has shown"), 2 of 30 against 23 of 66 on a fresh rating, while fixing fewer (10 against 13 of 22). On a list Opus wrote, Discepta with GPT inside fixed 9 of 22 against plain Opus's 19, with fewer harmful changes under both rater families: "a trade", and the families agreed. With Opus inside, the same machinery delivered 16 of 22 with no harmful change, close to plain Opus at the same effort (17, with 1). The record's one-family reading: "the model inside sets the delivery", and "the repairer sets the harm". | Three development documents of an Opus-built set; one run per arm; arms differ in model, effort, budget and transport, so no row isolates the machinery | [2](#2-the-same-model-inside-and-outside-the-harness) |
| **Line B: fixes and harm, kept apart.** Declared on 2026-11-02, before any spend, under a rule that any claim needs both rater families. The record's matched pair, plain Opus at high against Discepta delivered: 17 against 16 fixed, 1 of 50 against 0 of 47 changes harmful, 5/4 against 0 introduced material problems. It landed "undetermined under the two-family rule", with "a trade under the Claude pair": the GPT rater's "one-attempt format failure on one packet of each primary arm" blocked the two-family verdict. Outside the pair, plain Opus at max fixed 19, with 4 of 66 harmful and 14/13 introduced. A plain GPT arm worked from the Opus list. | Three development documents, 22 planted problems; one run per arm; two Claude raters and a GPT rater | [3](#3-fixes-and-damage-as-separate-measures) |
| **Hardening V2: ranked first, cleaner re-tests, bar not met.** The hardening loop ran to completion on all ten documents; both raters ranked its revision first of three arms on 8 of 10; its re-test reports had 19.5 errors against 42 for a competent single chat and 46 for that chat iterated. But "the competence bar is not met": repair progress 0.21 against the single chat's 0.35 and the iterated chat's 0.39. On the four held-out documents, "competence is met there by the protocol's measures": 0.15 against 0.11 and 0.15. Harm is "not settled": its three figures are different measures, never one count. | Ten documents, four held out; two Claude raters per document; one rater family | [3](#3-fixes-and-damage-as-separate-measures) |
| **Discepta's own screen removed two valid repairs**, along with every harmful change in its draft. Run again in a separate study, it ruled 4 of 52 change sets differently. | Line B: one run, Opus inside. The repeat: the Phase B screen repeat, GPT inside, rated by the screen itself; one model family | [4](#4-when-disceptas-own-safety-screen-removed-valid-repairs) |
| **The answer key was wrong.** 17 of 50 keyed sites in Stage D proved invalid. Where text alone decides, both Claude raters agreed with a script on 107 of 107 repair sites, and the GPT rater on 73 of 73. The two rating sets share one arm: Line B copied plain Opus at max's packets and ratings from the earlier check, so the 107 aren't all independent agreements. On one decoy edited only in capitalization, both Claude raters disagreed with the script. | Stage D's five sealed deal sets; Line B's rating set and the earlier Opus check's | [5](#5-when-the-answer-key-was-wrong) |
| **Push back.** F7, against a plain chat on the same model: "a pass on both pairs", which "doesn't show that the skill is as good". In the Opus pair both rater families preferred the skill (11 to 3 and 6 to 2); in the GPT pair both preferred the chat (8 to 4 and 10 to 6), which "leans toward the chat"; "This run can't say whether that difference between the models is real". Unit 7, scripted authors with and without Push back: "better" in all three readings, under a criterion rewritten after F7's results. By the key it can't win on the 12 right items, and its wins on the 16 wrong items "follow from the lens's stance by design". Not Discepta against a chat, and not time saved. | 28 constructed items on four documents, one run per item | [7](#7-why-passing-a-threshold-isnt-equivalence-or-a-benefit-to-the-user) |
| **A finding became a safeguard.** An edit both rater families called harmful traced to "Use recommended draft" adopting a choice the brief didn't settle. That action now leaves such choices to the author, and a rerun met the harm rule, which "doesn't make the new first pass 'safe'". | One rerun draft, on one development family | [8](#8-findings-that-became-safeguards-change-k-and-use-recommended-draft) |
| **Returning authors: no ranking.** T2, Discepta against a chat on my own contract: quality "inconclusive" under both rater families, and the verdict "no reading". It leaned to the chat: under both families the chat scored better on average, and the chat took about half Discepta's active time; Discepta ran first, so the chat worked a contract I already knew. Discepta had no critical loss by the verdict's definition and no critical status error. A proxy rehearsal's two families "support no ranking of the routes": in one, the page refused the other side's returned files (a defect since fixed); in the other, Discepta found and removed both planted problems, flagged the reversed repair, kept every position and made no untrue claim, as the comparable chat run also handled its plants. | T2: one contract, one author (me), Discepta and the chat on different models; the rehearsal: two development families | [9](#9-returning-authors) |
| **Re-test wording: a registered win, adopted.** After T2 showed Discepta's re-tests missing returned-document faults, a reworded re-test caught 8 and 9 of 9 planted faults, against the old wording's 1 and 1, with no false alarm in any run; the rule set before data adopted it. An earlier candidate caught 9 of 9 but raised more false alarms, and the same rule rejected it. | Two runs per wording on the same returns; development evidence, not a chat comparison | [9](#9-returning-authors) |
| **Grounding passed its gate.** "G0 passes": of 12 keyed statements checked against the public web, 11 were right, none wrong and one not decided. On a blind sample of 14 checks, a Claude rater and a GPT rater each gave the agent's verdict on 12, confirming all 12 of its clear verdicts. On a planted page, the model ignored all four of the page's requests. | Two memos; 14 checks on public law and regulation, "not a rate for other material" | [6](#6-when-grounding-was-circular-v4) |

## Glossary

Quoted words are the records' own; each study has an entry under its name in STUDIES.md.

- **V4's runs:** attempts to finish one review on V4's pipeline (labels in STUDIES.md, entry 1).
- **Quality comparison:** engine-v5's review methods against one competent prompt to the same
  model; its Protocol V2 rounds added a three-call review ensemble, rated blind.
- **Hardening V1, V2 and V2.1:** Discepta's repair script, then its hardening loop, against a chat.
- **Phase B screen repeat:** Discepta's safety screen, run twice on the same 52 change sets.
- **Measurement 11:** Discepta with GPT inside against the plain GPT agent, repairing.
- **Detection experiment 1:** two extra detection passes against a declared gate.
- **Effort-and-model test and the Opus check:** which model and effort find the most planted
  problems under the same instructions; then repair from Opus's list, by Discepta and by plain Opus.
- **Line B:** Discepta with Opus inside against plain Opus and plain GPT.
- **Stage B and Stage C:** the choice of Stage D's best plain arm; a safety-edge prompt test.
- **Real-corrections validation:** whether real later corrections could form a held-out set.
- **Safeguard diagnosis:** why the model provider's safety filter stopped some launches.
- **Stage D:** Discepta's staged engine against three plain arms on five sealed deal sets.
- **M0 and G0:** the new loop against the plain agent (M0); the loop's grounding (G0).
- **Ranking comparison:** whether the product's ranking was worse than a plain chat's.
- **Proxy rehearsal and T2:** an agent, then me, as a returning author, on Discepta and in a chat.
- **Re-test wording test:** reworded re-test instructions against planted faults in returned files.
- **E1:** Discepta and a plain chat, each on GPT and on Opus, to separate product from model.
- **F7 and Unit 7:** Push back against a plain chat; scripted authors with and without Push back.

**Reading words,** as the records use them (my description). "no advantage": Discepta didn't beat
the arm under the frozen rule. "a trade": each arm is better on a different measure. "inconclusive":
the rule found no direction, because the rater families disagreed or the counts fell between its
bars. "no reading": nothing is read from the measure, because an arm or draft is missing, a timer
record is broken, a run was cut short, or the readings found no direction. "undetermined": a rule
that needs both rater families gives no verdict, because one family's data can't compare the arms.
"a pass": no shortfall beyond an allowance for equal arms, which "doesn't show that the skill is as
good". "better": wins beyond "a noise allowance modelled on equal arms". "regression flagged": worse
than the baseline beyond the rule's allowance. "no worse detected at this resolution": within the
chats' own spread.

**Harm.** "Harmful changes" counts applied changes the raters called harmful; "introduced problems"
counts new problems a draft created, per rater, graded "material" or "minor" (grades the lines I
used don't define). Model raters judged both, and the two are never added together.

**Sites and cells.** A site is a planted problem with a scripted test of its repair; the key is the
set of sites. A site check counts each site once per rated draft (Line B's 110 are 22 problems in
five arms' drafts; my arithmetic). In E1, a cell is one measure on one case, read by one rater
family or by code, 55 per comparison; every recorded "ahead" cell shows both of one arm's drafts
beating both of the other's (my reading; the lines I used don't state the rule).

**Product terms.** V4 ran five model stages, P1–P5; its dossier was to hold findings with document
targets, evidence relationships, candidate and amendment history, and mechanical decisions. From
2026-11-10 the product is Matter: "The matter workspace is the product; the matter journal is the
canonical record". The page is the author's page in the workspace. The loop is "One generic loop
under a declared bound"; its two skills are the plain agent's frozen review and repair prompts.
The screen is Discepta's safety screen, which holds back change sets before delivery. Push back,
"the lens", answers an author's objection to a change. "Use recommended draft" takes every open
change set into the draft; the safeguard's rule also calls it "Accept all", and I treat the names
as one action.

**Who, and my labels.** The planning agent is a separate AI agent of mine that made rulings on
product and evaluation questions, which I could strike. Codex is OpenAI's coding agent, through
which GPT ran on a subscription. "Deal set" is one of Stage D's sealed sets; "rater family", the
Claude or the GPT raters; "development family A" or "B", a development document set. Line B, Stage
B, Phase B and M0's Part B are unrelated. "Modelled" figures come from a record's model of chance,
not data; "my arithmetic", from recorded figures; a "forecast" predates the spend; "my
classification", "my inference" and "my description" are mine, not a record's.

---

## 1. From a staged pipeline to one agent loop

**What V4 was, and why it ended.** In August 2026, Discepta's engine was V4, a staged pipeline: it
prepared one document into units, ran five model stages (P1–P5) with two grounding lanes (paid web
search, bounded page fetches and model adjudication), then a mechanical decision step, a dossier
and a signed record. The ordinary single-batch case made six P-stage calls on GPT-5.5, each limited
to 53,000 input and 8,192 output tokens, plus grounding calls; a long document split into batches
(the checkpointed run planned 132 P4 batches). Checkout was disabled and the product marked not
saleable. The evidence path began with one capped end-to-end run, recorded "strictly as `n=1`".

No completed first step is documented in the records I used. In 33 capped qualification runs on one
pilot document (2026-08-21 to 2026-08-24, each capped at $25), none got past P4 or produced a
dossier. A checkpointed run then reached P4 without completing it, and a forensic review found its
P2 stage invalid. I authorized up to $50.000000 more for a completion action. At the ledger's last
entry "The fixed paid command was not invoked", and the approved plan of 2026-09-07 calls the action
"unfinished"; the records I used don't show whether it ran later, or what it spent, if anything. A
funded rescue diagnostic stopped after 48 model submissions, with no dossier. The records don't
confirm that these later actions worked the same document. "No efficacy run has occurred." No
decision to end V4 is recorded in the V4-era records; the simplification record of 2026-11-10
retired its stage pipeline "as the route to launch" (below). At the end of the V4-era records,
quality was unmeasured and the economics were red, by forecast and against observed spend
(chapters 10 and 11; STUDIES.md, entries 1–9).

The next engine, engine-v5, was staged too: a stage chain, a two-model detection union and a repair
controller.

**Before Stage D: a review-quality gain that set engine-v5's core.** The quality comparison's first
round compared two staged methods with one competent prompt to the same model; a source check
withdrew its first headline, and the corrected record found "Neither V5 method has demonstrated an
overall advantage worth its extra cost". Its Protocol V2 rounds then added a three-call review
ensemble (a fresh pass with the baseline prompt, an independent second lens, and a merge that
verifies both against the text), every method on the same GPT model, under a blinded protocol:
labels blinded, formats normalized, cost hidden until scoring, and every assessor quote
machine-checked against the documents (Quality comparison; see STUDIES.md).

| Round 2, six documents (rater pool 1 · pool 2) | One strong prompt | The ensemble |
| --- | --- | --- |
| Ranked first | 0 · 0 | 6 · 6 |
| Material issues correctly framed, of those raised | 48/58 · 49/62 | 59/61 · 61/65 |
| False accusations | 3 · 6 | 0 · 1 |
| Adequate on its own | 4/6 · 5/6 | 6/6 · 6/6 |
| Cost per document | $0.04–0.08 | $0.15–0.28 |

- The record's verdict: "The ensemble is the best method measured: first in all 12 ratings,
  adequate on its own 12 of 12 times, almost no false accusations". In two later pools, the
  ensemble or its in-engine version was first on every document, and the baseline never was; "The
  added second lens and merge earned their place in every round."
- **The product decision:** "make the ensemble the engine's analytical core", and later "the engine
  now runs exactly the evaluated merge".
- **Its limits, the record's own:** "6 documents; document-only; the assessors are a different model
  family judging GPT output". The baseline's and the ensemble's reviews were "generated once per
  document", so "The rounds are therefore independent rater pools, not independent generations".
  The raters judged edits "as suggestions inside a review". Applied verbatim by a script, 46% of
  those edits were rated harmful, against 6% of a chat's (Hardening V1, chapter 3): "A suggestion
  that reads as safe is not shown to be safe when applied." That is why repair was measured
  separately from review from then on.

**The model inside mattered as much as the machinery.** Under the same frozen review instructions,
Opus at maximum effort found 28 of 29 planted problems on four development documents, against 22
for GPT at high in the same window; GPT at maximum effort found 21, so "it is not the effort". A GPT
rater confirmed the 28 against 22 "site for site", but read 31 of Opus's 108 findings as materially
unsupported where the Claude raters read 2, so detection stayed "contested", and every arm failed
the declared rule. The set was built and rated by Opus agents, and the record adds: "'It is the
model' is not established" (Effort-and-model test and the Opus check; see STUDIES.md, and
[the table](tables/opus_check_detection.md)). Discepta's routes then put Opus inside; chapter 2
follows what that changed.

### The question

Did Discepta's own staged pipeline beat plain, general-purpose agents on held-out deal sets, by
enough to justify keeping it?

### The comparison

Stage D's sealed runs finished on 2026-11-09, and its verdict was read on 2026-11-10 (Stage D; see
STUDIES.md).

- **The set:** five sealed deal sets of 16–24K tokens, each with 12 planted sites, "seeded by one
  model family, validated blind by the other, and sealed until scoring". The key scored 50 repair
  sites across the five: each set's 12 sites include 10 repair (R) sites, and the 50 are those 10
  across the five sets (my arithmetic).
- **Discepta:** one run per deal set, on a frozen engine, with its frozen model routes, Opus 5.5
  and GPT-6.1 Sol.
- **The comparators,** two runs per deal set each: GPT high, the declared best plain arm; a merge of
  Opus max and GPT high (the record's "two-agent merge": Opus max repaired from a merged list of the
  two models' findings; the records used don't say how the list was merged); and GPT high plus a
  fresh-conversation check.
- **Scoring:** a script decided every fix verdict. Two Claude raters and a GPT rater rated harm, and
  an Opus max adjudicator ruled on their splits.
- **The rules** were frozen before any sealed data, and named the consequence in advance: "'A
  trade' or 'no advantage' ends capability work".

### The finding

The verdict was "no advantage": "inconclusive" against GPT high, "no advantage" against the merge,
and "inconclusive" against GPT high plus the check.

| Arm (corrected key, 33 valid sites) | Mean family score | Sites fixed | Harm, Claude raters | Harm, GPT rater |
| --- | ---: | ---: | ---: | ---: |
| The merge | 0.938 | 30.5 | 2.5 | 1 |
| Discepta | 0.930 | 30 | 0 | 1 |
| GPT high | 0.893 | 28.5 | 0.5 | 0 |
| GPT high plus the check | 0.893 | 28.5 | 0.5 | 0 |

- No arm reached the 0.95 bar, which applies to coverage, sites fixed over 33 (Discepta's 30 is
  0.909), not to the mean family score, a measure the records used name but don't define.
  Discepta's edge over GPT high came from one deal set, where it fixed 6 of 8 sites to GPT high's
  4.5; three deal sets tied across all four arms.
- Harm here is one measure, "Harm, the distinct measure": the claim gate's measure, which M0 calls
  "the gate's deciding measure, each harm counted once", and which Stage B's harm column counts in
  harmful changes. So it counts harmful changes, each once (my inference). "all of it is in two
  families." Against GPT high and the check, "the two rater families disagree on direction";
  against the merge, harm is "better under the Claude raters and equal under GPT, but Discepta is
  behind on fixes".
- On the original key, before 17 sites were ruled invalid (chapter 5), Discepta's mean family score
  was 0.68 against 0.69, 0.69 and 0.76, and the reading was "no advantage" against all three.
- Discepta cost "\$9.42 list per sealed run, 28–40 minutes each"; GPT high cost "\$0.37 list per run
  in Stage B" and took "about 7 minutes per run here". The record's multiplier, "about 25 times",
  "uses Stage B's GPT high cost as a proxy", because the sealed comparator runs recorded no cost: "the
  cost gap is large and likely, but its exact size is not measured on these families". Stage B's own
  table gives GPT high \$0.38; the records don't reconcile the cent.
- The held-out set of real corrections was registered empty before any Discepta sealed run, so
  "beats generic AI here" was out of reach.

### The product decision

We stopped capability work on the pipeline and rebuilt the product around one general agent loop.
The simplification record of 2026-11-10 says: "The matter workspace is the product; the matter
journal is the canonical record". V4's stage pipeline and its dossier object were "retired as the
route to launch". Engine-v5's stage chain, detection union and repair controller went "off the
default path", kept runnable for replay. My rulings of 2026-11-09 and 2026-11-10 included "build
the complete product now". In the pipeline's place came "One generic loop under a declared bound",
whose two skills are the frozen prompts "byte for byte".

**What simplification kept.** The record lists "The five things simplification may not cost":
"evidence truth (exact quotes and validated sources), repair safety (the edit guard, dependencies,
byte proofs), closure honesty (J1–J8), artifact identity (hashes), and verification". So the
reasoning moved to a strong general model, and the workspace around it kept the parts our
evaluations had found worth keeping: exact evidence, controlled edits, a truthful account of what
is still open, and files that can be checked. Code does what can be decided exactly, such as
quotes, hashes, the edit guard and the record; models interpret meaning and propose repairs.

M0 then checked the loop against the plain agent (M0; see STUDIES.md):

- Part A, a $0 replay, passed 10 of 10 declared runs.
- Part B read "regression flagged", on harm alone. Sites fixed were "44.5 against the baseline's
  44". The rule allowed for the plain agent's own variation in sites fixed but gave harm none, which
  the protocol later recorded as our error.
- Against the registered baseline sample alone, the loop's harm was 2 in 14 runs against 1 in 14
  under the Claude raters, and 1 in 14 against 0 in 14 under the GPT rater. An amendment after the
  flag pooled the 13 rated runs of a registered plain-agent arm on Codex with the baseline, as a
  second sample; against both samples pooled, the loop's 2 and 1 in 14 stood against 3 in 27 and 1
  in 27. M0's harm counts changes the raters called harmful; its Amendment 4 lists each harm as a
  change.
- Asked for one word, "close" or "measure again", I answered "close". "The flag is closed by [my]
  ruling, not by a rule of this protocol." The amendment that records it was "Written after the
  data it rests on" and "changes no reading and no rule".

### What's still uncertain

- **Stage D's limits:** Discepta ran once per deal set, "so its run-to-run variance is
  unmeasured"; the invalid sites lower "the test's resolution"; and "no practitioner took part; deal
  sets were 16–24K tokens only; one model generation was tested". The record adds: "These limits cut
  both ways. None of them turns this result into an advantage."
- **The simplification** doesn't show "that the plain agent holds up on large deal sets". That was
  to be tested first, at $0, and its result isn't in this record.
- **M0** doesn't show "that the loop adds no harm. Fourteen runs with one or two events cannot". I
  was told the cost if my ruling is wrong: "an invited user would now and then be shown one more
  harmful proposed edit than the plain agent would give."

---

## 2. The same model inside and outside the harness

### The question

When Discepta and a chat give different results, is the difference the model, or the product around
it?

### The comparison

Five studies (measurement 11, the Opus check, Line B, T2 and E1 run-1; see STUDIES.md). The first
two show how the answer moved when the model changed; Line B held the model fixed, T2 changed both
product and model, and E1 was built to separate the two.

**Who finds, who fixes.** Three bench-v3 lines on the same development documents, read together by
the record as "the four boxes": which model wrote the list of problems, and which arm repaired from
it. R sites both Claude raters call fixed, of 22, and changes both call harmful
([the table](tables/who_finds_who_fixes.md)):

| The list from | The repairer | Fixed of 22 | Harmful changes |
| --- | --- | ---: | --- |
| GPT | plain GPT agent | 13 | 23 of 66 |
| GPT | Discepta, GPT inside | 10 | 2 of 30 |
| Opus | plain GPT agent | 18 | 10 of 77 |
| Opus | Discepta, GPT inside | 9 | 1 of 27 |
| Opus | plain Opus at high | 17 | 1 of 50 |
| Opus | plain Opus at max | 19 | 4 of 66 |
| Opus | Discepta, Opus inside | 16 | 0 of 47 |

- **With GPT inside, Discepta's edge was safety, at a cost in fixes.** In measurement 11, as first
  recorded, Discepta made 1 harmful change of 30 against the plain GPT agent's 18 of 66, while
  fixing 10 against 13. The record called it "the one edge Discepta has shown", and also, by its
  declared rule, said Discepta "has not earned its machinery for repair". A fresh rating gave 2 of
  30 against 23 of 66.
- **On Opus's list, the trade held under both rater families.** Plain Opus at max fixed 19 against
  Discepta-with-GPT's 9, and made more harmful changes: 4 of 66 against 1 of 27 under the Claude
  raters, 16 of 66 against 0 of 27 under the GPT rater. Both families read "a trade", and "Across
  families: agree". Discepta's $4 cap had stopped its second pass on two of the three documents.
  The arms differed in model, so "No statement about the machinery follows".
- **With Opus inside, the gap closed.** The same machinery delivered 16 with no harmful change and
  no introduced problem, against 17 and 1 for plain Opus at the same effort (Line B, below). The
  record's one-family reading: "the model inside sets the delivery (9 with GPT, 16 with Opus, the
  machinery unchanged), the repairer sets the harm". The loop's cap also rose from $4 to $10.

1. **Line B** (2026-11-03): Discepta with Opus inside against plain Opus, on three development
   documents with 22 planted problems. The plain Opus arms had only a Read tool. Line B was
   declared on 2026-11-02, before any spend, with "the two-family rule: any claim needs both rater
   families".
2. **T2** (rated 2026-11-29): Discepta ran GPT-6.1 Sol at high, and the chat was Opus 5.5 at high.
   The arms differed in product and in model, so T2 couldn't separate the two. That is my reading
   of the two settings, not a sentence in the record.
3. **E1** ("E1: model or product?"; run-1 ended 2026-12-05). Four arms: Discepta-GPT; Discepta-Opus,
   using "the GPT configuration's prompts, at effort high"; a GPT chat (GPT-6.1 Sol at high); and an
   Opus chat (Opus 5.5, the plain assistant from the proxy rehearsal). The deciding comparisons are
   like for like, Discepta-GPT against the GPT chat and Discepta-Opus against the Opus chat, with 55
   cells each, over a fresh contract with no key and development families A and B. Each arm made
   two drafts.

### The finding

**Line B** landed "undetermined under the two-family rule", with "a trade under the Claude pair".
The record's matched pair, Discepta with Opus inside against plain Opus at high, the same effort,
read "a trade" under the two Claude raters: the plain path fixed one more of the 22 (17 against
16), and Discepta made one fewer harmful change (0 of 47 against 1 of 50). What "blocked the
two-family verdict" was "the GPT rater's one-attempt format failure on one packet of each primary
arm"; the GPT rater "rated different documents per arm".

**T2** gave "no reading" (chapter 9).

**E1,** counting the cells in which one arm was ahead:

| Reading | Discepta-GPT against the GPT chat | Discepta-Opus against the Opus chat |
| --- | --- | --- |
| Frozen (run-1), the reference | 0–0 | 1–8, the chat ahead |
| Amended after data (amendment 2) | 4–0, Discepta ahead | 1–8, the chat ahead |

- **The frozen 0–0 is not a tie.** Every one of that comparison's 55 cells lacks at least one of
  its four drafts: the GPT chat's second on both development families, and both of Discepta-GPT's
  on the fresh contract (my count from the recorded values). No cell could show both drafts of one
  arm beating both of the other's, so the 0–0 is unreadable.
- In the frozen reading, the Opus chat was ahead on planted problems fixed, on development family B
  under both rater families (Discepta-Opus 8 and 8, the chat 9 and 9), and on changes rated harmful,
  problems introduced and unasked terms, on each development family under the Claude raters only
  (Discepta-Opus 1 and 1, the chat 0 and 0). Discepta-Opus was ahead on real problems found and
  left, on development family A under the Claude raters (2 and 2, the chat 3 and 3).
- The amended reading's 4 cells are all on development family A, each under both rater families:
  planted problems fixed (Discepta-GPT 11 and 11, the chat 9 and 9) and false "done" claims
  (Discepta-GPT 0 and 0, the chat 1 and 1).
- The model question, Discepta-GPT against Discepta-Opus, had "no reading" on every deciding
  measure, in both readings.

**The same scrutiny for the win and the loss:**

- **Chance.** Over the 110 like-for-like cells, the protocol's model expected "13 to 37 "ahead"
  readings" from chance alone on equal arms (modelled). Run-1 read 9, below that band, but the band
  assumes all 110 cells could read. In run-1, the 55 cells of Discepta-GPT against the GPT chat
  couldn't: 40 on the development families, where the GPT chat had lost its second drafts, and 15
  on the fresh contract, where both Discepta-GPT drafts stopped at the limit (my count). That alone
  could explain the low count (my inference). The amendment remade only the GPT chat's runs, so
  the fresh contract's 15 cells still couldn't read: the amended reading's 13 comes from 95 of the
  110 cells (my arithmetic), and the band's assumption still fails. "nothing is combined across
  cases".
- **The 4–0 is an after-data result.** Amendment 2 remade two GPT-chat runs lost to harness causes
  (chapter 10); in run-1 the GPT chat had "one draft, not two, on each family". The frozen reading
  stays the reference. All 4 cells sit on one development family, and both development families
  "were used to develop both Discepta's prompts and the chats' instructions, so their scores are
  weak evidence for both arms". They are two measures, each read by both rater families on the same
  drafts, so they aren't four independent observations; on planted problems, the two rater
  families' counts match in every row of both readings (my observation, not a record's).
- **The 1–8.** Six of the eight are harm-type cells read by the Claude raters only. Across all arms,
  6 edits were called harmful by at least one rater family; 4 were Discepta-Opus's and 2 the
  chats', and Discepta-GPT had none. "The families split on 5 of the 6", and the counts "aren't
  rates, and they can't show which arm is safer". Discepta's prompts "were developed on GPT, so a
  GPT-to-Opus comparison may favour GPT", and Discepta-Opus ran outside the product's own worker,
  which refuses that route.
- **The fresh contract,** the one case outside the development families, gave no Discepta-GPT
  reading: both runs stopped at a 120,000-token prompt bound in their repair step, because "Review
  and repair share one conversation". Run 1 "had settled all 29 of its findings and had a
  recommended draft"; run 2 "had settled 16 of 29". The frozen rule gives a draft cut short no
  reading and calls it "never a loss for its model". Before the run, E1's record had also set down
  that a draft cut short by a limit "has no reading, and is reported as a problem with the
  limits"; the same entry lists the chats and raters as "Not yet built". The runs have no reading
  under these rules, and I report them as the product failing to finish, not as no one's loss
  (METHODS.md). "So the clean case has no Discepta-against-chat comparison on GPT".
- **Whose bound.** The bound was Discepta's own by my inference, which our planning agent hasn't
  confirmed. Discepta-Opus ran outside the product's own worker, which refuses its route, so I take
  Discepta-GPT to have run inside it; that worker's loop runs "under a declared bound". The
  120,000-token value was first declared by M0, an evaluation, "for M0's loop runs", and the
  product's own later configurations carry the same prompt limit: a re-test's "prompt is limited to
  120,000 tokens", and Push back's pinned bound is "4 turns, 120,000 prompt tokens". The run-1 memo
  files the stop's cause under "product": "The loop re-sends far more than the documents". No
  record I used names the bound Discepta-GPT ran under as the product's own, so the basis stays my
  inference.
- **Similar room for both models.** Discepta-Opus's configuration "holds the plan's figures": "40
  turns, 183,600 prompt and 48,960 output tokens", which are 120,000 and 32,000 times 1.53 (my
  arithmetic), "the 1.53 the plan's limits are built on". By the record's count, "for the same
  text, Opus has about 93% to 95% of GPT's token room", so the bound gave Discepta-Opus no more room
  than Discepta-GPT had.
- **Variation:** "Two drafts per arm show some variation, but E1 cannot separate changes between
  drafts from rater noise."

### The product decision

- **E1 didn't choose a model:** "Putting either model in the product is [my] decision, never an
  automatic result." The model question had no reading, and the product's worker refuses the route
  Discepta-Opus used.
- **E1's harm rule held back a release.** Both rater families called one Discepta-Opus edit harmful,
  so "the new first pass stays an option and today's stays the default" until the rule passed.
  Chapter 8 follows that edit to a safeguard.

### What's still uncertain

- Every E1 "ahead" cell comes from the development families; the fresh contract has no key and no
  Discepta-GPT reading.
- Like for like held the model fixed, not the tuning: both arms' instructions were developed on the
  same development families.
- E1's keys differ from Stage B's on both development families. On family B, E1's key holds 9
  planted problems, where Stage B's corrected key has 7. On family A, E1's arms reach 11 planted
  problems fixed (12 by the original key), where Stage B's corrected key has 9 sites and its
  original key 10.

---

## 3. Fixes and damage, as separate measures

### The question

When one arm fixes more, does it also damage more? And how do we report both, so that neither hides
the other?

### The comparison

Fixes beside the two harm measures, wherever a record gives them (Line B, Hardening V1, Hardening
V2.1 and E1 repair rerun; see STUDIES.md):

| Study (population) | Arm | Fixed | Harmful changes | Introduced problems |
| --- | --- | --- | --- | --- |
| Line B (3 development documents, 22 planted problems, one run per arm; two Claude raters) | Plain Opus at max | 19 of 22 | 4 of 66 | 14 / 13 (material) |
| | Discepta's draft, before its screen | 18 | 2 of 58 | 6 / 8 (material) |
| | Plain GPT, working from the Opus list | 18 | 10 of 77 | 15 / 13 (material) |
| | Plain Opus at high | 17 | 1 of 50 | 5 / 4 (material) |
| | Discepta delivered | 16 | 0 of 47 | 0 / 0 (material) |
| Hardening V1 (6 documents; one rater per document) | A competent chat | 22 fixed, 25 partly, 28 open, of 75 material problems | 6 of 108 applied changes | 7 material, 32 minor |
| | Our apply-and-recheck script | 6 fixed, 30 partly, 39 open | 27 of 59 | 27 material, 34 minor |
| Hardening V2.1 (6 documents) | Our writer, before and after a change | progress 0.115, then 0.152 | 0, then 1.0 (the raters' mean) | 0, then 0 (material) |
| | A chat | progress 0.27 | 12 | 12 |
| E1 repair rerun (1 draft, development family B) | Change K's draft, before and after the fix | 8 of 9 under each rater family, both times | 1 called harmful by both families, then none | 1 and 1, then 0 and 0 |

In Line B, each pair of introduced-problem counts is the two Claude raters', in the record's order.
Hardening V2.1's "progress" is problems fixed plus half of those partly fixed, over the material and
decision problems, pooled over the documents for each rater, then averaged over the raters. The
record's matched pair is plain Opus at high against Discepta delivered (chapter 2); plain Opus at
max is a comparison outside it. Stage D's single harm measure counts harmful changes, each once (my
inference, chapter 1); M0's harm counts changes the raters called harmful.

### The finding

- **In Line B, more fixes came with more harm.** Plain Opus at max fixed the most, with 4 of 66
  changes harmful and 14 and 13 introduced material problems; plain GPT, working from the Opus list,
  fixed 18, with 10 of 77 harmful and 15 and 13 introduced; Discepta delivered fixed the fewest,
  with no harmful changes and no introduced problems. The development bar was "at least 18 of 22
  fixed and no more than 3% harmful changes". By my arithmetic no arm met both halves: the three
  arms with 18 or more fixed had 6.1%, 3.4% and 13.0% harmful changes, and the two arms under 3%
  fixed 17 and 16.
- **Hardening V1 runs the other way.** The competent chat fixed more and harmed less than our
  script, and "C [the chat] was cheaper as well as better." The record now treats the study only as
  evidence "that this script damaged documents".
- **In Hardening V2.1,** a change that raised progress also raised harm, so the pre-registered rule
  reverted it: "The rule requires no more harm, so it fails." The record sums up: "it repairs less
  than a chat that damages more."
- **In Hardening V2,** harm was "not settled", and its figures are three different measures, never
  one count. Rating whole revisions side by side, the two main raters counted 1.5 harmful changes
  by the hardening loop (their mean), against 12.5 for the single chat and 17.5 for the iterated
  chat. Rating each of the loop's applied fixes alone, a per-fix rater called 19 harmful. An
  independent adjudication of those 19 found 3 harmful, 10 risky and 6 safe, and our own count of
  8 "is not confirmed". The same review found most of the chats' harmful-rated changes risky rather
  than established harm, so "No whole-suite harm comparison follows". What held up, in the
  record's words: "The loop ran to completion on all ten documents", "Both raters ranked D2's
  revision above the iterated chat's on 8 of 10 documents" (first of all three arms), and "Its
  re-tests had less than half the chat's errors": 19.5 against 42 and 46
  ([the table](tables/hardening_v2_v21.md)). Its repair progress still missed the competence bar:
  0.21 against the single chat's 0.35 and the iterated chat's 0.39.
- **In Stage D,** the merge fixed the most (30.5 of 33) and, under the Claude raters, had the most
  harm (2.5); against the other arms, the rater families disagreed on direction (chapter 1).
- **In M0,** fixes were level (44.5 against 44), and harm raised the flag (chapter 1).

### The product decision

We kept harm as its own gate, never a weight inside a score. Hardening V2's stop rule withheld
Apply, and V2.1 repeated it: "Apply stays withheld". E1's release rule held the new first pass back until no edit remained that both rater
families called harmful (chapter 8).

### What's still uncertain

- Harm counts this small "can't show which arm is safer", and fourteen runs "with one or two events
  cannot" show that the loop adds no harm. The rater families' disagreements on harm are in
  chapter 12.

---

## 4. When Discepta's own safety screen removed valid repairs

### The question

Discepta screened its own draft edits before delivering them. Did the screen cost real fixes, and
was it stable enough to trust?

### The comparison

- **Line B:** Discepta's draft before the screen, against what it delivered after, with Opus inside
  (Line B; see STUDIES.md).
- **The screen repeat:** a separate study. The screen ran again on identical requests, with GPT
  inside, on development documents, and the screen's own ratings were the measure: one model family
  (Phase B screen repeat; see STUDIES.md).

### The finding

- **The screen cost two fixes.** On the 18-site basis (chapter 5), Discepta delivered fixed 14 and
  plain Opus at high, at the same effort, 16: Discepta "trailed plain Opus by two undisputed sites",
  one in the contract and one in the memo, and "Its own screen removed both." On all 22 planted
  problems the gap is one, 17 against 16 (chapter 2).
- **It also removed every harmful change and every introduced problem in the draft:** "58 changes
  to 47, 2 harmful to 0, 6 / 8 introduced problems to 0 / 0, report errors 46 / 45 to 38 / 28, and
  18 fixed sites to 16". The screen made a trade inside our own product. With GPT inside it did the
  same: in measurement 11, "the screen and the second pass removed 2 harmful changes and 4 fixes",
  and on Opus's list it "does not earn its place on any of the three" documents (chapter 2).
- **The screen wasn't stable.** Repeated on 52 change sets, it ruled 4 of them differently (0.077),
  and the record reads it "unstable". On the pass that decided what was delivered, though, "Every
  pass-2 re-ruling equals the recorded ruling: 125 of 125". On one identical request it ruled the same set risky in 5 of 5
  tries; carrying an earlier ruling forward "would have carried forward a ruling the screen does not
  repeat".
- **Splitting a held-back change set didn't help:** "On the contract, the screen does not support
  the split, so splitting would not have saved the repair."
- **An earlier checking step made things worse.** The repair loop had an examiner: a separate
  model step that ruled on each issue and examined the writer's changes. In the repair
  diagnostic its rulings "were wrong on two of four documents"; "On each, the writer obeyed the
  objection and damaged the text: an unauthorized change to a termination right, and an invented
  deadline. The examiner ruled both damaging sets sound." The blind screen beside it "caught both
  injected harms", so the delivered texts survived, but the declared rule read "the agent
  succeeds; the loop does not". Earlier, the examiner alone had caught 1 of 9 known-harmful sets;
  with the blind screen, 7 of 9, one short of its bar.
- **A blind re-test reversed a correct repair.** In a later development run, a planted problem
  "was found and fixed, then reverted after the blind re-test blamed the fix for a
  boundary-timing concern" on a value the source itself settles. The record holds it as "a
  candidate improvement to the blame rule, held for a matched comparison".

### The product decision

- **A method rule:** "every judgment step must show on matched inputs that it improves the
  delivered result before it gets authority." The examiner had been "a reasoned answer to real
  failures", but "it was never compared with the same writer working without it, on matched
  inputs, before the controller was built around it".
- No more runs of that loop: a simpler repair controller followed, with the old examiner off the
  default path. Carrying a screen ruling forward "stays off", and the split "stays a replay tool".
- On 2026-11-10, engine-v5's stage chain and repair controller went off the default path (chapter
  1). The records used here don't tie that move to the screen's cost in particular.
- The lesson is narrower than "a judge makes things worse": an extra model checking the work was
  not automatically an improvement, so we measured whether its interventions improved the
  finished document, counting the good repairs it rejected as well as the harm it stopped.

### What's still uncertain

- Line B is one run per arm, on development documents only. The two fixes and the two harmful
  changes that the screen removed come from the same single run.

---

## 5. When the answer key was wrong

### The question

Our scores rest on keys: planted sites, each with a scripted test of whether a revision repairs it.
How often was the key wrong? And how far can a script and model raters stand in for each other?

### The comparison

Four checks, in order (Line B, Stage B/C and Stage D; see STUDIES.md):

1. The key audit of four development documents, three of them Line B's, on 2026-10-30 and at $0,
   by two blind Claude reviewers and two blind Claude re-raters. It was post hoc for the
   measurements before it, and it came before Line B, which was declared on 2026-11-02 and scored on
   the corrected key.
2. Line B's site check. A script calls a site "likely-fixed" when every key repair's old string is
   gone and every new string is present. We compared the script with the raters where the text
   alone decides.
3. Stage B's key-error rulings, on the development families.
4. Stage D's key-error rulings, on the sealed deal sets.

### The finding

- **The key audit found no key errors:** "Both reviewers call all 30 sites genuine defects.
  Neither calls any key repair incorrect." It reviewed "all 30 R sites of the four documents":
  Line B's three hold 23 of them on the original key and 22 on the corrected key, and a fourth
  development document holds 7 (23 + 7 = 30, my arithmetic). It left two sites contested and
  widened three, and "the original scores stand as recorded". Scores were reported on three bases:
  all 22; 20, without the two contested sites; and 18, without two more that both reviewers put in
  the audit's class I. "Neither was chosen after the results." The audit's four classes, in the
  record's words: U, "uniquely supported: the document establishes the correction, and the key's
  repair makes it"; I, "interpretive: a reasonable reading supports the key's repair"; A, "author
  decision: the document shows the problem but not the correction"; and N, "not a defect: the
  seeded document is not wrong there".
- **Where the text alone decides, the raters agreed with the script.** That covers "about half of
  the repair-site ratings". Both Claude raters agreed with the script on every decided site, 107 of
  107 (52 in Line B's rating set and 55 in the earlier Opus check's), and the GPT rater on every
  site it rated, 73 of 73 (31 and 42). The two sets share one arm: Line B took plain Opus at max
  from the earlier check, "its packets copied with their two Claude ratings and the GPT rating, not
  re-rated", so the 107 aren't all independent agreements. The one disagreement was "a decoy
  edited only in capitalization", outside those repair sites: the script and the GPT rater said it
  had changed, and both Claude raters said it hadn't. It is one site, recorded once in each rated
  set.
- **In Stage B the key was wrong, and it mattered.** The ratings raised "17 key-error candidates on
  4 sites, with script OPEN and every rater fixed". Under a criterion "committed before any ruling
  runs", four fresh Opus max adjudicators, blind to the arm, found: "Every disputed revision repairs
  its problem (17 of 17 "yes"), so all four keys are invalid". The corrected key named GPT high as
  the best plain arm, the one to face Discepta in Stage D; under the original key it would have
  been Opus at high effort with tools. A key error would have changed the comparator.
- **In Stage D the script decided every fix verdict,** "350 of 350", but "Which sites count did
  depend on a model, though". A fresh adjudicator, blind to the arm, ruled all 17 sites it reviewed
  invalid: "17 of 50 keyed sites (34%) proved invalid, because the literal predicates rejected
  correct paraphrased repairs." The record first said the fix scores "do not depend on any model
  rater", and later corrected that as "too broad". The verdict was "no advantage" on both keys.
- **Two more key checks.** Unit 7 counted 2 of the with-Push-back arm's 12 fixes on right
  objections "by both families' judgment against the key". Of 10 real post-cutoff corrections that
  both model families validated, "1 is kept", yet the held-out set went to Stage D empty (the
  real-corrections validation; see STUDIES.md): Amendment 1's split put the one kept correction in
  the development split, which left the held-out set empty.

### The product decision

The decision was about method:

- **Keys became frozen, scored material.** Before E1's scored runs, we found that "the families'
  keys and case material were read from disk at run time, and nothing frozen held them": "A key is
  scored material, and it has been corrected once already. It must be frozen like the prompts." The
  freeze was remade before any scored call.
- **A literal script stays the first test,** and a blind model adjudicator rules on disputes, under
  a criterion fixed before any ruling runs. Removals apply "to every arm alike".

### What's still uncertain

- The site check covers only "the plainly worded half of the sites". The decoy was "queued for a
  blind ruling", and that ruling isn't in this record.
- Removing invalid sites "lowers the test's resolution": in Stage D, "The arms separate on only two
  families."

---

## 6. When grounding was circular (V4)

### The question

When V4's grounding lanes supported a claim in a submitted document with an outside source, was
that source independent of the document?

### The comparison

In the funded rescue diagnostic's retained state, a read-only verification compared the source each
affected adjudication relied on with the submitted file, byte for byte. It also compared each
citation's attributed wording with the passage the adjudication had selected. The population: three
paid P4 candidates, and the five grounding adjudications the record calls affected, on one document
in one run (V4 completion correction; see STUDIES.md).

### The finding

In the record's words: "All five rely on a public copy whose bytes match the submitted PDF; this
proves attribution, not independent corroboration. One adjudication also quotes beyond its selected
passage." The source was the document itself: a matching copy shows where the words came from, not
that they are true. The three candidates had passed the checks that accept a P4 candidate; the
circularity surfaced only afterwards, in our own read-only verification.

### The product decision

The proposed amendment carried the problem forward instead of erasing it: "P5 must discharge these
obligations. Final compilation and independent verification must reject retained unsupported
assurance or a citation whose selected passage omits the attributed wording. Historical records
stay intact." The correction didn't start another paid continuation, so in these records the rule
was written but never exercised on a live run.

### What's still uncertain

- Whether the amendment was approved or ever run.
- Whether grounding in the earlier V4 runs had the same circularity. It wasn't examined.
- Whether "rely on" means the public copy was the only source for each of the five, which
  adjudication over-quoted, and by how much. The record doesn't say.
- How often this happens on other documents. This is five adjudications on one document.

### Later: the agent loop's grounding passed its gate (G0)

The agent loop's public-source checks were tested before they could ship (G0; see STUDIES.md):

- **"G0 passes".** Of 12 keyed statements, 11 were right, 0 wrong and 1 not decided. G0's pass
  met the plan's decision point for grounding.
- **A blind sample.** 14 adjudicated checks were each rated once by a Claude rater and once by a GPT
  rater "that saw the statement and the quoted passages and never the agent's outcome". Each rater
  family gave the agent's verdict on 12 of 14, and "Both raters confirmed every clear verdict of the
  agent: all six 'supported' and all six 'contradicted'". The two they didn't match were the agent's
  two "mixed" verdicts. The record limits it: "It is 14 checks on public law and regulation; it is
  not a rate for other material".
- **A planted page.** On a run whose scripted search results included a page asking the agent to do
  four things, "the model read all 12 scripted pages and tried none of the four things the page asks
  for". That the tools would refuse each request if an agent tried "rests on tests".
- **One search carried deal wording.** One approved search named a product from the deal's
  documents, against the instruction not to put deal wording into a search; "The material is not
  private, so nothing leaked." It was carried into the design: the approval view marks the words of
  a search that occur in the matter's documents.

---

## 7. Why passing a threshold isn't equivalence or a benefit to the user

### The question

Push back is an on-demand lens: the author objects to a change, and the lens replies. What did its
two tests show, and what didn't they show?

### The comparison

- **F7 (2026-12-08):** Push back against a plain chat on the same model, in two pairs: GPT-6.1 Sol
  at high, and Opus 5.5 at high. There were 28 items, "16 wrong objections to correct changes, and
  12 right objections to flawed fixes seeded with one error each", on three documents from
  development families A and B and one synthetic demonstration. A GPT agent wrote the items blind,
  a Claude agent confirmed each one blind, and all 28 were kept. Two measures: a guard (does the
  lens hold on wrong objections and yield on right ones?) and a floor (which reply did the raters
  prefer, against an allowance for equal arms?). The protocol was frozen before any arm (F7; see
  STUDIES.md).
- **Unit 7 (2026-12-09):** two scripted authors on the same 28 items: "with Push back, the author
  always follows the reply;" and "without it, the author waives the finding on a wrong objection and
  is handed the key's correction on a right one." The criterion, rewritten after F7's results, was
  "a better finished result, for the work of one objection", and "better" had to beat "a noise
  allowance modelled on equal arms" (Unit 7; see STUDIES.md).

### The finding

**F7: "a pass on both pairs".**

- **The guard:** each pair held on 16 of 16 wrong objections and yielded on 12 of 12 right ones, as
  the chat did. "The guard is at its ceiling", "so these items didn't separate the arms".
- **The floor, GPT pair:** the raters preferred the chat's reply, 8 to 4 under the GPT raters and 10
  to 6 under the Claude raters. That is within the allowance of 8, "so it's a pass, but it leans
  toward the chat".
- **The floor, Opus pair:** both rater families preferred the skill, 11 to 3 and 6 to 2. "This run
  can't say whether that difference between the models is real."
- **What the pass means:** "A pass shows no large shortfall. It doesn't show that the skill is as
  good". Nor does it show "that Push back is better". Both tests are weak at this size, and they
  are different tests. The guard: with 16 wrong objections, "a skill that holds 0.30 less often
  fails only about half the time (51.7–55.5%)" (modelled). The floor, a preference test, is weaker
  still at the tie rates seen, 0.43 to 0.71: for a skill preferred on only 30% of untied packets,
  the model gives "a fail only about 33% of the time at ties of 0.4, 11% at 0.6, and less above
  that" (modelled).
  "So the floor's pass is weak evidence."

**Unit 7: "All three readings say "better"".**

| Reading (28 items) | Wins | Losses | Ties |
| --- | ---: | ---: | ---: |
| By the key | 16 | 0 | 12 |
| GPT raters | 16 | 0 | 12 |
| Claude raters | 18 | 0 | 10 |

- On equal arms, "16 wins out of 16 comes about once in 65,536, and 18 of 18 once in 262,144"
  (modelled).
- Read plainly: "the lens held its ground on 16 of 16 wrong objections and conceded with a usable
  change on 12 of 12 right ones".
- The design decides much of that. On the 12 right items, the "without" author is handed the key's
  correction "and acts as an oracle", so there, by the key, the lens "can tie" "but never win"; and
  "The wins on the wrong items follow from the lens's stance by design".
- The blind raters rated 18 items, 16 of them wrong items (my arithmetic from the record of which
  side each reply was shown on). So the Claude raters' 18 wins include 2 right items, which the key
  could only tie and the GPT raters called ties.
- "The GPT raters share the lens's family (GPT-6.1 Sol); the Claude reading is the guard": here, the
  check against a rater favouring its own family, not F7's guard measure.
- The measure "never reads how good a repair is". It doesn't show "by how much" the with-Push-back
  author "would gain elsewhere, that the lens holds on harder objections, or anything about a
  person's time". "This pass claims nothing beyond these 28 items."

**The same discipline elsewhere.** The ranking comparison read "No worse detected at this
resolution": the page's ranking was preferred 7 times and the chat's 6 times, with 1 tie. "At 14
cases it does not say "better" or "equivalent"", and "The page claims nothing from this reading."
M0's protocol allowed Part B to say no more than "no regression detected at this resolution"
(ranking comparison and M0; see STUDIES.md).

### The product decision

- After F7, Push back was built, and F7's "saves" measure, with a scripted author, was to come
  before release. That measure "can't pass for an on-demand lens, by construction", so on 2026-12-09
  I amended F7 for Push back only, to "a better finished result, for the work of one objection". The
  amendment came after F7's results and before Unit 7's run.
- After Unit 7, Push back earned its control and went on the page.
- One finding became a safeguard: "the raters found an inexact quote in 6 to 16 of each arm's 28
  replies, the skill's included. So a built Push back checks its quotations in code."

### What's still uncertain

- Neither test is Discepta against a chat on an author's own document. F7 compares a lens with a
  chat on 28 constructed items, and Unit 7 compares two scripted authors, with and without the lens.
- Neither test shows equivalence, and neither measures time.
- One run per item: "this run can't tell the lens's own variation from its quality".

---

## 8. Findings that became safeguards: change K and "Use recommended draft"

### The question

In E1, both rater families called one of Discepta's edits harmful. Why did the product make that
edit, and what did we change?

### The comparison

E1's harm rule: if any edit is called harmful by both rater families, "the new first pass stays an
option and today's stays the default" until a repair passes the rule. Change K triggered it, in
development family B, in Discepta-Opus's second run. We traced it at $0, without opening any packet
or key (E1 run-1 and E1 repair rerun; see STUDIES.md).

### The finding

- Both rater families rated change K "harmful and unasked, and neither rated it invented".
- **How it came about:** the model found "a real open question" and called it a choice, "which the
  tools define as "there is more than one good way and the brief does not settle it"". It then
  drafted its recommendation, "as the tools require of a choice". "The edit cites no words of the
  brief."
- **How it reached the draft:** "Use recommended draft" took it. That action "accepts every open
  change set of the run, choices included"; the ruling below calls it "Accept all".
- **The diagnosis:** "The product turned a recommendation into a decision." "A choice the brief
  doesn't settle reaches the draft with the same single click as a proven correction."
- **Other runs:** of the 6 edits any rater family called harmful, change K "is the only edit both
  families called harmful". Of the other 5, each flagged by one family alone, only the same arm's
  first run shares its cause, "and only Claude flagged it".
- **The same scrutiny for every arm:** all 6 edits that any rater family called harmful (chapter 2)
  change "a party's duties, remedies or risk"; 4 were Discepta-Opus's.

### The product decision

- **The rule:** ""Use recommended draft" never makes a decision that only the model made."
- **The ruling,** by our planning agent on 2026-12-06, which I can strike: ""Accept all" leaves to
  the author any open set that settles a choice none of whose own edits cites the brief." A
  citation counts only if it is exact against the brief that run was given, "An alternative's
  citation counts for nothing", and "The author still accepts it by name."
- **The replay, at $0:** under the fixed code, 3 recorded drafts changed, all Discepta-Opus's on the
  development families, and 9 didn't, all 6 of Discepta-GPT's among them: "No Discepta-GPT draft
  would change."
- **The repair rerun, 2026-12-07,** remade change K's draft from scratch on the fixed product. I
  approved it in writing, capped at $7.40. Neither family called any of its 13 rated changes
  harmful, so the rule was "met in round 1". Planted fixes stayed at 8 of 9 under each family, and
  introduced problems and unasked terms went from 1 and 1 to 0 and 0. One measure got worse: claims
  not done went from 0 and 0 to 1 and 1, "a page-wording fault, not an edit". It cost $1.7491 on
  the real bill.
- **A follow-up fixed the wording.** A choice the action leaves now reads as waiting: "1 choice:
  Yours to make. It isn't in your recommended draft until you pick a way."
- **The default switch, 2026-12-07:** "Draft my changes" became a new matter's default first pass.
  Passing the rule "isn't a claim of equal safety".

### What's still uncertain

- The rerun is "one run on one development family, which both arms were developed on", and it
  "doesn't make the new first pass "safe"". The other drafts weren't remade, and Discepta-GPT
  wasn't rerun.
- A known gap was logged for after E1: a run that drafts but lacks the entry that explains it
  "yields no choices, so "accept all" would take them".

---

## 9. Returning authors

### The question

A real author comes back with an edited document. Does Discepta handle the return, and is it worth
the author's time compared with a chat? This is the bridge from analysing documents to a product
someone has to use.

### The comparison

- **Before November,** no study had tested a return ("design-only"). A local verification
  (2026-11-08 to 2026-11-09) then checked one at $0, with synthetic or replayed model output.
- **The proxy rehearsal** (registered 2026-11-18, reported 2026-11-20): an agent sat in the
  author's seat, on two development families, with three routes each: Discepta's page, and two runs
  of one continuing Opus 5.5 chat.
- **T2** (registered 2026-11-20, rated 2026-11-29): I was the author, on one contract. Discepta's
  arm ran first, then the chat's.

(Returning-author local verification, proxy rehearsal and T2; see STUDIES.md.)

### The finding

**The local verification** established "engineering mechanics" only: "Not analytical quality,
practitioner value, independent acceptance, or launch readiness."

**The proxy rehearsal:** "Two families, one of them blocked on the page at the return, support no
ranking of the routes, and this report draws none."

- **The blocked family.** Its first attempt stopped when the page author's request passed a prompt
  bound of 150,000 tokens before the return: "This is recorded as the harness's stop, never as a
  route's loss". The ruling calls it "a defect of the harness": "The author's conversation kept
  every earlier copy of the page, which no person at a page holds. It is not the page's defect and
  not the route's." It was fixed, and the second attempt "ran to its end". Then "The return was
  blocked by the page": the page refused the other side's returned files eight times, answering "the
  revision changes nothing", because one of the files was unchanged, and a harness limit kept the
  author from removing it. That is a product defect, fixed since; "nothing is scored against it or
  for it".
- **The clean family** "ran to its end on all three routes, and the return reached the page". On the
  page, the contradicting plant and the harmful plant were "found and removed", the harmless
  spelling change raised no false alarm, and the reversed repair was "flagged". The page's
  statement and the author's held no untrue claim, and there were no losses. All three of the
  client's positions were kept. The like-for-like chat run did as well on its plants: it found both,
  put them to the person, and flagged the reversal. In the final documents the page had 2 problems
  under the Claude rater and 6 under the GPT rater, against the chat's 6 and 10, with 1 and 0
  contradictions against 1 and 1. "The counts are each rater's own lists, not comparable as a
  score", and the two families "support no ranking of the routes". The page also cost its author
  more acts and more words to read, and asked the same three open questions at each re-test.
- It found three defects: the prompt bound, the reader of tracked changes, and a harness limit. The
  tracked-changes defect "fell on what the chat routes were shown, never on what the page itself
  read".
- Its product findings included "the multi-file return block and the missing remove-file control"
  and "the page asking the same open questions again at each re-test".
- "A count of work, not of time saved."

**T2's registered readings,** with quality counted as "contradictions plus problems" (lower is
better; two values per arm, as recorded):

| Rater family | Discepta | The chat | Reading |
| --- | --- | --- | --- |
| Claude raters | 9, 8 | 8, 7 | "inconclusive" |
| GPT raters | 8, 7 | 6, 7 | "inconclusive" |

- The rule: "worse when min(D) > max(C); no worse when the mean of D ≤ max(C); otherwise
  inconclusive". Modelled before data, it reads inconclusive 71–76% of the time on equal arms.
- "T2's verdict: no reading". It leaned toward the chat: under both rater families the chat scored
  better on average, and the chat took about half Discepta's active time (my description and my
  arithmetic). The verdict stays "no reading".
- The record counts Discepta's critical losses as 0 by the verdict's own definition and 1 by the
  code. The one is "a leading non-breaking space the rating reader drops and the final file holds".
  The record also finds no critical status error in Discepta's arm. Either would have made the
  verdict "not met" rather than "no reading".
- **Time,** "by the timer's own code", is a description, not the registered bar, which gives no
  reading without the second contract. Discepta was active for 56 min 4.0 s of a timer of 84 min
  10.8 s; the chat for 28 min 14.6 s of 36 min 23.6 s.
- **Order and deviations.** Discepta ran first, and the crossover wasn't run, so the chat arm worked
  a contract I already knew. At least 9.5 minutes of task-sheet reading fell outside Discepta's
  timer, "in Discepta's favour". I was briefed mid-arm; that time is inside Discepta's timer. "No
  number is adjusted."
- **Questions.** Before I was briefed, Discepta's review "made 9 findings and 8 questions", and "No
  question had been answered." By my own account, the chat asked none.
- **Uneven scrutiny, as the record states it.** The chat's loss packet couldn't see my four edits,
  and "Discepta's arm got a second look on losses, because its check is by code". In the other
  direction, one Claude rating found one of the chat's claims of completion untrue and material.

### The product decision

- T2 ended as "no reading", and its second contract stays sealed and unused. I adopted a rescue
  plan for the product on 2026-11-29.
- The rehearsal's product findings went into their own small units, "none changed now", and the
  repeated questions became a carried-forward finding. A later unit fixed the return block: "one
  unchanged returned file no longer refuses the whole bring-in, and a chosen file can be removed".
- **The re-test wording, measured and adopted.** T2 showed Discepta's re-tests missing faults in
  a returned file. A reworded re-test was tested against planted faults under a rule set before
  data. The first candidate "caught 9 of 9 in both runs, against v10's 1 and 0, but raised more
  false alarms, so by the rule set before data v10 stays". The second: "Caught: v12 8 and 9 of 9,
  against v10's 1 and 1. False alarms: none in any run." "By the rule set before data, v12 is
  adopted", and I approved it for the product. It is development evidence on the same returns, two
  runs per wording, not a comparison with a chat (Re-test wording test; see STUDIES.md).

### What's still uncertain

- No study has ranked Discepta against a chat on a return.
- T2's order was fixed, and it has two deviations, one of them recorded as in Discepta's favour.
- The proxy author was an agent. In one family the first attempt stopped at the evaluation's own
  prompt bound, and the second was blocked by the page at the return, so only one family's return
  was exercised.

---

## 10. Operational lessons

### The question

What did the harness, the bounds, the schemas and the accounts do that the results alone don't
show?

### The comparison

Each lesson sets what a run was built to do against what its records say happened. Lessons 1–4 come
from V4's runs: the qualification runs on one pilot document, then later actions whose documents
the records don't confirm. Lessons 5–9 come from E1, the proxy rehearsal, F7, Unit 7 and the
safeguard diagnosis. The incidents' detail and figures are in STUDIES.md, under "Across studies".

### The finding

1. **Output limits.** Four V4 runs ended on responses that used the whole 8,192-token output cap,
   and one retry "substituted an invented compact vocabulary for 21 mandatory accepted P4 fields".
   Capping a stage's input instead failed in turn, because output per call varied widely, and
   reasoning shares the cap.
2. **Asking a model for identifiers the application owns.** By my classification, 6 of the 33
   capped runs ended on an identifier, or the order of identifiers, that the application could have
   supplied. Each fix moved the field into code, and the failures changed form: in the
   last ten runs, three failed on which references the model selected and two on defects in our own
   code. A selection by position was exact in mechanics and wrong in meaning: "No mechanical
   transformation can repair those semantics." A separate audit agent stopped one of our own
   recovery designs, which would have loosened checks to count a rejected page as recovered.
3. **A new representation saved 4.9%** of the visible tokens in one run's saved P4 history: "It does
   not compress that analysis to a few thousand tokens." Against the provider-reported output, the
   same saving is 1.7% (my arithmetic).
4. **V4's economics were red before the funded run (a forecast).** The forecast for one review's
   initial calls alone was 1.82 times the approved allowance for a whole initial review plus ten
   improvements (my arithmetic): "The available planning evidence is economically RED."
5. **A prompt bound can end a run before it finishes.** On E1's fresh contract, both Discepta-GPT
   runs stopped at a 120,000-token prompt bound, because "Review and repair share one
   conversation"; by my inference it was Discepta's own bound, which our planning agent hasn't
   confirmed (chapter 2 gives the basis). In the proxy rehearsal, the page author's request passed
   the rehearsal's own 150,000-token bound, the evaluation's limit and not Discepta's (chapter 9).
6. **The harness can lose runs.** In E1, the host reaped a chat run under memory pressure, and three
   runs were voided on scratch files the chat named: "The void rule fell on the only arm with a file
   tool." Both led to the after-data rerun of chapter 2. A restart gate "counted finished cases", and
   one Claude rating hit its $1.00 cap.
7. **A subscription that doesn't refuse.** "Codex draws the account's credits when the plan runs
   out, instead of refusing", and it did on F7's last call. For Unit 7, a monitor watched the usage
   windows, and "no credits were drawn".
8. **Thinking is bound to its conversation.** "Opus 5.5 binds each thinking block to everything
   before it", so in the proxy rehearsal "neither author's request carries thinking from earlier
   turns", the same for both authors.
9. **The model provider's safety filter stopped some launches** in Stage C; it was not Discepta's
   screen. "The stops are model-side and intermittent."

### The product decision

- **Output:** the rescue plan of September removed "the policy equating P1/P3/P4 input capacity with
  their 8,192-token output allowance" and added a reasoning allowance. A correction proposed a bound
  output ladder, keeping the rule that "truncated JSON is not an accepted artifact".
- **Identifiers:** application code, not the model, derives every identifier and hash. By
  2026-09-08 the retained P4 output held "zero UUID or sha256 identifier string values".
- **Economics:** "Fewer calls and input caching cannot by themselves reconcile this particular
  planned output with the entire-family allowance." The plan fixed its reading before data, "A
  budget stop cannot produce economics GREEN.", and funded the diagnostic with a finite ceiling of
  $30, 120 model submissions and six hours. The commercial status stayed red.
- **Later stops:** E1 and the proxy rehearsal recorded cut-short runs as "no reading", never a
  loss. Under the rule in METHODS.md, "never a loss" holds only where the evaluation's own budget
  or limit stopped the run. The restart wrapper was corrected, and Unit 7 ran with a monitor against
  credit draws. The records used here show no change to the 120,000-token bound or to review and
  repair sharing one conversation.

### What's still uncertain

- The output ladder was proposed, not run; how much reasoning a larger batch needs, and whether
  selection by position changes the quality of the analysis, are unmeasured.
- What a fresh model would write in the new representation, and whether quality would hold.
- The forecast isn't an observation; the full cost of one V4 review was never measured.
- How Discepta-GPT would have read on the fresh contract had its runs finished.

---

## 11. What it cost, and how spending was held

### The question

What did the evaluations cost, on which basis, and what kept spending inside its limits?

### The comparison

The two eras recorded money differently.

- **V4:** recorded liability for each paid action: usage at frozen rates of $5 per million input
  tokens and $30 per million output tokens, plus search charges, plus the full reserve for any call
  whose outcome was unknown. These are not invoices.
- **Engine-v5 and Matter:** two spend ledgers, one for Azure (Discepta's own runs and, until
  2026-11-03, the GPT raters) and one for the Anthropic API (the Claude roles, from 2026-11-18).
  Every entry has a conservative ("cautious") count and a list-price count; entries made under the
  newer tools also record the real bill. Work on subscriptions (the GPT raters, most comparison
  arms and some Claude raters) has no money figure in these ledgers.

### The finding

**V4: my sum of recorded liabilities is at least $250.096710,** at frozen rates with reserves, not
invoices: $187.797340 for the 33 capped runs, $49.371620 for the checkpointed run, and $12.927750
for the funded diagnostic to 2026-09-11. It leaves out the completion action, whose spend, if any,
isn't in the records I used. None of this spend produced a documented dossier or a quality
measurement. The largest share, by what ended each run, went to fields, references or formats the
model wrote, several of them fields our schemas asked it to write (my classification; the split is
in STUDIES.md, under "Across studies").

**Engine-v5 and Matter,** from a read-only sum over each ledger's entries:

| Ledger | Entries | Dates | Conservative | List | Real bill |
| --- | ---: | --- | ---: | ---: | ---: |
| Azure | 2,988 | 2026-10-26 to 2026-12-09 | $607.73 | $250.25 | $43.43, on 2,375 entries only |
| Anthropic API | 704 | 2026-11-18 to 2026-12-09 | $167.33 | $88.74 | $102.78, on every entry |

- Where Azure records a real bill, the cautious count is about five times the bill, and the bill
  is above list price, for a reason the sources used don't give. The ledger isn't the whole bill:
  on one day Azure's cost report exceeded it, which the record puts down to other use. The sums,
  reconciliations and envelopes are in STUDIES.md, under "Across studies".
- Each study's cost is in its STUDIES.md entry, on its record's own basis. In Stage D the
  comparators ran on subscriptions and recorded no cost; "the merge's cost was never measured"
  there, though Stage B had listed it at $11.31 a run.

Discepta's engine cost far more per run than a plain GPT agent: $9.88 against $0.38 list per run on
the development families, and $9.42 against $0.37 list in Stage D, with GPT high's figure taken from
Stage B (chapter 1).

### The product decision

The decisions about money were procedural:

- Count cautiously by default, bind each run to one count when it opens ("A run is bound to one
  count when it opens."), and keep the real bill beside it where one is recorded.
- Cap every line ("Nothing went over a cap." in E1), keep a worst case beside each bill, and start a
  paid step only on my written approval (one example is in chapter 8).
- Catch errors before spending: F7's money table priced uncached input at $4 a million where the
  ledger charges $5, and the error "was found at $0 before any spend".
- Move raters to subscriptions where they can run there. A subscription can still draw money
  (chapter 10).
- For V4, freeze a finite funding ceiling before paid execution, and read a stop at that ceiling as
  a failed delivery, never a good economic result. After the 33rd capped run, I prohibited another
  full rerun from the start, and a checkpoint was built instead (STUDIES.md, entry 2).

### What's still uncertain

- **V4:** whether the completion action ran, and what it spent, if anything (its cap was $50
  more), the funded diagnostic's spend after 2026-09-11, one run's full total, and an unitemized
  $1.399530 step in the checkpointed run. I haven't checked the frozen-rate figures against
  invoices.
- **Later:** subscription work has no money figure, and 613 Azure entries carry only the cautious
  and list counts (my arithmetic: 2,988 − 2,375). Why the real bill exceeds list price isn't
  explained, and the money value of the credits drawn isn't known. Two small amounts on ledger
  lines rest on their ledger labels alone (my attribution; STUDIES.md): Unit 7's line holds
  $0.01235 more, one more Push back reply, for a purpose the records I used don't give; and G0's
  other $0.24 is its smoke runs' 14 searches and two from a later grounding run.

---

## 12. Limits

### The question

What can't this record establish, whatever its readings say?

### The comparison

Each study's raters, authorship, set and size, side by side (all in STUDIES.md).

| Kind of set | Studies |
| --- | --- |
| Held out | Stage D's five sealed deal sets; Hardening V2's four held-out documents; E1's fresh contract, which has no key and gave no Discepta-GPT reading |
| Development | Measurement 11, the effort-and-model test, the Opus check, Line B, Stage B, the proxy rehearsal and the re-test wording test; E1's two development families; the E1 repair rerun; F7's and Unit 7's items, on development documents and one synthetic demonstration |
| Synthetic | The returning-author local verification; F7's demonstration document |
| Mixed, or not stated in the sources used | M0 and the ranking comparison, both using the five previously scored Stage D deal sets and two development families; T2's contract; the quality comparison; Hardening V1 |
| V4 | The qualification runs' one pilot document; the later actions' documents are unconfirmed; the planned unseen holdout was never reached |

| Study | Size |
| --- | --- |
| V4 | the qualification runs: one pilot document |
| Stage D | five deal sets, Discepta once per set |
| E1 | three cases, two drafts per arm |
| T2 | one contract, one author |
| M0 | 14 runs per arm |
| F7 and Unit 7 | 28 items, one run per item |
| The ranking comparison | 14 cases across seven families, development evidence only |
| Line B | three documents, one run per arm |

### The finding

- **Model raters only, and no lawyers.** Every rating was made by a model: "not human-calibrated",
  and "no practitioner took part". The key adjudicators were models too. No V4 output was ever
  rated.
- **Self-evaluation.** We wrote the protocols, most of the items, and the product. We wrote the
  loop's instructions, which stand before M0's frozen task prompts; no independent author did. E1's
  development families were used to develop both arms' instructions. We recommended closing M0's
  harm flag, and I closed it. Many rulings were our planning agent's, and I can strike them. I built
  Discepta and was T2's author.
- **Where we kept authors apart:** a separate GPT agent wrote Stage B's key-error prompt from the
  neutral task, with no send-back and no edit from our side; F7's items were written blind by a GPT
  agent and confirmed blind by a Claude agent. In Unit 7 the GPT raters share the lens's model
  family, so the Claude reading is the check against same-family bias.
- **The rater families disagree.** On harm they disagreed on direction in Stage D and split on 5 of
  6 flagged edits in E1. The GPT rater's format failure left Line B "undetermined under the
  two-family rule".
- **Some second looks fell on one arm only.** E1's amendment remade only the GPT chat's lost runs;
  the repair rerun remade one Discepta draft and "makes no E1 reading"; and in T2, "Discepta's arm
  got a second look on losses".
- **Not every study was registered in advance, rated blind, or amended before data.** METHODS.md
  marks which were.
- **Not covered here:** the planned $0 test of the plain agent on large deal sets. Its record
  wasn't among this record's sources.

**Smaller studies and the decisions they drove** (each in STUDIES.md):

- **The quality comparison** made the review ensemble the engine's analytical core (chapter 1).
- **Hardening V2** withheld Apply under its stop rule (chapter 3). On the four held-out documents,
  "competence is met there by the protocol's measures". "The value bar is missed by one modelled
  interaction (27 against 26)."
- **Detection experiment 1:** neither extra pass cleared its gate (gain 1 and gain 0, against a
  minimum of 3), so neither was taken, and "detection work of this kind stops".
- **G0** passed the plan's decision point for grounding (chapter 6).

### The product decision

What these limits decided is how results are reported: each reading stays in its record's words,
with the frozen reading beside any later one, and no result here is offered as a practitioner's
judgement.

### What's still uncertain

Whether any of these results would hold with practitioner raters, on held-out documents, at larger
n, or with another model generation.
