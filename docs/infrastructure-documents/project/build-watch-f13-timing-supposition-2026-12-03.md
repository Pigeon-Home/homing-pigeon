# Build watch F13 timing supposition, 2026-12-03

Written before the measurement, per the supposition first rule.

## What failed

Build run 47127531654 on the 4.0.38.29 release landing (2026-12-03) failed in one
place only: test-windows (1), shard 10,
test_f13_the_gate_s_time_grows_no_faster_than_the_message in
runner/tests/test_v4_before_the_mac.py. The assertion read
spent[1000000] = 0.976 seconds against a bound of
20 * spent[50000] + 0.5 = 0.802 seconds, so spent[50000] was about
0.0151 seconds. test-macos was cancelled after the Windows failure;
every other job passed. The release commit changed only documents
and version strings in 7 files and touched neither this test nor the
code it exercises.

## Supposition

The failure is a single shot wall clock measurement on a loaded
Windows runner, not a return of the quadratic decoder growth the
test guards against. Under that square, 20 times the subject would
take about 400 times the baseline, roughly 6.0 seconds on these
numbers (8.55 seconds in the test's own comment), and the observed
0.976 seconds is nowhere near it. Argon's diagnosis agrees: flaky
and environment induced, no production code change warranted, and
the concrete fix is test hardening, widening the fixed grace in the
bound from 0.5 seconds to 1.5 seconds. That bound, 1.80 seconds on
the failed run's numbers, still sits more than 4 times below the
quadratic failure mode, so the test keeps proving linear against
quadratic growth.

The measurement that settles it: run the F13 timing test on this
machine several times in a row before the change and record the two
spent values and the bound each time; the large subject time is
expected to land far under both the old bound's quadratic distance
and the widened bound, with the small subject baseline small enough
that a sub second scheduling pause on the large run alone can cross
the old bound. After the change, the same runs pass, and test_core,
test_regression_guard and test_regression_guard_verdicts are
expected to be unaffected, because a test file is not part of the
recorded core figures.

## Conclusions

The supposition held, and the flake reproduced off the Windows
runner. Before the change, the F13 timing test ran 8 times on this
machine and failed once under the old bound, passing the other 7.
The growth itself is not quadratic on any observed run; every
observed large subject time sits near a second, far under the
roughly 6 second figure the square predicts on the failed run's
baseline.

The fix is the one Argon named: the fixed grace in the bound rose
from 0.5 seconds to 1.5 seconds, with the comment in the test
recording why. No production code changed. After the change the
timing test passed 10 times in a row, the full
test_v4_before_the_mac module passed (34 tests), and test_core,
test_regression_guard and test_regression_guard_verdicts passed in
full (85 tests), so the recorded core figures are unaffected, as
supposed. One gate did fire during the proof: the doc version rot
check named the first writing of this file for carrying the current
version on an undated line, and the line now carries its date. The
changed test and these runs are the proof of work for this landing.
