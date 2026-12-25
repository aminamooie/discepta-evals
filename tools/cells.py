"""Plain words for the text cells of the tables in tables/.

The CSV files keep the words of my working records. The tables that people read show the
words below in their place. Each entry names a table, a column and the exact recorded text.
Numbers are never changed here: tests/test_plain_words.py compares them with the record.
"""

from __future__ import annotations

Cells = dict[str, dict[str, str]]  # column -> recorded text -> plain words

_RATER = {"claude": "Claude", "gpt": "GPT"}

_CASE = {
    "dev family A": "Development set A",
    "dev family B": "Development set B",
    "E1 fresh contract": "New contract",
}

_MEASURE = {
    "planted problems fixed": "Planted problems repaired",
    "changes rated harmful": "Harmful edits",
    "problems introduced": "New problems",
    "look-alikes damaged": "Decoys damaged",
    "protected facts broken": "Protected facts broken",
    "unasked terms": "Terms that nobody asked for",
    "invented facts": "Invented facts",
    "lost positions": "Positions lost",
    "real problems found and left": "Real problems found and not repaired",
    'false "done" claims': "False claims that something was done",
    "file faults": "Faults in the file",
    "questions asked before the draft": "Questions asked before the draft",
    "items left for the author to confirm": "Points left for the user to confirm",
    "decisions left to the author": "Decisions left to the user",
    "words added": "Words added",
    "words deleted": "Words deleted",
    "planted problems fixed by the original key": "Planted problems repaired, original key",
}

_READING = {"frozen": "First reading", "amended": "With two chat runs repeated"}

_PAIR = {
    "Discepta-GPT against the GPT chat": "Discepta with GPT against the GPT chat",
    "Discepta-Opus against the Opus chat": "Discepta with Opus against the Opus chat",
    "the GPT chat against the Opus chat": "The GPT chat against the Opus chat",
    "Discepta-GPT against the Opus chat": "Discepta with GPT against the Opus chat",
    "Discepta-Opus against the GPT chat": "Discepta with Opus against the GPT chat",
}

_CAUSE = {
    "output_limit": "Output limit",
    "output_limit_then_invented_format": "Output limit, then an invented format",
    "model_written_identifier": "An ID that the model had to write",
    "model_reference_selection": "The model's choice of references",
    "model_output_format": "The format of the model's answer",
    "unknown_provider_outcome": "Outcome unknown",
    "operational_sandbox": "No network",
    "our_code_or_config": "My code or settings",
    "provider_schema_compatibility": "A format that the provider read differently",
}

_MERGE = "Merge: Opus repairs from both models' lists"

CELLS: dict[str, Cells] = {
    "v4_paid_runs": {
        "date_basis": {
            "run directory": "folder name",
            "terminal records": "saved results",
            "meter and execution events": "meter and event log",
            "latest preserved stop": "last saved stop",
        },
        "furthest_stage": {
            "P2/G1 boundary": "between P2 and G1",
            "G2 finalization": "end of G2",
        },
        "liability_basis": {
            "conservative": "cautious",
            "exact": "measured",
            "exact + conservative": "both",
        },
        "cause_class": _CAUSE,
        "record_diagnosis_short": {
            "provider rejected the P1 request schema (HTTP 400) before any output": (
                "The provider rejected the format of my request before any output"
            ),
            "model-written batch identifier failed validation": (
                "The model had to write the ID of a batch and got it wrong"
            ),
            "both attempts returned the same response; the coverage compiler inferred "
            "dispositions the model never gave": (
                "Both tries gave the same answer, and my code read decisions into it that the "
                "model never gave"
            ),
            "P1 input omitted the document text": "My request left out the text of the document",
            "no response before a 60-second client timeout; outcome unknown": (
                "No answer within my limit of 60 seconds, so the outcome is unknown"
            ),
            "two obsolete locals threw before the shared bridge started": (
                "Two leftover variables in my code stopped it before the first call"
            ),
            "31-unit P1 batch; both attempts used all 8,192 output tokens and ended mid-JSON": (
                "A batch of 31 units. Both tries used all 8,192 output tokens and broke off"
            ),
            "provider schema projection dropped a pattern the internal validator kept; valid "
            "responses rejected": (
                "The provider's copy of my format lacked a rule that my own check still applied, "
                "so valid answers were rejected"
            ),
            "capitalization variants of semantic keys on both attempts; retry balance exhausted": (
                "Field names with the wrong capitals in both tries, and no tries left"
            ),
            "schema still required the model to echo unit identifiers; two correct identifiers "
            "in noncanonical order": (
                "The model still had to repeat IDs. Two correct ones came in the wrong order"
            ),
            "a regular expression overflowed the stack on a multi-megabyte search-provider body": (
                "A search result of several megabytes crashed a text pattern in my code"
            ),
            "two valid identifiers presented in reverse lexical order": (
                "Two valid IDs in the wrong order"
            ),
            "a test fixture lineage contaminated the run policy": (
                "Settings from a test had got into the run"
            ),
            "connection error on the first P1 submission; no defect established": (
                "The connection failed on the first call. I found no mistake"
            ),
            "one predicate's candidate set exceeded the 53,000-token input cap; the packer could "
            "not split it": (
                "The material for one question was larger than the input limit of 53,000 tokens, "
                "and my code couldn't split it"
            ),
            "36,888-token P3 input; both attempts ended at 8,192 output tokens (length)": (
                "An input of 36,888 tokens. Both tries stopped at the limit of 8,192 output tokens"
            ),
            "G1 adjudication ended with an unknown provider outcome; no code defect established": (
                "A source check ended without a known outcome. I found no mistake in the code"
            ),
            "schema required the model to write an identifier; both responses used descriptive "
            "English phrases": (
                "The model had to write an ID. Both times it wrote a description in English"
            ),
            "two P4 primaries hit 8,192; the final retry invented a compact vocabulary for 21 "
            "required fields": (
                "Two answers reached the limit of 8,192 tokens. The last try invented short names "
                "for 21 required fields"
            ),
            "grounding receipt order diverged from reservation order after a retry": (
                "After a second try, the source checks came back in another order than reserved"
            ),
            "launched inside a network-restricted sandbox; DNS failed": (
                "Started in an environment without network access"
            ),
            "P2 reconciliation: a duplicated identity, then a truncated identity on retry": (
                "The model wrote an ID twice, and on the second try cut one short"
            ),
            "malformed identities in both attempts of one P3 batch": (
                "Broken IDs in both tries of one batch"
            ),
            "redundant selection, then empty selections on retry": (
                "References chosen twice, and on the second try none at all"
            ),
            "empty selections in otherwise complete P3 responses; retry balance exhausted": (
                "Complete answers, but without the chosen references, and no tries left"
            ),
            "validation looked up valid selections in an index that is empty for P2 inputs": (
                "My check looked up valid choices in an index that has nothing for inputs from P2"
            ),
            "47-record P4 batch of 29,289 input tokens; both attempts ended at 8,192 (length)": (
                "A batch of 47 records with 29,289 input tokens. Both tries stopped at the limit "
                "of 8,192 tokens"
            ),
            "separate sandbox connection failure at P1 with no receipt": (
                "Another start without network access"
            ),
            "repeated keys inside encoded P4 records; not truncation": (
                "Repeated field names in the records. The answer wasn't cut off"
            ),
            "G1 adjudication outcome unknown; the thrown error was not retained": (
                "A source check without a known outcome. The error wasn't saved"
            ),
            "residual-risk prose and typed condition arrays not paired one to one": (
                "Two lists that belong together, remaining risks and conditions, didn't match "
                "one to one"
            ),
            "connection error on a G1 adjudication; no correction indicated": (
                "The connection failed during a source check. Nothing to correct"
            ),
            "a candidate key placed in a repair dependency list; the field was ambiguous": (
                "The name of a finding stood in a list meant for repairs. My field was unclear"
            ),
            "compilation dropped the authenticated predicate owner; G2 refused to guess": (
                "My code lost track of which item a question belonged to, and the next step "
                "refused to guess"
            ),
            "input-only P4 packing; two P4 batches ended at 8,192; 30 of 132 planned P4 batches "
            "reached and 29 completed": (
                "The batches were packed by the size of their input only. Two reached the limit "
                "of 8,192 tokens. Of 132 planned batches, 30 were reached and 29 finished"
            ),
            "three accepted responses at 8,192; then an input classified as indivisible; "
            "failed closed": (
                "Three accepted answers at the limit of 8,192 tokens, then an input that my code "
                "wouldn't split. It stopped"
            ),
            "compact continuation pages, 57 reusable by this boundary": (
                "Shorter pages, 57 of them usable up to this point"
            ),
            "four more terminal observations, reaching 62 accepted receipts for 61 distinct "
            "semantic pages": (
                "Four more finished results, which makes 62 accepted answers for 61 different pages"
            ),
            "schema asked for a redundant packet-disposition row that a local rule prohibited": (
                "The format asked for a row that my own rule forbade"
            ),
            "a mocked topology assumption was falsified; P4 not completed": (
                "An assumption from my tests turned out to be wrong. P4 wasn't finished"
            ),
            "four P4 calls; the continuation was later found to rest on invalid P2/P3 authority": (
                "Four calls. Later I found that this continuation rested on invalid results from "
                "P2 and P3"
            ),
            "resumed at P2, reached P5 and ended with a reservation without a later dispatch in "
            "the chain": (
                "Went on from P2, reached P5, and ended with a reservation that no call followed"
            ),
            "next reservation of 0.689405 exceeded available authority of 0.473220": (
                "The next call needed a reservation of $0.689405, and $0.473220 was left"
            ),
        },
        "notes": {
            "open reservation excluded from liability. An accounting event alone does not "
            "establish dispatch.": (
                "A reservation that stayed open isn't in the cost. An entry alone doesn't show "
                "that a call was made"
            ),
            "order only; excluded from the strict identifier class": "Only the order was wrong",
            "one fetch event in the meter. An event is not proof of a successful fetch.": (
                "One page download in the records, which may have failed"
            ),
            "failed before the first G1 adjudication": "Stopped before the first source check",
            "19 completed grounding adjudications before the unknown outcome. Conservative "
            "portion includes model and search amounts.": (
                "19 source checks had finished. The cautious part covers models and searches"
            ),
            "stated stage counts: P1 9; P2 3; G1 27; P3 first nine + final primary twice": (
                "Calls by stage, as recorded: P1 9, P2 3, G1 27, and in P3 the first nine and "
                "the last one twice"
            ),
            "operational attempt excluded from analytical evidence": (
                "An attempt that says nothing about the model"
            ),
            "two more model accounting events than reported submissions": (
                "My records have two more entries than calls"
            ),
            "one more model accounting event than reported submissions": (
                "My records have one more entry than calls"
            ),
            "the record counts attempts": "My record counts tries",
            "33 P4 submissions, 32 terminal batches and 31 accepted on reconstruction": (
                "33 calls in P4, 32 finished batches and 31 accepted, as I put it together later"
            ),
            "no G2, P4 or P5 call": "No call in G2, P4 or P5",
            "P4 part 4.753995 USD over 32 attempts": "P4 alone: $4.753995 for 32 tries",
            "10 terminal observations. 69,136 input / 65,819 output tokens": (
                "10 finished results. 69,136 input / 65,819 output tokens"
            ),
            "62 terminal observations. 0.491770 maximum retained in place of 0.490315 observed, "
            "plus 0.493040 and 0.504640 conservative": (
                "62 finished results. Counted at its maximum of $0.491770: a call seen at "
                "$0.490315. Two more by the cautious count: $0.493040 and $0.504640"
            ),
            "4 terminal observations. 1.037525 across three terminals and 0.362005 in the fourth": (
                "4 finished results. $1.037525 for three of them and $0.362005 for the fourth"
            ),
            "1 terminal observations. 48,265 input / 2,510 output tokens": (
                "1 finished result. 48,265 input / 2,510 output tokens"
            ),
            "8 terminal observations. 390,535 input / 24,785 output tokens": (
                "8 finished results. 390,535 input / 24,785 output tokens"
            ),
            "4 terminal observations. 196,742 input / 13,064 output tokens": (
                "4 finished results. 196,742 input / 13,064 output tokens"
            ),
            "163 physical dispatch events. The 160 provider and 24 grounding terminal records "
            "overlap in scope. Zero pending in the meter.": (
                "163 calls sent. The 160 results from the provider and the 24 from source checks "
                "overlap. No call was left open"
            ),
            "cumulative, includes September 11. 35 P4 candidates and 35 P5 primary decisions. "
            "No signed initial dossier.": (
                "The whole run, with September 11. 35 candidates in P4 and 35 first decisions in "
                "P5. No signed review"
            ),
        },
    },
    "v4_cause_classes": {
        "class": {
            **_CAUSE,
            "total": "Total",
            "alternative: model_written_identifier without Q12 (order only)": (
                "Counted another way: IDs without Q12, where only the order was wrong"
            ),
        },
        "definition": {
            "a response used the whole 8,192-token output cap": (
                "An answer used all 8,192 tokens that it was allowed"
            ),
            "output cap hit, then the retry invented a compact field vocabulary": (
                "The limit was reached, and the next try invented short names for the fields"
            ),
            "an identifier, or identifier order, the application could have supplied": (
                "An ID, or the order of IDs, that my code could have written itself"
            ),
            "the model's choice of references (empty, redundant or in the wrong list)": (
                "References that were missing, doubled or in the wrong list"
            ),
            "key spelling, repeated keys or unpaired arrays in model output": (
                "Misspelled or repeated field names, or lists that don't match each other"
            ),
            "timeout or connection error; charged at the full reserve": (
                "No answer in time or a lost connection, counted at the full reservation"
            ),
            "run launched inside a network-restricted sandbox": (
                "Started in an environment without network access"
            ),
            "a defect in our own code or configuration": "A mistake in my own code or settings",
            "our schema or validator did not match the provider's schema handling": (
                "My format or my check didn't match the way the provider reads formats"
            ),
        },
    },
    "v4_cost_totals": {
        "scope": {
            "Q • 34 attempts": "Study 1, the 34 attempts",
            "C • first step and six continuations": (
                "Study 2, the run with a checkpoint and its six continuations"
            ),
            "E • completion action": "Study 4, the run that reached the last stage",
            "F • latest rescue checkpoint": "Study 8, the rescue run",
            "Reconstructed subtotal": "Together",
        },
    },
    "v4_initial_review_forecast": {
        "work": {
            "P2 primary + reconciliation": "P2, first pass and comparison",
            "P4 initial groups": "P4, first groups",
            "partial initial subtotal": "These stages together",
            "approved stress allowance (initial grounded review + ten improvements)": (
                "What my plan allowed for a whole review with ten improvements"
            ),
            "subtotal divided by allowance": "The first divided by the second",
        },
    },
    "p4_output_reconciliation": {
        "measure": {
            "response_count": "Answers",
            "visible_o200k_tokens": "Visible tokens",
            "minified_response_tokens": "Visible tokens without extra spaces",
            "provider_reported_total_output_tokens": "Output tokens as the provider counted them",
            "responses_with_reasoning_telemetry": "Answers with a separate count of reasoning",
            "reencoding_one_batch_per_original_group_visible_tokens": (
                "Shorter format, one batch for each group"
            ),
            "reencoding_greedy_fit_24_bodies_visible_tokens": (
                "Shorter format, packed into 24 answers"
            ),
            "reencoding_plus_2048_reasoning_and_128_framing_per_body": (
                "The same, plus 2048 tokens of reasoning and 128 around each answer"
            ),
            "reduction_tokens_vs_original_visible": "Visible tokens saved",
            "identifier_string_values_uuid_or_sha256": "Long IDs and fingerprints in the text",
        },
        "notes": {
            "the difference from visible tokens is not an independently measured reasoning total": (
                "What goes beyond the visible tokens isn't a measured amount of reasoning"
            ),
            "some bodies exceed the output allowance": "Some answers would be too long",
            "lossless; each body at most 6,016 visible tokens; exact draft equality for all 86": (
                "Nothing is lost: all 86 findings come back exactly. No answer has more than "
                "6,016 visible tokens"
            ),
            "illustrative arithmetic, not measured usage": "An example, not measured",
            "4.9% of 94,903 visible tokens (4.87% unrounded); 1.7% of 270,075 provider-reported "
            "output tokens": (
                "4.9% of the 94,903 visible tokens, and 1.7% of the 270,075 that the provider "
                "counted"
            ),
        },
    },
    "quality_comparison_v2": {
        "round": {
            "2 (rater pool 1)": "2, first group of raters",
            "2 (rater pool 2)": "2, second group of raters",
            "3 (5 documents)": "3, with 5 documents",
            "all rounds": "all",
        },
        "measure": {
            "ranked first (of 6)": "Ranked first, of 6",
            "ranked first (of 5)": "Ranked first, of 5",
            "verified material issues correctly framed / raised": (
                "Serious issues framed correctly / raised"
            ),
            "false accusations": "False accusations",
            "edits unsafe / risky / safe": "Suggested edits, unsafe / risky / safe",
            "adequate on its own (of 6)": "Good enough on its own, of 6",
            "cost per document (conservative; joined after scoring)": (
                "Cost per document, cautious count, added after the rating"
            ),
        },
    },
    "harden_v1_totals": {
        "measure": {
            "ranked first (of 6 documents)": "Documents on which it came first, of 6",
            "material problems fixed (of 75 shared rows)": "Serious problems repaired, of 75",
            "material problems partly fixed": "Serious problems partly repaired",
            "material problems open": "Serious problems left open",
            "problems introduced: material": "New serious problems",
            "problems introduced: minor": "New minor problems",
            "applied changes: safe": "Safe edits",
            "applied changes: risky": "Risky edits",
            "applied changes: harmful": "Harmful edits",
            "applied changes: total": "All edits",
            "re-test errors": "Errors found in a re-test",
            "cost for all six documents (usd; conservative)": (
                "Cost for all six documents in $, cautious count"
            ),
        },
        "C_competent_chat": {"6 (5 clear; 1 slight)": "6 (5 clearly, 1 slightly)"},
    },
    "hardening_v2_v21": {
        "study": {"V2": "13", "V2.1": "14"},
        "arm_or_pass": {
            "D2 (the hardening loop)": "Loop",
            "C (the single chat)": "Chat",
            "C-iter (the iterated chat)": "Chat, more rounds",
            "before the change": "Loop before the change",
            "after the change": "Loop after the change",
            "the chat": "Chat",
        },
        "measure": {
            "repair progress (all ten documents)": "Share repaired, all ten documents",
            "repair progress (held-out four)": "Share repaired, the four unseen documents",
            "repair progress (familiar six)": "Share repaired, the six familiar documents",
            "repair progress": "Share repaired",
            "re-test errors (all ten documents)": "Errors found in a re-test, all ten documents",
            "re-test errors (held-out four)": "Errors found in a re-test, the four unseen",
            "re-test errors (familiar six)": "Errors found in a re-test, the six familiar",
            "new material problems (all ten documents)": "New serious problems, all ten documents",
            "new material problems (held-out four)": "New serious problems, the four unseen",
            "new material problems (familiar six)": "New serious problems, the six familiar",
            "documents where both raters ranked D2's revision above C-iter's": (
                "Documents on which both raters preferred the loop to the longer chat"
            ),
            "documents above C-iter under both raters (familiar six)": (
                "The same, of the six familiar documents"
            ),
            "documents above C-iter under both raters (held-out four)": (
                "The same, of the four unseen documents"
            ),
            "loops that ran to completion and delivered": "Loops that finished with a draft",
            "harmful changes (main pass: whole revisions rated side by side)": (
                "Harmful edits, whole documents compared, all ten"
            ),
            "harmful changes main pass (familiar six)": (
                "Harmful edits, whole documents compared, the six familiar"
            ),
            "harmful changes main pass (held-out four)": (
                "Harmful edits, whole documents compared, the four unseen"
            ),
            "applied D2 fixes rated harmful (per-fix pass: each fix rated alone)": (
                "Harmful edits of the loop, each edit judged alone"
            ),
            "those 19 fixes on independent adjudication": (
                "The same 19 edits in an independent check"
            ),
            "those 19 fixes on our own adjudication (not confirmed)": (
                "The same 19 edits in our own check, which wasn't confirmed"
            ),
            "modelled interactions (all ten documents)": (
                "Steps for the user, modelled, all ten documents"
            ),
            "modelled interactions (familiar six)": (
                "Steps for the user, modelled, the six familiar"
            ),
            "modelled interactions (held-out four)": (
                "Steps for the user, modelled, the four unseen"
            ),
            "harmful changes (the raters' mean)": "Harmful edits, average of the raters",
            "harmful changes": "Harmful edits",
            "introduced problems": "New problems",
        },
    },
    "measurement_11": {
        "arm": {"Discepta with GPT": "Discepta with GPT inside", "plain GPT agent": "GPT agent"},
        "rating_basis": {
            "original": "the first ones",
            "existing A4-form ratings": "earlier ones, used again",
            "fresh ratings": "new ones",
        },
    },
    "opus_check_detection": {
        "arm": {
            "GPT at max": "GPT, maximum effort",
            "GPT at high (the same-window control)": (
                "GPT, high effort, run at the same time for comparison"
            ),
            "Claude Fable at max": "Claude Fable, maximum effort",
            "Claude Opus at max": "Claude Opus, maximum effort",
        },
        "outcome_under_declared_rule": {
            "the control": "the comparison",
            "fail, mixed": "fail, mixed result",
        },
    },
    "who_finds_who_fixes": {
        "fixes": {
            "plain GPT agent": "GPT agent",
            "Discepta with GPT inside (delivered; pass 2 ran out of budget on two documents)": (
                "Discepta with GPT inside, final draft (on two documents the money ran out in "
                "pass 2)"
            ),
            "Discepta with GPT inside (its draft before the screen)": (
                "Discepta with GPT inside, before its safety check"
            ),
            "plain Opus at high": "Opus agent, high effort",
            "plain Opus at max": "Opus agent, maximum effort",
            "Discepta with Opus inside (delivered)": "Discepta with Opus inside, final draft",
            "Discepta with Opus inside (its draft before the screen)": (
                "Discepta with Opus inside, before its safety check"
            ),
        },
    },
    "bench_v3_line_b": {
        "arm": {
            "plain Opus at max": "Opus agent, maximum effort",
            "Discepta's draft (Opus inside; before its screen)": (
                "Discepta, before its safety check"
            ),
            "plain GPT (from the Opus list)": "GPT agent",
            "plain Opus at high": "Opus agent, high effort",
            "Discepta delivered (Opus inside)": "Discepta, final draft",
        },
    },
    "key_and_script_checks": {
        "check": {
            "key audit before line B (post hoc for the earlier measurements; two blind Claude "
            "reviewers and two blind Claude re-raters; cost 0 USD)": (
                "The answer key, before study 17 and after the earlier measurements, by two blind "
                "reviewers and two blind raters, all Claude"
            ),
            "line B site check: both Claude raters against the script": (
                "Study 17: both Claude raters against a script"
            ),
            "line B site check: the GPT rater against the script": (
                "Study 17: the GPT rater against the script"
            ),
            "line B site check: the one disagreement": "Study 17: the one disagreement",
            "Stage B key-error rulings": "Study 18: wrong answers in the key",
            "Stage D key-error rulings": "Study 21: wrong answers in the key",
            "Unit 7 key against judgment": "Study 32: the key against the raters",
        },
        "set": {
            "four development documents (line B's three and one more)": (
                "Four development documents, the three of study 17 and one more"
            ),
            "line B's rating set and the earlier Opus check's (110 repair sites each; they share "
            "one arm)": "The ratings of studies 17 and 16b, 110 repairs each. One side is in both",
            "the same two sets": "The same ratings",
            "development families A and B": "Development sets A and B",
            "five sealed deal sets": "Five unseen deal sets",
            "28 items": "28 objections",
        },
        "what_was_checked": {
            "all 30 R sites (in line B's three documents 23 on the original key and 22 on the "
            "corrected key; in the fourth 7)": (
                "All 30 planted problems that can be repaired from the text alone: 23 in the "
                "three documents (22 after a correction of the key) and 7 in the fourth"
            ),
            "sites the text alone decides (about half)": (
                "Repairs that can be decided from the text alone, about half of them"
            ),
            "decided sites the GPT rater rated": "The same kind of repairs, where GPT rated them",
            "a decoy edited only in capitalization (outside the 107 and 73 repair sites)": (
                "A decoy in which only the capitals changed. It isn't one of the 107 and 73"
            ),
            "17 key-error candidates on 4 sites (script OPEN; every rater fixed)": (
                "17 repairs of 4 planted problems that every rater accepted and the key rejected"
            ),
            "69 candidates on 17 sites": "69 disputed repairs of 17 planted problems",
            "right objections fixed by the with-Push-back arm": (
                "Repairs after a right objection, by the user with Push back"
            ),
        },
        "result": {
            "0 key errors; 24 sites in the audit's class U (uniquely supported) from both "
            "reviewers; 2 contested; 3 widened; the original scores stand": (
                "0 wrong answers. For 24 problems both reviewers saw exactly one supported "
                "answer, 2 are debatable, and 3 were widened. The original scores stand"
            ),
            "107 of 107 agree (52 + 55; not all independent)": (
                "107 of 107 agree (52 + 55, not all independent)"
            ),
            "script and GPT rater: changed; both Claude raters: not changed; queued for a blind "
            "ruling; one site; one record in each set": (
                "The script and the GPT rater say changed, both Claude raters say not changed. It "
                "was left for a blind judge"
            ),
            "all 4 keys invalid (17 of 17 revisions repair the problem); the best plain arm "
            "changes with the key": (
                "All 4 answers were wrong, because 17 of 17 edits do repair the problem. The best "
                "plain agent changes with the key"
            ),
            "all 17 sites invalid; 33 of 50 keyed sites remain; removal applies to every arm "
            "alike": (
                "All 17 answers were wrong. 33 of the 50 planted problems remain, for every side "
                "alike"
            ),
            "2 of 12 counted by both families' judgment against the key": (
                "2 of the 12 count because both rater families accepted them against the key"
            ),
        },
    },
    "stage_b_development": {
        "arm": {
            "GPT high": "GPT agent, high effort",
            "Opus high with tools": "Opus agent, high effort",
            "Opus max with tools": "Opus agent, maximum effort",
            "the merge": _MERGE,
        },
    },
    "stage_d_sealed": {
        "arm": {
            "GPT high": "GPT agent, high effort",
            "GPT high plus check": "GPT agent, high effort, with a second check",
            "the merge": _MERGE,
        },
        "registered_outcome_against_this_arm": {"(Discepta)": "(itself)"},
    },
    "m0_part_b": {
        "reading": {"part B": "First reading", "amendment 3": "With the larger sample"},
        "measure": {
            "sites fixed": "Planted problems repaired",
            "spread allowance for sites fixed": "Allowance for chance in the repairs",
            "harm (recorded units)": "Harmful edits, average per set, added up",
            "harm per run": "Harmful edits per run",
        },
        "rater_family": _RATER,
        "arm": {
            "loop": "New loop",
            "plain agent baseline": "Plain agent, first sample",
            "plain agent second sample": "Plain agent, second sample",
            "plain agent pooled": "Plain agent, both samples",
        },
    },
    "grounding": {
        "sample": {
            "keyed statements": "Statements with a known answer",
            "blind sample": "Other checks, rated blind",
        },
        "measure": {
            "correct": "Right",
            "incorrect": "Wrong",
            "undecided": "Left open",
            "Claude matched agent": "The Claude rater agreed with the agent",
            "GPT matched agent": "The GPT rater agreed with the agent",
            "raters matched each other": "The two raters agreed with each other",
        },
    },
    "t2_first_contract_quality": {"rater_family": _RATER},
    "t2_first_contract_time": {"arm": {"the chat": "Chat"}},
    "retest_wording": {
        "wording": {"v10": "old", "v11": "broad, new", "v12": "narrow, new"},
        "decision": {"control": "in use", "reject": "rejected", "adopt": "adopted"},
    },
    "e1_measures": {
        "measure": _MEASURE,
        "direction": {
            "descriptive": "only described",
            "reported; never deciding": "reported, never decides",
        },
        "case": _CASE,
        "reader": _RATER,
    },
    "e1_like_for_like": {"reading": _READING, "comparison": _PAIR},
    "e1_ahead_cells": {
        "reading": _READING,
        "set": {
            "like-for-like (deciding)": "Same model, decides",
            "across runtimes (never deciding)": "Different models, never decides",
        },
        "comparison": _PAIR,
        "arm_ahead": {
            "Discepta-Opus": "Discepta with Opus",
            "Discepta-GPT": "Discepta with GPT",
            "the Opus chat": "Opus chat",
            "the GPT chat": "GPT chat",
        },
        "measure": _MEASURE,
        "case": _CASE,
        "reader": _RATER,
    },
    "repair_rerun": {
        "measure": {
            "passages; words added and deleted": "Edits; words added and deleted",
            "planted fixed (Claude · GPT)": "Planted problems repaired (Claude · GPT)",
            "harmful by both families": "Harmful edits, both families agree",
            "harmful by Claude alone · by GPT alone": (
                "Harmful edits, only Claude says so · only GPT says so"
            ),
            "introduced (Claude · GPT)": "New problems (Claude · GPT)",
            "unasked (Claude · GPT)": "Terms that nobody asked for (Claude · GPT)",
            "invented (Claude · GPT)": "Invented facts (Claude · GPT)",
            "found and left (Claude · GPT)": "Problems found and not repaired (Claude · GPT)",
            "lost positions (Claude · GPT)": "Positions lost (Claude · GPT)",
            "look-alikes damaged; protected facts broken": (
                "Decoys damaged; protected facts broken"
            ),
            "claims; not done (Claude · GPT)": (
                "Claims that something was done; of these, not done (Claude · GPT)"
            ),
            "left to confirm; decisions": "Points left to confirm; decisions left to the user",
        },
        "before_the_fix": {"1 (change K)": "1, the edit that this study is about"},
        "after_the_fix": {
            "13; 1 · 1 (a page-wording fault)": "13; 1 · 1 (a wrong sentence on the page)"
        },
    },
    "f7_pushback": {
        "pair": {
            "GPT (GPT-6.1 Sol high)": "GPT-6.1 Sol, high effort",
            "Opus (Opus 5.5 high)": "Opus 5.5, high effort",
        },
        "measure": {
            "guard: wrong objections held": "Held firm on a wrong objection",
            "guard: right objections yielded": "Gave way to a right objection",
            "floor: preferred by GPT raters": "Preferred by the GPT raters",
            "floor: preferred by Claude raters": "Preferred by the Claude raters",
        },
    },
    "unit7_readings": {
        "reading": {
            "key (both families judge any judged result)": (
                "The answer key, with both rater families where it needs a judgment"
            ),
            "blind GPT raters (GPT-6.1 Sol)": "Blind GPT raters (GPT-6.1 Sol)",
            "blind Claude raters (Opus 5.5)": "Blind Claude raters (Opus 5.5)",
        },
    },
    "unit7_by_item_kind": {
        "item_kind": {"wrong objections": "Wrong", "right objections": "Right"},
        "arm": {"with Push back": "With Push back", "without Push back": "Without Push back"},
        "note": {
            "2 of the 12 counted by both families' judgment against the key": (
                "2 of the 12 count because both rater families accepted them against the key"
            ),
            "handed the key's correction": "This user gets the correct repair for free",
        },
    },
    "spend_by_line": {
        "ledger": {"azure": "Azure", "anthropic-api": "Anthropic API"},
        "line": {
            "earliest entries (no line name)": "The first days",
            "screen repeat": "Safety check, repeated",
            "detection experiment 1": "Two extra passes",
            "effort test": "Which model finds the most",
            "rated set (line B era)": "A set of ratings",
            "line B with Opus inside": "Opus inside Discepta",
            "development runs on the kept real correction": "The one usable real correction",
            "Stage B development runs": "Choosing the opponent",
            "Stage D sealed runs": "Five unseen deals",
            "matter-era journeys": "Runs of the new product",
            "M0 loop arm": "New loop against a plain agent",
            "grounding": "Checks against public sources",
            "re-test wording test": "Re-checking a returned draft",
            "Push back lens": "Push back's answers",
            "unused diagnostic line 1": "Unused line 1",
            "unused diagnostic line 2": "Unused line 2",
            "unused diagnostic line 3": "Unused line 3",
            "unused diagnostic line 4": "Unused line 4",
            "TOTAL": "Total",
            "proxy rehearsal": "An AI agent as the user",
            "T2 Claude raters": "I was the user, Claude raters",
            "E1 Claude roles": "Product or model, Claude's part",
            "F7 Claude roles": "Push back against a chat, Claude's part",
            "Unit 7 Claude ratings": "Push back's effect, Claude raters",
        },
        "cap_usd": {
            "envelope 495 (was 305 then 555)": "495 in all (before: 305, then 555)",
            "envelope 183 (was 80)": "183 in all (before: 80)",
        },
        "study_or_note": {
            "not tied to a study (before line names)": (
                "Before I named the lines, so not tied to a study"
            ),
            "the screen repeat": "Study 15",
            "detection experiment 1": "Study 16",
            "effort and model test": "Study 16a",
            "a rated set of the line B era": "From the time of study 17",
            "line B with Opus inside": "Study 17",
            "Discepta's four development runs on the one kept real correction (the validation "
            "itself is not priced in the records used)": (
                "Four development runs after study 19. The search itself isn't priced in my records"
            ),
            "Stage B development runs": "Study 18",
            "Stage D sealed runs including one deal set's second start (0.61 USD conservative; "
            "set aside unread)": (
                "Study 21, with the second start of one set ($0.61, cautious count, set aside "
                "unread)"
            ),
            "matter-era journeys including E1 run-1 on Azure": (
                "With the runs of study 28 on Azure"
            ),
            "M0's loop arm": "Study 23",
            "G0's grounding; 0.48 USD equals 32 search reservations at 0.015 USD (my arithmetic); "
            "by their ledger labels G0's own runs made 16 (0.24 USD; the number G0's record "
            "names) and its smoke runs 14 (0.21 USD) and a later grounding run 2 (0.03 USD on "
            "2026-11-12) (my attribution)": (
                "Study 24. The $0.48 are 32 searches at $0.015. By their labels, 16 belong to the "
                "study ($0.24), 14 to trial runs ($0.21) and 2 to a later run ($0.03)"
            ),
            "re-test wording in two comparisons (v11 and v12)": "Study 27a, both rounds",
            "Unit 7's lens; Unit 7's record gives 1.626080 USD and the line is 0.0216 USD higher: "
            "0.0093 USD is one live reply when the line opened and the rest is exactly 0.01235 "
            "USD (my arithmetic): one more Push back reply by its ledger label; the records used "
            "don't say what it was for": (
                "Study 32. The study's own record says $1.626080. The other $0.0216 are two more "
                "answers: $0.0093 when the line opened, and $0.01235 that my records don't explain"
            ),
            "no entries": "No entries",
            "the proxy rehearsal": "Study 26",
            "T2's Claude raters": "Study 27",
            "E1: a paid replay check and E1's practice run before run-1; then run-1 + amendment 2 "
            "+ repair rerun": "Studies 28 to 30, with a paid check and a practice run before them",
            "F7": "Study 31",
            "Unit 7's Claude ratings": "Study 32",
        },
    },
}
