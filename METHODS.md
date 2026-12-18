# Methods

This guide explains the evaluation methods behind
[FINDINGS.md](FINDINGS.md) and explains which controls each study used.
[STUDIES.md](STUDIES.md) gives their full descriptions and source records.

**The controls varied by study.** The table below records where a plan was frozen, who
rated the work, what the raters could see and when a rule changed. Some amendments
came after results. In V4 the pipeline made internal decisions about proposed findings.
It never delivered a signed live dossier for the planned quality comparison. The later
rating procedures apply only to the studies that actually used them.

The demo in `demo/` shows the method on synthetic data. It doesn't reproduce the historical results,
and where its rules differ from a study's registered rule, the study's rule is the one described
here.

## The methods

1. **Freezes by sha256 before any data.** A study's protocol, items, keys and code are fixed in
   files whose sha256 is recorded before the first scored call; a run refuses to start if they no
   longer match. Freezes by sha256 appear before Stage D: Hardening V2's four held-out documents
   were "frozen by bytes sha256". Other early studies froze at a code commit, or the sources used
   show no freeze. Keys became frozen, scored material before E1's scored runs (FINDINGS.md,
   chapter 5). In V4, code commits, checkpoints and spending grants carried sha256 roots, but none
   of them was a frozen evaluation protocol. The freeze hashes that exist are in STUDIES.md.
2. **Hash-coin blinding.** A coin taken from a hash decides which arm's output a rater sees as "A".
   No historical record used here names a hash coin. The ranking comparison names a coin, and Unit 7
   used one to set which side each with-Push-back reply appeared on, but neither record says how the
   coin was made. Other studies were rated "blind" by means they don't state. The hash coin is the
   demo's illustration, not a method the studies registered.
3. **Two rater families, read separately.** Claude raters and GPT raters, from Stage B on; earlier
   studies used one family, or one rater per document. The studies read each family separately and
   mostly claim a difference only when both families agree. In practice, two studies also counted
   readings that rest on the Claude raters alone. E1 counted a cell "ahead" under either family: in
   its Discepta-Opus comparison, seven of the nine "ahead" cells, six of the chat's 8 and
   Discepta-Opus's 1, are Claude-only (my count). And Line B reported "a trade under the Claude
   pair" beside its registered landing, "undetermined under the two-family rule". They didn't
   register a per-item dispute rule.
   Two rules settle splits: in Stage D an Opus max adjudicator ruled on the raters' splits on harm,
   and E1's harm rule needs both families to call an edit harmful.
4. **A noise allowance modelled on equal arms before data.** Before any data, the protocol models how
   often its own rule would read a difference between two equal arms, and claims only beyond that.
   This appears in T2, E1, F7 and Unit 7. The ranking comparison, registered before data, measured
   its allowance from the chats' own spread between their two runs instead of modelling it. M0 gave
   sites fixed an allowance for the baseline's spread but gave harm none.
5. **Key audits under rules fixed before results.** A key is the set of planted sites and the
   scripted test of each repair. The key audit of four development documents, three of them
   Line B's, was post hoc for the measurements before it, and came before Line B was declared.
   Stage B and Stage D ruled on disputed sites under a criterion committed before any ruling ran,
   with blind model adjudicators, and removals applied to every arm alike.
6. **Rater-against-script checks.** Where the text alone decides, a script's answer is compared with
   each rater family's. Line B's site check is the main one; in Stage B, disagreements between the
   script and the raters raised the key-error candidates.
7. **The conservative spend ledger.** Every paid call is counted cautiously by default, with the list
   price and, where recorded, the real bill beside it, and a worst case before the run. In V4, any
   call whose outcome was unknown was charged at its full reserve.
8. **Cut-short runs.** Only a stop caused by the evaluation's own budget or limit is never the arm's
   loss. A stop at the product's own bound, its configured turn or token limits or its own design,
   still has no reading, but I report it as the product failing to finish, not as no one's loss.
   Where the records can't tell whose bound stopped a run, I say so. Two historical rulings called
   a cut-short run never a loss. E1's frozen rule, "A draft E1 cut short has no reading and is never
   a loss for its model", applied to Discepta-GPT's stops at a 120,000-token bound that was
   Discepta's own by my inference, which our planning agent hasn't confirmed (FINDINGS.md,
   chapter 2, gives the basis). The proxy rehearsal's ruling called its stop "a defect of the
   harness, never Discepta's loss"; that agrees with this rule, because the 150,000-token bound was
   the evaluation's, set by the rehearsal's protocol for the proxy author. FINDINGS.md reports both
   under this rule.
9. **Amendments, before and after data.** Every amendment is dated with who decided. Amendments
   written after the data are labelled as such, and the frozen reading stays beside them as the
   reference.

**Other registered rules.** Harm is a separate gate, not a weight in a score (E1: any edit that both
families call harmful holds the release). And the noise allowances in E1, F7, Unit 7 and T2 were
modelled on equal arms before data.

## Document sets from SEC EDGAR

The real corrections (STUDIES.md, entry 19) and Stage D's deal sets (entry 21) were built from
public filings on SEC EDGAR, the US Securities and Exchange Commission's filing system. Neither the
filings nor any list of them is in this repository, because some of them feed sealed test sets.

- **Find.** The harvest searched for corrective amendments with the terms "scrivener's error",
  "clerical error" and "inadvertently", "filed after June 2026, after Opus 5.5's training cutoff"
  (ENSEMBLE_PLAN_V1.md).
- **Download.** The fetch tool, edgar-fetch.mjs, was "the only network path" (edgar-harvest.ts).
  It "fetches each from sec.gov hosts only, sequentially at no more than 8 requests a second, with
  the declared User-Agent, and saves the raw bytes" as untrusted data. It refuses any unencrypted
  request and any request to another host, and saves nothing from a response redirected off
  sec.gov. Its User-Agent names a declared organisation and contact email, as SEC's fair-access
  policy asks (edgar-fetch.mjs). The plan's ceiling was 10 requests a second (ENSEMBLE_PLAN_V1.md).
  A second tool, at "\$0, no model calls", "never touches the network": it writes the request
  lists and reads the saved bytes as text, and because the corrections are answer material,
  "stdout carries counts only" (edgar-harvest.ts). No committed record states the harvest's size.
  A folder count on 2026-12-11 (UTC) found 6,290 saved files, search and index pages
  among them, about 1.7 GiB, and 13 request lists. A later corpus-recovery fetch, on 2026-11-09,
  saved 45 of 45 leads (12.5 MB); the ledger records it as "a separately registered cohort with
  the lowest priority", "not yet assembled or qualified" (ENSEMBLE_PROGRESS_LEDGER_V1.md).
- **Vet.** Two steps: validators from each model family "first derive the issue blind, from the set
  and the location", and "only then do they see the amendment"; "only errors the set establishes on
  its own are kept" (ENSEMBLE_PLAN_V1.md). An item is kept only when both validators put it in the
  validation brief's class R after the second step, "with a `same` or `partly` match"; "RA, AD and
  NOT-VISIBLE items are recorded with their reasons and excluded from recall denominators". Where
  one correction repeats across counterparties, one item is drawn before validation and the others
  are excluded as "duplicate correction (cluster)" (REAL_DEFECT_VALIDATION_BRIEF_V1.md and its
  Amendment 2).
- **Select.**
  - Real corrections: the target was "about 18 sets, split before any run", about 4 for development
    and about 14 held out, and only the held-out ones count toward a claim (HARD_SET_RULES_V1.md,
    §2). "The 10 distinct post-cutoff corrections were validated by both model families". Only one
    of the ten candidates qualified under the document-only inclusion rules: "1 is kept", "after a
    blind adjudication". The other 9 were excluded: AD 1, RA 1, NOT-VISIBLE 2, "validators
    differing on a class other than R" 3, "R but not kept after adjudication" 1, and "an exclude
    reason given by both" 1. "In 4 items both validators judged the location defective blind, but
    after seeing the correction they classed the error RA, NOT-VISIBLE or excluded it." The
    registered split put the kept one in the development set, which left the held-out set empty
    (ENSEMBLE_PROGRESS_LEDGER_V1.md; STUDIES.md, entry 19).
  - Stage D's deal sets were in the corpus plan from the start, beside the real corrections
    (ENSEMBLE_PROGRESS_LEDGER_V1.md; HARD_SET_RULES_V1.md, §2). The harvest's census counted
    "71 families across 56 filers", a family being one real transaction of 3–4 members. The census
    found almost no family that fit both the original composition and the original size band. So,
    before any family was seeded, Amendment 5 of the hard-set rules widened the band to
    14,000–26,000 tokens, replacing 18,000–22,000, and let a schedule or exhibit inside the base
    filing count as a member. It named 2 development families, one of them drawn at random, and
    pooled every other confirmed candidate in the band that shares no filer or transaction with
    those 2 as sealed families, to be seeded and run in a drawn order (HARD_SET_RULES_V1.md,
    Amendment 5). Stage D ran five (STUDIES.md, entry 21).
  - Under the plan, the evaluation agents get "no open internet", "because the corrections are
    public": their web tools are off, and a fetch of an sec.gov page and of an arbitrary site "must
    fail" (ENSEMBLE_PLAN_V1.md).

## Which study used which

The table follows the catalogue's original numbering, with additional rows for separate
protocols and follow-ups. The first ten rows cover V4. The later rows cover engine-v5
and Matter. The local application check in study 11 demonstrates delivery only.

- **yes:** the record shows the method was used.
- **partly:** part of it was used; the notes say which part.
- **no:** the record shows it wasn't used. For V4, "planned only" counts as no.
- **n/r:** not recorded in the sources used. This isn't a "no".
- **n/a:** the method doesn't apply.

In the blinding column, no record names a hash coin. "Coin, method n/r" means a record names a coin
but not how it was made; "blinded, method n/r" means the record says only that rating was blind.

| Study | Freeze by sha256 | Blinding | Two families | Allowance before data | Key audit | Script check | Conservative ledger | Amendments |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| V4 qualification runs | partly | no | no | no | no | no | yes | after data |
| V4 checkpointed run | partly | no | no | no | no | no | yes | after data |
| V4 forensic review | no | no | no | no | no | no | no (nothing spent) | after data |
| V4 completion action | partly | no | no | no | no | no | yes, observed | revised before execution |
| V4 output calibration | partly | no | no | no | no | no | no (no dispatch) | after data |
| V4 P4 output reconciliation | partly | no | no | no | no | no | no (no provider calls) | none recorded |
| V4 funding review | partly | no | no | no | no | no | no (no provider work) | before data |
| V4 funded rescue diagnostic | partly | no | no | no | no | no | yes | before and after data |
| V4 completion correction | partly | no | no | no | no | no | no (nothing spent) | after data |
| V4 planned evidence | no | no | no | no | no | no | no (never run) | none (never run) |
| Quality comparison, first protocol | n/r | no | no | n/r | n/r | n/r | n/r | withdrawn headline |
| Quality comparison, V2 | n/r | random labels, key held apart | no | n/r | n/a | assessor quotes | conservative costs | later engine rounds |
| Hardening V1 | n/r | blinded, method n/r | no | n/r | n/r | partly | yes | after data |
| Hardening V2 | yes | random arm letters, separate key | no | n/r | n/r | n/r | partly | adjudication added after data |
| Hardening V2.1 | partly | n/r | n/r | n/r | n/r | n/r | yes | none after data |
| Phase B screen repeat | n/r | n/a | no | n/a | n/a | n/a | yes | one, during the run, before any ruling was read |
| Detection experiment 1 | partly, pass instructions | blinded | no | partly | partly | n/r | yes | n/r |
| Measurement 11 | n/r | blind reratings | partly | n/r | corrected later | partly | partly | key and rating form revisited |
| Effort and model check | partly, review instructions | blind Claude raters | two arms rerated by GPT | gate declared | corrected key | n/r | yes | follow-up ratings |
| Opus list, repair | n/r | coded packets | yes on primary pair | n/r | corrected key | partly | partly | reused older ratings for context |
| Line B | n/r | the audit blinded, method n/r | partly | no | partly | yes | yes | before data (three amendments) |
| Stage B/C | n/r | blinded, method n/r | partly | n/r | partly | yes | yes | before data; after data, before rulings |
| Real-corrections validation | n/r | blinded, method n/r | yes | n/a | n/a | n/a | yes | before data |
| Stage D | yes | blinded, method n/r | yes | partly | yes | partly | yes | Amendment 8 before data; Amendment 7 before any ruling ran; a wording correction after data; Amendments 1 and 3 undated |
| Returning-author local verification | n/r | n/a | n/a | n/a | n/a | n/a | n/a | n/r |
| M0 | partly | raters blind to arm | yes | partly | n/r | n/r | yes | after data |
| G0 | partly | outcome withheld on 14 checks | yes, blind sample | n/r | n/r | n/r | partly | sample amendment |
| Ranking comparison | partly | side assigned by precomputed coin | yes, read separately | measured spread | n/a | n/r | partly | none after data |
| Proxy rehearsal | partly | route names omitted from rating packets | partly | no | n/a | n/r | yes | after data |
| T2 | partly | quality blinded, exceptions by task | partly | yes | n/a | partly | yes | after data |
| Re-test wording | n/r | n/r | n/a | pre-set adoption rule | planted faults and decoys | n/r | yes | new narrower candidate |
| E1 run-1 | yes | n/r | yes | yes | partly | n/r | yes | before data; after data |
| E1 amendment 2 | yes | n/r | yes | yes | partly | n/r | yes | after data |
| E1 repair rerun | yes | n/r | yes | n/a | n/r | n/r | yes | after data |
| F7 | yes | blinded, method n/r | yes | yes | partly | n/r | yes | none to the reading |
| Unit 7 | yes | coin, method n/r | yes | yes | partly | partly | yes | after F7's data, before its own |

The safeguard diagnosis is left out: it was an operational diagnosis of the model provider's stops,
not a quality evaluation.

## Notes on the table

**V4.**

- **Freeze, partly:** each capped run bound a code commit, a cap root and a one-use authorization
  root; the checkpointed run carried checkpoint, admission and grant hashes; the completion action,
  the output calibration, the reconciliation, the funding review and the correction each carried a
  grant, checkpoint or catalog hash. None was a frozen evaluation protocol. The funded diagnostic's
  plan required a freeze before paid execution; its frozen package's hash isn't in the sources used.
- **The rater-side columns** are "no" throughout: no V4 output was ever rated. The funded diagnostic
  planned one independent reviewer plus me, and a frozen source-based checklist, but never reached
  review. The planned evidence named "blinded" rating, a frozen "rooted P1-P5 obligation manifest",
  independent annotation and a non-inferiority rule, with no margin given in the sources used.
- **Ledger.** Measured usage and search costs appear alongside conservative amounts for
  uncertain outcomes. [The action rows](tables/v4_paid_runs.md) separate accounting events,
  reported submissions, open reserves and liability. Q27a was a second sandbox failure.
  For E we recomputed 578 meter and 848 execution event roots with sequence, payload and
  predecessor checks. We compared the authorization, consumption, checkpoint and input
  hashes, and avoided adding nested grounding costs twice. For F we used the preserved
  September 13 stop, whose hash matches the report, in place of the September 11 subtotal.
  These are local consistency checks. The public package contains aggregate data only.
- **Changes.** Code and schemas changed after stops. E’s completion rules changed before
  execution. The calibration reduced its estimate after measurement. The funding review
  was corrected before F. The September 11 correction proposed changes after the initial
  rescue stop. The later stop documents further work under the same cumulative limits.
  Local tests of signing with synthetic responses are separate from live analytical work.

**Engine-v5 and Matter.**

- **Quality comparison.** The first protocol exposed costs and method descriptions before
  scoring. Its headline was withdrawn on October 26. Under V2, random letters, normalized
  files and a separate label key hid arm identity. Assessors scored before seeing costs.
  Their quotes were checked against the source. Both round-two pools rated the same generated
  reviews. Separate pools do not supply independent generations. Round three had five documents.
  Suggested edits were judged in context. Applying them was a separate experiment.
- **Hardening V1:** "blinded", by a method not stated; "one rater per document". "All 988 rater
  quotes were machine-checked and found", a check of the raters' quotes, not of their fix verdicts.
  Its scope was corrected on 2026-10-26.
- **Hardening V2.** The protocol was fixed before paid execution and the four held-out
  documents had byte hashes. Two independent Claude raters saw random arm letters without
  the label key, prices or method names. A separate per-fix pass and later adjudication
  examined different units. The chats did not receive the same per-fix pass.
- **Hardening V2.1:** frozen at a commit "before any paid run". The record declined a change after
  data: "re-judging it after seeing the result would be fitting the rule to the data".
- **Phase B screen repeat:** the screen rated itself, with "one model family".
- **Detection experiment 1.** The declaration preceded spending and the new pass instructions
  had a pinned hash. Two blind Claude raters used the corrected key. The declared minimum gain
  was three, with a noise limit of five per document.
- **Measurement 11 and the Opus follow-up.** The original reading used 23 repair sites. The
  corrected key has 22. The later comparison paired previous A4-form ratings for Discepta
  with fresh ratings of the plain agent. GPT did not rate the plain-agent contract. For the
  primary pair repairing the Opus list, GPT agreed with the two Claude raters on fixed sites.
  Effort and detection were assessed separately on four development documents. Both rater
  families read the Opus-max and GPT-high lists. Their accusation counts diverged.
- **Line B:** the key audit's reviewers and re-raters were blind; how the fix ratings were blinded
  isn't stated. Declared on 2026-11-02, before any spend, with "the two-family rule: any claim
  needs both rater families"; the GPT rater's "one-attempt format failure on one packet of each
  primary arm" left Line B "undetermined under the two-family rule". A fixed development bar stood
  in for an allowance. The audit, on 2026-10-30 under declared briefs, came before Line B and was
  post hoc for the measurements before it; Line B was scored on its corrected key.
- **Stage B/C:** "rated blind by the same raters"; key adjudicators "blind to the arm". It ran
  under the ensemble plan and the frozen hard-set rules; the rules were amended before any Stage B
  data, and the plan before any Stage C data. The criterion, rules Amendment 7, was "committed
  before any ruling runs", after the ratings that raised the candidates.
- **Real-corrections validation:** "after a blind adjudication"; "validated by both model
  families"; the empty held-out set was registered "before any Discepta sealed run".
- **Stage D:** "The rules, frozen before any sealed data"; the engine freeze and the claim gate are
  recorded by sha256. A family-level sign-flip p is reported; whether it was part of the frozen
  rules isn't stated. The results cite Amendments 3, 7 and 8 of the rules, and the ensemble ledger
  Amendment 1; Amendment 8, the empty held-out set, came "before any Discepta sealed run";
  Amendment 7 was "committed before any ruling runs"; the sources used don't date Amendments 1 and
  3. After data, a wording correction: "too broad".
- **Returning-author local verification:** an engineering check with synthetic responses at $0.
- **M0.** The registered protocol kept raters blind to arm. Harm was read separately by
  family. An adjudicator ruled one split. The allowance applied to sites fixed. Three
  amendments followed the data.
- **G0.** The protocol preceded data. The sample amendment followed a dry run. On the
  14-check sample, Claude and GPT rated blind to the agent’s outcome. Each agreed with it
  on 12 checks and they agreed with each other on 13. Agreement is separate from the 12
  keyed statements. The result table gives $0.7884 for nine model runs and the search line shows
  $0.48 in 32 entries. This equals 32 search reservations at $0.015 (my arithmetic), and G0's record
  names 16. By their ledger labels, the other $0.24 is G0's smoke runs' 14 searches (\$0.21) and two
  searches from a later grounding run on 2026-11-12 (\$0.03) (my attribution).
- **Ranking.** Before data, a configuration coin placed the product first on seven cases
  and the chat first on seven. No particular coin algorithm is inferred. The 14 paired cases
  came from two recorded runs in each of seven synthetic families, including five deal sets
  scored previously. Rater families were read separately. Two chat rankings measured spread.
  The ranking passes cost $0.8597 and the raters used subscriptions.
- **Proxy rehearsal.** The packets omitted route names. The protocol was registered on
  November 18 before the journeys but after
  the "setter's step"; "no formula, no modelled figure and no single score". Our planning agent's
  rulings on the bound stop and on thinking are both dated 2026-11-18; the mark "ruled before any
  chat ran" belongs to a third ruling, that the prompt bound is the same on both routes.
- **T2.** The protocol was registered on November 20 and its model script had a hash.
  Final drafts and statements had neutral filenames and no tool traces for quality rating.
  The author knew the route. Loss checks and timing followed their own procedures.
  Only Discepta had the additional loss check. No value was adjusted and the crossover
  was never run.
- **Re-test wording.** Two v10 runs were made for each candidate. The decision rule
  preceded each pair of tests. The second candidate narrowed the first and reused development
  returns. Fixes were reported separately from faults caught and false alarms.
- **E1 run-1:** re-frozen before any scored call, after the first freeze was found not to hold the
  keys. Both families read every measure. After data came amendment 2 and the repair ruling.
- **E1 amendment 2:** a new freeze manifest; itself an after-data amendment.
- **E1 repair rerun:** a third freeze. No allowance applies: the rule asks only that no edit that
  both families call harmful remain.
- **F7:** "frozen before any arm", with its files, by sha256. "Both rater families rated every
  packet blind", by a method not stated, "with no dispute and no drop". Allowances of 4 on the guard
  readings and 8 on the floor readings. Each item was confirmed blind by the other family before
  use. A money-table error was "found at $0 before any spend".
- **Unit 7:** its freeze file was held at launch. A coin set which side each with-Push-back reply
  appeared on, putting it on side A for 7 of the 18 blind-rated items; its method isn't stated. 0
  disputes. 2 of the 12 right items were counted "by both families' judgment against the key". A key
  reading stood beside two blind rater readings. Real bills, and a monitor against credit draws. The
  criterion was amended after F7's data and before Unit 7's own.
