# Build watch doc version rot date supposition, 2026-12-05

## The failure

Build runs 47592147144, 47592360251, 47592388793 and
47592974531, on four consecutive heads of 2026-12-05 (the
pnkt encoding seam supposition, two Update FUTURE.md heads,
and the version 3 recount 5 supposition), all failed the
docs check on the same assertion:
test_doc_version_rot
NoVersionRotTest.test_current_version_appears_in_no_evergreen_doc
flagged line 42 of
docs/infrastructure-documents/project/version-3-recount-4-run-2026-12-05.md,
where the current version 4.0.44.2, as of 2026-12-05,
appears with no date on the same line. Argon's diagnosis: real and deterministic,
not flaky; it fails every head until the line carries a
date. Her concrete fix, Option A: add the date 2026-12-05
to that line, since the file is a historical recount record.

## Supposition, stated before the measurement

The flagged line is the only undated current version line
in the tree: the recount 4 run record names the release
work of 4.0.44.1 and 4.0.44.2, on 2026-12-05, among the
landing growth it counted. If that is
right, adding the date 2026-12-05 on that same line makes
test_doc_version_rot pass in full, and no other test moves,
because the change touches one line of one record document
and no figures: the counts in the sentence are unchanged,
so test_core and the regression guards, which pin recorded
figures, stay green without a re-record. The measurement
below runs test_doc_version_rot before and after the edit,
and test_core with both regression guard modules after it.
If any other undated line surfaces, this page will say so
instead of landing the fix as stated.

## Measurement

Measured on this machine on 2026-12-05, in a scratch clone
at the current main head (the recount 5 head). Before the
edit, test_doc_version_rot failed, flagging exactly the
recount line named above, and, once this page existed, this
page's own two undated lines naming the current version;
those were dated on the same lines as Argon's fix directs.
After the edit, test_doc_version_rot passes in full
(2 tests, OK), and test_core with
test_regression_guard and test_regression_guard_verdicts
passed in full (85 tests, OK), so no re-record was needed,
as supposed: no recorded figure changed.

## Conclusions

The supposition holds. The fix landed as stated: line 42
of the recount 4 run record now carries the date
2026-12-05 on the same line as the release versions it
names, and this page's own version lines carry their dates
the same way. Argon peer reviewed the diff before the
push: no major flaw in the fix; her one direction, that
these two sections be filled in before the push rather
than left as placeholders, was followed. No production
code and no test code changed.
