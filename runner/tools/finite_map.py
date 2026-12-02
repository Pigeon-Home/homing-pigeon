"""The finite map: an executable, fully enumerated miniature
of candidate C's (c, d) plane.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

Candidate C (docs/infrastructure-documents/project/
three-chart-candidates-2026-11-23.md) defines, for a universal
interpreter U, the machine A(c, d): enumerate every U program
of length at most c log2(n + 2), run each on the formula for at
most (n + 2)^d steps, and verify any satisfying assignment
produced. This module builds the finite version of that idea
as a research instrument. The interpreter here is U0, a tiny
deterministic teaching and control machine. It is NOT the
universal machine of the theorem, and nothing this module
computes says anything automatic about the real universal
interpreter or about P versus NP. What it does give is a
small domain where every claim on the map is backed by a
complete, reproducible enumeration whose cost is reported.

U0, version U0-1.0, specified completely:

- A program is a finite bit string. Program bits are read as
  a candidate assignment: bit i of the program is the value
  of variable x_i, and variables past the end of the program
  take the value 0.
- U0 runs a program on a formula clause by clause, in the
  formula's clause order. Each clause check costs exactly 1
  step on U0's step counter. If a clause is falsified by the
  candidate assignment, U0 halts at once with no output. If
  every clause passes, U0 outputs the candidate assignment.
- A run may spend at most a stated step limit. A run that
  would need a step beyond the limit is cut, with no output.
  Decoding a program costs no steps. U0 is deterministic:
  same program, same formula, same limit, same result.

The formula grammar, specified completely:

- Formulas are CNF over exactly 3 variables, x0, x1, x2.
- A clause is a choice, per variable, of absent, positive or
  negative: 3 codes per variable, 26 non empty clauses.
- A formula is a set of distinct clauses in canonical
  (sorted) order, of size 0 to 3. The empty formula is
  satisfiable by every assignment and needs 0 steps.
- The encoded length of a formula is n = 2 + 6m bits, where
  m is the clause count: a 2 bit clause count header, then
  6 bits per clause, 2 bits per variable (00 absent, 01
  positive, 10 negative; 11 never occurs). The maximum
  encoded length is N = 20. The domain holds every formula
  of the grammar: 1 + 26 + 325 + 2600 = 2952 formulas,
  enumerated completely by this module.

Satisfiability of each formula is settled independently of
U0 by a complete truth table over the 8 assignments, using
the witness verifier below, which is a separate code path
from U0's own clause evaluation. Any assignment U0 outputs
is verified again by that verifier before it counts.

The candidate A0(c, d) mirrors A(c, d) with U0 in place of U:

- Program cap: floor(c * log2(n + 2)) bits.
- Step budget: (n + 2)^d steps per program run.
- Enumeration order: program length ascending, then program
  value ascending. The search stops at the first program
  whose output verifies.

Cell states, over the whole named domain:

- FAIL: a named satisfiable formula, a named satisfying
  assignment for it, and the complete bounded enumeration
  together show A0(c, d) found no witness for that formula.
  Checking this negative means checking the enumeration;
  the satisfying assignment alone does not establish it.
- PASS UP TO N: every satisfiable formula in the domain was
  checked and A0(c, d) found a verified witness for each.
- UNKNOWN: a stated resource limit (a per cell program
  budget) stopped the enumeration before the domain was
  completely checked. A timeout or a budget stop is UNKNOWN,
  never a counterexample. The program budget is a hard
  limit, not a report: each formula's search receives the
  allowance that remains, checks it before every program,
  and the programs run for a cell never pass the budget.
  One formula's search ends in exactly 1 of 3 outcomes:
  FOUND (a verified witness stopped it), EXHAUSTED (the
  whole permitted enumeration completed with no witness),
  or STOPPED (the allowance ran out mid enumeration).
  Only EXHAUSTED on a satisfiable formula establishes
  FAIL; STOPPED leaves the cell UNKNOWN.

Monotonicity, the property the map exists to show: for the
same formula and the same interpreter, raising c or d never
removes a program or a step, because both caps are
non decreasing in each constant and the enumeration order is
fixed. So a counterexample at a stronger pair defeats every
weaker pair, and a success at a weaker pair persists at
every stronger pair. The grid is a discrete monotone
staircase, with UNKNOWN cells where work is incomplete.

The receipt controls, from the same proof week: a claim
that an inventory of programs was exhausted is a receipt,
a list of half open ranges with the candidate IDs
attempted in each, and this module verifies such a
receipt exactly. The ranges must be adjacent from 0
through the inventory size with no gap and no overlap,
and every ID must have been attempted inside its own
range, with retries deduplicated by candidate identity.
The cheap summaries of a claimed inventory, its count,
its sum, its sum of squares, and the XOR of its IDs, are
carried only as diagnostics: the corrupted control of
the 2026-11-30 entry matches the true inventory on all
4 while covering only 11 of its 15 IDs, so summaries
alone can never certify a negative verdict.
"""

import hashlib
import itertools
import json
import math
import time

U0_VERSION = "U0-1.0"
VARIABLE_COUNT = 3
MAX_CLAUSES = 3
MAX_ENCODED_LENGTH = 20  # N: 2 + 6 * MAX_CLAUSES
GRID_C = (0, 1, 2)
GRID_D = (0, 1, 2)
DEFAULT_PROGRAM_BUDGET = 10_000_000

FAIL = "FAIL"
PASS = "PASS UP TO N"
UNKNOWN = "UNKNOWN"

# The 3 outcomes of one formula's candidate search.
FOUND = "FOUND"
EXHAUSTED = "EXHAUSTED"
STOPPED = "STOPPED"

# Clause literal codes.
ABSENT = 0
POSITIVE = 1
NEGATIVE = 2


def all_clauses():
    """Every non empty clause of the grammar, in canonical order."""
    clauses = []
    for codes in itertools.product(
            (ABSENT, POSITIVE, NEGATIVE), repeat=VARIABLE_COUNT):
        if any(code != ABSENT for code in codes):
            clauses.append(codes)
    return clauses


def all_formulas():
    """Every formula of the grammar, enumerated completely.

    A formula is a tuple of distinct clauses in canonical
    order, of size 0 to MAX_CLAUSES.
    """
    clauses = all_clauses()
    formulas = []
    for size in range(MAX_CLAUSES + 1):
        for combo in itertools.combinations(clauses, size):
            formulas.append(combo)
    return formulas


def encoded_length(formula):
    """The encoded length n of a formula, in bits."""
    return 2 + 6 * len(formula)


def encode(formula):
    """The complete binary encoding of a formula, as a string
    of 0 and 1 characters: a 2 bit clause count header, then
    6 bits per clause, 2 bits per variable."""
    parts = [format(len(formula), "02b")]
    code_bits = {ABSENT: "00", POSITIVE: "01", NEGATIVE: "10"}
    for clause in formula:
        for code in clause:
            parts.append(code_bits[code])
    return "".join(parts)


def decode(bits):
    """The inverse of encode. Raises ValueError on any string
    that is not the encoding of a formula of the grammar."""
    if not isinstance(bits, str) or any(ch not in "01" for ch in bits):
        raise ValueError("encoding must be a string of 0 and 1")
    if len(bits) < 2:
        raise ValueError("encoding too short for the header")
    count = int(bits[:2], 2)
    if count > MAX_CLAUSES:
        raise ValueError("clause count outside the grammar")
    if len(bits) != 2 + 6 * count:
        raise ValueError("encoding length does not match its header")
    bit_codes = {"00": ABSENT, "01": POSITIVE, "10": NEGATIVE}
    clauses = []
    pos = 2
    for _ in range(count):
        clause = []
        for _ in range(VARIABLE_COUNT):
            pair = bits[pos:pos + 2]
            pos += 2
            if pair not in bit_codes:
                raise ValueError("literal code 11 never occurs")
            clause.append(bit_codes[pair])
        clause = tuple(clause)
        if all(code == ABSENT for code in clause):
            raise ValueError("the empty clause is outside the grammar")
        clauses.append(clause)
    if clauses != sorted(clauses) or len(set(clauses)) != len(clauses):
        raise ValueError("clauses must be distinct and in canonical order")
    return tuple(clauses)


def clause_falsified(clause, assignment):
    """U0's own clause evaluation: a clause is falsified when
    every literal in it is false under the assignment."""
    for var, code in enumerate(clause):
        if code == POSITIVE and assignment[var] == 1:
            return False
        if code == NEGATIVE and assignment[var] == 0:
            return False
    return True


def u0_run(program_value, program_length, formula, step_limit):
    """Run U0 on one program. Returns (output, steps_used),
    where output is the candidate assignment tuple if U0
    produced one within the step limit, else None."""
    assignment = decoded_assignment(program_value, program_length)
    steps = 0
    for clause in formula:
        if steps >= step_limit:
            return None, steps
        steps += 1
        if clause_falsified(clause, assignment):
            return None, steps
    return assignment, steps


def verify_witness(formula, assignment):
    """The independent witness verifier. A clause is satisfied
    when at least one of its literals is true; a formula is
    satisfied when every clause is satisfied. This is a
    separate code path from U0's falsification check."""
    if len(assignment) != VARIABLE_COUNT:
        return False
    if any(value not in (0, 1) for value in assignment):
        return False
    for clause in formula:
        satisfied = any(
            (code == POSITIVE and assignment[var] == 1) or
            (code == NEGATIVE and assignment[var] == 0)
            for var, code in enumerate(clause)
            if code != ABSENT)
        if not satisfied:
            return False
    return True


def satisfying_assignments(formula):
    """The complete truth table check: every assignment of the
    3 variables that satisfies the formula, by the verifier."""
    return [assignment
            for assignment in itertools.product((0, 1), repeat=VARIABLE_COUNT)
            if verify_witness(formula, assignment)]


def program_cap(formula, c):
    """The program length cap of A0(c, d) for this formula."""
    n = encoded_length(formula)
    return math.floor(c * math.log2(n + 2))


def step_budget(formula, d):
    """The per program step budget of A0(c, d) for this formula."""
    n = encoded_length(formula)
    return (n + 2) ** d


def candidate_search(formula, c, d, program_allowance=None):
    """A0(c, d) on one formula: enumerate the permitted
    programs in the stated order, run each under the step
    budget, and stop at the first whose output verifies.
    Returns a dict with the outcome and the exact cost.

    program_allowance is the caller's remaining program
    budget, or None for no limit. The allowance is checked
    before every program, so the programs run never pass
    it. The result's status is FOUND when a verified
    witness stopped the search, EXHAUSTED when the whole
    permitted enumeration completed with no witness, and
    STOPPED when the allowance ran out first. Only
    EXHAUSTED completes the enumeration, so only it can
    ground a negative claim about the formula."""
    cap = program_cap(formula, c)
    budget = step_budget(formula, d)
    programs_run = 0
    steps_used = 0
    for length in range(cap + 1):
        for value in range(2 ** length):
            if (program_allowance is not None
                    and programs_run >= program_allowance):
                return {"status": STOPPED, "found": False,
                        "programs_run": programs_run,
                        "steps_used": steps_used,
                        "witness_program_length": None,
                        "witness_program_value": None,
                        "witness_assignment": None}
            programs_run += 1
            output, steps = u0_run(value, length, formula, budget)
            steps_used += steps
            if output is not None and verify_witness(formula, output):
                return {"status": FOUND, "found": True,
                        "programs_run": programs_run,
                        "steps_used": steps_used,
                        "witness_program_length": length,
                        "witness_program_value": value,
                        "witness_assignment": output}
    return {"status": EXHAUSTED, "found": False,
            "programs_run": programs_run,
            "steps_used": steps_used, "witness_program_length": None,
            "witness_program_value": None, "witness_assignment": None}


def decoded_assignment(program_value, program_length):
    """The assignment a program decodes to under U0: bit i of
    the program is the value of variable x_i, and variables
    past the end of the program take the value 0. Two programs
    that decode to the same assignment drive U0 identically on
    every formula, because U0 reads a program only through
    this decoding: its clause checks and its step count depend
    on the program only through the decoded assignment."""
    return tuple(
        (program_value >> var) & 1 if var < program_length else 0
        for var in range(VARIABLE_COUNT))


def program_id(program_length, program_value):
    """The ID of a program in the enumeration order, length
    ascending then value ascending: the programs of length
    below L number 2^L - 1 in total, so the ID of a program
    is 2^length - 1 + value."""
    return 2 ** program_length - 1 + program_value


def program_from_id(pid):
    """The inverse of program_id: the (length, value) pair a
    program ID names. Raises ValueError on a negative ID."""
    if pid < 0:
        raise ValueError("program ID must be non negative")
    length = (pid + 1).bit_length() - 1
    return length, pid - (2 ** length - 1)


def inventory_size(cap):
    """The number of distinct programs of length at most cap,
    including the empty program: 2^(cap + 1) - 1 for a non
    negative cap, and 0 for a negative cap, which permits no
    program at all."""
    if cap < 0:
        return 0
    return 2 ** (cap + 1) - 1


def decoder_partition(cap):
    """The inventory of programs of length at most cap, split
    by decoded assignment. Returns a list of groups in
    lexicographic assignment order, one group per assignment
    of the 3 variables, each a dict with the assignment, its
    multiplicity, and the sorted program IDs that decode to
    it. A negative cap permits no program and returns no
    groups at all: the empty inventory."""
    if cap < 0:
        return []
    groups = {assignment: [] for assignment in
              itertools.product((0, 1), repeat=VARIABLE_COUNT)}
    for length in range(cap + 1):
        for value in range(2 ** length):
            groups[decoded_assignment(value, length)].append(
                program_id(length, value))
    return [{"assignment": assignment,
             "multiplicity": len(ids),
             "program_ids": sorted(ids)}
            for assignment, ids in groups.items()]


def verify_decoder_partition(cap):
    """Independently check the decoder partition at this cap.

    The check takes a different route from the construction:
    it walks the inventory by program ID alone, recovers each
    program from its ID by the ID arithmetic, decodes it, and
    rebuilds the groups from those decodings. It then confirms
    that the rebuilt groups match the constructed partition
    exactly, that the groups are pairwise disjoint, that their
    union is the whole inventory of IDs from 0 up to the
    inventory size, and that every program listed in a group
    decodes to that group's assignment. Returns a dict with
    the verified flag, the total program count, and the
    multiplicities in lexicographic assignment order."""
    partition = decoder_partition(cap)
    total = inventory_size(cap)
    rebuilt = {}
    for pid in range(total):
        length, value = program_from_id(pid)
        rebuilt.setdefault(decoded_assignment(value, length),
                           []).append(pid)
    seen = []
    verified = True
    for group in partition:
        ids = group["program_ids"]
        if sorted(rebuilt.get(group["assignment"], [])) != ids:
            verified = False
        if group["multiplicity"] != len(ids):
            verified = False
        for pid in ids:
            length, value = program_from_id(pid)
            if decoded_assignment(value, length) != group["assignment"]:
                verified = False
        seen.extend(ids)
    if len(partition) != (0 if cap < 0 else 2 ** VARIABLE_COUNT):
        verified = False
    if sorted(seen) != list(range(total)) or len(seen) != len(set(seen)):
        verified = False
    if sum(group["multiplicity"] for group in partition) != total:
        verified = False
    return {"verified": verified, "total_programs": total,
            "groups": len(partition),
            "multiplicities": [group["multiplicity"]
                               for group in partition]}


def partition_search(formula, c, d):
    """Settle one formula at A0(c, d) by decoded executions.

    The decoder partition at the pair's program cap is
    verified independently first. One representative program
    per assignment group is then run under the pair's step
    budget: 8 decoded executions at most, however large the
    inventory is. A representative's run certifies its whole
    group, because U0 reads a program only through its
    decoded assignment. The result is FOUND when a
    representative's output verifies, with that assignment
    named as the witness, and EXHAUSTED when every group of
    positive multiplicity was run and none produced a
    verified witness. The multiplicities and the total
    program count travel with the result, so the saving over
    the plain enumeration is stated, not implied."""
    cap = program_cap(formula, c)
    budget = step_budget(formula, d)
    check = verify_decoder_partition(cap)
    if not check["verified"]:
        raise AssertionError("decoder partition failed its "
                             "independent check at cap %d" % cap)
    partition = decoder_partition(cap)
    executions = 0
    for group in partition:
        if group["multiplicity"] == 0:
            continue
        length, value = program_from_id(group["program_ids"][0])
        executions += 1
        output, _steps = u0_run(value, length, formula, budget)
        if output is not None and verify_witness(formula, output):
            return {"status": FOUND, "found": True,
                    "decoded_executions": executions,
                    "total_programs": check["total_programs"],
                    "multiplicities": check["multiplicities"],
                    "witness_assignment": output,
                    "witness_group_multiplicity":
                        group["multiplicity"]}
    return {"status": EXHAUSTED, "found": False,
            "decoded_executions": executions,
            "total_programs": check["total_programs"],
            "multiplicities": check["multiplicities"],
            "witness_assignment": None,
            "witness_group_multiplicity": 0}


def inventory_summaries(program_ids):
    """The 4 cheap summaries of a claimed inventory of
    program IDs: the count, the sum, the sum of squares,
    and the XOR of the IDs. These are diagnostics only.
    The coverage control of ChatGPT's 2026-11-30 entry
    exhibits a corrupted inventory of the 15 program
    inventory at cap 3 that matches the true inventory on
    all 4 summaries while covering only 11 of its 15 IDs,
    so the summaries alone never certify coverage. A
    receipt is certified by the exact check in
    verify_coverage_receipt, never by its summaries."""
    ids = list(program_ids)
    xor = 0
    for pid in ids:
        xor ^= pid
    return {"count": len(ids), "sum": sum(ids),
            "sum_of_squares": sum(pid * pid for pid in ids),
            "xor": xor}


def expected_inventory_summaries(cap):
    """The summaries of the true inventory at this cap:
    the IDs 0 through inventory_size(cap) - 1, each once."""
    return inventory_summaries(range(inventory_size(cap)))


def replay_coverage_receipt(cap, bounds):
    """Build a coverage receipt by replaying the
    deterministic enumeration. bounds is a list of
    (start, end) half open ranges over the inventory at
    this cap, and each range's attempted IDs are exactly
    the IDs of that range in enumeration order, which is
    ID order by the construction of program_id. The
    receipt this returns is still only a claim: a reader
    checks it with verify_coverage_receipt, because the
    replay is what certifies a range, and the receipt is
    the record that the replay is checked against."""
    return [{"start": start, "end": end,
             "attempted_ids": list(range(start, end))}
            for start, end in bounds]


def verify_coverage_receipt(cap, ranges):
    """Verify a coverage receipt over the inventory at
    this cap, the receipt control of ChatGPT's
    2026-11-30 entry.

    A receipt is a list of ranges, each a dict with a
    start, an end, and the attempted IDs recorded for
    that range: the candidate program IDs a worker says
    it attempted in the half open interval from start to
    end, in attempt order, retries included. The
    inventory size is derived from the cap by
    inventory_size, never taken from the receipt. The
    check sorts the ranges and verifies exact adjacency
    from 0 through the inventory size: the first range
    starts at 0, each later range starts where the one
    before it ended, and the last range ends at the
    inventory size. It then reconciles the attempted
    IDs: every ID of the inventory must be attempted at
    least once, and every attempted ID must lie inside
    the range that records it. Retries are deduplicated
    by candidate identity, so a program attempted twice
    inside its own range still certifies, with the
    attempt count retained separately from the distinct
    coverage. The result names every defect it finds:
    the missing IDs never attempted, the duplicated IDs
    attempted more than once, the IDs attempted outside
    their own range or outside the inventory, the
    uncovered and overlapping intervals of the range
    walk, and any malformed range. The 4 cheap summaries
    of the claimed inventory travel with the result
    beside the true inventory's summaries, and whether
    they match is reported as a diagnostic: matching
    summaries never certify. Only a receipt with no
    defect at all is certified, and only a certified
    receipt can ground a negative verdict over the
    inventory. An uncertified receipt leaves the outcome
    UNKNOWN, never a defeat."""
    total = inventory_size(cap)
    ordered = sorted(
        ranges, key=lambda entry: (entry["start"], entry["end"]))
    invalid = []
    uncovered = []
    overlapping = []
    frontier = 0
    for entry in ordered:
        start, end = entry["start"], entry["end"]
        if start < 0 or end < start or end > total:
            invalid.append([start, end])
        if start > frontier:
            uncovered.append([frontier, start])
        elif start < frontier:
            overlapping.append([start, min(end, frontier)])
        frontier = max(frontier, end)
    if frontier < total:
        uncovered.append([frontier, total])
    attempts = 0
    counts = {}
    misplaced = set()
    for entry in ordered:
        for pid in entry["attempted_ids"]:
            attempts += 1
            counts[pid] = counts.get(pid, 0) + 1
            if 0 <= pid < total and not (
                    entry["start"] <= pid < entry["end"]):
                misplaced.add(pid)
    covered = set(counts)
    in_range = {pid for pid in covered if 0 <= pid < total}
    missing = sorted(set(range(total)) - covered)
    duplicated = sorted(
        pid for pid, count in counts.items() if count > 1)
    out_of_range = sorted(covered - in_range)
    claimed = inventory_summaries(
        pid for entry in ordered for pid in entry["attempted_ids"])
    expected = expected_inventory_summaries(cap)
    certified = (not invalid and not uncovered
                 and not overlapping and not missing
                 and not misplaced and not out_of_range)
    return {"certified": certified,
            "inventory_size": total,
            "attempts": attempts,
            "distinct_covered": len(in_range),
            "missing_ids": missing,
            "duplicated_ids": duplicated,
            "misplaced_ids": sorted(misplaced),
            "out_of_range_ids": out_of_range,
            "uncovered_intervals": uncovered,
            "overlapping_intervals": overlapping,
            "invalid_ranges": invalid,
            "summaries_match": claimed == expected,
            "claimed_summaries": claimed,
            "expected_summaries": expected}


def delayed_candidate_search(formula, c, d, delay):
    """The candidate search with a declared startup delay.

    The delay of ChatGPT's 2026-11-29 control: every program
    pays the same extra delay steps before its clause checks
    begin, so a run whose output would arrive after the step
    budget produces no output at all. The enumeration order
    and the search outcomes are otherwise those of
    candidate_search. The result names the arrival step of a
    found witness: the delay plus the clause steps its run
    used."""
    cap = program_cap(formula, c)
    budget = step_budget(formula, d)
    programs_run = 0
    for length in range(cap + 1):
        for value in range(2 ** length):
            programs_run += 1
            if delay < budget:
                output, steps = u0_run(
                    value, length, formula, budget - delay)
            else:
                output, steps = None, 0
            if output is not None and verify_witness(formula, output):
                return {"status": FOUND, "found": True,
                        "programs_run": programs_run,
                        "program_id": program_id(length, value),
                        "witness_program_length": length,
                        "witness_program_value": value,
                        "witness_assignment": output,
                        "arrival_step": delay + steps}
    return {"status": EXHAUSTED, "found": False,
            "programs_run": programs_run, "program_id": None,
            "witness_program_length": None,
            "witness_program_value": None,
            "witness_assignment": None, "arrival_step": None}


def delayed_witness_census(formula, c, d, delay):
    """The full census of a delayed control: how many of the
    permitted programs produce a verified witness within the
    step budget once the declared delay is charged. The whole
    inventory is enumerated; nothing stops early."""
    cap = program_cap(formula, c)
    budget = step_budget(formula, d)
    witnesses = 0
    for length in range(cap + 1):
        for value in range(2 ** length):
            if delay >= budget:
                continue
            output, _steps = u0_run(
                value, length, formula, budget - delay)
            if output is not None and verify_witness(formula, output):
                witnesses += 1
    return witnesses


def calibration_formula(i, j):
    """One formula of the worked calibration set: the unit
    clause (xi) together with the unit clause (not xj), for
    distinct variable indices i and j, in canonical order."""
    if i == j or not (0 <= i < VARIABLE_COUNT)             or not (0 <= j < VARIABLE_COUNT):
        raise ValueError("the calibration pairs distinct "
                         "variable indices in range")
    positive = tuple(POSITIVE if var == i else ABSENT
                     for var in range(VARIABLE_COUNT))
    negative = tuple(NEGATIVE if var == j else ABSENT
                     for var in range(VARIABLE_COUNT))
    return tuple(sorted((positive, negative)))


def calibration_row(i, j):
    """One row of the worked calibration: the six renamed
    formulas (xi) and (not xj) share their semantics up to
    renaming, and this row derives, for one ordered pair,
    the satisfying integer masks, the first witness in
    enumeration order with its attempt count, the step count
    of a successful run, the additive Levin cost (the minimum
    over witness programs of the program length plus
    ceil(log2(t + 1)), with t the step count, the measure of
    the Levin style example elsewhere in this project), the
    smallest Levin budget threshold (the least budget b for
    which some witness program of length l satisfies
    t at most 2^(b - l) - 1), and the first passing integer
    diagonal pair (k, k) of A0. Every number is derived by
    enumeration from U0 itself, not asserted."""
    formula = calibration_formula(i, j)
    assignments = satisfying_assignments(formula)
    masks = sorted(sum(bit << var for var, bit in enumerate(a))
                   for a in assignments)
    first = candidate_search(formula, 2, 2)
    _output, steps = u0_run(first["witness_program_value"],
                            first["witness_program_length"],
                            formula, 99)
    levin_cost = None
    budget_threshold = None
    for length in range(9):
        for value in range(2 ** length):
            output, t = u0_run(value, length, formula, 99)
            if output is None or not verify_witness(formula, output):
                continue
            cost = length + math.ceil(math.log2(t + 1))
            if levin_cost is None or cost < levin_cost:
                levin_cost = cost
            b = length
            while t > 2 ** (b - length) - 1:
                b += 1
            if budget_threshold is None or b < budget_threshold:
                budget_threshold = b
    diagonal = None
    for k in range(7):
        if candidate_search(formula, k, k)["found"]:
            diagonal = k
            break
    return {"i": i, "j": j, "formula": formula_name(formula),
            "encoded_length": encoded_length(formula),
            "satisfying_masks": masks,
            "satisfying_assignments": assignments,
            "witness_program_length": first["witness_program_length"],
            "witness_program_value": first["witness_program_value"],
            "witness_program_id": program_id(
                first["witness_program_length"],
                first["witness_program_value"]),
            "attempts": first["programs_run"],
            "steps": steps,
            "levin_cost": levin_cost,
            "levin_budget_threshold": budget_threshold,
            "first_diagonal_k": diagonal}


def run_calibration():
    """The full worked calibration set: one row per ordered
    pair of distinct variable indices, in the order (0, 1),
    (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)."""
    return [calibration_row(i, j)
            for i in range(VARIABLE_COUNT)
            for j in range(VARIABLE_COUNT) if i != j]




def formula_name(formula):
    """A short human readable name for a formula."""
    if not formula:
        return "(empty formula)"
    names = []
    for clause in formula:
        literals = []
        for var, code in enumerate(clause):
            if code == POSITIVE:
                literals.append("x%d" % var)
            elif code == NEGATIVE:
                literals.append("~x%d" % var)
        names.append("(" + " | ".join(literals) + ")")
    return " & ".join(names)


def evaluate_cell(c, d, formulas, program_budget=DEFAULT_PROGRAM_BUDGET,
                  set_name=None):
    """Evaluate one grid cell over the given formulas.

    Returns a dict with the cell state and its evidence. The
    program budget is the cell's hard resource limit: each
    formula's search receives the allowance that remains and
    checks it before every program, so the programs run for
    the cell never pass the budget. A search the budget
    stops leaves the cell UNKNOWN; only a completed
    enumeration with no witness establishes FAIL.

    formulas_checked counts completed searches only: a
    search the budget stops mid enumeration was attempted,
    not checked, and does not move the count. The PASS
    reason names the set the pass was earned over: set_name
    when the caller supplies one, and otherwise the
    supplied set by its size. The full domain wording
    belongs to the grid driver, which passes the domain's
    name for the whole domain.
    """
    scope = set_name if set_name is not None else (
        "the supplied set of %d formulas" % len(formulas))
    programs_total = 0
    steps_total = 0
    checked = 0
    for formula in formulas:
        witnesses = satisfying_assignments(formula)
        if not witnesses:
            continue
        result = candidate_search(
            formula, c, d,
            program_allowance=program_budget - programs_total)
        programs_total += result["programs_run"]
        steps_total += result["steps_used"]
        if result["status"] == STOPPED:
            return {"c": c, "d": d, "state": UNKNOWN,
                    "reason": "program budget %d stopped the "
                              "enumeration after %d satisfiable "
                              "formulas" % (program_budget, checked),
                    "programs_run": programs_total,
                    "steps_used": steps_total,
                    "formulas_checked": checked,
                    "counterexample": None}
        checked += 1
        if not result["found"]:
            return {"c": c, "d": d, "state": FAIL,
                    "reason": "complete bounded enumeration found "
                              "no witness for a satisfiable formula",
                    "programs_run": programs_total,
                    "steps_used": steps_total,
                    "formulas_checked": checked,
                    "counterexample": {
                        "formula": formula_name(formula),
                        "encoding": encode(formula),
                        "satisfying_assignment": witnesses[0],
                        "programs_run_for_formula": result["programs_run"],
                        "steps_used_for_formula": result["steps_used"]}}
    return {"c": c, "d": d, "state": PASS,
            "reason": "every satisfiable formula in %s was "
                      "checked and a verified witness found" % scope,
            "programs_run": programs_total,
            "steps_used": steps_total,
            "formulas_checked": checked,
            "counterexample": None}


def run_grid(program_budget=DEFAULT_PROGRAM_BUDGET):
    """Run the whole grid and build the provenance record."""
    formulas = all_formulas()
    started = time.perf_counter()
    cells = [evaluate_cell(c, d, formulas, program_budget,
                           set_name="the domain")
             for d in GRID_D for c in GRID_C]
    elapsed = time.perf_counter() - started
    record = {
        "u0_version": U0_VERSION,
        "grammar": "CNF over x0, x1, x2; clauses are per variable "
                   "absent, positive or negative; formulas are sets "
                   "of at most %d distinct clauses in canonical "
                   "order" % MAX_CLAUSES,
        "max_encoded_length_N": MAX_ENCODED_LENGTH,
        "domain_size": len(formulas),
        "grid_c": list(GRID_C),
        "grid_d": list(GRID_D),
        "program_cap_rule": "floor(c * log2(n + 2)) bits",
        "step_budget_rule": "(n + 2)^d steps per program run",
        "enumeration_rule": "program length ascending, then "
                            "program value ascending; stop at "
                            "the first verified witness",
        "program_budget_per_cell": program_budget,
        "witness_verification": "independent verifier, complete "
                                "truth table over the 8 assignments",
        "cells": cells,
        "total_programs_run": sum(cell["programs_run"] for cell in cells),
        "total_steps_used": sum(cell["steps_used"] for cell in cells),
        "wall_seconds": round(elapsed, 3),
    }
    canonical = json.dumps(
        {key: value for key, value in record.items()
         if key != "wall_seconds"},
        sort_keys=True, default=str)
    record["data_sha256"] = hashlib.sha256(
        canonical.encode("utf-8")).hexdigest()
    return record


def render_svg(record):
    """Render the grid figure from the actual enumeration
    record. The 3 states differ in shape as well as colour:
    PASS UP TO N is a circle, FAIL is a square carrying an X,
    UNKNOWN is a triangle."""
    cell_w, cell_h = 150, 110
    left, top = 90, 120
    width = left + cell_w * len(record["grid_c"]) + 30
    height = top + cell_h * len(record["grid_d"]) + 120
    by_pair = {(cell["c"], cell["d"]): cell for cell in record["cells"]}
    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" '
        'height="%d" viewBox="0 0 %d %d">' % (width, height, width, height),
        "<title>The finite map: A0(c, d) over the complete "
        "domain of %d formulas, N = %d</title>" % (
            record["domain_size"], record["max_encoded_length_N"]),
        "<desc>Each cell is one fixed pair (c, d), classified by "
        "complete bounded enumeration under U0 %s. Circle: PASS "
        "UP TO N. Square with an X: FAIL, a checked "
        "counterexample. Triangle: UNKNOWN, work incomplete. "
        "Data sha256 %s.</desc>" % (
            record["u0_version"], record["data_sha256"]),
        '<rect width="%d" height="%d" fill="#101418"/>' % (width, height),
        '<text x="%d" y="40" fill="#f2f2f2" font-size="19" '
        'font-family="sans-serif">The finite map: A0(c, d), '
        'completely enumerated</text>' % left,
        '<text x="%d" y="64" fill="#c8c8c8" font-size="12.5" '
        'font-family="sans-serif">U0 %s, %d formulas, encoded '
        'length at most %d bits. Shapes carry the state, colour '
        'only repeats it.</text>' % (
            left, record["u0_version"], record["domain_size"],
            record["max_encoded_length_N"]),
        '<text x="%d" y="%d" fill="#f2f2f2" font-size="13" '
        'font-family="sans-serif">c, the program length '
        'constant, increasing right</text>' % (left, top - 28),
    ]
    for row, d in enumerate(record["grid_d"]):
        y = top + row * cell_h
        parts.append(
            '<text x="30" y="%d" fill="#f2f2f2" font-size="14" '
            'font-family="sans-serif">d = %d</text>' % (y + cell_h // 2, d))
        for col, c in enumerate(record["grid_c"]):
            x = left + col * cell_w
            cell = by_pair[(c, d)]
            cx, cy = x + cell_w // 2, y + cell_h // 2 - 8
            if cell["state"] == PASS:
                parts.append(
                    '<circle cx="%d" cy="%d" r="26" fill="#2e7d32"/>' % (cx, cy))
                label = "PASS UP TO N"
            elif cell["state"] == FAIL:
                parts.append(
                    '<rect x="%d" y="%d" width="52" height="52" '
                    'fill="#8e2f2f"/>' % (cx - 26, cy - 26))
                parts.append(
                    '<path d="M %d %d L %d %d M %d %d L %d %d" '
                    'stroke="#ffffff" stroke-width="3"/>' % (
                        cx - 16, cy - 16, cx + 16, cy + 16,
                        cx + 16, cy - 16, cx - 16, cy + 16))
                label = "FAIL"
            else:
                parts.append(
                    '<path d="M %d %d L %d %d L %d %d Z" '
                    'fill="#b8860b"/>' % (cx, cy - 28, cx - 28, cy + 24,
                                          cx + 28, cy + 24))
                label = "UNKNOWN"
            parts.append(
                '<text x="%d" y="%d" fill="#f2f2f2" font-size="12" '
                'text-anchor="middle" font-family="sans-serif">'
                "(%d, %d) %s</text>" % (cx, y + cell_h - 18, c, d, label))
            parts.append(
                '<text x="%d" y="%d" fill="#9a9a9a" font-size="10" '
                'text-anchor="middle" font-family="sans-serif">'
                "%d programs</text>" % (cx, y + cell_h - 4,
                                        cell["programs_run"]))
    legend_y = top + cell_h * len(record["grid_d"]) + 34
    parts.append(
        '<text x="%d" y="%d" fill="#c8c8c8" font-size="12" '
        'font-family="sans-serif">Total cost of the complete '
        'enumeration: %d programs run, %d steps. A timeout or a '
        'budget stop is UNKNOWN, never a counterexample.</text>' % (
            left, legend_y, record["total_programs_run"],
            record["total_steps_used"]))
    parts.append(
        '<text x="%d" y="%d" fill="#c8c8c8" font-size="12" '
        'font-family="sans-serif">The finite map says nothing '
        'automatic about the real universal interpreter or P '
        'versus NP.</text>' % (left, legend_y + 22))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main(argv=None):
    import sys
    argv = list(sys.argv[1:] if argv is None else argv)
    record = run_grid()
    svg = render_svg(record)
    if argv:
        with open(argv[0], "w", encoding="utf-8") as fh:
            fh.write(svg)
    if len(argv) > 1:
        with open(argv[1], "w", encoding="utf-8") as fh:
            json.dump(record, fh, indent=2, default=str)
    print(json.dumps(
        {"states": {("%d,%d" % (cell["c"], cell["d"])): cell["state"]
                    for cell in record["cells"]},
         "total_programs_run": record["total_programs_run"],
         "total_steps_used": record["total_steps_used"],
         "wall_seconds": record["wall_seconds"],
         "data_sha256": record["data_sha256"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
