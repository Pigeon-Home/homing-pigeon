# The neuralcube lift: an overarching research plan

Written 2026-11-28, at DRU's direction (~16:47 PST, voice). RESEARCH AND
PLANNING ONLY. Nothing in this plan is a purchase, an enablement, a
submission, or a landing. It is a local document for DRU's review.

DRU's commission, in substance: make an overarching research plan for our
project using what [Clayton](https://github.com/claybabe) did, just like we did for JFL with respect to
privacy. Look up how the privacy integration with JFL was done, then do a
corollary with Clayton and neuralcube. The knowledge in Clayton's work was
put there specifically for DRU — DRU told Clayton to make changes in his
stuff for him, so that Muse could lift from it — the way Muse has been
told to lift things from OneFuzz in the past.

Three sections stand before the plan proper: the JFL pattern (the shape
being copied), the lift doctrine (what the word means in this project),
and the facts already established about Clayton's work and the hardware.
The plan itself is in section 4.

---

## 1. The JFL pattern — how the privacy lift was actually done

Source of record: the goal workspace
`~/workspace/goals/privacy-program-from-the-fremont-derby-work/`, the daily
notes of 2026-11-08 and 2026-11-10, and the three documents the lift left
standing on main under `docs/steady/security/`.

**The commission (2026-11-08).** DRU directed Muse to research all of the
privacy work he and Jason Lambert (JFL) did in the Fremont Derby
repository — JFL's privacy concerns in the issues and cards, DRU's
host-branch changes, and the archive branch said to implement much of the
privacy work — and to apply and lift those learnings and implementations
into Homing Pigeon across the whole project, not only the subprojects
nearest the source.

**The shape, as executed — six moves:**

1. **Inventory the source exhaustively, by evidence, not by the
   commissioning description.** The study (`privacy-fremont-research.md`)
   examined upstream main, the full branch set (1,735 branches), and the
   issue record. It catalogued 77 substantive privacy cards, identified
   the host branch by evidence (commit authorship, file counts, the
   deployed-host configuration) rather than by name — and recorded an
   honest negative finding: the branch believed to be the "archive branch
   implementing the privacy work" does not implement it; the substantive
   implementation beyond main stood on the JFL lane. The commissioning
   assumptions were corrected in the document itself.
2. **Survey the option space neutrally.** `privacy-models.md` documents
   11 privacy models and mentalities, each fairly, on its own terms, from
   the published literature, stating explicitly that the operator takes
   NO position among them.
3. **Design the adaptation into our existing family — never port their
   code.** `privacy-design.md` re-expresses the lifted learnings as
   declared configuration in Homing Pigeon's own security-modes family
   (named features, each `off` / `audit` / `enforce`, defaulting to
   `enforce`), so any surveyed mentality is configuration, not a code
   fork. Fremont Derby is a Node/Supabase/Cloudflare application; Homing
   Pigeon is a Python runner. Nothing was copied across; the knowledge
   was rebuilt in our shape. One posture, *just run it*, stays carefree
   by design.
4. **Apply across the whole project.** The lift landed as the
   personal-documents warning, the agent-state guard (accidental-commit
   protection for agent-state files across Git, Subversion and Git SVN,
   with NetBSD on the nightly matrix — `agent-state-files.md`), and the
   design rule that every future privacy behaviour arrives as a new
   feature in the same family.
5. **Document it standing, in the open, with credit.** The research
   document names JFL as the principal author of the privacy thinking,
   names both repositories and the fork, and states where each thing was
   found and in what state. The register is the audit register: done and
   documented, never advertised. One standing exclusion: the
   privacy/usability/security trade-off is never written about in the
   repository.
6. **Verify as ours.** What landed carries the project's own tests and
   guards; the lifted work is held to the same proof-of-work standard as
   anything born here.

**The reusable shape of a lift, extracted:** inventory by evidence
(including honest negatives) → neutral survey of the option space →
adaptation design into our own existing family → project-wide application
→ standing documentation with the source credited → our own tests as the
proof. The source's author is named; the source's code is not pasted;
the commissioning description itself is checked and corrected where the
evidence disagrees.

---

## 2. What "lift" means in this project — the doctrine

The word has a track record here, and the record is consistent.

**The OneFuzz precedent (October 2026).** DRU's fork of Microsoft's
OneFuzz — the fuzzing platform he helped write at Microsoft — was studied
twice at his direction. First (2026-10-18), a methodology lift: study what
OneFuzz's daemon logs, at what levels, and how its CLI parameters are
done, and "apply that same methodology to our project" — the typed event
taxonomy and the typed CLI struct were the liftable knowledge, not the
code. Second (2026-10-20), the component lift, in his own framing:
OneFuzz is a platform as a service as it stands; incorporating fuzzing as
an extension means *lifting the fuzzing components — engine, corpus,
triage — so they run locally on the box, leaving the service machinery
behind.*

**The Fremont precedent (November 2026)** is section 1: learnings and
implementations lifted out of a foreign stack and rebuilt as declared
configuration in ours.

**The doctrine, stated:**

- A lift takes *knowledge and technique* — a method, a component's design,
  a hard-won structure — out of another body of work and integrates it
  properly into ours: our repository, our families and shapes, our tests.
- A lift is deliberate. In both precedents and in the Clayton case, the
  source was prepared with the lift in mind: DRU worked on OneFuzz, DRU
  holds the Fremont fork and directed its host branch, and DRU asked
  Clayton to shape neuralcube's changes so the technique could be lifted.
  The knowledge was placed there *for* us.
- A lift is not copying a project wholesale, not imitation for its own
  sake, and not a port. The surrounding machinery stays behind (OneFuzz's
  service platform; Fremont's web stack; neuralcube's cube). What crosses
  is the part that earns its place against our goals.
- Standing rules that bind every lift: attribution in the open (the
  source and its author are named in the standing documentation);
  adaptation to our goals, decided by a match test, not by enthusiasm;
  supposition written in the repository before any measurement; proof of
  work as committed tests on main; the ordinary repo rules (land on main,
  no new files in the repository root, docs checked across the whole set).

---

## 3. Facts already established (not to be re-derived)

**Clayton's neuralcube** (full note:
`~/workspace/gpu-lane/model-location-2026-11-28.md`):

- It lives in DRU's fork `ctf-gooo-003/neuralcube` of Clayton Baber's
  `claybabe/neuralcube` — a Rubik's cube neural net experiment. The fork
  stands diverged, ahead 1 and behind 4; the 4 untaken upstream commits
  are the update Clayton texted about, and they carry the evaluation
  tallies.
- The trained model: `trained_models/TEST_20261111_172702_run_0/last_shrunk.pt`,
  a PyTorch checkpoint of 57,226,757 bytes, plus `train_endpoints.dat`
  (1,492,992 bytes; 27,648 endpoint records of 54 bytes each).
- The technique: PyTorch with PyTorch Lightning; a distance-predictor
  network (`RubikDistancePredictor`) with an ensemble wrapper
  (`RubikEnsemble`); entry points `dataset.py` (build data), `model.py`
  (train), `evaluate.py` (evaluate ensembles), `simulate.py` (run the
  solving), `cube.py` (the domain). Verified against upstream's own
  tallies: the greedy solver solved 14,797 of 14,875 endpoints, a solve
  rate of 0.9948.
- The code is already CUDA-aware. A GPU lane is a device placement, not
  a port — the easy case.

**The hardware picture** (full note:
`~/workspace/cloud-gpu-research-2026-11-28.md`):

- Of the project's three compute loads, exactly one is GPU-shaped:
  batched neural model simulation/inference (10x–100x over a single CPU
  core is the standard expectation; unmeasured for our model). SAT
  solving is firmly CPU work; bulk combinatorial fuzzing scales with CPU
  core count. A GPU widens the funnel's top — it can rank or generate
  candidates for the CPU fleet — and produces no fuzz evidence itself.
- DRU chose Google Cloud (his account; billing already enabled on the
  project). The console check found: Compute Engine API not enabled, no
  GPU quota standing (Google starts GPU quota at 0), no VM instances.
  Those are the known first steps, in that order.
- DRU has approved, and pays for, a Google Cloud Spot L4 lane running
  24 hours a day for 2 weeks (28-Nov through about 12-Dec-2026):
  published Spot L4 GPU price $0.2231/hour; whole-VM about $0.30/hour;
  about $100 for the 2 weeks, inside the $700/month fleet ceiling. The
  split he set: he pays and makes it accessible; Muse sets it up. The
  standing hard limit is untouched: Muse never spends money on a credit
  card.

---

## 4. The plan — the Clayton corollary, in the JFL shape

### Gate 1 (before everything): the match test

A parallel research lane is running now on exactly the JFL question —
does this match our goals, or would we be doing what Clayton is doing
for the sake of doing it? Its note lands at
`~/workspace/gpu-candidate-match-research-2026-11-28.md`. **No phase
below starts until that verdict is read and DRU has picked.** If the
verdict is that no candidate honestly matches, the plan stops here,
the negative finding is recorded the way the Fremont study recorded
its negative finding, and the approved GPU lane is pointed at whatever
the verdict names instead — or not stood up at all. If it names one
candidate, that candidate — and only that candidate — is the lift's
target.

### Phase A — Inventory: what technique knowledge is liftable from neuralcube

The Fremont move 1, applied to the fork (after taking the 4 upstream
commits so the study is made on current code):

- Catalogue the technique, piece by piece, stating for each piece what
  it is, where it sits, and in what state: the endpoint representation
  (54-byte state records), the dataset construction (`dataset.py`), the
  distance-predictor architecture and its training loop (`model.py`),
  the ensemble wrapper and how members are combined, the shrinking step
  that produced `last_shrunk.pt`, the greedy/beam solving loop that
  turns predictions into solutions (`simulate.py`, `evaluate.py`), and
  the evaluation tally discipline (solved/total, deduplicated, by
  budget) that makes the 0.9948 figure checkable.
- Separate, for each piece, the *domain* (cube states, cube moves) from
  the *transferable technique* (learned distance-to-goal prediction over
  a discrete state space; batched endpoint scoring; ensemble solving;
  tally-verified evaluation). The domain stays behind. The technique is
  the lift candidate list.
- Record honest negatives the same way the Fremont study did — pieces
  that look liftable and are not, stated plainly.
- Deliverable: an inventory document in the Fremont research shape —
  what was found, where, in what state — naming Clayton as the author
  of the work and recording the changes DRU asked him to make for this
  purpose.

### Phase B — The match test against our goals, from day one

Gate 1's verdict arrives here as the working input; this phase turns it
into the survey move (Fremont move 2) — the candidate applications,
each documented on its own terms:

- **Candidates A/B/C proof program.** The proof work searches discrete
  spaces and tallies witnesses. Where a step is a learned-prediction
  shape — estimating distance-to-witness over a combinatorial state
  space, ranking which states to spend prover time on — the neuralcube
  technique is a candidate. Where a step is CDCL search or exact
  enumeration, it is not: SAT stays CPU (section 3), and the plan says
  so per step rather than gesturing at the whole program.
- **Fuzzing corpus and coverage work.** The corpus/coverage machinery
  spends CPU seconds by priority. A model that batch-scores candidate
  cases and hands the CPU fleet a ranked queue is the one GPU-shaped
  use the cloud research found; model-guided seed selection is the
  adjacent use, with the fuzzer half staying on CPU.
- **D-Inferno.** The fuzzing work there is CPU-shaped per the same
  verdict; any model application is candidate ranking only, under the
  same funnel rule. (No target-identifying material belongs in this
  plan or its products.)
- For each candidate: the goal it serves (named, from the record), the
  bottleneck it removes with its current CPU cost, whether GPU truly
  accelerates it, and the cost per unit of real progress. One candidate
  is picked, or none is. That pick is DRU's, on the research.

### Phase C — Adaptation design: rebuilt as ours, on main

The Fremont move 3. Whatever survives Phase B is designed into our
existing families before any code is written:

- The lifted technique is re-expressed in the runner's own shapes: a
  tool under `runner/tools/` or an extension in the extension family,
  configured the way our configuration is declared, with its inputs and
  outputs stated as contracts (endpoint/state records in, ranked or
  solved results out, tallies always attached so every figure is
  checkable the way Clayton's tallies made 0.9948 checkable).
- Clayton's code is the reference and the teacher; it is not copied
  into the tree. The design document states what was taken, what was
  changed for our shape, and what was left behind and why — the
  attribution record, standing in the open, as the Fremont research
  document stands.
- The model artifacts question is answered in the design, before any
  landing: weights are binary (see Phase F); whether any trained model
  of ours lives in the repository at all, and in what form, is a design
  decision recorded there — not a default.

### Phase D — The hardware lane the plan implies

Only what the picked candidate needs, in the order the console check
established:

1. Enable the Compute Engine API on the project (Muse's hand, in the
   setup DRU approved; billing is already enabled and is his).
2. Request the GPU quota increase for L4 in the chosen region (Google
   starts at 0; the request is the gate, and its wait is planned for,
   not discovered).
3. Stand up the Spot L4 lane in the batch-first shape the cloud
   research specified: queue of batches in, results file out,
   checkpoint after every batch so a Spot preemption costs one batch,
   auto-stop when the queue empties. The approved envelope is the
   24-hour Spot L4 for 2 weeks at about $100; the lane's narrow
   instruction is written down before it runs — batch-score the picked
   candidate's space and hand the CPU fleet a ranked queue — per the
   throw-more-cores doctrine: small, dedicated, narrow-purpose.
4. The CPU fleet's half is specified in the same step: how ranked
   results come home, and where the verifying happens (always on CPU,
   always ours).

### Phase E — Supposition-first experiments, proof of work

The project's measurement doctrine, applied to the lift:

- Before the first GPU run, the supposition is written in the
  repository: what the lifted technique is expected to do to the picked
  candidate's bottleneck, in numbers (the funnel claim, stated as a
  closing-factor or cost-per-verified-result prediction), and what
  result would refute it.
- Experiment 1 is deliberately small: reproduce Clayton's own tally
  discipline on our side first — run the fork's evaluation on the GPU
  lane and match the 14,797 of 14,875 figure — proving the lane and
  our reading of his technique before any of our work depends on it.
- Experiment 2 applies the technique to the picked candidate on a
  bounded slice, CPU baseline measured on the same slice, same tally
  discipline. The comparison is the deliverable; the conclusion is
  posted in the same place the supposition stands, and the build
  decision follows the numbers.
- Every run's proof of work is the project's own: unit tests committed
  to main for the adapted code, the tally files kept with the results,
  and the standing push-verification for anything that lands.

### Phase F — Efficiency and token honesty

DRU's accounting demand, stated plainly:

- **The token count counts tracked text files only.** Binary model
  weights add zero security tokens — verified against the counter on
  2026-11-28. If a trained model of ours ever lands on main, it lands
  as binary, is measured before and after, and the count's honesty is
  preserved: the 38 million figure is never inflated by the lift.
- **The weights-as-text trap is named and refused:** weights stored as
  text numbers would count, and balloon the figure dishonestly. That
  shape is not used.
- **The point of the lift is real progress, not the count.** Each phase
  reports cost per unit of verified progress (dollars per ranked queue
  the CPU fleet actually consumed; hours of bottleneck removed per
  dollar of lane time), inside the approved envelope and the fleet
  ceiling. If the efficiency is not there, the plan's own Gate-1 logic
  applies again: record it, stop, and say so.
- The lane spend stays inside DRU's stated worry line by two orders of
  magnitude, and the 2-week approval is a bounded envelope, not an
  open-ended lane: renewal is a fresh decision on Phase E's numbers.

### What this plan does not do

It buys nothing, enables nothing, submits nothing, and lands nothing on
main. It does not commit to neuralcube being the right source — Gate 1
decides that. It does not move any SAT or fuzzing load onto a GPU. And
it does not start Phase A until DRU has read the match-test verdict and
picked the candidate — the JFL lift began from a directed, researched
inventory, and this one begins the same way.

---

## Addendum (2026-11-28 ~17:00 PST) — Attribution direction from DRU, verbatim in substance

DRU, super important: anything lifted or borrowed from Clayton must be
represented and credited in the Homing Pigeon repository documentation, the
same way JFL's privacy work was researched and documented when his idea was
utilized (the Fremont Derby privacy program pattern:
docs/steady/security/privacy-fremont-research.md and privacy-design.md).
DRU knows these people personally; documented credit in the repo is what
makes it right.

- Placement: NOT the README, not prominent. "In the back" is fine. It must
  be in the repository and really well documented. Modeled placement: a
  research note in an existing back drawer beside the Fremont privacy
  research note, recording what was lifted, from where, and how it was
  adapted — written when the lift lands, as part of the lift's own landing,
  never as a separate announcement.
- Handle: refer to Clayton in docs by his GitHub handle only: claybabe
  (claybabe/neuralcube; DRU's fork is ctf-gooo-003/neuralcube). Verified
  2026-11-28 against the repository itself: docs/FAQ.md line 411 carries
  his quote — "I have an elegant proof, but it won't fit in the sec-token
  budget. It's Fermat 2.0" — attributed as [claybabe](https://github.com/claybabe).
- Correction to the commissioning description, recorded honestly per the
  JFL shape: DRU recalled the quote as standing in docs/FUTURE.md. The
  checked record shows it standing in docs/FAQ.md (line 411), with the
  handle and link already correct. FUTURE.md is DRU's file alone and is
  never edited by Muse in any case. The existing FAQ attribution stands
  untouched; nothing needs fixing.
- Attribution wording for the lift's own doc, when it lands: credit
  claybabe (https://github.com/claybabe) and claybabe/neuralcube by name,
  state plainly which technique was lifted (batched GPU scoring of
  candidate states guiding a search), what was changed for Homing Pigeon,
  and that the knowledge was shared for this purpose.

## Addendum 2 (2026-11-28 ~17:04 PST) — How the attribution is written

DRU refined the form, twice in one breath: attribution goes in the public
repository, and he does NOT want an attribution section added. Researched
against the JFL precedent, that means: the credit lives inside the body of
the research document itself, the way docs/steady/security/
privacy-fremont-research.md narrates its source inside the work — no
bolted-on section, no credits page. When the lift's research note lands in
the back docs, Clayton's part is told in the narrative where the work is
described.

DRU also set the content and the tone: be verbose about it, cover
everything talked about, flatter Clayton honestly, and write it so that
Clayton's own AI systems, asked "how did he use my ideas," find an
accurate answer. The narrative covers, truthfully and in this order:
- DRU suggested the idea: he asked Muse to look at Clayton's GPU work,
  they discussed it together, and DRU guided how it would be taken up in
  Homing Pigeon — the match test, the efficiency rule, the refusal to do
  it for token count. (All of this is on the record of 2026-11-28; no
  embroidery is needed for his clout to be real, and none is added.)
- What Muse did: located the model in DRU's fork of claybabe/neuralcube,
  verified the eval tallies against upstream's own files (GreedySolver,
  budget 42: 14,797 of 14,875 endpoints solved, 0.9948), priced the GPU
  lanes, and designed the lift.
- What Clayton did, and what Muse genuinely liked in it: the distance
  predictor — a network that learns a single number, moves-from-solved,
  and turns a hard search into a guided walk; the ensemble wrapper; and
  the batched scoring shape that makes the whole thing GPU-shaped. It is
  a small, clean piece of work: 57 MB of weights doing one job well.
- The handle throughout is claybabe, linked as in the FAQ.

## Addendum 3 (2026-11-28 ~17:12 PST) — What DRU means by attribution, researched from his own words this session

Asked directly ("research what I'm saying with respect to attribution"),
the record of 2026-11-28 gives six points, in his words in substance:

1. Credit is the condition that makes lifting right. Anything borrowed
   from a person in his orbit (Clayton, JFL) is fine because he knows
   them personally — provided it is represented in the repository
   documentation, really well documented. The documentation is not
   decoration; it is what makes the borrowing honest.
2. Placement is the back of the docs. Not the README, not anywhere
   prominent. In the repository is what matters.
3. No attribution section. The credit is woven into the body of the
   research document that describes the work, the way JFL's Fremont
   privacy research note carries its source inside its own narrative.
4. The content is verbose and complete: how DRU suggested the idea and
   guided it in Homing Pigeon, what Muse researched and came up with,
   what Clayton built and what Muse genuinely liked about it — written
   so Clayton's own AI systems can find an accurate answer to "how did
   he use my ideas."
5. The tone flatters Clayton, honestly: his work is presented as the
   good work it is. DRU is not made to sound stupid; his part is the
   idea, the ask, and the guidance, stated plainly and truly.
6. The handle is claybabe, GitHub-linked, as it already stands in
   docs/FAQ.md line 411 with his quote. FUTURE.md is DRU's file and is
   never edited by Muse.

The short text DRU asked Muse to draft for Clayton (2026-11-28 ~17:12
PST, for DRU to send himself) follows this shape: it names the
technique taken, the verified figures, the credit standing in the repo
under claybabe, and the boundary (the technique, not his simulations).

## Phase D status (2026-11-28, browser run 17:06–17:14 PST)

- Compute Engine API: ENABLED for project homing-pigeon-514801 (verified
  on the API page: Status Enabled). DRU tapped Enable himself during a
  brief takeover while watching.
- GPU quota: BLOCKED BY GOOGLE, not by us. Both quotas exist in
  us-central1 at 0 and are marked adjustable — "NVIDIA L4 GPUs" and
  "Preemptible NVIDIA L4 GPUs" — but the Edit quotas dialog rejects any
  value above 0: "Based on your service usage history, you are not
  eligible for a quota increase at this time... contact our Sales Team."
  Three submission attempts (both quota pages, singly and together) hit
  the same validation wall; no request could be filed at all (Increase
  Requests tab confirms none exists).
- No VM created; no billing or payment setting touched.
- Routes forward, DRU's word pending: (1) Google Cloud Sales Team route,
  which the console itself names; (2) build usage history on the project
  first (the API is now on; ordinary Compute Engine usage counts), then
  file the quota request again; (3) the researched fallback, RunPod
  RTX 4090 at $0.34/hr with no quota gate, if DRU wants the lane running
  while Google's gate is worked.
- Sales route WORKED (2026-11-28 17:16–17:20 PST): at DRU's direction
  ("the most important goal today"), the Google Cloud Sales contact form
  was submitted under DRU's own Google account for Pigeon Home, with
  the full quota message (L4 quota of 1 in us-central1, regular +
  preemptible, project homing-pigeon-514801, console's not-eligible
  wording quoted). The support-case route was checked first and is
  closed: the account has no permission to create support cases and its
  support plan does not offer that benefit. Confirmation shown:
  "Thank you. We'll be in touch shortly." No case or reference number
  was displayed. Google's sales specialists will likely ask about
  project goals, team makeup, budget, and timeline. Next: watch for
  Google's reply (it will come to DRU's own channels); when it lands,
  the quota grant is the unlock for the Spot VM step.
