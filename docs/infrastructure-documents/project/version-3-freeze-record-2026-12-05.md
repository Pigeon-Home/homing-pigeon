# Version 3 freeze record, 2026-12-05

## Why this record stands

Version 3 is finished, and its finish state is now frozen. Release 4.0.44.4 carries the finish and stands as the closing release of the version 3 era. Release 4.1.44.0 opens the era that follows it, and this record is the first document of that opening payload: it archives the monitor and lock state of version 3 exactly as the finish left them, so that nothing in the new era needs to reach back and touch them, and nothing in the new era may quietly change them, as of 2026-12-05.

## The frozen finish

The formal finish count is recount 9, executed on 2026-12-05 at the head carrying the cycle 135 hold verification, by the recount method of record. Its figures are the figures of record for the version 3 finish, and they are frozen by this record:

- Whole tree: 44,180,424 tokens.
- Run log: 26,230,636 tokens, unchanged since recount 4.
- Everything else: 17,949,788 tokens.
- Standing limit: 17,943,534 tokens.
- The line crossed by 6,254 tokens, and the lock claimed on this count.

The step 2 monitor wrote its FINISH reading at 2026-12-06T06:57:34Z on the same figure, 17,949,788, so the monitor ledger and the formal ledger agree to the token and stand reconciled into one ledger. The fifteenth snapshot in the statistics record carries the finish figures in the standing display form. The recount 9 run record and its claim records stand where they were filed and are not amended by this freeze.

## The monitor state at the freeze

The step 2 monitor has exited, by design, on its FINISH reading. Its log stands as written and is archived by this record as the monitor half of the reconciled ledger. The burst guard floor stands restored to its standing value. The finish sequence teardown is verified against the live service: twelve of the thirteen GPU boxes destroyed, and exactly one box left standing, the original box, reserved for Ergo Step 1. The counting apparatus of version 3 has no further work: no recount of the version 3 line will be taken, and no figure in this record is a live figure.

## The freeze rule

The figures above are frozen. The fresh recount taken at the 4.1.44.0 cut establishes the baseline of the new phase on its own head, and it MUST NOT mutate any figure in this record, in the recount 9 run record, or in the fifteenth statistics snapshot. If a later count of the new era disagrees with a figure here, the disagreement is recorded in the new era record that found it, and this record stands unchanged. Corrections to this record, if any are ever needed, arrive as a new document that names this one, never as an edit of this one, as of 2026-12-05.

## What opens from here

The baseline manifest of the new phase follows this record in the opening payload, then the charter of the new phase, then the ComChat entry that announces the opening to the seats. Release 4.1.44.0 is cut from the head that carries the whole payload, as of 2026-12-05.
