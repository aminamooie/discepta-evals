# The studies

These are all the tests that I ran or planned for Discepta from August to December 2026, also the ones that failed or
stopped halfway. Each entry says what I wanted to know, what I compared, what happened, what I did next, and what to
keep in mind before you rely on it.

For the lessons, read [FINDINGS.md](FINDINGS.md) first. [GLOSSARY.md](GLOSSARY.md) explains the words, and
[METHODS.md](METHODS.md) how I tested.

## At a glance

| | Study | What came out |
| --- | --- | --- |
| | **A pipeline of five stages** | |
| 1 | [34 attempts to finish one review](#1-34-attempts-to-finish-one-review) | None finished |
| 2 | [Continuing from a checkpoint](#2-continuing-from-a-checkpoint) | Not finished |
| 3 | [Why the checkpointed run failed](#3-why-the-checkpointed-run-failed) | A mistake in the second stage |
| 4 | [Reaching the last stage](#4-reaching-the-last-stage) | Reached, but no signed review |
| 5 | [How much the model writes per item](#5-how-much-the-model-writes-per-item) | Less than I had planned for |
| 6 | [Would a shorter format help?](#6-would-a-shorter-format-help) | Hardly: 4.9% less text |
| 7 | [Could a review fit its budget?](#7-could-a-review-fit-its-budget) | No, by a forecast |
| 8 | [The rescue run](#8-the-rescue-run) | Stopped at its $30 limit |
| 9 | [What the rescue run had checked](#9-what-the-rescue-run-had-checked) | Five source checks proved nothing |
| 10 | [The quality test that never ran](#10-the-quality-test-that-never-ran) | No finished review to test |
| | **A review-and-repair engine** | |
| 11 | [Is a three-call review better than one prompt?](#11-is-a-three-call-review-better-than-one-prompt) | Yes, on 6 of 6 documents |
| 12 | [Applying the suggestions with a script](#12-applying-the-suggestions-with-a-script) | 27 of 59 edits did harm |
| 13 | [The repair loop against a chat](#13-the-repair-loop-against-a-chat) | Fewer new serious problems, but it repaired less overall |
| 14 | [One change to the writer](#14-one-change-to-the-writer) | More repairs, more harm: taken back |
| 15 | [Does the safety check repeat itself?](#15-does-the-safety-check-repeat-itself) | Not always: 4 of 52 changed |
| 15a | [Repairs with GPT inside](#15a-repairs-with-gpt-inside) | Fewer repairs, far fewer harmful edits |
| 16 | [Two extra passes to find more problems](#16-two-extra-passes-to-find-more-problems) | Not worth it |
| 16a | [Which model finds the most?](#16a-which-model-finds-the-most) | Opus, 28 of 29 |
| 16b | [Repairing from Opus's list](#16b-repairing-from-opuss-list) | A trade |
| 17 | [With Opus inside Discepta](#17-with-opus-inside-discepta) | Nobody met both goals |
| 18 | [Choosing the strongest opponent](#18-choosing-the-strongest-opponent) | GPT, once four wrong answers in my key were removed |
| 19 | [Can real corrections serve as a test?](#19-can-real-corrections-serve-as-a-test) | 1 of 10 could |
| 20 | [Why some launches stopped](#20-why-some-launches-stopped) | No cause found |
| 21 | [The test on five unseen deals](#21-the-test-on-five-unseen-deals) | No advantage |
| 22 | [The return of an edited draft, checked without a model](#22-the-return-of-an-edited-draft-checked-without-a-model) | The mechanics work |
| | **One agent in a workspace** | |
| 23 | [Is the new loop as good as a plain agent?](#23-is-the-new-loop-as-good-as-a-plain-agent) | Almost as many repairs either way, open question on harm |
| 24 | [Checking facts against public sources](#24-checking-facts-against-public-sources) | 11 of 12 right, none wrong |
| 25 | [Which finding comes first?](#25-which-finding-comes-first) | 7 to 6, no difference shown |
| 26 | [An AI agent as the user](#26-an-ai-agent-as-the-user) | It found a bug in my product |
| 27 | [I was the user](#27-i-was-the-user) | No verdict, leaning to the chat |
| 27a | [Re-checking a returned draft](#27a-re-checking-a-returned-draft) | From 1 to 8 and 9 of 9 mistakes found |
| 28 | [The product or the model?](#28-the-product-or-the-model) | With Opus on both sides, the chat led 8 to 1, but not on the new contract |
| 29 | [Two lost chat runs, repeated](#29-two-lost-chat-runs-repeated) | With GPT, Discepta led 4 to 0 on one development set |
| 30 | [The harmful edit, after the fix](#30-the-harmful-edit-after-the-fix) | The raters found no harmful edit in the new draft |
| 31 | [Answering a user's objection](#31-answering-a-users-objection) | No large shortfall found against a chat |
| 32 | [Does Push back lead to a better result?](#32-does-push-back-lead-to-a-better-result) | For scripted users yes, but the design decides much of it |

The same story as a timeline, with the change that followed each study:
[tables/product_timeline.md](tables/product_timeline.md).

---

## A pipeline of five stages

*August to September 2026*

The first version of Discepta was one long chain. Five model stages, two rounds of source checks and a decision step
were meant to end in a signed report. All runs used GPT-5.5 and the same pilot document. No review was ever finished, so
nobody has rated its quality.

The amounts in this part come from my own records of every call, at list rates. A call whose outcome I never learned
counts at its full reservation. They aren't invoices.

### 1. 34 attempts to finish one review

*August 21 to 24 · runs Q01 to Q33 and Q27a*

**Question.** Can the pipeline finish one review of one document?

**What happened.** None of the 34 attempts got past the fourth stage. In the best one, 31 of 32 batches passed that
stage. The stops were rarely about the analysis. Counting the first run of the next study too, 13 attempts ended on an
identifier, a reference or a format that the model had to write, 13 on a fault in my own code, settings or setup, 5 on a
call whose outcome stayed unknown, and 4 on the limit for one answer.

**What I did next.** I stopped starting from zero and asked for a checkpoint that keeps finished work. Identifiers and
fingerprints became the job of the code.

**Keep in mind.** All attempts used the same document. That's one case, not 34.

**Data and cost.** $188.08 · [every run](tables/v4_paid_runs.md) · [by day](tables/v4_spend_by_day.md) ·
[why they stopped](tables/v4_cause_classes.md)

### 2. Continuing from a checkpoint

*August 24 to September 2 · runs C0 to C6*

**Question.** Can a review finish if accepted work is kept?

**What happened.** A new run finished 29 of the 132 planned batches of the fourth stage. Six continuations brought the
total to 61 different pages, and the review still wasn't finished.

**What I did next.** I changed how the output was packed and which fields the model had to write. Then I looked for the
cause (study 3).

**Data and cost.** $49.37 · [every run](tables/v4_paid_runs.md)

### 3. Why the checkpointed run failed

*Early September, after study 2 · no model calls*

**Question.** Why did a page fail in the fourth stage, and can the run be saved?

**What happened.** My AI agents followed the failed page back through the stages. The first mistake was made in the
second stage, and everything after it was built on it. Moving identifiers around couldn't repair a wrong idea. A
separate audit agent also stopped our first recovery plan: it would have loosened the checks so that a rejected page
could count as recovered.

**What I did next.** I added a check after the second stage and removed the rejected plan.

**Keep in mind.** This followed one page. My records don't say whether the other accepted pages were checked again.

### 4. Reaching the last stage

*September 7 · run E*

**Question.** Can the review finish if it goes on from the second stage?

**What happened.** For the first time the pipeline reached its last stage, with 137 accepted results on the way. It
stopped there, without a signed review.

**Data and cost.** $49.53 · [every run](tables/v4_paid_runs.md)

### 5. How much the model writes per item

*By September 8 · no model calls*

**Question.** How much output does one item need, and how many calls would a full review take?

**What happened.** I measured the saved output of one run. My first estimates for a rescue run had been too high.

**What I did next.** I lowered the estimates and used them for the budget in study 7.

**Keep in mind.** One run on one document. Other documents may need more.

### 6. Would a shorter format help?

*September 8 · no model calls*

**Question.** The model wrote a lot. Would a more compact format make it cheaper?

**What happened.** The same 98 pages took 90,284 tokens in the new format and 94,903 in the old one, 4.9% less. The
provider had counted 270,075 output tokens for these pages, and of those the saving is only 1.7%. The format wasn't the
problem.

**Data.** [The count](tables/p4_output_reconciliation.md)

### 7. Could a review fit its budget?

*September 8 and 9 · no model calls*

**Question.** My plan allowed $5.86 for one review plus ten improvements. Was that realistic?

**What happened.** No. The first 34 calls of a review alone came to $10.68, which is 1.82 times the whole allowance. The
last stage and new source checks weren't even included.

**What I did next.** I allowed one rescue run, with a hard limit of $30, 120 calls and six hours.

**Keep in mind.** This is a forecast from one saved run.

**Data.** [The forecast](tables/v4_initial_review_forecast.md)

### 8. The rescue run

*September 13 · run F*

**Question.** Can one review finish within $30?

**What happened.** After 101 calls the run had 35 candidate findings and a decision on each of them. The next call would
have needed $0.69, and $0.47 was left. The run stopped there, without a signed review.

**What I did next.** On November 10, when Discepta became one agent in a workspace, I retired this pipeline as the way
to launch.

**Data and cost.** $29.53 · [every run](tables/v4_paid_runs.md)

### 9. What the rescue run had checked

*September 11, partway through study 8 · no model calls*

**Question.** The run had checked some statements against outside sources. Were those sources really independent?

**What happened.** No. Five of the checks relied on a public copy of the very document they were checking. The files
were identical, byte for byte. That shows where the words came from. It doesn't show that they are true. One check also
quoted more than the passage it had chosen.

The saved run showed something else, too: in the last answer, 5,696 of the 8,192 tokens it was allowed had gone into
reasoning.

**What I did next.** I proposed stricter rules for the final check. Later, the new product's source checks got a test of
their own (study 24).

**Keep in mind.** Five checks in one run. I didn't look at the earlier runs.

### 10. The quality test that never ran

*Planned by September 7*

I had planned to let raters judge finished reviews without knowing where they came from. No review was finished, so the
test never ran. That's why nothing on this page says whether the pipeline's reviews were any good.

---

## A review-and-repair engine

*October to November 10, 2026*

The second version reviewed a document in a fixed chain of steps, then wrote repairs, checked them and applied them. The
comparisons with a plain chat begin here.

### 11. Is a three-call review better than one prompt?

*October 26 · "Quality comparison"*

**Question.** Does extra work give a better review than one good prompt to the same model?

**First try.** I compared two long staged reviews with a single prompt, and reported that the single prompt had won on
all six documents. I took that headline back. There was only one rater per document, and the raters had seen the prices
and the names of the methods. What was left: neither staged review showed an advantage worth its cost.

**Second try, blind.** The new review had three calls: the same prompt, an independent second look, and a merge that
checks both against the text. Two groups of AI raters read the reviews of six documents, without names or prices.

| Two groups of raters | One prompt | Three calls |
| --- | --- | --- |
| Ranked first | 0 of 6 and 0 of 6 | 6 of 6 and 6 of 6 |
| Serious issues framed correctly, of those raised | 48 of 58 and 49 of 62 | 59 of 61 and 61 of 65 |
| False accusations | 3 and 6 | 0 and 1 |
| Good enough on its own | 4 of 6 and 5 of 6 | 6 of 6 and 6 of 6 |
| Cost per document | $0.04 to $0.08 | $0.15 to $0.28 |

In two later rounds this review, or the version of it inside the engine, came first on every document.

**What I did next.** The three-call review became the core of the engine. One run through the app delivered 9 findings,
18 suggested fixes and 5 questions.

**Keep in mind.** Each review was written once, so both groups of raters read the same text. They judged the suggested
edits as advice. Nobody had applied them yet.

**Data.** [All rounds](tables/quality_comparison_v2.md)

### 12. Applying the suggestions with a script

*By October 26 · "Hardening V1"*

**Question.** What happens to a document when suggestions like these are applied?

**What I compared.** A script that applied suggested edits and checked the result, against a competent plain chat. Six
documents, one blind rater for each.

| | Chat | Script |
| --- | ---: | ---: |
| Documents on which it came first | 6 | 0 |
| Harmful edits | 6 of 108 (6%) | 27 of 59 (46%) |
| Serious problems repaired, of 75 | 22 | 6 |
| New serious problems | 7 | 27 |

**What I did next.** From then on I counted repairs and harm separately, and I built a real repair loop (study 13).

**Keep in mind.** The script guessed where an edit belonged and ignored conditions. It wasn't the product. The study
shows that *this script* damaged documents.

**Data and cost.** $3.36 for the script and $1.51 for the chat · [all counts](tables/harden_v1_totals.md)

### 13. The repair loop against a chat

*October 27 · "Hardening V2"*

**Question.** Does a loop that repairs, tests and repairs again beat a chat?

**What I compared.** The loop, a chat, and the same chat with up to two more rounds. Ten documents, four of them unseen,
with two blind Claude raters each.

| Average of two raters, all ten documents | Loop | Chat | Chat, more rounds |
| --- | ---: | ---: | ---: |
| New serious problems | 0 | 12 | 13 |
| Errors found in a re-test | 19.5 | 42 | 46 |
| Share of problems repaired | 21.2% | 34.7% | 39.2% |
| The same on the four unseen documents | 15.3% | 10.5% | 15.2% |

A problem that is only partly repaired counts half. Both raters preferred the loop to the longer chat on 8 of 10
documents. In the whole-document review, the raters recorded fewer new serious problems with the loop. Over all ten
documents it repaired less, but not on the four unseen ones. It missed the goals that I had set for quality and for the
user's effort.

**What I did next.** My rule was clear: goals missed, so Discepta didn't get permission to apply repairs yet.

**Keep in mind.** How much harm you find depends on how you look. When the raters compared whole documents, they counted
1.5 harmful edits for the loop, 12.5 for the chat and 17.5 for the longer chat. When one rater looked at each edit of
the loop alone, it flagged 19. An independent check called 3 of those harmful, 10 risky and 6 safe. The chats never got
that second look, so I draw no overall comparison of harm.

**Data and cost.** $25.05, cautious count. The loop cost 3 to 8 times as much as the longer chat ·
[all measures](tables/hardening_v2_v21.md)

### 14. One change to the writer

*Date not recorded · "Hardening V2.1"*

**Question.** Can one change make the loop repair more without more harm?

**What happened.** The share of problems repaired rose from 11.5% to 15.2%, on six documents. Harmful edits rose from 0
to 1. My rule said: no more harm. So I took the change back. A chat on the same documents repaired 27%, with 12 harmful
edits and 12 new problems.

**Data and cost.** $7.56, cautious count · [all measures](tables/hardening_v2_v21.md)

### 15. Does the safety check repeat itself?

*October 29 and 30 · "Phase B screen repeat"*

**Question.** Discepta's safety check held back edits that it found risky. Does it decide the same way twice?

**What happened.** On 52 sets of edits it changed its mind on 4. In the pass that decided what was delivered, it
repeated all 125 of its rulings. I also tried to split a set that it had held back. That wouldn't have saved the good
repair inside.

**What I did next.** A ruling isn't carried over from one pass to the next.

**Keep in mind.** The check was compared with itself, with GPT inside, on development documents.

**Cost.** $2.90, cautious count

### 15a. Repairs with GPT inside

*October 29 to November 2 · "Measurement 11"*

**Question.** With GPT inside, does Discepta repair as much as a plain GPT agent, and with less harm?

**What happened.** On three documents, Discepta repaired 10 of 22 planted problems and the agent 13. Of Discepta's 30
edits 2 were harmful, of the agent's 66 it was 23.

**Keep in mind.** Whoever edits less has fewer chances to do harm. The counts also moved between two readings, because
one planted problem was removed from the key and the agent's work was rated again. At first it was 10 and 13 of 23, with
1 of 30 and 18 of 66 harmful.

**Data.** [Both readings](tables/measurement_11.md) · [beside the later setups](tables/who_finds_who_fixes.md)

### 16. Two extra passes to find more problems

*October 31 · "Detection experiment 1"*

**Question.** Does another look at the document find more? I wanted at least 3 more planted problems.

**What happened.** A pass with a different angle found 1 more and made one false accusation. A plain repeat found none.

**What I did next.** I stopped this kind of work.

**Cost.** $1.13, cautious count

### 16a. Which model finds the most?

*November 1 and 2 · "Effort and model check"*

**Question.** With the same instructions, which model finds the most planted problems?

| Model and effort | Found of 29 |
| --- | ---: |
| GPT, high | 22 |
| GPT, maximum | 21 |
| Claude Fable, maximum | 27 |
| Claude Opus, maximum | 28 |

**What happened.** Opus found the most, and both rater families agree on that. They disagree on the rest of its list.
The GPT rater called 31 of Opus's 108 findings unsupported, the two Claude raters only 2. None of the settings met my
rule, which also limited false accusations.

**Keep in mind.** Claude agents built these documents, and Claude raters judged Claude's findings.

**Data and cost.** $3.11, cautious count · [all counts](tables/opus_check_detection.md)

### 16b. Repairing from Opus's list

*November 2 · "Opus check"*

**Question.** Given the same list of problems from Opus, who repairs better: a plain Opus agent, or Discepta with GPT
inside?

**What happened.** The plain agent repaired 19 of 22 and Discepta 9. The agent also did more harm: 4 of 66 edits against
1 of 27 for the Claude raters, 16 of 66 against 0 of 27 for the GPT rater. Both families saw a trade.

**What I did next.** I put Opus inside Discepta (study 17).

**Keep in mind.** The two sides differ in the model *and* in the product, so this can't tell which one matters. A $4
limit had also stopped Discepta's second pass on two of the three documents.

**Data.** [Who finds, who fixes](tables/who_finds_who_fixes.md)

### 17. With Opus inside Discepta

*November 2 and 3 · "Line B"*

**Question.** With the same model inside, can Discepta match a plain agent on repairs *and* do less harm? My goal was at
least 18 of 22 planted problems repaired, with at most 3% of the edits harmful.

**What I compared.** Five setups, the same list of problems from Opus, three documents, one run each.

| Setup | Repaired of 22 | Harmful edits | New serious problems, by rater |
| --- | ---: | ---: | ---: |
| Opus agent, maximum effort | 19 | 4 of 66 (6.1%) | 14 and 13 |
| Discepta, before its safety check | 18 | 2 of 58 (3.4%) | 6 and 8 |
| GPT agent | 18 | 10 of 77 (13%) | 15 and 13 |
| Opus agent, high effort | 17 | 1 of 50 (2%) | 5 and 4 |
| Discepta, final draft | 16 | 0 of 47 (0%) | 0 and 0 |

**What happened.** Nobody met both goals. Discepta's safety check removed both harmful edits, and two good repairs with
them.

**Verdict: undetermined.** My rule needed both rater families. The GPT rater had failed on one document of each main
setup, so the table shows the two Claude raters, who had to agree.

**Checking the checkers.** Before this study, two blind reviewers went through all 30 planted problems of four
documents, including these three. They found no wrong answer in the key and two debatable ones. Where the text alone
shows whether a repair is there, I also compared the raters with a script. They agreed every time: 107 of 107 for the
Claude raters and 73 of 73 for the GPT rater. That covers about half of the repairs.

**Keep in mind.** One run per setup, on development documents.

**Data.** [All setups](tables/bench_v3_line_b.md) · [figure](tables/who_finds_who_fixes.svg) · [checks of the key and
the raters](tables/key_and_script_checks.md) · [try your own limits](examples/repairs.html) (download the page first)

### 18. Choosing the strongest opponent

*November 4 to 9 · "Stage B" and "Stage C"*

**Question.** Which plain agent should Discepta face in the big test?

**What I compared.** Discepta, GPT, Opus at two effort settings, and a merge in which Opus repairs from the lists of
both models. Two development sets.

**What happened.** In 17 places the raters said "repaired" and my answer key said "not repaired". All 17 belonged to the
same 4 planted problems. Four new judges, who didn't know whose work it was, looked at them and found every one of the
17 repairs correct. The key was wrong. With the wrong key, Opus would have become the opponent. With the corrected one
it was GPT at high effort.

A new safety prompt was tested in the same weeks and failed.

**Keep in mind.** I had built Discepta on these documents, so they say nothing about how good it is.

**Data and cost.** Per run at list price: Discepta $9.88, GPT $0.38, the merge $11.31 ·
[all agents](tables/stage_b_development.md)

### 19. Can real corrections serve as a test?

*November 4 · "Real-corrections validation"*

**Question.** Companies sometimes file a contract and later a correction of it. Those mistakes are real, not planted.
Can they be used as a test?

**What I did.** I searched the public filings on SEC EDGAR for corrections that are newer than the models' training
data. For ten of them, raters from both model families first looked for the mistake in the original, and only then saw
the correction. [How the search worked](METHODS.md#test-documents-from-public-filings).

**What happened.** Only 1 of the 10 could be used. Most corrections repair something that you can't see from the
documents alone.

**What I did next.** The set of unseen real corrections stayed empty, so I make no claim about real mistakes.

**Cost.** The validation isn't priced in my records.

### 20. Why some launches stopped

*November 4 · "Safeguard diagnosis"*

The model provider's own safety filter stopped some of my test runs. I looked for the factor that caused it and found
none that brings the stops back on demand. They came and went on the provider's side.

### 21. The test on five unseen deals

*November 9 and 10 · "Stage D"*

**Question.** Does the staged engine beat plain agents on documents that it has never seen?

**What I compared.** Five sets of deal documents, built from public filings with planted problems, and sealed until the
test. Discepta ran once on each set. Its three opponents ran twice: GPT; GPT with a second conversation that checks the
work; and the merge, in which Opus repairs from the lists of both models. All rules were fixed before.

| | Repaired of 33 | Harmful edits, Claude raters | Harmful edits, GPT rater |
| --- | ---: | ---: | ---: |
| The merge | 30.5 | 2.5 | 1 |
| **Discepta** | **30** | **0** | **1** |
| GPT agent | 28.5 | 0.5 | 0 |
| GPT agent with a second check | 28.5 | 0.5 | 0 |

The opponents' numbers are averages of their two runs.

**Verdict: no advantage.** Against the merge, Discepta was behind on repairs. Against the two GPT agents the verdict is
"inconclusive": Discepta repaired a little more, on one of the five sets, and the raters disagreed about the harm.
Nobody reached 95% of the repairs, which was the bar.

Discepta needed 28 to 40 minutes and $9.42 for a run. The GPT agent needed about 7 minutes, and about $0.38 by the price
from study 18.

**What I did next.** I dropped the staged engine and rebuilt the product around one agent.

**Keep in mind.** The key was wrong again. For 17 of the 50 planted problems it rejected correct repairs, because it
looked for exact words. They were removed for every side, which leaves 33. With the original key the verdict was the
same, but not the order: there Discepta had the lowest average score of the four (0.68), and with the corrected key the
second best (0.93). Discepta ran only once per set. One of its runs is a repeat, because a bug in my launcher had
started it on the wrong deployment. I set that result aside unread.

**Data and cost.** Discepta's runs: $84.77 by the cautious count, $47.09 at list price. The record of this test puts the
GPT agent at $0.37, the table of study 18 at $0.38 · [all measures](tables/stage_d_sealed.md)

### 22. The return of an edited draft, checked without a model

*November 8 and 9 · "Returning-author local verification"*

Before I paid for model calls, I tested the return of an edited draft with prepared answers in place of a model. The
mechanics worked. This says nothing about quality.

---

## One agent in a workspace

*From November 10, 2026*

This is the product as it is today. One agent works in a workspace that keeps the documents, the evidence, the user's
decisions and the drafts together.

### 23. Is the new loop as good as a plain agent?

*November 10 and 11 · "M0"*

**Question.** I had replaced a whole engine with one agent loop. Did I lose anything?

**What I compared.** The new loop and the same model as a plain agent, 14 runs each on seven document sets.

**What happened.** Both repaired almost the same number of planted problems, 44.5 and 44 on average. The loop did a
little more harm: 2 harmful edits against 1 for the Claude raters, and 1 against 0 for the GPT rater. That raised a
flag.

**What I did next.** My rule allowed for chance in the repairs and forgot to do so for harm. That was my mistake. With
13 more runs of the plain agent, the count was 2 in 14 runs against 3 in 27, and 1 in 14 against 1 in 27. My AI agents
advised me to close the flag, and I did. That was a decision. The rule didn't make it.

**Keep in mind.** One or two harmful edits in 14 runs can't show that the loop adds no harm.

**Data and cost.** $6.63 real bill · [all counts](tables/m0_part_b.md)

### 24. Checking facts against public sources

*November 10 to 12 · "G0"*

**Question.** Can the agent check a statement against public sources, and does it stay safe while it does?

**What happened.** Of 12 statements with a known answer it got 11 right and none wrong, and left one open. On 14 other
checks, two blind raters each agreed with it 12 times. I also planted a page that told the agent to do four things. It
read the page and tried none of them.

One search contained a product name from the deal documents, although the instructions forbid that. The documents
weren't private, so nothing leaked.

**What I did next.** The checks went into the product. Before a search is approved, the page now marks the words that
also occur in the user's documents.

**Keep in mind.** A small sample about public law and rules.

**Data and cost.** $0.79 real bill, plus $0.24 for searches · [both samples](tables/grounding.md)

### 25. Which finding comes first?

*November 14 · "Ranking comparison"*

**Question.** Discepta puts its findings in an order. Is that order worse than a chat's?

**What happened.** On 14 cases the raters preferred Discepta's order 7 times and the chat's 6 times, with one tie. Both
rater families gave the same counts.

**Verdict: no worse detected.** With 14 cases I can't say "better" or "equal", and the product claims nothing from it.

**Cost.** $0.86 for the rankings, real bill

### 26. An AI agent as the user

*November 18 to 20 · "Proxy rehearsal"*

**Question.** What happens when a user comes back with an edited draft? Before I tried it myself, an AI agent played the
user.

**What I compared.** Discepta's page and two runs of one long Opus chat, on two development sets. The returned files
contained planted conflicts and a repair that somebody had undone.

**What happened.** On the first set my page refused the returned files, because one of them hadn't changed. That was a
bug in my product. On the second set the page found both planted conflicts, noticed the undone repair and raised no
false alarm. The chat did as well. The page took more steps, and it asked the same questions again each time.

**What I did next.** I fixed the bug. The repeated questions went on the list for later.

**Keep in mind.** No ranking follows from this. One of the two sets is missing on the page's side. A fault in my reader
for tracked changes also changed what the chats were shown, so those readings count for neither side.

**Cost.** $39.82 for Claude, real bill, and $2.90 on Azure

### 27. I was the user

*November 20 to 29 · "T2"*

**Question.** How is it to work with Discepta myself, compared with a chat?

**What I compared.** One contract, twice: first with Discepta (GPT-6.1 Sol), then with a chat (Opus 5.5). A second
contract in the opposite order was planned, to even things out.

| Two ratings from each family | Discepta | Chat |
| --- | ---: | ---: |
| Problems in the final draft, Claude raters | 9 and 8 | 8 and 7 |
| Problems in the final draft, GPT raters | 8 and 7 | 6 and 7 |
| My active time | 56 min | 28 min |

**Verdict: no reading.** The second contract never ran. What there is leans toward the chat.

**What I did next.** I ended the study and made a plan to repair the product.

**Keep in mind.** I built Discepta, and I already knew the contract when I sat down with the chat. The two sides used
different models. At least 9.5 minutes of my reading aren't on Discepta's clock.

**Data and cost.** $1.55 for the Claude raters and about $1.27 for Discepta, real bill ·
[quality](tables/t2_first_contract_quality.md) · [time](tables/t2_first_contract_time.md)

### 27a. Re-checking a returned draft

*December 4 · "Re-test wording"*

**Question.** When a draft comes back, does Discepta notice what went wrong in it?

**What I compared.** The instructions in use and two new versions. Each run had nine planted problems and six decoys.
There were two runs per version.

| | Found of 9 | False alarms of 6 | |
| --- | ---: | ---: | --- |
| First round: in use | 1 and 0 | 1 and 1 | |
| First round: broad new wording | 9 and 9 | 2 and 2 | rejected |
| Second round: in use | 1 and 1 | 0 and 0 | |
| Second round: narrow new wording | 8 and 9 | 0 and 0 | adopted |

**What I did next.** My rule said: find more, with no more false alarms than before. The broad wording broke it although
it found everything. I adopted the narrow one.

**Keep in mind.** To find a mistake isn't yet to repair it. The table counts both. These were development documents, and
there was no chat in this test.

**Data and cost.** $10.10 real bill · [all runs](tables/retest_wording.md) · [figure](tables/retest_wording.svg)

### 28. The product or the model?

*December 5 · "E1"*

**Question.** When Discepta and a chat give different results, is it the product or the model?

**What I compared.** Discepta and a plain chat, each with GPT-6.1 Sol and with Opus 5.5. Three document sets, two drafts
from each side. One side *leads* on a measure when both of its drafts are better than both drafts of the other side.

**What happened.** With Opus on both sides, the chat led in 8 of 55 comparisons and Discepta in 1. The other 46 showed
no clear lead. All nine leads are on the two development sets. On the new contract nobody led.

With GPT on both sides there was nothing to read. In every one of the 55 comparisons at least one draft was missing. My
test setup had lost two runs of the chat (study 29). On the new contract, both of Discepta's runs hit a limit of 120,000
tokens and stopped. As far as I can tell that was Discepta's own limit, so I count it as my product failing to finish.

**What I did next.** I didn't choose a model from this. One harmful edit held back a new drafting step until it was
fixed (study 30).

**Keep in mind.** The test doesn't show an advantage for either side on new documents. It doesn't show that they are
equally good, either. Each lead is a difference of one, and seven of the nine rest on the Claude raters alone. Three of
the measures (harmful edits, new problems, terms that nobody had asked for) have the same numbers for every draft, so
six of the chat's eight leads are probably two findings, counted three times. Both sides had been developed on two of
the three sets, and Discepta's prompts were written for GPT.

*How often would chance alone give such a gap?* I dealt the four drafts of each set out again between the two sides.
With all measures, as planned, a gap this large comes up in 10 of 216 ways (5%). With the three matching measures
counted once, it's 4 to 1, and a gap that large comes up in 60 of 216 ways (28%). I made both counts only after the
test. They assume that each draft could just as well have come from the other side, and they don't say how likely it is
that the chat is better.

*How many leads would chance alone give, on either side?* That is another question. Before the test, my model had
expected 13 to 37 in the 110 comparisons with the same model on both sides, depending on how many mistakes a draft has
and how often two drafts tie. That was far too many. The recorded drafts give 5 on average, 3.3 with Opus and 1.7 with
GPT, because in more than half of the comparisons all four drafts have a zero. With GPT, 15 comparisons still lack a
draft.

**Data and cost.** $32.60 on the Anthropic API and $3.81 on Azure, real bill · [summary](tables/e1_like_for_like.md) ·
[every lead](tables/e1_ahead_cells.md) · [every measure](tables/e1_measures.md) · [figure](tables/e1_coverage.svg).
`python3 -m tools.e1` counts the leads again from the published numbers, and how often chance alone would give such a
gap.

### 29. Two lost chat runs, repeated

*December 5 · "E1, amendment 2"*

**Question.** What does the GPT comparison say with the two lost chat runs repeated?

**What happened.** Discepta led in 4 of 55 comparisons and the chat in none. All four leads come from one development
set: more planted problems repaired (11 and 11 against 9 and 9) and no false claim that something was done (0 and 0
against 1 and 1), each seen by both rater families. On the new contract Discepta's drafts are still missing. The Opus
comparison stays at 8 to 1 for the chat.

**Keep in mind.** I decided to repeat these runs after other results were known, so the first reading stays the
reference. The four leads are two measures on one set, so they aren't four separate wins. By chance, a gap of four comes
up in 60 of 216 ways (28%).

**Data and cost.** $1.06 real bill · [both readings](tables/e1_like_for_like.md)

### 30. The harmful edit, after the fix

*December 7 · "E1 repair rerun", "change K"*

**Background.** In study 28 the raters called six edits harmful, but only one of them was called harmful by both
families. The model had met an open question, noted it as a choice for the user, and drafted its own recommendation.
Then one click on "Use recommended draft" accepted that choice with all the other edits. With the fix, the button leaves
such a choice to the user, unless one of the edits for it quotes the user's brief.
[The full story](FINDINGS.md#7-an-approval-button-is-a-design-decision).

**Question.** Is the harm gone in a new draft?

**What happened.** First I ran the new rule over Discepta's 12 saved drafts from study 28, without a model. Three of
them came out differently, all with Opus inside. Then the harmful draft was made again from the start. The new draft has
13 edits, and neither family calls any of them harmful. It repairs 8 of 9 planted problems, as before. The raters found
one wrong statement on the page, about something that wasn't done yet.

**What I did next.** I corrected the wording, and the new drafting step became the default.

**Keep in mind.** One run on a development set. It doesn't show that the new step is safe.

**Data and cost.** $1.75 real bill · [before and after](tables/repair_rerun.md)

### 31. Answering a user's objection

*December 8 · "F7"*

**Question.** With Push back, a user objects to a suggested change and gets an answer. Does it hold firm when the
objection is wrong, and give way when it's right, as well as a plain chat?

**What I compared.** Push back and a chat with the same model, once with GPT and once with Opus. 28 objections in four
documents, 16 of them wrong and 12 right.

**What happened.** Both sides held firm on all 16 wrong ones and gave way on all 12 right ones. These objections were
too easy to tell the two apart. I also asked which answer was better:

| | GPT raters | Claude raters |
| --- | --- | --- |
| Opus on both sides | Push back 11, chat 3 | Push back 6, chat 2 |
| GPT on both sides | Push back 4, chat 8 | Push back 6, chat 10 |

The other answers were ties.

**Verdict: pass.** The test found no large shortfall against a chat. It doesn't show that Push back is as good, or
better.

**What I did next.** I built Push back. The raters had found inexact quotes in 6 to 16 of the 28 answers on every side,
so the code now checks each quote.

**Data and cost.** $21.07 real bill · [all counts](tables/f7_pushback.md)

### 32. Does Push back lead to a better result?

*December 9 · "Unit 7"*

**Question.** Does a user who has Push back end up with a better document?

**What I compared.** Two scripted users and the same 28 objections. One always follows Push back's answer. The other has
no Push back. After a wrong objection this user drops the finding, and after a right one gets the correct repair for
free.

| Judged by | Better with Push back | Worse | Same |
| --- | ---: | ---: | ---: |
| The answer key | 16 | 0 | 12 |
| GPT raters | 16 | 0 | 12 |
| Claude raters | 18 | 0 | 10 |

**What I did next.** Push back went on the page.

**Keep in mind.** The design decides much of this. After a right objection the other user already has the correct
repair, so by the key Push back can only draw level. After a wrong one it wins by holding firm. The users are scripts,
not people. No chat and no time were measured.

**Data and cost.** $1.63 for the answers and $3.24 for the Claude raters, real bill ·
[readings](tables/unit7_readings.md) · [by kind of objection](tables/unit7_by_item_kind.md)

---

## Money

**The first version** cost $316.52: study 1 $188.08, study 2 $49.37, study 4 $49.53 and study 8 $29.53. Another $0.45
stayed reserved for a call whose outcome I never learned. [All totals](tables/v4_cost_totals.md).

**Everything from October 26 to December 9:**

| | Entries | Cautious count | List price | Real bill |
| --- | ---: | ---: | ---: | ---: |
| Azure | 2,988 | $607.73 | $250.25 | $43.43, for 2,375 of the entries |
| Anthropic API | 704 | $167.33 | $88.74 | $102.78 |

The GPT raters, some of the Claude raters and most of the plain agents ran on subscriptions, so they have no price here.
My records don't explain why some real bills are above the list price. [Every budget line](tables/spend_by_line.md).

## What isn't here

- **A test with a very large deal.** It was planned, and I found no finished result.
- **The full result of the safety prompt test** in study 18. I have only its verdict.
- **The private material:** prompts, document texts and titles, answer keys and what the raters received.

I wrote these entries from my private records. An [earlier, longer
version](https://github.com/aminamooie/discepta-evals/blob/d254931556af8c451bcc62dc66139870753fec38/STUDIES.md) quotes
the records word for word and names the source files.
