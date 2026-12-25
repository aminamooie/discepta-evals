# Test your own product blind

You have a product built on an AI model. Is it better than a plain chat with the same model, or better than
last month's version? If you read the two answers side by side and you know which one is yours, you will probably like
yours more. This small tool takes that knowledge away.

It uses the rules that I used for Discepta. It needs Python 3.11 or later and nothing else: no packages, no API key,
no network. Run all commands from the main folder of this repository.

## Try the example

The example is invented: twelve short tasks about a contract, answers from "my-product" and from "plain-chat", and two
raters who have already filled in their sheets.

```
python3 -m blindtest example
python3 -m blindtest read blindtest-example/test
```

```
my-product against plain-chat: 12 tasks, 2 raters
Key: sha256 613c4e7c6130908c9881d5cbbd69ad4d792b75a9f9a55f4a9410d857ba0de50a

anna: my-product 10, plain-chat 1, even 1 (10 needed) -> better
ben: my-product 9, plain-chat 1, even 2 (9 needed) -> better

Together: better, because every rater's reading says better.
Harm in my-product: 07 (every rater)
Harm in plain-chat: 12 (every rater), 02 (only anna), 05 (only ben)

Verdict: NOT PASSED. my-product is better on the counts, but it did harm that every rater saw.
```

Both raters clearly prefer "my-product". But in task 07 it made two clauses fit together by removing the limit on
the supplier's liability, and both raters saw the damage. So it doesn't pass. A good average must not hide that.

What the raters got to see is in `blindtest-example/test/packets`. Open the folder `07` there to find the damage
yourself.

## How many tasks do you need?

More than you think. This table shows how often one rater would notice that your version really is better:

| Tasks with a winner | Wins needed | It really wins 60% | It really wins 70% | It really wins 80% | It really wins 90% |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 10 | 9 | 5% | 15% | 38% | 74% |
| 20 | 15 | 13% | 42% | 80% | 99% |
| 30 | 21 | 18% | 59% | 94% | 100% |
| 50 | 33 | 24% | 78% | 99% | 100% |
| 100 | 61 | 46% | 98% | 100% | 100% |

For example, if your version really wins 70% of the time, a test with 20 tasks will miss it more often than not. Many
of my own tests were too small for this reason.

The verdict is stricter than one rater, because every rater has to say "better". In the same example, two raters who
judge independently would both notice it only about 17% of the time.

`python3 -m blindtest plan` prints the table. With fewer than 6 tasks no test can show a winner, and the tool warns you.

## Run your own

**1. Collect the answers.** Make three folders with one file per task, and use the same file names in each:

```
tasks/01.md        what you asked for, with the document or the facts a rater needs
my-product/01.md   your product's answer
plain-chat/01.md   the plain chat's answer
```

Give the chat a fair chance: the same model, the same documents and a good prompt.

**2. Prepare the test.** Name your raters. A rater can be a person or an AI model. The names have to differ in more than
capital letters, because on a Mac or on Windows `Anna.csv` and `anna.csv` are the same file. One sheet never counts for
two raters.

```
python3 -m blindtest prepare --tasks tasks --mine my-product --other plain-chat \
    --rater anna --rater ben --giveaway "Acme" --out my-test
```

`--giveaway` names a word that would tell a rater whose answer it is. `prepare` refuses answers that contain it. It can
search only plain text (UTF-8), so it stops at any other file, such as a PDF or a Word document. Look through those
yourself before you hand out the packets, also at their properties, where a name can hide. Look at the format too: if
only one of the two starts with a summary, raters will soon know which is which.

At the end, `prepare` prints a line that starts with `Key: sha256`. That's a fingerprint of the key, the file that says
whose answer is whose. Send the line to someone before the rating starts, and you can show later that neither the key
nor the answers were changed.

**3. Let the raters work.** Everyone gets the `packets` folder and their own sheet from `ratings`. The rules for them
are in `packets/HOW-TO-RATE.md`. Keep `private` to yourself, because it holds the key. Somebody who fills in the sheet
in Excel should save it as "CSV UTF-8".

If a rater is an AI model, start a new conversation for each task. Paste the text of `HOW-TO-RATE.md`, then the task,
answer A and answer B, and ask for the four entries of the sheet: `better`, `harm_in_A`, `harm_in_B` and `note`. Copy
its reply into the sheet.

**4. Read the result.**

```
python3 -m blindtest read my-test
```

As long as a rating is open, it shows nothing. This way nobody stops the test at the moment when it looks good.

## How the verdict is made

1. **Each rater alone.** Tasks that a rater calls even don't count. For the others, an exact sign test says how many
   wins can't be explained by chance.
2. **All raters together.** "Better" needs every rater to say it. If they disagree, the result is inconclusive.
3. **Harm.** If every rater finds harm in the same answer of your version, it doesn't pass, however good the counts are.
   Harm that only one rater saw is listed too, and so is the harm in the other version.
4. **Gaps.** If a rating was skipped or an answer is missing, you see the counts and no verdict.

"Inconclusive" doesn't mean that the two versions are equal. It means that this test can't tell.

## What I learned about raters

- **Use two different ones.** When I used AI raters, I took them from two model families, Claude and GPT. In one
  study a GPT rater called 31 of 108 findings unsupported, and the two Claude raters called 2 unsupported
  ([study 16a](../STUDIES.md#16a-which-model-finds-the-most)).
- **A better review isn't a better document.** Let raters judge what you deliver, not only the advice about it.
- **Decide before you look.** Choose the tasks, the raters and what counts as harm before the first answer is rated.

## What it doesn't do

It doesn't run your product, call a model or judge anything itself. It can't tell whether your tasks are the ones that
matter to your users. And it's a test of preference: whether an answer is *right* is for the raters to find out.
