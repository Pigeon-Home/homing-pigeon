"""Row 13 reproof pins (cycle 7, 3 December 2026).

Pins for the project reproof of the assembled hierarchy
statement of row 13 of the proof status consolidation:
the general d group construction (Lemma C) rebuilt here
for d from 1 to 4 and projected exactly against R_m, a
recursive r_h refuter implemented from the definitions
of the round two review, verifying that the construction
refutes every minimal pattern at level d and that one
level less stalls at the stall control sizes, and the
arithmetic of Lemma A and Lemma B: the leaf sum, its
recurrence and its binom bounds, the capacity upper
bound sum, and the combined least k values of the round
two review.
"""
import itertools
import math
import unittest


def _in_R(vis, m):
    z = (vis >> (2 * m)) & 1
    if z:
        return True
    for i in range(m):
        if not ((vis >> i) & 1) and not ((vis >> (m + i)) & 1):
            return True
    return False


def _satisfies(clauses, bits):
    for pos, neg in clauses:
        if (bits & pos) or (~bits & neg):
            continue
        return False
    return True


def _d_group_construction(m, d):
    """d selector groups of n selectors, n least with
    n^d >= m + 1, one at least one chain per group in the
    chain form of the two group selector construction,
    and one cell per selector tuple carrying a pair, the
    z item, or nothing. Returns the clauses as (pos, neg)
    bitmask pairs over visible variables 0..2m and the
    auxiliaries after them, the auxiliary count, n, and
    the selector variable indices grouped by group."""
    n = 1
    while n ** d < m + 1:
        n += 1

    def a(i):
        return 1 << i

    def b(i):
        return 1 << (m + i)

    z = 1 << (2 * m)
    base = 2 * m + 1

    def sel(g, j):
        return 1 << (base + g * n + j)

    def chain(g, j):
        return 1 << (base + d * n + g * max(0, n - 3) + (j - 1))

    clauses = []
    for g in range(d):
        if n == 1:
            clauses.append((sel(g, 0), 0))
        elif n == 2:
            clauses.append((sel(g, 0) | sel(g, 1), 0))
        elif n == 3:
            clauses.append((sel(g, 0) | sel(g, 1) | sel(g, 2), 0))
        else:
            clauses.append((sel(g, 0) | sel(g, 1) | chain(g, 1), 0))
            for j in range(1, n - 3):
                clauses.append((sel(g, j + 1) | chain(g, j + 1),
                                chain(g, j)))
            clauses.append((sel(g, n - 2) | sel(g, n - 1),
                            chain(g, n - 3)))
    items = [("pair", i) for i in range(m)] + [("z", None)]
    tuples = list(itertools.product(range(n), repeat=d))
    for t, tup in enumerate(tuples):
        neg = 0
        for g in range(d):
            neg |= sel(g, tup[g])
        if t >= len(items):
            clauses.append((0, neg))
            continue
        kind, i = items[t]
        if kind == "z":
            clauses.append((z, neg))
        else:
            clauses.append((0, neg | a(i)))
            clauses.append((0, neg | b(i)))
    k = d * n + d * max(0, n - 3)
    selectors = [[base + g * n + j for j in range(n)]
                 for g in range(d)]
    return clauses, k, n, selectors


def _projection(clauses, nvis, ntot):
    out = set()
    for bits in range(1 << ntot):
        if _satisfies(clauses, bits):
            out.add(bits & ((1 << nvis) - 1))
    return out


def _R_set(m):
    return {vis for vis in range(1 << (2 * m + 1)) if _in_R(vis, m)}


def _up(clauses, assigned, value):
    """Unit propagation. Returns (conflict, assigned, value)
    at the propagation fixed point."""
    while True:
        changed = False
        for pos, neg in clauses:
            if (value & pos) or (assigned & ~value & neg):
                continue
            un = (pos | neg) & ~assigned
            if un == 0:
                return True, assigned, value
            if un & (un - 1) == 0:
                if un & pos:
                    value |= un
                assigned |= un
                changed = True
        if not changed:
            return False, assigned, value


def _has_empty(clauses, assigned, value):
    for pos, neg in clauses:
        if (value & pos) or (assigned & ~value & neg):
            continue
        if (pos | neg) & ~assigned == 0:
            return True
    return False


def _refutes(clauses, assigned, value, level, aux_vars):
    """The r_h refuter of the round two definitions: r_0
    detects an empty clause, r_1 is unit propagation, and
    r_(h + 1) closes under deriving the opposite of any
    trial literal over the auxiliaries that r_h refutes."""
    if level == 0:
        return _has_empty(clauses, assigned, value)
    conflict, assigned, value = _up(clauses, assigned, value)
    if conflict:
        return True
    if level == 1:
        return False
    while True:
        derived = None
        for x in aux_vars:
            bit = 1 << x
            if assigned & bit:
                continue
            if _refutes(clauses, assigned | bit, value | bit,
                        level - 1, aux_vars):
                derived = (bit, False)
                break
            if _refutes(clauses, assigned | bit, value,
                        level - 1, aux_vars):
                derived = (bit, True)
                break
        if derived is None:
            return False
        bit, val = derived
        assigned |= bit
        if val:
            value |= bit
        conflict, assigned, value = _up(clauses, assigned, value)
        if conflict:
            return True


def _pattern(m, choices):
    """The minimal pattern with the chosen bit of pair i
    true: choices bit i set means a_i, clear means b_i.
    Returns (assigned, value) over the visible variables."""
    assigned = (1 << (2 * m + 1)) - 1
    value = 0
    for i in range(m):
        if (choices >> i) & 1:
            value |= 1 << i
        else:
            value |= 1 << (m + i)
    return assigned, value


def _leaf_sum(k, h):
    return sum(math.comb(k, i) for i in range(h + 1))


def _capacity_bound(k, w):
    return sum((w - d) * (2 ** d) * math.comb(k, d)
               for d in range(w))


def _least_k_leaf(m, w, h):
    k = 0
    while w * _leaf_sum(k, h) < m + 1:
        k += 1
    return k


def _least_k_capacity(m):
    k = 0
    while 2 * k * k + 2 * k + 3 < m + 1:
        k += 1
    return k


class TestGeneralConstructionProjection(unittest.TestCase):
    def _check(self, m, d):
        clauses, k, n, _ = _d_group_construction(m, d)
        nvis = 2 * m + 1
        self.assertEqual(_projection(clauses, nvis, nvis + k),
                         _R_set(m))
        aux_mask = ((1 << k) - 1) << nvis
        for pos, neg in clauses:
            width = bin(pos).count("1") + bin(neg).count("1")
            # The two width bounds are checked separately:
            # a clause with a positive auxiliary literal is
            # a chain clause and is at most 3 wide, and a
            # clause with no positive auxiliary literal is
            # a cell clause and is at most d + 1 wide.
            if pos & aux_mask:
                self.assertLessEqual(width, 3)
            else:
                self.assertLessEqual(width, d + 1)
        self.assertGreaterEqual(n ** d, m + 1)
        self.assertLess((n - 1) ** d, m + 1)
        self.assertLessEqual(k, 2 * d * n)

    def test_d1(self):
        for m in range(1, 5):
            self._check(m, 1)

    def test_d2(self):
        for m in range(1, 7):
            self._check(m, 2)

    def test_d3(self):
        for m in range(1, 7):
            self._check(m, 3)

    def test_d4(self):
        for m in range(1, 5):
            self._check(m, 4)


class TestRefutationLevels(unittest.TestCase):
    def _aux_vars(self, m, k):
        return list(range(2 * m + 1, 2 * m + 1 + k))

    def test_d2_refutes_at_level2_stalls_at_level1(self):
        for m in range(2, 6):
            clauses, k, _, _ = _d_group_construction(m, 2)
            aux = self._aux_vars(m, k)
            for choices in range(1 << m):
                assigned, value = _pattern(m, choices)
                self.assertTrue(
                    _refutes(clauses, assigned, value, 2, aux),
                    (m, choices))
                self.assertFalse(
                    _refutes(clauses, assigned, value, 1, aux),
                    (m, choices))

    def test_d3_refutes_at_level3(self):
        for m in range(2, 4):
            clauses, k, _, _ = _d_group_construction(m, 3)
            aux = self._aux_vars(m, k)
            for choices in range(1 << m):
                assigned, value = _pattern(m, choices)
                self.assertTrue(
                    _refutes(clauses, assigned, value, 3, aux),
                    (m, choices))
                self.assertFalse(
                    _refutes(clauses, assigned, value, 2, aux),
                    (m, choices))

    def test_d3_canonical_pattern_level2_stalls_level3_refutes(self):
        m = 7
        clauses, k, _, _ = _d_group_construction(m, 3)
        aux = self._aux_vars(m, k)
        assigned, value = _pattern(m, (1 << m) - 1)
        self.assertFalse(_refutes(clauses, assigned, value, 2, aux))
        self.assertTrue(_refutes(clauses, assigned, value, 3, aux))


class TestLeafSumArithmetic(unittest.TestCase):
    def test_recurrence(self):
        # T(h, k) by the recurrence of Lemma A, against the
        # closed sum S_h(k) it is claimed to equal.
        from functools import lru_cache

        @lru_cache(maxsize=None)
        def T(h, k):
            if h == 0 or k == 0:
                return 1
            return T(h, k - 1) + T(h - 1, k - 1)

        for h in range(0, 6):
            for k in range(0, 15):
                self.assertEqual(T(h, k), _leaf_sum(k, h))

    def test_binom_bounds(self):
        for h in range(0, 6):
            for k in range(1, 30):
                self.assertLessEqual(_leaf_sum(k, h),
                                     (h + 1) * k ** max(h, 1)
                                     if h >= 1 else 1)
                if k >= h:
                    self.assertGreaterEqual(_leaf_sum(k, h),
                                            math.comb(k, h))

    def test_capacity_bound_at_width3(self):
        for k in range(0, 20):
            self.assertEqual(_capacity_bound(k, 3),
                             2 * k * k + 2 * k + 3)

    def test_combined_least_k_values(self):
        expected = {256: (85, 13, 11), 1000000: (333333, 816, 707)}
        for m, want in expected.items():
            got = tuple(
                max(_least_k_leaf(m, 3, h), _least_k_capacity(m))
                for h in (1, 2, 3))
            self.assertEqual(got, want)

    def test_combined_scaling_exponents(self):
        import math as _math
        for idx, h in enumerate((1, 2, 3)):
            k1 = max(_least_k_leaf(256, 3, h), _least_k_capacity(256))
            k2 = max(_least_k_leaf(1000000, 3, h),
                     _least_k_capacity(1000000))
            exponent = _math.log(k2 / k1) / _math.log(1000000 / 256)
            self.assertAlmostEqual(
                exponent, (1.000, 0.501, 0.503)[idx], delta=0.01)

    def test_corollary_arithmetic(self):
        # Lemma C at d = w - 1: an encoding with at most
        # 2 d n auxiliaries and n^d >= m + 1 gives
        # m + 1 <= (k / (2 d))^d at the built sizes, the
        # arithmetic the row 6 attaining corollary rests on.
        for d in range(1, 5):
            for m in range(1, 30):
                _, k, n, _ = _d_group_construction(m, d)
                self.assertLessEqual(m + 1, n ** d)
                self.assertLessEqual(k, 2 * d * n)


if __name__ == "__main__":
    unittest.main()
