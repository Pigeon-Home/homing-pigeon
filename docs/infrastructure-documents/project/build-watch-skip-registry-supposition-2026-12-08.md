# Build watch skip registry supposition, 2026-12-08

Written before the fix, per the supposition first rule.

## What failed

Build run 48189108444 on the statistics figures landing (the line count
now counts lines of text only) failed in the test, test-macos and
test-windows jobs, all with the same single failure:
test_skip_registry's test_every_skip_reason_is_registered reports one
unregistered skip reason, "the commit count refuses a shallow checkout,
so the full measure cannot run on one", used in
test_refresh_figures_lines.py. The regression guard end to end test
fails only because it runs test_skip_registry as a gate.

## Supposition

That landing added test_refresh_figures_lines.py with a new skipTest
reason and did not register it. Registering the exact reason in
REGISTERED in runner/tests/test_skip_registry.py, with one line saying
why the skip is legitimate and where the test runs, will make
test_skip_registry pass in full, and test_regression_guard with it. No
production code change is needed or expected, and no core re-record is
expected because the change touches only a test file.

## Conclusions

The supposition held exactly. Before the fix, test_skip_registry
reproduced the failure locally with the same unregistered reason named.
After registering the exact reason in REGISTERED in
runner/tests/test_skip_registry.py, test_skip_registry,
test_regression_guard, test_core and test_regression_guard_verdicts
pass in full together (90 tests). No production code changed and no
core re-record was needed, as supposed, because the change touches
only a test file.
