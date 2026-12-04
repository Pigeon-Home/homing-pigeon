# The Homing Pigeon scorecard: design note and supposition

Dated 2026-12-03. Ordered by the owner the same evening: he is tired of managing the project by hand and asked for a standing measure he can be told, one that says what the system is doing, what it is not doing, and how cheap it is, in the rounded human form he reads. The design is Argon's, from her peer review reply of 3 December 2026, held in the Argon lane record outside the repository. This note records the design, the file choices, and the supposition the first seeding is measured against. The writer itself is runner/tools/scorecard.py, and its tests are runner/tests/test_scorecard.py.

## The design, as Argon gave it

No single headline number. A composite score is a lie: it can hide a red SPANK behind a cheap bill, or imply the programme is most of the way to solving P versus NP while the central premise stands at unknown. The honest shape is the Three Brags, a three line spoken summary backed by a six metric ledger across three pillars:

- What it is doing: autonomous cycles run, the release train (shipped against burnt numbers), claims reviewed (pinned verdicts against the active count), and the seat relay state.
- What it is not doing: active obstructions, the 24 hour SPANK ledger with red SPANKs named, and the burnt release numbers kept as permanent scars.
- How cheap it is: hardware burn, the prepaid GPU pool position, and cost per cycle where it can be measured.

Two epochs, because one clock would lie. The Foundational Epoch runs from 11 October 2026 and carries total releases, total spend, and cumulative claims. The High Frequency Epoch runs from 3 December 2026, Cycle 1, and carries the 30 minute loop, build watch SPANKs, and obstruction movement.

Banned from the card, by design: lines of code, commit counts, and any percentage toward a P versus NP solution. The version 3 secondary count figures belong to coverage of that count only, and until they are reconciled the card shows the conflict itself, both figures standing, never an average.

The honesty rule: if a red SPANK stands in the ledger, or a count discrepancy stays unreconciled for more than 6 cycles, the header flips from STEADY to FRICTION on its own. FRICTION clears only with an Argon peer review sign off recorded in the inputs. Argon also named the trap the card must not fall into: cadence is not progress, and a discrepancy left standing past 12 cycles is a hard stop matter for the research cycle, recorded here so the cycle owners read it.

## File choices

The statistics record (statistics.md in this drawer) is the model: one home for the facts, rendered for the owner. The scorecard follows it.

- The machine record: docs/infrastructure-documents/project/scorecard.json, written by the writer at the close of a cycle from a signed inputs file the cycle supplies.
- The rendered digest: docs/infrastructure-documents/project/scorecard.md, written by the same run, carrying the header, the two epochs, the ledger with its sources, and the Three Brags exactly as rendered.
- The writer: runner/tools/scorecard.py. It validates the inputs, refuses banned metrics, computes the epochs and the header, and renders both files. It measures nothing itself; the cycle measures, the writer keeps the shape honest.

## Supposition, written before the first seeding

The seeding of the first scorecard is a measurement against the standing record, so the supposition stands here before it runs. Supposition: every figure the first card carries can be traced to a file in this repository or in the goal records (the ship state, the research cycle log, the build watch log, the research brief, and Argon's ledger of 3 December 2026), and any figure that cannot be traced will be written as unmeasured rather than estimated. A second supposition rides with it: applied honestly, the header rule will read FRICTION on the first card, because the version 3 count conflict (94.5 against 94.2, recorded at the cycle 8 recount) has stood unreconciled for far more than 6 cycles at cycle 37. If the seeding shows either supposition wrong, the conclusion is recorded in this note before the card is committed.

## Conclusions from the first seeding, measured against the supposition

Both suppositions held. Every figure on the first card (cycle 37, closed 2026-12-03) traces to a named record: the ship state for the release train (4.0.38.43 shipped with 13 assets, 4.0.38.44 in flight, the burnt numbers standing as scars), the research cycle log for the 37 landed cycles, the obstruction review run record for the 46 reviewed claims and the 6 open obstructions, the build watch log for the SPANK ledger (11 entries logged on the date, 9 failed runs dated that day, one red SPANK among them, none unresolved at the close), the research brief for the premise at UNKNOWN with its unpinned dependency, and the standing GPU record for the pool (about 20 dollars spent of 200). Two figures are carried as unmeasured, exactly as the supposition required: cycles landed today as its own count, and cost per cycle. The header computed FRICTION, for two reasons standing together: the red SPANK in the ledger, and the version 3 count discrepancy unreconciled for 29 cycles against the 6 cycle limit. No Argon sign off clearing either stands in the record, so the card publishes the friction rather than clearing it. One further finding for the cycle owners: the discrepancy at 29 cycles also stands past the 12 cycle hard stop line Argon named, which the research cycle takes up as its own work, not the card's.

## How the next cycle runs it

At the close of each research cycle, the cycle owner assembles the inputs file from the records that cycle touched, runs the writer, and commits the two rendered files with the cycle's own landing. The writer's refusal paths are the guard: a banned metric in the inputs, a single averaged figure offered for the version 3 count, or a FRICTION header asked to clear without a sign off each stop the run, and the cycle reports the stop instead of publishing a card that lies.
