# Build watch ladder aggregated reading supposition, 2026-12-09

## The failure

Main build 48383451274 (2026-12-09), on the release 4.1.46.6 head, failed
one check on the Windows runner: test-windows (1), shard 10,
TheGateOnTheLadder.test_the_ladder_finds_f14_with_nobody_pointing_at_it,
at the final assertion,
self.assertGreater(reading_cpu(was), reading_cpu(now)), with
both readings at exactly 1.0. The sibling Windows shard
passed. This is the first recorded failure of the CPU form
of this assertion; the same assertion failed in its wall
form on 2026-12-03 and 2026-12-05, both times at exactly
1.0, and the 2026-12-05 fix moved the assertion onto the
CPU reading without changing the figures underneath it.

## Supposition, stated before the measurement

The rows that reading_cpu consumes still carry per step CPU
figures from inside_the_gate: one arrival, best of 3. On the
Windows runner the process CPU clock's readings land on a
grid of 1/64 of a second, and the reading_cpu floor of
0.003 seconds is about a fifth of one tick, so the kept rows
can be a few ticks each. A ratio of small whole tick counts
is a ratio of small whole numbers, and a large family of
those is exactly 1.0; the median of the last 5 such ratios
needs only its middle value to be one of those for the
reading to land on exactly 1.0, for either climb,
independently. Two independently coarsened medians tying at
1.0 is the expected occasional outcome of that measurement,
not a change in the work: in the failing run every earlier
assertion in the same test passed, including the aggregated
fixed step decision that the old patterns do more than 10
times the plain side's work above one arrival's fixed cost.

If that is right, resting the was and now climbs' per step
CPU figures on aggregated_cpu, through gate_cpu_aggregated
at a modest floor of 0.25 seconds, makes each cpu_ratio a
ratio of batch averaged figures whose grid error is about
one tick per batch instead of one tick per few tick step,
and the readings stand apart the way they did in the local
measurement of 2026-12-05 (old about 1.45 to 1.60, now
about 0.87 to 0.91), with the aggregated climbs still
affordable in CI time. The median, the strict greater
than, the reading_cpu floor and every threshold stay
unchanged. If the aggregated readings tie, come back None,
or the climbs prove too slow, this page will say so
instead of landing the fix, and the fallback is a 2 of 3
majority over repeated climbs, used only on that measured
evidence.

## Measurement

Measured on this machine on 2026-12-09. Aggregating every
step of a climb end to end proved too slow for the small
steps: the current patterns' climb alone took 69.1 seconds
aggregated that way, its per step figures running from
0.0027 seconds at the first steps to 0.0553 at step 24,
with the small steps' batches running up to the repeat cap
of aggregated_cpu. That is the measured evidence for
scoping the aggregation, not for the majority fallback:
reading_cpu keeps only the last up to 5 cpu ratios of a
climb, and those steps are the large last ones, whose per
arrival figures aggregate in a few repeats each. The fix
as landed therefore re-reads aggregated, at the same 0.25
second floor, only the rows the reading can consume: the
last 10 steps of each of the was and now climbs, plus the
2 steps before them that their ratios divide by, with the
ratios of the last 10 steps recomputed from the aggregated
figures. The full test then ran 5 times in a row on this
machine and passed every time, and the readings the
re-read produces stand in the fix lane's record.

## Conclusions

The supposition holds in its scoped form. The final
assertion of
TheGateOnTheLadder.test_the_ladder_finds_f14_with_nobody_pointing_at_it
now rests on aggregated per step CPU figures for every
ratio reading_cpu can keep, through the new
reading_rows_aggregated helper in the same file, pinned by
a deterministic test of its own. No threshold changed, the
strict greater than stands, the median and the reading_cpu
floor are unchanged, and no production code changed. The
2 of 3 majority fallback was not used: the aggregated
measurement itself stands apart, and only its end to end
cost needed scoping, on the evidence above.
