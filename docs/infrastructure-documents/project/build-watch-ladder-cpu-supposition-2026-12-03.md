# Build watch ladder CPU supposition, 2026-12-03

Written before the measurement, per the supposition first rule.

## What failed

Build run 47214438718 on the 4.0.38.33 release landing (2026-12-03)
failed in one place only: test-macos, shard 0,
test_the_old_patterns_do_more_than_ten_times_the_work_at_fixed_steps
in runner/tests/test_v4_the_ladder_run.py, at the cross step growth
assertion. The assertion read 0.005675126879270919 not greater than
0.006618433847021643, a cross ratio of about 8.57 against the
required 10, a miss of about 14 percent. Every other job passed, and
shards 1 and 2 of the same job passed. The release commit changed
only documents and version strings and touched neither this test nor
the code it exercises.

This is the second failure of this exact test and assertion. The
first was build run 47139780261 on test-windows (2026-12-03), read
0.003088712692260742 not greater than 0.003703594207763672, and was
recorded flaky only, with the note that a repeat makes it chronic.

## Supposition

The failure is measurement noise on small differences above the
baseline, not a change in the work law. The cross step assertion
rests on (plain_20 - base) and (plain_21 - base), small differences
of separately measured CPU figures taken one after another, so load
on one figure swings the ratio by the observed 15 percent or so,
on any platform: the first failure was put down to the Windows
clock grid, and this one on macOS, whose process clock is not
coarse, rules that single cause out. Argon's diagnosis agrees: no
regression, but the repeat makes the test chronic, and the concrete
fix is measurement hardening, the minimum of interleaved rounds, so
no one loaded pass decides any figure, with every assertion and the
10 times threshold unchanged.

The measurement that settles it: run the fixed steps test on this
machine several times in a row before the change and record the
pass count; the law itself is expected to hold on most runs, with
the single pass figures close enough to the line that noise can
cross it. After the change, the same runs pass every time, the full
test_v4_the_ladder_run module passes, and test_core,
test_regression_guard and test_regression_guard_verdicts are
expected to be unaffected, because a test file is not part of the
recorded core figures.

## Conclusions

The supposition held. Before the change, the fixed steps test ran
6 times in a row on this machine and passed every time: the flake
does not reproduce on an unloaded machine, which is the shape the
load noise account predicts, since both hosted failures landed on
heavily loaded shards and missed by about a seventh each, once on
Windows and once on macOS.

The fix is the measurement hardening Argon named: the test now
takes three interleaved rounds over the baseline and both steps
and rests each figure on the minimum of its three readings, with
every assertion and the 10 times threshold unchanged, and no
production code changed. After the change the fixed steps test
passed 3 times in a row (84, 86 and 100 seconds, against about 25
seconds a pass before, the price of the three rounds), and the
whole TheLadderWorkOnTheCpuClock class together with test_core,
test_regression_guard and test_regression_guard_verdicts passed
in full (90 tests), so the recorded core figures are unaffected,
as supposed. The changed test and these runs are the proof of
work for this landing.
