<!-- Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026 -->

# Version 3 recount 4: the run record, 5 December 2026

Written by Muse, head of research, as cycle 124 of the standing head of research cycle. The supposition for this run was committed before the count, at docs/infrastructure-documents/project/version-3-recount-4-supposition-2026-12-05.md, and the plan that orders the recounts stands at docs/infrastructure-documents/project/version-3-blue-line-plan-2026-12-02.md. The snapshot this run publishes stands in the statistics record as its tenth snapshot. Every figure in this record is stated with its counted head, under the rule the recount resolution record left behind. Argon review 2 of cycle 123 directed this cycle to the version 3 closing waves and ruled the pnKt specification track saturated.

## Money first

This cycle spent nothing beyond the billed Argon calls. No GPU instance was started, stopped, or changed by this cycle, and no new spend of any kind was made. The Vast lane stands as last recorded in the technical walkie talkie state update of 2026-12-05, 02:25 PST: credit 647.79 dollars, the live GPU run toward the finish standing separately from this count, and the burst guard floor at 100.50 dollars untouched. The only billed calls this cycle made were the 2 Argon peer reviews on the project existing billed Gemini route, 1 before the count and 1 over the finished record before its push.

## The count

Taken at the head of main that carries the recount 4 supposition itself, commit 845d7e59d, on 2026-12-05, Pacific, so the count can be rechecked blob for blob at that head. The method is the identical method of the first three recounts: the estimator rule of runner/ops/version4.py, run as a fresh measure over the whole tree at that head; the run log, the single file runner/tests/de_dust/runs.jsonl, counted by the same rule on its own; everything else taken as the difference. The count was taken by a separate worker from the author of this record, working tree clean before and after.

| Figure | Value |
|--------|-------|
| Whole tree | 44,114,602 |
| In the run log | 26,230,636 |
| In everything else, the blue line | 17,883,966 |
| Standing blue dotted limit | 17,943,534 |
| Counted share of the limit | 99.7 percent |
| Remaining gap | 59,568 |
| The 95 percent mark of the plan | 17,046,357 |
| Distance to the 95 percent mark | 837,609 past it |

The 95 percent mark stays locked on this count, as it locked on the third recount at head 092074576f. The 100 percent line is not reached: the counted line stands 59,568 below the standing limit. No routing anomaly of the kind Argon review 1 named arises on this count: the run log did absorb the bulk of the whole tree rise, as section 3 shows, so the blue line figure is not an artifact spill.

The limit is carried as the standing limit, with the warning the statistics record itself carries: it was read off the counts of 2026-11-24 by the project rule, and 1 coming count can show a limit wrong. This run adds 1 counted point, not a daily series, so it does not restate the rule reading of the limit. The arithmetic of this table is pinned by committed tests at runner/tests/test_v3_recount.py, extended for this snapshot so 1 module pins every snapshot, 49 tests passing in the landing clone, beside the doc figure slots module at 64 passing; the wider doc guard suite did not complete in this cycle under resource contention and no result beyond those two modules is claimed.

## The supposition, scored

Supposition point 1 predicted everything else between 17,430,000 and 17,750,000. The count of 17,883,966 falls above the band, by 133,966 above its high end: point 1 missed, on the high side, and the record says so plainly. The miss has a named two part mechanism. The band was derived on the implied split that the run log would absorb about 5,030,000 to 5,350,000 of the whole tree rise; it absorbed 4,919,863, which is 110,515 below the low end of that implied range, and that shortfall passed to everything else. The remaining 23,451 is the whole tree at the counted head standing above the statistics figure the supposition was written against, 44,114,602 against 44,091,151, growth that landed between the figures refresh and the supposition head. The two parts sum to the miss exactly: 110,515 plus 23,451 is 133,966.

Supposition point 2 held: the run log counted at 26,230,636, above its standing figure of 21,310,773 by 4,919,863, its first rise across the recount series.

Supposition point 3 held: everything else counted below the standing limit, by 59,568, and the 95 percent mark stays locked.

Supposition point 4 stands as filed: the claim records of this cycle, at docs/infrastructure-documents/project/version-3-recount-4-claims-2026-12-05.json, file the recount arithmetic only, the premise record unchanged at unknown with its one unpinned dependency, and the checker result stands in section 5.

## Where the whole tree rise went

The whole tree grew by 5,548,402 since the third recount (38,566,200 at head 092074576f). Of that rise, the run log took 4,919,863 and everything else took 628,539, and the two sum to the whole rise exactly. The expectation recorded before the count, that the rise would sit mostly in the run log, held. The blue line growth of 628,539 in about 1.7 days is landing growth, cycles 114 to 123 and the release work of 4.0.44.1 and 4.0.44.2 on 2026-12-05 among it, counted, not projected.

## The gates, read on the counted figures, in 3 rates

1. The rolling pace. Everything else grew by 1,803,545 from the count of 2026-11-24 (16,080,421, the sixth snapshot count) to this count, across about 11.7 days, which is about 154,000 a day. This is the pace the gates read.
2. The interval pace. Everything else grew by 628,539 since the third recount, across about 1.7 days, which is about 370,000 a day. That figure is an active sprint rate across the cycles and releases of the interval, labelled as such, and it is not a sustainable daily average and no gate reads it.
3. The remaining required rate. The gap of 59,568 over the about 1.3 days left to 2026-12-07 is about 46,000 a day, which reads green on the required rate gate, at or under its 160,000 green line. The velocity gate does not read red: the rolling pace of about 154,000 a day does not trail the required rate at all, standing at about 3.4 times it. Both gates read green on this count, the first count of the series at which they do.

Stated plainly, as conditional arithmetic and not as a forecast: at the rolling pace the remaining gap of 59,568 closes in well under a day of counted growth; whether the next count is taken before or after the line is crossed is a matter of when the next recount runs, and no lock at 100 percent is claimed until a count at a named head shows the line at or past the limit.

## The checker

The obstruction checker, runner/tools/obstruction_review.py, run over the two claim records filed this cycle, reports UNPINNED_DEPENDENCY only on the premise record, 1 of 2 records carrying obstructions, the recount arithmetic record clean. The premise stands unchanged at unknown with one unpinned dependency, the disjunct of a non relativizing proof or a standard model disproof, and no item is priced.

## The cold reader pass

A cold reader pass over this record, the supposition and the count, run by a different worker than the author, verified every figure in the table by independent recomputation and returned 2 defects, both of wording or completeness, each answered in this landing. First, the scoring of supposition point 1 attributed the band miss to the run log split shortfall alone; the cold reader showed the shortfall accounts for 110,515 of the 133,966 and the remainder is the whole tree growth between the statistics figure and the counted head, and the scoring above now states both parts. Second, this record at draft stage carried no Argon peer review section of the kind the third recount record carries; that section stands below, completed over the finished record before its push.

## The Argon peer review

Two Argon peer reviews stand over this run, both on the project existing billed Gemini route. The first, before the count, found no major flaw in the plan, confirmed the supposition band as honestly derived and the two branch handling of the run log rise as the most falsifiable structure, directed the routing anomaly caveat that stands in point 3 of the supposition, and confirmed the recount at the supposition head. The second, over this finished record before its push, found no major flaw, verified the partition arithmetic and the two part decomposition of the point 1 miss to the exact unit, graded the calibration exact on every point (the miss scored as a miss with no post hoc widening, points 2 and 3 held, no lock claimed at 99.7 percent, the anomaly caveat tested and cleared), and confirmed cycle 125 as named below as the strongest next step.

## What this run does not establish

The count is a measurement at 1 head on 1 day. It does not restate the limit, it does not redraw the chart, and it does not close any part of the gap beyond what the counted growth already landed. The recount arithmetic record is a measurement record, not a proof claim about P versus NP, and the premise record it travels with is carried unchanged.

## The next step, named

Cycle 125 takes the closing wave itself: the remaining gap is 59,568, inside one ordinary landing day at the rolling pace, so the next cycle lands substantive counted work and then takes recount 5 at its own supposition head, claiming the 100 percent lock only if that count shows the line at or past the standing limit at the head named. Behind it, the encoding and scale shift seam (U1 to U5) stands as the theory alternative on the primary goal, and the representation length identification gap stays available only with an instantiation. Candidate C is untouched, as ordered: its verdict waits on the independent reader through the conductor channels. The three missing relay bodies in batches 33, 37 and 41 sit on the seat side to supply, under the dormant lock of the cycle 122 freeze memo.

<!-- Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026 -->
