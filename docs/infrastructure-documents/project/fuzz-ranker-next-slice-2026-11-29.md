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

## Conclusions, appended after the batch

Measured 2026-11-29 on this VM, the corpus built from copies
pulled out of the rig's archive directory, each of the 12 files
verified against its run log receipt before use (bytes and
SHA-384 matched, 12 of 12). The batch driver called the tool's
own functions throughout: the loader, the seed exclusion, the
time split, the featurizer, both training losses at the tool's
standing defaults (300 epochs), the batched scorer, the top
decile and the mutator table. Its only additions are the
recorded milliseconds, the budget and the walk the gate is
stated in. A CLI `evaluate` cross-check of the BCE configuration
was started and stood down once the driver's figures were in,
because it recomputes the identical training through the
identical functions; nothing in the verdict rests on it. The
first attempt at the batch was killed by a service restart
before any training completed; the batch was relaunched with a
checkpoint per configuration, and the figures below are from
the completed run.

The cohort as built: 74,219 tried children pooled in receipt
time order, 12 positives among them, 24 first-hit arcs in
total, and 0 seed entries by the tool's own is-seed test, so
the exclusion removed 0 and the eligible population is the
whole stream. The time split gave a training half of 37,109
entries (3 positives) and a test queue of 37,110 entries
(9 positives, 18 arcs, a base rate of 0.000243). The test
queue's total recorded cost is 1,870,658.7 milliseconds, so
the budget, the first 10 percent of it, is 187,065.9
milliseconds.

At the budget, walking each order until the next candidate
would pass it:

- The unsmoothed mutator table, charged zero, walked 3,757
  candidates and spent 186,927.9 milliseconds, reaching
  1 positive: 2 new distinct verified arcs, by the first-hit
  bound the supposition section names.
- The BCE configuration, charged its measured scoring time of
  2,985.4 milliseconds for the whole test queue before its
  first candidate, walked 3,367 candidates and spent
  186,980.7 milliseconds, reaching 1 positive: 2 arcs. Its
  first positive stands 1,476th in its order; its second
  stands 8,569th, outside the walk. Final training loss
  0.00724, after 613.3 seconds of training on this shared VM.
- The KL configuration, charged 2,369.8 milliseconds of
  scoring time, walked 3,289 candidates and spent 187,038.1
  milliseconds, reaching 1 positive: 2 arcs. Its first
  positive stands 1,635th in its order; its second stands
  3,971st, just outside its walk. Final training loss
  10.5216, after 600.7 seconds of training.

Beside the walks, the decile figures on the same split: the
top decile of 3,711 test entries holds exactly 1 of the 9
positives under every order measured, the table's, both
models', and the stream's own recorded order, a witnessed new
rate of 0.000269 against the base rate of 0.000243 in each
case. The table's within-target lift is 1.111.

**The verdict, in plain words: the supposition is not met,
and the lane stops.** The better of the KL and BCE
configurations produced 2 new distinct verified arcs at
budget; the mutator table produced 2. Two is not more than
two, and Argon's gate is a single inequality. Both models did
rank a positive high in a queue of 37,110, and neither found
a second positive inside the first tenth of the spend, which
is the thing the gate pays for. No configuration is re-run
with changed settings, there is no second cohort, and the
L4 and GPU lane stays off. With 9 positives in the test
stream the measurement is coarse; it is the measurement the
cuts ordered, one cohort and then stop, and a tie is a stop.

One correction to the archive section above, found after it
was pushed: this VM's workspace does hold an archive
directory after all. `~/workspace/bluemonday-archive` holds
8,833 gzip files from the early campaign, 2026-10-27 to
2026-11-02, covering 7,835 of the 44,233 receipts, including
many the Germany directory lacks; the Germany directory at
`C:\hp-rig\archive` holds the later bulk, with 405 of the
1,076 gaining receipts verified present there. Two
spot-checked receipts, `v2-20261027T002702Z-61.jsonl.gz` and
`crypto-20261107T234917Z-104992.jsonl.gz`, were found in
neither directory and not in `C:\hp-rig\presync-20261107`
either; a drive-wide search of the Germany rig did not
complete inside its timeout, so their absence is stated for
the places searched, not for the whole drive. The cohort is
unaffected: it was built only from batches verified present
in the Germany directory, as registered.

Proof of work: the `--exclude-seeds` change and its test
family stand on main in `runner/tools/fuzz_ranker.py` and
`runner/tests/test_fuzz_ranker.py` (7 new tests in
`TestExcludeSeeds`: the filter's seed mutator and seed parent
cases, non-seeds kept in stream order, the empty population,
the evaluate wiring before the split, the empty corpus and
the all-seed corpus). At that head the ranker suite posted
69 tests OK, `test_de_dust2` posted OK, `test_platinum_wire`
posted OK (15 tests, 14 skipped) and `test_skip_registry`
posted OK; no new skip reasons were needed. The batch
numbers stand in this note and nowhere else; the cohort
corpus itself is scratch, built from the rig's archive
copies, and was not landed.
