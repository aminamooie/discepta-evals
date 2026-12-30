# discepta-evals

**When is an AI product worth more than a plain chat with the same model?**

Anyone who builds on a frontier model has to face this question. I asked it of my own product.
[Discepta](https://discepta.com/) is an AI platform for adversarial diligence on high-stakes documents. It looks for
the weak points in a contract or a memo before the other side does, and suggests repairs.

From August to December 2026 I ran more than 30 studies on it, 16 of them against a plain chat or a general-purpose
agent. My answer so far:

- **For the review, yes, in one test.** Three steps instead of one prompt gave the better review on all six documents.
  That was an earlier version of Discepta.
- **For the finished document, a plain model often matched or beat Discepta.** Those findings reshaped the product. I
  replaced the engine of many steps with one strong agent and built a workspace that preserves evidence, decisions and
  unresolved questions across drafts.

I have built the product three times, and today's version is the simplest. This repository has the lessons, the numbers
behind them, and a small tool to run the same kind of blind test on your own product.

[What I learned](#what-i-learned) · [Test your own product](#test-your-own-product) · [All findings](FINDINGS.md) ·
[Every study](STUDIES.md) · [Glossary](GLOSSARY.md)

## One of the tests

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="tables/who_finds_who_fixes-small-dark.svg">
  <source media="(max-width: 600px)" srcset="tables/who_finds_who_fixes-small.svg">
  <source media="(prefers-color-scheme: dark)" srcset="tables/who_finds_who_fixes-dark.svg">
  <img src="tables/who_finds_who_fixes.svg" alt="Repairing more and harming less are separate goals. Five AI setups worked from the same list of problems in the same three documents. The goal was at least 18 repairs with at most 3% harmful edits, and no setup reached it. GPT agent: 18 of 22 planted problems repaired, 10 of 77 edits harmful (13%). Claude Opus agent, maximum effort: 19 of 22 planted problems repaired, 4 of 66 edits harmful (6.1%). Discepta, before its safety check: 18 of 22 planted problems repaired, 2 of 58 edits harmful (3.4%). Claude Opus agent, high effort: 17 of 22 planted problems repaired, 1 of 50 edits harmful (2%). Discepta, final draft: 16 of 22 planted problems repaired, 0 of 47 edits harmful (0%).">
</picture>
</p>

Three documents had 22 planted problems in them. Claude Opus listed the problems it found, and five AI setups repaired
from that same list. I wanted at least 18 repairs with at most 3% of the edits harmful. Nobody got there.

The two blue dots are Discepta with Opus inside, before and after its own safety check. The check removed both harmful
edits, and two good repairs went with them. The same model as a plain agent at high effort came closest to that final
draft: 17 repairs and one harmful edit, against 16 and none.

One total score would have hidden this. So I count repairs and harm separately, and I set a goal for each before the
test. Two Claude raters had to agree on every count. My rule also asked for a GPT rater, who couldn't rate every
document, so this test has no verdict.

## What I learned

1. **A plain chat is a hard opponent.** With Claude Opus on both sides, the chat led in 8 of 55 comparisons (11 measures
   on three document sets, most of them rated by both Claude and GPT) and Discepta in 1. That looks clearer than it is.
   All nine leads come from the two sets that I had used for development. Three of the measures also have the same numbers
   for every draft. Count them once, and it's 4 to 1, a gap that chance alone gives more than 1 time in 4. On the one
   contract held out from development, neither side showed a clear advantage across 15 comparisons. More unseen
   documents are needed to determine whether that holds. If you build on a model, test your product against that model
   alone. ([More](FINDINGS.md#1-a-plain-chat-is-a-hard-opponent))
2. **A better review is not yet a better document.** My review in three calls (a first pass, a second look and a merge)
   came first on 6 of 6 documents. When a script applied suggestions like these, 27 of its 59 edits did harm.
   ([More](FINDINGS.md#2-a-better-review-is-not-yet-a-better-document))
3. **Safety has a price.** The check that removed two harmful edits also lost two good repairs. An agent that repairs
   more can damage more, too, so look at both numbers. ([More](FINDINGS.md#3-safety-has-a-price))
4. **Every extra step must earn its place.** In my biggest test, an engine of many steps repaired 30 of 33 planted
   problems, on five deals that no side had seen before. A plain GPT agent repaired 28.5 on average, and Opus, working
   from the problem lists of both models, 30.5. My rule calls that "no advantage", and the engine cost $9.42 a run
   against about $0.38 for the GPT agent. I replaced it with a single agent.
   ([More](FINDINGS.md#4-every-extra-step-must-earn-its-place))
5. **The answer key can be wrong.** That test began with 50 planted problems. For 17 of them my key had rejected correct
   repairs, so I removed them for every side. When your product fails a test, check the test too.
   ([More](FINDINGS.md#5-the-answer-key-can-be-wrong))
6. **A few words can change the result.** Edited drafts came back to Discepta with nine planted problems in them. With
   the old instructions it found one at best. With new instructions and the same model it found 8 in the first run and
   all 9 in the second. ([More](FINDINGS.md#6-a-few-words-can-change-the-result))
7. **An approval button is a design decision.** One click on "Use recommended draft" accepted the model's own guess
   about an open question. With the fix that I tested, such a question waits for the user, unless one of the edits for
   it quotes the user's brief. ([More](FINDINGS.md#7-an-approval-button-is-a-design-decision))

[FINDINGS.md](FINDINGS.md) has all ten lessons, each with its numbers and with what it doesn't show.

**[Watch The Other Side (3:55)](https://discepta.com/)**, a film that follows an invented deal through Discepta. The
numbers on this page come from the studies, not from the film.

## How the tests changed the product

<p>
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="tables/product_timeline-small-dark.svg">
  <source media="(max-width: 600px)" srcset="tables/product_timeline-small.svg">
  <source media="(prefers-color-scheme: dark)" srcset="tables/product_timeline-dark.svg">
  <img src="tables/product_timeline.svg" alt="Timeline of what each evaluation changed in Discepta, August to December 2026, in date order. Of the 14 evaluations shown, 7 changed the product, 5 held something back or dropped it, 1 changed how I test and 1 recorded no change. Aug–Sep, a pipeline of five stages. Aug 21–24: 34 attempts to finish one review: none finished. Product changed: Finished steps are saved for the next try. Sep 13: The rescue run: stopped at its $30 limit, no signed review. Held back or dropped: Retired as the launch path on November 10. Oct–Nov 10, a review-and-repair engine. Oct 26: Three-call review against one prompt, same model: first on 6 of 6 documents. Product changed: The three-call review became the core. by Oct 26: A script that applies suggested edits: 27 of 59 edits harmful, 6 of 108 for a chat. Testing changed: I count repairs and harm separately. Oct 27: The repair loop against a chat: fewer new serious problems, but goals missed. Held back or dropped: Discepta may not apply repairs yet. Oct 31: Two extra passes to find more problems: 1 and 0 more found, 3 needed. Held back or dropped: I stopped adding passes. Nov 3: Discepta's safety check: removed 2 harmful edits and 2 good repairs. No change recorded: None. Nov 9–10: The engine against plain agents on five unseen deals: no advantage. Held back or dropped: One agent replaced the engine. Nov 10–Dec 9, one agent in a workspace. Nov 10–12: Checks against public web sources: 11 of 12 right, none wrong. Product changed: The checks went into the product. Nov 20–29: Me as the user, with Discepta and with a chat: no verdict, leaning to the chat. Product changed: A plan to repair the product. Dec 4: Re-checking a returned draft: 8 and 9 of 9 mistakes found, no false alarms. Product changed: The new instructions went into the product. Dec 5: Discepta against a chat with the same model: with Opus, the chat led 8 to 1, but not on the new contract; with GPT, no result. Held back or dropped: The new drafting step stayed optional. Dec 6: One harmful edit, traced back: one click accepted the model's own choice. Product changed: Open choices wait, unless an edit quotes the brief. Dec 8: Answering a user's objections, against a chat: no large shortfall found; raters preferred it with Opus and the chat with GPT. Product changed: Push back built, with a check of every quote. Showing 14 of the 43 rows in data/product_timeline.csv. All rows, with their sources: tables/product_timeline.md.">
</picture>
</p>

[The full timeline](tables/product_timeline.md) lists all 43 rows. In short: the first version was a chain of five model
stages, and it never finished a review. The second was an engine that reviewed, repaired and checked in fixed steps. It
worked, but it couldn't beat a plain agent. The third is today's product, one agent in a workspace. The model does the
thinking. The workspace keeps what a chat doesn't: the versions, the exact evidence, the user's decisions, and what is
still open.

## Quick start

You need Python 3.11 or later. Nothing here needs a package, an API key or a network connection.

```
git clone https://github.com/aminamooie/discepta-evals
cd discepta-evals
python3 -m demo run
```

The demo runs my whole test procedure on invented data. One run is cut short on purpose, so you can see what an honest
report looks like when something is missing:

```
INCOMPLETE: 1 run cut short, 1 of 78 ratings missing
...
Verdict              none. The test is incomplete, so the counts above describe only what was rated.
```

More to try:

- **Set your own limits** for the test in the first figure. Open [`examples/repairs.html`](examples/repairs.html) from
  your copy in a browser. With the limits that I had set, nobody passes. Ask for 17 repairs instead of 18, and a plain
  Opus agent does. Ask for 16 and no harm at all, and only Discepta's final draft does. The limits decide who wins, so
  set yours before the test.
- **Count again who leads** in lesson 1, from the numbers of every draft: `python3 -m tools.e1`. It also shows how often
  chance alone would give such a gap, and why 0 to 0 isn't always a tie. In my first comparison with GPT on both sides,
  every one of the 55 comparisons lacked a draft.
- **Rebuild the tables and figures** from the data and compare them with the ones here:
  `python3 tools/regenerate.py --check`

## Test your own product

If you read two answers side by side and know which one is yours, you will probably like yours more. `blindtest` takes
that knowledge away. Its example is invented: two raters compare "my-product" with "plain-chat" on twelve small tasks.

```
python3 -m blindtest example
python3 -m blindtest read blindtest-example/test
```

```
anna: my-product 10, plain-chat 1, even 1 (10 needed) -> better
ben: my-product 9, plain-chat 1, even 2 (9 needed) -> better

Together: better, because every rater's reading says better.
Harm in my-product: 07 (every rater)
Harm in plain-chat: 12 (every rater), 02 (only anna), 05 (only ben)

Verdict: NOT PASSED. my-product is better on the counts, but it did harm that every rater saw.
```

Both raters clearly prefer "my-product", and it still doesn't pass, because of one answer that did real damage. For your
own test you need three folders: the tasks, your product's answers and the other side's answers. The
[guide](blindtest/README.md) has the four steps, and a table that says how many tasks you need.

## What is in this repository

| Path | What it holds |
| --- | --- |
| [`FINDINGS.md`](FINDINGS.md) | Ten lessons for anyone who builds on a language model |
| [`STUDIES.md`](STUDIES.md) | Every study, also those that failed or stopped halfway: what I asked, what happened, what I changed, what it cost |
| [`METHODS.md`](METHODS.md) | How I tested, and which study used which rule |
| [`GLOSSARY.md`](GLOSSARY.md) | The words, and the old study names in the data files |
| [`blindtest/`](blindtest/README.md) | The tool for your own blind test |
| [`demo/`](demo/README.md) | The whole procedure on invented data, from the locked rules to the verdict |
| [`examples/repairs.html`](examples/repairs.html) | The page on which you set your own limits |
| `data/` | The numbers, as CSV files |
| [`tables/`](tables/README.md) | The tables and figures made from them, listed by study |
| `tools/`, `tests/` | The scripts that build the tables and figures, and the tests |

**What isn't here:** the prompts, the documents and their names, the answer keys, and what the raters received. Discepta
is a product, and some of the document sets are still sealed for later tests.

## Limits

- **Every rater was an AI model,** from the Claude or the GPT family. No lawyer took part.
- **I tested my own product.** I wrote the rules and most of the tasks together with my AI agents, and in one study I
  was the user myself.
- **The sets are small,** and many of the documents had been used while I built the product.
- **One generation of models.** From October on, GPT was GPT-6.1 Sol and Opus was Claude Opus 5.5, wherever my records
  name the version. The next models may change the picture.
- **I haven't shown that Discepta saves time,** or that it beats a chat on large deals that go back and forth.
- **You can check my arithmetic, not my raters.** The tables, the figures and the leads can be computed again from the
  published counts. The documents behind the counts aren't public.

[What I can't claim](FINDINGS.md#what-i-cant-claim) has more.

## How I made it

I designed the comparisons, set the acceptance criteria and used the results to decide what to change in the product. I
worked with AI coding agents (Claude Code and Codex). They wrote code and tests, ran the studies with me, reviewed the
work and helped to draft these pages.

**License:** the code is under the MIT license ([LICENSE](LICENSE)): `blindtest/`, `demo/`, `examples/`, `tools/`,
`tests/`, `.github/` and `pyproject.toml`. The text, tables and data are under CC BY 4.0 ([LICENSE-docs](LICENSE-docs)):
every `.md` file, `data/`, `tables/` and `demo/output/`.
