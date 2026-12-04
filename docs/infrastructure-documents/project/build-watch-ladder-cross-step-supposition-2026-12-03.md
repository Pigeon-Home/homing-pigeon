# Build watch ladder cross step supposition, 2026-12-03

## The failure

Build run 47240149241, on the release 4.0.38.37 head of 2026-12-03, failed
the fixed steps test in its paired rounds form on the Windows
runner: only 1 of the 3 paired rounds passed, line 1320. The
10 times figures pass by a wide margin in every round (old
0.83 to 0.89 at step 20 and 1.61 to 2.25 at step 21, against
plain 0.023 to 0.028 and a baseline of about 0.020). The
sub check that trips rounds 2 and 3 is the cross step product,
(old 21 minus base) times (plain 20 minus base) greater than
(old 20 minus base) times (plain 21 minus base). That product
compares two growth ratios built from the plain nets, and the
plain nets in the failed run are 0.0024 to 0.0083 seconds:
5 to 17 units of the finest grid the aggregated readings
showed, where one unit is about 0.00049 seconds.

## Supposition, stated before the measurement

The cross step product is a ratio of ratios whose small side
is a difference of two aggregated figures, each carrying
about one clock tick of error for its whole batch. At the
standing aggregation floor of 0.5 seconds the plain batch is
about 22 arrivals, so one tick of the batch is about 0.0007
seconds per arrival, against a plain net of about 0.003 at
step 20: an error of about a quarter of the figure itself.
The plain net growth from step 20 to step 21 therefore reads
with an error of about a third, and the cross step product,
which must beat that growth with the old net growth, is a
coin flip whenever the old side dips at all. That is the
shape of the failed run: round 1 passed the product by about
3 percent, rounds 2 and 3 lost it, while every 10 times
figure passed by more than 25 times.

If that is right, two changes remove the flip without
touching any threshold. First, read the small figures (the
baseline and the two plain figures) at a higher aggregation
floor in this test only, so the batch tick is a small part
of the net: at a floor of 3 seconds the plain batch is about
130 arrivals and the per arrival tick error falls to about
0.00012 seconds, about 4 percent of the step 20 net. The old
figures, which stand at about a second per arrival, keep the
standing floor. Second, evaluate each assertion across the
rounds instead of the conjunction inside each round, and
record which assertion failed in the failure message: the
majority then absorbs a loaded round per assertion, which is
the failure Argon named in her diagnosis of this run, where
rounds 2 and 3 tripped for different sub reasons. The
thresholds, 10 times included, and the cross step product
itself stand exactly as they were.

The measurement below reads the figures on this machine at
both floors, several rounds each, and reports the plain net
growth and the old net growth at each floor. If the high
floor plain net growth settles well under the old net
growth, the supposition holds and the fix lands as stated.
If it settles near the old net growth, the cross step
assertion itself is unsound at these steps and this page
will say so instead of landing the fix.

## Measurement

Run locally on 2026-12-03, before the change, on this
machine. At the standing floor of 0.5 seconds, 3 rounds:
plain net growth 1.86, 1.47 and 1.10, against old net growth
2.79, 3.13 and 2.38; the cross step product passed all 3
rounds here, where the baseline is about 0.0028 seconds and
the plain nets are 0.005 to 0.010, a far larger share of the
figures than on the Windows runner. At a floor of 3 seconds
the plain net growth settled to 1.62, 1.48 and 1.47, near
the size ratio of the two steps (10,946 over 6,765, about
1.62), the linear growth the plain side should show. The
Windows readings of 2.6 to 2.8 for that growth were the
quantization noise the supposition named, not the work.

One cost measurement changed the shape of the fix. Reading
the small figures at the 3 second floor inside all 3 rounds
took 341 seconds for this one test on an unloaded machine:
the arrivals themselves are the cost, not the clock. The
fix therefore reads the small figures once at the 3 second
floor (the stable side of the measurement) and reads the
old figures, about a second per arrival at the standing
floor, in 3 rounds against them. In that form the test
took 109 seconds and passed. One gate fired during the
full proof run: doc version rot named this page's release
line, which carried the current version with no date on the
line; the line now carries its ISO date and the rot test
passes on the rerun. The rest of the proof run (the whole
TheLadderWorkOnTheCpuClock class with test_core,
test_regression_guard and test_regression_guard_verdicts,
90 tests) passed with that one exception, and the guard
rerun after the date fix is the landing proof recorded in
the build watch log.

## Conclusions

The supposition held. The plain net growth at a floor that
makes the batch tick a small part of the net settles near
the linear size ratio, well under the old net growth, so
the cross step product has a real margin once its small
side is measured at that floor. The landed form: baseline
and plain figures once at a 3 second aggregation floor, old
figures in 3 rounds at the standing floor, each assertion
voted on its own at 2 of 3 or better, the failure message
naming the count per assertion, and every threshold
unchanged. Argon diagnosed this failure before the fix
(flaky, measurement granularity, the per round conjunction
hiding which sub check tripped) and peer reviewed the diff
before the push.
