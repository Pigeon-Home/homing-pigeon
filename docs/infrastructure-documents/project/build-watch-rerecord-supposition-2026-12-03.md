# Build watch re-record supposition, 2026-12-03

Written before the measurement, per the supposition first rule.

## What failed

Build run 47084942824 on the OAuth consent harness landing failed on every
platform with the same set: the canonical breakdown for runner/wire reads
9223 recorded against 9230 live, the as assembled zip reads 945997 recorded
against 946131 live, and the regression guard reports the core recorded
figures are behind the tree. The OAuth consent tests themselves passed.

## Supposition

The OAuth landing changed runner/wire/oauth.py and did not re-record the
core figures. Running `python3 runner/tools/release_train.py measure` will
re-record runner/wire at 9230 and the as assembled zip at 946131, changing
only the recorded figures, and test_core, test_regression_guard and
test_regression_guard_verdicts will then pass in full. No code change is
needed or expected.

## Conclusions

The supposition held exactly. The measure re-recorded runner/wire at
9230 and the as assembled zip at 946131, and changed only recorded
figures: runner/ops/core.py, runner/tests/test_core.py, and the figure
carrying documents (statistics, fuzzing, AGENTS, PROTOCOL). No code
change was needed. The three test modules named in the supposition
pass in full after the re-record; their run is the proof of work for
this landing, and the re-recorded constants in test_core.py are the
committed test record of the new figures.
