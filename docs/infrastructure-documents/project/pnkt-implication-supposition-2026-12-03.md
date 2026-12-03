# The pnKt premise: supposition for the implication to the companion statement R(c)

## What is to be settled

This supposition is stated before the derivation is filed. It concerns the first of the two open points the section 6.1 record of cycle 26 left named: whether the worst case symmetry premise of Goldberg and coauthors, ECCC TR26-290, Theorem 2 item 1, formally implies the Claim 64 companion statement R(c). The second open point, the Corollary 72 constant question of the cycle 27 audit, is carried as a named sub question only.

The premise: there exists c0 greater than 0 such that for all large enough n and all x and y of length n, pnKt(x, y) is at least pnKt(x) plus pnKt(y given x) minus (log n) to the c0.

R(c): for a fixed c greater than 1, for all but finitely many m, for all v of length m and all u of length n with m at most n at most 2 to the m to the 1 over 2c, pnKt(u, v) is at least pnKt(u) plus pnKt(v given u) minus m over 4.

## The supposition

1. The premise implies R(c) for every c at least max(2 c0, 2), by a project derivation whose only tools are padding conversions at the inner measure level: a deterministic output postprocessing between a string and its zero padded form, a witness handling step that runs the original program and lets its own halting carry the bound, and a randomness prefix step that rests on the attaining time bound t at most 2 to the s. The total deficit is at most (log n) to the c0 plus O(log n), the window gives log n at most m to the 1 over 2c, so the deficit is at most m to the 1 over 4 plus O of m to the 1 over 2c, below m over 4 for all sufficiently large m. The implication holds in this qualified form only, for large c, not for the same c.
2. The filing is a conditional implication only: the premise stays unknown, R(c) stays unproved, and what closes is the cycle 26 open point in its qualified form.
3. The constant sub question stands unchanged and open: nothing in this derivation bounds the Corollary 72 constant below 4, and the sources read state no explicit simulation constants from which such a bound could be extracted.
4. The derivation relativizes: its conversions are syntactic wrapper programs that work relative to any oracle, so the implication carries no relativizing gap between the premise and R(c) for large c, and it neither settles nor moves the cycle 27 constant question.
5. No proof state changes.

<!-- Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026 -->
