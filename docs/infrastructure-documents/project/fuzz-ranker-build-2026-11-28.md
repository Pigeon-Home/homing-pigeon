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

## Conclusions

To be appended after the measurement, in this same place.
