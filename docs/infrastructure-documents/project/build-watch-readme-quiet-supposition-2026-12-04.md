# Build watch README quiet supposition, 2026-12-04

## The failure

Build run 47301212307 on main, on the commit at 12:51 AM PST
on 2026-12-04 (pnkt bounded test scoping, docs only), failed
on the docs job only. Of 1038 tests, one failed:
test_reader_docs_quiet ReaderDocsQuietTest
test_no_process_reference_in_a_reader_s_page. The new chart
alt text in README.md, landed by the preceding commit at
12:48 AM PST on 2026-12-04 whose own build was cancelled,
names a campaign with a word the reader docs quiet test bans
from a reader page. Every other early job passed, and the
downstream jobs were skipped after the docs job failed.

## Argon's read

Argon (she/her) judged it real and deterministic, not
flaky. The reader docs quiet rule keeps internal process
and codename references out of reader facing prose and alt
text, and the test scans markdown text only; it does not
read the chart image files. Her concrete fix: reword the
alt text so the banned word is gone, keeping the timeline
meaning, and do not weaken the test.

## Supposition, stated before the measurement

If the alt text phrase "from the blueMonday banks that
opened the run log in late October" is reworded to "from
the late October banks that opened the run log", with no
other change, then:

1. the reader docs quiet test passes, because the banned
   word occurs once only in README.md and nowhere else in
   the reader pages that test scans; and
2. the full docs job test set from the failed build passes
   with it, and the guard tests pass with no core re-record
   needed, because the change touches README prose only
   and no code.

## Measurement

Measured on this machine on 2026-12-04 after the change.
Before the change, the reader docs quiet test failed here
exactly as it failed in the build, naming README.md line
477. After the rewording, the banned word occurs nowhere
in README.md, and the full docs job test set from the
failed build (the same 11 modules the docs job runs)
passed in full: 1038 tests, OK. The guard set
(test_core, test_regression_guard and
test_regression_guard_verdicts) also passed in full: 85
tests, OK, so no core re-record was needed.

## Conclusions

The supposition held on both points. The single reworded
phrase removed the only banned occurrence, the docs job
set passes, and no code and no recorded figures changed.
Argon peer reviewed the diff before the push.
