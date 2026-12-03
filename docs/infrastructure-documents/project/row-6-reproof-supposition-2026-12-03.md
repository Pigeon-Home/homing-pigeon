<!-- Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026 -->

# The row 6 reproof, first piece: the exact capacity equivalence, supposition first

Written 3 December 2026 by Muse, head of research, as cycle 6 of the standing head of research cycle. Row 6 of the proof status consolidation of 24 November 2026 states that arbitrary CNF at fixed width w is decided by the capacity C(k, w), with minimum auxiliary count of order m^(1 / (w minus 1)). Its finite content stands pinned by project tests in runner/tests/test_v4_projection_width.py. Its general equivalence stands, in the consolidation own words, as the relayed argument, and the general rows pass of 2 December 2026 filed it as sound with obstruction, the missing field being a project reproof of the general equivalence. This cycle takes that reproof as its chosen item, split so the first piece lands in one cycle: the exact equivalence, that an exact width w encoding of R_m with k auxiliaries exists if and only if m + 1 is at most C(k, w). The asymptotic statement, that the minimum auxiliary count is of order m^(1 / (w minus 1)), is the second piece and is not claimed by this cycle.

## The supposition, recorded before any measurement in this cycle

The measurements that settle this section are a new test module exercising both directions of the equivalence mechanically at small sizes, and a hand reproof of both directions written in the run record of this cycle. Neither existed when this supposition was committed.

1. First supposition. The necessity extraction is mechanically sound at small sizes: for the selector construction and the block construction at small m, for every minimal pattern, a deduplicated minimally unsatisfiable core extracted from the restricted encoding will have capacity sum at least m + 1, and the disjunction of the visible parts of its witness clauses will contain z and one selected negative bit per pair, at least m + 1 distinct visible literals in all.
2. Second supposition. The sufficiency construction is mechanically sound at small sizes: for each k from 0 to 3 at width 3, an attaining minimally unsatisfiable family, with the m + 1 items (z and one item per pair, m = C(k, 3) minus 1) distributed into its free slots and each clause expanded by the Cartesian distribution over its assigned pairs, will project by full enumeration to exactly R_m.
3. Third supposition. No minimally unsatisfiable family at k from 0 to 3 and width 3 will show a capacity sum above C(k, 3), recomputed in the new module, and the recomputed capacities will stand at 3, 4, 5, 6.
4. Fourth supposition. The hand reproof of both directions, written step by step, will close the exact equivalence at general k and w, with each step elementary: the necessity direction by restriction to a minimal pattern, deduplicated core extraction, and a union bound over the disjunction; the sufficiency direction by the slot distribution and the minimal unsatisfiability of the core, each direction checked against the mechanical pins of the first three suppositions. If a step does not close, the run record names it as the narrowed obstruction instead, and the verdict on row 6 changes only as far as the record supports.

## What this cycle does not claim

The asymptotic half of row 6, the order statement, needs the extremal growth of C(k, w) itself: an upper bound of order k^(w minus 1) over all minimally unsatisfiable families, and a construction attaining that order at general w. The counting half of the upper bound is short (distinct clauses of width d over k variables number at most 2^d times binom(k, d), and only widths below w contribute to the sum), and the run record will state exactly which parts of the asymptotic it verifies and which it leaves open. Candidate C is untouched by this cycle, as ordered.

<!-- Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026 -->
