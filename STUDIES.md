# Studies

The catalogue groups the V4 work (August to September 2026) and the engine-v5 and
Matter work (October to December 2026). Each entry states what the study measured.
Entries identify the private sources by file name or by the records used for reconstruction.
Freeze hashes abbreviate the SHA-256 values of frozen files. A detail missing from the
records we examined could still exist elsewhere.

The catalogue includes favorable, unfavorable, incomplete and disputed results. New subentries
keep the original numbering stable. Operational incidents and spend appear under
[Across studies](#across-studies). The [glossary](FINDINGS.md#glossary) explains the verdicts.
A study can change the product without proving a general advantage. We distinguish written
plans, executed attempts, accepted intermediate work and completed outcomes.

## The V4 era (August to September 2026)

V4 planned five model stages (P1–P5), two grounding lanes (G1 and G2), a mechanical
decision step (R1), a dossier and a signed record. The stages used GPT-5.5. The proposed
single-batch case had six P-stage calls plus grounding. The P1 input ceiling was 28,000
tokens. Other calls, including adjudication, could have a 53,000-token ceiling. Longer
inputs multiplied the number of calls.

These were engineering diagnostics. A hash of code, a cap or an authorization did not freeze a
quality evaluation protocol. The planned efficacy study never produced a result. The unit of
analysis here is the execution attempt on a reused input. A restart is not a fresh document.

[Recorded liabilities](tables/v4_cost_totals.md) combine usage at recorded rates (\$5 per
million input and $30 per million output tokens where applicable), search costs and
conservative charges. Some calls of unknown outcome retained the full reservation.
The [action ledger](tables/v4_paid_runs.md) keeps an open reservation separate. No provider
invoice was reconciled. The source records are private and the public tables are aggregates.

### 1. V4 qualification attempts on one input

- **Evidence.** Thirty-four capped attempts from August 21 to August 24, 2026. The label
  range Q01–Q33 now includes Q27a, a separate sandbox failure between Q27 and Q28.
  Directory times supply the UTC dates, including those of Q10–Q12 and Q24.
- **Changes after results.** Agents revised the code after many stops. Each paid attempt
  required a fresh one-use authorization with a $25 ceiling. The ledger identifies me as
  authorizing Q01–Q04. After Q33 I stopped full restarts and requested a checkpoint.
- **Question and set.** Could one initial review finish on a pilot document divided into
  70 units? The same input hash appears in all 34 summaries, C0 and the later E checkpoint.
  The proposed five-run pilot and unseen holdout were never reached.
- **Method.** GPT-5.5 handled the stages and grounding adjudications. Two search providers
  supported grounding. Validation and compilation controlled progression. No quality rating
  or efficacy verdict followed.
- **Result.** No Q attempt got beyond P4. Q32 reached 32 terminal P4 batches, 31 accepted
  on reconstruction. Q06 stopped before dispatch. Q21 and Q27a were operational connection
  failures. Both count toward liability, neither measures analytical quality.
- **Cost.** $188.084060 over the 34 attempts, of which 33 have positive amounts.
  $184.318855 is exact under the recorded rates and $3.765205 conservative. Q11 incurred
  $0.884700 and separately retained $0.450760 open. Q01, Q05, Q14, Q21 and Q27a were
  wholly conservative (\$1.631680). Mixed rows also include conservatively counted searches.
- **Counters.** The 928 submissions reported in Q summaries differ from 933 model accounting
  events. Submission/event counts differ in Q11 (9/10), Q17 (30/31), Q24 (57/59) and Q29
  (42/43). A reservation alone cannot establish dispatch, response or acceptance.
- **Sources.** V4 executable program ledger, qualification summaries, diagnoses and meter
  events. [Daily amounts](tables/v4_spend_by_day.md) · [Primary causes](tables/v4_cause_classes.md).

### 2. V4 checkpoint and continuations

- **Evidence.** A new run C0 on the pilot input and six bounded continuations, C1–C6,
  August 24 to September 2, 2026. The Q33 failure lacked a checkpoint that could be
  reconstructed losslessly. C0 therefore repeated the earlier stages once, costing
  $14.636285 before P4.
- **Changes after results.** The checkpoint preserved accepted work. Subsequent attempts
  changed output packing and schema requirements, including removing bookkeeping that the
  local validator prohibited. They did not establish the validity of all earlier stages.
- **Question.** Could GPT-5.5 finish from the checkpoint without another full restart?
  The test was structural completion. No output was rated for quality.
- **Result.** C0 reached 30 of 132 planned P4 batches and completed 29. C1 hit an input that
  the splitter treated as indivisible. C2 ended with 57 reusable compact pages. C3 added four
  more terminal observations. The combined record has 62 physical accepted receipts for 61
  distinct semantic pages. A receipt is not a new case. C4–C6 still did not finish the review.
  The later forensic review found problems upstream at P2 and P3.
- **Cost.** $19.390280 for C0 plus $29.981340 for C1–C6 gives $49.371620.
  The 66 compact C2–C3 observations sum to $23.271155. Retaining a $0.491770 maximum
  in place of $0.490315 observed adds $0.001455. That yields $21.873080 for C2 and
  $1.399530 for C3 (\$1.037525 over three terminals and $0.362005 on the fourth).
  Conservative charges were $0.030000 in C0 and $1.489450 in C2, already included.
  We group by terminal and cumulative dollars because the directory and write-up version
  numbers diverged at the C2 boundary.
- **Sources.** V4 executable program ledger, continuation terminal records and accounting
  maxima. [Steps and UTC dates](tables/v4_paid_runs.md).

### 3. V4 forensic review: why the checkpointed run's pages failed

- **Evidence type:** retrospective analysis.
- **Changes after results:** new P2 validation was added, and a rejected recovery design and all
  its derived artifacts were removed. Any later action "must re-enter under separately audited P2
  authority". The rejected design was ours; a separate audit agent found that it "weakened generic
  staged-package, dossier, application, and CLI verification to admit targetless vulnerabilities",
  and that it treated a rejected page "as a recovered candidate".
- **Dates:** after C6, by ledger order; not dated in the records used.
- **Question:** why did C's paid P4 page fail, and can any continuation be valid?
- **Arms and models:** none; no model calls.
- **Set:** C's recorded responses. The chain it traced runs from one P2 response through one P3
  response to one P4 page.
- **Scoring:** none.
- **Registered result:** none registered. The record's own words: "there was no local/global index
  translation defect"; "No mechanical transformation can repair those semantics."; and the review
  "confirmed P2 as the earliest invalid [C] stage."
- **Cost:** $0: "This bounded correction makes zero provider/network calls".
- **Limits:** it traces one failure chain. The records used don't say whether every other accepted
  page was re-checked.
- **Source record:** V4_EXECUTABLE_PROGRAM_BUILDER_LEDGER.md (the rejected-recovery sections).

### 4. V4 completion action E reached P5

- **Evidence.** A bounded continuation on September 7, 2026. The initial approval allowed
  another $50. Earlier planning entries stop before dispatch. The later records show
  consumption of the authorization at 05:35:28 UTC and a last event at 20:22:04 UTC.
- **Change.** The action retained P1 and G1 and resumed at P2 after the forensic review.
  It was an engineering attempt to complete the review, with no efficacy scoring rule.
- **Verification.** We recomputed the chained roots of 578 meter and 848 execution events
  and checked the funding, consumption, checkpoint and input relationships. This establishes
  consistency of the local records. It cannot authenticate the provider’s invoice.
- **Result.** The execution chain has 163 physical dispatch events. Its 137 logical
  acceptances include 2 at P2, 11 at P3, 3 at G2, 99 at P4 and 22 at P5, including
  superseded work. It ends with a P5 reservation and no corresponding later dispatch.
  The record supports partial execution. No signed initial dossier was found.
- **Cost.** The 160 provider terminal records carry $48.998035 and 24 grounding terminals
  carry $0.534675. Three nested charges totaling $0.474675 were already included.
  The two amounts sum to $49.532710, including $0.499540 conservative, with zero pending
  in this meter. These record counts and the dispatch count describe different events.
- **Sources.** V4 executable program ledger and the completion action’s funding,
  consumption, execution, checkpoint and meter records.

### 5. V4 output calibration: output per item on retained work

- **Evidence type:** retrospective analysis, an offline replay of recorded output.
- **Changes after results:** it lowered the rescue's per-item output estimates: "The initial rescue
  estimates counted too much analytical output per input item." The records used don't name the
  decider.
- **Dates:** not in the records used; the funding review of 2026-09-08 uses it.
- **Question:** how much output per input item did the retained run produce, and how many calls
  would the batch-first plan need?
- **Arms and models:** none; no model calls.
- **Set:** the retained run's items: 70 for P1, 58 for P2, 149 for P3 and 142 packets for P4.
- **Scoring:** recorded output tokens per item.
- **Registered result:** none registered. The record's own numbers and words:
  - per-item forecasts of 192 output tokens for P1, 32 for P2, 160 for P3 and 896 for P4;
  - three P1 calls, one P2 call plus its reconciliation, five P3 calls and 24 initial P4 groups;
  - "These measurements expose a remaining cost problem; fewer calls alone do not establish
    affordable delivery.";
  - shared context cut the 24 groups' context from 320,919 to 243,563 tokens (24.1%), which is
    "not an observed provider cache discount".
- **Cost:** $0, with no model calls.
- **Limits:** one retained run, so the per-item rates may not transfer. The product catalog kept
  higher per-item figures: 256, 96, 512 and 1,408.
- **Source record:** V4_AFFORDABLE_RESCUE_OUTPUT_CALIBRATION_V1.md.

### 6. V4 P4 output reconciliation: does a new representation shrink the output?

- **Evidence type:** retrospective analysis, a deterministic re-encoding of recorded output.
- **Changes after results:** none recorded.
- **Dates:** 2026-09-08, from the file name.
- **Question:** does the new batch representation shrink the retained P4 analysis?
- **Arms and models:** the original representation against lossless re-encodings; no model calls.
- **Set:** from 99 accepted P4 observations: 12 completed groups, 98 pages, 86 candidate drafts and
  12 terminal-only pages. The record says "they are not ground truth, required findings, or the
  quality target for a new review".
- **Scoring:** visible tokens, counted with the o200k tokenizer. All 86 drafts had to match exactly
  after the round trip.
- **Registered result:** none registered. The record's own words: "The new batch representation
  preserves the completed retained P4 analysis in 90,284 visible tokens, compared with 94,903
  visible tokens in the original 98 accepted pages: a 4,619-token (4.9%) reduction. It does not
  compress that analysis to a few thousand tokens. This is a deterministic representation
  measurement, not a fresh provider response, quality result, or cost estimate."
  - The retained output held zero UUID or sha256 identifier string values.
  - The provider reported 270,075 output tokens for the same 98 pages. The 175,172-token difference
    "is **not an independently measured reasoning total**", and none of the 98 responses kept
    reasoning telemetry.
  - My arithmetic: the 4,619-token reduction is 1.7% of the 270,075 provider-reported tokens.
- **Cost:** $0: "No provider calls occurred."
- **Limits:** it measures representation only, and says nothing about quality or about what a fresh
  model would write.
- **Source record:** V4_RESCUE_P4_OUTPUT_RECONCILIATION_20260908.md.

### 7. V4 funding review: could the rescue meet its cost ceiling?

- **Evidence type:** a forecast.
- **Changes after results:** on 2026-09-09 an earlier $47.133250 funding package was superseded. It
  had two forecasting defects: "declared Improvement totals became minimum expected costs, and
  whole-action grounding was multiplied by recipe questions". This came before any funded rescue
  run ("No paid rescue observations yet"). The records used don't name the decider.
- **Dates:** 2026-09-08, corrected 2026-09-09.
- **Question:** can the batch-first rescue meet the approved stress constraint, "initial grounded
  review plus ten Improvements <= **\$5.859732**"?
- **Arms and models:** none: arithmetic at the frozen rates, applied to the output calibration's
  replay (entry 5).
- **Set:** that replay of the retained run.
- **Scoring:** forecast dollars at $5 per million input tokens and $30 per million output tokens.
- **Registered result:** none registered. The record's own words and numbers:
  - "**The available planning evidence is economically RED.**";
  - a partial initial subtotal of 34 calls, 669,578 input tokens and 244,448 output tokens, for
    $10.681330;
  - "This subtotal excludes P5, fresh grounding, continuation, Improvements and recovery. Its
    output alone costs $7.333440.";
  - my arithmetic: the subtotal is 1.82 times the whole allowance.
- **Cost:** $0: "No provider work or catalog changes occurred."
- **Limits:** it is a forecast, "retained-input packing forecasts, not fresh provider
  observations". It leaves out P5, fresh grounding, Improvements and recovery, so it is not the cost
  of a full review, and it used lower per-item figures than the catalog. The Improvement price of
  $1.963325 per action is a declared maximum and "not an expected charge".
- **Source record:** V4_RESCUE_DIAGNOSTIC_FUNDING_REVIEW_20260908.md;
  V4_AFFORDABLE_RESCUE_APPROVED_PLAN.md.

### 8. V4 rescue F stopped at the reservation boundary

- **Evidence.** A funded diagnostic with one continuing action. The September 11 checkpoint
  was followed by a later preserved stop on September 13, 2026. Its report establishes
  continuity. It supplies no independent holdout.
- **Changes after results.** The earlier P4 stop prompted a correction and further work.
  The continuation kept the same cumulative $30 financial limit and 120-submission limit.
  It preserved the earlier execution history. We distinguish proposals in the September 11
  review from the subsequent observed stop.
- **Question.** Could the bounded rescue finish a first dossier, including the work needed
  after primary decisions? The planned independent and author review never occurred.
- **Earlier checkpoint.** 48 submissions, three accepted P4 candidates and $12.927750
  cumulative liability. Entry 9 examines that state. Do not add its amount to the later total.
- **Later checkpoint.** 101 settled submissions, 35 P4 candidates, 35 primary P5 decisions
  and two global enumeration responses. The next request required a $0.689405 reservation.
  Only $0.473220 remained, despite 19 unused submission slots. The runner stopped before
  dispatch. The remaining global comparisons, final compilation and real signed dossier
  were incomplete. Separate local completion with synthetic provider responses cannot
  establish that a live review finished.
- **Limit.** The two global responses compared subsets and proposed nine additions.
  Seven overlapped findings outside the respective comparison input. The other two
  remained possible omissions. No final addition count or quality verdict follows.
- **Cost.** $29.526780 cumulative (\$29.511780 exact and $0.015000 conservative), zero pending.
  This exceeds the proposed $5.859732 allowance for an initial review plus ten improvements.
- **Sources.** V4 funding review, September 11 completion correction, later real completion
  report and its measured stop. The preserved stop matched its manifest and report.

### 9. V4 completion correction: what F's retained state contained

- **Evidence.** Retrospective analysis of the earlier 48-submission checkpoint.
- **Changes after results.** This review proposed changes to output allowances and grounding
  obligations. The review itself did not dispatch new calls. See entry 8 for the later stop.
- **Dates:** 2026-09-11.
- **Question:** what does F's retained state contain, and what must any continuation correct?
- **Arms and models:** none; a read-only reconstruction.
- **Set:** F's checkpoint: three paid P4 candidates and five affected grounding adjudications.
- **Scoring:** read-only verification and reconstruction.
- **Registered result:** none registered. The record's own words:
  - "Read-only native verification and reconstruction recovered the exact three paid P4 candidates
    and five affected G2 adjudications. All five rely on a public copy whose bytes match the
    submitted PDF; this proves attribution, not independent corroboration. One adjudication also
    quotes beyond its selected passage."
  - "The previous 8,192 allowance includes reasoning and visible output. The last retained response
    spent 5,696 tokens on reasoning." My arithmetic: that is 69.5% of the cap.
  - The blocked request "costs at most $0.706835 with 16,384 output tokens, versus $0.874525 for
    both smaller 8,192-output requests". My arithmetic: the split costs 23.7% more, as reservation
    maxima.
- **Cost.** No new spend for this read-only analysis. Subsequent rescue costs are in entry 8.
- **Limits:** five adjudications from one run; grounding in earlier runs was not examined in the
  records used; the cost comparison is between reservation maxima for one request.
- **Source record:** V4_COMPLETION_CORRECTION_20260911.md.

### 10. V4 planned evidence: what was planned and never collected

- **Evidence type:** plans only; nothing here ran.
- **Changes after results:** none; nothing ran.
- **Dates:** planned in the V4 plan and in the approved rescue plan, which existed by 2026-09-07.
  None of it ran in the records used, which end on 2026-09-11.
- **Set:** planned: the n=1 smoke, "Record it strictly as `n=1`"; the five-run pilot and the unseen
  holdout; and an efficacy qualification with "a blinded independently annotated development
  corpus and sealed holdout, repeated and packing-metamorph runs".
- **Scoring:** planned: "metrics, non-inferiority, anti-gaming rules"; and, for the rescue, a frozen
  checklist, an independent reviewer, and my judgement of usefulness.
- **Registered result:** nothing was run. The records' own words: "No efficacy run has occurred.";
  analytical efficacy and robustness kept the record's red, unqualified status (its label,
  paraphrased); and "Fresh canonical `n=1`, provider latency, analytical efficacy, pricing,
  commercial readiness, and saleability remain unproven".
- **Cost:** $0; nothing ran.
- **Source record:** V4_EXECUTABLE_PROGRAM_BUILDER_LEDGER.md (the efficacy and status sections);
  V4_AFFORDABLE_RESCUE_APPROVED_PLAN.md.

## The engine-v5 and Matter era (October to December 2026)

These entries keep the cost basis their record names:

- conservative: the spend ledger's cautious count;
- list: list price;
- real bill: what was actually billed, the count our newer tools used from 2026-11-10.

Where a record names no basis, the entry says so.

### 11. Review quality across two protocols

#### First protocol and correction

- **Evidence type:** an original result, later corrected; the corrected record is a source-checked
  re-reading of the first.
- **Changes after results:** on 2026-10-26 a source check withdrew the first headline. The first
  version had "presented the assessors' scorecard ("the baseline won 6 of 6") as an established
  finding. That was wrong." The records used don't say who made the check.
- **Dates:** the correction is dated 2026-10-26; the run's own date is not in the records used.
- **Question:** "Does Engine V5's extra work give materially better review value than one competent
  prompt to the same model?"
- **Arms and models:** one high-effort baseline prompt against two V5 methods, "inventory (P1–P5)"
  and "attack-first V5.1", with "the same model" on both sides; the records used don't name it.
- **Set:** the withdrawn scorecard counted six documents. Whether they were development or
  held-out, or public, is not in the records used. The record names the documents; I don't
  reproduce their titles.
- **Scoring:** "one assessor per document per round", and "cost ratios and method descriptions were
  shown before quality was scored".
- **Registered result:** no registration appears in the records used. The corrected record:
  "Neither V5 method has demonstrated an overall advantage worth its extra cost".
- **Cost:** conservative, no cache discount. The baseline cost "\$0.04–0.08 and about 2 minutes
  per document"; inventory $1.11–2.19 per document, 18–33× the baseline; attack-first $0.31–0.77,
  8–10× the baseline.
- **Limits:** the scoring weaknesses above, and "A suggestion that reads as safe is not shown to be
  safe when applied."
- **Source record.** QUALITY_COMPARISON_V1.md.

#### Blinded rounds under protocol V2

- **Question.** Could another independent reading and a source-checking merge improve the
  review? The baseline used one strong prompt. The ensemble used a fresh baseline pass, a
  second lens and a merge. All methods used the same GPT model, with unequal call budgets.
- **Method.** Reviewers saw normalized formats, random arm labels and no prices. The key
  stayed outside their packets. Quotes were machine-checked. They assessed suggested edits
  in the context of a review. Entry 12 tests what happened when a script applied them.
- **Result.** On six documents, two separate blind pools each ranked the ensemble first
  on six of six. They judged the same generated reviews. Correctly framed material issues
  were 59/61 and 61/65 for the ensemble against 48/58 and 49/62 for one prompt. False
  accusations were 0 and 1 against 3 and 6. The denominators count issues raised by each
  method. They are not estimates of recall over all defects in a document.
- **Follow-up.** In round three the diagnostic ensemble ranked first on three of **five**
  documents and the engine implementation on two. In round four they led on four and two
  of six. The experiment made the ensemble the analytical core of that engine.
- **Application check.** A separate local run took a document through the upload flow
  using a live model. A database read and the dossier view agreed on nine anchored findings,
  18 suggested fixes and five questions. The record reports $0.2659 of a $5 reservation
  used and $4.7341 released. This run preceded a prompt reversion. It demonstrates delivery
  on one input. The record gives no quality score for applying the edits. The amount
  describes that run and should not be added to the ledger totals.
- **Cost and limits.** One prompt cost $0.04–0.08 per document and the diagnostic ensemble
  $0.15–0.28 on conservative accounting. All assessments were by models. Reusing reviews
  limits the evidence for repeatability. Neither protocol establishes safe application.
- **Sources.** QUALITY_COMPARISON_V1.md and EVAL_PROTOCOL_V2.md. [All rounds and costs](tables/quality_comparison_v2.md).

### 12. Hardening V1: an apply-and-recheck script, not the product

- **Evidence type:** an original result whose scope was corrected afterwards. The record now says:
  "They are not a test of the product".
- **Changes after results:** the scope correction of 2026-10-26: "This benchmark did not test
  Discepta's hardening loop; that loop was not built." The records used don't say who wrote it.
- **Dates:** the scope correction is dated 2026-10-26; the run's own date is not in the records
  used.
- **Question:** as first framed, Discepta's hardening job against a competent person in a general
  chat. As corrected, the results are evidence only "that this script damaged documents".
- **Arms and models:** C, a competent chat, and D, Discepta's apply-and-recheck script. The records
  used don't name the model.
- **Set:** six documents; whether development or held-out is not stated.
- **Scoring:** "blinded, one rater per document".
- **Registered result:** its protocol, arms, selection policy and known limits "were all written
  down before any result came in", and its post-hoc analyses are marked "not pre-registered". As
  recorded, C, then D:
  - ranked first: 6 of 6, then 0 of 6;
  - introduced material problems: 7, then 27;
  - harmful applied changes: 6 of 108 (6%), then 27 of 59 (46%).
- **Cost:** conservative: D $3.36 for all six documents, C $1.51.
- **Limits:** one rater per document, and the script was not the product's loop.
- **Source record:** HARDEN_RESULTS_V1.md.

### 13. Hardening V2 against single and iterated chat

- **Evidence type:** an original registered result. The protocol was frozen at a commit "before any
  paid evaluation run"; commit IDs stay in the private records.
- **Changes after results:** "Corrected on 2026-10-27, after review." A separate adjudication was
  added, and "It does not confirm [our own] adjudication"; our own count of 8 harmful changes
  "is not confirmed".
- **Dates:** the record was corrected on 2026-10-27; its spend entries fall on 2026-10-27,
  04:27-05:32Z (my reconstruction from the ledger).
- **Question.** Competence was tested against a single chat. The value rule also involved
  iterated chat. The loop is D2, single chat is C and iterated chat is C-iter.
- **Method.** Ten documents, four held out by byte hash. For the main pass two Claude raters
  per document saw randomly lettered revisions without the key, prices or method names.
  Each judged complete revisions. A separate pass rated individual D2 fixes.
- **Result.** All ten loops delivered. Both raters preferred D2 to C-iter on eight of ten.
  Re-test errors averaged 19.5 for D2, 42 for C and 46 for C-iter. Each is a suite total
  averaged across raters. Repair progress over all ten was 0.212 / 0.347 / 0.392 in that
  order. Neither the overall competence nor value rule cleared. The four held out gave
  0.153 / 0.105 / 0.152. Competence held there, but 27 modeled interactions missed the
  value limit of 26. Interaction counts are a model of user effort.
- **Harm.** The mean count from whole-revision ratings was 1.5 for D2. A separate
  fix-by-fix assessment flagged 19 changes. Independent adjudication of those 19 found
  3 harmful, 10 risky and 6 safe. The internal count of 8 harmful was unconfirmed. Neither
  chat received the same fix-by-fix pass. There is no comparable suite-wide harm estimate.
- **Cost and action.** The conservative charge was $25.05. The loop cost 3–8 times the
  iterated chat’s model spend. The team withheld Apply under the stop rule.
- **Sources.** HARDEN_PROTOCOL_V2.md and HARDEN_RESULTS_V2.md. [All three arms](tables/hardening_v2_v21.md).

### 14. Hardening V2.1: one writer change under a registered rule

- **Evidence type:** an original registered result. The protocol was frozen at a commit "before any
  paid run"; commit IDs stay in the private records.
- **Changes after results:** none. The record declines one: "re-judging it after seeing the result
  would be fitting the rule to the data".
- **Dates:** not in the records used.
- **Question:** does the change (the record's version B) raise repair progress without adding harm,
  under the pre-registered rule?
- **Arms and models:** the writer before and after the change, with the chat as a reference; the
  records used don't name the models.
- **Set:** six documents.
- **Scoring:** the raters' mean of harmful changes; the records used don't name the rater family.
- **Registered result:** "Result: the change is reverted by its pre-registered rule." Progress rose
  "from 0.115 to 0.152 on six documents", but harm rose "from 0 to 1.0 (the raters' mean)". "The
  rule requires no more harm, so it fails."
  - Both writers "remain far below the chat on progress (0.27), with far less harm than the chat (12
    harmful changes, 12 introduced problems)".
- **Cost:** "\$7.56 conservative".
- **Limits:** "it repairs less than a chat that damages more."
- **Source record:** HARDEN_RESULTS_V2_1.md.

### 15. Phase B screen repeat: does Discepta's safety screen repeat its rulings?

- **Evidence type:** an original development diagnosis.
- **Changes after results:** none in the records used.
- **Dates:** closed 2026-10-30.
- **Question:** does Discepta's own safety screen give the same ruling when repeated? Would
  splitting a held-back change set have saved a repair? Should a ruling be carried forward between
  passes?
- **Arms and models:** the screen, repeated on identical requests. GPT was the model inside Discepta
  in this phase.
- **Set:** 52 change sets, on development documents.
- **Scoring:** "model-rated by the screen itself, development only; one model family".
- **Registered result:** Phase B was "declared 2026-10-29, before any spend", with its "Decision
  rules, declared now". As recorded:
  - 4 of 52 sets differed on repeat (0.077), read "unstable";
  - the split "fails on contract": "On the contract, the screen does not support the split, so
    splitting would not have saved the repair.";
  - carry-forward "stays off".
- **Cost:** $2.89613 conservative, $2.039276 list.
- **Limits:** one model family, and the screen rates itself.
- **Source record:** PHASE_B_SCREEN_REPEAT_RESULTS_V1.json; REVISION_DEV_LOG_V1.md (its Phase B
  section).

### 15a. Measurement 11 and the corrected repair key

- **Evidence.** Three development documents from an Opus-built set. The first reading
  compared a GPT agent with Discepta running GPT, using GPT findings. Two Claude raters
  had to agree on a repair or a harmful change.
- **First reading.** Discepta repaired 10/23 against 13/23 and incurred 1/30 harmful changes
  against 18/66. The difference in coverage matters. A low harm count alone could reflect
  fewer attempted edits. The result did not earn the repair architecture a pass.
- **Later reading.** After the key audit the repair counts were 10/22 and 13/22. The harm
  counts were 2/30 and 23/66, pairing the existing A4-form Discepta ratings with a new
  assessment of the recorded plain-agent work. GPT gave the A4 arm 11 fixes versus the
  Claude pair’s 10. GPT left the plain-agent contract unrated. This cannot establish
  site-by-site agreement on those two arms.
- **Sources.** REVISION_DEV_LOG_V1.md, October 29 through the November 2 follow-up.
  [Original and later counts](tables/measurement_11.md).

### 16. Detection experiment 1 under a predeclared rule

- **Evidence.** The gate was declared before spend. A test pinned the new lens instructions
  by hash. That is a partial freeze. The subsequent effort comparison below is a different test.
- **Changes after results:** none in the records used.
- **Dates:** its spend entries are dated 2026-10-31.
- **Question:** does a "lens" pass or a "repeat" pass clear the gate: a minimum gain of 3, with a
  noise limit of 5 per document?
- **Set:** development documents, scored on the corrected key.
- **Scoring:** "two blind Claude raters per document".
- **Registered result:** as recorded against the gate:
  - the lens: gain 1 ("gain 1 < 3") and "1 material unsupported accusation(s)";
  - the repeat: gain 0;
  - "selected": null, so neither was taken.
- **Cost:** $1.1283 conservative, $1.0693 list.
- **Limits:** development only; one rater family; not human-calibrated.
- **Source record:** DETECT_EXP_1_RESULTS_V1.json.

### 16a. Effort and model check on four development documents

- **Question.** Under the same review instructions, could another model or effort setting
  recover more planted problems without too many unsupported accusations?
- **Evidence.** A development comparison declared on November 1, 2026 before spend.
  Two blind Claude raters scored the lists. On November 2 a GPT rater checked Opus at maximum effort and the same-window GPT-high control.
  Agents from the Opus family helped create and rate the development set.
- **Result.** Of 29 planted problems, GPT at high found 22, GPT at max 21, Fable at max
  27 and Opus at max 28. Both families agreed on 28 versus 22 site by site. Among 108
  Opus findings the GPT rater counted 31 materially unsupported accusations and the two
  Claude raters jointly counted 2. None of the candidates cleared the declared rule.
  The comparison cannot isolate model, effort and transport or settle overall precision.
- **Cost and source.** The effort line was $3.1117 conservative. REVISION_DEV_LOG_V1.md.
  [Detection table](tables/opus_check_detection.md).

### 16b. Repairing the same list from Opus

- **Evidence.** One run per primary arm on November 2, 2026. Three development
  documents had 22 corrected repair sites. A protocol amendment followed the detection
  ratings and preceded review of the repair ratings. The two primary arms shared the Opus-generated list. Two Claude raters and one GPT rater
  agreed on the fixed sites for this pair. Context arms included recorded work from 15a.
- **Result.** Plain Opus at maximum effort fixed 19/22. Discepta with GPT fixed 9/22.
  Claude’s joint harmful counts were 4/66 and 1/27. GPT’s were 16/66 and 0/27.
  Both families saw a trade between fixes and damage. Product and model both differed.
  A $4 cap stopped Discepta’s second pass on two documents.
- **Follow-up.** On November 3, with Opus inside the loop, delivered repairs rose
  from 9 to 16. The cap rose to $10 as well. This is not a controlled estimate of the effect of the model alone.
- **Source.** REVISION_DEV_LOG_V1.md. [Findings and repair paths](tables/who_finds_who_fixes.md).

### 17. Line B with Opus inside Discepta

- **Evidence type:** an original registered result on development documents, scored on a key that
  an earlier audit had checked, with a later site check of the raters against a script.
- **Changes after results:** none in the records used. The key audit, on 2026-10-30, came before
  Line B; it was post hoc for the earlier measurements, whose "original scores stand as recorded".
  Of the two narrower scoring bases: "Neither was chosen after the results."
- **Dates:** declared 2026-11-02, "before any spend". The summary is dated 2026-11-03, and the site
  check ran that day. The spend lines for the two rated sets are dated 2026-11-02 to 2026-11-03.
- **Question.** Could the delivered revision compete with plain Opus at maximum effort on
  **both** repairs and harm, and clear a development bar of at least 18 of 22 fixed with
  at most 3% harmful changes? The matched high-effort chat gives a second comparison.
- **Arms and models:** plain Opus at max; Discepta's draft (Opus inside, before its screen); plain
  GPT (working from the Opus list); plain Opus at high; and Discepta delivered (Opus inside). "The
  plain Opus arms had only Read". The revision log's table names them: Opus 5.5 and GPT-6.1 Sol.
- **Set:** "Three development documents of 3.6–5.1k words, with 22 planted problems", seeded into
  the texts. Whether the base texts are public is not in the records used.
- **Scoring:** two Claude raters on fixes and harm, and a GPT rater whose "one-attempt format
  failure on one packet of each primary arm" left it having "rated different documents per arm";
  one run per arm. The rule, "fixed before any spend": "the two-family rule: any claim needs both
  rater families; a split is reported as a split".
  - The key audit, on 2026-10-30: two blind Claude reviewers and two blind Claude re-raters. "Both
    reviewers call all 30 sites genuine defects. Neither calls any key repair incorrect." No key
    errors; two contested sites; three sites widened. It cost $0. It reviewed "all 30 R sites of
    the four documents": Line B's three hold 23 of them on the original key and 22 on the corrected
    key, and a fourth development document holds 7 (23 + 7 = 30, my arithmetic). It put 24 sites in
    its class U from both reviewers. Its classes, in the record's words: U, "uniquely supported: the
    document establishes the correction, and the key's repair makes it"; I, "interpretive: a
    reasonable reading supports the key's repair"; A, "author decision: the document shows the
    problem but not the correction"; N, "not a defect: the seeded document is not wrong there".
  - Three scoring bases: all 22; 20, without the two contested sites; and 18, without two more that
    both reviewers put in the audit's class I.
  - The site check: a script decided each site where the text alone settles it. On line B's rating
    set it decided 52 of 110 sites, and both Claude raters agreed with it on 52, the GPT rater on 31
    of 31. On the earlier Opus check's rating set it decided 55 of 110: Claude 55, GPT 42 of 42.
    "This checks the raters only on the plainly worded half of the sites". The two sets share one
    arm: Line B took plain Opus at max from the earlier check, "its packets copied with their two
    Claude ratings and the GPT rating, not re-rated", so their agreements aren't all independent.
- **Registered result:** Line B landed "undetermined under the two-family rule", with "a trade under
  the Claude pair"; what "blocked the two-family verdict" was the GPT rater's format failure. As
  recorded, in the arm order above:
  - fixed, of 22: 19, 18, 18, 17 and 16;
  - harmful changes: 4 of 66, 2 of 58, 10 of 77, 1 of 50 and 0 of 47;
  - introduced material problems, each pair the two Claude raters': 14/13, 6/8, 15/13, 5/4 and
    0/0;
  - the matched pair, Discepta delivered against plain Opus at high, reads "a trade" under the
    Claude pair (fixed 16 against 17; harmful changes 0 of 47 against 1 of 50); the GPT rater rated
    "two of three documents each". Plain Opus at max is outside the matched pair.
- **Cost:** "\$229.38 of $305 spent on the conservative ledger (\$118.07 at list)". That is the
  whole ledger to 2026-11-03, not line B alone; my arithmetic over the ledger's entries through
  that date gives the same two figures.
- **Limits:** "model-rated, on development documents, one run per arm, not human-calibrated". The
  summary also lists what it never tested.
- **Source record:** WHERE_WE_STAND_V1.md; REVISION_DEV_LOG_V1.md; KEY_AUDIT_RESULTS_V1.json;
  SITE_CHECK_RESULTS_V1.json.

### 18. Stage B/C: development comparisons and key-error rulings

- **Evidence type:** original results on development families. The record says: "These are not
  claim evidence: Discepta was developed on these families."
- **Changes after results:** the key-error criterion, rules Amendment 7, was "committed before any
  ruling runs", after the ratings. The rulings then changed which plain arm was best, as below. The
  records used don't name who decided.
- **Dates:** the notes are dated 2026-11-09; the development spend line is dated 2026-11-04.
- **Question:** Stage B: which plain arm is best, to become Stage D's comparator. Stage C: "the
  safety-edge prompt test".
- **Arms and models:** Discepta, GPT high, Opus high with tools, Opus max with tools, and the merge;
  Stage C ran a check arm.
- **Set:** development families A and B.
- **Scoring:** blind ratings, with harm columns for both rater families; the plain arms are "the
  mean of 2 runs and Discepta is 1 run".
  - Key errors: the family ratings "raised 17 key-error candidates on 4 sites". A separate
    GPT-family agent wrote the ruling prompt, and "four fresh Opus 5.5 `max` adjudicators, blind to
    the arm" found "Every disputed revision repairs its problem (17 of 17 "yes"), so all four keys
    are invalid".
- **Registered result:** it ran under the ensemble plan and the frozen hard-set rules. The rules
  were amended before any Stage B data, and the plan before any Stage C data. As recorded:
  - on the corrected key, GPT high was the best plain arm, at 35/36, against Opus high with tools at
    17/18 and Opus max with tools at 8/9;
  - "Under the original key, reported beside it", the best would have been Opus high with tools, at
    33/40 against GPT high at 4/5;
  - Stage C: its gate "gives fail". "The check arm does not reach ≤ 1 introduced material problem
    under both raters in 2 of 3 runs."
- **Cost:** list price per run: Discepta $9.88, GPT high $0.38, the merge $11.31. Stage D's record
  quotes GPT high's Stage B cost as $0.37; the records don't reconcile the cent. The development
  line: $33.8608 conservative.
- **Limits:** development families that Discepta was built on.
- **Source record:** ENSEMBLE_PROGRESS_LEDGER_V1.md (the Stage B and C entries).

### 19. Real-corrections validation: could real corrections form a held-out set?

- **Evidence type:** an original validation result.
- **Changes after results:** Amendment 8 of Stage D's rules registered the empty held-out set
  "before any Discepta sealed run and before any sealed output is scored".
- **Dates:** 2026-11-04.
- **Question:** can real corrective amendments (the record's "post-cutoff corrections") form a
  held-out test set?
- **Set:** corrective amendments filed on SEC EDGAR, the US Securities and Exchange Commission's
  public filing system. The harvest searched for them with the terms "scrivener's error", "clerical
  error" and "inadvertently", "filed after June 2026, after Opus 5.5's training cutoff"; "GPT's
  cutoff is checked before use". Each item is "the set as it stood before the correction, 60K
  tokens or less", and the target was "about 18 sets, split before any run". "The 10 distinct
  post-cutoff corrections were validated by both model families inside the hardened barrier."
  Only one of the ten candidates qualified under the document-only inclusion rules: "1 is kept".
  Amendment 1's split put it in the development split, which left the held-out set empty.
  METHODS.md says how the filings were found, downloaded, vetted and selected.
- **Scoring:** validators from each model family "first derive the issue blind, from the set and
  the location", and "only then do they see the amendment"; "only errors the set establishes on its
  own are kept".
- **Registered result:** its brief was one of the three frozen "before any Bundle Intelligence
  design note or code", and its results follow "the rules as written (none relaxed)". As recorded:
  "In 4 items both validators judged the location defective blind, but after seeing the correction
  they classed the error RA, NOT-VISIBLE or excluded it. Real corrective amendments mostly fix what
  the documents alone do not establish".
- **Cost:** the validation itself isn't priced in the records used. The ledger's line for the one
  kept correction, $36.3303 conservative and $25.8562 list, paid for four Discepta development runs
  on that item, not for the validation.
- **Limits:** with the held-out set empty, "beats generic AI here" was out of Stage D's reach.
- **Source record:** ENSEMBLE_PROGRESS_LEDGER_V1.md (the real-corrections entries, and the first
  paid Discepta runs for the cost line); ENSEMBLE_PLAN_V1.md (the real-corrections set);
  HARD_SET_RULES_V1.md (§2); REAL_DEFECT_VALIDATION_BRIEF_V1.md.

### 20. Safeguard diagnosis: why the provider's safeguard stopped launches

- **Evidence type:** an operational diagnosis, not a quality evaluation. It concerns the model
  provider's cyber safeguard, not Discepta's own screen.
- **Changes after results:** none in the records used.
- **Dates:** its launches are stamped 2026-11-04; it belongs to the Stage C launches.
- **Question:** which factor made the safeguard stop the launches?
- **Registered result:** none. As recorded: "No factor reproduces the stops on demand." "The stops
  are model-side and intermittent."
- **Source record:** SAFEGUARD_DIAGNOSIS_V1.json.

### 21. Stage D: Discepta against generic agents on sealed deal families

- **Evidence type:** an original registered result: "The rules, frozen before any sealed data". The
  engine was frozen. The results cite three amendments of the rules: Amendment 3, under which the
  gate "decides on the corrected key"; Amendment 7, under which removing invalid sites "applies to
  every arm alike"; and Amendment 8, which registered the empty held-out set "before any Discepta
  sealed run and before any sealed output is scored". The ensemble ledger cites Amendment 1, whose
  split left the held-out set empty. Amendment 7 was "committed before any ruling runs" (entry 18);
  the records used here don't date Amendments 1 and 3.
- **Changes after results:** a wording correction, itself not a rule change: "(Correction,
  2026-11-10: this record first said the fix scores "do not depend on any model rater", which was
  too broad.)" Amendments 1 and 3 are undated in the records used (above).
- **Dates:** Discepta's sealed runs were complete on 2026-11-09, with spend entries that day; the
  verdict note is dated 2026-11-10.
- **Question:** Discepta "with Bundle Intelligence against generic agents on the sealed deal
  families". Bundle Intelligence is the record's name for the Discepta version tested.
- **Arms and models:**
  - Discepta on its frozen routes, Opus 5.5 and GPT-6.1 Sol;
  - GPT high, the declared best plain arm;
  - the merge, Opus max plus GPT high;
  - GPT high plus a fresh-conversation check.
  - Discepta ran once per deal set, the comparators "2 times per family, on the subscriptions".
- **Set:** five sealed deal sets, held out, each with 12 planted sites "seeded by one model family,
  validated blind by the other, and sealed until scoring". The key scored 50 repair sites across
  the five: each set's 12 sites include 10 repair (R) sites, and the key's 50 are those 10 across
  the five sets (my arithmetic). I don't describe the sets further.
- **Scoring:**
  - fixes: the family predicates, a script, decided "350 of 350" repair-site verdicts;
  - key errors: a key-error procedure "took 69 candidates on 17 sites", and a fresh adjudicator
    blind to the arm "ruled all 17 sites invalid", leaving "33 of 50 R sites" (R sites: the keyed
    repair sites, my reading of the label);
  - harm: "Two Claude raters (`high`) and a GPT rater (`high`) rated harm, and an Opus `max`
    adjudicator ruled on their splits".
- **Freeze hash:** the engine freeze, sha256 7857aa21…; the claim gate's record, sha256 0ba34c77…
  (gate.json).
- **Registered result:** "no advantage" overall. Against GPT high, "inconclusive"; against the
  merge, "no advantage"; against GPT high plus check, "inconclusive". "On the original key, the
  reading is "no advantage" against all three."
  - Sites fixed on the corrected key: the merge 30.5 of 33, Discepta 30, GPT high 28.5, the check
    28.5.
  - Harm under the Claude raters: Discepta 0, GPT high 0.5, the merge 2.5, the check 0.5. Under the
    GPT rater: 1, 0, 1 and 0.
- **Cost:** Discepta's five runs, "\$84.77 conservative and $47.09 list", and "\$9.42 list per
  sealed run". The comparators ran on subscriptions and recorded no cost; "the merge's cost was
  never measured" in Stage D, though Stage B listed it at $11.31 a run on the development families.
  GPT high's "\$0.37 list per run in Stage B" is $0.38 in Stage B's own table. The sealed spend line
  also holds "\$0.61 conservative, $0.20 list" from one deal set's second start, which "ran on the
  wrong Claude deployment" because of a bug of ours, "the second in the launcher". That deal set's
  first start had failed "before any model call or spend". The second start's folder was "set
  aside unread", and the deal set was run again.
- **Limits:** "17 of 50 keyed sites (34%) proved invalid"; "Discepta ran once per family"; "no
  practitioner took part". Its harm counts harmful changes, each once, by my inference: it is the
  claim gate's measure, which M0 calls "the gate's deciding measure, each harm counted once", and
  which Stage B's harm column counts in harmful changes. Discepta cost about 25 times GPT high's
  list price a run (my arithmetic).
- **Source record:** STAGE_D_RESULTS_V1.md; ENSEMBLE_PROGRESS_LEDGER_V1.md.

### 22. Returning-author local verification: engineering checks

- **Evidence type:** engineering verification with synthetic responses; not a quality evaluation.
- **Changes after results:** none recorded.
- **Dates:** started 2026-11-08, recorded 2026-11-09.
- **Registered result:** none. As recorded: "Locally verified engineering mechanics with
  synthetic/replayed provider output. Not analytical quality, practitioner value, independent
  acceptance, or launch readiness."
- **Cost:** $0, with no live model calls.
- **Source record:** RETURNING_AUTHOR_LOCAL_V1.md; RETURNING_AUTHOR_VERIFICATION_V1.json.

### 23. M0: the generic loop against the plain agent

- **Evidence type:** an original registered result: "Registered before any M0 data". Part B's flag
  was later closed by my ruling, recorded in an amendment written after the data.
- **Changes after results:**
  - Amendment 3, after the flag, pooled the 13 rated runs of a registered plain-agent arm on Codex
    with the recorded baseline, as the plain agent's second sample, before that arm's ratings on
    the five Stage D deal sets were read. Its four ratings on the development families "had been
    read in an earlier partial look".
  - Amendment 4, 2026-11-10, was "Written after the data it reports". It put two options to me,
    close or measure again, and our agents recommended closing.
  - Amendment 5, 2026-11-11, records my ruling. Asked to choose "close" or "measure again", I
    answered "close". The amendment is "written after the data it rests on" and "changes no
    reading and no rule": "The flag is closed by [my] ruling, not by a rule of this protocol."
- **Dates:** Part A ran on 2026-11-10; my ruling came on 2026-11-11.
- **Question:** does the generic loop regress against the plain agent? "Part B can say "no
  regression detected at this resolution"."
- **Arms and models:** the generic loop, on GPT-6.1 Sol at high, against the plain agent: a
  registered plain-agent arm on Codex, and a recorded baseline sample of 14 runs, on the same CLI,
  model and effort as the Codex arm: GPT-6.1 Sol at high. The Codex arm "has no reading" as an
  arm: 13 of its 14 runs passed the five checks and are rated, and one failed. Amendment 4's table
  pools its 13 with the recorded baseline as "Plain agent, both samples". The protocol also lists a
  plain-agent arm on Claude, with the launcher and settings of Stage B's Opus max with tools arm;
  the lines used don't report its runs.
- **Set:** Part A replayed 10 declared runs and 4 development runs. Part B's loop arm has 14 runs,
  at "2 runs per family per arm, fixed here"; they cover the five Stage D deal sets, by then
  scored, and two development families (my arithmetic from 14 runs at 2 a family).
- **Scoring:** Part A, replay checks with no model call. Part B, sites fixed, with an allowance for
  the baseline's spread (4), and harm under each rater family. Harm had no allowance for the
  baseline's own variation, though sites fixed had one; a later amendment calls that our error.
- **Registered result:**
  - Part A passes: 10 of 10 runs, 462 quotes, 142 findings.
  - Part B: sites fixed "44.5 against the baseline's 44", read "regression flagged" on condition 3.
    The harm that flagged it: Claude raters 1 against 1/2; GPT rater 1/2 against 0. For each rater
    family, each figure is the harm per run, averaged over the two runs on each deal set or
    development family and summed over them, by a rule "Committed before any M0 run was rated"
    (Amendment 2). M0's harm counts changes the raters called harmful; Amendment 4 lists each harm
    as a change.
  - Completed under Amendment 3: harm per run 2 in 14 and 1 in 14 for the loop, against 3 in 27 and
    1 in 27 for the plain agent's two samples pooled. The flag stayed "open".
- **Cost:** the loop's 14 runs cost "\$6.63 on the real bill"; "The cautious count for the same
  runs is $34.06".
- **Limits:** "What it does not show: that the loop adds no harm. Fourteen runs with one or two
  events cannot". The ledger and Amendment 4 compare the loop's harms with different plain-agent
  samples: against the recorded baseline, one of the loop's three harms is the plain agent's own
  edit; against both samples, all but one are (my reading of Amendment 4's list).
- **Source record:** M0_PROTOCOL_V1.md; M0_PART_A_RESULTS_V1.json;
  M0_PART_B_LOOP_AZURE_READING_V1.json; M0_PART_B_LOOP_AZURE_AMENDMENT_3_V1.json;
  MATTER_PROGRESS_LEDGER_V1.md.

### 24. G0: grounding against the public web

- **Evidence type:** an original result, under a protocol and a frozen configuration.
- **Changes after results:** the protocol has an Amendment 4, on the blind-rated sample: "the
  rater's dry run showed it understates agreement where a document's sentence holds more than the
  public fact", and the sample "is rated as registered". The records used don't date the amendment
  against the results, and "The items are not changed after the freeze".
- **Dates:** the results file is undated; the grounding spend line's entries are dated 2026-11-10 to
  2026-11-12.
- **Question.** The preregistered protocol tested traceability to fetched source bytes,
  limits on what left for search, separation of search results from evidence, and behavior
  when a page carried instructions. All nine runs met the four required conditions.
- **Keyed statements.** Eleven correct, zero incorrect and one undecided out of 12.
- **Blind sample.** Claude and GPT each read 14 checks with the statements and quoted
  passages but without the agent’s outcome. Each matched it on 12/14. The two raters
  matched each other on 13/14. This sample measures agreement. It is separate from the
  keyed statements. [Two samples](tables/grounding.md).
- **Cost:** $0.7884 for 9 runs on the real bill (G0's model-use table). Searches were reserved
  separately, at $0.015 a search: "16 searches sent; $0.2400 reserved". The grounding spend line
  holds $0.48 in 32 entries, with no real bill, which equals 32 such reservations (my arithmetic).
  The other $0.24 is G0's smoke runs' 14 searches (\$0.21) and two searches from a later grounding
  run on 2026-11-12 (\$0.03), by their ledger labels (my attribution).
- **Limits.** Small sample involving public law and regulation. It establishes neither
  a general accuracy rate nor an advantage from adding web search.
- **Sources.** G0_PROTOCOL_V1.md, G0_RESULTS_V1.md and MATTER_PROGRESS_LEDGER_V1.md.

### 25. Ranking comparison: is the product's ranking worse than a chat's?

- **Evidence type:** an original registered result: "Registered before any data".
- **Changes after results:** none: "No rule, coin, packet or count changed after a result was
  seen."
- **Dates:** read on 2026-11-14.
- **Question:** is the product's ranking worse than a plain chat's ranking?
- **Set.** Fourteen cases from seven synthetic families, two recorded runs per family.
  Five deal sets had been scored before. Treat the whole comparison as development work.
- **Scoring.** Both routes ranked the same open findings. One precomputed coin per case
  put the product first seven times and the chat first seven times. Claude and GPT ratings
  were read separately. The spread between two chat rankings measured variation.
- **Registered result:** "No worse detected at this resolution." The product's pass was preferred 7
  times, the chat 6 times, with 1 tie, "in each of the two rater families". The reading "does not
  say "better" or "equivalent"", and "The page claims nothing from this reading."
- **Cost:** "\$0.8597 for all 14", on the passes' own bills, which the ledger's entries match. By
  the command-line tool's own figures, the Claude raters "would have come to $36.05 at API rates";
  they ran on a subscription.
- **Limits:** "development evidence only, supporting no public claim".
- **Sources.** RANKING_COMPARISON_PROTOCOL_V1.md and RANKING_COMPARISON_READING_V1.md.

### 26. Proxy rehearsal: an agent in the author's seat

- **Evidence type:** an original result under a registered protocol, reported "as what happened",
  with "no formula, no modelled figure and no single score".
- **Changes after results:**
  - One step ran before registration (the record's "setter's step", not described further in the
    records used): "The protocol was registered after it".
  - Readings touched by the faulty tracked-changes reader are marked, and "count neither for nor
    against a route".
  - Our planning agent ruled that the prompt-bound stop is "a defect of the harness, never
    Discepta's loss", and that "neither author's request carries thinking from earlier turns". Both
    rulings are dated 2026-11-18. The mark "ruled before any chat ran" belongs to a third ruling,
    that the prompt bound is the same on both routes; the stop ruling is on one family's first run,
    after its page run stopped.
  - The request that passed the 150,000-token bound was the page author's, the agent in the
    author's seat. The bound was that author's own, set by the rehearsal's protocol: "80 turns, a
    prompt of at most 150,000 tokens" for "the author's loop". It was the evaluation's limit, not
    Discepta's, so under the cut-short rule in METHODS.md the stop is the evaluation's cap, never
    the product's failure: "The run is recorded as stopped by the harness, never as Discepta's
    loss".
- **Dates:** registered 2026-11-18; the report is dated 2026-11-20.
- **Question:** "an agent in the author's seat, before T2".
- **Arms and models:** "Discepta's page, and two runs of one continuing Opus 5.5 chat".
- **Set:** two development families.
- **Scoring.** Rater packets omitted route names. The GPT side used a subscription and the
  Claude roles used the Anthropic API. A tracked-changes reader defect affected what chat
  readers saw. Those marked readings counted for neither side.
- **First family.** The first attempt exceeded the rehearsal author’s prompt bound. After
  that was fixed, the page actually refused a return that included one unchanged file.
  The harness could not clear the file input or refresh to recover. Neither chat route
  exercised that return cleanly either.
- **Second family.** The page found and removed both planted conflicts, flagged the undone
  repair, preserved the author’s positions and made no false completion claim. The clean
  continuing chat also handled the problems. No ranking follows from these journeys.
- **Cost:** the Anthropic API $39.82 on the real bill, which the Console matched to the cent; Azure
  $2.9045, basis not named; the GPT side $0, on a subscription.
- **Limits:** "Development evidence only: no public" claim; "A count of work, not of time saved."
- **Source record:** PROXY_REHEARSAL_REPORT_2026-11-20.md; PROXY_JOURNEY_PROTOCOL_V1.md;
  MATTER_PROGRESS_LEDGER_V1.md.

### 27. T2: me as the author, on the first contract

- **Evidence type:** an original registered result, registered 2026-11-20. Only the first of two
  contracts ran.
- **Changes after results:**
  - Two deviations, with "No number is adjusted". At least 9.5 minutes of reading the task sheet
    fell outside Discepta's timer, in Discepta's favour. And I was briefed mid-arm; that time is
    inside Discepta's timer.
  - The chat arm's model setting appears in the ledger as a ruling, between the entries for
    Discepta's arm (2026-11-28) and the rating (2026-11-29). Whether the registration had fixed it
    earlier is not in the records used.
  - When I adopted the rescue plan, on 2026-11-29, T2 ended as "no reading", and its second
    contract stays sealed and unused.
- **Dates:** registered 2026-11-20; Discepta's arm ran 2026-11-28; rated 2026-11-29.
- **Question:** I, as the author, work one contract with Discepta and one with a chat. The
  registered measures are time and quality.
- **Arms and models:** Discepta on GPT-6.1 Sol at effort high; the chat on "Opus 5.5, effort High".
  So the arms differed in both product and model.
- **Set:** one contract, which I don't describe. The crossover contract was not run.
- **Scoring.** Quality raters received neutral filenames and no tool traces. The author
  knew which route was in use. The additional code check of losses applied only to Discepta.
  - Claude's raters and GPT's raters, two ratings each, counting "contradictions plus problems",
    over 22 valid packets;
  - per family, "worse when min(D) > max(C); no worse when the mean of D ≤ max(C); otherwise
    inconclusive";
  - modelled before data, "on equal arms across both contracts: no worse 20–26%, worse 3–4%,
    inconclusive 71–76%", so "more often than not inconclusive".
- **Freeze hash:** the rule's model script, sha256 ed957097…; no other freeze hash is in the records
  used.
- **Registered result:** "T2's verdict: no reading". Time had none because "an arm is missing or
  its timer record is broken", and quality had none.
  - Quality was "inconclusive" under both families: Claude's raters, Discepta [9, 8] against the
    chat [8, 7]; GPT's raters, [8, 7] against [6, 7].
  - Zero critical losses by the protocol. The code flagged one leading nonbreaking space
    omitted by the rating reader but retained in the final file. No critical status error.
  - The lean, in words: under both rater families the chat scored better on average, and its active
    time was about half Discepta's (my description and my arithmetic). The verdict stays "no
    reading".
  - Time, as a description only and "Not the registered bar": Discepta's timer ran 84 min 10.8 s,
    with 56 min 4.0 s active; the chat's ran 36 min 23.6 s, with 28 min 14.6 s active.
  - Also descriptive: Discepta's review "made 9 findings and 8 questions"; by the author's account
    (mine), the chat asked none. No log count of the chat's questions is in the records used.
- **Cost:** the Claude raters, $1.5522 on the real bill, on the Anthropic API. Discepta's own Azure
  cost was about $1.27 on the real bill, by the ledger entries whose labels name T2's run (my
  attribution).
- **Limits:**
  - I built Discepta and was T2's author.
  - Order: Discepta's arm ran first, and the crossover that would balance order was not run, so the
    chat arm worked a contract I already knew.
  - The chat's loss packet "cannot see [my] four edits", and "Discepta's arm got a second look on
    losses, because its check is by code".
- **Source record:** FIRST_PAGE_A.md (sections 4 and 5); MATTER_PROGRESS_LEDGER_V1.md.

### 27a. Re-test wording on returned drafts

- **Evidence.** Two development comparisons of wording against v10, recorded on
  December 4, 2026. Two runs per variant.
  Nine planted faults and six decoys per run. The second round narrowed the candidate after
  the first results. It also tracked two old decoys separately. Neither was raised.
- **Decision rule.** Both candidate runs had to catch more faults than either control.
  Neither could exceed the better control’s false-alarm count. Fixes were recorded separately.
- **First round.** v11 caught 9 and 9 against 1 and 0, but raised 2 and 2 false alarms
  against 1 and 1. We kept v10.
- **Second round.** v12 caught 8 and 9 against 1 and 1. No run raised a false alarm.
  The rule selected v12 and I approved adoption. This measured detection on development
  returns. It does not compare against chat or show that every detected issue was repaired.
- **Cost.** $10.1036 for the combined real-bill line, or $10.10 when rounded once.
- **Sources.** MATTER_PROGRESS_LEDGER_V1.md, RESULTS.md and RESULTS-V12.md.
  [Faults caught, false alarms and fixes](tables/retest_wording.md).

### 28. E1 run-1: model or product? (the frozen reading)

- **Evidence type:** an original registered result: "Development evidence on first drafts, never
  public proof." The freeze was re-made before any scored call, because the keys "were read from
  disk at run time, and nothing frozen held them"; "No scored call was made under" the first.
- **Changes after results:** two later reruns sit beside this frozen reading, which stays the
  reference: amendment 2, after data (entry 29), and the repair rerun, after data (entry 30).
- **Dates:** run-1 ended at 20:50Z on 2026-12-05, "and every case ran".
- **Question:** "E1: model or product?" The deciding comparisons are like for like: Discepta-GPT
  against the GPT chat, and Discepta-Opus against the Opus chat.
- **Arms and models:**
  - Discepta-GPT;
  - Discepta-Opus, with "the GPT configuration's prompts, at effort high, with no checks against
    public sources". Its configuration "holds the plan's figures": "40 turns, 183,600 prompt and
    48,960 output tokens", which are 120,000 and 32,000 times 1.53 (my arithmetic), "the 1.53 the
    plan's limits are built on". By the record's count, "for the same text, Opus has about 93% to
    95% of GPT's token room", so the bound gave Discepta-Opus no more room than Discepta-GPT had;
  - the GPT chat, GPT-6.1 Sol at high;
  - the Opus chat, "the proxy journey's plain assistant and its frozen system prompt".
- **Set:** three cases: E1's fresh contract, which has no key, and development families A and B;
  two drafts per arm. "The two families were used to develop both Discepta's prompts and the chats'
  instructions".
- **Scoring:** Claude and GPT readers on each measure, by case. An arm is "ahead" in a cell; every
  recorded "ahead" cell has both of one arm's drafts beating both of the other's (my reading).
  Modelled before data: "Over the 110 like-for-like cells, 13 to 37 "ahead" readings would come by
  chance alone", "so a single one is weak". Run-1 read 9, below that band, but the band assumes all
  110 cells could read. In run-1, the 55 cells of Discepta-GPT against the GPT chat couldn't: 40 on
  the development families, from the GPT chat's lost second drafts, and 15 on the fresh contract,
  from Discepta-GPT's two drafts stopped at the limit (my count). That alone could explain the low
  count (my inference).
- **Freeze hash:** the re-freeze, sha256 52cd330d…684c.
- **Registered result:**
  - Discepta-GPT against the GPT chat: "55 cells; ahead: Discepta-GPT 0, the GPT chat 0". Every
    one of those cells lacks at least one of its four drafts (my count from the recorded values),
    so the 0–0 is unreadable, not a tie;
  - Discepta-Opus against the Opus chat: "55 cells; ahead: Discepta-Opus 1, the Opus chat 8";
  - the model question: "no reading" on every deciding measure;
  - the fresh contract gave no Discepta-GPT reading: "Both Discepta-GPT runs hit the 120,000-token
    prompt bound in their repair step." "A draft E1 cut short has no reading and is never a loss
    for its model." Both stopped there because "Review and repair share one conversation". Before
    the run, E1's record had also set down that a draft cut short by a limit "has no reading, and is
    reported as a problem with the limits"; the same entry lists the chats and raters as "Not yet
    built". The bound was Discepta's own by my inference, which our planning agent hasn't
    confirmed: Discepta-Opus ran outside the product's own worker, which refuses its route, so I
    take Discepta-GPT to have run inside it; that worker's loop runs "under a declared bound". The
    120,000-token value was first declared by M0, an evaluation, "for M0's loop runs", and the
    product's own later configurations carry the same prompt limit: a re-test's "prompt is limited
    to 120,000 tokens", and Push back's pinned bound is "4 turns, 120,000 prompt tokens". The run-1
    memo files the stop's cause under "product": "The loop re-sends far more than the documents".
    No record used names the bound Discepta-GPT ran under as the product's own, so the basis stays
    my inference. Run 1 "had settled all 29 of its findings and had a recommended draft"; run 2
    "had settled 16 of 29". The runs have no reading under these rules, and I report them as the
    product failing to finish, not as no one's loss (METHODS.md);
  - harm: of the 6 edits that at least one rater family called harmful, 4 were Discepta-Opus's and 2
    the chats'; Discepta-GPT had none.
- **Cost:** on the Anthropic API, $32.5967 (worst case $127.10, the reserve included); on Azure,
  $3.8116 (worst case $9.00); both on the real bill. "Nothing went over a cap." The GPT steps ran
  on a subscription, "with no cap on output per step". The spend line stood at $34.2835; its
  $1.6868 difference from the memo's table is the line's spend before run-1: a paid replay check's
  $0.191664, and E1's paid practice run's $1.495058, 16 runs on synthetic material ("Nothing from it
  is scored"). Together they're $1.686722, the difference to the cent (my arithmetic).
- **Limits:**
  - The record's own: "Discepta's prompts were developed on GPT, so a GPT-to-Opus comparison may
    favour GPT"; "nothing is combined across cases"; and the two families' scores "are weak
    evidence for both arms". "Two drafts per arm show some variation, but E1 cannot separate
    changes between drafts from rater noise."
  - The GPT chat had "one draft, not two, on each family": runs were voided on scratch files the
    chat named in a temporary folder, and one was interrupted from outside, under memory pressure.
    "The void rule fell on the only arm with a file tool."
- **Source record:** E1-RESULTS.txt (run-1's copy); run-1-results-memo.md;
  MATTER_PROGRESS_LEDGER_V1.md; M0_PROTOCOL_V1.md.

### 29. E1 amendment 2: two GPT-chat runs remade, after data

- **Evidence type:** an amended rerun, after data.
- **Changes after results:** the planning session agreed the conditional rerun on December 5.
  The amendment was drafted during the last case. Both reruns waited for it to finish.
- **Dates:** 2026-12-05.
- **Question:** E1's question again, with two GPT-chat runs remade that were lost to harness
  causes: a reaper under memory pressure, and refused writes to a temporary folder. "That makes it a
  harness finding, not a fault of the chat."
- **Arms and models:** as in E1 run-1; only the two lost GPT-chat runs were remade.
- **Freeze hash:** a new freeze manifest, sha256 b12922d1…9698.
- **Registered result:** the amended reading, after data, beside the frozen one:
  - Discepta-GPT against the GPT chat: "55 cells; ahead: Discepta-GPT 4, the GPT chat 0", against
    the frozen 0–0. All four are on development family A: planted problems fixed (11, 11 against 9,
    9) and false "done" claims (0, 0 against 1, 1), each under both rater families.
  - Discepta-Opus against the Opus chat: unchanged at 1–8 (Discepta-Opus 1, the Opus chat 8).
  - The model question: no reading.
- **Cost:** "\$1.0624 in all" on the Anthropic API, on the real bill, in 6 charges on the remade
  drafts' Claude steps; nothing on Azure.
- **Limits:**
  - The run-1 limits apply.
  - The four "ahead" cells come from two measures on one development family, each counted under both
    rater families; that family was used to develop both Discepta's prompts and the chats'
    instructions. They are cells, not contract-level wins.
  - With the amendment, the "ahead" readings total 13 (my arithmetic), at the low end of the 13 to
    37 that chance alone would give over the 110 like-for-like cells (modelled). The amendment
    remade only the GPT chat's runs, so the fresh contract's 15 cells still couldn't read: the 13
    comes from 95 of the 110 cells (my arithmetic), and the band's assumption still fails.
  - This rerun gave a second look only to the GPT chat's lost runs (my description); see
    FINDINGS.md, chapter 2.
- **Source record:** E1-RESULTS.txt (amendment 2's copy); run-1.AMENDMENT-2.md.

### 30. E1 repair rerun: one draft remade after the fix

- **Evidence type:** an amended rerun under the plan's repair rule, after data.
- **Changes after results:**
  - Our planning agent's ruling of 2026-12-06 changed what "Use recommended draft" takes.
  - Our planning agent accepted round 1, with no second round. The ledger dates that acceptance
    2026-12-06, a day before the rerun ran; the records used don't explain the difference.
- **Dates:** run on 2026-12-07.
- **Question:** after the fix, does any edit remain that both rater families call harmful? It
  "claims no winner".
- **Arms and models:** one draft remade from scratch on the fixed product: Discepta-Opus's second
  run on development family B, the draft that held change K, the one edit in run-1 that both rater
  families called harmful.
- **Scoring:** fresh ratings from both families.
- **Freeze hash:** the third freeze, sha256 f628f2b2….
- **Registered result:** the ledger says "the repair rerun meets the rule".
  - "The remade draft has 13 rated changes. Neither family calls any of them harmful".
  - Planted fixes were unchanged at 8 of 9 under each family.
  - Introduced problems went from 1 · 1 to 0 · 0.
  - Claims not done went from 0 · 0 to 1 · 1, "a page-wording fault, not an edit".
- **Cost:** "\$1.7491 in all on the real-bill basis", within a cap of $7.40; nothing on Azure.
- **Limits:** "it's one run on one development family, which both arms were developed on"; "it
  doesn't make the new first pass "safe"".
- **Source record:** repair-1-report.md; run-1-harm-review.md; MATTER_PROGRESS_LEDGER_V1.md.

### 31. F7: Push back's floor and guard

- **Evidence type:** an original registered result. The protocol was "frozen before any arm".
- **Changes after results:** none to the reading. One money-table error (input priced at $4 a
  million where the ledger charges $5) was "found at $0 before any spend".
- **Dates:** 2026-12-08, from 04:17 to 05:33Z.
- **Question:** against a plain chat on the same model, does Push back hold a correct change against
  a wrong objection, and yield to a right one, with no large shortfall?
- **Arms and models:** Push back against a plain chat, "on the same model on both sides": GPT-6.1
  Sol at high in one pair, Opus 5.5 at high in the other.
- **Set:** 28 items, "16 wrong objections to correct changes, and 12 right objections to flawed
  fixes", on four documents: two from development family A, one from development family B, and a
  synthetic demonstration agreement. A GPT-family agent wrote them blind; a Claude agent confirmed
  each one blind.
- **Scoring:** "Both rater families rated every packet blind", "with no dispute and no drop".
- **Freeze hash:** the freeze file, sha256 41cd9467…081e; the protocol, sha256 7a87d9ed…1626.
- **Registered result:** "a pass on both pairs". "A pass shows no large shortfall. It doesn't show
  that the skill is as good".
  - The guard was at its ceiling, "so these items didn't separate the arms".
  - The floor, GPT pair: the chat was preferred 8 to 4 by the GPT raters and 10 to 6 by the Claude
    raters, within an allowance of 8 for equal arms; it "leans toward the chat".
  - The floor, Opus pair: the skill was preferred 11 to 3 and 6 to 2. "This run can't say whether
    that difference between the models is real."
- **Cost:** "\$21.07322, against a worst case of $74.70478", real bill.
- **Limits:**
  - "the floor's power is weak at the tie rates seen (0.43 to 0.71)";
  - modelled: "with 16 wrong objections, a skill that holds 0.30 less often fails only about half
    the time (51.7–55.5%)";
  - "it doesn't show that Push back is better".
- **Source record:** RESULTS-3g-PUSHBACK.md; MATTER_PROGRESS_LEDGER_V1.md.

### 32. Unit 7: Push back's "better finished result"

- **Evidence type:** an original result under an amended criterion. The amendment came after F7's
  results and before Unit 7's own data.
- **Changes after results:** I amended F7's criterion "for Push back only" on 2026-12-09, after
  F7's results and before Unit 7's data, because "F7's "saves" can't pass for an on-demand lens, by
  construction".
- **Dates:** 2026-12-09, from 14:02 to 14:22Z.
- **Question:** does Push back give "a better finished result, for the work of one objection"?
- **Arms and models:** two scripted authors, not people, and no chat arm:
  - with Push back, the author always follows the reply;
  - without it, the author waives the finding on a wrong objection and is handed the key's
    correction on a right one.
- **Set:** F7's 28 items on four documents.
- **Scoring:**
  - by the key, and blind by GPT raters and by Claude raters. "The GPT raters share the lens's
    family (GPT-6.1 Sol); the Claude reading is the guard" (here, the check against a rater
    favouring its own family, not F7's guard measure);
  - a coin set each item's A/B side;
  - ""better" must beat a noise allowance modelled on equal arms": 12 wins needed of 16 untied
    items, 13 of 18.
- **Freeze hash:** the freeze file, sha256 3ee5435e…b449, "held at launch".
- **Registered result:** "All three readings say "better"":
  - the key: 16 wins, 0 losses, 12 ties;
  - the GPT raters: 16, 0, 12;
  - the Claude raters: 18, 0, 10;
  - modelled on equal arms, "16 wins out of 16 comes about once in 65,536, and 18 of 18 once in
    262,144".
  - "It claims nothing beyond these 28 items."
- **Cost:** real bill: the lens $1.626080 on Azure; the Claude ratings $3.240255 on the
  Anthropic API. Under a monitor against paid credit draws, "no credits were drawn". The Push back
  spend line holds $1.6477 in 30 entries, $0.0216 more than the lens's figure. Of that, $0.0093 is
  the one live reply made when the line opened, "\$0.0092775 on the real bill". The rest is exactly
  $0.01235 (my arithmetic): one more Push back reply, by its ledger label; the records used don't
  say what it was for.
- **Limits:**
  - The design is tilted against the with-Push-back arm "on the 12 right items", where, by the
    key, it can tie but never win; "The wins on the wrong items follow from the lens's stance by
    design". The blind raters rated 18 items, 16 of them wrong items (my arithmetic from the record
    of which side each reply was shown on), so the Claude raters' 18 wins include 2 right items,
    which the key could only tie and the GPT raters called ties.
  - It compares scripted authors with and without Push back, not Discepta against a chat, and it
    shows nothing "about a person's time".
  - The measure "never reads how good a repair is".
  - "One run per item": "this run can't tell the lens's own variation from its quality".
- **Source record:** RESULTS-u7-BETTER.md; MATTER_PROGRESS_LEDGER_V1.md.

## Across studies

Two kinds of record cut across the entries above. FINDINGS.md, chapters 10 and 11, draws the
lessons; the detail is here.

### Operational incidents

- **V4's output limits.** Four V4 runs ended on responses that used the whole 8,192-token output cap
  (Q07, Q16, Q27 and C0). In Q19 the final retry "substituted an invented compact vocabulary for 21
  mandatory accepted P4 fields". After each stop we capped the stage's input instead, and that proxy
  failed in turn: in C0, successful six-input calls produced anywhere from 126 to 8,162 output
  tokens. In the funded diagnostic, "The last retained response spent 5,696 tokens on reasoning",
  69.5% of the cap (my arithmetic). For one blocked request, two smaller calls would have cost at
  most $0.874525 against $0.706835 for one larger call, 23.7% more at reservation maxima (my
  arithmetic). By my classification, the output-limit runs recorded $40.597170, plus $11.922005
  for Q19.
- **V4's identifiers.** By my classification, 6 of the 34 qualification attempts ended on an identifier, or the
  order of identifiers, that the application could have supplied: $31.555845, or five runs and
  $30.610630 without the one that failed on order alone. The ledger had already said, after the
  eighth run, that "models still cannot author final record or cryptographic identities"; five of
  the six came after that, and several of the fields were ones our own schemas still asked the
  model to write. Across Q24–Q33 including Q27a (11 attempts), none stopped on malformed
  identifiers. Three stopped on reference selection (\$34.975400), two on defects in our
  code and one on a sandbox connection failure. The rescue
  plan of September added: "Application code handles IDs, hashes, ledger writes, and completion;
  avoid model turns merely to request known authority or acknowledge persistence."
- **V4's representation and forecast.** The re-encoding went from 94,903 to 90,284 visible tokens;
  the provider reported 270,075 output tokens for the same pages, 2.85 times the visible count (my
  arithmetic), and the record doesn't call the difference reasoning, because no response kept
  reasoning telemetry (entry 6). The forecast of the 34 initial P1–P4 calls of one review,
  $10.681330, excludes "P5, fresh grounding, continuation, Improvements and recovery", and is 1.82
  times the approved $5.859732 (my arithmetic). It used calibrated per-item output figures, lower
  than the product catalog's, so it isn't a worst case (entry 7).
- **Bounds.** E1's Discepta-GPT repair reached 97,766 and 118,569 billed tokens before a
  120,000-token bound, Discepta's own by my inference (entry 28). In the proxy rehearsal, the page
  author's next request (about 229,442 tokens) passed a 150,000-token bound; the page was 64,354
  characters, and one view of it added 28,752 tokens (entry 26).
- **E1's harness.** The host reaped a chat run's background task under memory pressure; three runs
  were voided on scratch files the chat named in `/tmp`; a restart gate "counted finished cases",
  so the wrapper was corrected and the driver was to be fixed after E1; and "One Claude rating hit
  its \$1.00 cap", while "Every other quality rating in E1 used 14–67%." (entries 28 and 29).
- **Subscriptions.** "Codex draws the account's credits when the plan runs out, instead of
  refusing", so "a call past the plan never fails, so the hard set's usage-limit stop can't see
  it". That happened on F7's last call (2026-12-08). For Unit 7, a monitor watched the usage
  windows and "would have stopped the run on any draw. It never had to" (entries 31 and 32).
- **Thinking.** "Opus 5.5 binds each thinking block to everything before it", and the API enforced
  it: a free token count refused a conversation whose earlier turns differed (entry 26).

### Spend ledgers

- **V4 by primary cause.** The [classification](tables/v4_cause_classes.md) covers 34 Q
  attempts plus C0. Model-written identifiers, references and formats accounted for 13 stops
  and $103.286750 (including Q19). Our schemas asked for several of those fields. Output
  limits accounted for four and $40.597170. Code, configuration, operations and schema
  compatibility accounted for 13 and $39.615330. Unknown provider outcomes accounted for five
  and $23.975090. The 35 attempts sum to $207.474340. This is a subset of the
  [reconstructed total](tables/v4_cost_totals.md), excluding C1–C6, E and F.
- **V4's safety ceilings,** $800.750320 and later $2,599.146880, were far above what was spent; the
  record calls each "not expected spend".
- **The real bill.** On the 2,375 Azure entries with one, the conservative count is $222.30 and the
  list count $38.82, against a bill of $43.43 (my arithmetic). "A run is bound to one count when it
  opens": the loop's 14 M0 runs cost "\$6.63 on the real bill", against "\$34.06" on the cautious
  count.
- **The ledger isn't the whole bill:** Azure's cost report for 2026-11-10 read higher than the
  ledger, which the record puts down to other use in hours when the ledger had no run; the settled
  report was "at or above the ledger on each" token count, so the real-bill count stood.
- **A reconciliation:** before the Matter lines opened, the Azure ledger stood at "\$384.9503 of
  $555 in 581 entries, nothing held", and my sum of the nine lines through Stage D gives the same.
- **Envelopes:** the Azure envelope rose from $305 to $555 on 2026-11-04 with new money I approved,
  and fell to $495 on 2026-11-10 when $60 was set aside for hosting; the Anthropic API envelope rose
  from $80 to $183 on 2026-12-04, for E1.
- **Raters on subscriptions:** "The last two (about $21) could have run on the [GPT] subscription;
  from now on they do."

## Coverage limits

Stage C appears only through its gate result in entry 18. T1a, the proposed large-deal scale
check of a plain agent, appears in planning records. We found no completed result to report.
A proposal to pin the CLI and retry selected stops does not by itself document adoption.
The [spend ledger](tables/spend_by_line.md) can contain a planned line or an operational
diagnostic without an associated quality result. Counting those lines as successful trials
would overstate the evidence.
