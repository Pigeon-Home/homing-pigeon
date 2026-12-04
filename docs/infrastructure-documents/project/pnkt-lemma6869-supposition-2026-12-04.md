# The pnKt premise: Lemmas 68 and 69 extraction, supposition

This supposition is written before the extraction record is filed, after Argon review 1 of this cycle. It states what the extraction expects to find in section 7 of Goldberg and coauthors, arXiv 2610.20188 version 1, so the filed record can be checked against it point by point.

Point 1. Lemma 68 is proved in the paper at the following shape: a single fixed deterministic polynomial time oracle machine works for any oracle, with an auxiliary oracle at the third level of the relativized hierarchy, defined by whether a prefix can be completed through the next bit 0 to a string that is not the truth table of any nondeterministic oracle circuit of size at most the square root bound, and the machine builds the hard string bit by bit, one auxiliary query per output bit. The square root bound is expected to be pinned to the exact variable the paper uses, per Argon review 1.

Point 2. Lemma 69 is the combination step, and the extraction must disambiguate its exact form, per Argon review 1: either the Lemma 68 auxiliary oracle is absorbed into a deterministic polynomial time subroutine relative to the Lemma 67 oracle, leaving that oracle as the only external oracle, or a combined oracle is formed. The supposition expects the first form, elimination by simulation, with the simulation exact and no parameter loss, and the substitution cost filed as collapse given, cost unexamined in the paper, with no exponent priced or bounded in this cycle.

Point 3. Neither Lemma 68 nor Lemma 69 contains any extension, field, or degree machinery, so any algebrization pricing of the combined object remains a project side obligation, not a paper result.

Point 4. The filing is one scoping record at sound with notes over its extraction scope, plus the premise refiled unchanged at unknown with one unpinned dependency only, and the checker over the two records returns no code on the scoping record and that one code on the premise record.

<!-- Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026 -->
