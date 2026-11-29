# GPU candidate match research — is Clayton's GPU technique the right spend for OUR project?

Written 2026-11-28, at DRU's direction (~16:46 PST, voice). RESEARCH ONLY.
Nothing in this note is a purchase, a sign-up, an enablement, or a spend
authorization. He decides.

**Correction applied (DRU, same call, minutes later):** nobody is proposing
we run neuralcube or cube simulations. The object of study is Clayton's GPU
TECHNIQUE — how he uses the GPU, and how his work is structured to be
GPU-shaped — and whether that technique pattern transfers to a workload in
our project. Section 2 is written to that correction: the technique is
documented precisely, and the transfer judgement is about the technique,
not the cube problem.

**The question, in his words:** "make sure he's doing the right thing based
on his research and make sure that's the right thing we should be using GPU
for our entire project… Don't do what Clayton's doing for the sake of doing
what Clayton's doing. Just to add security tokens. Make sure you're doing
it efficiently. If it's one candidate, okay and if it makes the candidate
makes sense and we want to pick it, that's great."

Companion notes, already established and not redone here:
`~/workspace/gpu-lane/model-location-2026-11-28.md` (where the model lives)
and `~/workspace/cloud-gpu-research-2026-11-28.md` (platform pricing; its
verdict that only batched model inference is GPU-shaped, and SAT solving
and bulk fuzzing are firmly CPU work, is used throughout and cited as
"the pricing note").

---

## 1. Our project, from day one: the goals and the real compute bottlenecks

### 1.1 What the project is for (the owner's own page)

`docs/steady/GOAL.md` (written 2026-11-19 at the owner's word; only he
changes it): "A person runs Homing Pigeon on a machine of their own. A
cloud AI does work there through signed messages. The security of that is
by default, can be checked by the person, and is proven by the project."
Done means exactly three things:

1. **The runner** — an official release, secure by default on Linux,
   macOS, FreeBSD and Windows, with the release plan's open lines closed.
2. **The protocol** — versions 1, 2 and 3 standing as posted
   Internet-Drafts, and version 4 stating the security model.
3. **The proof** — every constraint of version 4 has a property, a checked
   model, and a suite on the running code, **with the fuzz data beside it**.
   What is assumed is said.

And the same page, verbatim, under "Not a goal by itself": "The count of
commits, releases, questions or tokens. They measure the work that stands
behind a release. They do not measure the distance left." That sentence is
the project's own answer to the "just to add security tokens" caution,
written a week before the question was asked; §5 returns to it.

Around those three lines sit the standing goal workspaces: the 38 million
security-token goal (tree at 37,873,499 tokens, 2026-11-28, per the
statistics record — approached, never claimed crossed), the release train,
Project Canoe (a hosted service on the runner), the IETF line, and Project
D-Inferno (a vulnerability-research practice whose engine is fuzzing;
target-identifying material is private by standing rule and none appears
in this note).

### 1.2 Where the project's compute actually goes, and what is slow

Four real compute loads, with their bottlenecks named:

**(a) Fuzz evidence production — the load that drives the calendar.**
The token gap's closing time (the "30 weeks") is driven by fuzz data: the
fuzz campaign ledger grows at roughly 594,000–870,000 tokens/day when
growing (token-growth research, 2026-11-16), and the proof work consumes
the fuzz data as evidence (GOAL.md line 3: the fuzz data stands beside
every checked model). The corpus stands at 651,086,719 recorded inputs
over 35,270 grow runs (bindings count of 2026-11-20, carried on the
candidates page). The bottleneck is *useful evidence per CPU-hour*: the
fleet (San Francisco 1 core, FreeBSD 4 cores, this VM) executes cases
serially, and most recorded inputs re-witness what is already witnessed.
The fuzzing itself is CPU work and stays CPU work (pricing note §1c).

**(b) SAT solving for B(9) — hours-scale, single-instance, CPU.**
The seven-day plan's B(9) lane: budgets 44 and 45 stand open (reviewed
range 40 ≤ B(9) ≤ 46); the budget-44 SAT attack runs for hours per
attempt on the FreeBSD node. The bottleneck is one hard CDCL search, not
candidate throughput. GPU does not accelerate CDCL (pricing note §1b:
no competitive GPU SAT solver exists; the newest GPU work, TurboSAT,
proposes and lets CPU prove).

**(c) The proof program (Candidates A, B, C) — bottlenecked on proof,
not on scoring.**
Candidate A is the squeeze (witnessed ⊆ actual ⊆ permitted) on one frozen
scope; its teaching scope (the finite map: CNF over 3 variables, 2,952
formulas) was enumerated completely on 2026-11-23 and recounted
2026-11-28 at 2,952 of 2,952 witnessed, gap 0 — there is nothing left
there to accelerate. The runner's own scope has never had its permitted
set counted, which is a definitions-and-registry problem, not a compute
problem. Candidate B's object is a running maximum of normalized Levin
cost; its finite evidence is counts (800 seed tree instances, 53,272
assignments scored against brute force), and its settling events are
proofs. Candidate C's (c, d) plane stands, in its own words, with "no
pair checked against the general machine" — the CounterexampleFinder's
brute-force enumeration has not yet been run at a scale where throughput
is the constraint. In all three, the open work is theorem-shaped and
registry-shaped, done by reasoning; no step today is "score a million
candidates faster."

**(d) Everything else** — releases, rig batteries, CI, the relay — is
wall-clock and process, not GPU-shaped compute.

### 1.3 The project's own ML history, stated exactly

There is exactly one ML-adjacent artifact in the tree, and it contains no
model: `runner/extensions/training-watch/` (869 lines), a sense that
watches *other people's* ML training runs — log tails, checkpoint
directories, GPU temperature — and files Oracle alerts. Its own header:
"It is a text parser and a directory listing: no resident process, **no
model, nothing learned**." Its origin is Kostas Georgiou, the project's
first GitHub watcher (a PhD ML engineer): the extension was built from
the shape of his world — long training and eval runs — as a surprise in
the default catalog (landed 2026-11-19). Nothing of his was forked or
copied, and no trained model has ever stood in this repository (verified
2026-11-28: no weights files of any format, no ML framework imports
anywhere in the tree). The protocol design does name a local-inference
seat (`ask` in PROTOCOL.md §10.1), but that is architecture, not a
workload: no local model runs in the project today, and none is a
bottleneck.

**Section 1 bottom line:** our project has one load with a large
candidate stream, cheap exact verification, and recorded outcomes — the
fuzz funnel (a). Every other load is either firmly CPU (b), bottlenecked
on proof rather than throughput (c), or not compute at all (d).

---

## 2. Clayton's technique, documented precisely (per the correction)

Read from the code of `claybabe/neuralcube` on 2026-11-28 via the GitHub
connector (`model.py`, `solver.py`, `evaluate.py`, `simulate.py`, README).
This section is about the *shape* of the work — what runs where, in what
batch sizes, in what loop structure.

### 2.1 What the model is

`RubikDistancePredictor`: a learned **distance-to-goal heuristic**. Input:
a cube state as 324 features (54 stickers × 6-way one-hot), featurized
through a 54×54 pairwise Gram matrix whose upper triangle is 1,431
numbers; then a 3-layer MLP (1,431 → hidden → hidden/2 → 21 classes, the
classes being exact distances 0–20). In the shipped run the hidden width
is 4,096. The labels are not self-generated: they are the exact optimal
distances from the Cube20 "God's Number is 20" dataset (htm4: 1,130,279
positions), expanded by 24-orientation augmentation into a training set
of 23,364,033 examples.

### 2.2 The training half — where the GPU actually earns its keep

PyTorch Lightning, `Trainer(accelerator="gpu", precision="16-mixed")`,
training batch size **768**, 4 dataloader workers, AdamW with a
warmup/decay schedule, over the 23.36M-example set. This is the classic
GPU shape: one identical operation (forward/backward on an MLP) applied
to hundreds of thousands of uniform batches of labeled examples. Clayton's
GPU spend, whatever hardware he runs it on, is overwhelmingly this half.

### 2.3 The inference half — the probe pattern, and its honest limit

The solvers (Greedy, ReverseGreedy, BidirectionalGreedy, Beam width 16)
are plain CPU Python: cube state manipulation, visited sets, path
bookkeeping. At each search step, the solver builds a **probe**: all 18
one-move successor states of the current state, scored in **one batched
forward pass** (batch = 18; the bidirectional solver scores both
frontiers' probes in a single batched pass per iteration). It then takes
the lowest-predicted unvisited successor, and repeats, for at most 42
steps (the eval budget). `evaluate.py` then loops over endpoints **one at
a time** in a Python loop. Measured result (upstream's own eval tallies,
verified in the model-location note): GreedySolver solved **14,797 of
14,875 endpoints, solve rate 0.9948**. (Clayton's texted "99.54% of
14,850" is the same result remembered loosely.)

The honest limit, because it decides what transfers: at inference, the
batch is 18 rows through a small MLP — microseconds of GPU work per call,
inside a sequential loop whose cost is CPU bookkeeping. As written, this
half would run nearly as fast on CPU. The technique's GPU value is
concentrated in **training at 23M-example scale**, plus one design idea
that does transfer: *batch the branching factor* — never score candidates
one at a time; always present the model with the whole frontier at once.

### 2.4 Is the method sound, as ML research?

Yes, as an instance of a known and legitimate line. The pattern —
learn a cost-to-go heuristic, then search with it — is DeepCubeA
(Agostinelli et al., *Nature* 2019). Clayton's variant differs in two
defensible ways: he trains supervised on *exact* optimal-distance labels
(the Cube20 data) instead of DeepCubeA's approximate value iteration,
which is cleaner where exact labels exist; and his search is greedy/beam
descent on the heuristic rather than weighted A*. It is competent,
current-enough engineering of a published method, not a novel method —
the field's frontier has moved on (e.g. CayleyPy, NeurIPS 2025, diffusion
distance estimation with beam search, solving 4×4×4 and 5×5×5). His
99.48% greedy solve rate at budget 42 is a real, verified number for a
heuristic-plus-greedy pipeline. Nothing in his research is being done
wrong; the question was never his competence — it is fit.

**Section 2 bottom line:** Clayton's technique = (i) train a small
heuristic model on a very large set of *exactly labeled* examples, on
GPU, batch-first; (ii) at use time, batch-score the whole frontier of a
search in single forward passes, and let exact CPU machinery verify
every step the heuristic proposes. The GPU is load-bearing in (i) and
nearly idle in (ii) as he has written it.

---

## 3. The match test — each plausible GPU use in OUR project

For each candidate: the goal it serves (named, from the record), the
bottleneck it removes, whether GPU actually accelerates it, and the
efficiency.

### 3.1 Run neuralcube itself (his model, his problem) on our GPU money

- **Goal served:** none of the three "done means" lines. The runner does
  not solve cubes; the protocol does not; the proof program's formulas
  are CNF over the runner's scope, not cube states, and the cube model's
  heuristic is about cube distance — it does not transfer as an artifact,
  only the technique pattern does.
- **Verdict: rejected.** This is the "doing what Clayton is doing for the
  sake of it" case, named and set aside, exactly as DRU directed.

### 3.2 GPU for the B(9) SAT work

- **Goal served:** the proof line (budget 44/45 open).
- **Bottleneck:** a single hard CDCL instance, hours per attempt.
- **GPU accelerates it?** No (pricing note §1b; CDCL is sequential and
  branchy; no competitive GPU SAT solver exists). The honest lever for
  B(9) is CPU portfolio/cube-and-conquer across cores already owned.
- **Verdict: rejected.** Renting a GPU for this buys an idle card.

### 3.3 GPU for bulk fuzz execution

- **Goal served:** fuzz evidence production (proof line; D-Inferno's
  engine, generically).
- **Bottleneck:** cases/sec across the fleet.
- **GPU accelerates it?** No (pricing note §1c): cases are tiny,
  divergent, and wrapped in OS/subprocess machinery a GPU cannot run.
  Cases/sec scales with CPU core count — the existing fleet shape.
- **Verdict: rejected** as a GPU use; it remains the "throw more cores"
  CPU doctrine, unchanged.

### 3.4 A learned heuristic for Candidate C / Candidate B search

- **Goal served:** the proof line — guide A(c, d)'s program enumeration
  or the CounterexampleFinder's formula enumeration toward defeating
  formulas, the closest structural cousin of Clayton's setup (learned
  heuristic + exact verifier).
- **Bottleneck it would remove:** candidate-scoring throughput. **That
  bottleneck does not exist today:** the (c, d) plane stands with no pair
  checked against the general machine; the finite checks that exist are
  small enough to be exhaustive (2,952 formulas, completely enumerated;
  53,272 assignments in the worked example). There is also **no labeled
  training set**: Clayton's technique needs millions of exactly labeled
  examples (his came from a finished 20-year community proof effort);
  we have no equivalent corpus of "this program/formula pair, with its
  exact outcome" at anything like that scale, and generating one is
  itself the CPU enumeration the heuristic would supposedly accelerate.
- **Verdict: not now.** What would have to be true to change this: a
  (c, d) check actually running at a scale where enumeration throughput
  is measured to be the constraint, AND a labeled outcome corpus of at
  least hundreds of thousands of checked pairs to train on. Both are
  nameable, neither stands today.

### 3.5 The fuzz-funnel ranker — Clayton's technique pattern, our workload

- **Goal served:** GOAL.md line 3, the proof — "with the fuzz data beside
  it" — and, through it, the 30-week gap closing, which is driven by fuzz
  evidence (22-Nov brief; §1.2a). The same funnel shape serves the
  D-Inferno practice's fuzzing generically (no target material involved
  in the technique itself).
- **Bottleneck removed:** useful evidence per CPU-hour. The fleet's
  seconds are the scarce resource; the corpus record (651,086,719 inputs,
  35,270 grow runs) shows the stream is enormous and mostly re-witnesses
  the known. A ranker that scores candidate inputs in large batches and
  hands the CPU fleet a ranked queue attacks exactly that ratio — the
  mechanism the pricing note §4 identified as the *only* way a GPU
  touches the 30 weeks.
- **GPU accelerates it?** The scoring half, yes — *if built batch-first*,
  which is the transferable lesson of §2.3: score in batches of
  thousands, never per-case in a Python loop (Clayton's own evaluate.py
  loop is the counterexample of how to leave the GPU idle). Training also
  fits the §2.2 shape, at far smaller scale: our labeled set is the
  corpus's own recorded outcomes (input → witnessed-new-behaviour or
  not), which already exists — the one place in our project where
  Clayton's precondition (a large exactly labeled set) is actually met,
  because the fuzzer itself generated and verified the labels.
- **Efficiency:** the model is small (input features, not a frontier
  model); training is hours of one modest GPU, not days. At the pricing
  note's doctrine row (RunPod RTX 4090 Community $0.34/hr published, or
  Google Cloud Spot L4 $0.2231/hr GPU-only published), a 2 hr/day lane
  is ~$20/month — one "throw more cores" rig. The dominant cost is
  engineering time (features, the batch scorer, the queue hand-off),
  not GPU time.
- **Verdict: this is the one candidate.** It is not Clayton's problem,
  his model, or his code. It is his *technique pattern* — train a small
  heuristic on exactly labeled outcomes, batch-score a candidate stream,
  let exact CPU machinery verify — pointed at the one bottleneck in our
  project that has that shape.

### 3.6 Extending training-watch / the Kostas line into a model

- **Goal served:** none directly; training-watch is a monitoring sense,
  complete as designed. There is no model work in our history to extend
  (§1.3), and inventing one for the catalog would be decoration.
- **Verdict: rejected.**

---

## 4. Bottom line and the first experiment

**(a) Does Clayton's neuralcube match a real goal?** His *work* — no.
His *technique* — yes, in exactly one place: §3.5. He is doing his
research right (§2.4); it is simply aimed at a problem we do not have,
and copying the problem along with the technique would be the failure
mode DRU named.

**(b) The single right GPU candidate:** a fuzz-funnel candidate ranker,
trained on the project's own recorded fuzz outcomes, batch-scoring
candidate inputs on a small rented GPU lane, handing the existing CPU
fleet a ranked queue. First experiment, supposition-first per project
doctrine (the prediction is stated here, before any run; the run's job
is to falsify it):

- **Frozen slice:** a bounded sample of recorded grow-run inputs with
  their recorded outcomes (witnessed-new vs re-witnessed), drawn from
  the existing corpus record; split by time — train on the earlier
  half, test on the later half, no shuffling across the split.
- **Supposition 1 (ranking value):** a small model trained on the first
  half ranks the second half so that the top decile of its queue
  contains at least 2× the witnessed-new rate of the stream's base
  rate. If it does not, the candidate dies here, cheaply, and the GPU
  spend does not happen.
- **Supposition 2 (GPU shape):** batch-scoring 1,000,000 candidates on
  one rented L4/4090-class card completes in under 30 minutes wall
  clock including data movement, at under $1 of compute. If scoring is
  not at least 10× faster than the same model on one CPU core, the
  batch design is wrong and gets fixed before any lane is rented
  standing.
- **Cost of the experiment itself:** a few GPU-hours at spot/community
  rates — single-digit dollars — plus the engineering. No standing
  lane, no always-on card, until both suppositions survive measurement.
- **What success would then justify:** removed 29 Nov 2026 at Grok's
  note. The pricing sentence that stood here rested on Supposition 1's
  2× figure, and that figure is falsified on the record: the frozen
  split's ceiling is about 1.7625×, and the measured models tie the
  mutator table. What governs the lane now is the gate recorded in the
  ranker build note and the Argon sittings addendum: the better of the
  KL and BCE configurations must produce more new distinct verified
  arcs at budget than the mutator table, with the ranker charged its
  own scoring time, and even a pass leaves the GPU lane off.

**(c) If the experiment fails:** no GPU candidate honestly matches yet,
and the correct spend is $0 on GPU and continued CPU cores under the
existing doctrine. The two named developments that would reopen the
question are in §3.4 (a (c, d) check at throughput-bound scale with a
labeled corpus) and a measured change in the fuzz funnel's shape.

---

## 5. Token honesty — his "just to add security tokens" caution, head-on

- The token counter counts **tracked text files only**; binary files are
  skipped by extension and by a NUL check (verified against the counting
  code, 2026-11-28). A trained model's weights, stored in binary form
  (e.g. a `.pt` checkpoint), therefore add **zero** security tokens,
  whether they stand in this repository or anywhere else. Nobody can
  inflate the 38M figure with a model, and this candidate does not try.
- The ranker's *code* — training harness, batch scorer, tests — is text
  and would count like any other code the project writes, at its natural
  size (hundreds of lines, not millions of tokens). That is the ordinary
  growth of the tree doing work, not a token play.
- The work's value is independent of the count either way: it is worth
  doing if and only if the §4 experiment shows it raises useful evidence
  per CPU-hour. The project's own goal page already holds this line
  (§1.1): the token count "does not measure the distance left." If the
  ranking supposition fails, the honest outcome is no lane and no code —
  nothing added, tokens or otherwise.

---

## 6. What was checked, and what was not

**Checked:** GOAL.md and the candidates page in the mirror (Candidates A,
B, C in full, including the 2026-11-28 teaching panel); the goal
workspaces for the token goal, the throw-more-cores goal, FUTURE.md
items 1–2, Canoe, and D-Inferno (goal level only; no target-identifying
material read into this note); the seven-day plan's B(9) lane results and
six-week pre-review; the training-watch extension's own header and
catalog entry; the Kostas Georgiou record; Clayton's `model.py`,
`solver.py`, `evaluate.py`, `simulate.py` and README, read in full or in
the parts named in §2, via the GitHub connector on 2026-11-28; the two
companion notes named at the top.

**Not checked:** Clayton's `dataset.py` and `cube.py` in full (the
dataset's size and distribution figures used here are from the README's
own test log and the model file's defaults); no benchmark of any model
was run — every speed figure in this note is the pricing note's labelled
estimate or a supposition for the §4 experiment to test; the fuzz
corpus's per-input outcome records were not re-counted for this note
(the 651,086,719 / 35,270 figures are the bindings count of 2026-11-20
as carried on the candidates page); DRU's fork (`ctf-gooo-003/neuralcube`,
behind upstream by 4 commits) was not re-read, since the technique
questions are answered by upstream's current code.

*Research only. Nothing bought, nothing enabled, nothing submitted.*
