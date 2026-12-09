# Build watch fuzzing slot supposition, 2026-12-09

## The failure

Build run 48256004319, on the head of 2026-12-09 that recorded
the live assembled core zip size, failed
runner.tests.test_doc_figure_slots on every platform, 8
failures. The one stale figure behind all 8: the
core_assembled_zip_bytes slot in docs/steady/fuzzing.md holds
947,068, while the facts in
docs/infrastructure-documents/project/statistics.md say
947,067, which is also the value recorded in
runner/ops/core.py and pinned in runner/tests/test_core.py.
The zip figure landing re-recorded the code and statistics
records but did not refresh this one rendered slot. The
TestRecordSlots failures are the same stale slot polluting
each synthetic case's expected mismatch list.

## Supposition, stated before the measurement

The assembled zip is built only from the core files under
runner/, so a one figure edit in a steady doc cannot move
the zip, the recorded facts, or any other slot. If that is
right, updating only the fuzzing.md slot from 947,068 to
947,067 makes test_doc_figure_slots pass in full (65 tests),
and test_core, test_regression_guard and
test_regression_guard_verdicts stay green with no re-record.

## Conclusions

The supposition held. After the one figure edit,
test_doc_figure_slots, test_core, test_regression_guard and
test_regression_guard_verdicts pass together: 150 tests, OK,
and runner/tools/refresh_figures.py --check reports the
figure slots and the display line match the facts. No
re-record was needed and no other figure moved.
