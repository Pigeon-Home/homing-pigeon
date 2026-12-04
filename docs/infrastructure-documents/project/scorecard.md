# The Homing Pigeon scorecard

Cycle 37, closed 2026-12-03. Header: FRICTION.
Friction: a red SPANK stands in the 24 hour SPANK ledger.
Friction: the version 3 secondary count discrepancy has stood unreconciled for 29 cycles, past the 6 cycle limit.

The design, and the supposition the first seeding was measured against, stand in the design note (scorecard-design-2026-12-03.md in this drawer). The machine record is scorecard.json beside this page. The writer is runner/tools/scorecard.py.

## The epochs

- Foundational Epoch: from 2026-10-11, 53 days elapsed.
- High Frequency Epoch: from 2026-12-03, day 1.

## What it is doing

- Research cycles landed: 37 (source: the research cycle log, 37 distinct cycle numbers, cycle 37 the latest landed)
- Research cycles landed today: unmeasured (source: the research cycle log, 37 distinct cycle numbers, cycle 37 the latest landed)
- Release train: 4.0.38.43 shipped, 13 assets, 4.0.38.44 in flight, as of 2026-12-03 (source: the ship state record, last completed 4.0.38.43 with 13 assets published, 4.0.38.44 claimed in flight)
- Claims reviewed: 46 reviewed, 6 carrying open obstructions (source: the obstruction review run record, consolidation rows 1 to 46 carrying verdicts, rows 8, 11, 14, 21, 26 and 44 carrying open obstructions)
- Seat relay: 5 seats, alive, both relays verified healthy on 3 December 2026

## What it is not doing

- Active obstructions: 6 (source: the obstruction review run record, the same six rows)
- SPANK ledger, 24 hours: 11 entries logged, 9 failed runs dated today, red SPANK yes, 0 unresolved (source: the build watch log, headings dated 2026-12-03: 11 entries logged including one red SPANK, one carve out diagnosis of a 2 December run, and one backlog drain; 9 failed runs dated 3 December; closing checks green with the drain queue empty)
- P versus NP premise: UNKNOWN (UNPINNED_DEPENDENCY)
- Discrepancy standing open: version 3 secondary count: 94.5 against 94.2 percent, UNRECONCILED (a 0.3 percent split).
- Burnt release number, kept as a scar: 4.0.38.16 (spent, never shipped).
- Burnt release number, kept as a scar: 4.0.38.11 (first attempt failed and spent the number; shipped on the second attempt).

## How cheap it is

- GPU pool: 200 dollars (source: the standing GPU record, 180.18 dollars of the 200 dollar pool remaining at 2 December 2026, and the FreeBSD node cap of 20 dollars a month)
- GPU spent: about 20 dollars (source: the standing GPU record, 180.18 dollars of the 200 dollar pool remaining at 2 December 2026, and the FreeBSD node cap of 20 dollars a month)
- Fixed infrastructure cap, monthly: 20 dollars (source: the standing GPU record, 180.18 dollars of the 200 dollar pool remaining at 2 December 2026, and the FreeBSD node cap of 20 dollars a month)
- Cost per cycle: unmeasured (source: the standing GPU record, 180.18 dollars of the 200 dollar pool remaining at 2 December 2026, and the FreeBSD node cap of 20 dollars a month)

## The Three Brags

- The system runs a full research, test, and peer review cycle every 30 minutes across five AI seats: 37 research cycles stand landed, and the release train has shipped 4.0.38.43 as a verified release with 13 assets, as of 2026-12-03.
- It is not faking results: the build watch logged 11 failure entries in the last day, one of them a red SPANK, with 0 unresolved, and the P versus NP premise stands at UNKNOWN with UNPINNED_DEPENDENCY; version 3 secondary count: 94.5 against 94.2 percent, UNRECONCILED (a 0.3 percent split).
- The whole lab runs on pocket change: about 20 dollars of GPU time spent from a prepaid pool of 200 dollars, and fixed infrastructure capped at 20 dollars a month.
