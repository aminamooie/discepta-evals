# A whole test on invented data

This demo follows the steps of my blind tests on invented data, from the locked rules to the verdict. No model is
called, and nothing here is a result about Discepta. It shows how the steps fit together, and what an honest report
looks like when something goes wrong on the way.

You need Python 3.11 or later and nothing else. From the main folder:

```
python3 -m demo run
```

It takes less than a minute, prints a report, and writes one or two files per step to `demo/output/`. Run it again and
you get exactly the same files.

To test your own product, use [blindtest](../blindtest/README.md). It applies the same rules to your files.

## The setting

Two versions of a product each review the same 40 short documents. The old version is called "baseline" and the new one
"candidate". Two raters compare the results. In my studies the raters were AI models. Here they are small scripts with
different tastes: one is strict about harm, the other about completeness.

## Step by step

The printed report uses the same numbers.

**1. Lock the rules.** All settings and all 40 documents go into one file, `manifest.json`, and its fingerprint
(SHA-256) is recorded before any rating. If the file changes afterwards, the test refuses to run. To try that, write a
copy:

```
python3 -m demo freeze --out scratch
```

Change a character in `scratch/manifest.json`, then run:

```
python3 -m demo rate --out scratch
```

A fingerprint only helps if nobody can quietly change it along with the file. So publish it somewhere before the test.
With `python3 -m demo rate --digest <sha256>`, the demo compares the file with the fingerprint that you published.

**2. Check the rule itself.** Before the test, the demo tries its rule on 1,000 invented tests in which the two versions
are equally good. It wrongly finds a difference in 13 of them, or 1.3%. (`false_alarms.csv`)

![Bar chart of false alarms between two equal versions: 1.3% for the combined rule, 2.8% and 2.3% for each rater alone,
all under the allowed 5%.](../tables/demo_false_alarms.svg)

**3. Set aside runs that were cut short.** One of the 80 runs hits the limit of the test. It isn't a loss for that
version. It has no result, and the report says so. (`cut_short.csv`)

**4. Hide who made what.** For each document, a coin decides which version is shown as "A". The coin comes from a
published phrase and the name of the document, so anyone can check it later. (`blinding.csv`)

**5. Collect the ratings.** Each rater says which result is better, or that they are even, and separately marks every
edit that would do harm. One document is too long for one of the raters. That rating is listed as missing, and nobody
guesses it. (`ratings.csv`, `missing.csv`)

**6. Read each rater alone.** One prefers the new version 24 to 8. The rule asks for 23 of 32, so that's "better". The
other prefers it 21 to 12. The rule asks for 23 of 33, so that could still be chance. (`allowance.csv`,
`family_readings.csv`)

**7. Read them together.** The new version is "better" only if both raters say so. Here they don't, so the result is
inconclusive. The documents on which they disagree are listed for a closer look. (`outcomes.csv`, `disputes.csv`)

**8. Look at harm on its own.** Both raters call the same edit of the new version harmful. With one of those it can't
pass, whatever the counts say. (`harm.csv`)

**9. Check the raters.** Whether a quote really appears in the document is a question that a script can answer exactly.
So the demo compares the raters with a script. One is right on 78 of 78 results, the other on 73 of 76.
(`script_check.csv`)

## The verdict

```
Verdict              none. The test is incomplete, so the counts above describe only what was rated.
```

A run and a rating are missing, so the demo shows its counts and gives no verdict. I built it that way on purpose. When
you test a product that you want to succeed, this is the moment when it's tempting to report the counts anyway.

If you use the code in your own program, `Judged.conclusion` follows the same rule: it's `None` as long as a run or a
rating is missing.

## How close it is to my studies

The rule that both raters must agree comes from studies 21 and 32, and harm as a gate from study 28. Trying the rule on
equal versions first is what I did in studies 27, 28, 31 and 32. The coin is only an example. For some studies my
records say that the rating was blind, but not how the versions were hidden. [METHODS.md](../METHODS.md) shows which
study used which rule.
