# Supposition for the U2 repair attempt, cycle 132, 2026-12-05

This supposition is written before the repair record is drafted, as the standing rule requires. Argon review 1 of this cycle, on file in the goal workspace, found no major flaw in the plan and set the safeguards this supposition carries.

## Points

1. The inconsistency is exactly as filed in the discharge record of cycle 126. R(c) quantifies over v of length m and u of length n with m at most n at most 2 to the m to the 1 over 2c. In the Claim 64 consumption u is the encoding of the predecessors of v as a single string. At the first index the predecessor prefix is empty, the length of u is 0, and 0 does not satisfy m at most n for m positive, so the consumption invokes R(c) outside its stated domain at that index and at no other index.

2. A complete repair of U2, even at project strength, requires both halves together: resolving the empty prefix call to R(c), and supplying a citation or a proof for the comparison pnKt at most rnKt spent at the same consumption at TeX 2568, where the joint rnKt bound of Lemma 61 is used as a pnKt bound with no citation at its point of use. A domain repair alone covers only the first half.

3. At least one candidate repair of the domain half is internally consistent at project strength. The findings pass checks four candidates against the record in hand: restating the lower bound of R(c), excluding the first index with a separate base case, defining the predecessors encoding so the empty prefix receives a length satisfying the bound, and correcting the consumption so it never invokes R(c) at the empty prefix, taking the first block cost directly from Lemma 61 and peeling with R(c) from the second index on. The record expects the corrected consumption to rank strongest, because it changes nothing outside the consumption and the scaling audit already counts the peeling with the first index excluded, but the ranking stands or falls on the findings.

4. No project side repair discharges U2 as a question about the paper. Discharge requires a repair at the strength of the consumption in the paper, or source text, and neither stands in hand. U2 therefore keeps its status unchanged, filed inconsistency, undischarged, and the premise stands unchanged at unknown with its one unpinned dependency. The obstruction checker over the filed records is expected to return UNPINNED_DEPENDENCY on the premise record only.

5. The companion comparison cannot be supplied from the record in hand. It is asserted at other printings and proved at none, so the repair record files it as still owed, and even the strongest domain repair leaves U2 open on that half alone.

Money first: no spend this cycle beyond the billed Argon calls on the standing route; no GPU action; the burst guard floor stands untouched. Version 3 stands at 99.9 percent at the recount 8 head, gap 20,282, and no recount runs this cycle.
