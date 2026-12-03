# Build watch OAuth consent loop supposition, 2026-12-03

## The failure in hand

The main build failed on two consecutive heads, the literature pass slice 3 landing (run 47060063424) and the literature pass slice 4 landing (run 47078021062). Both commits touch documentation only. In both runs the macOS test job failed in the same five tests, all in runner.tests.test_oauth.BrowserConsentLoopTests, all with the same assertion: the browser was never opened. The second run also lost one macOS shard to the 20 minute wall clock limit and one Windows test to a timing reading of 1.5 against a bar of 1.35. Argon reviewed both failures and judged all of them flaky and environmental, none of them caused by the documentation commits. Her read of the OAuth failures is a startup race in the consent thread, or a callback port left unusable by the test before it, with the real error swallowed by the test harness so the empty opened list is all the failure ever says.

## The supposition, stated before the measurement

Supposition: the five OAuth tests fail together because the harness in test_oauth.py polls a plain list for up to 5 seconds and then asserts on the list alone. Any error raised inside the consent thread before webbrowser.open is called, and any slow start on a loaded runner, lands in the same empty list, so one sick environment fails all five tests with no evidence of the cause. If the harness instead waits on a threading.Event set by the fake browser opener, records any exception the consent thread raises, and names that exception in the assertion, and if the production consent server in runner/wire/oauth.py carries allow_reuse_address as an explicit property of _ConsentServer rather than an inherited default, then:

1. The five tests pass locally on this machine, repeatedly, with no change in what they assert about the consent loop itself.
2. A consent thread that is made to raise before opening the browser produces a test failure that names the raised error, proven by a new test that forces that raise, instead of the bare message the browser was never opened.
3. A test pins _ConsentServer.allow_reuse_address as True, so a future change of base class cannot quietly drop port reuse under the back to back consent test.

## What will be measured

The BrowserConsentLoopTests class and the new tests beside it, run locally many times in a row, plus the full test_oauth module. The conclusions will be written into this file after the measurement, before the fix lands.

## Conclusions

Measured locally on 2026-12-03, after the supposition above was committed and pushed on its own:

1. Held. The BrowserConsentLoopTests class passes with the Event based harness, five runs in a row, and the full test_oauth module passes with it, 18 tests, OK. Nothing the class asserts about the consent loop itself changed. Argon peer reviewed the diff before the push and found no major flaw. Her one quick fix is in: the consent thread sets the Event as it ends, so a thread that dies before the open fails at once and named. With it the full module runs in about 2.5 seconds, against about 8 seconds for the first version of the harness, most of that gap the forced error test sitting out its own wait.
2. Held. The new test_a_thread_error_before_the_open_is_named forces the consent server to raise before the browser opens, and the failure it produces names that error in the assertion message. The bare empty list shape is gone for this cause.
3. Held. The new test_the_consent_server_reuses_the_address pins allow_reuse_address as True on _ConsentServer itself, and the production class now states the property in its own body.

What this does not prove: the macOS runner failure itself has not been reproduced locally, so the root cause there stays Argon's diagnosis, a startup race or a port left unusable, and not a locally measured fact. What the change guarantees is narrower and honest. The wait no longer polls a list on a fixed rhythm, the port reuse the retry depends on is now a stated and pinned property of the production server, and the next time this class fails anywhere, the failure message carries the thread state and the thread's own error with it, so the cause will be in the log instead of lost.

The Windows ladder failure from the same run was left alone on purpose. That climb already runs on the process CPU clock, and there is no seed to fix in it, so the conditional fixes in Argon's review do not apply to it concretely. It stands in the build watch log as flaky, with the code untouched.
