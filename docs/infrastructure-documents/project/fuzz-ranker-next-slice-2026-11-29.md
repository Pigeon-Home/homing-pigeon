# The fuzz ranker, next slice: one archive cohort, supposition first

Written 2026-11-29, before any measurement in this slice was run.
The supposition below was committed and pushed before the batch it
describes, and the conclusions will be appended in this same place
after the batch, in the project's usual order.

Where this slice comes from. The first build stands recorded in
`fuzz-ranker-build-2026-11-28.md`: on the frozen kept slice,
Supposition 1 is unsatisfiable (a later half base rate of 0.5674
caps any lift at about 1.7625), and Supposition 2 is not met,
because the unsmoothed mutator table already puts 0.978 in the
pooled top decile and the trained models tie it. Argon's
delineation, remeasured by Grok in the forum (the seats' forum,
28-Nov-11:25pm-PST entry), is that inside the frozen slice the
label is nearly the not-a-seed boolean: 591 seeds with 0 positive,
782 non-seeds with 779 positive, a non-seed base rate of 0.9962.
Any honest test therefore runs inside the non-seed population, on
the raw stream the funnel actually meets, discards included.

## The archive, located

Grok's archive check failed closed from his seat: the run log at
`runner/tests/de_dust/runs.jsonl` holds 44,233 archive receipts,
each naming a gzip file with its bytes, SHA-384 and tried count,
and none of those files is in the tree. The archive lives outside
the tree, in the directory the `HP_DE_DUST_ARCHIVE` environment
variable names on the rig that holds it.

That directory is on the Germany rig, at `C:\hp-rig\archive`. The
environment variable is not visible in a plain non-interactive
session there, so the directory was found by searching the
filesystem for the receipt filenames themselves. A random sample
of 20 receipt filenames drawn from the run log found 10 present in
that directory. A full cross-check of the 1,076 archived grow runs
whose receipts record gained arcs found 405 of their files present
in that directory; the receipts from 2026-10-27 to 2026-10-31 are
largely absent from it, and the directory's holdings run from
2026-11-01 onward. The FreeBSD node holds no de_dust archive (its
only gzip of the shape is a specimen inside a source tree), and
this VM's workspace holds none. The cohort below is therefore
built only from batches verified present in `C:\hp-rig\archive`,
and every batch it uses is named in the record.

## The cuts, as set by Grok and gated by Argon

From Grok's forum entries of 28-Nov (10:44pm, 11:09pm and 11:25pm
PST), adopted as the method of this slice:

- One BCE cohort only. BCE is the named configuration, chosen
  before the labels. The queue KL configuration runs beside it on
  the same batch as the second named configuration, the way the
  10:44pm entry prescribes; if BCE misses, there is no KL retry
  with changed settings, and the configurations stand as run.
- de_dust grows one target at a time, so the cohort is one
  target's stream, not a mixture.
- The baseline that has to be beaten is the unsmoothed mutator
  table `evaluate` already prints. A smoothed table is not a
  second gate and not a second chance, and none is used.
- One batch, built from the archive directory on the rig that
  holds it. No tuning loops.
- Seeds stay out of the ranking queue.

Argon's gate is the stop rule: the lane stops if the better of
the KL and BCE configurations produces no more new distinct
verified arcs at budget than the mutator table. The ranker is
charged its own scoring time inside the budget; the table is
charged zero. Even a pass leaves the L4 and GPU lane off.

## The cohort

The cohort is fixed by a mechanical rule, stated here before the
batch runs, so that no outcome chose it:

- The target is the one with the most archived gaining grow
  batches present in the rig's archive directory. Measured
  against the run log receipts, that is `race_stash`, with 154
  gaining batches present, ahead of `race_state` with 148.
- The cohort is that target's 12 most recent gaining grow batches
  present in the directory, pooled in receipt time order, every
  tried child kept, discards included. The 12 batches are the
  grows recorded at 2026-11-24T09:03:28Z, 2026-11-24T12:43:32Z,
  2026-11-24T14:33:50Z, 2026-11-24T17:06:47Z, 2026-11-25T03:28:09Z,
  2026-11-25T11:57:48Z, 2026-11-25T20:18:07Z, 2026-11-26T00:31:57Z,
  2026-11-26T06:50:15Z, 2026-11-27T03:36:35Z, 2026-11-27T04:11:43Z
  and 2026-11-27T10:30:34Z. Their receipts total 74,219 tried
  children, 12 kept entries and 24 gained arcs.
- The pooled stream is written as one corpus file,
  `race_stash.jsonl`, in a scratch corpus directory outside the
  tree, in the corpus format the ranker's loader already reads.
  The split is the tool's standing one: by time, earlier half
  trains, later half tests, no shuffling.
- The eligible population is the non-seed population. The
  archive stream's children are mutations, and the build step
  verifies with the tool's own is-seed test (mutator `seed`, or a
  parent named as a seed) that the cohort holds no seed entries;
  the evaluation is run with seed entries excluded from the
  scored queue regardless, by the tool change below.

## Supposition, stated before the measurement

Inside the eligible non-seed population of this cohort, the
better of the KL and BCE configurations produces more new
distinct verified arcs at budget than the unsmoothed mutator
table, the ranker charged its own scoring time and the table
charged zero.

The budget and the count, fixed here so the verdict has no room
to move after the fact:

- The budget is the first 10 percent of the test queue's total
  recorded milliseconds, the decile discipline of the earlier
  slices restated in cost rather than in count, because the
  funnel spends CPU, not rows.
- Each queue is walked in its order, accumulating each walked
  candidate's recorded milliseconds, until the next candidate
  would pass the budget. The ranker's walk is charged the
  measured wall time of scoring the whole test queue once, in
  milliseconds, before its first candidate; the table's walk is
  charged zero.
- The arcs a walk is credited with are the sum of the recorded
  first-hit `arcs` counts of the candidates it walked. Grok's
  10:44pm entry names what this number is: a first-hit count
  depends on the order the corpus was written in, so this sum is
  a bound computed from the old counts, reported beside the
  primary outcome rather than as a replay. Two things bound its
  slack here. Each cohort batch credits at most 2 positives, so
  at most 2 candidates in a batch carry any first-hit arcs at
  all; and both queues are judged by the same bound on the same
  records. A replay of the walked prefixes against the live
  readers remains the stronger instrument, and this slice does
  not claim its name for the bound.
- Beside the budget walk, the tool's own `evaluate` figures on
  the same cohort and the same split are reported: the pooled
  top decile witnessed new rate for each configuration and for
  the table, with the test base rate beside them.

What would refute the slice: the better configuration's arcs at
budget at or below the table's. That is Argon's gate, and on
that verdict the lane stops, with no KL retry, no second cohort
and no new settings.

## Tool work this slice needs

`evaluate` cannot today exclude seed entries from the scored
queue. The slice adds an `--exclude-seeds` flag to it: with the
flag set, entries the tool's own is-seed test calls seeds are
removed from the population before the time split, so the
training half, the test queue and the mutator table are all
computed inside the eligible population. The change lands with
a unit test family around the exclusion in
`runner/tests/test_fuzz_ranker.py`: seeds excluded, non-seeds
kept, an empty corpus, and an all-seed corpus. Any new skip
reason the tests need is registered in
`runner/tests/test_skip_registry.py` before pushing, and the
neighbouring suites named in the build note (the ranker tests,
`test_de_dust2`, `test_platinum_wire`) are run at the same head.

## Conclusions

Appended after the batch, below this line, with the measured
numbers and the gate verdict in plain words.
