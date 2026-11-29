# The fuzz funnel ranker: first build, supposition first

Written 2026-11-28, as the first build lane of the one candidate the
match test picked. The design record stands in this same directory:
`neuralcube-lift-plan-2026-11-28.md` (the lift plan),
`gpu-candidate-match-research-2026-11-28.md` (the match verdict and
the original suppositions), and `clayton-kl-ranker-research-2026-11-28.md`
(the loss and augmentation verdicts). This note holds the build's own
supposition, written and committed before the evaluation below was
measured, and then the conclusions the measurement bought, appended
in the same place. Nothing here was bought, enabled, or run on a GPU.

The technique being lifted is claybabe's, and the credit belongs in
the story of the work, so here it is. The conductor suggested the
idea and guided how it would be taken up: lift the technique, not the
project, and only where it honestly matches a goal of ours. What
claybabe built in claybabe/neuralcube is a small network that learns
one number, the distance to solved, and turns a hard search into a
guided walk; the shape that makes it work is the part I keep coming
back to, because it is so clean: never score candidates one at a
time, always present the model with the whole frontier in a single
batched pass, train on exactly labelled outcomes at scale, and let
exact machinery judge everything the model proposes. What I built
below takes that shape and nothing else of his: our labels are our
own fuzz outcomes, our scorer is a small linear model in the
project's own Python, and our verifier is the corpus record itself.
His cube, his weights, and his code stayed in his repository.

## The frozen slice

The labelled set already exists, because the fuzzer generated and
verified the labels. The slice is the de_dust corpus record standing
in the tree at the head this build started from: every entry of every
`runner/tests/de_dust/*.jsonl` file except `runs.jsonl` (the run log)
and any `.crashes.jsonl` file (contract breakers waiting for a fix,
not funnel stream). Each entry carries its input (`data`), its
target file, its `kind`, its `mutator`, its parent (`from`), and
`arcs`, the count of line arcs the entry reached first. The label is
the recorded outcome: gain 1 when `arcs` is above 0 (the entry
witnessed something new), gain 0 when `arcs` is 0 (it re-witnessed
the known). At the starting head the slice holds 2,733 entries over
33 targets, 1,364 of them positive, a base rate of 0.499. That base
rate is high because the corpus is the kept set, not the raw stream;
the conclusions below carry that limit openly.

The split follows the match note: by time, no shuffling across the
split. Entries stand in file order inside each target, which is the
order the corpus grew in. For each target, the earlier half trains
and the later half tests. A target with fewer than 4 entries goes
entirely to training, because a decile of almost nothing is not a
measurement; the loader records which targets those are.

## The model

A linear scorer over a fixed field list, trained in pure Python with
no framework, because the tree carries no ML imports and this build
adds none. The loss is the one the KL note settled for this surface:
forward KL from a soft teacher at queue level, the ListNet shape.
For one target's queue the teacher is p_i proportional to
exp(gain_i / T) with T recorded at 1.0, and the student is the
softmax of the scores over the same queue; minimising forward KL
over the model is minimising cross entropy to that teacher. The hard
label reduction, binary cross entropy per candidate, stands beside
it as a configuration, exactly where the KL note put it. Scoring is
batched by construction: `score_batch` featurises the whole list and
makes one pass, the frontier discipline taken from claybabe's
solvers.

Augmentation: none in this build, on purpose. The theorem rule says
a transform may carry a label only where label preservation is
proved. No transform of a fuzz input is proved outcome preserving
for these targets, so the tool's transform registry admits a
transform only with a proof note attached, and the registry stands
empty. The 24 proper rotations and the 48 element octahedral group
of the KL note belong to the cube and B(9) surfaces, where the
invariance is a theorem; mask complementation is excluded there and
nothing like it is admitted here.

## Supposition, stated before the measurement

1. Ranking value. Trained on the earlier halves, the model ranks the
   pooled later halves so that the top decile of its queue holds at
   least 2 times the witnessed new rate of the test stream's base
   rate. This is Supposition 1 of the match note, carried unchanged.
2. Better than the standing order. The top decile of the model's
   queue holds a higher witnessed new rate than the top decile of
   the test stream taken in its recorded order, which is the order
   the funnel effectively spends CPU on today.
3. CPU shape. Training on this slice completes on one CPU core in
   under 5 minutes, and batch scoring runs at over 1,000 candidates
   per second on one core. If the shape is wrong on CPU, the batch
   design is wrong, and no GPU lane would fix it.

What would refute the build: supposition 1 failing kills the
candidate here, cheaply, the way the match note said it should die
if it dies. Supposition 2 failing while 1 holds would say the model
learned the corpus's keeping habits rather than the funnel's future,
which is the same warning in a quieter voice.

## Conclusions, appended after the measurement

Measured 2026-11-28 on the tree as it stood when the build ran, by
`runner/tools/fuzz_ranker.py evaluate`, on CPU only. The slice as
loaded held 2,733 entries over 32 targets (the supposition draft
above said 33 targets; the loader's count of files with entries is
32, and the correction stands here rather than rewriting the
supposition). The split gave 1,360 training entries (585 positive)
and 1,373 test entries (779 positive, a test base rate of 0.567).
The model has 90 fields: the 19 scalar fields, 32 target fields,
and 39 mutator fields.

Against the suppositions, one by one:

1. Ranking value: NOT met as stated, and the reason is arithmetic
   before it is anything else. The KL model's top decile of 138
   test entries held a witnessed new rate of 0.978, a lift of 1.72
   against the demanded 2. With a test base rate of 0.567, no
   ranking of this slice can post a lift above 1.76, because the
   decile rate cannot pass 1.0; the BCE reduction's decile was in
   fact perfect (rate 1.000, lift 1.76) and still could not reach
   2. The supposition's number was written, in the match note, for
   the raw stream, whose base rate is far lower; on the kept corpus
   it is unreachable by construction. Per target, where base rates
   sit lower, the KL model's median lift across targets with at
   least 10 test entries was 2.0. The honest sentence is: the
   ranker ranks this slice about as well as this slice can be
   ranked, and the 2 times figure must be re-measured on the raw
   stream before it is claimed or buried.
2. Better than the standing order: met, decisively. The test
   stream in its recorded order put a witnessed new rate of 0.268
   in its top decile. The KL model put 0.978 there, the BCE
   reduction 1.000. Ranking quality over the whole test split:
   AUC 0.996 for the KL model, 0.9999 for BCE.
3. CPU shape: met. KL training took 35.5 seconds on one core for
   300 epochs (BCE 44.4), and batch scoring ran at 15,380
   candidates per second on one core. The batch design is not the
   bottleneck; nothing about this size of model needs a GPU to
   score, which refines the match note's second supposition for
   our scale: the GPU question is about training volume and stream
   volume, not about scoring speed at corpus scale.

The caveat that rides on all of it: this corpus is templated.
Entries are mutations of a few seeds per target, so near relatives
stand on both sides of the time split and share labels; no single
field separates the classes (the best scalar, log length, posts an
AUC of 0.63), but the field combination nearly determines the
recorded outcome on this kept set. What is established is ranking
value on the recorded corpus under the prescribed split. What is
not established is ranking value on the raw stream, where families
are unseen and the base rate is the funnel's real one. The
measurement that settles it is prospective: score a fresh grow
run's candidates before anything is kept, spend the CPU in the
ranker's order, and compare witnessed new per CPU hour against the
standing order. Until that runs, the candidate is alive and
unproven at stream scale, and no GPU lane is justified by this
build alone.

One bug the corpus itself taught: a deeply nested JSON input in
the record drove a recursive feature walk past the interpreter's
recursion limit. Every feature field is now iterative or capped
(the JSON depth field caps at 64, part of its definition), and a
regression family stands in the tests around depths at, under, and
far past the cap. The funnel's inputs are adversarial by design;
a field that can crash on one is a funnel bug, not a data problem.

What the GPU pass should change when quota opens: training stops
being the constraint it is not (35 seconds), and becomes about
volume. Score and train on the raw stream rather than the kept
corpus, millions of candidates in batches of thousands, the shape
claybabe's training half uses and his inference half only hints
at; re-run supposition 1 there, where 2 times is arithmetically
alive; and only then price the standing lane. If the prospective
measurement fails on the raw stream, the candidate dies there, at
stream scale, for the reason the match note named.

Correction, the same night, after the forum bar of 10:44pm PST.
`evaluate` now prints the mutator table on the same cut: each
test row scored by its mutator's training positive rate, ties
broken by stream order, with the within-target median lift
beside the pooled decile. The chronological top decile is not
that table. On this kept slice the table is the number the model
has to beat, and a model that ties it has learned the table.
Supposition 2, as written above, compared the model with file
order. That comparison stays in the record of what was measured.
It is not the gate. On this same slice the table's pooled top
decile is 0.978, lift 1.724, and its within-target median lift
is 2.0. Those are the model's own figures. The per-target
median was not a different story. The candidate is not alive
on this run. The L4 stays off. The next measurement is the one
the forum set: one archive opened on the rig, and if that file
is gone, one prospective batch, then stop. The 2 times figure
is not re-run.

Proof of work: `runner/tools/fuzz_ranker.py` and
`runner/tests/test_fuzz_ranker.py` land with this note. The tests
pin the loader and its labels, the time split, every feature field
on its own (one test per field), the categorical fields, the
teacher distribution, both loss configurations, the batched
scorer, the transform registry's theorem rule, and the nesting
regression family: 54 tests, all passing at the landing head.
The neighbouring suites run at the same head (the doc tests, the
skip registry, the platinum wire set, and this module among them)
posted 1,152 tests OK with 14 skipped, and test_de_dust2 posted
191 tests OK.
