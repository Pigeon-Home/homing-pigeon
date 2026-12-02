# The ladder CPU decision on a quantized clock: supposition

Written 2026-12-02, before the measurement below was run. The
conclusions section is appended after the measurement, in this
same place, and the change the numbers support follows it.

## What stands

Release 4.0.38.17 is in flight (2026-12-02) and its gate has
failed 3 times in a row on one job only, test-windows (2),
on one test only:
test_the_ladder_finds_f14_with_nobody_pointing_at_it in
runner/tests/test_v4_the_ladder_run.py. Every other leg is
green on the same head: the Linux test leg, the macOS test
leg, test-windows (1) and the typecheck. No runner code and
no ladder code changed in the range since the published
4.0.38.15.

The failing assertion is the 10 times decision at fixed step
19. The old reader patterns must have done more than 10 times
the process CPU work of a plain script of the same size,
4,181 bytes, through the whole gate. The 3 failures read:

1. On the 4.0.38.16 head, at step 19, with different values.
2. On the 4.0.38.17 head (2026-12-02): 0.46875 not greater
   than 0.46875, the ratio exactly at the bar of 10.
3. On the rerun of that job: 0.40625 not greater than
   0.46875, a ratio of about 8.7 where the bar is 10.

The supposition of 2026-11-25, which stands in
ladder-timing-supposition-2026-11-25.md in this same drawer,
moved this decision from the wall clock to the process CPU
clock and to fixed steps, and its conclusions recorded the
CPU ratio through the gate at step 19 as 45.0, measured on
this project's own machine. The decision itself was not
changed: the bar stayed at 10, and the intent stayed that
the ladder genuinely finds F14 with nobody pointing at it.

## How the number is made today

inside_the_gate times 3 arrivals of one mail at the real
gate and keeps, for the CPU clock, the smallest of the 3
process CPU readings. The gate test takes the old side from
one such best of 3 figure at each of steps 19 and 20, and
the plain side from the plain climb's own rows, which carry
the same best of 3 figure. The family
TheLadderWorkOnTheCpuClock takes both sides the same way.
One number on each side, each the minimum of 3 readings of
one arrival, decides a bar of 10.

## The supposition

Every value in the 3 failures is a whole multiple of
0.015625, which is 1/64 of a second. On the Windows runner
the process CPU clock lands on that grid: its readings are
quantized, and one tick is 0.015625 seconds. Read on that
grid, the rerun failure says the old side measured 26 ticks
(0.40625) and the plain side measured 3 ticks (0.046875),
and 10 times 3 ticks is 30 ticks, above the 26 the old side
showed. The first 4.0.38.17 failure (2026-12-02) is the
same shape one tick over: the old side at 30 ticks against
a bar of 30.

The plain script's true work at step 19 is small, a few
ticks at most. A single quantized reading of a few ticks
carries an error of up to a tick or more, and the minimum
of 3 such readings does not remove that error: it picks the
luckiest rounding, and the rounding grid is coarse beside
the quantity. One extra tick on a true 2 tick plain side
inflates its measured work by half and cuts the ratio by a
third, from 13 to about 8.7, which is exactly the shape the
rerun shows. The old side, at about 26 ticks, carries the
same absolute error at about a thirteenth of the relative
size. So the ratio of 2 single quantized readings can land
on either side of 10 while the underlying work ratio, 45.0
when it was measured on a fine grained clock in 2025-11,
stands far above the bar. The defect is in the measurement
method, not in the ladder code and not in the bar: the bar
of 10 is the claim, and the claim is about work, and work
this small cannot be read off one arrival on a clock whose
tick is a third of the smaller side.

The supposition is testable without a Windows machine. A
model clock that rounds cumulative CPU time down to a grid
of 1/64 of a second, fed true per arrival work in the
ranges the failures imply (the plain side between 0.02 and
0.035 seconds, the old side between 0.35 and 0.45 seconds),
will produce single reading ratios that straddle 10,
including the exact failure pair of 26 ticks against 3
ticks. And on this project's own machine, summing the CPU
time of many arrivals of the same mail and dividing by the
count of arrivals will give a per arrival figure whose
quantization error is bounded by about 1 tick over the
whole sum, not 1 tick over one arrival: with the sum held
above a floor of many ticks, the ratio of the 2 aggregated
figures will stand well above 10, near the 45.0 recorded in
2025-11 at step 19, and the single reading ratio computed
beside it on the same arrivals will be the noisier figure.

## The decision rule, stated before the measurement

If the model clock reproduces the failure shape from true
ratios well above 10, and the aggregated measurement on
this machine holds the ratio well above 10 at steps 19 and
20, the fix the numbers support is to rest the 10 times
decision, in both places it is taken, on CPU time aggregated
over repeated arrivals of the same mail: arrivals repeat
until their summed CPU time passes a floor well above one
tick, and the per arrival figure is the sum divided by the
count. The bar stays at 10. The test's intent is unchanged:
the ladder must still genuinely find F14 with nobody
pointing at it, and every other assertion in the test,
including the climbs, the stopping of the old patterns and
the proportion readings, stands as it stood. The aggregated
figure also replaces the best of 3 figure inside the family
that pins this decision, including its shape read, for the
same reason.

If the aggregated ratio also lands near 10, this supposition
is wrong, no such change is made, and the hunt moves to the
counts the gate itself reports, as the 2025-11 supposition
provided for its own failure.

What this does not claim: a local pass on a fine grained
clock does not prove the hosted Windows leg. The hosted
verdict is owed by the next gate run on the changed head,
and it is that run, not this page, that clears the release.

## Conclusions, appended 2026-12-02 after the measurement

The model clock reproduced the failure shape. A clock that
rounds cumulative CPU time down to a grid of 1/64 of a
second, fed an old side whose true cost is 26.5 ticks and a
plain side whose true cost is 2.5 ticks, reports single
readings of exactly 26 ticks and 3 ticks for the starting
phases the failures imply: the rerun pair, 0.40625 against
a bar of 0.46875, from a true ratio of 10.6. Fed an old
side of 29.5 true ticks it reports exactly 30 ticks
against the same 3 tick plain side: the first failure pair,
0.46875 not greater than 0.46875, from a true ratio of 11.8.
Across every tenth of a tick of starting phase the single
reading ratio for the first pair of true costs takes values
on both sides of the bar of 10, while the aggregated ratio
stays on the true side at every phase. The model family
that pins this stands in runner/tests/test_v4_the_ladder_run.py
as TheAggregatedCpuClock, with the tick counts at and
around the bar read the same way.

The aggregated measurement on this machine held the ratio
well above 10 at both steps. With arrivals repeated in
batches under one pair of clock readings until the batch
passed a floor of 0.5 seconds of CPU time, the per arrival
figures at step 19 were 0.29341 seconds for the old side
and 0.00645 seconds for the plain side, a ratio of 45.5,
and at step 20 they were 0.72016 and 0.00799, a ratio of
90.1. A first pass over the same steps read 47.8 and 72.5.
The single readings taken beside the second pass read 31.0
and 98.2: the noisier figures, as the supposition said. The
step 19 aggregated ratio stands close to the 45.0 recorded
in 2025-11 on a fine grained clock.

The decision rule therefore fired, and the change the
numbers support is the change that landed with these
conclusions. The 10 times decision now rests, in both
places it is taken, on CPU time aggregated over repeated
arrivals of the same mail: arrivals repeat in batches until
their summed CPU time passes a floor well above one tick,
and the per arrival figure is the batch total divided by
its count of arrivals. The aggregated figure also replaced
the best of 3 figure inside the family that pins this
decision, including its shape read. The bar stays at 10
and the intent is unchanged, and every other assertion in
the gate test stands as it stood.

What stands owed: the hosted verdict. A local pass on a
fine grained clock does not prove the hosted Windows leg,
and nothing in these conclusions claims the gate of
release 4.0.38.17 is green as of 2026-12-02. The next full
gate run on the changed head, with test-windows (2) among
its jobs, is the run that clears or refuses the release.

## Second supposition: the fixed cost of one arrival, written 2026-12-02 after the aggregated fix failed on the hosted Windows leg

The aggregated fix landed (the conclusions above) and the
hosted verdict refused it. On the fixed head, and on the
head before it, test-windows (2) failed on the same pair,
now in their aggregated form:

1. The gate test at step 19: 0.4296875 not greater than
   0.4296875, a ratio of exactly 10 where the bar is more
   than 10.
2. The pinned family at step 19: 0.28125 not greater than
   0.419921875, a ratio of about 6.7.

Aggregation did what the first supposition asked of it:
the figures are no longer single readings, and the plain
side's aggregated figure, about 0.042 seconds, agrees with
its earlier single readings of 3 ticks, 0.046875. What
aggregation cannot remove is a cost that is really there in
every arrival. The supposition of this section is that one
arrival at the gate carries a fixed cost, the same whatever
script the mail carries (a temporary folder made and
removed, the secrets built, the mail handled up to the
script), and that on the Windows runner that fixed cost is
large beside the plain script's own work at step 19, while
the old patterns' work is not raised by the same factor.
A total ratio is then (fixed + old) over (fixed + plain):
with the fixed cost anywhere near the plain side's total,
the total ratio is compressed toward 1 however exactly it
is measured, and at step 19 it lands at 6 to 10 while the
ratio of the script work itself stands far above the bar.

The local figures that motivate this, measured on this
project's own machine before the deciding tests below were
written: one empty arrival costs 0.0032 seconds aggregated,
a plain step 19 arrival 0.0069 and an old patterns step 19
arrival 0.261, so the work above the fixed cost stands at
a ratio of about 70 at step 19, and the totals at steps
20 and 21 stand at ratios of 88 and 148 with the work
above the fixed cost higher still. On the hosted figures
the same decomposition reads: fixed cost near the plain
side's 0.042 total at step 19, the old side's excess
0.24 to 0.39, and at steps 20 and 21 the old side's excess,
which grows with the square, near its local 0.71 and 1.76
while the plain side's excess stays under a tenth of it
under either decomposition of the hosted plain total.

## The decision rule for the second fix, stated before the deciding measurement

If a deterministic model (a grid clock over runs whose
true cost is a fixed part plus a script part) reproduces
the hosted shape, a total ratio at or under the bar at
step 19 from script ratios far above it, and the decision
taken on the work above the fixed cost at steps 20 and 21
agrees with the true script decision across grids, phases,
fixed costs and cost shapes, and if the local aggregated
measurement of the work above the fixed cost at steps 20
and 21 stands well above the bar of 10, then the fix the
numbers support is: rest the 10 times decision, in both
places it is taken, on the work above one arrival's fixed
cost, measured aggregated the same way, at fixed steps
20 and 21, with the bar unchanged at 10, and keep a total
work check at step 21, where the total ratio also stands
clear of the bar under either decomposition above. Step 19
leaves the decision not because the claim is weaker there
but because there the plain side's script work is the same
size as the measurement's fixed cost on the hosted runner,
so no ratio of totals or of excesses at that step can read
the claim cleanly there. The intent is unchanged: the
ladder must still genuinely find F14 with nobody pointing
at it, and the old patterns must still demonstrably do
more than 10 times the work of a plain script of the same
size through the whole gate, now read as the work the
script itself causes through the gate.

If the model or the local measurement refuses this, the
supposition is wrong and the hunt moves on. And as before:
a local pass does not prove the hosted Windows leg. The
hosted verdict on the changed head is the run that clears
or refuses release 4.0.38.17 (2026-12-02).

## Conclusions for the second fix, appended 2026-12-02 after the measurement

The model reproduced the hosted shape and the excess
decision held. On a grid clock whose runs cost a fixed
2.4 ticks plus a script part, a plain script part of
0.3 of a tick and an old script part of 16 ticks (a true
script ratio over 50) give a ratio of totals under 7 at
every phase of the grid: the totals cannot carry the
decision at step 19 at any rounding, which is the shape
of both hosted failures, 10.0 in the gate test and about
6.7 in the pinned family. The family that pins this
stands in runner/tests/test_v4_the_ladder_run.py as
TheWorkAboveTheBaseline: across grids of 1/32, 1/64 and
1/128 of a second, fixed costs of 0, 1, 2.5 and 6 ticks,
phases across the tick, and constant and alternating
script costs at true ratios of 5, 20 and 45, the decision
on the work above the fixed cost agrees with the true
decision on every shape, and at the step 20 and 21 script
sizes it stands above the bar at every phase.

The local aggregated measurement stood well above the
bar. An arrival carrying an empty script cost 0.00322
seconds; at step 20 the old side cost 0.71410 and the
plain side 0.00808, an excess ratio of about 146; at
step 21 they cost 1.76028 and 0.01192, an excess ratio
of about 202 and a ratio of totals of about 148. Both
tests that failed on the hosted leg pass on this machine
with the decision in its new form, and the whole ladder
file passes with them.

The decision rule therefore fired, and the change that
landed with these conclusions rests the 10 times
decision, in both places it is taken, on the work above
one arrival's fixed cost at fixed steps 20 and 21, the
fixed cost read aggregated from an arrival carrying an
empty script, with a total work check at step 21 beside
it. The bar stays at 10 and the intent is unchanged.

What stands owed, again: the hosted verdict. The next
full gate run on the changed head, with test-windows (2)
among its jobs, is the run that clears or refuses the
release.
