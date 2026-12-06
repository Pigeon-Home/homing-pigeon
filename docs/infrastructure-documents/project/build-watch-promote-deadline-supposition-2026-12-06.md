# Build watch promote deadline supposition, 2026-12-06

## The failure

Build run 47658682614, on the release 4.1.44.1 head of 2026-12-06,
failed on test-windows (1) only for this test:
test_release_train PromoteCheckTest
test_the_command_gives_up_when_the_wait_runs_out, line 410,
AssertionError: 2 != 1 on state["reads"]. The test sets
PROMOTE_WAIT_MINUTES to 0 and PROMOTE_POLL_SECONDS to 0 and
expects the promote-check wait to read the gate build exactly
once before giving up. Linux and macOS passed the same test
on the same head.

## Supposition, stated before the measurement

cmd_promote_check sets deadline = time.monotonic() +
PROMOTE_WAIT_MINUTES * 60, reads once, and breaks only when
time.monotonic() > deadline. With a zero wait the deadline is
the starting instant. On a clock whose resolution is finer
than the first read, monotonic has moved past the deadline by
the check, so the loop breaks after one read. On Windows the
monotonic clock ticks at about 15.6 milliseconds: a first
read that finishes inside the same tick still reads equal to
the deadline, the strict greater-than check does not break,
the loop sleeps zero seconds and reads a second time. The
second read is a clock-resolution artifact, not a second
wait.

If that is right, changing the deadline check in
cmd_promote_check from greater-than to greater-than-or-equal
makes a zero wait break after exactly one read on any clock
resolution, and leaves a normal wait unchanged in every way
that matters: a wait still ends at its deadline, it is just
not extended by up to one tick past it. The companion test
that waits for a still-running gate build (wait 180 minutes)
still re-reads, because its deadline is far in the future.

## Measurement

After the change: PromoteCheckTest passed all 7 of its tests;
the gives-up test passed 20 of 20 repeats; the full
test_release_train module passed (75 tests); test_core passed
(40 tests); test_regression_guard_verdicts passed (20 tests).
test_regression_guard (25 tests) first failed only on a
version rot gate naming this doc's own failure line, which
named release 4.1.44.1 without its date on the same line;
the line now carries its date and test_doc_version_rot
passes (with PromoteCheckTest, 9 tests). The guard rerun
after that fix is the landing's own build.

## Conclusions

The supposition holds as far as the local proof can show it:
the strict greater-than check was the only place a zero wait
could read twice, and greater-than-or-equal removes the
second read on any clock resolution while a normal wait
still ends at its deadline. Argon peer reviewed the diff
before the push: no major flaw, good to push.
