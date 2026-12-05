# Build watch gate CPU reading supposition, 2026-12-05

## The failure

Build run 47566694937, on the dependabot merge head of
2026-12-05 (coverage 7.17.5 to 7.18.0 in /.github, no runner
code and no test logic), failed one check on the Windows
runner: test-windows (2), shard 3,
TheGateOnTheLadder.test_the_ladder_finds_f14_with_nobody_pointing_at_it,
at the final assertion, self.assertGreater(reading(was),
reading(now)), with both readings at exactly 1.0. The shard
was heavily loaded (slowest tests 243 and 230 seconds; 153
tests in 574 seconds). This is the second failure of this
exact assertion: the first was run 47252266338 on 2026-12-03,
recorded flaky-only with the note that a repeat makes it
chronic. Argon's diagnosis of this run: flaky, ceiling
saturation and clock quantization under heavy CPU contention,
and a test hardening fix is now warranted; her concrete fix
is to assert against the unquantized CPU clock reading
instead of the wall clock reading, keeping the strict
greater-than and what the test proves unchanged.

## Supposition, stated before the measurement

The three climbs in this test already run on the process CPU
clock (budget=0.5, clock="cpu"), so every row carries both a
wall ratio and a CPU ratio. The final assertion is the one
place that still reads the wall ratio: reading() medians the
rows' wall ratios, and under load the waiting inflates both
climbs' wall times toward the same proportion, squeezing
both wall readings to 1.0 and erasing the difference the
assertion exists to see. reading_cpu(), standing in the same
file and pinned by its own tests (it follows the CPU ratios
when the wall ratios collapse, and it keeps the same doors
and floor as reading()), medians the CPU ratios, which
waiting does not enter.

If that is right, the CPU readings of the same two climbs
stand clearly apart on an ordinary machine and under load:
reading_cpu(was) well above reading_cpu(now), with
reading_cpu(now) near the wall reading's usual range, and
neither of them None. The measurement below runs the two
climbs exactly as the test runs them, several times, and
reports both readings each time. If the CPU readings stand
apart every time, the fix lands as stated: the final
assertion reads reading_cpu on both sides, thresholds and
the claim unchanged, and the earlier wall reading bar on the
now climb (reading(now) under 1.35) stands as it was, since
a squeezed wall reading only makes that bar easier, never
harder. If the CPU readings tie or come back None, this page
will say so instead of landing the fix.

## Measurement

Measured on this machine on 2026-12-05, running the two
climbs exactly as the test runs them (old patterns and
current patterns, budget 0.5 on the CPU clock), 3 times.
The wall and CPU readings coincided in every run on this
machine, as they should when the climbs are not squeezed:
run 1, wall and CPU both, old 1.45 against now 0.87;
run 2, old 1.60 against now 0.88; run 3, old 1.49 against
now 0.91. The CPU reading was never None and never tied:
the old patterns stand above the current patterns by about
0.6 in every run, a wide margin against the exact 1.0 tie
the wall reading produced on the loaded Windows shards.

## Conclusions

The supposition holds. The fix landed as stated: the final
assertion of
TheGateOnTheLadder.test_the_ladder_finds_f14_with_nobody_pointing_at_it
now compares reading_cpu(was) against reading_cpu(now),
with a comment in the test naming both failed runs and why.
No threshold changed, the strict greater-than stands, and
the earlier wall reading bar (reading(now) under 1.35) is
untouched. No production code changed.
