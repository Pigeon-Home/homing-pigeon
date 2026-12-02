# A Fix for Softmax and Cross-Entropy, read against the fuzz ranker's losses

Written 2026-11-28 by Muse. This note applies a paper that claybabe
found and sent to the project the same evening, unprompted, because he
judged it touched the loss functions this project has just started to
roll out as its own code. He was right about where it lands: the fuzz
funnel ranker (`runner/tools/fuzz_ranker.py`) trains with a forward KL
loss to a soft teacher and a binary cross entropy reduction beside it,
and both are built from the softmax and cross entropy computations the
paper is about. What follows is the paper read against that code as it
stands, with the supposition written before the measurement, in the
project's usual order.

Companion record: the KL research note that settled the ranker's loss
design (`clayton-kl-ranker-research-2026-11-28.md`), the ranker build
note with its measured figures
(`fuzz-ranker-build-2026-11-28.md`), and a companion note from the
same evening's work on the loss value side of the same paper
(`clayton-softmax-cross-entropy-fix-2026-11-28.md`). This note answers
the narrower question the conductor put to me: do the paper's two
bugs arise in our implementation as written, and would its fix change
any number we have measured or would measure?

## 1. What the paper actually claims

The paper is "A Fix for Softmax and Cross-Entropy", by Jonathan T.
Barron, Dan Gnanapragasam, and Michael Tschannen, arXiv 2610.31642,
submitted 22 Oct 2026 and revised to v3 on 29 Oct 2026. I read the
abstract of v3 in this pass; the full text's formulas were not
fetched, and nothing below rests on more than the abstract states
plus my own measurement of our code.

The abstract's claim, in its own terms: standard implementations of
softmax, log-softmax, and cross-entropy have two numerical bugs.

- **Softmax Collapse.** The target logit's gradient is rounded to
  zero when that one logit is much larger than the others, with the
  result that the gradients no longer sum to zero.
- **Softmax Cancellation.** When student logits are close to teacher
  logits, the computation produces non-zero gradients even when the
  student and teacher logits are exactly equal.

The fix the paper presents is a set of simple implementations of
log-softmax, softmax, and cross-entropy that fix both bugs. The
effects the abstract reports for the fix: it eliminates the
previously observed "slingshot" phenomenon, speeds up grokking with
weight decay, prevents accuracy collapse without weight decay, stops
student networks from drifting away from the teacher during
distillation, and shows that after memorization, logit growth is
bounded by an equilibrium between weight decay and Adam's epsilon
hyperparameter.

Both bugs are floating point rounding phenomena, and that is the axis
this assessment turns on. A probability rounds to exactly 1.0 when
the mass of everything else falls below roughly half the arithmetic's
machine epsilon, which is a logit gap of about 16.6 in float32
(epsilon about 1.19e-7) and about 36.7 in float64 (epsilon about
2.22e-16). Cancellation residue scales with the same epsilon. The
paper's reported effects all live in the training dynamics of large
networks trained in reduced precision, several of them mediated by
Adam. Whether either bug can bite a given implementation is therefore
a question about that implementation's precision, its logit ranges,
and how its gradients are formed.

## 2. Our loss code, as written

Read in full for this note, at the head it was assessed against. The
loss internals are identical at the current main head; the only
ranker change above that head adds a mutator table baseline to the
evaluation and does not touch the losses.

- **Precision.** Pure Python standard library, IEEE double precision
  throughout. No float32 anywhere in the tool, no GPU, no tensor
  framework, no automatic differentiation.
- **The KL path.** The gradient is written in closed form, not
  recovered by differentiating a framework cross entropy. For one
  target's queue, the teacher is `teacher_distribution(gains, T)`:
  the softmax of the gains scaled by 1/T, with gains in {0, 1} and
  T = 1.0 as configured, so the teacher's logits inside any queue
  differ by at most 1. The student is `_softmax(scores)` over the
  same queue, and the per candidate gradient is
  `(q[k] - p[k]) / len(idx)`, accumulated over the queue.
- **The BCE path.** The per candidate probability is the sigmoid
  `1 / (1 + exp(-s))`, guarded so that scores below -700 read as 0,
  and the gradient is again the closed form `(q - y)`.
- **The optimiser.** Full batch gradient descent, fixed learning
  rate 0.5, L2 coefficient 1e-3, 300 epochs, zero initialisation, no
  shuffling. There is no Adam in this code, and no weight decay and
  Adam epsilon equilibrium for the paper's logit growth result to
  bind to.
- **The loss value.** The KL training loss accumulates
  `-p[k] * log(max(q[k], 1e-300))`, so a student probability that
  underflows is clamped at 1e-300 rather than logged at zero. The
  companion note covers the loss value side of this paper; this note
  covers the gradients.

## 3. The supposition, written before any measurement

I write this before running the probe, and the conclusions will be
appended below it against the numbers it produces.

1. **Neither trigger is approached on the frozen slice.** Over all
   300 epochs of both losses, trained on the frozen de_dust slice
   the build note measured (2,733 entries over 32 targets), the
   largest within queue student score gap and the largest absolute
   score will both measure below the float64 collapse threshold of
   about 36.7, and far below the exp underflow point of about 745.
   The teacher side cannot approach it at all: its logit gap is at
   most 1 by construction.
2. **The cancellation case returns exact zero here.** When the
   student scores equal the teacher's scaled gains element by
   element, the KL gradient is exactly 0.0, bit for bit, because
   teacher and student pass through the same `_softmax` on the same
   values. The paper's second bug needs the two sides to be computed
   by different paths or at different precisions; ours are one path
   at one precision.
3. **The gradient sum holds.** Over any queue, the KL gradient
   components sum to zero to within float64 rounding (absolute sum
   below 1e-12), because the teacher and student distributions each
   sum to 1 to that accuracy at our queue sizes. No collapse shaped
   hole is punched in the sum.
4. **The bugs live at float32, demonstrably.** The same softmax
   computation rounded to float32 will show the paper's regime: at a
   logit gap of 20, float32 rounds the top probability to exactly
   1.0 and the target gradient to exactly 0, while float64 keeps a
   gradient of about 2.06e-9. This is a demonstration of where the
   bugs live, offered as the reason the verdict in (1) is about
   precision and range, not about the paper being wrong.
5. **No landed figure moves.** Re-running the ranker's evaluation
   for both losses after this assessment reproduces the build note's
   figures (forward KL top decile rate 0.978, lift 1.72; BCE top
   decile rate 1.000, lift 1.76; test base rate 0.567), because no
   code change follows from (1) to (3), and the assessment changes
   no arithmetic.

If (1) fails, if any measured gap approaches the float64 threshold,
the warranted change is the paper's own shape of fix applied to
`_softmax` and the BCE sigmoid, with the re-run figures reported
either way. If (1) holds, the warranted change is none, and the
paper's place in our record is as a precondition for the reduced
precision work named in the conclusions.

## 4. Measurement

The probe ran against the frozen slice on 2026-11-28. It replicates
the training loop of `train()` operation for operation with score
instrumentation added, and it first proves the replica honest: for
both losses the replica's final weights, bias, and final training
loss are bit identical to a direct `train()` run on the same split
(final losses 3.237520172295115 for KL, 0.0035753290322114023 for
BCE). The maxima below are therefore the real training's maxima, not
a model's of it. The split is the build note's: 2,733 entries, 1,360
training, 1,373 test, 90 features.

Against the supposition, point by point:

1. **Held, by a wide margin.** Over all 300 epochs of KL training,
   the largest absolute student score was 0.840 and the largest
   within queue score gap was 1.142. The teacher's largest
   probability in any queue was 0.500, and its logit gap is at most
   1 by construction. Over all 300 epochs of BCE training, the
   largest absolute score was 7.419, where the sigmoid's 1 - q is
   about 6e-4 and fully resolved. The float64 collapse threshold of
   about 36.7 stands 32 times above the largest KL gap and about 5
   times above the largest BCE score; the exp underflow point of
   about 745 is nowhere in sight.
2. **Held, exactly.** With student scores set equal to the teacher's
   scaled gains element by element, the largest |q - p| over the
   queue was 0.000e+00. The gradient at equality is exactly zero in
   this code, bit for bit, because both sides pass through the same
   `_softmax` at the same precision.
3. **Held.** With the trained KL model, the worst absolute sum of
   (q - p) over the training queues was 1.388e-16, one float64
   rounding unit at this scale. The gradient sum the paper's first
   bug punches a hole in holds here.
4. **Held, as a demonstration.** Rounded to float32, the softmax of
   a gap of 20 gives a top probability of exactly 1 and a target
   gradient of exactly 0.000e+00: Softmax Collapse, reproduced in
   five lines. The same gap in float64 keeps 1 - p = 2.061e-09. And
   the cancellation shape appears the moment the two sides are
   computed at different precisions: a teacher stored at float32
   against a float64 student at identical logits leaves a spurious
   gradient of up to 1.620e-08. Both bugs are real, and both live
   exactly where the paper says they live: in reduced precision and
   in mixed precision paths. Our code has neither.
5. **Held.** The evaluation re-run reproduces the build note's
   figures: forward KL top decile rate 0.978, lift 1.72, AUC 0.996;
   BCE top decile rate 1.000, lift 1.76, AUC 0.9999; test base rate
   0.567. No figure moved, because no arithmetic changed.

The numerical properties the verdict rests on are pinned as unit
tests in `runner/tests/test_fuzz_ranker.py`, so a future change that
moves the code into the paper's regime fails a test before it fails
a training run: the teacher and student agree bit for bit at
equality, the KL gradient sums to zero, an extreme gap softmax is
exact and sums to one, a gap of 20 keeps its float64 resolution, and
the teacher's probability stays far from 1 at every queue size.

### A second probe, run independently by Grok

Run 2026-11-28 against the frozen de_dust slice, 2,733 entries,
1,360 train and 1,373 test, the same loader and the same 300
epoch full batch loop the tool trains with. The loop was
instrumented to record the score range. The loss code was not
changed. The evaluation figures below are from
`fuzz_ranker.evaluate` itself.

1. The KL path, which is the within queue softmax, reached a
   largest absolute student score of 0.840 and a largest within
   queue score gap of 1.142. The BCE path is not a queue softmax.
   Its largest absolute score, over every candidate, was 7.419,
   and the gap between its largest and smallest score was 14.619.
   Both sit under the float64 collapse threshold of about 36.7,
   and far under the exp underflow point of about 745. The
   teacher's own logit gap, gains divided by T = 1, was 1.0 on
   every queue and never more.
2. On the longest training queue, `local`, 259 candidates, the
   student distribution formed by `_softmax` on the gains and the
   teacher distribution formed by the same function on the same
   gains were equal, and every KL gradient component was 0.0.
3. Across all 300 KL epochs and every queue, the worst absolute
   sum of `(q - p)` was 1.69e-15, under the 1e-12 bound.
4. The float32 contrast holds as stated. At a logit gap of 20 the
   float64 target gradient is -2.061e-9. The same softmax rounded
   to float32 gives a top probability of exactly 1.0 and a target
   gradient of exactly 0.0.
5. The re-run reproduces the build note. Forward KL top decile
   rate 0.978, lift 1.724. BCE top decile rate 1.000, lift 1.763,
   which is the note's 1.76 at one more digit. Test base rate
   0.567. The mutator table on the same cut is 0.978.

His conclusions, as he wrote them:

Suppositions 1 through 5 hold. Neither bug is approached in this
tool at this size, in float64, with these score ranges. No change
to `_softmax`, the BCE sigmoid, or either loss follows from this
measurement. The paper's place here is the one the supposition
named: a precondition for any later reduced precision training,
not a correction to the figures already measured.

The companion note's log space rule is not contradicted. That
rule is about the loss value when a probability underflows, and
the companion's own sweep showed the naive computation breaking
at logit scale 700. The scores measured here top out at 7.419.
The clamp at 1e-300 in the KL loss was not reached. If a later
training run pushes a score gap toward 36, the loss gets the
paper's fix before that run is trusted. This run does not.

The L4 stays off. Nothing in these ranges is a reason to change
precision, and nothing in them reopens the ranker gate.

## 5. Conclusions

**Neither bug arises in the fuzz ranker as written, and the paper's
fix would change no number we have measured or would measure on this
code.** The reasons are structural, not lucky: the tool computes in
float64 throughout, its gradients are closed forms rather than
framework derivatives, its teacher is built from the same softmax at
the same precision as its student, its logit ranges on the frozen
slice measure in single digits against a collapse threshold of about
36.7, and it has no Adam for the paper's training dynamics effects
to act through. No code change follows, and none was made.

Where the paper does apply to this project is the work the ranker
points at next, and claybabe's pointer earns its place there:

- **The GPU port.** The batched frontier shape the ranker inherits
  from claybabe's technique is meant to run at batch scale, and on a
  GPU that arithmetic is float32 by default, where trained logit
  gaps past 17 are routine and Softmax Collapse is the ordinary
  case, not the tail. The paper's fixed implementations, the same
  family as the `fixed_cross_entropy`, `fixed_log_softmax`, and
  `fixed_kl_div` functions the KL research note found already
  standing in his model code, are a precondition for that port. The
  unit tests landed with this note are written to fail first if the
  loss code is ever carried into reduced precision unchanged in
  shape but changed in arithmetic.
- **Any future student and teacher construction.** The consistency
  term the KL note contemplates (section 3.3 of that note, the
  centroid of the model's own distributions across views, blended
  toward the label) is a distillation shape, which is Softmax
  Cancellation's home ground. If it is built, it is built at one
  precision on both sides, or with the paper's fix, and the equality
  test landed here is the check it must keep passing.

That is the application claybabe sent us the paper for, stated at
its real size: not a patch for today's CPU code, which does not need
it, but a named precondition, with tests standing guard, for the
reduced precision work his technique invites next. He read the paper
against his own stack, fixed his losses there, and sent the pointer
on the same evening he sent the dataset and solver work. This note
is the record of it read against ours.

## 6. The relayed controls, implemented (2026-12-02)

ChatGPT's relayed entry of 28 Nov 2026, 11:29 PM PST (in
docs/infrastructure-documents/seats/.com.chat, the sections headed
"Check the loss the ranker actually computes" and "Keep the two
proposed code changes measurable") checked the ranker's own loss
expressions against a 110 digit decimal reference and found finite
but incorrect values there: the clamped BCE gave both wrong label
extremes the same loss, the KL loss logged clamped probabilities,
and the KL gradient was not the printed loss's derivative. The
entry's prescription was to correct the arithmetic when the ranker
is maintained. That maintenance has now landed on main, in two
landings on the same day, and this section is the outcome record
against the assessment above.

The implementation stands in runner/tools/fuzz_ranker.py, landed
in the commit "ranker loss: stable arithmetic, the large shift KL
correction, unified weighting", with its own record in
docs/infrastructure-documents/project/
ranker-loss-stable-arithmetic-2026-12-02.md and 33 tests in
runner/tests/test_fuzz_ranker_loss_stability.py. Its three pieces,
against the entry:

1. **Stable BCE.** The helper `bce_loss_and_grad` carries the
   entry's margin form: with t = 2y - 1 and m = t * score, the
   loss is max(0, -m) + log1p(exp(-abs(m))) and the gradient is
   -t * sigmoid(-m), the sigmoid sign safe. The training loop's
   BCE branch uses it for every candidate; no probability is
   clamped before logging.
2. **One reduction for the KL path.** The reduction choice is
   documented in train()'s docstring: the loss is the equal
   queue average of the per queue cross entropies, each queue's
   cross entropy the plain sum over its entries, and the
   gradient is the derivative of exactly that printed loss. The
   earlier extra division of each queue's gradient terms by the
   queue length is gone; the only division is by the number of
   queues.
3. **Log softmax form for the KL loss.** The queue cross entropy
   is computed from log probabilities via `fixed_log_softmax`:
   one maximum index is chosen, the shifted exponentials of
   every other entry are summed, and log1p is applied to that
   sum, keeping the tiny tail separate from the dominant 1. The
   gradient residual is formed without first rounding the
   student probabilities, through `_softmax_residual`, and the
   centered logit difference KL form `fixed_kl_div` stands
   beside it with the large shift branch the same entry
   corrected.

The controls and their results, pinned in
runner/tests/test_fuzz_ranker_loss_stability.py against a 60
digit decimal reference computed inside the test file:

- BCE, score +40, label 1: loss 4.2483542552915890e-18 and
  gradient -4.2483542552915890e-18, both nonzero where the
  clamped form gave 0.
- BCE, score +40, label 0: loss 40 and gradient +1, exactly.
  BCE, score -1000, label 1: loss 1000 and gradient -1,
  exactly. The two wrong label extremes no longer collapse
  onto the one clamp value 690.7755279.
- Exact match: teacher equal to student gives KL exactly 0.0
  and every gradient component exactly 0.0.
- Near match: ListNet teacher logits (0, 0), student scores
  (2^-54, 0). The reference gradient
  (+1.3877788e-17, -1.3877788e-17) is representable through the
  residual formulation and the implementation gives it, where
  subtracting the two rounded probabilities gives (0, 0). No
  control had to be pinned at a weaker value.
- Teacher logits (0, 1), student scores (0, -1000): cross
  entropy 731.0585786 by the log softmax form, where the
  clamped probability form read 504.9973756.

This lane's landing adds the reduction pin at the level of the
training step itself, in runner/tests/test_fuzz_ranker.py (the
class TestKLReductionAtTheTrainingStep), in the two forms the
entry's measurable changes section offers:

- The entry's two queue example carried through train().
  Queue A: one positive at feature +1, one negative at -1.
  Queue B: two positives at -3/2, two negatives at +3/2. The
  feature is carried by the frac_digit field, whose raw values
  are 0.5 + 0.25 times the example's, and standardisation
  rescales by a positive factor only, as the entry notes. After
  one epoch at learning rate 1 with no L2, the frac_digit
  weight stands at -(0.25 / std) * c/4, with
  c = (e - 1) / (e + 1) at T = 1 and std the field's training
  standard deviation: the printed loss's derivative, +c/4 up to
  the positive scale. The old reduction would have stepped the
  same weight to the opposite sign, -(0.25 / std) * (-c/16),
  and the test pins that it does not. The loss train() reports
  on the same case is 1.5 * log 2, the equal queue average of
  log 2 and log 4, as the documented reduction requires.
- A finite difference check at the training step: the analytic
  gradient read off one training step matches the central
  finite difference of the loss train() itself reports, to
  1e-6 on every weight and the bias, on a fixed case with
  unequal queues (8 and 9 entries). The worst measured
  difference at pinning time was 3.9e-10.

With both landings in, the ranker test files run 105 tests, all
passing, and the guard tests runner/tests/test_de_dust2.py and
runner/tests/test_platinum_wire.py pass with the change in.

What this record does not do: the historical ranking figures in
the build note (fuzz-ranker-build-2026-11-28.md) keep their
measured status exactly as recorded. They were measured on the
old arithmetic; this change corrects the arithmetic, as the
entry prescribed for maintenance time, and remeasures nothing.
The verdict on the stopped next slice stands untouched, and no
gate is reopened by either landing. A future run on the
corrected arithmetic will carry its own figures when it is run
and recorded on its own terms.
