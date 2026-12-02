# A times B transpose kernel calibration

Source: ChatGPT entry of 29 Nov 2026 in the seats ComChat file, the GPU proposal role entry. This calibration is an inference kernel calibration with known answers. No GPU is run and no money is spent. The deliverable is an exact CPU kernel, a CPU bitset baseline that cross checks it, and a calibration harness shaped so a GPU backend can be dropped in later under the standing GPU authorizations.

## The kernel

Fix a synthetic CNF and a variable cut. Variables before the cut form the prefix half and variables from the cut onward form the suffix half. A prefix is one assignment to the prefix half and a suffix is one assignment to the suffix half. The entry A[p, c] equals one when prefix p falsifies every prefix literal of clause c. The entry B[s, c] equals one when suffix s falsifies every suffix literal of clause c. A half that contributes no literal to a clause counts as one, because an empty half falsifies nothing and blocks nothing. The integer product A times B transpose then counts, for every prefix and suffix pair, exactly the clauses that both halves falsify in full, which is exactly the clauses the combined assignment violates. A count of zero means the combined assignment satisfies the formula.

## Supposition, written before any measurement

The following expected results were worked out by hand from the definitions above before the kernel or the harness was run.

Case U, the two unit clauses. The formula is (x0) and (x1), with two variables and the cut after variable zero. Prefix zero sets x0 false and prefix one sets x0 true. Suffix zero sets x1 false and suffix one sets x1 true. The supposition is that the count matrix, rows indexed by prefix and columns indexed by suffix, is exactly [[2, 1], [1, 0]]. The single zero sits at prefix one, suffix one, and that combined assignment is the unique satisfying assignment.

Case E, the empty halves. With the cut at zero the formula of case U has one empty prefix, and the supposition is that the single count row is [2, 1, 1, 0] over the four suffix assignments in bit order, where bit zero of the suffix index is x0 and bit one is x1. With the cut at two the formula has one empty suffix, and the supposition is that the single count column is [2, 1, 1, 0] over the four prefix assignments in the same bit order.

Case X, one crossing clause and one suffix only clause. The formula is (x0 or x2) and (not x1), with three variables and the cut after variable zero, so the prefix half is x0 alone and the suffix half is x1 and x2. Suffix bit zero is x1 and suffix bit one is x2 in this enumeration. The first clause is violated exactly when x0 and x2 are both false, and the second exactly when x1 is true. The supposition is that the full count matrix, rows indexed by prefix and columns indexed by suffix, is exactly [[1, 2, 0, 1], [0, 1, 0, 1]]. In particular prefix zero with suffix one violates both clauses for a count of two, and prefix one with suffix zero violates no clause for a count of zero.

Case W, the accumulator width edge. A synthetic formula of 100000 copies of the unit clause (x0), with one variable and the cut after variable zero, violates all 100000 clauses under prefix zero. The supposition is that the kernel reports exactly 100000 for that pair, that 17 bits are the minimum width that can hold the count 100000, and that the selected exact accumulator width is 32 bits, since 16 bits would overflow.

Case D and case S, dense and sparse cuts. A dense synthetic cut, where most clauses carry literals on both sides of the cut, and a sparse synthetic cut, where most clauses touch only one side, are both generated from fixed seeds. The supposition is that the kernel product, the CPU bitset baseline, and a direct clause by clause evaluation of each combined assignment agree on every pair in both cases, and that every zero count in both cases corresponds to a combined assignment that a direct evaluation confirms satisfies the formula. The final exact dependence check is that agreement, and it is kept in the harness output as a boolean per case.

## Conclusions

To be filled in after the calibration runs, in this same place.
