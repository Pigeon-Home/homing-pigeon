# What claybabe means: loss functions, KL divergence, and the 24x, researched for our project

Written 2026-11-28, at the conductor's direction (~18:01 PST: "Research his
meaning for our project", then "Research more"). Research only: nothing
bought, nothing run. I landed this note in the repository alongside the
lift record so the design verdicts stand where the ranker work will find
them.

The message under research (claybabe, in a text to the conductor,
2026-11-28, read ~6:00 PM): "but yeah, data augmentation really is a
must for machine learning. gotta come up with a few different loss
functions. KL Divergence would work well with anything dealing with
probability distributions... but the fact that I can take a data point
and expand it 24x and use that in augmentation works exceptionally
well because it's literally a symmetry of a cube. it's guaranteed to
be 100% equivalent."

Short version of everything below: he is describing his own current
practice, precisely. His training code (read this pass in the
conductor's fork, ctf-gooo-003/neuralcube) already runs more than one
loss, a cross-entropy supervision term plus a KL-divergence
consistency term across augmented views, and his augmentation is
exact because the label is invariant under a group action, which is a
theorem in his pipeline, not a hope. The transfer to our surfaces is
governed by the same two tests throughout: is the thing predicted a
distribution (then KL is in play), and is the label provably unchanged
by the transform (then augmentation is free)?

Companion notes, not redone here: `neuralcube-lift-plan-2026-11-28.md`
(the lift plan), `gpu-candidate-match-research-2026-11-28.md` (the
match verdict: one candidate, the fuzz funnel ranker), and
`clayton-symmetries-research-2026-11-28.md` (the symmetries lane:
orbit expansion, the theorem rule), all in this directory; and the
five proof program candidates note, cited below as "P vs NP note
2.1–2.5", which stands in the research workspace.

---

## 1. What claybabe's training actually does today: losses, targets, augmentation wiring

Read this pass via the GitHub connector from the fork
ctf-gooo-003/neuralcube: `model.py` in full (654 lines) and
`dataset.py` (targeted extraction). The fork stands ahead 1 / behind
4 of upstream claybabe/neuralcube; which side of that divergence
introduced the KL machinery cannot be told from what was read, and is
not claimed either way. File and function names are the evidence.

### 1.1 The target: a distribution over 21 distance classes

`RubikDistancePredictor` (model.py) outputs 21 logits, exact
distances 0–20 (`num_classes=21`). The dataset stores two target
arrays per example (dataset.py, `DatasetBuilder.build_dataset`):
`raw_targets.dat` (int32, the raw distance class) and `targets.dat`
(float32, a "penalized" distance). The Dataset's `__getitem__` renders
the training target from the penalized distance in one of three
forms, selected by `target_type`:

- `"gaussian"` (the Dataset's default): a soft probability
  distribution over the 21 class bins, exp(−0.5·((bin − d)/σ)²),
  normalized. The target *is* a distribution, centred on the true
  distance with honest spread.
- `"onehot"`: the one-hot vector at the true class.
- `"ordinal"`: the cumulative vector (d ≥ bin).

The shipped run configuration (model.py's entry block, lines
~578–638) uses `train_batch_size = 768`,
`RubikDataModule(target_type="onehot", batch_size=768)`, and builds
the model with `augment=True`. So the run that produced his tally
trained on one-hot targets, but the gaussian machinery stands in the
code, and it matters for us in section 2: it is exactly the target
shape a count predictor wants.

### 1.2 The losses: cross-entropy for supervision, KL for consistency

model.py defines its own numerically stabilized loss functions at
module level: `fixed_cross_entropy(z, t, weight=None)` (line 35),
`fixed_log_softmax` / `fixed_softmax`, and
`fixed_kl_div(z_s, log_p, log_q=None)` (line 49), a KL divergence
whose returned value is the true KL (detached) while its gradient
flows through a surrogate correction term, a straight-through-style
construction. `__init__` also stores a standard
`CrossEntropyLoss(weight=class_weights)` as `self.loss_fn` (line 148).

`training_step` converts whatever target form arrives (indices,
one-hot, or soft "density" vectors) to class indices by argmax for
the supervision term, then:

- **augment=False:** loss = `fixed_cross_entropy(logits, y_labels)`
  (line 309). Plain class-weighted cross-entropy.
- **augment=True (the shipped shape):** two terms.
  1. *Supervision:* `fixed_cross_entropy` over the logits of K
     rotated views of each state against the true labels expanded
     across the views (class-weighted).
  2. *Consistency:* `fixed_kl_div` between each view's predicted
     distribution (q) and a target distribution (p) built from the
     model itself: the log-space centroid of the K views'
     distributions, blended toward the true one-hot label by a
     factor gamma (scheduled 0.35 → 0.10). Both a raw-centroid and a
     blended variant are computed; the blended one is weighted by an
     `AdaptiveSigmoidalConsistencySchedule` (20-epoch delay, ramp to
     epoch 120) that holds the consistency term at a target ratio of
     5% of the supervision loss, with a hard cap.

So claybabe's "gotta come up with a few different loss functions" is
literal, and his KL sentence is not a suggestion from theory: his
pipeline already trains with KL divergence, on exactly the object
his sentence names, a probability distribution (the model's 21-way
distribution over distances), in exactly the role KL is for there:
keeping the distributions assigned to equivalent views of one state
from drifting apart. Validation adds `val_acc` and `val_ev_error`
(the expected-value error of the predicted distribution against the
true distance), which only makes sense because the output is a
distribution, not a point.

### 1.3 Augmentation wiring: three layers, two of them live during training

1. **Pre-expanded, offline.** `DatasetBuilder.build_dataset` step 4,
   "Global Orbit Expansion": `_apply_action_transformations` rewrites
   every solution path through the chosen transforms, default
   `transform_indices=list(range(48))`, plus `_apply_cyclic_shifts`
   and `_apply_reversed_antiactions`, deduplicated;
   `_compute_global_distance_table` then labels every state on every
   expanded path by its position along it. The 23,364,033-example
   training set is this expanded set, stored as memmaps.
2. **On the fly, in the data module.** `RubikDataModule.
   collate_fn_train` (dataset.py, line 726): when online rotations
   are enabled (the module's default), each example in the batch gets
   one random rotation of the 24 (`Cube.rotations`) applied to its
   input features as the batch is assembled. The target is untouched.
   It does not need to be.
3. **In the model, per training step.** `forward()` in training mode
   calls `_apply_rotations`, which computes the state's Gram features
   once and permutes them by a random subset of K = `k_rotations` = 8
   of the 24 rotations, yielding (B, K, C) logits that feed both
   losses of section 1.2. At inference, `forward` averages the
   predicted probabilities over all 24 rotations (a consensus), in
   chunks.

### 1.4 The 24 versus the 48, settled

His text says "expand it 24x." The code says both numbers, in
different layers:

- **24** = the proper rotation group (`Cube.rotations`, 24 sticker
  permutations). This is the group of the *in-batch* augmentation,
  the collate function and the in-model views, which is the half
  his sentence was about ("the symmetries ... that tie in really
  good with the different way to do in batch augmentations").
- **48** = the full octahedral group O_h, rotations plus reflections
  (`Cube.action_transforms`, 48 rows acting on the 18 moves by
  conjugation; cube.py's own test section rebuilds the table and
  asserts it). This is the group of the *offline* orbit expansion.

So his "24x" is exact for the layer he was describing and understates
the offline layer. Label preservation is exact under all 48 for his
target: a symmetry conjugates every move to a corresponding move, so
a solution path maps to a solution path of the same length, and the
distance label rides along unchanged. That is the guarantee behind
his "100% equivalent": a property of the group action, proved by
the construction, not measured after the fact.

---

## 2. Loss functions for our surfaces: who predicts a distribution, and where KL fits

The rule claybabe's sentence encodes: **KL divergence is the loss for
"the model's answer is a probability distribution and we have a
target distribution."** Where the answer is a single score or a
binary verdict, other losses fit, and calling them KL would be a
name, not a mechanism. One surface at a time.

### 2.1 The fuzz funnel ranker (the picked candidate)

**What it predicts.** Two honest forms, and the choice between them
is the design decision his remark forces:

- *Per-candidate outcome distribution:* for each candidate input, a
  distribution over outcome classes, at minimum {witnessed-new,
  re-witnessed}; finer classes wait on behaviour IDs, which the
  runner's scope does not yet have (Candidate A coverage research).
- *Queue-level distribution:* a distribution over the batch of
  candidates, where the queue's mass should sit.

**The KL setup, exactly (form B is the one that fits ranking).**

- Teacher distribution p: built from *measured* outcomes on the
  frozen slice. Over a batch of candidates, for example, p_i ∝
  exp(gain_i / T) with gain_i the recorded value of running
  candidate i (witnessed-new = 1, re-witnessed = 0, temperature T
  set once and recorded). In form A, the teacher per candidate is
  the empirical outcome distribution: a one-hot for a singly-run
  candidate, a true frequency distribution where duplicate or
  near-duplicate inputs were run repeatedly.
- Student distribution q: the model's softmax, over its outcome
  classes (form A) or over its scores across the batch (form B; this
  is the ListNet construction).
- Loss: KL(p ‖ q), **forward** KL. The expectation is taken under
  the teacher. Forward KL is mass-covering: the student is punished
  wherever the teacher has mass and the student has none. That is
  the funnel's expensive direction of error: the whole point is not
  to zero out the rare candidate that would have witnessed something
  new. **Reverse KL** KL(q ‖ p) is mode-seeking: the student may
  concentrate on its surest candidates and ignore teacher mass
  elsewhere, which buys tidy precision on familiar ground and
  starves exactly the tail the funnel exists to catch. Verdict:
  forward, for a stated reason, not by habit.
- **Relation to cross-entropy:** KL(p ‖ q) = H(p, q) − H(p), and
  H(p) does not depend on the model, so minimizing forward KL over
  the model *is* minimizing cross-entropy with the teacher as
  target. With one-hot teachers this collapses to ordinary
  classification cross-entropy, claybabe's supervision term. The KL
  framing earns content beyond CE only when the teacher is
  genuinely soft: empirical frequencies, a queue-level softmax, or
  a consistency target. Which is the honest boundary of his remark
  for us: if the ranker ships as a binary classifier on hard
  labels, its loss is binary cross-entropy and KL adds nothing; the
  distributional design (soft teachers, queue-level mass) is what
  makes his point real here.
- **His consistency trick transfers too.** claybabe's KL term needs
  no external teacher: its target is the centroid of the model's own
  distributions across augmented views, blended toward the label.
  The same construction is available to the ranker across any
  label-preserving transform of an input (section 3.3): predictions
  on equivalent copies of one input are pulled together by a KL
  term, at a small capped weight, exactly as his schedule caps his
  at 5%.

### 2.2 The B(9) predictor (P vs NP note 2.3, the closest structural copy)

**What it predicts.** The annealer's label: how many of the 511
targets remain uncovered after a fixed completion rule. A count,
0–511, with real neighbourhood structure (predicting 30 when the
truth is 31 is a small error; predicting 300 is not).

**The loss that fits.** claybabe's own dataset machinery is the
template: present the count the way his `"gaussian"` target_type
presents a distance, as a soft distribution over count bins centred
on the exact count, and train with cross-entropy against that soft
target, which by section 2.1's identity is forward KL up to a
constant. His KL point applies here in full, through the soft
target. The scalar alternative (Huber loss on the count) is simpler
and defensible; what it throws away is the distribution shape: the
model could no longer say "30 or 31, unsure which," and the
annealer's walk could no longer use that uncertainty. A plain
classification over 512 bins with one-hot targets is the worst of
the three: it treats 31 as exactly as wrong as 300.

### 2.3 The rest of the model-shaped surfaces, one line each

| Surface | Predicts | Loss that fits | KL? |
|---|---|---|---|
| Fuzz funnel ranker (picked candidate) | Outcome distribution per candidate / mass over the queue | Forward KL ≡ soft-target cross-entropy (ListNet form at queue level); BCE in the binary reduction | Yes, its home |
| B(9) annealer distance predictor (P vs NP 2.3) | Distribution over uncovered-count bins, Gaussian soft target on the exact count | Cross-entropy to the soft target (= forward KL up to a constant); Huber on the count as the scalar fallback | Yes, via soft targets |
| CounterexampleFinder formula ranker (P vs NP 2.1) | Binary: likely to defeat A(c, d) / not (distance-to-defeater classes as the richer form) | Binary cross-entropy; ordinal cross-entropy if distance classes are used | Only in the soft/ordinal form |
| Candidate B witness-cost proxy (P vs NP 2.2) | A scalar: predicted log of the cheapest witness program's cost, used as an ordering | Huber / MSE on log cost; listwise cross-entropy if only the order is kept | No, no distribution, unless put in queue-softmax form |
| Finite-map frontier ordering (P vs NP 2.5) | Binary PASS / FAIL per (c, d) cell | Binary cross-entropy | No, beyond the binary identity |
| Solver-effort triage (P vs NP 2.4) | A scalar: predicted log runtime / conflict count per encoding variant | MSE / Huber on log time | No |
| Candidate A counting | Nothing, the count is exact enumeration (2,952 of 2,952 at teaching scope); the runner's scope has no behaviour IDs, so no training labels exist | None today; a hypothetical per-formula witnessed-status classifier would take BCE | No |
| F_m / OBDD learned guide (hypothetical; symmetries note 3.3) | A scalar diagram size, or a frontier ordering | Regression (Huber) or ranking cross-entropy | No |
| Joining solver (`runner/tools/joining_solver.py`) | Nothing, an exact prefix-extension artifact under a compressor contract; residuals computed exhaustively | None today; a hypothetical guide predicting per-prefix extendibility (binary) would take BCE, predicted retained width (scalar) regression | No |
| Corpus controls (`runner/tools/de_dust_corpus.py`) | Nothing, calibration pairs for the readers, machinery that must come back accepted/refused in order | None, not a classifier | No |
| training-watch extension | Nothing, by its own header, "no model, nothing learned"; a log parser and directory listing | None | No |

**His plural, answered.** "A few different loss functions" is not
one project-wide choice; it is one choice per surface, made by the
shape of the answer: distributions get KL/cross-entropy to a soft
target (ranker, B(9) predictor), binary verdicts get binary
cross-entropy (defeater ranker, frontier), scalars get a regression
loss on the right scale (witness cost, solver effort). Two of our
candidate surfaces are distribution-shaped, and those two are
exactly the two strongest candidates: the ranker the match test
picked, and the B(9) predictor the P vs NP note calls the closest
structural copy of his net. That is the concrete content of his
guidance for us.

---

## 3. Augmentation transfer, deeper: CNF instances and B(9) state records

The theorem rule (symmetries note): augment only where label
preservation is a theorem, and state the proof obligation for each
transform. A second, quieter category also appears below:
transforms that change the label *in a known, exactly computable
way*. Those are also usable, because the new label is computed, not
guessed. What is excluded is everything in between: labels carried
over on plausibility.

### 3.1 The labels in play for a CNF instance

Not one label, but four, and transforms must be judged against each:

- **SAT:** satisfiable or not.
- **#SAT:** the exact number of satisfying assignments.
- **Defeat:** Candidate C's label, this formula defeats A(c, d),
  which runs through the pinned machine's enumeration and the byte
  cost B(Q) = 2·⌈log₂(Q+1)⌉ + 6 charged for the encoding.
- **Effort:** measured solver behaviour (conflicts, CPU time) and
  the finite map's exact run/step costs, records of a particular
  machine reading the formula in a particular order.

### 3.2 The transforms, one at a time

1. **Variable permutation** (rename variables by a bijection).
   SAT: preserved, exactly. #SAT: preserved, exactly.
   *Proof obligation:* the renaming induces a bijection on
   assignments (rename the coordinates), and a clause is satisfied
   under an assignment iff its image is satisfied under the image
   assignment. One line, both directions. Defeat: **not
   preserved.** A renaming can change the serialized formula's
   length under the pinned byte cost and the order in which the
   machine meets things, so the cost-charged label can move.
   Effort: **not preserved** (ordering and seed variance on an
   isomorphic instance). Augmentation verdict: theorem-grade for
   SAT/#SAT-labelled data; excluded for defeat- and effort-labelled
   data.
2. **Clause permutation** (reorder the clause list). The formula as
   a set of clauses is the same object: SAT and #SAT preserved
   trivially, same obligation discharged by identity. Defeat and
   effort: a checker that reads clauses in order can change its
   step counts, **not guaranteed**; excluded for those labels,
   theorem-grade for the semantic ones.
3. **Literal order within a clause.** Presentational: a clause is
   a set of literals. SAT/#SAT preserved; serialized length
   unchanged under any per-clause literal accounting. Safe, and
   nearly worthless: encodings canonicalize it away. Listed for
   completeness.
4. **Sign flips** (complement one variable everywhere it appears),
   with the corresponding assignment transform (flip that bit of
   every witness). SAT: preserved, exactly. #SAT: preserved,
   exactly. *Proof obligation:* the bit-flip is a bijection on
   assignments, and satisfaction is checked clause by clause
   against it, the same one line as (1). Defeat/effort: excluded,
   same encoding caveat as (1). Together (1) + (4) are the signed
   permutation group, 2^n · n! copies per formula, the CNF analogue
   of the NPN group the symmetries note records for Candidate A's
   Boolean functions, minus the fourth move:
5. **Output complement has no SAT-preserving CNF analogue.**
   Negating the formula exchanges the question: F is satisfiable
   iff ¬F is not a tautology. The label does not ride along; it
   *transforms by a known rule* into a different label (SAT of F ↔
   non-TAUT of ¬F). Usable only as an explicitly label-transformed
   pair for a task defined on both questions; excluded from
   SAT-labelled augmentation under the theorem rule.
6. **Duplicate-clause or tautological-clause insertion.**
   Semantically inert: SAT and #SAT preserved. But the formula's
   length changes, so defeat labels and Candidate B's Levin-cost
   labels move. Excluded for any cost-charged label; safe for pure
   SAT/#SAT.
7. **Excluded absolutely:** flipping a sign in one clause only,
   dropping a literal, any edit that changes the function. These
   are not symmetries; a carried-over label would be a false label.

**Net for the proof work:** a CNF training set labelled by SAT or
#SAT may be multiplied by up to 2^n · n! per formula with
theorem-grade labels (transforms 1 + 4; 2 and 3 add nothing the
encoding doesn't already collapse). A training set labelled by
defeat, effort, or exact step costs may not be multiplied at all by
these transforms. Its labels are records of a machine, and the
symmetries note's weakest-claim warning stands. This sharpens, and
does not overturn, that note's section 3.5.

### 3.3 The ranker's inputs, under the same rule

The ranker's labels are records of runs (symmetries note 3.1), so
augmentation there is the weakest transfer, with one addition this
pass: claybabe's consistency KL (section 1.2) gives augmented copies
a use that does not require trusting their labels. A transform of a
fuzz input whose outcome-equivalence is only *believed*, not
proved, still yields a legitimate consistency pair: the model is
asked to give the transformed input the same distribution it gave
the original, while the pair contributes nothing to the supervision
term. Proved transforms feed both terms; unproved ones feed only
the consistency term, or nothing. That two-tier use is the honest
way to spend his trick on a surface whose invariance is an
inference.

### 3.4 B(9) state records: what the record supports

The B(9) record's states are not tape records; they are subset
families. In `b9_anneal44.py`, a `State` is a family of 9-bit masks
(subsets of the 9-point set) plus the exact cover-count vector
`cnt[512]`; the label (the annealer's energy) is the number of the
511 nonempty targets with no representation as a union of ≤ 2
family members. Against that record:

1. **Point permutation** (permute the 9 bit positions in every
   mask, and the cnt indices with them). Label preserved, exactly.
   *Proof obligation:* π(A ∪ B) = π(A) ∪ π(B), so representations
   correspond bijectively and the uncovered count is unchanged.
   One line. Up to 9! copies per labelled family. This is the
   theorem-grade augmentation for the B(9) predictor, and it is
   what makes its training set buildable from a scarce labelled
   base (the recorded benchmark is 103 random restarts), the
   closest copy of claybabe's orbit expansion in our program, as
   both earlier notes said.
2. **The annealer's own moves** (add / remove / swap one member)
   are not symmetries: they exist to change the label. But the
   State class maintains cnt and the uncovered count *exactly and
   incrementally* under each move, so every neighbour the annealer
   visits carries an exactly recomputed label. Usable training
   data, by the second category of this section's preamble:
   labelling by exact recomputation, not by invariance. claybabe's
   pipeline uses the first category; the annealer's bookkeeping
   gives us the second for free, and a training run can drink from
   both.
3. **Mask complementation is NOT label-preserving: excluded.**
   Complementing every member turns unions into intersections by
   De Morgan, and the ≤2-union coverage structure does not survive
   it: a family of singletons covers every singleton target as a
   1-union, while the complemented family of 8-sets covers targets
   by an entirely different pattern. The uncovered count moves, by
   no fixed rule. Named explicitly because it is the tempting one:
   it *looks* like the CNF sign flip, and it is not.
4. **The budget SAT instances** (`b9_44.cnf`: 132,720 variables,
   377,220 clauses) inherit section 3.2 wholesale for their SAT
   label, and there is one instance per budget, so augmentation
   has nothing to multiply today. Stated so the door is correctly
   labelled closed, not locked.

---

## 4. What claybabe means, in one paragraph

Data augmentation is a must because his labelled data is expensive
and his labels are invariant under a group, so the group
manufactures labelled data, and the network, shown every equivalent
copy with the same answer, is forced to learn the invariant itself.
Loss functions come in the plural because each prediction shape has
its own: his distance answer is a distribution, so cross-entropy
supervises it and KL divergence polices its consistency across
equivalent views. And the 24x works "exceptionally well" because it
is not augmentation by perturbation: no noise, no near-duplicates
with hoped-for labels. It is augmentation by symmetry, where the
equivalence is guaranteed by the group action. Every clause of his
short message is a load-bearing part of one design, and the design
is the thing being lifted: *find the group, prove the invariance,
train on distributions where the answer is a distribution, and let
exact machinery judge everything the model proposes.* claybabe's
code, read closely, does all four. I take his guidance the way he
offered it, as a working rule for our own surfaces: "KL Divergence
would work well with anything dealing with probability
distributions."

## 5. What I checked, and what I did not

**Checked:** the fork's `model.py` in full and `dataset.py` by
targeted extraction, via the GitHub connector, 2026-11-28: loss
definitions, target rendering, run configuration, augmentation
wiring (sections 1.1–1.3). cube.py's tables and the 48-row
construction rest on the symmetries lane's read of upstream, cited,
not re-read this pass. The B(9) state record from `b9_anneal44.py`
and `b9-budget44-results.md` in the seven day plan workspace. The
joining solver's shape from its page in the mirror
(`docs/infrastructure-documents/proofs/v4-the-joining-solver.md`,
via the docs digest).

**Not checked:** upstream claybabe/neuralcube's current model.py.
The fork stands behind it by 4 commits, and whether upstream's
training code carries the same KL term was not verified; the
attribution of the KL machinery to either side of the fork's
divergence is therefore not claimed. No loss was computed and no
model was trained this pass: every statement about our surfaces is
a design verdict on the record, with its suppositions and kill
tests standing where the match note and the P vs NP note put them.
The fuzz corpus's per-input outcome records were not re-counted.

*Research only. Nothing bought, nothing enabled, nothing run.*
