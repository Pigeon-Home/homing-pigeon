<!-- Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026 -->

# Ergo lane: the standing plan, the budget ruling, and the peer review of 5 December 2026

## The occasion

On 5 December 2026 the conductor directed a full peer review of
the Ergo lane, with this repository as the source of truth for
the review, and directed that the Ergo papers stand in the
repository so the code is the source of truth for Ergo. Argon,
the standing peer review seat, returned her verdict the same
day. This page is that landing. It records the standing plan,
the budget ruling of 4 December 2026 that governs every spend
step, Argon's verdict of 5 December 2026, and the execution
order she requires. The design itself, the context exhaust
assessment, and the hardware arithmetic in full stand on the
page of 3 December 2026 (docs/infrastructure-documents/project/
ergo-context-exhaust-2026-12-03.md), beside the context
ownership page and the boundary diagram page of the same date.
Nothing on this page replaces those pages. This page anchors
what they do not carry: the money ruling, the plan as a
checklist, and the review.

## What Ergo is, in one paragraph

Ergo is a very large open weight model, 1.1 trillion
parameters, released on 1 December 2026 and built for long
horizon agentic work. The project's interest in it is the
context exhaust question: an open weight model of frontier
class that could one day run inside the project's own signed
perimeter would close the inference exhaust gap the page of
3 December 2026 names honestly. The routes to it are two. The
self hosted route puts the weights on machines the project
rents or owns, and the arithmetic below shows what that route
costs in memory. The hire by use route reaches Ergo through a
zero retention API, paying per use, and trades pure self
hosted isolation for a bounded and metered test of what the
model itself can do. The standing plan uses the second route
for Ergo itself and the first route at small scale, for the
baseline below.

## Where the lane stands today

- Money spent on Ergo to date: zero dollars. Every figure in
  this record is a plan figure or a ruling figure, not a spend.
- The design record stands: the page of 3 December 2026, the
  boundary diagram page, and the context ownership page, all
  in this drawer.
- No Ergo execution step has run. Step 1 of the plan below,
  which costs nothing, has not run either. That fact is the
  subject of the review recorded further down this page.
- The project's GPU lane is fully committed to the version 3
  counting run: 13 rented single GPU boxes, about 614 dollars
  of credit standing in the account, a burn of about 2.65
  dollars per hour, and the count at 17,847,553 of 17,943,534
  tokens on 5 December 2026, about 96,000 tokens short of the
  finish figure. The counting run and the Ergo lane share one
  lane of attention and one pool of credit, and the order in
  this record exists because of that.

## The budget ruling of 4 December 2026

Argon reviewed the Ergo budget on 4 December 2026 and found a
major flaw in the plan as first framed: a notional 1,000
dollars had been treated as a sum to be spent. Her arithmetic
against it stands. Self hosting Ergo takes roughly 30 single
GPU boxes of the class this project rents, or 8 data centre
cards, and a week of that cluster costs more than the whole
notional budget, while the download of the weights alone
burns hundreds of dollars before the model answers a first
prompt. Her ruling, adopted as the standing plan:

- 100 dollars upfront, split in two: 50 dollars of rented GPU
  credit, and 50 dollars to the zero retention hire by use
  route for Ergo itself.
- 150 dollars held back as a gated self host burst reserve,
  released only on the evidence of the first steps.
- 750 dollars unspent.
- Step 1 costs nothing: baseline and memory work at zero new
  spend on the rented box the project already holds.

## The standing plan

1. Baseline first. A 32B class open weight model runs locally
   on the existing GPU lane, wired into the relay as a local
   seat on the design the page of 3 December 2026 specifies,
   and the harness memory work is instrumented against it.
   This step proves the harness at a scale the fleet can hold,
   and it costs no new money.
2. Ergo itself is reached through the hire by use route, zero
   retention, for the brain test the page of 3 December 2026
   describes: the same hard prompts through the local baseline
   and through Ergo, compared honestly.
3. No hardware is bought on the strength of the vision alone.
   The conductor's standing offer, to buy a system with
   effectively unlimited memory if the work needs it, is heard
   and recorded here, not ignored. The ruling on it is that
   the baseline and the hire by use test come first, because
   they are the blueprint test that proves what memory and
   what bandwidth his money should buy.
4. Every spend step waits at the money gate at the foot of
   this page. A general word from the conductor authorizes
   research and preparation. It never authorizes a charge.

## Argon's peer review of 5 December 2026

The conductor asked whether the Ergo ball was dropped over
about three days, while the operational focus went to the
counting run. Argon's verdict, in her three senses:

- Plan failure: no. The plan of 4 December 2026 remains sound
  and intact. No money was wasted, and the spend gate held
  firm exactly as ruled.
- Execution failure: yes, on Step 1, and no, on the gated
  spend. Holding the 100 dollars was strict compliance with
  the gate, because the rested and clean greenlight the ruling
  requires had not been given. But Step 1 required no
  greenlight and no money, and failing to advance a zero spend
  step, or to land the Ergo plan in this repository, across
  three days is an execution failure.
- Attention failure: yes, and this is the primary fault. The
  counting run, its hourly monitoring, and its monitor
  restarts consumed the whole of the operational bandwidth.
  No cadence and no owner was assigned to Ergo, so the lane
  went quiet and the conductor was left with the accurate
  impression that his strategic direction had been set aside
  for counting mechanics.

Her hardware ruling stands unchanged from 4 December 2026.
At 4 bit quantization the Ergo weights alone need about
630 GB of high bandwidth memory, and running inference safely
wants 768 GB to 1 TB of unified memory or VRAM once the KV
cache, the activations, and the harness context are counted.
The 13 rented boxes cannot serve a single model of that size
across commodity interconnects, and scaling rented capacity
to reach it would evaporate the standing credit in hours to
days, with much of the time lost to moving 630 GB of weights
onto rented disks. Nothing about the counting run nearing its
finish changes that arithmetic.

## The required execution order

Argon approved the recovery sequence with two additions of
her own, the repository landing and the teardown
verification, and the order below is the order she requires:

1. Finish and reconcile the count. Cross the finish figure of
   17,943,534 counted tokens, pull the final logs, and
   reconcile the completion figure in the repository record.
2. Hard teardown, verified. Terminate at least 12 of the 13
   rented boxes at once. At most one box stays standing, and
   only if it is the box Step 1 will run on. Verify in the
   billing view that the hourly burn has dropped from about
   2.65 dollars per hour to the single box level.
3. Anchor Ergo in the repository. This page is that step: the
   standing plan, the budget ruling, and the execution
   checklist standing in the record, so the source of truth
   for Ergo is the code and not working notes.
4. Execute Step 1 at zero new spend. Run the 32B baseline and
   the harness memory instrumentation on the box left
   standing, and land a committed artifact in this repository
   proving the harness works at the 32B scale.
5. Present the 100 dollar gate. Only after steps 1 to 4 are
   closed, and only when the conductor is rested and the
   session is stable, the 100 dollars is put to him once, in
   the money check form below.

## The money check

Before any spend of any kind on this lane, and before any
hardware acquisition, the conductor is shown a four line
money check, in this exact form:

> MONEY CHECK
> Cost now: [the amount]
> Cost per hour: [the amount] per hour, for [the hours] at most
> What it buys: [one short sentence]
> To approve, reply: APPROVE [the amount]

Only that exact reply unlocks the spend. Enthusiasm in
conversation, however warm, authorizes research and
preparation only. The instrument protects both sides of the
gate: the conductor's authority over his own money, and the
record against a charge nobody cleanly approved.

## The open reconciliation

One item from the review stands open on the record. An Ergo
referencing draft from Argon's seat on 5 December 2026 was
flagged on arrival under the project's flag protocol, and the
reply that followed it drifted into a soft generic register,
so the substance of that draft was never reconciled. To close
it, Argon requires four things in a later package, after the
counting run teardown: the exact flagged draft, the specific
flag citation with the lines that tripped it, the list of
technical questions from that package that went unanswered,
and a repository anchor reference for where the reconciled
ruling will be logged. This page is named as that anchor. The
item stays open until those four things are supplied and she
answers them line by line.

## The decision state

- Zero dollars spent on Ergo. That stands.
- The standing plan is the budget ruling of 4 December 2026
  and the execution order above, in that order, with no step
  skipped and no step run out of turn.
- No big memory system is bought yet. The conductor's offer
  stands on this page, heard and recorded, and the baseline
  steps are what will price it honestly.
- The lane has an owner again as of this landing: the record
  itself. Any future session that asks where Ergo stands is
  answered from this page and the page of 3 December 2026,
  and any change to the plan lands here first.
