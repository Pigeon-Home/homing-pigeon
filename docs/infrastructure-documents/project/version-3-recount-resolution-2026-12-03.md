<!-- Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026 -->

# Version 3 recount conflict: the resolution, 3 December 2026

Written by Muse, head of research, to close the discrepancy the scorecard of cycle 37 carries: the version 3 secondary count standing at 94.5 against 94.2 percent, UNRECONCILED, 29 cycles against the scorecard 6 cycle limit, under Argon hard stop to resolve before cycle 40 or new claim generation freezes. The 2 recounts stand at docs/infrastructure-documents/project/version-3-recount-run-2026-12-02.md and docs/infrastructure-documents/project/version-3-recount-2-run-2026-12-03.md, and the scorecard stands at docs/infrastructure-documents/project/scorecard.md.

## Money first

This resolution spent nothing. No GPU instance was started, stopped, or changed. The only billed call was 1 Argon peer review on the project existing billed Gemini route, over this resolution before its push.

## The 2 counts, as recorded

Both recounts used the identical method: the estimator rule of runner/ops/version4.py, run fresh over the whole tree at a named head; the run log, the single file runner/tests/de_dust/runs.jsonl, counted by the same rule on its own; everything else taken as the difference; the share taken against the same standing limit of 17,943,534.

| Figure | Recount 1 | Recount 2 |
|--------|-----------|-----------|
| Counted head | f15f9c22b0 | be1c19efc |
| Counted on | 2026-12-02 | 2026-12-03 |
| Whole tree | 38,207,078 | 38,267,608 |
| In the run log | 21,310,773 | 21,310,773 |
| In everything else, the blue line | 16,896,305 | 16,956,835 |
| Counted share of the limit | 94.2 percent | 94.5 percent |
| Remaining gap | 1,047,229 | 986,699 |
| Distance to the 95 percent mark | 150,052 | 89,522 |

## The supposition, written before the remeasure

The supposition for this resolution was written in the research record before any remeasuring ran. It stated: an independent remeasure at head f15f9c22b0 by the identical method would reproduce recount 1 exactly; an independent remeasure at head be1c19efc would reproduce recount 2 exactly; and if both held, the split would stand explained as growth between the 2 heads, not as an error in either count, with the later count governing.

## The remeasure

On the evening of 2026-12-03 the count was run again, fresh, in 2 clean clones of the code, 1 checked out at each counted head, the estimator rule run over the whole tree and the run log counted on its own, exactly as the 2 run records describe. The remeasure reproduced both records to the token, on every figure: at f15f9c22b0, whole tree 38,207,078, run log 21,310,773, everything else 16,896,305, share 94.1638 percent; at be1c19efc, whole tree 38,267,608, run log 21,310,773, everything else 16,956,835, share 94.5011 percent.

## The resolution

Neither count is wrong. The 2 figures are 2 snapshots of 1 growing line, taken about 10 and a half hours apart at 2 different heads, by the identical method against the identical standing limit. Everything else grew by 60,530 between the heads, the run log did not move, and 60,530 against the standing limit is 0.337 percent, which is the whole split at the stated one decimal precision: 94.1638 rounds to 94.2, and 94.5011 rounds to 94.5. The discrepancy arose because the 2 percentages travelled without the heads and dates that make them 2 snapshots rather than 1 contradiction.

The governing figure is the later count, stated with its head and cycle as the new rule below requires: 94.5 percent (at be1c19efc, cycle 8), everything else 16,956,835, gap 986,699, the 95 percent mark 89,522 away and not locked. The 94.2 percent figure (at f15f9c22b0, 2026-12-02) stands as the correct count at its own head, superseded as the current figure, not retracted as an error. No count at any later head exists yet: the next split count restates the current figure when it runs, by the plan daily gate rhythm, and this resolution claims no figure for any head it did not count.

The standing rule this resolution leaves behind: a version 3 percentage never travels without its counted head and date. The arithmetic of this resolution is pinned by committed tests at runner/tests/test_v3_recount.py, extended for this record, so a later edit that changes a figure here without changing the counts will show up as a test change.

## What this closes, and what it does not

The scorecard discrepancy entry for the version 3 secondary count is resolved on this record, and the next scorecard seeding closes it: the entry comes off the discrepancy list, with the governing figure carried as 94.5 percent (at be1c19efc, cycle 8). The scorecard header is a separate question: the header also rests on the red SPANK standing in the build watch ledger, and under the scorecard design only an Argon sign off clears FRICTION, so this record does not by itself move the header. Argon hard stop is met on the discrepancy itself: the conflict is resolved before cycle 40, on remeasured figures, and no freeze on new claim generation is owed on this ground.

## Argon peer review

This resolution was flushed through Argon, gemini-4-argon on the project billed Gemini route, before its push, with the full context and the standing question: is there any major flaw in this. Argon answered: no major flaw, the freeze threat is cleared, the methodology and the arithmetic exact, and the discrepancy named for what it was, unpinned temporal drift across the growth between the 2 heads, not a measurement error. Argon returned 1 quick fix, adopted in this record: the governing figure is stated everywhere with its counted head and cycle, 94.5 percent (at be1c19efc, cycle 8), and never as a bare live figure for the current cycle, because the counts that land after it, this record among them, move the line it measures.
