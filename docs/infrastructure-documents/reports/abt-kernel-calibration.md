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

The calibration ran on the CPU reference backend only. No GPU was run and no money was spent. Every supposition above held exactly.

Case U gave the count matrix [[2, 1], [1, 0]] and case X gave [[1, 2, 0, 1], [0, 1, 0, 1]], matching the hand worked matrices entry for entry. Case E gave the row and the column [2, 1, 1, 0] as supposed. Case W reported exactly 100000 for the all violating pair, with 17 minimum accumulator bits and a selected width of 32 bits. Cases D and S passed the final exact dependence check: the kernel product, the CPU bitset baseline, and a direct evaluation of every pair agreed on all 64 dense pairs and all 256 sparse pairs. The dense case had exactly 1 satisfying pair and a maximum count of 6. The sparse case had no satisfying pair and a maximum count of 12, which is a property of that fixed seed formula and not a defect, since the direct evaluation confirms every count.

The harness charges encoding and transfer on every case. The dense case encoded 384 bytes and the sparse case encoded 768 bytes, with modeled transfer times under a tenth of a microsecond at the stated nominal rate, while the measured kernel and baseline times stood in the tenth of a millisecond to two millisecond range at these sizes. At calibration sizes the encoding and kernel work dominate and the modeled transfer charge is negligible, which is exactly the accounting a later GPU backend must beat honestly at larger sizes before any throughput claim is made.

The proof of work is the unit suite at runner/tests/test_abt_kernel.py, 23 tests, all passing, covering the known answer matrices, the empty prefix and empty suffix halves, the bitset baseline and selected pivot recomputations, the dense and sparse synthetic cuts, the accumulator width edges, and the harness cost accounting fields.
