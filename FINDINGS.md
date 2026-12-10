# What Our Evaluations Changed: Discepta, from a Staged Pipeline to One Agent Loop

<!-- Working title. The earlier title, kept for the author's final read: "From Repair Dossiers to
Document Agents: What Our Evaluations Changed". -->

<!-- The story paragraph below is a draft. The author rewrites it in his own words before release. -->

> We built Discepta to stress-test and repair consequential documents. Across successive
> architectures, we tested what the models contributed, what the surrounding system contributed,
> and what our evaluations could actually establish. Those results changed the product: which
> safeguards we retained, which orchestration we simplified, how we checked the finished files, and
> how we supported authors returning with another version.

"We" means me and my AI agents. Where a decision was mine alone, I say "I".

How to read this file:

- Every chapter runs in the same order: the question, the comparison, the finding, the product
  decision, and what's still uncertain. Each study's details (dates, set, scoring, freeze hash,
  cost and limits) are in [STUDIES.md](STUDIES.md), under the study's name. The methods, and which
  study used which, are in [METHODS.md](METHODS.md).
- Registered readings are quoted in their own words and never upgraded: "no advantage",
  "inconclusive", "no reading", "a trade", "undetermined", "regression flagged", "no worse detected
  at this resolution", "a pass" and "better".
- Harm is two measures, never blended: harmful changes, and problems that a change introduced.
  Where a record gives one harm figure without saying which, I say so.
- "Modelled" marks a figure a record computed from a model of chance, not from data. "My
  arithmetic" marks a figure I computed from recorded ones. "Forecast" marks a prediction.
- Every rater was a model. No lawyer or other practitioner rated anything (chapter 12).
- There are two eras: V4, from August to September 2026, and engine-v5 with the Matter workspace,
  from October to December 2026.

---

## 1. From a staged pipeline to one agent loop

**What V4 was, and why it ended.** In August 2026, Discepta's engine was V4, a staged pipeline. It
prepared one document into units and ran five model stages (P1–P5) with two grounding lanes: paid
web search, bounded page fetches and model adjudication. A mechanical decision step, a dossier and
a signed record followed. In the ordinary case it made six P-stage model calls, with grounding
calls on top; the substantive P calls used GPT-5.5, and each call was limited to 53,000 input and
8,192 output tokens. Checkout was disabled and the product was marked not saleable. The evidence
path was to begin with one capped end-to-end run, recorded "strictly as `n=1`", then a five-run
pilot and an unseen holdout.

We never completed that first step. Between 2026-08-21 and 2026-08-24 we made 33 capped runs on one
pilot document, each with its own $25 cap; none got past P4, and none produced a dossier. A
checkpointed run then reached P4 without completing it, and a forensic review found its P2 stage
invalid. A funded rescue diagnostic in September stopped after 48 model submissions, with no
dossier. Analysis quality was never measured: "No efficacy run has occurred." The records hold no
decision to end V4. At their end, no run had produced a dossier, quality was unmeasured, and the
economics were red, by forecast and against observed spend (chapters 10 and 11). (V4 qualification
runs, V4 checkpointed run and V4 funded rescue diagnostic; see STUDIES.md.)

The next engine, engine-v5, was staged too: a stage chain, a two-model detection union and a repair
controller.

### The question

Did Discepta's own staged pipeline beat plain, general-purpose agents on held-out deal sets, by
enough to justify keeping it?

### The comparison

Stage D's sealed runs finished on 2026-11-09, and its verdict was read on 2026-11-10 (Stage D; see
STUDIES.md).

- **The set:** five sealed families, each a real deal set of 16–24K tokens with 12 planted sites,
  "seeded by one model family, validated blind by the other, and sealed until scoring".
- **Discepta:** one run per family, on a frozen engine, with its frozen model routes, Opus 5.5 and
  GPT-6.1 Sol.
- **The comparators,** two runs per family each: GPT high, the declared best plain arm; a merge of
  Opus max and GPT high; and GPT high plus a fresh-conversation check.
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

- No arm reached the 0.95 coverage bar. Discepta's edge over GPT high came from one family, where it
  fixed 6 of 8 sites to GPT high's 4.5; three families tied across all four arms.
- Harm here is one measure, "Harm, the distinct measure", and the record doesn't say which of the
  two it counts. "all of it is in two families." Against GPT high and the check, "the two rater
  families disagree on direction"; against the merge, harm is "better under the Claude raters and
  equal under GPT, but Discepta is behind on fixes".
- On the original key, before 17 sites were ruled invalid (chapter 5), Discepta's mean family score
  was 0.68 against 0.69, 0.69 and 0.76, and the reading was "no advantage" against all three.
- Discepta cost "\$9.42 list per sealed run, 28–40 minutes each"; GPT high cost "\$0.37 list per run
  in Stage B" and took "about 7 minutes per run here".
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

M0 then checked the loop against the plain agent (M0; see STUDIES.md):

- Part A, a $0 replay, passed 10 of 10 declared runs.
- Part B read "regression flagged", on harm alone. Sites fixed were "44.5 against the baseline's
  44". The rule allowed for the plain agent's own variation in sites fixed but gave harm none, which
  the protocol later recorded as our error.
- An amendment after the flag completed the evidence. The loop's harm was 2 in 14 runs under the
  Claude raters and 1 in 14 under the GPT rater, against the plain agent's two samples pooled, 3 in
  27 and 1 in 27. The M0 records give harm as one measure, without saying which of the two.
- Asked for one word, "close" or "measure again", I answered "close". "The flag is closed by [my]
  ruling, not by a rule of this protocol." The amendment that records it was "Written after the
  data it rests on" and "changes no reading and no rule".

### What's still uncertain

- **Stage D's limits:** Discepta ran once per family, "so its run-to-run variance is unmeasured";
  the invalid sites lower "the test's resolution"; and "no practitioner took part; deal sets were
  16–24K tokens only; one model generation was tested". The record adds: "These limits cut both
  ways. None of them turns this result into an advantage."
- **The simplification** doesn't show "that the plain agent holds up on large deal sets". That was
  to be tested first, at $0, and its result isn't in this record.
- **M0** doesn't show "that the loop adds no harm. Fourteen runs with one or two events cannot". I
  was told the cost if my ruling is wrong: "an invited user would now and then be shown one more
  harmful proposed edit than the plain agent would give."
- **V4's end** has no recorded decision.

---

## 2. The same model inside and outside the harness

### The question

When Discepta and a chat give different results, is the difference the model, or the product around
it?

### The comparison

Three studies, each closer to like for like than the last (Line B, T2 and E1 run-1; see
STUDIES.md):

1. **Line B** (2026-11-03): Discepta with Opus inside against plain Opus, on three development
   documents with 22 planted problems. The plain Opus arms had only a Read tool.
2. **T2** (rated 2026-11-29): Discepta ran GPT-6.1 Sol at high, and the chat was Opus 5.5 at high.
   The arms differed in product and in model, so T2 couldn't separate the two. That is my reading
   of the two settings, not a sentence in the record.
3. **E1** ("E1: model or product?"; run-1 ended 2026-12-05). Four arms: Discepta-GPT; Discepta-Opus,
   using "the GPT configuration's prompts, at effort high"; a GPT chat (GPT-6.1 Sol at high); and an
   Opus chat (Opus 5.5, the plain assistant from the proxy rehearsal). The deciding comparisons are
   like for like, Discepta-GPT against the GPT chat and Discepta-Opus against the Opus chat, with 55
   cells each; a cell is one measure, on one case, read by one rater family. The cases are a fresh
   contract with no key, and development families A and B. Each arm made two drafts.

### The finding

**Line B.** The matched pair, Discepta with Opus inside against plain Opus at the same effort, read
"a trade" under the Claude raters: the plain path fixed one more site (17 against 16), and Discepta
made one fewer harmful change (0 against 1). Under the GPT rater it was "undetermined".

**T2** gave "no reading" (chapter 9).

**E1,** counting the cells in which one arm was ahead:

| Reading | Discepta-GPT against the GPT chat | Discepta-Opus against the Opus chat |
| --- | --- | --- |
| Frozen (run-1), the reference | 0–0 | 1–8, the chat ahead |
| Amended after data (amendment 2) | 4–0, Discepta ahead | 1–8, the chat ahead |

- In the frozen reading, the Opus chat was ahead on planted problems fixed, on family B under both
  rater families (Discepta-Opus 8 and 8, the chat 9 and 9), and on changes rated harmful, problems
  introduced and unasked terms, on each family under the Claude raters only (Discepta-Opus 1 and 1,
  the chat 0 and 0). Discepta-Opus was ahead on real problems found and left, on family A under the
  Claude raters (Discepta-Opus 2 and 2, the chat 3 and 3).
- The amended reading's 4 cells are all on family A, each under both rater families: planted
  problems fixed (Discepta-GPT 11 and 11, the chat 9 and 9) and false "done" claims (Discepta-GPT 0
  and 0, the chat 1 and 1).
- The model question, Discepta-GPT against Discepta-Opus, had "no reading" on every deciding
  measure, in both readings.

**The same scrutiny for the win and the loss:**

- **Chance.** Over the 110 like-for-like cells, the protocol's model expected "13 to 37 "ahead"
  readings" from chance alone on equal arms (modelled). Run-1 read 9, and the amended reading has
  13 (my arithmetic). "nothing is combined across cases".
- **The 4–0 is an after-data result.** Amendment 2 remade two GPT-chat runs lost to harness causes
  (chapter 10); in run-1 the GPT chat had "one draft, not two, on each family". The frozen reading
  stays the reference. All 4 cells sit on one development family, and both families "were used to
  develop both Discepta's prompts and the chats' instructions, so their scores are weak evidence for
  both arms". They are two measures, each read by both rater families on the same drafts, so they
  aren't four independent observations; on planted problems, the two families' counts match in
  every row of both readings (my observation, not a record's).
- **The 1–8.** Six of the eight are harm-type cells read by the Claude raters only. Across all arms,
  6 edits were called harmful by at least one rater family, and "The families split on 5 of the 6";
  the counts "aren't rates, and they can't show which arm is safer". Discepta's prompts "were
  developed on GPT, so a GPT-to-Opus comparison may favour GPT", and Discepta-Opus ran outside the
  product's own worker, which refuses that route.
- **The fresh contract,** the one case outside the development families, gave no Discepta-GPT
  reading: both of its runs hit the 120,000-token prompt bound in their repair step (chapter 10).
  "So the clean case has no Discepta-against-chat comparison on GPT".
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

- Every E1 reading comes from the development families; the fresh contract has no key and no GPT
  reading.
- Like for like held the model fixed, not the tuning: both arms' instructions were developed on the
  same families.
- Discepta-Opus's configuration lists "40 turns, 183,600 prompt and 48,960 output tokens", while
  Discepta-GPT stopped at a 120,000-token prompt bound. The records used here don't say whether the
  two bounds were meant to be equal.
- The raters were models only (chapter 12).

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
| | Discepta's draft, before its screen | 18 | 2 of 58 | 6 / 8 |
| | Plain GPT | 18 | 10 of 77 | not in the sources used |
| | Plain Opus at high | 17 | 1 of 50 | 5 / 4 (material) |
| | Discepta delivered | 16 | 0 of 47 | 0 / 0 (material) |
| Hardening V1 (6 documents; one rater per document) | A competent chat | 22 fixed, 25 partly, 28 open, of 75 material problems | 6 of 108 applied changes | 7 material, 32 minor |
| | Our apply-and-recheck script | 6 fixed, 30 partly, 39 open | 27 of 59 | 27 material, 34 minor |
| Hardening V2.1 (6 documents) | Our writer, before and after a change | progress 0.115, then 0.152 | 0, then 1.0 (the raters' mean) | not in the sources used |
| | A chat | progress 0.27 | 12 | 12 |
| E1 repair rerun (1 draft, development family B) | Change K's draft, before and after the fix | 8 of 9 under each family, both times | 1 called harmful by both families, then none | 1 and 1, then 0 and 0 |

In line B, each pair of introduced-problem counts is the two Claude raters', in the record's order;
the draft's 6 and 8 come from a sentence that doesn't say "material". Stage D and M0 report a single
harm measure, unlabelled (chapter 1).

### The finding

- **In line B, more fixes came with more harm.** Plain Opus at max fixed the most, with 4 of 66
  changes harmful and 14 and 13 introduced material problems; Discepta delivered fixed the fewest,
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
- **In Hardening V2,** harm was "not settled": three passes over the same 19 contested fixes counted
  1.5, 19 and 3 harmful changes.
- **In Stage D,** the merge fixed the most (30.5 of 33) and, under the Claude raters, had the most
  harm (2.5); against the other arms, the rater families disagreed on direction (chapter 1).
- **In M0,** fixes were level (44.5 against 44), and harm raised the flag (chapter 1).

### The product decision

We kept harm as its own gate, never a weight inside a score. After Hardening V2.1, "Apply stays
withheld". E1's release rule held the new first pass back until no edit remained that both rater
families called harmful (chapter 8).

### What's still uncertain

- Harm counts are small, and the rater families often disagree: in E1 they split on 5 of the 6
  edits that at least one family called harmful, and in Stage D they disagreed on direction.
- Counts this small "can't show which arm is safer", and fourteen runs "with one or two events
  cannot" show that the loop adds no harm.
- Line B's GPT rater "rated different documents per arm and is undetermined".

---

## 4. When Discepta's own safety screen removed valid repairs

### The question

Discepta screened its own draft edits before delivering them. Did the screen cost real fixes, and
was it stable enough to trust?

### The comparison

- **Line B:** Discepta's draft before the screen, against what it delivered after, with Opus inside
  (Line B; see STUDIES.md).
- **The screen repeat:** the screen run again on identical requests, with GPT inside (Phase B screen
  repeat; see STUDIES.md).

### The finding

- **The screen cost two fixes.** At the same effort, Discepta "trailed plain Opus by two undisputed
  sites", contract site X and memo site Y, and "Its own screen removed both."
- **It also removed every harmful change and every introduced problem in the draft:** "58 changes
  to 47, 2 harmful to 0, 6 / 8 introduced problems to 0 / 0, report errors 46 / 45 to 38 / 28, and
  18 fixed sites to 16". The screen made a trade inside our own product, and "Phase B saw the same
  pattern with GPT inside".
- **The screen wasn't stable.** Repeated on 52 change sets, it ruled 4 of them differently (0.077),
  and the record reads it "unstable". On one identical request it ruled the same set risky in 5 of 5
  tries; carrying an earlier ruling forward "would have carried forward a ruling the screen does not
  repeat".
- **Splitting a held set didn't help:** "On the contract, the screen does not support the split, so
  splitting would not have saved the repair."

### The product decision

Carrying a ruling forward "stays off", and the split "stays a replay tool". On 2026-11-10,
engine-v5's stage chain and repair controller went off the default path (chapter 1). The records
used here don't tie that move to the screen's cost in particular.

### What's still uncertain

- Line B is one run per arm, on development documents only. The two fixes and the two harmful
  changes that the screen removed come from the same single run.
- The repeat test is "model-rated by the screen itself ... one model family".

---

## 5. When the answer key was wrong

### The question

Our scores rest on keys: planted sites, each with a scripted test of whether a revision repairs it.
How often was the key wrong? And how far can a script and model raters stand in for each other?

### The comparison

Four checks, in order (Line B, Stage B/C and Stage D; see STUDIES.md):

1. Line B's key audit, post hoc and at $0, by two blind Claude reviewers and two blind Claude
   re-raters.
2. Line B's site check. A script calls a site "likely-fixed" when every key repair's old string is
   gone and every new string is present. We compared the script with the raters where the text
   alone decides.
3. Stage B's key-error rulings, on the development families.
4. Stage D's key-error rulings, on the sealed families.

### The finding

- **Line B's audit found no key errors:** "Both reviewers call all 30 sites genuine defects.
  Neither calls any key repair incorrect." It left two sites contested and widened three, and "the
  original scores stand as recorded". Scores were reported on 22, 20 and 18 sites: "Neither was
  chosen after the results."
- **Where the text alone decides, the raters agreed with the script.** That covers "about half of
  the repair-site ratings". Both Claude raters agreed with the script on every decided site, 107 of
  107 (52 and 55 across two rated sets), and the GPT rater on every site it rated, 73 of 73 (31 and
  42). The one disagreement was "a decoy edited only in capitalization": the script and the GPT
  rater said it had changed, and both Claude raters said it hadn't.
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
  both model families validated, "1 is kept", and the held set went to Stage D empty (the
  real-corrections validation; see STUDIES.md).

### The product decision

The decision was about method:

- **Keys became frozen, scored material.** Before E1's scored runs, we found that "the families'
  keys and case material were read from disk at run time, and nothing frozen held them": "A key is
  scored material, and it has been corrected once already. It must be frozen like the prompts." The
  freeze was remade before any scored call.
- **A literal script stays the first test,** and a blind model adjudicator rules on disputes, under
  a criterion fixed before any ruling runs. Removals apply "to every arm alike".

### What's still uncertain

- Every adjudicator was a model, and "no practitioner took part".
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
passage."

- **The source was the document itself.** Each of the five drew on a public copy with the same
  bytes as the submitted file. A matching copy shows where the words came from; it can't show that
  what they say is true.
- **One over-quote:** in one of the five, the wording attributed to the source went beyond the
  selected passage.
- **The acceptance checks didn't catch it.** The three candidates had passed the checks that accept
  a P4 candidate. The circularity surfaced only afterwards, in our own read-only verification.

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

---

## 7. Why passing a threshold isn't equivalence or a benefit to the user

### The question

Push back is an on-demand lens: the author objects to a change, and the lens replies. What did its
two tests show, and what didn't they show?

### The comparison

- **F7 (2026-12-08):** Push back against a plain chat on the same model, in two pairs: GPT-6.1 Sol
  at high, and Opus 5.5 at high. There were 28 items, "16 wrong objections to correct changes, and
  12 right objections to flawed fixes seeded with one error each", on three development-family
  documents and one synthetic demonstration. A GPT agent wrote the items blind, a Claude agent
  confirmed each one blind, and all 28 were kept. Two measures: a guard (does the lens hold on wrong
  objections and yield on right ones?) and a floor (which reply did the raters prefer, against an
  allowance for equal arms?). The protocol was frozen before any arm (F7; see STUDIES.md).
- **Unit 7 (2026-12-09):** two scripted authors on the same 28 items: "with Push back, the author
  always follows the reply;" and "without it, the author waives the finding on a wrong objection and
  is handed the key's correction on a right one." The criterion was "a better finished result, for
  the work of one objection", and "better" had to beat "a noise allowance modelled on equal arms"
  (Unit 7; see STUDIES.md).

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
  good". Nor does it show "that Push back is better". The floor's power is weak at the tie rates
  seen, 0.43 to 0.71: "with 16 wrong objections, a skill that holds 0.30 less often fails only about
  half the time (51.7–55.5%)" (modelled). "So the floor's pass is weak evidence."

**Unit 7: "All three readings say "better"".**

| Reading (28 items) | Wins | Losses | Ties |
| --- | ---: | ---: | ---: |
| By the key | 16 | 0 | 12 |
| GPT raters | 16 | 0 | 12 |
| Claude raters | 18 | 0 | 10 |

- On equal arms, "16 wins out of 16 comes about once in 65,536, and 18 of 18 once in 262,144" (a
  chance calculation).
- Read plainly: "the lens held its ground on 16 of 16 wrong objections and conceded with a usable
  change on 12 of 12 right ones".
- The design decides much of that. On the 12 right items, the "without" author is handed the key's
  correction "and acts as an oracle", so there the lens "can tie" "but never win"; and "The wins on
  the wrong items follow from the lens's stance by design".
- "The GPT raters share the lens's family (GPT-6.1 Sol); the Claude reading is the guard".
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
- The items sit on development-family documents and one synthetic demonstration.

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

- Both families rated change K "harmful and unasked, and neither rated it invented".
- **How it came about:** the model found "a real open question" and called it a choice, "which the
  tools define as "there is more than one good way and the brief does not settle it"". It then
  drafted its recommendation, "as the tools require of a choice". "The edit cites no words of the
  brief."
- **How it reached the draft:** "Use recommended draft" took it. That action "accepts every open
  change set of the run, choices included".
- **The diagnosis:** "The product turned a recommendation into a decision." "A choice the brief
  doesn't settle reaches the draft with the same single click as a proven correction."
- **Other runs:** the same arm's first run had the same cause, "and only Claude flagged it". Of 5
  edits of this kind, change K "is the only edit both families called harmful".
- **The same scrutiny for every arm:** across all arms, 6 edits were called harmful by at least one
  family, all of them changing "a party's duties, remedies or risk". 4 were Discepta-Opus's, 2 were
  the chats', and none was Discepta-GPT's. "The families split on 5 of the 6."

### The product decision

- **The rule:** ""Use recommended draft" never makes a decision that only the model made."
- **The ruling,** by our planning agent on 2026-12-06, which I can strike: ""Accept all" leaves to
  the author any open set that settles a choice none of whose own edits cites the brief." A
  citation counts only if it is exact against the brief that run was given, "An alternative's
  citation counts for nothing", and "The author still accepts it by name."
- **The replay, at $0:** of 7 choices in 12 runs, "4 cite the brief, all in fresh-case runs", and 3
  don't. "No Discepta-GPT draft would change." All 24 recorded journals verified under the fixed
  code; 9 drafts were unchanged, all 6 of Discepta-GPT's among them, and 3 changed, all of them
  Discepta-Opus's, on the family cases.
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

<!-- For the author's final read: the approval line above is the one paraphrased approval with its
cap in this record. -->

### What's still uncertain

- The rerun is "one run on one development family, which both arms were developed on", and it
  "doesn't make the new first pass "safe"". The other drafts weren't remade, and Discepta-GPT
  wasn't rerun.
- The ruling is our planning agent's, and I can strike it.
- A known gap was logged for after E1: a run that drafts but lacks the entry that explains it
  "yields no choices, so "accept all" would take them".

---

## 9. Returning authors

### The question

A real author comes back with an edited document. Does Discepta handle the return, and is it worth
the author's time compared with a chat? This is the bridge from analysing documents to a product
someone has to use.

### The comparison

- **Before November,** no study had tested a return: "returning with an edited document
  (design-only)".
- **A local verification** (2026-11-08 to 2026-11-09), at $0, with synthetic or replayed model
  output.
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

- On the blocked family, the page author's request passed the prompt bound before the return: "This
  is recorded as the harness's stop, never as a route's loss". The other family "ran to its end on
  all three routes, and the return reached the page".
- It found three defects: the prompt bound, the reader of tracked changes, and a harness limit. The
  tracked-changes defect "fell on what the chat routes were shown, never on what the page itself
  read".
- Its product findings: "the multi-file return block and the missing remove-file control; the
  page's length after one review; ... and the page asking the same open questions again at each
  re-test". "The page asked the same three open questions at its review and at each of its three
  re-tests".
- "A count of work, not of time saved."

**T2's registered readings,** with quality counted as "contradictions plus problems" (lower is
better; two values per arm, as recorded):

| Rater family | Discepta | The chat | Reading |
| --- | --- | --- | --- |
| Claude raters | 9, 8 | 8, 7 | "inconclusive" |
| GPT raters | 8, 7 | 6, 7 | "inconclusive" |

- The rule: "worse when min(D) > max(C); no worse when the mean of D ≤ max(C); otherwise
  inconclusive". Modelled before data, it reads inconclusive 71–76% of the time on equal arms.
- "T2's verdict: no reading".
- Critical losses in Discepta's arm: "0 by §5's definition (the verdict's); 1 by the code".
- **Time,** "by the timer's own code", is a description, not the registered bar. Discepta was
  active for 56 min 4.0 s of a timer of 84 min 10.8 s; the chat for 28 min 14.6 s of 36 min 23.6 s.
  "Not the registered bar, which gives no reading without contract B."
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

### What's still uncertain

- No study has ranked Discepta against a chat on a return.
- T2 is one contract and one author, who built the product. Its order was fixed, and it has two
  deviations, one of them recorded as in Discepta's favour.
- The proxy author was an agent, and the rehearsal's own harness stopped one family.

---

## 10. Operational lessons

### The question

What did the harness, the bounds, the schemas and the accounts do that the results alone don't
show?

### The comparison

Each lesson sets what a run was built to do against what its records say happened. Lessons 1–4 come
from V4's runs on one pilot document (V4 qualification runs, V4 checkpointed run, V4 P4 output
reconciliation, V4 funding review and V4 funded rescue diagnostic); lessons 5–11 come from E1, the
proxy rehearsal, F7, Unit 7 and the safeguard diagnosis (see STUDIES.md).

### The finding

1. **Output limits.** Four V4 runs ended on responses that used the whole 8,192-token output cap
   (Q07, Q16, Q27 and C0). In Q19 the final retry "substituted an invented compact vocabulary for 21
   mandatory accepted P4 fields". After each stop we capped the stage's input instead, and that
   proxy failed in turn: in C0, successful six-input calls produced anywhere from 126 to 8,162
   output tokens. Reasoning shares the cap: in the funded diagnostic, "The last retained response
   spent 5,696 tokens on reasoning", 69.5% of the cap (my arithmetic). For one blocked request, two
   smaller calls would have cost at most $0.874525 against $0.706835 for one larger call, 23.7% more
   at reservation maxima (my arithmetic). By my classification, the output-limit runs recorded
   $40.597170, plus $11.922005 for Q19.
2. **Asking a model for identifiers the application owns.** By my classification, 6 of the 33
   capped runs ended on an identifier, or the order of identifiers, that the application could have
   supplied: $31.555845, or five runs and $30.610630 without the one that failed on order alone. The
   ledger had already said, after the eighth run, that "models still cannot author final record or
   cryptographic identities"; four of the six came after that, and several of the fields were ones
   our own schemas still asked the model to write. Each fix moved the field into code. Then the
   failures changed form: in the last ten runs none failed on a malformed identifier, but three
   failed on which references the model selected (\$34.975400) and two on defects in our own code.
   In the checkpointed run, a selection by position was exact in mechanics and wrong in meaning: "No
   mechanical transformation can repair those semantics." An independent audit also stopped one of
   our own recovery designs, which would have loosened checks to count a rejected page as recovered.
3. **A new representation saved 4.9%.** A lossless re-encoding of 86 candidate drafts, from the 98
   accepted P4 pages of one run's saved history, went from 94,903 to 90,284 visible tokens: "a
   4,619-token (4.9%) reduction. It does not compress that analysis to a few thousand tokens." The
   provider reported 270,075 output tokens for the same pages, 2.85 times the visible count, so the
   same saving is 1.7% of the provider-reported output (both my arithmetic). The record doesn't call
   the difference reasoning, because no response kept reasoning telemetry.
4. **V4's economics were red before the funded run (a forecast).** The 34 initial P1–P4 calls of one
   review were forecast at $10.681330, on 669,578 input and 244,448 output tokens at the frozen
   rates. That excludes "P5, fresh grounding, continuation, Improvements and recovery", and is still
   1.82 times the approved allowance of $5.859732 for a whole initial review plus ten improvements
   (my arithmetic). It isn't a worst case: it used calibrated per-item output figures, lower than the
   product catalog's. The verdict: "The available planning evidence is economically RED." An
   earlier funding package of $47.133250 had overstated the cost through two errors of ours; the
   forecast above is the corrected one.
5. **A prompt bound can end a run before it finishes.** On E1's fresh contract, "Both Discepta-GPT
   runs hit the 120,000-token prompt bound in their repair step"; run 1 "had settled all 29 of its
   findings and had a recommended draft", and run 2 "had settled 16 of 29". "Review and repair share
   one conversation." In the proxy rehearsal, the page author's next request (about 229,442 tokens)
   passed its 150,000-token bound, because "Every page act returns the whole page, and the loop
   keeps every earlier copy"; one view of the 64,354-character page added 28,752 tokens.
6. **The harness can lose runs.** In E1, the host reaped a chat run's background task under memory
   pressure, and three runs were voided on scratch files the chat named in `/tmp`: "The void rule
   fell on the only arm with a file tool." Both led to the after-data rerun of chapter 2.
7. **A restart gate counted the wrong thing:** it "counted finished cases". The wrapper was
   corrected; the driver itself was to be fixed after E1.
8. **A rating cap was too small.** "One Claude rating hit its $1.00 cap", while "Every other quality
   rating in E1 used 14–67%."
9. **A subscription that doesn't refuse.** "Codex draws the account's credits when the plan runs
   out, instead of refusing", so "a call past the plan never fails, so the hard set's usage-limit
   stop can't see it". That happened on F7's last call (2026-12-08). For Unit 7, a guard watched the
   usage windows and "would have stopped the run on any draw. It never had to", and "no credits were
   drawn".
10. **Thinking is bound to its conversation.** "Opus 5.5 binds each thinking block to everything
    before it", and the API enforced it: a free token count refused a conversation whose earlier
    turns differed. So in the proxy rehearsal "neither author's request carries thinking from
    earlier turns", a known limit, the same for both authors.
11. **The provider's safeguard stopped some launches** in Stage C. This was the model provider's
    safeguard, not Discepta's screen. "No factor reproduces the stops on demand." "The stops are
    model-side and intermittent."

### The product decision

- **Output:** the rescue plan removed "the policy equating P1/P3/P4 input capacity with their
  8,192-token output allowance" and added a reasoning allowance. A correction proposed an explicitly
  bound output ladder, keeping the rule that "truncated JSON is not an accepted artifact".
- **Identifiers:** application code, not the model, derives every identifier and hash. The rescue
  plan added: "Application code handles IDs, hashes, ledger writes, and completion; avoid model
  turns merely to request known authority or acknowledge persistence." By 2026-09-08 the retained P4
  output held "zero UUID or sha256 identifier string values".
- **Representation and economics:** "Fewer calls and input caching cannot by themselves reconcile
  this particular planned output with the entire-family allowance." The plan fixed its reading
  before data, "A budget stop cannot produce economics GREEN.", and funded the diagnostic with a
  finite ceiling of $30, 120 model submissions and six hours. The commercial status stayed red.
- **Later stops** were recorded as harness findings, never as an arm's loss: a draft cut short "has
  no reading and is never a loss for its model". The restart wrapper was corrected, and Unit 7 ran
  with a guard against credit draws. The records used here show no change to the 120,000-token bound
  or to review and repair sharing one conversation.

### What's still uncertain

- The output ladder was proposed, not run, and how much reasoning a larger batch needs is
  unmeasured.
- No run measured whether selection by position changes the quality of the analysis, and the V4
  lessons come from one document.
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

**V4 recorded at least $250.096710** (my arithmetic): $187.797340 for the 33 capped runs,
$49.371620 for the checkpointed run, and $12.927750 for the funded diagnostic to 2026-09-11. At
least $2.811185 of the capped runs' figure is reserve, not observed use (my arithmetic). On
2026-08-23 alone, 13 runs recorded $134.210720 (one of the 13 is dated from its neighbours). None
of this spend produced a dossier or a quality measurement. By what ended each run (my
classification, over the 33 runs and the checkpointed run's first step):

| What ended the run | Runs | Recorded liability |
| --- | ---: | ---: |
| A field, reference or format the model wrote (several were fields our schemas asked it to write) | 13 | $103.286750 |
| The output limit | 4 | $40.597170 |
| A defect in our own code, configuration or operation | 12 | $39.328610 |
| An unknown provider outcome | 5 | $23.975090 |

The safety ceilings approved along the way, $800.750320 and later $2,599.146880, were far above
what was spent; the record calls each "not expected spend".

**Engine-v5 and Matter,** from a read-only sum over each ledger's entries:

| Ledger | Entries | Dates | Conservative | List | Real bill |
| --- | ---: | --- | ---: | ---: | ---: |
| Azure | 2,988 | 2026-10-26 to 2026-12-09 | $607.73 | $250.25 | $43.43, on 2,375 entries only |
| Anthropic API | 704 | 2026-11-18 to 2026-12-09 | $167.33 | $88.74 | $102.78, on every entry |

- On the 2,375 Azure entries with a real bill, the conservative count is $222.30 and the list count
  $38.82, against a bill of $43.43 (my arithmetic): the cautious count is about five times the bill,
  and the bill is above list price, for a reason the sources used don't give.
- "A run is bound to one count when it opens." For example, the loop's 14 M0 runs cost "\$6.63 on
  the real bill", against "\$34.06" on the cautious count.
- The ledger isn't the whole bill: Azure's cost report for 2026-11-10 read $426.16, against the
  ledger's $393.93, a difference the record puts down to other use in hours when the ledger had no
  run.
- A reconciliation: before the Matter lines opened, the Azure ledger stood at "\$384.9503 of $555 in
  581 entries, nothing held", and my sum of the nine lines through Stage D gives the same.
- The Azure envelope rose from $305 to $555 on 2026-11-04 with new money I approved, and fell to
  $495 on 2026-11-10 when $60 was set aside for hosting; the Anthropic API envelope rose from $80 to
  $183 on 2026-12-04, for E1.

**Per study** (every study's cost is in STUDIES.md, on its record's own basis):

| Study | Cost | Basis |
| --- | --- | --- |
| Hardening V1 | the chat $1.51, our script $3.36, for six documents | conservative |
| Stage D, Discepta's five sealed runs | $84.77; $47.09 (\$9.42 per run) | conservative; list |
| Stage D, the comparators | not recorded (subscriptions); "the merge's cost was never measured" | none |
| M0, the loop arm, 14 runs | $6.63; $34.06 | real bill; conservative |
| The proxy rehearsal | Azure $2.9045; Anthropic API $39.8200, matching the bill to the cent; subscription work $0 | as recorded |
| T2's Claude raters | $1.5522 | real bill |
| E1 run-1 | Anthropic API $32.5967 (worst case $127.10); Azure $3.8116 (worst case $9.00) | as recorded |
| E1 amendment 2 | $1.0624 | Anthropic API |
| E1 repair rerun | $1.7491 (cap $7.40) | real bill |
| F7 | $21.07322 (worst case $74.70478) | real bill |
| Unit 7 | the lens $1.626080 (Azure); the Claude ratings $3.240255 | real bill |

Discepta's engine cost far more per run than a plain GPT agent: $9.88 against $0.38 list per run on
the development families, and $9.42 against $0.37 list in Stage D, with GPT high's figure taken from
Stage B.

### The product decision

The decisions about money were procedural:

- Count cautiously by default, bind each run to one count when it opens, and keep the real bill
  beside it where one is recorded.
- Cap every line ("Nothing went over a cap." in E1), keep a worst case beside each bill, and start a
  paid step only on my written approval (one example is in chapter 8).
- Catch errors before spending: F7's money table priced uncached input at $4 a million where the
  ledger charges $5, and the error "was found at $0 before any spend".
- Move raters to subscriptions where they can run there: "The last two (about $21) could have run on
  the [GPT] subscription; from now on they do." A subscription can still draw money (chapter 10).
- For V4, freeze a finite funding ceiling before paid execution, and read a stop at that ceiling as
  a failed delivery, never a good economic result. After the 33rd capped run, I prohibited another
  full rerun from the start. A later review found the old run "is not a canonical suffix
  checkpoint" and that its objects "cannot be losslessly recreated", so a checkpoint was built, and
  its first step re-ran the stages before P4 once, for $14.636285 (my arithmetic).

### What's still uncertain

- **V4:** the completion action's spend (its cap was $50 more), the funded diagnostic's spend after
  2026-09-11, one run's full total, and an unitemized $1.399530 step in the checkpointed run. I
  haven't checked the frozen-rate figures against invoices.
- **Later:** subscription work has no money figure, and 613 Azure entries carry only the cautious
  and list counts (my arithmetic: 2,988 − 2,375). Why the real bill exceeds list price isn't
  explained, and the money value of the credits drawn isn't known.
- **Two small gaps:** E1 run-1's table gives $32.5967 against its line's $34.2835 after run-1, and
  Unit 7's lens is $1.626080 against its line's $1.6477.

---

## 12. Limits

### The question

What can't this record establish, whatever its readings say?

### The comparison

Each study's raters, authorship, set and size, side by side (all in STUDIES.md).

| Kind of set | Studies |
| --- | --- |
| Held out | Stage D's five sealed families; Hardening V2's four held-out documents; E1's fresh contract, which has no key and gave no GPT reading |
| Development | Line B; Stage B; the ranking comparison; the proxy rehearsal; E1's two families; the E1 repair rerun; F7's and Unit 7's items, on development-family documents and one synthetic demonstration |
| Synthetic | The returning-author local verification; F7's demonstration document |
| Mixed, or not stated in the sources used | M0, whose runs include a Stage D family, by then scored, and development families; T2's contract; the quality comparison; Hardening V1 |
| V4 | One pilot document; the planned unseen holdout was never reached |

| Study | Size |
| --- | --- |
| V4 | one pilot document |
| Stage D | five families, Discepta once per family |
| E1 | three cases, two drafts per arm |
| T2 | one contract, one author |
| M0 | 14 runs per arm |
| F7 and Unit 7 | 28 items, one run per item |
| The ranking comparison | 14 cases |
| Line B | three documents, one run per arm |

### The finding

- **Model raters only, and no lawyers.** Every rating was made by a model: "not human-calibrated",
  and "no practitioner took part". The key adjudicators were models too. No V4 output was ever
  rated.
- **Self-evaluation.** We wrote the protocols, most of the items, and the product. We wrote M0's
  tasks; no independent author did. E1's development families were used to develop both arms'
  instructions. We recommended closing M0's harm flag, and I closed it. Many rulings were our
  planning agent's, and I can strike them. I built Discepta and was T2's author.
- **Where we brought in independence:** an independent GPT agent wrote Stage B's key-error prompt
  from the neutral task, with no send-back and no edit from our side; F7's items were written blind
  by a GPT agent and confirmed blind by a Claude agent. In Unit 7 the GPT raters share the lens's
  model family, so the Claude reading is the guard.
- **The rater families disagree.** On harm they disagreed on direction in Stage D and split on 5 of
  6 flagged edits in E1. Line B's GPT rater was undetermined.
- **Some second looks fell on one arm only.** E1's amendment remade only the GPT chat's lost runs;
  the repair rerun remade one Discepta draft and "makes no E1 reading"; and in T2, "Discepta's arm
  got a second look on losses".
- **Not every study was registered in advance, rated blind, or amended before data.** METHODS.md
  marks which were.
- **Not covered here:** a re-test wording test, an effort test, and the planned $0 test of the plain
  agent on large deal sets. Their records weren't among this record's sources.

### The product decision

What these limits decided is how results are reported: each reading stays in its registered words,
with the frozen reading beside any later one, and no result here is offered as a practitioner's
judgement.

### What's still uncertain

Whether any of these results would hold with practitioner raters, on held-out documents, at larger
n, or with another model generation.
