"""Pins for the seventeen relayed batches, consolidation rows 27 to 43.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The batches arrived as ChatGPT relay arguments in ComChat on 23 and
24 November 2026 and stood in the proof status consolidation as
relayed arguments only, with no project test pinning their finite
content. This module pins the deterministic substrate of each batch:
finite enumerations, rebuilt constructions checked on every input in
a stated range, and exact arithmetic identities. A pin here does not
prove the general statement of a batch. It records exactly which
finite content the project has now checked, so the obstruction
review can file each batch at its true scope. The run record is
docs/infrastructure-documents/project/obstruction-review-relayed-batches-run-2026-12-02.md
and the supposition that preceded these runs is
docs/infrastructure-documents/project/obstruction-review-relayed-batches-supposition-2026-12-02.md.
"""

import itertools
import math
import random
import unittest
from fractions import Fraction

# ------------------------------------------------------------------
# Small exact engines shared by the batch tests.
# ------------------------------------------------------------------


def _split_mask(f, k):
    """Split a truth table over k variables on its first variable.

    The table is an int whose bit at position (2^k - 1 - a) is the
    value at assignment a, where the binary digits of a, most
    significant first, are the variable values in order. Returns the
    two compressed sub tables for the first variable 0 and 1.
    """
    n = 1 << (k - 1)
    top = (1 << k) - 1
    f0 = 0
    f1 = 0
    for a in range(n):
        if (f >> (top - a)) & 1:
            f0 |= 1 << (n - 1 - a)
        if (f >> (top - (a + n))) & 1:
            f1 |= 1 << (n - 1 - a)
    return f0, f1


def obdd_nodes(f, k):
    """Exact nonterminal node count of the reduced ordered BDD.

    f is a truth table over k variables in the stated order. Counts
    distinct reachable residuals that depend on their variable.
    """
    if k == 0:
        return 0
    full = (1 << (1 << k)) - 1
    seen = set()
    stack = [(f, k)]
    while stack:
        g, j = stack.pop()
        if j == 0 or g == 0 or g == (1 << (1 << j)) - 1:
            continue
        g0, g1 = _split_mask(g, j)
        if g0 == g1:
            stack.append((g0, j - 1))
            continue
        if (g, j) in seen:
            continue
        seen.add((g, j))
        stack.append((g0, j - 1))
        stack.append((g1, j - 1))
    return len(seen)


def table_of(k, predicate):
    """Build a truth table over k variables from a predicate.

    The predicate receives a tuple of k values in order.
    """
    f = 0
    for a in range(1 << k):
        values = tuple((a >> (k - 1 - i)) & 1 for i in range(k))
        if predicate(values):
            f |= 1 << ((1 << k) - 1 - a)
    return f


def up_closure(clauses, assignment):
    """Unit propagation closure. Returns (conflict, derived dict).

    Clauses are tuples of (variable, sign) literals, sign True for the
    positive literal. The assignment maps variables to booleans.
    """
    derived = dict(assignment)
    changed = True
    while changed:
        changed = False
        for clause in clauses:
            satisfied = False
            open_lits = []
            for var, sign in clause:
                if var in derived:
                    if derived[var] == sign:
                        satisfied = True
                        break
                else:
                    open_lits.append((var, sign))
            if satisfied:
                continue
            if not open_lits:
                return True, derived
            if len(open_lits) == 1:
                var, sign = open_lits[0]
                derived[var] = sign
                changed = True
    return False, derived


def satisfying_assignments(clauses, variables):
    """All satisfying assignments of a small CNF, as dicts."""
    out = []
    for bits in itertools.product((False, True), repeat=len(variables)):
        asn = dict(zip(variables, bits))
        ok = True
        for clause in clauses:
            if not any(asn[var] == sign for var, sign in clause):
                ok = False
                break
        if ok:
            out.append(asn)
    return out


def check_pc(testcase, clauses, variables, scope_variables=None):
    """Assert a CNF is propagation complete over the scope variables.

    For every partial assignment to the scope variables, the unit
    propagation consequences on the scope variables, including
    conflict, must equal exact entailment over the satisfying
    assignments of the whole formula.
    """
    if scope_variables is None:
        scope_variables = list(variables)
    sat = satisfying_assignments(clauses, variables)
    for choices in itertools.product((None, False, True),
                                     repeat=len(scope_variables)):
        partial = {v: c for v, c in zip(scope_variables, choices)
                   if c is not None}
        conflict, derived = up_closure(clauses, partial)
        models = [s for s in sat
                  if all(s[v] == val for v, val in partial.items())]
        if not models:
            testcase.assertTrue(
                conflict,
                "no UP conflict for unsatisfiable partial %r" % (partial,))
            continue
        testcase.assertFalse(
            conflict, "spurious UP conflict for %r" % (partial,))
        for var in scope_variables:
            if var in partial:
                continue
            values = {s[var] for s in models}
            if len(values) == 1:
                want = values.pop()
                testcase.assertEqual(
                    derived.get(var), want,
                    "UP missed forced %r=%r under %r" % (var, want, partial))
            else:
                testcase.assertNotIn(
                    var, derived,
                    "UP forced unforced %r under %r" % (var, partial))


def rm_table(m, order):
    """Truth table of R_m under an explicit variable order.

    R_m = z OR the disjunction over pairs of (not a_i and not b_i).
    order is a list of variable names drawn from z, a0..a(m-1),
    b0..b(m-1).
    """
    def pred(values):
        env = dict(zip(order, values))
        if env["z"]:
            return True
        return any(env["a%d" % i] == 0 and env["b%d" % i] == 0
                   for i in range(m))
    return table_of(len(order), pred)


def grouped_order(m):
    return (["a%d" % i for i in range(m)] + ["z"]
            + ["b%d" % i for i in range(m)])


def adjacent_order(m):
    order = []
    for i in range(m):
        order += ["a%d" % i, "b%d" % i]
    return ["z"] + order


# ------------------------------------------------------------------
# Batch 27: exact rectangle covers and two kinds of rank.
# ------------------------------------------------------------------


def rm_entry(a_set, b_set, z, m):
    if z:
        return 1
    return 1 if (a_set & b_set) else 0


class TestBatch27RectanglesAndRank(unittest.TestCase):

    def test_one_cover_fooling_set(self):
        for m in range(1, 6):
            points = [(frozenset([i]), frozenset([i]), 0)
                      for i in range(m)]
            points.append((frozenset(), frozenset(), 1))
            for p in points:
                self.assertEqual(rm_entry(p[0], p[1], p[2], m), 1)
            for p, q in itertools.combinations(points, 2):
                crossed1 = rm_entry(p[0], q[1], q[2], m)
                crossed2 = rm_entry(q[0], p[1], p[2], m)
                self.assertTrue(crossed1 == 0 or crossed2 == 0,
                                "m=%d points %r %r" % (m, p, q))

    def test_zero_cover_fooling_set(self):
        for m in range(1, 6):
            points = []
            for mask in range(1 << m):
                s = frozenset(i for i in range(m) if (mask >> i) & 1)
                comp = frozenset(i for i in range(m) if i not in s)
                points.append((s, comp, 0))
            self.assertEqual(len(points), 1 << m)
            for p in points:
                self.assertEqual(rm_entry(p[0], p[1], p[2], m), 0)
            for p, q in itertools.combinations(points, 2):
                crossed1 = rm_entry(p[0], q[1], q[2], m)
                crossed2 = rm_entry(q[0], p[1], p[2], m)
                self.assertTrue(crossed1 == 1 or crossed2 == 1,
                                "m=%d points %r %r" % (m, p, q))

    def test_covers_achieve_the_fooling_bounds(self):
        for m in range(1, 5):
            subsets = [frozenset(i for i in range(m) if (mask >> i) & 1)
                       for mask in range(1 << m)]
            one_rects = [(set(subsets), {(b, 1) for b in subsets})]
            for i in range(m):
                one_rects.append(
                    ({a for a in subsets if i in a},
                     {(b, z) for b in subsets if i in b
                      for z in (0, 1)}))
            self.assertEqual(len(one_rects), m + 1)
            zero_rects = []
            for s in subsets:
                comp = frozenset(i for i in range(m) if i not in s)
                zero_rects.append(
                    ({a for a in subsets if a <= s},
                     {(b, 0) for b in subsets if b <= comp}))
            self.assertEqual(len(zero_rects), 1 << m)
            for a in subsets:
                for b in subsets:
                    for z in (0, 1):
                        value = rm_entry(a, b, z, m)
                        if value == 1:
                            self.assertTrue(any(
                                a in ra and (b, z) in rb
                                for ra, rb in one_rects))
                        else:
                            self.assertTrue(any(
                                a in ra and (b, z) in rb
                                for ra, rb in zero_rects))

    def _gf2_rank(self, rows):
        basis = []
        for row in rows:
            x = row
            for b in basis:
                lead = b.bit_length() - 1
                if (x >> lead) & 1:
                    x ^= b
            if x:
                lead = x.bit_length() - 1
                basis.append(x)
                basis.sort(key=lambda b: -b.bit_length())
        return len(basis)

    def _matrix_rows(self, m, complement=False, z_fixed=None):
        rows = []
        for amask in range(1 << m):
            a = frozenset(i for i in range(m) if (amask >> i) & 1)
            row = 0
            col = 0
            for bmask in range(1 << m):
                b = frozenset(i for i in range(m) if (bmask >> i) & 1)
                for z in (0, 1):
                    if z_fixed is not None and z != z_fixed:
                        continue
                    value = rm_entry(a, b, z, m)
                    if complement:
                        value ^= 1
                    if value:
                        row |= 1 << col
                    col += 1
            rows.append(row)
        return rows

    def test_gf2_rank_full(self):
        for m in range(1, 6):
            self.assertEqual(self._gf2_rank(self._matrix_rows(m)), 1 << m)
            self.assertEqual(
                self._gf2_rank(self._matrix_rows(m, complement=True)),
                1 << m)

    def test_gf2_rank_fixed_z(self):
        for m in range(1, 6):
            self.assertEqual(
                self._gf2_rank(self._matrix_rows(m, z_fixed=0)),
                (1 << m) - 1)
            self.assertEqual(
                self._gf2_rank(self._matrix_rows(m, complement=True,
                                                 z_fixed=0)),
                1 << m)
            self.assertEqual(
                self._gf2_rank(self._matrix_rows(m, z_fixed=1)), 1)
            self.assertEqual(
                self._gf2_rank(self._matrix_rows(m, complement=True,
                                                 z_fixed=1)), 0)


# ------------------------------------------------------------------
# Batch 28: separator costs and clause overhead.
# ------------------------------------------------------------------


def parity_cnf(s, odd):
    """The canonical CNF for parity of s bits with the given parity."""
    clauses = []
    for mask in range(1 << s):
        if bin(mask).count("1") % 2 != odd:
            clauses.append(tuple(
                ("x%d" % i, not ((mask >> i) & 1)) for i in range(s)))
    return clauses


class TestBatch28SeparatorsAndOverhead(unittest.TestCase):

    def test_parity_cnfs_are_pc(self):
        for s in range(1, 5):
            variables = ["x%d" % i for i in range(s)]
            for odd in (0, 1):
                check_pc(self, parity_cnf(s, odd), variables)

    def test_union_is_the_contradiction_cube(self):
        for s in range(1, 6):
            union = parity_cnf(s, 0) + parity_cnf(s, 1)
            self.assertEqual(len(union), 1 << s)
            variables = ["x%d" % i for i in range(s)]
            self.assertEqual(satisfying_assignments(union, variables), [])
            for mask in range(1 << s):
                asn = {"x%d" % i: bool((mask >> i) & 1) for i in range(s)}
                falsified = [c for c in union
                             if not any(asn[v] == sg for v, sg in c)]
                self.assertEqual(len(falsified), 1)

    def test_fixing_a_bit_leaves_the_smaller_cube(self):
        for s in range(2, 6):
            union = parity_cnf(s, 0) + parity_cnf(s, 1)
            for fixed in (False, True):
                # Restrict x0 to the fixed value: clauses whose x0
                # literal is falsified survive with x0 removed, and
                # they are exactly the clauses of the cube one
                # dimension down.
                reduced = set()
                for clause in union:
                    if ("x0", not fixed) in clause:
                        reduced.add(tuple(
                            lit for lit in clause if lit[0] != "x0"))
                self.assertEqual(len(reduced), 1 << (s - 1))
                want = set()
                for mask in range(1 << (s - 1)):
                    want.add(tuple(
                        ("x%d" % (i + 1), not ((mask >> i) & 1))
                        for i in range(s - 1)))
                self.assertEqual(reduced, want)

    def test_interpolation_inequality_consistent_with_constructions(self):
        # The 62 auxiliary, 575 clause selector and the 59 auxiliary,
        # 541 clause grid at m = 256 both satisfy m + 1 <= 12 r (2k - 1)
        # with r the clause count above the 2m floor.
        for k, clauses in ((62, 575), (59, 541)):
            r = clauses - 2 * 256
            self.assertGreaterEqual(12 * r * (2 * k - 1), 256 + 1)

    def test_grid_counts_are_exact_arithmetic(self):
        selectors = 16 + 16
        chain_bits = 14 + 13
        self.assertEqual(selectors + chain_bits, 59)
        cell_clauses = 2 * 256
        chain_clauses = (14 + 1) + (13 + 1)
        self.assertEqual(cell_clauses + chain_clauses, 541)


# ------------------------------------------------------------------
# Batch 29: the one bit overlap triangle and the join tree boundary.
# ------------------------------------------------------------------


def equality_cnf(x, y):
    return [((x, False), (y, True)), ((x, True), (y, False))]


def inequality_cnf(x, y):
    return [((x, True), (y, True)), ((x, False), (y, False))]


class TestBatch29Triangle(unittest.TestCase):

    def setUp(self):
        self.f = equality_cnf("x", "y")
        self.g = equality_cnf("y", "z")
        self.h = inequality_cnf("x", "z")

    def test_components_and_pairs_are_pc(self):
        check_pc(self, self.f, ["x", "y"])
        check_pc(self, self.g, ["y", "z"])
        check_pc(self, self.h, ["x", "z"])
        check_pc(self, self.f + self.g, ["x", "y", "z"])
        check_pc(self, self.f + self.h, ["x", "y", "z"])
        check_pc(self, self.g + self.h, ["x", "y", "z"])

    def test_triple_unsat_and_up_stalls(self):
        triple = self.f + self.g + self.h
        self.assertEqual(
            satisfying_assignments(triple, ["x", "y", "z"]), [])
        conflict, derived = up_closure(triple, {})
        self.assertFalse(conflict)
        self.assertEqual(derived, {})


# ------------------------------------------------------------------
# Batches 30 and 32: decision diagram node counts.
# ------------------------------------------------------------------


def one_aux_table(m, g1):
    """The one auxiliary selector extension of R_m.

    Order: the selector s first, then the grouped visible order. The
    s = 0 branch carries z and the first g1 pairs; the s = 1 branch
    carries the remaining pairs. Projecting s recovers R_m.
    """
    order = ["s"] + grouped_order(m)

    def pred(values):
        env = dict(zip(order, values))
        if env["s"] == 0:
            if env["z"]:
                return True
            return any(env["a%d" % i] == 0 and env["b%d" % i] == 0
                       for i in range(g1))
        return any(env["a%d" % i] == 0 and env["b%d" % i] == 0
                   for i in range(g1, m))
    return table_of(len(order), pred), order


class TestBatch30DiagramCounts(unittest.TestCase):

    def test_grouped_order_no_aux(self):
        for m in range(1, 6):
            f = rm_table(m, grouped_order(m))
            self.assertEqual(obdd_nodes(f, 2 * m + 1), 3 * (1 << m) - 2,
                             "m=%d" % m)

    def test_adjacent_order_no_aux(self):
        for m in range(1, 7):
            f = rm_table(m, adjacent_order(m))
            self.assertEqual(obdd_nodes(f, 2 * m + 1), 2 * m + 1,
                             "m=%d" % m)

    def test_one_aux_projection_recovers_rm(self):
        for m in range(1, 6):
            g1 = m // 2
            f, order = one_aux_table(m, g1)
            k = len(order)
            for a in range(1 << k):
                values = tuple((a >> (k - 1 - i)) & 1 for i in range(k))
                env = dict(zip(order, values))
                vis = tuple(env[name] for name in grouped_order(m))
                # projection over s: value at s = 0 or at s = 1
                got = ((f >> ((1 << k) - 1 - a)) & 1) == 1
                a_flip = a ^ (1 << (k - 1))
                got_flip = ((f >> ((1 << k) - 1 - a_flip)) & 1) == 1
                env_vis = dict(zip(grouped_order(m), vis))
                want = bool(env_vis["z"]) or any(
                    env_vis["a%d" % i] == 0 and env_vis["b%d" % i] == 0
                    for i in range(m))
                self.assertEqual(got or got_flip, want)

    def test_one_aux_counts(self):
        expected = {1: 4, 2: 7, 3: 11, 4: 17, 5: 25, 6: 37}
        for m, want in expected.items():
            f, order = one_aux_table(m, m // 2)
            self.assertEqual(obdd_nodes(f, len(order)), want, "m=%d" % m)


class TestBatch32EightAndNinePairs(unittest.TestCase):

    def test_group_selector_construction_arithmetic(self):
        def group(g):
            return (1 << (g + 1)) - 2

        def total(g1, g2):
            return 1 + group(g1) + group(g2) + (1 << min(g1, g2))

        expected = {2: 7, 3: 11, 4: 17, 5: 25, 6: 37, 7: 53,
                    8: 77, 9: 109}
        for m, want in expected.items():
            best = min(total(g, m - g) for g in range(1, m))
            self.assertEqual(best, want, "m=%d" % m)
        self.assertEqual(total(4, 4), 77)
        self.assertEqual(total(4, 5), 109)


# ------------------------------------------------------------------
# Batch 31: simultaneous cuts, the 769 and 899 totals, capacity.
# ------------------------------------------------------------------


def hamming_code(n, r):
    """The Hamming code of length n = 2^r - 1 as a list of codewords.

    Codewords are the kernel of the parity check matrix whose
    columns are the nonzero r bit vectors.
    """
    columns = list(range(1, n + 1))
    words = []
    for mask in range(1 << n):
        syndrome = 0
        for i in range(n):
            if (mask >> i) & 1:
                syndrome ^= columns[i]
        if syndrome == 0:
            words.append(mask)
    return words


class TestBatch31CutsAndCapacity(unittest.TestCase):

    def test_exact_totals_at_256_pairs(self):
        m = 256
        self.assertEqual(4 * m - 256 + 1, 769)
        self.assertEqual(4 * m - 128 + 3, 899)

    def test_group_summation_identity(self):
        # Groups of one or two pairs, h groups, z inserted in a
        # singleton group: (h - 1) selector nodes plus 2 per singleton
        # group pair block plus 6 per pair group block plus 2 for z
        # sums to 4m - h + 1 whenever h <= m < 2h.
        for h in range(1, 40):
            for m in range(h, 2 * h):
                singles = 2 * h - m
                pairs = m - h
                total = (h - 1) + singles * 2 + pairs * 6 + 2
                self.assertEqual(total, 4 * m - h + 1)

    def test_a2_values_by_construction_and_sphere_bound(self):
        for n, r, want in ((3, 2, 2), (7, 3, 16), (15, 4, 2048)):
            words = hamming_code(n, r)
            self.assertEqual(len(words), want)
            for p, q in itertools.combinations(words, 2):
                self.assertGreaterEqual(bin(p ^ q).count("1"), 3)
            sphere = (1 << n) // (n + 1)
            self.assertEqual(sphere, want)

    def test_a2_three_by_exhaustion(self):
        best = 0
        words = list(range(8))
        for size in range(0, 9):
            for combo in itertools.combinations(words, size):
                if all(bin(p ^ q).count("1") >= 3
                       for p, q in itertools.combinations(combo, 2)):
                    best = max(best, size)
        self.assertEqual(best, 2)

    def test_capacity_pairs(self):
        a2 = {3: 2, 7: 16, 15: 2048}

        def cap_hi(k):
            return (k - 1) * (1 << k) + a2[k]

        def cap_lo(k):
            return (k - 2) * (1 << k) + 2 * a2[k]

        self.assertEqual((cap_hi(3), cap_lo(3)), (18, 12))
        self.assertEqual((cap_hi(7), cap_lo(7)), (784, 672))
        self.assertEqual((cap_hi(15), cap_lo(15)), (460800, 430080))


# ------------------------------------------------------------------
# Batch 33: width four constructions, counting substrate.
# ------------------------------------------------------------------


class TestBatch33WidthFourCounts(unittest.TestCase):

    def test_segment_arithmetic(self):
        segments = (3, 2, 2, 2, 2)
        self.assertEqual(sum(segments), 11)
        total_pairs = 11 * 10 // 2
        within = sum(s * (s - 1) // 2 for s in segments)
        self.assertEqual(total_pairs - within, 48)

    def test_bit_and_clause_totals(self):
        self.assertEqual(11 + 9 + 5 + 2, 27)
        blockers = 48 * 5
        self.assertEqual(blockers, 240)
        core = (blockers - 5) + 1 + 20
        self.assertEqual(core, 256)
        self.assertEqual(2 * core, 512)


# ------------------------------------------------------------------
# Batch 34: the hypergraph generalization.
# ------------------------------------------------------------------


def minimal_hitting_sets(edges, vertices):
    out = []
    for mask in range(1 << len(vertices)):
        t = {vertices[i] for i in range(len(vertices)) if (mask >> i) & 1}
        if all(t & e for e in edges):
            if not any((t - {v}) and all((t - {v}) & e for e in edges)
                       for v in t):
                out.append(t)
    return out


def rh_value(edges, asn):
    if asn["z"]:
        return True
    return any(all(not asn[v] for v in e) for e in edges)


def canonical_flat_cnf(edges, vertices):
    clauses = []
    for t in minimal_hitting_sets(edges, vertices):
        clauses.append(tuple([("z", True)]
                             + [(v, False) for v in sorted(t)]))
    return clauses


class TestBatch34Hypergraph(unittest.TestCase):

    def _check_hypergraph(self, edges, vertices):
        variables = list(vertices) + ["z"]
        sat = satisfying_assignments(canonical_flat_cnf(edges, vertices),
                                     variables)
        got = {tuple(s[v] for v in variables) for s in sat}
        want = set()
        for bits in itertools.product((False, True),
                                      repeat=len(variables)):
            asn = dict(zip(variables, bits))
            if rh_value(edges, asn):
                want.add(bits)
        self.assertEqual(got, want)
        mins = minimal_hitting_sets(edges, vertices)
        cnf = canonical_flat_cnf(edges, vertices)
        self.assertEqual(len(cnf), len(mins))
        # Every clause is essential, and every minimal hitting set
        # carries the private assignment the lower bound rests on:
        # z = 0 with exactly T true is forbidden, and flipping z or
        # any one member of T makes it allowed.
        for idx, t in enumerate(mins):
            asn = {v: v in t for v in vertices}
            asn["z"] = False
            self.assertFalse(rh_value(edges, asn))
            flipped = dict(asn)
            flipped["z"] = True
            self.assertTrue(rh_value(edges, flipped))
            for v in t:
                flipped = dict(asn)
                flipped[v] = False
                self.assertTrue(rh_value(edges, flipped))
            reduced = cnf[:idx] + cnf[idx + 1:]
            reduced_sat = satisfying_assignments(reduced, variables)
            self.assertTrue(any(
                all(s[v] == asn[v] for v in variables)
                for s in reduced_sat))

    def test_all_hypergraphs_on_three_vertices(self):
        vertices = ["a", "b", "c"]
        possible = [frozenset(c) for r in (1, 2, 3)
                    for c in itertools.combinations(vertices, r)]
        for pick in range(1 << len(possible)):
            edges = [possible[i] for i in range(len(possible))
                     if (pick >> i) & 1]
            if edges:
                self._check_hypergraph(edges, vertices)

    def test_disjoint_blocks_product(self):
        edges = [frozenset("ab"), frozenset("cde")]
        mins = minimal_hitting_sets(edges, ["a", "b", "c", "d", "e"])
        self.assertEqual(len(mins), 2 * 3)

    def test_overlapping_edges_example(self):
        edges = [frozenset("ab"), frozenset("bc")]
        mins = minimal_hitting_sets(edges, ["a", "b", "c"])
        self.assertEqual({frozenset(t) for t in mins},
                         {frozenset("b"), frozenset("ac")})


def path_minimal_covers(n):
    """Minimal vertex covers of the n vertex path, as size counts."""
    counts = {}
    vertices = list(range(n))
    edges = [frozenset((i, i + 1)) for i in range(n - 1)]
    for t in minimal_hitting_sets(edges, vertices):
        counts[len(t)] = counts.get(len(t), 0) + 1
    return counts


class TestPathCoverCounts(unittest.TestCase):
    """Shared substrate of batches 34, 35, and 37."""

    def test_recurrence_and_generating_function(self):
        totals = {}
        for n in range(2, 14):
            totals[n] = sum(path_minimal_covers(n).values())
        self.assertEqual(totals[2], 2)
        for n in range(3, 14):
            prev2 = totals[n - 2] if n - 2 >= 2 else 1
            prev3 = totals[n - 3] if n - 3 >= 2 else 1
            if n == 3:
                prev3 = 1
            self.assertEqual(totals[n], prev2 + prev3, "n=%d" % n)

    def test_size_distribution_matches_recurrence(self):
        # Maximal independent sets: I_0 = 1, I_1 = u, I_2 = 2u, and
        # I_n = u (I_{n-2} + I_{n-3}). Minimal covers are complements.
        polys = {0: {0: 1}, 1: {1: 1}, 2: {1: 2}}
        for n in range(3, 14):
            poly = {}
            for src in (n - 2, n - 3):
                for size, count in polys[src].items():
                    poly[size + 1] = poly.get(size + 1, 0) + count
            polys[n] = poly
        for n in range(2, 14):
            want = {}
            for size, count in polys[n].items():
                want[n - size] = count
            self.assertEqual(path_minimal_covers(n), want, "n=%d" % n)

    def test_total_literal_count_generating_function(self):
        # Coefficients of (1 + t + 2 t^2 + t^3) / (1 - t^2 - t^3)^2.
        coeff = [0] * 14
        rhs = {0: 1, 1: 1, 2: 2, 3: 1}
        denom = {0: 1, 2: -2, 3: -2, 4: 1, 5: 2, 6: 1}
        for n in range(14):
            total = rhs.get(n, 0)
            for shift, c in denom.items():
                if shift and n - shift >= 0:
                    total -= c * coeff[n - shift]
            coeff[n] = total
        for n in range(2, 14):
            brute = sum((size + 1) * count
                        for size, count in path_minimal_covers(n).items())
            self.assertEqual(brute, coeff[n], "n=%d" % n)

    def test_largest_minimal_cover(self):
        for n in range(2, 14):
            self.assertEqual(max(path_minimal_covers(n)),
                             (2 * n) // 3, "n=%d" % n)


# ------------------------------------------------------------------
# Batch 35: the hard ball batch, path construction and diagrams.
# ------------------------------------------------------------------


def path_relation_table(n):
    order = ["z"] + ["v%d" % i for i in range(1, n + 1)]

    def pred(values):
        env = dict(zip(order, values))
        if env["z"]:
            return True
        return any(env["v%d" % i] == 0 and env["v%d" % (i + 1)] == 0
                   for i in range(1, n))
    return table_of(len(order), pred), order


def path_horn_encoding(n):
    """The batch 35 path construction, built exactly as relayed."""
    m = n - 1
    clauses = []
    aux = []

    def flag(name):
        aux.append(name)
        return name

    t = {i: flag("t%d" % i) for i in range(1, m + 1)}
    for i in range(1, m + 1):
        clauses.append((("v%d" % i, False), (t[i], True)))
        clauses.append((("v%d" % (i + 1), False), (t[i], True)))
    p = {1: t[1]}
    for j in range(2, m + 1):
        p[j] = flag("P%d" % j)
        clauses.append(((p[j - 1], False), (t[j], False), (p[j], True)))
    q = {m: t[m]}
    for j in range(m - 1, 0, -1):
        q[j] = flag("Q%d" % j)
        clauses.append(((t[j], False), (q[j + 1], False), (q[j], True)))
    clauses.append(((p[m], False), ("z", True)))
    for j in range(1, n + 1):
        left = p[j - 2] if j - 2 >= 1 else None
        right = q[j + 1] if j + 1 <= m else None
        v = "v%d" % j
        if left and right:
            g = flag("g%d" % j)
            clauses.append(((left, False), (right, False), (g, True)))
            clauses.append(((g, False), (v, False), ("z", True)))
        elif left:
            clauses.append(((left, False), (v, False), ("z", True)))
        elif right:
            clauses.append(((right, False), (v, False), ("z", True)))
    visible = ["v%d" % i for i in range(1, n + 1)] + ["z"]
    return clauses, visible, aux


class TestBatch35HardBall(unittest.TestCase):

    def test_path_obdd_exact(self):
        for n in range(2, 10):
            f, order = path_relation_table(n)
            self.assertEqual(obdd_nodes(f, len(order)), 2 * n - 1,
                             "n=%d" % n)

    def test_construction_counts(self):
        for n in range(4, 9):
            clauses, visible, aux = path_horn_encoding(n)
            self.assertEqual(len(aux), 4 * n - 9, "n=%d" % n)
            self.assertEqual(len(clauses), 6 * n - 9, "n=%d" % n)
            for clause in clauses:
                self.assertLessEqual(len(clause), 3)
                positives = [lit for lit in clause if lit[1]]
                self.assertLessEqual(len(positives), 1)

    def test_construction_projection_and_visible_pc(self):
        for n in (4, 5):
            clauses, visible, aux = path_horn_encoding(n)
            variables = visible + aux
            sat = satisfying_assignments(clauses, variables)
            projected = {tuple(s[v] for v in visible) for s in sat}
            want = set()
            for bits in itertools.product((False, True),
                                          repeat=len(visible)):
                asn = dict(zip(visible, bits))
                if asn["z"] or any(
                        not asn["v%d" % i] and not asn["v%d" % (i + 1)]
                        for i in range(1, n)):
                    want.add(bits)
            self.assertEqual(projected, want)
            check_pc(self, clauses, variables, scope_variables=visible)


# ------------------------------------------------------------------
# Batch 36: the near linear encoding and segment tree counts.
# ------------------------------------------------------------------


def segment_cover(m, lo, hi):
    """Canonical segment tree cover of the interval [lo, hi)."""
    size = 1
    while size < m:
        size *= 2
    nodes = []

    def walk(node, nlo, nhi):
        if lo <= nlo and nhi <= hi:
            nodes.append(node)
            return
        mid = (nlo + nhi) // 2
        if lo < mid:
            walk(2 * node, nlo, mid)
        if hi > mid:
            walk(2 * node + 1, mid, nhi)

    if lo < hi:
        walk(1, 0, size)
    return nodes


class TestBatch36SegmentTree(unittest.TestCase):

    def test_interval_cover_bound(self):
        for m in range(1, 129):
            bound = 2 * math.ceil(math.log2(m)) + 2 if m > 1 else 1
            for lo in range(m):
                for hi in range(lo + 1, m + 1):
                    self.assertLessEqual(len(segment_cover(m, lo, hi)),
                                         bound)

    def test_incidence_identity(self):
        rng = random.Random(20261124)
        for _ in range(60):
            n = rng.randint(1, 9)
            vertices = list(range(n))
            edges = []
            for _ in range(rng.randint(1, 8)):
                edges.append({v for v in vertices if rng.random() < 0.4})
            degrees = {v: sum(1 for e in edges if v in e)
                       for v in vertices}
            total_inc = sum(len(e) for e in edges)
            self.assertEqual(sum(d + 1 for d in degrees.values()),
                             total_inc + n)


# ------------------------------------------------------------------
# Batch 37: path diagrams over all orders.
# ------------------------------------------------------------------


class TestBatch37PathOrders(unittest.TestCase):

    def test_minimum_over_all_orders(self):
        for n in (4, 5):
            base, order = path_relation_table(n)
            k = len(order)
            best = None
            for perm in itertools.permutations(range(k)):
                # Rebuild the table under the permuted order.
                def pred(values, perm=perm):
                    env = [0] * k
                    for pos, src in enumerate(perm):
                        env[src] = values[pos]
                    return ((base >> ((1 << k) - 1 - sum(
                        env[i] << (k - 1 - i) for i in range(k)))) & 1) == 1
                f = table_of(k, pred)
                size = obdd_nodes(f, k)
                if best is None or size < best:
                    best = size
            self.assertEqual(best, 2 * n - 3, "n=%d" % n)
            self.assertEqual(obdd_nodes(base, k), 2 * n - 1)


# ------------------------------------------------------------------
# Batch 38: the candidate automata encoding, finite substrate.
# ------------------------------------------------------------------


class TestBatch38AutomataSubstrate(unittest.TestCase):

    def test_grouping_arithmetic(self):
        # Reducing s values to one root by repeatedly pairing values
        # and inserting one parent per pair takes exactly s - 1
        # inserted grouping variables.
        for s in range(1, 65):
            level = s
            internal = 0
            while level > 1:
                parents = level // 2
                internal += parents
                level = parents + (level % 2)
            self.assertEqual(internal, s - 1)

    def test_nfa_completion(self):
        rng = random.Random(20261124)
        for _ in range(40):
            states = list(range(rng.randint(1, 3)))
            alphabet = (0, 1)
            delta = {}
            for st in states:
                for sym in alphabet:
                    if rng.random() < 0.7:
                        delta[(st, sym)] = {
                            s for s in states if rng.random() < 0.5}
            accept = {s for s in states if rng.random() < 0.5}

            def runs(delta_map, word):
                current = {0}
                for sym in word:
                    nxt = set()
                    for st in current:
                        nxt |= delta_map.get((st, sym), set())
                    current = nxt
                    if not current:
                        break
                return current

            sink = len(states)
            completed = dict(delta)
            for st in states + [sink]:
                for sym in alphabet:
                    if not completed.get((st, sym)):
                        completed[(st, sym)] = {sink}
            for length in range(0, 7):
                for word in itertools.product(alphabet, repeat=length):
                    before = runs(delta, word)
                    after = runs(completed, word)
                    self.assertEqual(bool(before & accept),
                                     bool(after & accept))
                    self.assertTrue(after)


# ------------------------------------------------------------------
# Batch 39: the exact width two hypergraph classification.
# ------------------------------------------------------------------


def majority_closed(edges, vertices):
    variables = list(vertices) + ["z"]
    sat = []
    for bits in itertools.product((False, True), repeat=len(variables)):
        asn = dict(zip(variables, bits))
        if rh_value(edges, asn):
            sat.append(bits)
    sat_set = set(sat)
    for p, q, r in itertools.product(sat, repeat=3):
        maj = tuple((p[i] + q[i] + r[i]) >= 2
                    for i in range(len(variables)))
        if maj not in sat_set:
            return False
    return True


class TestBatch39WidthTwoClassification(unittest.TestCase):

    def test_classification_on_three_vertices(self):
        vertices = ["a", "b", "c"]
        possible = [frozenset(c) for r in (1, 2, 3)
                    for c in itertools.combinations(vertices, r)]
        for pick in range(1 << len(possible)):
            edges = [possible[i] for i in range(len(possible))
                     if (pick >> i) & 1]
            if not edges:
                continue
            minimal_edges = [e for e in edges
                             if not any(o < e for o in edges)]
            self.assertEqual(majority_closed(edges, vertices),
                             len(minimal_edges) <= 1,
                             "edges=%r" % (edges,))

    def test_single_edge_cnf_is_exact_and_pc(self):
        vertices = ["a", "b", "c"]
        edge = frozenset("ab")
        clauses = [(("z", True), (v, False)) for v in sorted(edge)]
        variables = vertices + ["z"]
        sat = satisfying_assignments(clauses, variables)
        got = {tuple(s[v] for v in variables) for s in sat}
        want = set()
        for bits in itertools.product((False, True), repeat=4):
            if rh_value([edge], dict(zip(variables, bits))):
                want.add(bits)
        self.assertEqual(got, want)
        check_pc(self, clauses, variables)

    def test_two_minimal_edges_majority_counterexample(self):
        vertices = ["a", "b", "c"]
        edges = [frozenset("ab"), frozenset("bc")]
        rows = []
        for e in edges:
            asn = {v: v not in e for v in vertices}
            asn["z"] = False
            rows.append(asn)
        third = {v: rows[0][v] or rows[1][v] for v in vertices}
        third["z"] = True
        for asn in rows + [third]:
            self.assertTrue(rh_value(edges, asn))
        maj = {v: (rows[0][v] + rows[1][v] + third[v]) >= 2
               for v in vertices + ["z"]}
        self.assertFalse(rh_value(edges, maj))


# ------------------------------------------------------------------
# Batch 40: adaptive audit bounds, arithmetic substrate.
# ------------------------------------------------------------------


class TestBatch40AuditBounds(unittest.TestCase):

    def test_zero_hit_numeric_example(self):
        bound = 1 - 0.05 ** (1 / 1000)
        self.assertAlmostEqual(bound, 0.002991, places=5)

    def test_one_hit_numeric_example(self):
        lam = math.log(2)
        bound = (2 * lam * 1 + 2 * math.log(1 / 0.05)) / 1000
        self.assertAlmostEqual(bound, 0.00738, places=4)

    def test_alpha_spending_sums_to_alpha(self):
        alpha = 0.05
        total = sum(6 * alpha / (math.pi ** 2 * t * t)
                    for t in range(1, 200000))
        self.assertAlmostEqual(total, alpha, places=3)

    def test_zero_hit_bound_equivalence(self):
        t = 1000
        alpha = 0.05
        threshold = 1 - alpha ** (1 / t)
        for i in range(1, 400):
            q = i / 400 * 0.02
            if abs(q - threshold) < 1e-9:
                continue
            self.assertEqual((1 - q) ** t <= alpha, q >= threshold)

    def test_mixture_counterexample_arithmetic(self):
        eps = 0.1
        big_m = 1000
        mixed = 1 - eps + eps / big_m
        self.assertAlmostEqual(mixed, 0.9001, places=6)
        self.assertAlmostEqual(1 / big_m, 0.001, places=6)
        self.assertGreater(mixed, 900 * (1 / big_m))


# ------------------------------------------------------------------
# Batch 41: cycle diagrams and path costs.
# ------------------------------------------------------------------


def cycle_table(n, order):
    def pred(values):
        env = dict(zip(order, values))
        return any(env["v%d" % i] == 0
                   and env["v%d" % ((i + 1) % n)] == 0
                   for i in range(n))
    return table_of(len(order), pred)


class TestBatch41Cycles(unittest.TestCase):

    def test_cycle_minimum_over_all_orders(self):
        expected = {5: 9, 6: 12}
        for n, want in expected.items():
            order = ["v%d" % i for i in range(n)]
            best = None
            for perm in itertools.permutations(order):
                f = cycle_table(n, list(perm))
                size = obdd_nodes(f, n)
                if best is None or size < best:
                    best = size
            self.assertEqual(best, want, "n=%d" % n)


    def test_cycle_seven_on_the_formula_line(self):
        # The relay attaining order for the 4n - 13 line at n = 7,
        # named in the relay text itself: 1, 2, 4, 3, 6, 5, 7.
        order = ["v0", "v1", "v3", "v2", "v5", "v4", "v6"]
        f = cycle_table(7, order)
        self.assertEqual(obdd_nodes(f, 7), 4 * 7 - 13)


# ------------------------------------------------------------------
# Batch 42: the frontier identity and the parity full PC cost.
# ------------------------------------------------------------------


def parity_chain_encoding(n):
    """Width three full PC parity chain: z = x_1 xor ... xor x_n.

    Bits b_1..b_{n+1} are x_1..x_n and z. Blocks of three consecutive
    chain bits share one auxiliary each: n - 1 blocks, n - 2
    auxiliaries, 4 clauses per block.
    """
    bits = ["x%d" % i for i in range(1, n + 1)] + ["z"]
    aux = ["s%d" % i for i in range(1, n - 1)]
    chain = bits[:1]
    clauses = []
    # Build the chain of triples: (b_1, b_2, s_1), (s_1, b_3, s_2),
    # ..., (s_{n-2}, b_n, z). Each triple has even parity.
    triples = []
    prev = bits[0]
    ai = 0
    for j in range(1, n):
        if j == n - 1:
            triples.append((prev, bits[j], bits[n]))
        else:
            triples.append((prev, bits[j], aux[ai]))
            prev = aux[ai]
            ai += 1
    if n == 2:
        triples = [(bits[0], bits[1], bits[2])]
    for a, b, c in triples:
        for va, vb, vc in itertools.product((False, True), repeat=3):
            if va ^ vb ^ vc:
                clauses.append(((a, not va), (b, not vb), (c, not vc)))
    variables = bits + aux
    return clauses, variables, aux


class TestBatch42FrontierAndParity(unittest.TestCase):

    def test_parity_chain_counts_and_pc(self):
        for n in range(2, 6):
            clauses, variables, aux = parity_chain_encoding(n)
            self.assertEqual(len(aux), max(0, n - 2))
            self.assertEqual(len(clauses), 4 * (n - 1))
            sat = satisfying_assignments(clauses, variables)
            visible = ["x%d" % i for i in range(1, n + 1)] + ["z"]
            projected = {tuple(s[v] for v in visible) for s in sat}
            want = set()
            for bits in itertools.product((False, True),
                                          repeat=len(visible)):
                if bits[-1] == (sum(bits[:-1]) % 2 == 1):
                    want.add(bits)
            self.assertEqual(projected, want)
            if n <= 4:
                check_pc(self, clauses, variables)

    def test_parity_majority_and_meet_counterexamples(self):
        def ok(x1, x2, z):
            return z == (x1 ^ x2)
        rows = [(1, 1, 0), (1, 0, 1), (0, 1, 1)]
        for row in rows:
            self.assertTrue(ok(*row))
        maj = tuple((rows[0][i] + rows[1][i] + rows[2][i]) >= 2
                    for i in range(3))
        self.assertFalse(ok(*maj))
        self.assertTrue(ok(1, 0, 1) and ok(0, 1, 1))
        self.assertFalse(ok(0, 0, 1))

    def test_parity_flat_cnf_essential_clauses(self):
        for n in range(2, 5):
            visible = ["x%d" % i for i in range(1, n + 1)] + ["z"]
            clauses = []
            rows = []
            for bits in itertools.product((False, True),
                                          repeat=len(visible)):
                if bits[-1] != (sum(bits[:-1]) % 2 == 1):
                    asn = dict(zip(visible, bits))
                    clauses.append(tuple((v, not asn[v])
                                         for v in visible))
                    rows.append(bits)
            self.assertEqual(len(clauses), 1 << n)
            for idx, bits in enumerate(rows):
                reduced = clauses[:idx] + clauses[idx + 1:]
                sat = satisfying_assignments(reduced, visible)
                self.assertIn(bits, {tuple(s[v] for v in visible)
                                     for s in sat})

    def test_hub_triangle_inequality_reduction(self):
        for m in range(1, 201):
            best = min(k for k in range(0, 40)
                       if 2 * k * k + 2 * k + 3 >= 2 * m + 2)
            formula = math.ceil((math.sqrt(4 * m + 1) - 1) / 2)
            self.assertEqual(best, formula)
            self.assertGreaterEqual(best * (best + 1), m)
            if best:
                self.assertLess((best - 1) * best, m)

    def test_frontier_identity_on_synthetic_clouds(self):
        rng = random.Random(20261124)
        for _ in range(60):
            g = rng.choice([2, 3, 4])
            formulas = []
            for _ in range(rng.randint(1, 4)):
                witnesses = []
                for _ in range(rng.randint(1, 5)):
                    plen = rng.randint(0, 9)
                    logt = rng.randint(0, 9)
                    witnesses.append((plen, logt))
                formulas.append(witnesses)
            d_val = Fraction(0)
            b_val = 0
            for witnesses in formulas:
                h = min(Fraction(max(plen, logt), 1)
                        for plen, logt in witnesses)
                d_val = max(d_val, h / g)
                b_here = min(-(-max(plen, logt) // g)
                             for plen, logt in witnesses)
                b_val = max(b_val, b_here)
                # The per formula two sided bound h <= L <= 2h + 1,
                # with L from the h minimizing witness and integer
                # runtime t = 2^logt.
                plen, logt = min(witnesses,
                                 key=lambda w: max(w[0], w[1]))
                h_min = max(plen, logt)
                # ceil(log2(t + 1)) for t = 2^logt: it is 1 at
                # logt = 0 (t = 1) and logt + 1 above that.
                ceil_log = logt + 1 if logt >= 1 else 1
                ell = plen + ceil_log
                self.assertLessEqual(h_min, ell)
                self.assertLessEqual(ell, 2 * h_min + 1)
            ceil_d = -(-d_val.numerator // d_val.denominator)
            self.assertEqual(b_val, ceil_d)


# ------------------------------------------------------------------
# Batch 43: the bounded description experiment, run as proposed.
# ------------------------------------------------------------------


FOUR_CODES = {
    "0": ("A", 8),
    "10": ("A", 1),
    "110": ("B", 4),
    "111": None,
}


class TestBatch43BoundedDescription(unittest.TestCase):

    def test_codes_are_prefix_free(self):
        codes = list(FOUR_CODES)
        for p, q in itertools.combinations(codes, 2):
            self.assertFalse(p.startswith(q) or q.startswith(p))
        kraft = sum(Fraction(1, 1 << len(c)) for c in codes)
        self.assertEqual(kraft, 1)

    def test_halted_mass_steps(self):
        def mass(t):
            return sum(Fraction(1, 1 << len(c))
                       for c, out in FOUR_CODES.items()
                       if out is not None and out[1] <= t)
        self.assertEqual(mass(0), 0)
        self.assertEqual(mass(1), Fraction(1, 4))
        for t in range(4, 8):
            self.assertEqual(mass(t), Fraction(3, 8))
        self.assertEqual(mass(8), Fraction(7, 8))

    def test_bounded_minimum_description(self):
        def k_of_a(t):
            cands = [len(c) for c, out in FOUR_CODES.items()
                     if out is not None and out[0] == "A" and out[1] <= t]
            return min(cands) if cands else None
        self.assertIsNone(k_of_a(0))
        for t in range(1, 8):
            self.assertEqual(k_of_a(t), 2)
        self.assertEqual(k_of_a(8), 1)
        self.assertEqual(k_of_a(100), 1)

    def test_levin_cost_of_a_is_three(self):
        def cost(code):
            out = FOUR_CODES[code]
            return len(code) + math.ceil(math.log2(out[1] + 1))
        costs = {c: cost(c) for c, out in FOUR_CODES.items()
                 if out is not None and out[0] == "A"}
        self.assertEqual(costs, {"0": 5, "10": 3})
        self.assertEqual(min(costs.values()), 3)

    def test_trace_multiplicities(self):
        counts = {}
        for seq in range(1 << 16):
            words = [(seq >> (4 * i)) & 15 for i in range(4)]
            trace = tuple(bin(w).count("1") for w in words)
            counts[trace] = counts.get(trace, 0) + 1
        self.assertEqual(len(counts), 625)
        for trace, count in counts.items():
            want = 1
            for k in trace:
                want *= math.comb(4, k)
            self.assertEqual(count, want)
        probs = [math.comb(4, k) / 16 for k in range(5)]
        entropy = -sum(p * math.log2(p) for p in probs)
        self.assertAlmostEqual(entropy, 2.031, places=3)


if __name__ == "__main__":
    unittest.main()


# ------------------------------------------------------------------
# The claim records for all seventeen batches, audited.
# ------------------------------------------------------------------


class TestClaimRecordsAudit(unittest.TestCase):

    def test_records_audit_to_the_recorded_outcome(self):
        import json
        from pathlib import Path
        root = Path(__file__).resolve().parents[2]
        records_path = (root / "docs" / "infrastructure-documents"
                        / "project"
                        / "obstruction-review-relayed-batches-claims-"
                        "2026-12-02.json")
        records = json.loads(records_path.read_text(encoding="utf-8"))
        self.assertEqual(len(records), 17)
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "obstruction_review", root / "runner" / "tools"
            / "obstruction_review.py")
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        results = module.audit_review(records)
        # Thirteen batches carry no machine readable obstruction:
        # 27, 31, 38, and 39, plus 28, 29, and 34 after literature
        # pass slice 1, plus 30 and 32 after literature pass
        # slice 2, plus 35 and 36 after literature pass slice 3,
        # plus 40 and 43 after literature pass slice 4, which
        # closed the pass (each checked batch keeps a prose
        # obstruction on its record where its exact numbers
        # stayed unfound).
        clean = [r for r in records
                 if r["statement"] not in results]
        self.assertEqual(len(clean), 13)
        # Every batch is now pinned by a committed test, so no
        # record carries UNPINNED_BY_TEST.
        for codes in results.values():
            self.assertNotIn("UNPINNED_BY_TEST", codes)
        # No record carries PRIOR_WORK_UNCHECKED after literature
        # pass slice 4 (rows 37, 40, 42, and 43 checked last, with
        # sources named and negative searches logged), so the
        # literature pass stands closed over all seventeen.
        prior = [s for s, codes in results.items()
                 if "PRIOR_WORK_UNCHECKED" in codes]
        self.assertEqual(len(prior), 0)
        alone = [s for s, codes in results.items()
                 if codes == ["PRIOR_WORK_UNCHECKED"]]
        self.assertEqual(len(alone), 0)
        # Batches 33, 37, and 41 carry UNPINNED_DEPENDENCY for the
        # relay body the record does not hold.
        missing_body = [r for r in records
                        if r["unpinned_dependencies"]
                        and "absent from the relay text"
                        in r["unpinned_dependencies"][0]]
        self.assertEqual(len(missing_body), 3)
        for record in missing_body:
            self.assertIn("UNPINNED_DEPENDENCY",
                          results[record["statement"]])
        # Batch 42, the Candidate C frontier form, carries the
        # transfer and dependency obstructions.
        frontier = [r for r in records
                    if r["statement"].startswith(
                        "The Candidate C frontier")][0]
        self.assertEqual(
            set(results[frontier["statement"]]),
            {"TRANSFER_WITHOUT_FIELD",
             "UNPINNED_DEPENDENCY"})
        self.assertEqual(len(results), 4)
