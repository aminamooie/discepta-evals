# The demo: the judging method on synthetic data

The demo shows the judging method on synthetic data. It does not reproduce the historical results.
Some of its rules follow rules that a study registered before its data, and each step below names
the study. Others are the demo's own illustration: no record names a hash coin, and most records say
only that rating was blind, not how ([METHODS.md](../METHODS.md)). It needs Python 3.11 or newer and
nothing else: no packages, no network, no model calls, no cost. From the repository root:

```
python3 -m demo run
```

The run takes under a minute, most of it the equal-arms check. It writes its tables and a short
report to `demo/output/`. It prints the same report, with two lines about the freeze before it and
one line naming the output folder after it. A fresh run reproduces the committed files byte for
byte. `python3 -m demo --help` lists the commands.

**The default run is intentionally incomplete.** One of 40 items stops at the
evaluation limit. One of the 78 remaining rating slots has no verdict. The available
sample still shows the sign-test mechanics. One scripted family reads “better” and the
combined diagnostic is inconclusive. The study verdict is **withheld**. Both summary
CSVs put the scope on every row. For a programmatic conclusion use `Judged.conclusion`,
which returns `None` when either a run or a required rating is missing.

Two synthetic arms are compared, a baseline and a candidate. A reading says whether the candidate
is better or worse than the baseline, or that the evidence is inconclusive. What the run shows, in
order:

1. **A freeze.** The protocol settings, the synthetic set of 40 items, the noise allowance and the
   equal-arms check go into `demo/output/manifest.json`, and its sha256 into `manifest.sha256`,
   before any rating. Rating starts only if the manifest still hashes to the frozen digest. To see a
   refusal, run `python3 -m demo freeze --out scratch`, change any byte of
   `scratch/manifest.json`, then run `python3 -m demo rate --out scratch`. The demo stores the
   digest next to the manifest, so anyone who can change one can change both: a freeze proves
   something only if its digest was published, somewhere the raters can't change it, before any
   rating. `python3 -m demo rate --digest <sha256>` checks the manifest against a digest published
   elsewhere.
2. **Runs cut short.** A run that the evaluation's own limit stops has no reading and is never a
   loss for its arm. It is listed with its reason (`cut_short.csv`), never dropped. The synthetic
   set has one such run. A stop at the product's own bound would still have no reading, but I
   would report it as the product failing to finish, not as no one's loss
   ([METHODS.md](../METHODS.md)).
3. **Hash-coin blinding,** the demo's illustration. For each item, a coin taken from the sha256 of
   the published salt and the item id decides which arm is shown as "A". The salt is in the
   manifest, so anyone can recompute every coin (`blinding.csv`). Raters see only a packet: the
   document and two outputs labelled A and B. The key is applied once every rating slot holds a
   rating or a recorded failure, not before.
4. **Two rater families.** Two scripted, deterministic raters stand in for two model families. Each
   says which output it prefers, or neither, and separately calls each edit it judges harmful. One
   is stricter on harm and on findings that are not real problems; the other weighs completeness
   more.
5. **Each family's reading.** A family's own verdicts get an exact two-sided sign test on its
   decisive items, those where it prefers one output, at a level fixed in the manifest
   (`allowance.csv`). The family reads "better" or "worse" only beyond that allowance; otherwise its
   reading is "inconclusive" (`family_readings.csv`).
6. **Agreement across families.** As Stage D and Unit 7 registered, the combined reading is
   "better" or "worse" only when every family's reading says so. When the families disagree on
   direction, or one family's reading stays within the allowance, it is "inconclusive". The items
   where the families disagree are listed for re-checking (`disputes.csv`); they do not decide the
   reading.
7. **The harm gate.** As E1 registered, harm is a gate, not a weight: if both families call the same
   candidate edit harmful, a "better" reading is held, whatever the counts (`harm.csv`). The gate
   acts on the families' calls. The scripted raters simulate each family's noisy perception of the
   synthetic truth; blinding hides which arm is which, not the truth.
8. **A noise allowance modelled before data.** Before any rating, the whole rule runs on 1,000
   synthetic sets with equal arms, and its false alarms are counted (`false_alarms.csv` and the
   figure below). E1, F7, Unit 7 and T2 each modelled their allowance on equal arms before data.
9. **Incomplete-run accounting.** A rating that fails is listed with its reason (`missing.csv`),
   counts for neither arm, and labels the run INCOMPLETE. The synthetic set includes an over-long
   item, so the demo shows this.
10. **Raters against a script.** Whether every quote appears word for word in the document is
    decided by the text alone. A script answers it exactly, and each family's answers are compared
    with the script's (`script_check.csv`).

The demo makes no change to its rule after its data. Under the registered rules, such an amendment
is labelled as one, and the frozen reading stays the reference.

![Bar chart: the false-alarm rate on equal arms for the combined reading and for each family alone, with a tick at the nominal level. The same numbers are in tables/demo_false_alarms.md.](../tables/demo_false_alarms.svg)
