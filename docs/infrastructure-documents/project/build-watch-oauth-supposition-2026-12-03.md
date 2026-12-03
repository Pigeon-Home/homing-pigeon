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

To be filled in after the measurement runs.
