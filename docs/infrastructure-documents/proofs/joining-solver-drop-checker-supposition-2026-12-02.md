# The exact 2-CNF drop checker for the joining solver: supposition and record

## Source of the work

ChatGPT, 29 Nov 2026, in the ComChat entry titled "exact 2-CNF drop checker and its sharp limit", proposed a stronger drop rule checker for the joining solver in `runner/tools/joining_solver.py`. This page records the supposition before the implementation was measured, and the conclusions after the tests ran, in the same place.

## The rule being checked

Fix a cut of the joining solver. Every residual in view shares one suffix formula `B`, and each residual adds a conjunction of its own suffix unit literals. Write `U_D` for the units of the dropped residual and `U_i` for the units of kept residual `i`. A residual is satisfied by a suffix assignment when the assignment satisfies `B` and every unit of that residual.

The drop preserves extendibility under every later suffix restriction exactly when every suffix assignment satisfying the dropped residual also satisfies at least one kept residual. In logical form, the dropped residual implies the disjunction of the kept residuals. A suffix assignment that satisfies the dropped residual and falsifies at least one unit of every kept residual is a finite counterexample, and its existence is exactly the unsafe case.

## The checker shape

The checker in `runner/tools/joining_solver.py`, named `check_drop_2cnf`, follows the construction of the source entry.

1. Kept rows that are already dead under `B` are dropped from the row list, because a suffix assignment satisfying `B` escapes such a row automatically.
2. Each live kept row contributes one avoidance clause, the disjunction of the negations of its units. A kept row with no units covers every suffix assignment, so the verdict is safe at once.
3. Avoidance clauses are simplified with the literals fixed by the dropped units. A clause satisfied by the dropped units removes its row. A clause that becomes empty means its row covers the dropped residual, so the verdict is safe.
4. Every remaining avoidance clause of length at most two is absorbed into the working base, together with `B` and the dropped units. Satisfiability of that base is decided exactly with an implication graph and strongly connected components, the standard 2-SAT method.
5. Each remaining wider avoidance clause becomes one part of a compatibility graph. A vertex is one literal of the clause that is feasible with the working base. An edge joins literals from different parts when the pair is feasible with the working base. An uncovered suffix exists exactly when a clique takes one vertex per part, and the search verifies a candidate clique jointly against the working base before it builds a witness.
6. A verdict of unsafe is certified only by a concrete suffix assignment. The checker evaluates that assignment independently against `B`, the dropped units, and every original kept row before it returns the verdict.
7. The clique search carries a node cap. A search that passes the cap returns unknown rather than guessing either way.
8. Input outside the stated scope is refused. A base clause wider than two literals raises an error, and the width three Horn guard of the source entry is the named control for that boundary.

## Supposition, written before the tests ran

The tests were expected to find all of the following.

- On random small instances, the checker verdict agrees with brute force enumeration of every suffix assignment whenever the verdict is safe or unsafe, and every unsafe verdict carries a witness that the independent evaluation inside the test confirms.
- The positive control of the source entry holds: two parts of three vertices each with exactly one compatible pair give an unsafe verdict whose witness sets that pair of vertex variables true, and removing the single edge gives a safe verdict.
- The width three Horn guard `(¬x ∨ ¬y ∨ z) ∧ (¬z ∨ ¬w)` is refused as out of scope, because its first clause is wider than two literals, even though every pair of assumptions among `x`, `y`, and `w` is feasible while the triple is impossible.
- A capped search on an instance whose clique search needs more nodes than the cap returns unknown, and the same instance with a generous cap returns a definite verdict.
- Degenerate shapes behave as the rule states: a dead dropped residual is safe, a kept row with no units makes the drop safe, a dead kept row changes nothing, and an empty kept list with a live dropped residual is unsafe with a witness drawn from the dropped residual itself.
- Malformed input in any field raises an error rather than returning a verdict: a zero literal, a non integer literal, a base clause wider than two, a boolean literal, and a non positive search cap among them.

## Conclusions against the supposition

This section is written after the tests ran. Its text stands below the implementation record.

Every expectation in the supposition held, at the sizes the tests name.

- The checker stands in `runner/tools/joining_solver.py` as `check_drop_2cnf`, with `verify_drop_witness` as the independent evaluation the checker itself runs before it certifies an unsafe verdict. The proof of work stands in `runner/tests/test_joining_solver_drop_checker.py`, at 55 tests, and the joining solver suites together run 67 tests, all passing.
- On the seeded random batches, 300 instances with narrow rows and 200 instances with wide rows, the verdict agreed with brute force enumeration every time, and every unsafe witness passed the independent evaluation written in the test file. Both batches were real mixes of safe and unsafe verdicts.
- The one edge control behaved as the supposition stated. With exactly one compatible pair the verdict is unsafe and the witness sets variables 1 and 4 true. With the edge removed the verdict is safe. With the search cap at one node the verdict is unknown, and with a generous cap the same instance is unsafe.
- The width three Horn guard is refused with an error, as the supposition stated, and a companion test pins the underlying fact: each pair of assumptions among `x`, `y`, and `w` has a reading of the guard formula, and the triple has none under either value of `z`.
- The degenerate shapes all behaved as the rule states, including the dead dropped residual, the covering row with no units, the dead kept row, and the empty kept list.
- Two failures during the work were failures of the test file, not of the checker, and both are worth recording. The brute force helper in the test first asked whether every kept row was satisfied at once, where the definition asks whether any kept row is satisfied, and the guard control first set `z` false on the pair that needs `z` true. Both corrections were to the test, and the full family then passed without a change to the checker.
- The module parses under the Python 3.9 grammar and keeps its postponed annotations import, which is the subject of the separate backlog item on the annotation guard. That item was already fixed on main before this lane began, in the commit titled "tools: defer joining solver annotations for the 3.9 floor", so this lane changed nothing for it.

What this artifact does not establish: no asymptotic claim, and no verdict on any instance whose clique search passes its cap, where the answer is unknown by design. The parameter of the source entry stands as stated there: the unsafe question is hard in the number of wide rows, and the checker is exact only inside its cap and its 2-CNF scope.
