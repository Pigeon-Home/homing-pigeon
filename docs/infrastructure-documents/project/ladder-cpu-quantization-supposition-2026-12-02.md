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
