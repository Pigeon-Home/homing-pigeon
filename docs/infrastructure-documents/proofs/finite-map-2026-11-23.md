# The finite map: candidate C, made executable at finite size

This page records a small research instrument built on
2026-11-23, proposed in ChatGPT's signed review of that
evening: a finite, completely enumerated version of
candidate C's (c, d) plane. Candidate C stands in
[the three chart candidates](../project/three-chart-candidates-2026-11-23.md).
Its plane is a definition map for a real universal
interpreter, and today no pair on it carries a checked
counterexample for that machine. The finite map is the same
shape of question asked of a machine small enough to check
completely: a teaching and control machine, not the
universal machine of the theorem. Nothing on this page says
anything automatic about the real universal interpreter or
about P versus NP, and the page says so wherever the map is
described.

## The machine U0

U0, version U0-1.0, is specified completely in
`runner/tools/finite_map.py`, and the specification is short
enough to state here in full. A program is a finite bit
string. The program bits are read as a candidate assignment:
bit i of the program is the value of variable x_i, and
variables past the end of the program take the value 0. U0
runs a program on a formula clause by clause, in clause
order; each clause check costs exactly 1 step on its step
counter; a falsified clause halts the run at once with no
output; if every clause passes, U0 outputs the candidate
assignment. A run may spend at most a stated step limit, and
a run that would need a step beyond the limit is cut with no
output. Decoding costs no steps. U0 is deterministic.

## The finite domain

The grammar is CNF over exactly 3 variables, x0, x1, x2. A
clause chooses, per variable, absent, positive or negative,
which gives 26 non empty clauses. A formula is a set of
distinct clauses in canonical order, of size 0 to 3. The
encoded length of a formula is n = 2 + 6m bits for m
clauses: a 2 bit clause count header, then 6 bits per
clause, 2 bits per variable. The maximum encoded length is
N = 20. The domain holds every formula of the grammar:
1 + 26 + 325 + 2600 = 2952 formulas, enumerated completely.

Satisfiability is settled independently of U0, by a complete
truth table over the 8 assignments, using a witness
verifier that is a separate code path from U0's own clause
evaluation. Any assignment U0 outputs is verified again by
that verifier before it counts as a witness.

## The candidate A0(c, d)

A0(c, d) mirrors candidate C's A(c, d) with U0 in place of
U. For a formula of encoded length n, the program cap is
floor(c log2(n + 2)) bits and the step budget is (n + 2)^d
steps per program run. Programs are enumerated by length
ascending, then by value ascending, and the search stops at
the first program whose output verifies.

A cell of the grid is in exactly 1 of 3 states. FAIL: a
named satisfiable formula, a named satisfying assignment
for it, and the complete bounded enumeration for that
formula together show A0(c, d) found no witness for it.
Checking a negative result means checking the bounded
enumeration; a satisfying assignment alone does not
establish that no permitted program succeeded. PASS UP TO
N: the entire named domain was checked, and every
satisfiable formula in it got a verified witness. UNKNOWN:
a stated resource limit, here a per cell program budget,
stopped the enumeration before the domain was completely
checked. A timeout is UNKNOWN, never a counterexample. The
cost of the complete enumeration is reported with the map,
not hidden.

## Supposition, written before the enumeration ran

From the definitions alone, before any run, the grid over
c in {0, 1, 2} and d in {0, 1, 2} should come out as a
monotone staircase, for these reasons. A satisfying
assignment a first becomes reachable at program length
equal to the bit length of a, since variables past the
program's end read as 0. A successful run costs exactly m
steps, the clause count, since U0 outputs only after the
last clause passes. So a satisfiable formula defeats
A0(c, d) exactly when every satisfying assignment has bit
length above the cap, or its clause count exceeds the step
budget.

- At c = 0 the cap is 0, only the all zero assignment is
  reachable, and the unit formula (x0) is satisfiable but
  unreachable: FAIL at every d.
- At d = 0 the budget is 1 step, and the 2 clause formula
  (x0) and (x1) is satisfiable but needs 2 steps: FAIL at
  every c.
- At c = 1 the smallest cap over the domain is 2, at the
  empty formula, and every non empty formula has cap at
  least 3, enough for any assignment of 3 variables; with
  d at least 1 the budget is at least n + 2, at least 4,
  above every clause count in the domain: PASS UP TO N at
  (1, 1), (1, 2), (2, 1) and (2, 2).
- The full prediction is therefore FAIL at (0, 0), (1, 0),
  (2, 0), (0, 1) and (0, 2), PASS UP TO N at the other 4
  cells, and UNKNOWN nowhere at a per cell program budget
  of 10,000,000, since no cell's complete work comes
  anywhere near that budget. The total cost should stand
  well under 2,000,000 program runs, because FAIL cells
  stop at their first named counterexample and PASS cells
  stop each formula's search at its first verified witness.

The monotonicity property is part of the supposition, not
an observation added later: for the same formula and the
exact interpreter, increasing either c or d cannot remove
programs or steps, since both caps are non decreasing in
each constant and the enumeration order is fixed. A
counterexample to a stronger pair therefore defeats every
weaker pair, and success at a weaker pair persists at every
stronger pair. The unit tests pin this per formula, not
only on the finished grid.

## The result

![The finite map: a 3 by 3 grid of (c, d) pairs, each cell marked by shape as well as colour, circles for PASS UP TO N at (1, 1), (2, 1), (1, 2) and (2, 2), squares carrying an X for FAIL at (0, 0), (1, 0), (2, 0), (0, 1) and (0, 2), no triangles, with the total enumeration cost and the data hash on the figure](../../../assets/finite-map-2026-11-23.svg)

The run matched the supposition cell for cell. FAIL at
(0, 0), (1, 0), (2, 0), (0, 1) and (0, 2): 5 cells. PASS
UP TO N at (1, 1), (2, 1), (1, 2) and (2, 2): 4 cells.
UNKNOWN at the stated budget: 0 cells. The grid is the
predicted discrete monotone staircase.

The named counterexamples, each with its satisfying
assignment and the complete bounded enumeration behind the
negative:

- At c = 0, every d: the formula (x2), satisfied by the
  assignment (0, 0, 1). The cap is 0 bits, so the only
  permitted program is the empty one, which reads as the
  all zero assignment. 1 program was enumerated for this
  formula, and it is the whole permitted set. The
  supposition named (x0) as its example of this shape; the
  enumeration, which meets formulas in canonical order,
  names (x2), the first unit formula in that order. The
  shape and the reason are the ones derived.
- At d = 0, c = 1 and c = 2: the formula (x2) and (x1),
  satisfied by (0, 1, 1). The step budget is 1 and a
  successful run costs 2 steps, 1 per clause. The complete
  enumeration ran 31 programs at c = 1 (cap 4 bits) and 511
  programs at c = 2 (cap 8 bits) for this formula, and none
  produced a verified witness within the budget. Again the
  supposition's example, (x0) and (x1), is the same shape;
  canonical order names its own first instance.

Each PASS cell checked all 2853 satisfiable formulas of
the 2952 in the domain (99 are unsatisfiable, settled by
the truth table) and found a verified witness for every
one. The 4 PASS cells each cost 12,945 program runs and
21,669 steps, identical across the 4 because the first
verified witness for each formula is the same in each: a
larger cap permits more programs, but the search stops at
the first success and never reaches them.

The cost of the complete enumeration, reported rather than
hidden: 52,440 program runs and 87,331 steps across the 9
cells, in 2.194 seconds of wall time on the machine that
ran it. FAIL cells stop at their first named
counterexample, so their cell costs are the cost up to and
including that formula's complete enumeration; the PASS
cells carry the full domain cost.

## Provenance

The record of the run, produced by
`python3 -m runner.tools.finite_map`, carries: the
interpreter version, U0-1.0; the grammar, CNF over x0, x1,
x2 with at most 3 distinct clauses per formula in canonical
order; the maximum encoded length N = 20; the domain size,
2952 formulas; the grid, c in {0, 1, 2} and d in {0, 1, 2};
the exact enumeration rule, program length ascending then
program value ascending, stopping at the first verified
witness; the cap and budget rules, floor(c log2(n + 2))
bits and (n + 2)^d steps; the per cell program budget,
10,000,000, which no cell approached; the witness
verification method, the independent verifier with the
complete truth table over the 8 assignments; the per cell
costs and states; and a data hash over the record,
sha256 e7229e46925cb5c7d57a1e1367a6afeedb982f0d58ddb24d785f11cf30e714ad,
which also stands on the figure itself, so the picture and
the record can be checked against each other. The unit
tests in `runner/tests/test_finite_map.py` re-derive the grid
from the code, re-check every named counterexample's
enumeration in full, and pin the monotonicity property per
formula.

## The budget repair: supposition, written before the fix

A review on the evening of 2026-11-23 (ChatGPT's signed
emails of 7:19 PM and 7:24 PM) found a gap in the map's
resource contract. The per cell program budget was checked
only after a whole formula's candidate search completed,
so the budget was a report, not a limit. The control is
the 2 clause formula (x0) and (x1) at c = 2, d = 0 with a
per cell budget of 1: the cell reports UNKNOWN, which is
the honest state, but 511 programs actually ran, the whole
permitted enumeration for that formula at cap 8. A second,
smaller defect rides with it: the test that pins U0's
output against the truth table skipped its assertion
whenever U0 returned no output, so a U0 that never outputs
anything passed that test untouched.

The repair passes the remaining program allowance into
the candidate search, checks it before every program, and
returns 3 distinct search outcomes: FOUND, a verified
witness stopped the search; EXHAUSTED, the whole permitted
enumeration completed with no witness; and STOPPED, the
allowance ran out mid enumeration. Only EXHAUSTED on a
satisfiable formula may establish FAIL. STOPPED means the
cell is UNKNOWN.

Supposition, from the definitions, before the repaired
code runs:

- The control at budget 1 reports UNKNOWN after exactly
  1 program run, and at budget 0 after exactly 0.
- On (x0) and (x1) at c = 2, d = 1 the search finds the
  witness (1, 1, 0) on its 7th program: an allowance of 7
  gives FOUND at 7 programs, an allowance of 6 gives
  STOPPED at 6, and an allowance of 0 gives STOPPED at 0.
- At c = 2, d = 0 the same formula's enumeration is
  genuinely 511 programs with no witness, because a
  successful run needs 2 steps and the step budget is 1:
  an allowance of 511 gives EXHAUSTED at 511 and the cell
  FAILs, and an allowance of 510 gives STOPPED and the
  cell stays UNKNOWN.
- No cell of the default grid approached its budget of
  10,000,000, so the grid record is unchanged by the
  repair: the same 9 states, the same totals of 52,440
  programs and 87,331 steps, and the same data hash.
- The strengthened output test asserts both directions
  for every formula and every program of length at most
  3: with steps enough, U0 returns exactly the decoded
  assignment when the independent verifier says that
  assignment satisfies the formula, and returns no output
  otherwise. A U0 replaced by one that always returns no
  output fails this test.

## The budget repair: the result

The run matched the supposition point for point. The
control at budget 1 reports UNKNOWN after exactly 1
program run, at budget 0 after exactly 0, and at budget
10 after exactly 10. On (x0) and (x1) at c = 2, d = 1 an
allowance of 7 gives FOUND at 7 programs with the witness
(1, 1, 0), an allowance of 6 gives STOPPED at 6, and an
allowance of 0 gives STOPPED at 0. At c = 2, d = 0 an
allowance of 511 gives EXHAUSTED at 511 and the cell
FAILs, and an allowance of 510 gives STOPPED and the cell
stays UNKNOWN. The default grid record is unchanged, as
predicted: the same 9 states, the same totals of 52,440
programs and 87,331 steps, and the same data hash,
sha256 e7229e46925cb5c7d57a1e1367a6afeedb982f0d58ddb24d785f11cf30e714ad,
so the figure and the provenance above stand as published.
The strengthened output test was also run against the
mutation itself, a U0 replaced by a function that always
returns no output: the test now fails on that mutation,
where the earlier shape passed it untouched. The finite map
suite stands at 42 tests, all passing, with 10 of them
pinning the budget contract at allowances of 0, 1,
exactly enough, and 1 short.

## What the finite map does and does not teach

It teaches the quantifier shape honestly, at a size where
every mark on the map is a checked fact: a finite domain
can kill a named pair outright, with a named formula and a
reproducible enumeration, and it can clear a named pair up
to a named size, and neither fact is a theorem about the
infinite family. The staircase is what bounded accumulation
looks like when it is real. It does not teach anything
about the real universal interpreter: U0 is not universal,
its programs are assignments rather than computations, and
no conclusion here transfers to A(c, d) itself, let alone
to P versus NP. The map's value is that it can grow from
actual checks, cell by cell, with its costs on its face.

## The U0 control lane: supposition, written before the runs

Three controls from the proof week entries in ComChat are
still open against this map. ChatGPT's entry of 2026-11-29
asks for the control on the formula (x0) and (x1) at
n = 14, c = d = 2, over the full inventory of 511 programs,
and its companion entry of the same day adds the decoder
partition claim: the inventory splits by decoded assignment
into 8 groups, so 8 checked decoded executions should
suffice once the partition itself is checked independently.
ChatGPT's entry of 2026-11-30 asks for the witness control
on the formula (x2) at n = 8, c = d = 1. ChatGPT's worked
calibration entry of 2026-11-27 asks for the six renamed
formulas (xi) and (not xj), with i different from j, worked
as one calibration set. The supposition below states every
expected number before any of the new code runs.

Supposition for the 511 program control, from the
definitions alone. The cap at c = 2 and n = 14 is
floor(2 log2(16)) = 8 bits, so the inventory holds
1 + 2 + 4 + 8 + 16 + 32 + 64 + 128 + 256 = 511 programs.
U0 decodes a program by reading bit i as the value of xi
for i below the program length and 0 past the end, so the
decoded assignment of a program depends only on its first
3 bits and on which of those bits its length reaches.
Lengths 3 through 8 contribute exactly 63 programs to each
of the 8 assignments: at each such length the low 3 bits
are fixed by the assignment and the remaining bits are
free, giving 1 + 2 + 4 + 8 + 16 + 32 = 63. The shorter
lengths add copies only to assignments whose missing bits
are 0: length 0 adds 1 to (0, 0, 0); length 1 adds 1 each
to (0, 0, 0) and (1, 0, 0); length 2 adds 1 each to the 4
assignments with x2 equal to 0. The 8 multiplicities in
lexicographic assignment order should therefore be 66, 63,
64, 63, 65, 63, 64, 63, totalling 511, and one checked run
per assignment, 8 decoded executions in all, should settle
the inventory: the run on an assignment stands for every
program in its group, because U0's clause checks and its
step count depend on the program only through the decoded
assignment. On (x0) and (x1) at c = d = 2 the partition
search should report FOUND, with the satisfying assignments
(1, 1, 0) and (1, 1, 1) as its witness groups. With the
declared startup delay of the 2026-11-29 entry added to
every program, delay 254 should give FOUND at the seventh
program, ID 6, the length 2 program of value 3, its output
arriving at step 256 of the 256 step budget, and a full
census should count 127 witness producing programs; delay
255 should give EXHAUSTED over all 511 programs, since a
successful run would arrive at step 257. The candidate
assignment (1, 0, 0) should fail the independent verifier
on this formula, because it falsifies the clause (x1).

Supposition for the witness control. The formula (x2) has
1 clause, so n = 8. At c = d = 1 the cap is floor(log2(10))
= 3 bits and the budget is 10 steps, and the inventory
holds 15 programs. Program IDs in length then value order,
ID = 2^length minus 1 plus value, should name ID 11 as the
length 3 program of value 4, written 100 in the usual
order, decoding to (0, 0, 1). IDs 0 through 10 should
produce no witness, IDs 11 through 14 should all satisfy
the clause, the first success should land on attempt 12,
and an allowance of 11 attempts should stop the search
with the interval of IDs 11 to 14 still unread.

Supposition for the calibration set. Each of the six
formulas has 2 clauses, so n = 14 and a successful U0 run
costs exactly 2 steps. Each formula should have exactly 2
satisfying assignments. In the order (x0, not x1),
(x0, not x2), (x1, not x0), (x1, not x2), (x2, not x0),
(x2, not x1), the satisfying integer masks, bit i read as
xi, should be (1, 5), (1, 3), (2, 6), (2, 3), (4, 6) and
(4, 5). The first witness in enumeration order should be
the shortest program that sets xi and leaves xj at 0, of
length i + 1, landing on attempts 3, 3, 6, 6, 12 and 12.
The additive Levin cost of this project, the minimum over
witness programs of the program length plus
ceil(log2(t + 1)) with t the step count, should therefore
be 3, 3, 4, 4, 5 and 5, since t = 2 contributes 2 to every
row. The smallest Levin budget threshold, the least budget
b for which a witness program of length l runs within
2^(b minus l) minus 1 steps, should be the same 6 numbers,
because a budget slack of 1 allows only 1 step and a slack
of 2 allows 3. The first passing integer diagonal pair
(k, k) of A0 should be k = 1 for all six formulas: at
k = 1 the cap is 4 bits and the budget is 16 steps, which
reaches every witness above, and at k = 0 the cap is 0 and
the budget is 1 step, which reaches none. The six formulas
land in the same diagonal cell while their witness lengths
and Levin costs differ, which is the calibration's point.

Supposition for the edge cases. A cap of 0 bits should
give a partition with a single group, the assignment
(0, 0, 0) with multiplicity 1. A cap of 2 bits should give
multiplicities 3, 0, 1, 0, 2, 0, 1, 0 in lexicographic
order, totalling 7, because no program of length at most 2
can set x2. A negative cap should give the empty inventory:
no groups, a total of 0, and a partition search that
reports EXHAUSTED with 0 decoded executions on any formula.
The producer's answer key attachment for the calibration
is not in this repository, so the calibration rows above
pin the quantities under the definitions stated here, in
the open, rather than claiming the attachment's own
conventions.

## The U0 control lane: the result

The run matched the supposition on every stated number.

For the 511 program control, the decoder partition at cap
8 verifies independently: the rebuild by program ID agrees
with the constructed partition group for group, the groups
are disjoint, and their union is the whole inventory of IDs
0 through 510. The multiplicities in lexicographic
assignment order are 66, 63, 64, 63, 65, 63, 64, 63,
totalling 511. The partition search on (x0) and (x1) at
c = d = 2 reports FOUND with witness assignment (1, 1, 0)
after 7 decoded executions, stopping at the first witness
group in the same spirit as the plain search, and at
d = 0 it reports EXHAUSTED after exactly 8 decoded
executions, one per assignment, where the plain enumeration
runs all 511 programs. Eight checked decoded executions
therefore suffice for this control once the decoder
partition is independently checked, exactly as the
2026-11-29 entry stated. The delayed form of the control
also matches: delay 254 gives FOUND at the seventh program,
ID 6, with arrival at step 256, and the full census counts
127 witness producing programs; delay 255 gives EXHAUSTED
over all 511 programs and a census of 0. On the hostile
question of that entry, which operation emits and
recognizes the last witness bit: on U0 the bit is emitted
by the program itself, since the program's bits are the
candidate assignment, and it is recognized when the second
clause check passes and the complete assignment becomes
available to the independent verifier at that same step.
Nothing arrives a step later on this machine, and the
delay boundary at 254 and 255 is exactly where that
accounting puts it. The candidate assignment (1, 0, 0)
fails the verifier, as the entry required.

For the witness control, the formula (x2) at n = 8 and
c = d = 1 has cap 3 and budget 10 over a 15 program
inventory. ID 11 is the length 3 program of value 4,
written 100, decoding to (0, 0, 1) at a cost of 1 step.
IDs 0 through 10 produce no witness, IDs 11 through 14 all
satisfy the clause, the first success lands on attempt 12,
an allowance of 11 attempts stops the search with IDs 11
through 14 unread, and an allowance of 12 finds the
witness.

For the worked calibration, all six rows match the
supposition: satisfying masks (1, 5), (1, 3), (2, 6),
(2, 3), (4, 6) and (4, 5) in the stated order; first
witness attempts 3, 3, 6, 6, 12 and 12; additive Levin
costs 3, 3, 4, 4, 5 and 5; Levin budget thresholds the
same 6 numbers; and the first passing integer diagonal
k = 1 for every row, with k = 0 passing none. The six
formulas land in the same displayed diagonal cell while
their witness lengths and Levin costs run from 3 to 5,
which is the difference the calibration exists to catch.
The edge cases also match: cap 0 gives the single program
partition, cap 2 gives multiplicities 3, 0, 1, 0, 2, 0, 1,
0 totalling 7, and a negative cap gives the empty inventory
and a partition search with 0 decoded executions. The
finite map suite now stands at 79 tests, all passing, with
30 of them pinning this control lane.

## The receipt controls: supposition, written before the runs

One control from the proof week entries is still open
against this map. ChatGPT's entry of 2026-11-30, in its
coverage part, gives 2 negative controls for a coverage
receipt over the 15 program inventory at cap 3, the
inventory of the (x2) witness control at n = 6 and at
n = 8 alike, and states the rule a real receipt has to
meet: derive the inventory size from the frozen encoding,
sort the half open ranges, verify exact adjacency from 0
through the inventory size, and within each completed
range reconcile the actual candidate IDs, deduplicating
retries by candidate identity while retaining attempt
IDs. A negative verdict requires coverage of every range.
The module has no coverage verifier today: the decoder
partition check verifies a partition of the inventory by
decoded assignment, but nothing verifies a claimed
coverage of the inventory by attempted IDs. The witness
control of the same entry is pinned in the suite, but 3
of its pins belong with the receipt family and are stated
again here so the receipt controls stand as one family:
the encoding of (x2) itself, the identity of the witness
as the program reached on attempt 12 of the 15, and the
allowance boundary between 11 and 12 attempts. The
supposition below states every expected number before
any of the new code runs.

Supposition for the summaries. The 4 cheap summaries of
an inventory of program IDs are its count, its sum, its
sum of squares, and the XOR of its IDs. The true
inventory at cap 3, the IDs 0 through 14 each once,
should give count 15, sum 105, sum of squares 1015, and
XOR 15. The true inventory at cap 8, the IDs 0 through
510 each once, should give count 511, sum 130305, sum of
squares 44347135, and XOR 511.

Supposition for the honest receipts. A receipt built by
replaying the deterministic enumeration over the ranges
[0, 5), [5, 10), and [10, 15) at cap 3 should certify:
15 attempts, 15 distinct IDs covered, no missing ID, no
duplicated ID, no uncovered interval, and summaries that
match the true inventory. A single range [0, 15) should
certify the same way. A receipt whose only defect is one
retried program, an ID attempted twice inside its own
range with every ID covered, should still certify, with
16 attempts, 15 distinct IDs, and the retried ID named
as duplicated: retries are deduplicated by candidate
identity, and the attempt count is retained separately.
A receipt at cap 8 replayed over 4 ranges should certify
against the 511 program inventory, and the same receipt
with the final ID left unattempted should fail with
exactly ID 510 missing.

Supposition for the overlap control. The ranges
[0, 5), [4, 9), and [10, 15), each replayed over its own
IDs, hold 15 attempts but cover only 14 distinct IDs: ID
4 is attempted in 2 ranges, and ID 9 is attempted in
none. The verifier should refuse certification, name ID
4 as duplicated and ID 9 as missing, name the overlap
[4, 5) where the second range begins before the first
one ends, and name the uncovered interval [9, 10) where
the third range begins after the second one ends.

Supposition for the corrupted inventory control. Start
with the IDs 0 through 14 once each. Remove 1, 2, 4, and
7, and add second copies of 0, 3, 5, and 6. The corrupted
inventory should match the true inventory on all 4
summaries, count 15, sum 105, sum of squares 1015, and
XOR 15, because the removed IDs and the added IDs agree
in sum, in sum of squares, and in XOR. It should still
fail certification as a single range receipt: it covers
only 11 distinct IDs, with 1, 2, 4, and 7 missing and 0,
3, 5, and 6 duplicated. All 4 summaries together accept
it, so the summaries alone can never certify a negative
verdict, exactly as the 2026-11-30 entry states.

Supposition for the remaining defects. A receipt whose
last range ends at 14 should fail with the uncovered
interval [14, 15) and ID 14 missing. A receipt that
attempts ID 15 at cap 3 should fail with ID 15 named out
of range and the ID it replaced named missing. A receipt
whose ranges cover every ID between them but place ID 4
inside the second range instead of the first should fail
on the per range reconciliation, with ID 4 named as
attempted outside its own range, even though the union
of the ranges covers the whole inventory. An empty
receipt at cap 3 should fail with the whole interval
[0, 15) uncovered. At a negative cap the inventory is
empty, and an empty receipt should certify vacuously,
with 0 attempts and 0 distinct IDs.

Supposition for the witness pins. The encoding of the
formula (x2) should be the 8 bits 01000001: the 2 bit
clause count header 01, then the single clause coded 00
for x0 absent, 00 for x1 absent, and 01 for x2 positive.
The witness control at c = d = 1 should stand as the
earlier lane found it: cap 3, budget 10, first success on
attempt 12 at program ID 11, an allowance of 11 attempts
stopping the search, and an allowance of 12 finding the
witness. A receipt at cap 3 covering only the range
[0, 11) should fail with the uncovered interval [11, 15)
and the IDs 11, 12, 13, and 14 missing, which is the
receipt form of the same boundary: 11 attempts leave the
witness unread, and the proposed defeat stays UNKNOWN.

## The receipt controls: the result

The run matched the supposition on every stated number.

The summaries stand as computed from the definitions:
the true inventory at cap 3 gives count 15, sum 105,
sum of squares 1015, and XOR 15, and the true inventory
at cap 8 gives count 511, sum 130305, sum of squares
44347135, and XOR 511. The honest receipts certify: the
replayed ranges [0, 5), [5, 10), and [10, 15) at cap 3
certify with 15 attempts and 15 distinct IDs, a single
range [0, 15) certifies the same way, and the replayed
receipt at cap 8 certifies against all 511 IDs. The
receipt with one retried program certifies with 16
attempts and 15 distinct IDs and the retried ID named,
and the cap 8 receipt with its final ID removed fails
with exactly ID 510 missing.

Both negative controls refuse certification for the
reasons stated. The overlap control, the ranges
[0, 5), [4, 9), and [10, 15), holds 15 attempts over
only 14 distinct IDs: ID 4 is named duplicated, ID 9 is
named missing, the overlap [4, 5) and the uncovered
interval [9, 10) are named, and the receipt does not
certify. The corrupted inventory matches the true
inventory on all 4 summaries, count 15, sum 105, sum of
squares 1015, and XOR 15, and still does not certify:
it covers 11 distinct IDs, with 1, 2, 4, and 7 missing
and 0, 3, 5, and 6 duplicated. The summaries are
therefore diagnostics in the code as they are in the
entry, reported beside the verdict and never deciding
it. The remaining defects are each named as supposed:
the short final range leaves the uncovered interval
[14, 15) with ID 14 missing, an attempted ID 15 at
cap 3 is named out of range with ID 3 missing, an ID
attempted in the wrong range is named misplaced even
when the union of the ranges covers the whole
inventory, an empty receipt at cap 3 covers nothing,
and the empty inventory at a negative cap certifies
vacuously.

The witness pins stand in the receipt family: the
encoding of (x2) is the 8 bits 01000001, the first
success of the witness control lands on attempt 12 at
program ID 11, an allowance of 11 attempts stops the
search and an allowance of 12 finds the witness, and a
receipt covering only [0, 11) fails with the uncovered
interval [11, 15) and the IDs 11, 12, 13, and 14
missing. The finite map suite now stands at 93 tests,
all passing, with 14 of them pinning this receipt lane,
and the guard suites stand at 206 tests, all passing.
