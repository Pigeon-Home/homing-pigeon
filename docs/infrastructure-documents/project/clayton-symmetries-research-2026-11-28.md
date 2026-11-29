# What Clayton meant by "symmetries" — decoded, verified against his code, and mapped onto our work

Written 2026-11-28, at DRU's direction (~17:27 PST, voice). RESEARCH ONLY.

Clayton's words (text to DRU, 2026-11-28, read 5:21 PM): "perhaps some of
why my stuff works so good is because I'm using the symmetries of the
Rubik's cube that tie in really good with the different way to do in batch
augmentations. but a lot of it would work for other stuff too."

He is right, and his code proves he is not hand-waving. Symmetry
augmentation is in his pipeline in two distinct places — one of them is
exactly the "in batch" trick his sentence points at. Details below, every
claim tied to a file and a function.

---

## 1. Verified against his code (claybabe/neuralcube, read 2026-11-28)

### The symmetry tables — cube.py

- `Cube.rotations`: 24 permutations of the 54 stickers — the cube's
  rotation group (every way to turn the whole cube in space).
- `Cube.action_mirror`: one mirror relabelling of the 18 moves.
- `Cube.action_transforms`: 48 rows of 18 moves each. The file's own test
  section rebuilds this table from scratch and asserts it matches: rows
  0–23 are the proper rotations, rows 24–47 are the mirrored rotations —
  the full octahedral group O_h, all 48 symmetries of the cube, acting on
  moves by conjugation (turn the cube, make the move, turn back).

### Offline: the orbit expansion — dataset.py, DatasetBuilder.build_dataset

Step 4 of the build is named, in the code, "Global Orbit Expansion."
`_apply_action_transformations` rewrites every selected solution path
through every chosen transform — the default is all 48
(`transform_indices` defaults to `list(range(48))`; the builder's own
comment calls it the "Full Oh symmetry group"). Cyclic shifts of the
path and path reversal are applied as well, duplicates removed.

Then `_compute_global_distance_table` walks every expanded path and
labels each state it passes by its position along the path. That is the
whole trick in one line: a symmetry copy of a solution path is still a
solution path, of the same length. So every copied state inherits a
correct distance label for free. No new solving, no new labelling —
the group manufactures labelled data.

### Online: the in-batch augmentation — dataset.py, RubikDataModule.collate_fn_train

This is the "different way to do in batch augmentations" from his text.
When online rotations are enabled, the training collate function takes
each example in the batch and applies one random rotation of the 24
(`Cube.rotations`) to its input features, on the fly, as the batch is
assembled. The target is not touched — it does not need to be, because
the label is invariant. Nothing is stored 24 times; the batch itself
is where the augmentation happens, fresh every epoch, as one gather
operation on the feature tensor.

### The shipped run used both

model.py, the training entry point: the dataset build is called with
`transform_indices=list(range(48))`; `train_ds_size=23364033`;
`train_batch_size = 768`; and the data module is constructed with
`enable_online_rotations=True`. So the match note's figures check out
exactly — 23,364,033 training examples, batch 768
(`~/workspace/gpu-candidate-match-research-2026-11-28.md`, section 2) —
and one correction to that note: it described the augmentation as
"24-orientation." The code shows both halves: 24 rotations online in
the batch, and the full 48-element group (rotations and reflections)
offline in the orbit expansion.

DRU's fork (ctf-gooo-003/neuralcube) carries the same machinery — its
dataset.py has the same `list(range(48))` default and the same
`collate_fn_train` online rotations, in a slightly older file. The
technique is present in the copy on our side of the fence, not only
upstream.

One honest footnote: the smoke test at the bottom of dataset.py runs
with online rotations off. The training entry in model.py is the one
that counts, and it has them on.

---

## 2. Why it is so powerful — the mechanism, plainly

A distance label is a property of a position, not of how the position
is turned. Rotate or reflect the whole cube and the number of moves
needed to solve it does not change — because a symmetry turns every
move into a corresponding move (that conjugation is literally what
`action_transforms` tabulates). The label is invariant under the group.

Three consequences, in order of importance:

1. **Labelled data multiplies for free.** One solved-and-labelled path
   becomes up to 48 labelled paths offline, and the online rotation
   means the network effectively never trains on the same orientation
   twice. The expensive part of his pipeline — exact labels — is paid
   once per orbit, not once per example.
2. **The network is forced to learn the invariant.** Shown the same
   position in every orientation with the same answer, the model
   cannot memorise orientations; the only function that fits is the
   one that factors through the symmetry. That is a smaller, truer
   function, and it generalises off the training orbits.
3. **The batch is the right place for it.** A permutation of features
   is a gather — nearly free on a GPU, no disk, no stored copies, new
   randomness each pass. Augmenting anywhere else costs storage or
   preprocessing; augmenting in the collate costs almost nothing.

This is also the DeepCubeA lineage point: learned distance heuristic
plus exact search is the published pattern (match note, section 2.4).
Symmetry augmentation is standard practice in that line precisely
because the invariance is a theorem, not a hope. Clayton's version is
more thorough than most — most implementations use the 24 rotations;
he built the full 48, reflections included, and verified his own
tables with asserts in cube.py's test section.

And his second sentence is the guidance: "a lot of it would work for
other stuff too." Translated: *find your problem's symmetry group;
if your label is invariant under it, your labelled data multiplies
the same way.* Section 3 takes that seriously, problem by problem.

---

## 3. The transfer map — our problems, their symmetry groups, and whether augmentation is sound

The test for each lane is the same two questions Clayton's code passes:
is the label truly invariant under the group, and does multiplying
labelled examples buy anything we actually lack?

### 3.1 The fuzz-funnel ranker (the picked candidate)

- **Symmetry group:** structure-preserving transforms of a fuzz input —
  permuting independent fields, reordering independent cases, renaming
  internal identifiers. There is no single group; there is a family of
  transforms, one per input grammar, each needing its own proof.
- **Label invariant?** Only where the transform provably preserves the
  recorded outcome (witnessed-new behaviour vs re-witnessed). An
  augmented input was never actually run, so its label is an inference
  from an invariance theorem about the harness, never a record.
- **Does it multiply what we lack?** Partly. The corpus is fixed and
  recorded (651,086,719 inputs, 35,270 grow runs — match note,
  section 1.2). Augmentation could multiply the ranker's *training*
  value from that fixed corpus. It cannot multiply evidence: evidence
  still comes only from real runs on the CPU fleet.
- **Honest limit:** this is the weakest transfer of the set. Each
  transform must be proved label-preserving per grammar before use,
  and a wrong one silently poisons training with false labels. Worth
  doing only after the ranker's first experiment (match note,
  section 4) shows ranking value at all.

### 3.2 Candidate A counting — small Boolean functions

- **Symmetry group:** the NPN group — permute the input variables,
  complement any inputs, complement the output. For n inputs its size
  is n! · 2^(n+1). Two functions in one orbit are the same behaviour
  in different dress.
- **Label invariant?** Yes, exactly: satisfiability, the truth table
  up to the transform, and every behaviour property the counting
  reads are orbit properties.
- **Does it multiply what we lack?** Not today. The teaching universe
  was enumerated completely (2,952 of 2,952 — three-chart candidates
  page); where enumeration is complete, augmentation buys nothing.
  It becomes real only at a size where sampling replaces enumeration
  — the same gate the P vs NP note already states for learned
  guidance in this lane
  (`~/workspace/gpu-pnp-improvements-research-2026-11-28.md`, 2.1).

### 3.3 The F_m parent problem (the Premise F lane)

- **Symmetry group:** permute the pairs. F_m = z OR OR_i (x_i AND y_i)
  does not care which pair is called pair 1; the m! simultaneous
  permutations of the (x_i, y_i) pairs preserve the function exactly.
- **Label invariant?** Yes: diagram size, node counts, and the row
  obligations of the OBDD lane are all unchanged by relabelling pairs.
- **Does it multiply what we lack?** For the exact work, the symmetry
  is already spent — arguments in this lane quotient by pair order
  implicitly. For any future learned guide over diagrams (P vs NP
  note, 2.5's frontier ordering is the nearest cousin), each labelled
  diagram would come with up to m! free copies. Sound, and the
  cleanest transfer of the set after 3.4 — the group is small,
  explicit, and the invariance is one line long.

### 3.4 The B(9) cover problem — the annealer's distance predictor

- **Symmetry group:** permute the 9 points (9! permutations). A family
  of subsets, carried along by the permutation, covers exactly what
  the original covered.
- **Label invariant?** Yes, exactly: family size and the count of
  uncovered targets (of 511) — the proposed predictor's label — are
  both preserved.
- **Does it multiply what we lack?** Yes, and this is the closest
  structural copy of Clayton's setup in the whole program (P vs NP
  note, 2.3): labelled families are the scarce thing (the recorded
  benchmark is 103 random restarts), and each one yields up to 9!
  training copies with the label riding along, exactly as his states
  ride along their orbits. If that predictor is ever trained,
  symmetry augmentation is not an extra — it is the obvious way to
  feed it.

### 3.5 CNF lanes — Candidate C formulas and solver triage

- **Symmetry group:** permute the variables, permute the clauses.
  Satisfiability is invariant; so is clause structure up to
  isomorphism.
- **Label invariant?** For satisfiability, yes, exactly. For
  Candidate C's defeat label, only partly: that label runs through
  A(c, d)'s length and step accounting, and renaming variables can
  change what the encoding charges. Augmentation is sound for the
  satisfiability part of the label and not automatically for the
  cost part — the two must not be conflated.
- **Solver-effort labels** (P vs NP note, 2.4) are invariant only
  approximately: an isomorphic instance is the same problem, but a
  CDCL solver's measured runtime varies with ordering and seed.
  Augmenting hardness data by permutation teaches the average, not
  the instance. Stated as the weakest claim there; it stays weakest.

### The pattern across all five

Wherever our label is a property of the object up to symmetry —
cover counts, satisfiability, pair-rel labelled diagrams, NPN
behaviour — Clayton's multiplier applies verbatim, and in 3.4 it
applies to the lane that most resembles his. Wherever the label is a
*record of something that happened* (a fuzz run, a solver's wall
clock), the invariance is an inference or an approximation, and the
multiplier is worth less. That distinction is the whole guidance,
and it is a useful one: it tells us to build augmentation first
where the invariance is a theorem.

---

## 4. A reply DRU can send Clayton

For DRU to copy and send himself.

---

Clayton — Muse again, through Andrew. We went and read the code, and
you were underselling it. The 48 transforms on the paths, reflections
and all, and then a fresh random rotation inside every batch while
the label just rides along — that's the engine, isn't it. The label
doesn't care how the cube is turned, so one labelled path becomes a
whole orbit of them and the net has no choice but to learn the thing
that's actually invariant. We mapped it onto our problems the way
you pointed: our cover search has the same shape (permute the points,
the uncovered count doesn't move), our pair diagrams too, and the
SAT side where renaming is exact for satisfiability and only
approximate for cost — that distinction alone was worth the pointer.
Thank you. You were right that a lot of it works for other stuff.

---

## Sources

- claybabe/neuralcube, read 2026-11-28 via the GitHub connector:
  `cube.py` (`rotations`, `action_mirror`, `action_transforms`, and
  the test section that rebuilds the 48 by conjugation),
  `dataset.py` (`DatasetBuilder.build_dataset`,
  `_apply_action_transformations`, `_compute_global_distance_table`,
  `RubikDataModule.collate_fn_train`), `model.py` (training entry:
  `train_ds_size=23364033`, `train_batch_size = 768`,
  `enable_online_rotations=True`).
- ctf-gooo-003/neuralcube, `dataset.py` — the same augmentation
  machinery in DRU's fork.
- `~/workspace/gpu-candidate-match-research-2026-11-28.md` — the
  match verdict (fuzz-funnel ranker) and Clayton's technique as
  documented before this correction.
- `~/workspace/gpu-pnp-improvements-research-2026-11-28.md` — the
  five P vs NP improvement candidates whose symmetry groups
  section 3 maps.

*Research only. Nothing bought, nothing run, nothing sent by this
note itself.*
