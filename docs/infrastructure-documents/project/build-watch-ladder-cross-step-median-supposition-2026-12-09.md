# Build watch ladder cross step median supposition, 2026-12-09

## The failure

Gate build 48427258549 (2026-12-09), on the release 4.1.46.8
head, failed one check on the Windows runner: test-windows
(1), shard 10,
TheLadderWorkOnTheCpuClock.test_the_old_patterns_do_more_than_ten_times_the_work_at_fixed_steps,
at its closing assertion. The per assertion counts were
{'10 times at step 20': 3, '10 times at step 21': 3,
'total 10 times at step 21': 3, 'cross step product': 0}
against shared small figures (base, plain) of
(0.02490234375, {20: 0.02783203125, 21: 0.0355224609375}).
The three 10 times checks passed in every round; only the
cross step product failed, in every round at once, because
the small figures it rests on are read once and shared by
all three rounds. The plain nets the product rests on were
0.0029296875 seconds at step 20 and 0.0106201171875 at step
21, a plain net growth of about 3.63, against old net
growth of about 2.45 to 3.36 in the three rounds. In the
same build the test passed on Linux and on macOS, and it
passed on Windows in the builds before and after this one,
including the build of the aggregated reading fix of the
same day, whose own climb test passed in this very shard.
This is the failure mode the test's own comments record
twice for 2026-12-03: the cross step product rests on the
plain nets, the plain nets are a handful of clock ticks
above the baseline on the Windows runner's 1/64 second
grid, and one poisoned shared read fails every round at
once (run 47274630248 on macOS read the same 0 of 3).

## Supposition, stated before the measurement

The claim the cross step product makes is true with room
to spare. Measured on this machine before any change (see
the measurement section): the plain nets grow by about
1.53 to 1.63 from step 20 to step 21, in line with the
size growth of 1.618 itself, and the old nets grow by
about 2.0 to 2.2, in line with the square law. What failed
on the Windows runner is not the claim and not the old
side, which is re-read in each of the three rounds and
voted per assertion; it is the one shared small figure
read, taken once, that every round's cross step product
rests on. A single interleaved measurement at a 3 second
floor is one sample of a loaded runner's state: whatever
that window does to the plain nets, all three rounds
inherit, and the per assertion vote cannot outvote a
figure it shares.

If that is right, taking the shared small figures as the
median of three interleaved measurements, each at the
standing 3 second floor, removes the single sample from
the decision: one poisoned window moves at most one of
the three reads of each figure, and the median of three
stands on the two that agree. The median is the reading
this file already trusts (reading_cpu is a median of
ratios), and a vote over repeated measurements is the
paired rounds cure of 2026-12-03 applied to the one
figure family that never got it. Every figure, every
check and every threshold stays exactly as it stands:
the old patterns must still do more than 10 times the
work at each step, and the cross step product must still
hold, on figures that can still fail it if the plain
side ever truly outgrows the old side. If the median
read does not stand apart in local measurement, or the
test does not pass on the hardened figures, this page
will say so instead of landing the fix.

## Measurement

Measured on this machine on 2026-12-09, before the change:
three interleaved reads of the small figures read plain
net growth of 1.533, 1.553 and 1.626 from step 20 to step
21 (nets of about 0.0055 and 0.0085 seconds on this
machine's finer clock), against the size growth of 1.618,
and two reads of the old figures read old net growth of
about 2.16 and 2.01, against the square law's 2.618 for
totals that still carry the fixed cost. The claim stands
apart locally by a factor of about 1.3 in growth, and no
local read came near the failing run's plain growth of
about 3.63: the failure is in the shared read, not in the
claim. After the change, the fixed steps test passed on
this machine (257.5 seconds, most of it the 3 median
reads of the small figures at the standing 3 second
floor), the new deterministic pin of the median passed,
and the aggregated clock pins, the work above the
baseline pins and the reading_cpu pins passed with it
(16 tests), as did the core shape tests (40 tests).

## Conclusions

The supposition holds. The shared small figures of
TheLadderWorkOnTheCpuClock.test_the_old_patterns_do_more_than_ten_times_the_work_at_fixed_steps
now stand on the median of 3 interleaved measurements at
the standing 3 second floor, through the hardened
small_figures_interleaved in the same file, pinned by a
deterministic test of its own in which a poisoned middle
read cannot move the figures. Every check and every
threshold is unchanged: the 10 times checks and the
cross step product itself stand exactly as they stood,
on figures a single measurement window can no longer
poison for all 3 rounds at once. No production code
changed.
