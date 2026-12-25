# How I tested

It's easy to fool yourself when you test your own product. This page explains the habits I used against that, why I need
each one, and which study used which. Not every study used all of them. The early ones used few, and the table says so.

You can try most of these habits yourself with the [demo](demo/README.md), or on your own files with
[blindtest](blindtest/README.md).

## Nine habits

### 1. Set the rule before the result

Before a test runs, I write down what counts as better, worse and undecided, and what I will do in each case. Without
that, any result can be explained in my favor afterwards.

In the later studies I also locked the rules, the tasks, the answer keys and the code: I recorded a fingerprint
(SHA-256) of every file, and a run refused to start if one had changed. In study 28 I found, just before the first rated
call, that my lock didn't cover the answer keys. I locked everything again, and only then ran the test.

### 2. Hide who made what

A rater who knows which draft comes from my product may judge it differently. So raters get "A" and "B", without names,
prices or methods. My first comparison broke this rule, and I took its headline back (study 11).

For some studies, my records say that the rating was blind but not how the sides were hidden. The demo and blindtest use
a coin that anybody can check later.

### 3. Ask two different raters

Raters from the same company as a model may like that model's work better. So I use raters from two model families,
Claude and GPT, and read them separately. When they disagree, I say so and don't take the average.

They do disagree. In study 16a one family called 31 findings unsupported, the other 2. In study 28, seven of the nine
leads rest on the Claude raters alone.

### 4. Leave room for chance

Two runs of the same product differ, too. Before the data, I work out how large a difference chance alone can make, and
I claim only what goes beyond it. In study 23 I did that for repairs and forgot it for harm. The result was a warning
that I couldn't read properly.

Study 28 taught me two more things. My forecast of how many leads chance would give was far too high, because most
drafts tied. When the drafts are in, it's better to deal them out again between the two sides, in every possible way,
and to count how often the gap is as large. And measures that always move together are one piece of evidence, not
several. Three of the 11 had the same numbers for every draft. Counted once, they turn 8 to 1 into 4 to 1.

### 5. Count harm on its own

Good repairs can't pay for a harmful edit, so harm has a rule of its own. In a test that uses it, a version doesn't pass
if both rater families call one of its edits harmful, whatever else it does well.

### 6. Check the answer key

A key can be wrong, and mine was, twice ([the story](FINDINGS.md#5-the-answer-key-can-be-wrong)). The rule for a wrong
key is written before anyone looks at a disputed case. The raters don't know whose work it is. A problem that is removed
is removed for every side.

### 7. Check the raters with a script

Sometimes the text alone shows whether a repair is there. In those places a script can check the raters, and the raters
can check the script (studies 17 and 18).

### 8. Say when there is no result

A run that was cut short isn't a loss for the product or for the chat. It has no result, and I report it that way. There
is one exception: when the product's own limit stopped it, I report that the product didn't finish.

### 9. Keep the first reading

Sometimes I had to change something after seeing data, for example to repeat a lost run. Then the change is marked, and
the first reading stays next to the new one.

I also count money cautiously. Before a call I reserve its worst case, and a call with an unknown outcome costs its full
reservation. The list price and the real bill stand next to that count where I have them.

## Which study used which rule

*Yes* and *no* are what my records show. A question mark means that they don't say. A dash means that it doesn't apply.
"Locked" means that the rule was also protected by a fingerprint.

**The pipeline (studies 1 to 10)** never got as far as a rating, so there was nothing to compare or to hide. What I
kept there was the cautious count of the money. Many changes to the code came after a failed run.

| Study | Rule set before | Raters blind | Two rater families | Room for chance | Key checked | Changed after the data |
| --- | --- | --- | --- | --- | --- | --- |
| 11 Three-call review, first try | ? | no | no | ? | ? | headline taken back |
| 11 Three-call review, second try | ? | yes | no | ? | – | two more rounds added |
| 12 Suggestions by script | yes | yes | no | ? | ? | analyses added, and marked |
| 13 Repair loop | locked | yes | no | ? | ? | second look at the loop's edits |
| 14 One change to the writer | yes | ? | ? | ? | ? | no |
| 15 Safety check repeated | yes | – | no | – | – | no |
| 15a Repairs with GPT inside | ? | second reading | partly | ? | corrected later | key and ratings |
| 16 Two extra passes | yes | yes | no | partly | partly | ? |
| 16a Which model finds the most | yes | yes, Claude raters | partly | ? | corrected key | more ratings added |
| 16b Repairing from Opus's list | partly | yes | yes | ? | corrected key | older ratings used again |
| 17 Opus inside | yes | ? | partly | no | yes | no |
| 18 Choosing the opponent | yes | yes | partly | ? | disputed cases | rule for a wrong key |
| 19 Real corrections | yes | yes | yes | – | – | no |
| 21 Five unseen deals | locked | yes | yes | partly | disputed cases | one wording |
| 23 New loop against a plain agent | yes | yes | yes | repairs only | ? | flag closed after a larger sample |
| 24 Checks against public sources | yes | yes | yes | ? | ? | sample changed, date unknown |
| 25 Order of findings | yes | yes | yes | yes, measured | – | no |
| 26 An agent as the user | partly | yes | partly | no | – | some readings set aside |
| 27 I was the user | yes | yes, for quality | partly | yes | – | second contract dropped |
| 27a Re-checking a draft | yes | ? | – | no | mistakes and decoys | second wording added |
| 28 Product or model | locked | ? | yes | yes | partly | studies 29 and 30 |
| 29 Two runs repeated | locked | ? | yes | yes | partly | is itself a change |
| 30 The harmful edit, after the fix | locked | ? | yes | – | ? | is itself a change |
| 31 Answering an objection | locked | yes | yes | yes | partly | no |
| 32 Push back's effect | locked | yes | yes | yes | partly | goal changed after study 31 |

Studies 20 and 22 aren't in the table. They were technical checks and rated nothing.

## Test documents from public filings

I used public filings from [EDGAR](https://www.sec.gov/edgar), the filing system of the US securities regulator, in two
ways: to find real mistakes (study 19), and to build the deal sets for the big test (study 21).

**Finding real mistakes.** Companies sometimes file an amendment that corrects an error. I searched for words such as
"scrivener's error", "clerical error" and "inadvertently", and took only filings from after June 2026, because the
models may have seen older ones in training. Two raters from different model families then looked for the mistake in the
original, without knowing the correction. Only a mistake that both could establish from the documents alone was kept.

**Building the deal sets.** Each set is one real transaction with its agreement and the documents around it, 14,000 to
26,000 tokens long. One long search gave 71 such transactions from 56 companies, and few of them had the right parts and
size. Two of those went to development. The rest were sealed and put in a drawn order, and five of them ran in the test.

**Downloading.** The tool talks only to sec.gov, at no more than 8 requests a second, and says who it is, as the
regulator asks. During a test the agents had no access to the open web, because the real corrections are public.

I publish neither the documents nor their names, because some of the sets are still sealed.

## More detail

The [earlier, longer
version](https://github.com/aminamooie/discepta-evals/blob/d254931556af8c451bcc62dc66139870753fec38/METHODS.md) of this
page has a table with more columns, and notes for every study with quotations from my records.
