"""The A times B transpose kernel: an exact CPU reference and a
calibration harness shaped for a later GPU backend.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

Source: ChatGPT entry of 29 Nov 2026 in the seats ComChat file,
the GPU proposal role entry. The record of this calibration,
with its supposition written before any measurement and its
conclusions after, stands in
docs/infrastructure-documents/reports/abt-kernel-calibration.md.

The kernel. Fix a CNF and a variable cut. Variables before the
cut form the prefix half; variables from the cut onward form
the suffix half. A literal is a pair (variable, positive) and
is true under an assignment when the variable value equals the
positive flag. A[p, c] is 1 when prefix p falsifies every
prefix literal of clause c, and B[s, c] is 1 when suffix s
falsifies every suffix literal of clause c. A half that
contributes no literal to a clause counts as 1. The integer
product A times B transpose then counts, for every prefix and
suffix pair, exactly the clauses the combined assignment
violates, and a count of zero means the combined assignment
satisfies the formula.

Assignments are enumerated by integer index: bit j of a
prefix index is the value of variable j, and bit j of a
suffix index is the value of variable cut + j.

Exactness. Counts are Python integers, which are exact at any
width. accumulator_bits and accumulator_width name the fixed
width a hardware backend must provide so its accumulator can
hold the largest possible count, the clause count itself.
Nothing in this module runs a GPU or spends money. A GPU
backend drops in by implementing the Backend protocol below
and passing it to run_calibration; the harness charges its
encoding and transfer costs the same way it charges the CPU
backend, through the cost model fields of the report.
"""

import json
import random
import time

# Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

# The transfer cost model. A future GPU backend moves the two
# encoded matrices to the device and the count matrix back.
# The model charges those bytes at one stated nominal rate so
# CPU and GPU reports stay comparable; it is a model, not a
# measurement of any particular device.
TRANSFER_BYTES_PER_SECOND = 16_000_000_000


def validate_formula(clauses, n_vars, cut):
    if n_vars < 0:
        raise ValueError("n_vars must be nonnegative")
    if not 0 <= cut <= n_vars:
        raise ValueError("cut must lie between 0 and n_vars")
    for clause in clauses:
        seen = set()
        for var, _positive in clause:
            if not 0 <= var < n_vars:
                raise ValueError("literal variable out of range")
            if var in seen:
                raise ValueError("a clause names a variable twice")
            seen.add(var)


def _half_falsifies(clause, assignment_index, lo, hi):
    """True when the half assignment falsifies every literal of
    the clause whose variable lies in [lo, hi). A clause with no
    literal in the range counts as falsified by the half, which
    is the empty half counts as one rule."""
    for var, positive in clause:
        if lo <= var < hi:
            value = (assignment_index >> (var - lo)) & 1
            if value == (1 if positive else 0):
                return False
    return True


def build_matrices(clauses, n_vars, cut):
    """Return (A, B): A has one row per prefix and one column
    per clause; B has one row per suffix and one column per
    clause. Entries are the integers 0 and 1."""
    validate_formula(clauses, n_vars, cut)
    prefixes = 1 << cut
    suffixes = 1 << (n_vars - cut)
    a = [
        [
            1 if _half_falsifies(clause, p, 0, cut) else 0
            for clause in clauses
        ]
        for p in range(prefixes)
    ]
    b = [
        [
            1 if _half_falsifies(clause, s, cut, n_vars) else 0
            for clause in clauses
        ]
        for s in range(suffixes)
    ]
    return a, b


def accumulator_bits(clause_count):
    """The minimum number of bits an exact accumulator needs
    to hold any count for a formula of this many clauses: the
    largest count is the clause count itself."""
    if clause_count < 0:
        raise ValueError("clause_count must be nonnegative")
    return max(1, clause_count.bit_length())


def accumulator_width(clause_count):
    """The smallest standard fixed width, in bits, whose
    unsigned range holds the clause count: 8, 16, 32 or 64,
    and beyond 64 a ValueError, since no standard fixed width
    suffices and an exact backend must say so."""
    bits = accumulator_bits(clause_count)
    for width in (8, 16, 32, 64):
        if bits <= width:
            return width
    raise ValueError("clause count exceeds a 64 bit accumulator")


def kernel_product(a, b):
    """The exact integer product A times B transpose. Entry
    [p][s] is the number of clauses that prefix p and suffix s
    jointly falsify in full. The accumulation is plain Python
    integer arithmetic, exact at any clause count."""
    counts = []
    for row_a in a:
        row = []
        for row_b in b:
            total = 0
            for x, y in zip(row_a, row_b):
                total += x * y
            row.append(total)
        counts.append(row)
    return counts


def clause_bitsets(clauses, n_vars, cut):
    """The CPU bitset baseline form. For each prefix, an integer
    whose bit c is set exactly when A[p, c] is 1; likewise for
    each suffix. Built straight from the clause list, not from
    the matrices, so it is an independent encoding."""
    validate_formula(clauses, n_vars, cut)
    prefixes = 1 << cut
    suffixes = 1 << (n_vars - cut)
    a_bits = []
    for p in range(prefixes):
        bits = 0
        for c, clause in enumerate(clauses):
            if _half_falsifies(clause, p, 0, cut):
                bits |= 1 << c
        a_bits.append(bits)
    b_bits = []
    for s in range(suffixes):
        bits = 0
        for c, clause in enumerate(clauses):
            if _half_falsifies(clause, s, cut, n_vars):
                bits |= 1 << c
        b_bits.append(bits)
    return a_bits, b_bits


def bitset_counts(a_bits, b_bits):
    """Violated clause counts from the bitset baseline: the
    popcount of the bitwise AND of the two clause bitsets."""
    return [
        [bin(x & y).count("1") for y in b_bits]
        for x in a_bits
    ]


def direct_pair_count(clauses, n_vars, cut, p, s):
    """One pair evaluated directly from the combined
    assignment, clause by clause. This is the pivot evaluation
    the baseline can independently recompute, and the final
    exact dependence check rests on it."""
    total = 0
    for clause in clauses:
        satisfied = False
        for var, positive in clause:
            if var < cut:
                value = (p >> var) & 1
            else:
                value = (s >> (var - cut)) & 1
            if value == (1 if positive else 0):
                satisfied = True
                break
        if not satisfied:
            total += 1
    return total


def direct_counts(clauses, n_vars, cut):
    prefixes = 1 << cut
    suffixes = 1 << (n_vars - cut)
    return [
        [direct_pair_count(clauses, n_vars, cut, p, s) for s in range(suffixes)]
        for p in range(prefixes)
    ]


class CpuBackend:
    """The exact CPU reference backend."""

    name = "cpu-reference"

    def product(self, a, b):
        return kernel_product(a, b)


class GpuBackendPlaceholder:
    """The drop in point for a future GPU backend. It performs
    no work and spends nothing; a real backend under the
    standing GPU authorizations replaces product with a device
    kernel that returns the same exact integer count matrix."""

    name = "gpu-placeholder"
    available = False

    def product(self, a, b):
        raise NotImplementedError(
            "no GPU backend is bound in this calibration build"
        )


def synthetic_case(kind, seed=20261129):
    """A deterministic synthetic CNF with a fixed cut.

    dense: six variables, cut at three, and 24 clauses that
    mostly carry literals on both sides of the cut.
    sparse: eight variables, cut at four, and 24 clauses that
    mostly touch only one side of the cut.
    """
    rng = random.Random(seed)
    if kind == "dense":
        n_vars, cut, n_clauses = 6, 3, 24
        clauses = []
        for _ in range(n_clauses):
            clause = []
            for var in rng.sample(range(0, cut), rng.randint(1, 2)):
                clause.append((var, bool(rng.getrandbits(1))))
            for var in rng.sample(range(cut, n_vars), rng.randint(1, 2)):
                clause.append((var, bool(rng.getrandbits(1))))
            clauses.append(clause)
        return clauses, n_vars, cut
    if kind == "sparse":
        n_vars, cut, n_clauses = 8, 4, 24
        clauses = []
        for _ in range(n_clauses):
            if rng.random() < 0.75:
                side = rng.choice([(0, cut), (cut, n_vars)])
                chosen = rng.sample(range(*side), rng.randint(1, 2))
            else:
                chosen = [rng.randrange(0, cut), rng.randrange(cut, n_vars)]
            clauses.append(
                [(var, bool(rng.getrandbits(1))) for var in chosen]
            )
        return clauses, n_vars, cut
    raise ValueError("unknown synthetic case kind: %r" % (kind,))


def run_calibration(cases, backend=None):
    """Run the calibration over named cases.

    Each case is a mapping with keys name, clauses, n_vars and
    cut. The report charges, per case, the encoding time and
    bytes for building A and B, the modeled transfer cost of
    moving the encoded matrices in and the count matrix out,
    the backend kernel time, and the CPU bitset baseline time.
    The final exact dependence check compares the backend
    counts against both the bitset baseline and a direct
    evaluation of every pair, and its boolean stands in the
    report per case.
    """
    if backend is None:
        backend = CpuBackend()
    report = {"backend": backend.name, "cases": []}
    for case in cases:
        clauses = case["clauses"]
        n_vars = case["n_vars"]
        cut = case["cut"]
        m = len(clauses)
        width = accumulator_width(m)

        start = time.perf_counter()
        a, b = build_matrices(clauses, n_vars, cut)
        encode_seconds = time.perf_counter() - start

        start = time.perf_counter()
        counts = backend.product(a, b)
        kernel_seconds = time.perf_counter() - start

        start = time.perf_counter()
        a_bits, b_bits = clause_bitsets(clauses, n_vars, cut)
        baseline = bitset_counts(a_bits, b_bits)
        baseline_seconds = time.perf_counter() - start

        direct = direct_counts(clauses, n_vars, cut)
        dependence_check = counts == baseline == direct

        prefixes = len(a)
        suffixes = len(b)
        encode_bytes = (prefixes + suffixes) * m
        transfer_in_bytes = encode_bytes
        transfer_out_bytes = prefixes * suffixes * (width // 8)
        transfer_seconds = (
            transfer_in_bytes + transfer_out_bytes
        ) / TRANSFER_BYTES_PER_SECOND

        satisfying = sum(
            1 for row in counts for value in row if value == 0
        )
        report["cases"].append(
            {
                "name": case["name"],
                "n_vars": n_vars,
                "cut": cut,
                "clauses": m,
                "prefixes": prefixes,
                "suffixes": suffixes,
                "pairs": prefixes * suffixes,
                "accumulator_bits_minimum": accumulator_bits(m),
                "accumulator_width_bits": width,
                "encode_bytes": encode_bytes,
                "transfer_in_bytes": transfer_in_bytes,
                "transfer_out_bytes": transfer_out_bytes,
                "encode_seconds": encode_seconds,
                "transfer_seconds_model": transfer_seconds,
                "kernel_seconds": kernel_seconds,
                "baseline_bitset_seconds": baseline_seconds,
                "total_charged_seconds": (
                    encode_seconds + transfer_seconds + kernel_seconds
                ),
                "satisfying_pairs": satisfying,
                "max_violated": max(
                    (max(row) for row in counts), default=0
                ),
                "exact_dependence_check": dependence_check,
                "counts": counts,
            }
        )
    report["all_checks_passed"] = all(
        entry["exact_dependence_check"] for entry in report["cases"]
    )
    return report


def default_cases():
    cases = [
        {
            "name": "unit-pair",
            "clauses": [[(0, True)], [(1, True)]],
            "n_vars": 2,
            "cut": 1,
        },
        {
            "name": "crossing",
            "clauses": [[(0, True), (2, True)], [(1, False)]],
            "n_vars": 3,
            "cut": 1,
        },
    ]
    for kind in ("dense", "sparse"):
        clauses, n_vars, cut = synthetic_case(kind)
        cases.append(
            {
                "name": kind,
                "clauses": clauses,
                "n_vars": n_vars,
                "cut": cut,
            }
        )
    return cases


def main():
    report = run_calibration(default_cases())
    trimmed = {
        "backend": report["backend"],
        "all_checks_passed": report["all_checks_passed"],
        "cases": [
            {k: v for k, v in entry.items() if k != "counts"}
            for entry in report["cases"]
        ],
    }
    print(json.dumps(trimmed, indent=2, sort_keys=True))
    return 0 if report["all_checks_passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
