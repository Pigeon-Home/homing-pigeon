# Build watch ladder cross step unshared supposition, 2026-12-09

## The failure

Gate build 48438753436 (2026-12-09), on the release 4.1.46.9
head, failed one check on the Windows runner: test-windows
(1), shard 10,
TheLadderWorkOnTheCpuClock.test_the_old_patterns_do_more_than_ten_times_the_work_at_fixed_steps,
at its closing assertion. The per assertion counts were
{'10 times at step 20': 3, '10 times at step 21': 3,
'total 10 times at step 21': 3, 'cross step product': 0}
against shared small figures (base, plain) of
(0.0322265625, {20: 0.037760416666666664, 21: 0.046875}).
The three 10 times checks passed in every round; only the
cross step product failed, in every round at once. The
plain nets the product rests on were about 0.0055 seconds
at step 20 and about 0.0146 at step 21, a plain net growth
of about 2.65, against old net growth of about 2.14 to
2.51 in the three rounds. In the same build the test
passed on Linux and on macOS. This is the second release
gate of the day blocked by this one check: gate build
48427258549 (release 4.1.46.8) failed with the same
signature, plain net growth about 3.63, before the median
hardening below landed.

The small figures in the failing head are already the
median of 3 interleaved measurements (landed the same day
in response to the first failure; see
build-watch-ladder-cross-step-median-supposition-2026-12-09.md).
The median hardened the one shared sample; it did not
remove the sharing. The figures every round's cross step
product rests on are still read once, outside the rounds,
so a measurement window that skews the plain side the
same way across the interleaved reads still lands on all
3 rounds at once, and the per assertion vote cannot
outvote a figure it shares.

## Supposition, stated before the measurement

The claim the cross step product makes is true with room
to spare, on the same evidence the earlier pages record:
the plain nets grow near the size growth of 1.618 and the
old nets grow near the square law, and in every failing
run the old patterns' absolute work stood at roughly 80
to 270 times the plain nets. What fails is not the claim
and not the old side, which is re-read in each of the 3
rounds and voted per assertion; it is the sharing of the
small figures across the rounds.

If that is right, un-sharing the small figures removes
the single point of failure: each round reads its own
small figures in one interleaved measurement at the
standing 3 second floor, computes all 4 of its checks
from that round's own figures (its own baseline, its own
plain figures, its own old figures), and the standing per
assertion vote of at least 2 of 3 decides each check, the
cross step product included, exactly as it decides the
other three. One poisoned measurement window then fails
at most one round instead of all three. The total number
of interleaved small figure reads is unchanged: 3 reads
stood behind the shared median, and 3 reads, one per
round, stand behind the un-shared form.

Every check and every threshold stays exactly as it
stands: the three 10 times checks, the cross step product
itself, the 3 second floor, and the 2 of 3 per assertion
vote are unchanged, and the cross step product can still
fail if the plain side ever truly outgrows the old side
in at least 2 of the 3 rounds. If the per round reads do
not stand apart in local measurement, or the test does
not pass on the un-shared figures, this page will say so
instead of landing the fix.

## Measurement

Measured on this machine on 2026-12-09, before the
change: three independent interleaved reads of the small
figures read plain net growth of 1.486, 1.572 and 1.497
from step 20 to step 21 (base about 0.0032 seconds, nets
of about 0.0055 and 0.0082 seconds on this machine's
finer clock), against the size growth of 1.618, and two
reads of the old figures read old net growth of about
2.95 and 2.64, against the square law's 2.618 for totals
that still carry the fixed cost. The claim stands apart
locally by a factor of about 1.8 in growth, and no local
read came near the failing run's plain growth of about
2.65: the failure is in the sharing, not in the claim.
After the change, the fixed steps test passed on this
machine (268.0 seconds, in line with the median form's
257.5 seconds, as the supposition's unchanged read count
expects), the two new deterministic pins passed, and the
aggregated clock pins, the work above the baseline pins
and the reading_cpu pins passed with them (15 tests), as
did the core shape tests (40 tests).

## Conclusions

The supposition holds. The small figures of
TheLadderWorkOnTheCpuClock.test_the_old_patterns_do_more_than_ten_times_the_work_at_fixed_steps
are now read per round, one interleaved measurement at
the standing 3 second floor for each of the 3 rounds,
each round computes its 4 checks from its own baseline,
plain and old figures, and the standing per assertion
vote of at least 2 of 3 decides the cross step product
like the other three checks, pinned by a deterministic
test of its own in which a poisoned middle round fails
only its own cross step product and the vote carries the
test. Every check and every threshold is unchanged: the
10 times checks, the cross step product itself, the 3
second floor and the 2 of 3 vote stand exactly as they
stood, and the cross step product can still fail if the
plain side ever truly outgrows the old side in at least
2 of the 3 rounds. No production code changed.
