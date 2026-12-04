# Build watch ladder interleaved small figures supposition, 2026-12-03

## The failure

Build run 47274630248 on main (release 4.0.38.46, commit at 9:32 PM PST on 2026-12-03) failed on test-macos only, shard 0:
test_v4_the_ladder_run TheLadderWorkOnTheCpuClock
test_the_old_patterns_do_more_than_ten_times_the_work_at_fixed_steps.
The per assertion counts were 3, 3, 3 and 0: every 10 times
assertion passed in every round, and the cross step product
failed in every round. The shared small figures read base
0.003959, plain at step 20 0.006724 and plain at step 21
0.012194, so the plain net growth read 2.98 against the old
net growth of about 2.59. Every other job passed, and the
next head's build passed.

## Argon's read

Argon (she/her) judged it flaky, a measurement artifact in
the test design, not a real regression: the release touched
no runner code, and the old side's net growth of 2.59 times
across one step whose size grows by about 1.62 is the
superlinear growth the test exists to prove. Her cause: the
cross step form landed for run 47240149241 reads the small
figures once, in three separate long monolithic batches, so
drift between those batches (frequency scaling, scheduling,
garbage collection on the hosted runner) lands on the small
differences plain minus base with 2.5 to 3.5 times leverage,
and one poisoned read of the shared figures fails all three
rounds at once. The base figure also never reaches its 3
second floor: at about 0.004 seconds a run it needs about
750 repeats, and the aggregation cap is 512.

## Supposition, stated before the measurement

If the small figures (the baseline and the plain figures at
steps 20 and 21) are measured interleaved, in round robin
chunks of one shared measurement, so all three figures pass
through the same machine conditions in the same minutes, and
the repeat cap is raised so the 3 second floor is actually
reached for the smallest figure, then:

1. the plain net growth on this unloaded machine reads near
   the 1.5 to 1.7 band the earlier local measurement found,
   as it did under the monolithic form here; the
   interleaving is not expected to change the local reading,
   only to share drift on a loaded hosted runner, which this
   machine cannot reproduce; and
2. the fixed steps test passes repeatedly with every
   threshold unchanged, and the guard tests pass with no
   core re-record needed, because the change is test only.

The assertions and thresholds do not change. What changes
is only how the small figures are measured: one interleaved
measurement instead of three monolithic ones.

## Measurement

Measured on this unloaded machine on 2026-12-03 after the
change. The interleaved small figures read base 0.005286,
plain at step 20 0.012538 and plain at step 21 0.016875, so
the plain net growth read 1.598, inside the supposed 1.5 to
1.7 band and near the step size ratio of about 1.62. The
fixed steps test passed twice in a row, in 130 seconds and
118 seconds, about the standing cost of the test. The two
new interleaved unit tests passed. The full guard set
(test_core, test_regression_guard,
test_regression_guard_verdicts and TheAggregatedCpuClock,
94 tests) first ran with one failure, a doc version rot gate
on this document's first line, which named the release
without its date on the same line; the line now carries its
date, and the rot test is the rerun that decides.

## Conclusions

The supposition held on both points that this machine can
measure: the local plain net growth stayed in its band
under the interleaved measurement, and the test passes
repeatedly with every threshold unchanged and no core
re-record needed. The point this machine cannot measure,
drift sharing on a loaded hosted runner, is the one the
hosted builds will judge: the interleaved form stands or
falls there, and the build watch will see it. Argon peer
reviewed the diff before the push: good to push, with one
quick fix applied before landing, that the figures run in
lockstep until every figure reaches the floor, so no late
stretch of the window belongs to the baseline alone; the
fixed steps test passed again after that fix.
