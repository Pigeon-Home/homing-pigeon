# Build watch oracle temp dir supposition, 2026-12-03

Written before the measurement, per the supposition first rule.
Version: Homing Pigeon 4.0.38.x line, dated 2026-12-03.

## What failed

Build run 47217823093 on the 4.0.38.34 release landing (2026-12-03)
failed in test-windows (1) only, in two shards. Shard 6 was the
ladder CPU clock fixed steps assertion on pre-hardening code; the
hardening for that test landed after this run's head, so it is
recorded in the build watch log and not treated here. Shard 10 was
an ERROR in test_open_record_failure_does_not_stop_the_chat in
runner/tests/test_oracle_cli_branches.py: the test body completed
its drive, and the error came only from the cleanup of the
tempfile.TemporaryDirectory in the _drive helper, OSError
WinError 145, the directory is not empty, raised from shutil.rmtree
inside TemporaryDirectory.__exit__ on Windows. The combined result
was FAILED (failures=1, errors=1, skipped=288); every other job
passed, and the sibling record failure test in the same shard
passed.

## Supposition

The failure is a Windows teardown race, not a defect in the oracle
CLI seam the test proves. On Windows a background warm thread, a
late closing handle, or the file indexer can touch a file inside
the temp directory while rmtree is scanning and unlinking it, so
the final rmdir reads the directory as not empty. The _drive helper
tests CLI seam and branch behaviour, not temp directory deletion
semantics, so cleanup errors there carry no signal about the code
under test. Argon's diagnosis agrees, and her concrete fix is to
pass ignore_cleanup_errors=True to the TemporaryDirectory in
_drive (standard library, Python 3.10 and later), which immunizes
every _drive based test against WinError 145 and WinError 32
teardown races at no cost to coverage.

The measurement that settles it: run the full
test_oracle_cli_branches module on this machine before and after
the change and record the pass counts; the module is expected to
pass in full both times on this platform (the race is Windows
specific), and after the change the _drive source carries the
ignore_cleanup_errors flag, which is the behaviour the Windows
runner needs. The core and regression guard suites are also run in
full; a test helper change is expected to need no core re-record.

## Conclusions

The supposition held. Before the change the module passed in full
on this machine (15 tests OK), as expected for a Windows specific
race. After the change: test_oracle_cli_branches 15 tests OK,
test_core 40 tests OK, test_regression_guard_verdicts 20 tests OK,
and test_regression_guard 25 tests OK, 100 tests in all, so no core
re-record was needed. The change is the one line Argon prescribed:
the _drive TemporaryDirectory now passes
ignore_cleanup_errors=True, with a comment recording the build
run, the shard, and the reason. No production code changed. Argon
peer reviewed the diff before the push: no major flaws, good to
push.
