# What I learned

From August to December 2026 I compared my own product, [Discepta](https://discepta.com/), with plain chats and
general-purpose agents. Discepta looks for the weak points in contracts and memos and suggests repairs. When a result
was bad for my product, I changed the product.

This page tells the lessons, one per section, and each with its numbers. Numbers in parentheses, such as (study 17),
point to [STUDIES.md](STUDIES.md), where every test has its own entry. [GLOSSARY.md](GLOSSARY.md) explains the words.

**In one minute:**

1. [A plain chat is a hard opponent.](#1-a-plain-chat-is-a-hard-opponent) With the same model on both sides, the
   chat is the one to beat. That decided what my product had to become.
2. [A better review is not yet a better document.](#2-a-better-review-is-not-yet-a-better-document) My review came first
   on 6 of 6 documents. A script that applied such suggestions did harm with 27 of 59 edits.
3. [Safety has a price.](#3-safety-has-a-price) The check that removed two harmful edits also lost two good repairs.
4. [Every extra step must earn its place.](#4-every-extra-step-must-earn-its-place) An engine of many steps had no
   advantage over plain agents, and it cost about 25 times as much as one of them.
5. [The answer key can be wrong.](#5-the-answer-key-can-be-wrong) In my biggest test it had rejected correct repairs for
   17 of 50 planted problems.
6. [A few words can change the result.](#6-a-few-words-can-change-the-result) New instructions, same model: from 1 of 9
   mistakes found to 8 and 9 of 9.
7. [An approval button is a design decision.](#7-an-approval-button-is-a-design-decision) One click accepted the model's
   own guess.
8. [Passing a test doesn't mean better.](#8-passing-a-test-doesnt-mean-better) Discepta's answers to objections passed a
   test against a chat, and I still can't say that they are better.
9. [A source can repeat the document.](#9-a-source-can-repeat-the-document) Five source checks had compared the document
   with a copy of itself.
10. [Running agents has its own lessons.](#10-running-agents-has-its-own-lessons) They are about limits, lost runs and
    money.

At the end: [what I can't claim](#what-i-cant-claim).

---

## 1. A plain chat is a hard opponent

**If you build on a model, test your product against that model alone. I did. The plain chat held its own, and I built the
product around what a chat loses.**

In most comparisons between a product and a chat, the model differs too. Then you can't tell which of the two made the
difference. So I gave both sides the same model (study 28): Discepta and a plain chat with Opus, and again with GPT.
Each side wrote two drafts for each of three document sets. I compared them on 11 measures, such as repairs and harmful
edits, and most of these were rated twice, by Claude and by GPT raters. That makes 55 comparisons. One side *leads* in a
comparison when both of its drafts are better than both drafts of the other side.

| Same model on both sides | Chat leads | Discepta leads | No clear lead | Draft missing |
| --- | ---: | ---: | ---: | ---: |
| Opus | 8 | 1 | 46 | 0 |
| GPT, first reading | 0 | 0 | 0 | 55 |
| GPT, two lost chat runs repeated | 0 | 4 | 36 | 15 |

![Three small grids of 55 squares. The Opus grid has eight chat leads and one Discepta lead. The first GPT grid has no
readable square. The repeated GPT grid has four Discepta leads and fifteen missing squares.](tables/e1_coverage.svg)

**Be careful with the leads.** 8 to 1 looks like a clear win for the chat. It's less than that:

- **All nine leads come from the two sets that I had used for development.** On the new contract nobody led in any of
  the 15 comparisons.
- **Three of the measures have the same numbers for every draft:** harmful edits, new problems, and terms that nobody
  had asked for. So six of the chat's eight leads are probably two findings, counted three times. Count these measures
  once, and it's 4 to 1.
- **Each lead is a difference of one,** such as one harmful edit against none. Seven of the nine rest on the Claude
  raters alone.

Discepta's prompts had also been written for GPT, not for Opus. [Every lead](tables/e1_ahead_cells.md) is in the tables.

How often would chance alone give such a gap? If both sides were equally good, each draft could just as well have come
from the other side. So I dealt the four drafts of each set out again, two to each side. There are 216 ways to do that.
In some of them, one side or the other is ahead by at least as much as in the real test:

| Opus on both sides | Chat leads | Discepta leads | Ways with a gap as large |
| --- | ---: | ---: | ---: |
| All 11 measures, as planned | 8 | 1 | 10 of 216 (5%) |
| The three matching measures counted once | 4 | 1 | 60 of 216 (28%) |

People often call 5% a clear result. Nobody would say that of 28%, and it's the same test. I also made both counts only
afterwards. And these percentages don't say how likely it is that the chat is better. They say how often such a gap
comes up when neither side is. On the one contract held out from development, neither side had a clear advantage, and it
takes more unseen documents to know whether that holds.
(`python3 -m tools.e1` repeats both counts.)

**Be careful with the zeros, too.** The first GPT result looks like a tie. It's an empty test: in every one of the 55
comparisons, at least one draft was missing. When I repeated the two lost chat runs, I already knew other results. All
four leads then come from one development set, and chance gives a gap of four in 60 of the 216 ways (28%).

I also sat down as the user myself (study 27) and worked on the same contract with Discepta and then with a chat. The
chat's draft was rated a little better, and I needed 28 minutes with the chat against 56 with Discepta. It wasn't an
even race. Discepta ran on GPT and the chat was Opus, and I already knew the contract when I sat down with the chat.
Only half of that study ran, so it has no verdict. But I didn't ignore where it was leaning: I ended it and made a plan
to repair the product.

**What I changed.** I focused Discepta on keeping the evidence, the versions and the open decisions together. The model
does the thinking, and the workspace keeps what a chat doesn't.

**What this doesn't show.** That the two sides are equally good. With three document sets and two drafts from each side,
a real difference can easily stay hidden.

## 2. A better review is not yet a better document

**A review can be the best on every document, and its suggestions can still do damage when somebody applies them.**

I compared a review in three calls with one good prompt to the same model (study 11). The three calls are a first pass,
an independent second look, and a merge that checks both against the text. Two groups of AI raters read the reviews
without knowing which was which. The three-call review came first on 6 of 6 documents, in both groups.

Then I let a script apply suggestions of this kind to six documents (study 12). Of its 59 edits, 27 did harm. A plain
chat did harm with 6 of 108.

The two results don't contradict each other. A reviewer can point to a real problem and still suggest a repair that the
user never agreed to, or that breaks a clause somewhere else.

**What I changed.** I kept the three-call review until I replaced that version of the product. And from then on I
measured three things separately: what was found, what was repaired, and what was damaged.

**What this doesn't show.** Each review was written only once, and both groups of raters read the same texts. The script
was crude, too. It guessed where an edit belonged. Section 3 has the real repair loop.

## 3. Safety has a price

**An agent that repairs more can also damage more. One total score would hide that, so I set a goal for each.**

For tests like this one, mistakes are planted in documents, and a key says how each of them can be repaired. Study 17
had 22 planted problems in three documents. Opus listed the problems it found, and five setups repaired from that same
list. My goal was at least 18 repairs, with at most 3% of the edits harmful:

| Setup | Repaired of 22 | Harmful edits |
| --- | ---: | ---: |
| Opus agent, maximum effort | 19 | 4 of 66 (6.1%) |
| Discepta, before its safety check | 18 | 2 of 58 (3.4%) |
| GPT agent | 18 | 10 of 77 (13%) |
| Opus agent, high effort | 17 | 1 of 50 (2%) |
| Discepta, final draft | 16 | 0 of 47 (0%) |

Nobody reached the goal. The two Discepta rows are the same run, with Opus inside. Its safety check removed both harmful
edits, and two good repairs went with them. If you download the repository, you can
[set your own limits](examples/repairs.html) and see who passes.

I had tested the whole repair loop a week earlier (study 13). On ten documents, the raters found no new serious problem
after Discepta's loop and 12 after a plain chat. The loop repaired 21.2% of the problems and the chat 34.7%. But on the
four documents that were new to Discepta it was the other way round, 15.3% against 10.5%. So I know what the safety
check cost me in one test. I don't know what safety costs in general.

**What I got wrong.** When I compared the next version with a plain agent, my rule allowed for chance in the number of
repairs, but not in the number of harmful edits (study 23). One extra harmful edit in 14 runs then looked like a
setback.

**What I changed.** Harm got a rule of its own. In a test that uses it, an edit that both rater families, Claude and
GPT, call harmful blocks a pass, however much that version repairs. In study 28 it held back a new drafting step.

**What this doesn't show.** Which side is safer. The counts are small, and they depend on who looks. The table shows two
Claude raters, who had to agree. The GPT rater couldn't rate every document, so the verdict of study 17 is
"undetermined". In the round before (study 16b), it had called 16 of the 66 edits of Opus at maximum effort harmful, not
4. In that round Discepta still had GPT inside. It repaired only 9 of the 22, partly because a cost limit stopped it on
two documents.

## 4. Every extra step must earn its place

**I built Discepta three times. Today's version is the simplest, and the tests are the reason.**

**The pipeline.** The first version had five model stages, two rounds of source checks and a decision step. In 34
attempts it never finished one review (study 1). A checkpoint, a repair plan and a rescue run didn't save it (studies 2
to 8). Together that cost $316.52.

**The engine.** The second version reviewed, repaired and checked in fixed steps. It worked, and I could finally compare
it. In the big test (study 21) it met three opponents on five sets of deal documents that no side had seen before:

| | Repaired of 33 | Harmful edits, Claude and GPT raters | Price per run | Time per run |
| --- | ---: | ---: | ---: | ---: |
| Opus agent, working from the problem lists of both models | 30.5 | 2.5 and 1 | $11.31 in an earlier test | no record |
| **Discepta's engine** | **30** | **0 and 1** | **$9.42** | **28 to 40 min** |
| GPT agent | 28.5 | 0.5 and 0 | $0.38 in an earlier test | about 7 min |
| GPT agent with a second check | 28.5 | 0.5 and 0 | no record | no record |

Discepta ran once on each set and the others twice, so their numbers are averages. Nobody reached 95% of the repairs,
which was the bar. Against the first opponent Discepta was behind on repairs. Against the two GPT agents it was a little
ahead, but there the raters disagreed about the harm. The verdict was "no advantage". I had written down before the test
what that would mean: no more work on this kind of engine.

**The agent.** The third version is one agent in a workspace. In a test against the same model as a plain agent it
repaired as much, 44.5 planted problems against 44, and did slightly more harm (study 23).

Single extra steps didn't help either:

- Two extra passes to find more problems found 1 and 0 more. I had asked for 3 (study 16).
- The safety check changed its mind on 4 of 52 sets of edits when it saw them again (study 15).
- An earlier version of the repair loop had a second model that examined each repair. It was wrong on two of four
  documents, and the writer obeyed it and damaged the text. The safety check caught both cases.
- In another development run, a second look at the repaired draft took back a correct repair.

The last two come from my own work on the loop, and they have no study of their own.

**What I changed.** My rule since then: a step that judges other work has to show, on the same inputs, that it makes the
delivered document better. Good repairs that it throws away count against it. Until it has shown that, it may not change
the document.

**What this doesn't show.** That checking is useless. The code still checks every exact quote and every file. And five
deal sets with one Discepta run each are a small test.

## 5. The answer key can be wrong

**Check the answer key, whatever the result. Also when your product passes.**

The key says how each planted problem can be repaired. A script then looks for the repair in the finished document.
That's fast, but the script is literal: it looks for certain words.

In one test (study 18) the raters said "repaired" 17 times where the key said "not repaired". New raters, who didn't
know whose work it was, found all 17 repairs correct. They belonged to four planted problems, so four entries of my key
were wrong. This mattered: with the wrong key I would have chosen another opponent for the big test.

In the big test (study 21) it happened again, and on a larger scale. For 17 of the 50 planted problems (the same number
by coincidence) the key rejected correct repairs that used other words. I removed these problems for every side, which
leaves the 33 in the table above. The verdict stayed the same, but the order didn't. With the original key Discepta had
the lowest average score of the four. With the corrected one it had the second best. And a third of the test was gone.

Where the text alone settles it, scripts and raters can check each other. In study 17 they agreed every time, on all 107
such repairs for the Claude raters and on all 73 for the GPT rater.

**What I changed.** The rule for a wrong key is written down before anyone looks at a disputed case, the raters don't
know whose work it is, and a removed problem is removed for everyone. The key is also locked before the test like
everything else. For study 28 I noticed just in time that it wasn't.

**What this doesn't show.** That the remaining keys are perfect. The comparison with the raters covers about half of the
repairs.

## 6. A few words can change the result

**New instructions, same model: from 1 of 9 mistakes found to 8 and 9 of 9.**

A user sends a draft out and gets it back edited. Discepta should notice what went wrong in it. In this test the
returned drafts had nine planted problems in them. With its old instructions Discepta found one of the nine, or none
(study 27a).

![Two tests of new wording. In the first, the broad wording finds nine and nine of nine but raises two false alarms in
each run, against one before, and is rejected. In the second, the narrow wording finds eight and nine without a false
alarm and is adopted.](tables/retest_wording.svg)

The first new wording found everything, and it also raised more false alarms. My rule didn't allow that, so I rejected
it. The second one was narrower. It found 8 in one run and all 9 in the other, without a false alarm.

**What I changed.** The narrow wording went into the product. I now test instructions like code: against the old
version, twice, with a rule that I set before.

**What this doesn't show.** How it does on documents that I hadn't worked with before. And finding a mistake isn't yet
repairing it. [The table](tables/retest_wording.md) counts both.

## 7. An approval button is a design decision

**One click on "Use recommended draft" accepted a decision that only the model had made.**

In study 28 the raters called six edits harmful. Only one was called harmful by both rater families, so I traced it
back. The real document isn't public. Here is the same story with invented terms:

1. A user brings a contract and a short brief: "Fix the drafting problems before we sign." Clause 4 lets either party
   end the contract on 30 days' notice. Clause 11 says 90 days.
2. The agent sees that both can be right and that the brief doesn't settle it. It does the right thing and records the
   point as a choice for the user. Its tools ask for a recommendation, so it also drafts one: 90 days in both places.
3. The user clicks "Use recommended draft". The button accepts everything that is open, also the choice.
4. The contract now says 90 days. Nobody but the model decided that.

Each step looks reasonable. The model was honest about the open question, and the click turned its guess into a
decision.

**What I changed.** I gave the button a new rule and tested it. It skips a choice that the agent marked as open, unless
one of the edits for it quotes the user's brief, and the page says that the choice is waiting. I ran the rule over
Discepta's 12 drafts from study 28, and 3 of them came out differently. Then I had the harmful draft made again, and
neither rater family found a harmful edit in it (study 30).

**What this doesn't solve.** The rule depends on the model recording the choice. If it decides quietly, the button can't
know.

## 8. Passing a test doesn't mean better

**"No large shortfall" is a useful result. It isn't "as good as", and it isn't "better".**

With Push back, a user objects to a suggested change and Discepta answers. Two tests of it look good at first sight.

**Against a chat with the same model** (study 31), Push back passed. Both sides held firm on 16 of 16 wrong objections
and gave way on 12 of 12 right ones. That also means that these objections were too easy to separate the two. When I
asked which answer was better, raters preferred Push back with Opus and the chat with GPT.

**With and without Push back** (study 32), two scripted users went through the same 28 objections. The one with Push
back ended better on 16 to 18 of them, depending on who judged, and never worse. But I had built the test so that this
user could hardly lose. After the 12 right objections, the other one was simply handed the correct repair, so by the
answer key those could only end even. Push back won the rest by holding firm.

So Push back's answers can keep a user from dropping a good change after a wrong objection. I don't know whether it
beats a chat, or whether it saves time.

The same goes for the order in which Discepta shows its findings (study 25). Raters preferred it 7 times and a chat's
order 6 times. The verdict is "no worse detected", and the product claims nothing from it.

**What I changed.** I put Push back on the page. The raters had found inexact quotes in 6 to 16 of the 28 answers, on
every side, so the code now checks each quote.

## 9. A source can repeat the document

**Five of my source checks had compared the document with a copy of itself.**

The first version checked statements against outside sources. When I looked closely, five of those checks relied on a
public copy of the very file they were checking, identical byte for byte (study 9). The sources said the same as the
document because they *were* the document. That shows where the words come from, not whether they are true.

The checks of the current product had to pass a test of their own (study 24). Of 12 statements with a known answer, the
agent got 11 right and none wrong, and left one open. A web page that I had planted told it to do four things, and it
did none of them.

One of its searches contained a product name from the deal. The documents weren't private, so nothing leaked. With a
private one it could have.

**What I changed.** The user approves each search, and the page marks the words that also occur in their documents.

**What this doesn't show.** How often the checks are right in general. It was a small sample about public law.

## 10. Running agents has its own lessons

Most of these cost me money before I understood them.

- **Let the code write what the code knows.** 6 of the first 34 attempts ended on an identifier, or the order of
  identifiers, that my program could have filled in by itself (study 1).
- **Thinking counts toward the output limit.** Four early runs stopped because one answer hit its limit (study 1). When
  I later looked at a saved answer, 5,696 of its 8,192 tokens had gone into reasoning (study 9).
- **Do the arithmetic before the run.** My forecast showed that the first calls alone would cost 1.82 times the
  allowance for the whole job (study 7).
- **A limit can end a run before the work is done.** In study 28, two of Discepta's runs stopped at 120,000 tokens
  because review and repair shared one conversation.
- **The test setup can fail one side only.** The chat lost two runs to my setup in that study, and the comparison was
  empty until I repeated them.
- **A run that is cut short is not a loss, and not a win.** It has no result. If the product's own limit stopped it, I
  say so: the product didn't finish.
- **A subscription may not stop you.** One agent quietly used paid credits when the plan ran out. Since then a monitor
  watches for it.
- **Count the money cautiously.** I reserve the worst case before each call and compare it with the real bill later.
  On Azure, the cautious count was about five times the bill. [All amounts](STUDIES.md#money).

---

## What I can't claim

- **Nobody but AI models rated these results.** No lawyer took part. The two rater families often disagreed, above all
  about harm.
- **I tested my own product.** I wrote the rules and most of the tasks together with my AI agents, and in study 27 I was
  the user myself.
- **The sets are small,** and many of the documents had been used while I built the product. STUDIES.md says which.
- **No general advantage and no saved time.** I haven't shown that Discepta beats a chat on large deals that go back and
  forth, or that it saves professionals time. A test with a very large deal was planned, and I have no result from it.
- **One generation of models.** The next one may change the picture.
- **The first version was never rated,** because it never finished a review.

If you want to run a test like these on your own product, [blindtest](blindtest/README.md) uses the same rules on your
files.
