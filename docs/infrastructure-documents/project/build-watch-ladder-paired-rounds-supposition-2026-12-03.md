# Build watch ladder paired rounds supposition, 2026-12-03

## The failure

Build run 47225180381, on the head that landed the ladder CPU
hardening (three interleaved rounds, minimum per figure), failed
the fixed steps test in its new form on the Windows runner:
line 1316, the cross step assertion, 0.0003832578659057617 not
greater than 0.0017927289009094238. The magnitudes are far
smaller than any pre-hardening failure of this test (about
0.003 to 0.009). A second failure in the same run, the platinum
oracle chat log test timing out at 10 seconds on a loaded
Windows shard, is covered at the end.

## Supposition, stated before the measurement

Taking the minimum of each figure independently across rounds
breaks the pairing the assertions rest on. The assertions
subtract one baseline from figures measured in the same state
and multiply two such differences; minima drawn from different
rounds can pair a near zero reading of a fast figure with a
baseline that caught a clock tick in another round, so a
difference above the baseline collapses toward zero and the
cross step product collapses with its square. That is the
shape of the observed failure: both sides read an order of
magnitude below every earlier reading of this test.

If that is right, evaluating every assertion inside its own
round, on that round's figures and that round's baseline, and
requiring at least two of three rounds to pass, removes the
collapse without touching any threshold: the 10 times figures
and the cross step comparison stand exactly as they were. On
an unloaded machine all three rounds should pass, as the
pre-hardening single pass did locally 6 of 6 in the earlier
measurement; the majority rule only absorbs a loaded round.

For the platinum oracle test: the client timeout of 10 seconds
is the wait that failed, not the answer. Raising it to 30
seconds changes no assertion; the test still requires a 200
answer carrying an answer or a rejection.

## Measurement

Run locally on 2026-12-03, after the change, on this
machine: the fixed steps test passed 5 of 5 runs. The whole
TheLadderWorkOnTheCpuClock class together with
test_platinum_oracle passed, 13 tests OK. test_core,
test_regression_guard and test_regression_guard_verdicts
passed in full, 85 tests OK, so no core re-record was
needed: both changes are test only, and no production file
moved.

## Conclusions

The supposition held in the local measurement: paired
per-round evaluation passes repeatedly on an unloaded
machine, with every threshold unchanged, and the majority
rule is the part that absorbs a loaded round on a hosted
runner. The hosted verdict on the new head is the build
watch's to judge when it lands. Argon peer reviewed the
diff before the push and found no major flaw.
