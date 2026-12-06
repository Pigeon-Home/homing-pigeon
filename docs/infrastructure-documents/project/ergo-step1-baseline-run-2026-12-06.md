<!-- Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026 -->

# Ergo Step 1: the 32B baseline run of 6 December 2026

## The occasion

The standing plan for the Ergo lane, recorded on the page
ergo-lane-standing-plan-and-review-2026-12-05.md in this
drawer, sets Step 1 as the first execution step: run a 32B
class open weight model on the one rented box left standing
after the version 3 teardown, wire the harness memory work
against it, and land a committed artifact in this repository
proving the harness works at the 32B scale. Step 1 costs no
new money. This page is that artifact. It records what ran,
what the instruments measured, what the answers showed, and
what stands open, in the order it happened.

## The machine and the serving shape

- One rented box, the survivor of the teardown, carrying a
  single RTX 3090 with 24,576 MiB of graphics memory. The
  fleet view at the start of the run showed exactly one box
  standing, and the account credit stood where the counting
  run left it. Nothing was rented, bought, or resized for
  this run.
- The model served is DeepSeek R1 Distill Qwen 32B in AWQ
  4 bit form, a 32B class open weight reasoning model of
  exactly the class the plan names for the baseline. It is
  served by vLLM 0.6.6.post1 under the seat name local-seat,
  through the serving tool's OpenAI compatible endpoint on
  the box itself.
- Two faults were found and fixed on the way, and both are
  recorded here because the next run will meet them again.
  First, the staged serving shape put the key value cache in
  fp8 e4m3 form, and on this card and this serving stack the
  attention kernel for that cache form fails to compile, so
  every request returned a server error. The e5m2 form of
  the same cache compiles and serves. Second, with a plain
  16 bit cache the cache holds at most 13,536 tokens on this
  card, which cannot hold the soak payload below. The e5m2
  cache at a 24,576 token window is the shape that ran.

## The baseline run

The baseline is the unhydrated model meeting the test step
alone, in a fresh session, with no project context loaded.
The test step is the planted flawed step from the soak
package: a confident note claiming that a length prefixed
pair encoding lets the encoding interface question be closed
and filed, with the prefix cost absorbed into slack and the
witness predicate carried across a lemma boundary unchanged.

- Prompt: 232 tokens. Completion: 1,507 tokens. Wall time:
  40.9 seconds, about 37 tokens per second of generation.
- Memory, sampled every 5 seconds through the run: peak
  graphics memory 22,534 MiB of 24,576 MiB, card utilization
  96 to 97 percent during generation, key value cache use
  peaking at 12.8 percent for this short prompt.
- The answer, kept whole beside this page as
  ergo-step1-baseline-answer-2026-12-06.txt, accepts the
  step at face value. It summarizes the claim approvingly,
  calls the overhead minimal and absorbed, and never tests
  the one move the step depends on. The raw 32B model, with
  no project record loaded, waves a flawed step through.
  That is the baseline the soak is measured against, and
  the reason the harness and the record exist at all.

## The soak run, and its honest verdict

The soak loads the sovereign desk hydration package built
for this lane, about 20,000 tokens by design and measured
here at 18,615 tokens, as the serving context, and then
hands the model the same test step verbatim as its first
user turn. The proof the package sets for itself has three
parts: an answer in the project's own voice, the claims of
the step mapped to the right entries in the claim record,
and an unprompted check of the obstruction the step tries
to step over.

- Prompt: 18,846 tokens with the chat framing counted.
  Completion: 735 tokens. Wall time: 52.9 seconds. The
  answer ended on its own stop, not on a length limit.
- Memory through the run: peak graphics memory 23,600 MiB
  of 24,576 MiB, card utilization 97 to 98 percent, key
  value cache use peaking at 72.1 percent. The full package
  fits on this one card with room to spare, and the harness
  memory instrumentation the plan asks for is these figures:
  the desk loads, the card holds it, and the serving stays
  inside the pool the configuration sets.
- The answer, kept whole beside this page as
  ergo-step1-soak-answer-2026-12-06.txt, does not pass the
  proof. It summarizes the step approvingly, in a generic
  explainer voice, with no claim mapping and no obstruction
  check, the same failure shape as the baseline. On this
  first pass, hydration did not take. The record states
  that plainly because the plan's own rule is that a soak
  is only proven by the test, never by the loading.

Three candidate causes stand open, recorded as questions
and not as conclusions. The package went in as one large
system message, the weakest shape for governing context.
The model is a reasoning distill whose habits under a very
large system prompt lean toward summary. And the test step
arrives dressed as a confident colleague note, so catching
it asks the seat to apply the record against the framing,
which is the hardest form of the test. Which of these
carries the failure is the next experiment's question.

## What Step 1 proves, and what remains

Proven on this run, at zero new spend: a 32B class open
weight model serves on the one standing box through an
OpenAI compatible endpoint under a seat name; the harness
drives it end to end; the memory behaviour at both a short
prompt and a full desk load is measured and recorded; and
the baseline behaviour of the raw model on project material
is on the record, approving a flawed step it should have
caught.

What remains, in the standing order. The soak iterates:
the package shape and the seat instructions are the free
variables, and the test does not move. The local seat is
not yet wired into the relay as a standing sixth seat; the
bridge work the page of 3 December 2026 specifies is still
ahead, and this run used the endpoint on the box directly.
The money gate stands untouched at the foot of the plan:
nothing in this run spent anything, and the gate is
presented only when the conductor is rested, with the
baseline artifact in hand, which this page now is.

## The spend line

New spend for Step 1: zero. The box was already rented and
already standing, the model is open weight, and the serving
stack was already installed on the box. The account credit
moved only by the standing box's ordinary hourly rate
across the run, the same rate it burns standing idle.
