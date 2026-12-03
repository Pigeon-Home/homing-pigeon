#!/usr/bin/env python3
"""The row 6 reproof, first piece: the exact capacity
equivalence, exercised mechanically in both directions.

docs/infrastructure-documents/project/
row-6-reproof-supposition-2026-12-03.md states the
supposition this module settles, and
row-6-reproof-run-2026-12-03.md records the hand reproof
beside these pins. Row 6 of the proof status consolidation
of 24 November 2026: an exact width w encoding of R_m with
k auxiliaries exists if and only if m + 1 <= C(k, w), where
C(k, w) is the largest sum of (w - width(D)) over the
clauses of a minimally unsatisfiable CNF on at most k
variables of width at most w. The consolidation files the
general equivalence as the relayed argument; this module
pins its two directions mechanically at small sizes.

Variables follow the layout of
test_v4_projection_width.py: a_i at bit i, b_i at bit
m + i, z at bit 2m, auxiliaries after. A clause is
(pos, neg): masks of the variables appearing positively
and negatively.

1. Necessity, mechanically. For the block construction
   (m 1 to 4) and the selector construction (m 1 to 5),
   for every minimal pattern (z false, exactly one true
   bit per pair): restrict the encoding to the pattern,
   keep at most one witness clause per distinct residual
   auxiliary clause (the deduplication the Argon review
   of this cycle required), greedily delete to a
   minimally unsatisfiable core, and verify: the core is
   minimally unsatisfiable; its capacity sum is at least
   m + 1; the disjunction of the visible parts of the
   witness clauses contains z and the negated chosen bit
   of every pair; and the chain |V| <= sum |vis(C_D)| <=
   capacity sum holds term by term.
2. Sufficiency, mechanically. The minimally
   unsatisfiable families at width 3 are re-enumerated
   here (counts 1, 2, 12, 870 for k = 0 to 3, capacities
   recomputed, not copied: C(k, 3) = 3, 4, 5, 6, and no
   family above its capacity). For every attaining family
   (1, 1, 4 and 36 of them at k = 0, 1, 2, 3), the
   m + 1 items (z and one item per pair,
   m = C(k, 3) - 1) are distributed into the family's
   free slots and each clause is expanded by the
   Cartesian distribution over its assigned pairs (the
   shape the Argon review required: a pair assigned to a
   clause contributes both of its bits, branched, never
   a single literal). The expanded formula is verified
   by full enumeration to project to exactly R_m.
3. The deduplication mechanism itself, on a hand built
   clause set where two clauses share one residual with
   different visible parts, and the subcapacity case of
   the sufficiency construction, attaining families
   expanded one item short of their slots.
4. The counting bound behind the asymptotic upper half:
   C(k, 3) never exceeds the number of distinct clauses
   of width below 3 weighted by their deficits,
   sum over d of (3 - d) 2^d binom(k, d), checked at
   k = 0 to 3 against the recomputed capacities.
"""
import itertools
import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from test_v4_projection_width import (  # noqa: E402
    _R_set,
    _block_construction,
    _projection,
    _selector_construction,
)


def _popcnt(x):
    return bin(x).count("1")


def _satisfies_aux(clauses, bits):
    for pos, neg in clauses:
        if (bits & pos) == 0 and (bits & neg) == neg:
            return False
    return True


def _unsat(clauses, k):
    return not any(_satisfies_aux(clauses, b)
                   for b in range(1 << k))


def _restrict(clauses, m, pattern):
    nvis = 2 * m + 1
    vmask = (1 << nvis) - 1
    witnesses = {}
    for pos, neg in clauses:
        pos_v, neg_v = pos & vmask, neg & vmask
        if (pattern & pos_v) != 0 or (pattern & neg_v) != neg_v:
            continue  # satisfied by the pattern itself
        residual = (pos & ~vmask, neg & ~vmask)
        # Shift auxiliary masks down to bit 0 for the
        # core arithmetic; the witness keeps the original.
        residual = (residual[0] >> nvis, residual[1] >> nvis)
        if residual not in witnesses:
            witnesses[residual] = (pos, neg)
    return witnesses


def _mu_core(witnesses, naux):
    """Greedy deletion to a minimally unsatisfiable set
    of distinct residual clauses, each with its single
    witness. Returns a list of (residual, witness)."""
    items = sorted(witnesses.items())
    core = list(items)
    i = 0
    while i < len(core):
        trial = core[:i] + core[i + 1:]
        if _unsat([r for r, _ in trial], naux):
            core = trial
        else:
            i += 1
    return core


def _minimal_patterns(m):
    for choice in itertools.product((0, 1), repeat=m):
        pattern = 0
        chosen = []
        for i, c in enumerate(choice):
            var = i if c == 0 else m + i
            pattern |= 1 << var
            chosen.append(var)
        yield pattern, chosen


class TestNecessityExtraction(unittest.TestCase):
    def _check_encoding(self, clauses, m, naux):
        nvis = 2 * m + 1
        vmask = (1 << nvis) - 1
        zbit = 1 << (2 * m)
        for pattern, chosen in _minimal_patterns(m):
            witnesses = _restrict(clauses, m, pattern)
            residual_clauses = [r for r in witnesses]
            self.assertTrue(
                _unsat(residual_clauses, naux),
                f"m={m} pattern={pattern}: restricted "
                "encoding is satisfiable")
            core = _mu_core(witnesses, naux)
            # The core is minimally unsatisfiable.
            self.assertTrue(_unsat([r for r, _ in core], naux))
            for t in range(len(core)):
                rest = [r for j, (r, _) in enumerate(core)
                        if j != t]
                self.assertFalse(
                    _unsat(rest, naux),
                    f"m={m}: core clause {t} is redundant")
            # Capacity sum and the disjunction V.
            cap_sum = 0
            vis_union = set()
            vis_total = 0
            for (pos_a, neg_a), (pos, neg) in core:
                width = _popcnt(pos_a) + _popcnt(neg_a)
                cap_sum += 3 - width
                vis = [(v, 1) for v in range(nvis)
                       if (pos >> v) & 1]
                vis += [(v, -1) for v in range(nvis)
                        if (neg >> v) & 1]
                vis_total += len(vis)
                self.assertLessEqual(
                    len(vis), 3 - width,
                    f"m={m}: a witness carries more visible "
                    "literals than its deficit")
                for lit in vis:
                    var, sign = lit
                    # Every visible literal of a witness is
                    # falsified by the pattern.
                    bit = (pattern >> var) & 1
                    self.assertEqual(
                        bit, 1 if sign == -1 else 0,
                        f"m={m}: witness literal not "
                        "falsified by the pattern")
                    vis_union.add(lit)
            self.assertGreaterEqual(cap_sum, m + 1)
            self.assertGreaterEqual(len(vis_union), m + 1)
            self.assertLessEqual(len(vis_union), vis_total)
            self.assertLessEqual(vis_total, cap_sum)
            self.assertIn((2 * m, 1), vis_union)
            for var in chosen:
                self.assertIn((var, -1), vis_union)

    def test_block_construction(self):
        for m in range(1, 5):
            clauses, naux = _block_construction(m)
            self._check_encoding(clauses, m, naux)

    def test_selector_construction(self):
        for m in range(1, 6):
            clauses, naux, _n = _selector_construction(m)
            self._check_encoding(clauses, m, naux)


def _mu_enumeration(k):
    """Minimally unsatisfiable families over k variables
    at width at most 3, by falsified subcube cover, the
    same enumeration as test_v4_projection_width.py,
    recomputed here so this module stands on its own
    values. A spec is a tuple over the k variables:
    0 absent, 1 the literal x_i, 2 the literal not x_i,
    read through the points that falsify it."""
    points = 1 << k
    full = (1 << points) - 1
    specs = []
    for spec in itertools.product((0, 1, 2), repeat=k):
        mask = full
        width = 0
        for i, s in enumerate(spec):
            if s == 0:
                continue
            width += 1
            lit = 0
            for p in range(points):
                bit = (p >> i) & 1
                if (s == 1 and bit == 0) or (s == 2 and bit == 1):
                    lit |= 1 << p
            mask &= lit
        specs.append((spec, mask, width))
    found = []
    suffix_or = [0] * (len(specs) + 1)
    for j in range(len(specs) - 1, -1, -1):
        suffix_or[j] = suffix_or[j + 1] | specs[j][1]

    def dfs(start, chosen, or_mask):
        if or_mask == full:
            for t in range(len(chosen)):
                others = 0
                for u in range(len(chosen)):
                    if u != t:
                        others |= specs[chosen[u]][1]
                if specs[chosen[t]][1] & ~others == 0:
                    return
            found.append(list(chosen))
            return
        if len(chosen) == points:
            return
        for idx in range(start, len(specs)):
            if or_mask | suffix_or[idx] != full:
                break
            dfs(idx + 1, chosen + [idx], or_mask | specs[idx][1])

    dfs(0, [], 0)
    return specs, found


def _spec_clause(spec, base):
    pos = neg = 0
    for i, s in enumerate(spec):
        if s == 1:
            pos |= 1 << (base + i)
        elif s == 2:
            neg |= 1 << (base + i)
    return pos, neg


def _expand_family(specs, family, m):
    """Distribute the m + 1 items into the family's free
    slots and expand each clause by the Cartesian
    distribution over its assigned pairs. Returns the
    expanded clause list over the standard layout."""
    nvis = 2 * m + 1
    items = [("z", None)] + [("pair", i) for i in range(m)]
    slots = []
    for idx in family:
        _spec, _mask, width = specs[idx]
        slots.append(3 - width)
    assert sum(slots) >= len(items), (
        f"family has too few slots: {sum(slots)} slots for "
        f"{len(items)} items")
    assigned = [[] for _ in family]
    t = 0
    for j, count in enumerate(slots):
        for _ in range(count):
            if t >= len(items):
                break
            assigned[j].append(items[t])
            t += 1
    clauses = []
    for j, idx in enumerate(family):
        spec = specs[idx][0]
        pos0, neg0 = _spec_clause(spec, nvis)
        pairs = [i for kind, i in assigned[j] if kind == "pair"]
        has_z = any(kind == "z" for kind, _ in assigned[j])
        for choice in itertools.product((0, 1), repeat=len(pairs)):
            pos, neg = pos0, neg0
            if has_z:
                pos |= 1 << (2 * m)
            for c, i in zip(choice, pairs):
                neg |= 1 << (i if c == 0 else m + i)
            assert _popcnt(pos) + _popcnt(neg) <= 3
            clauses.append((pos, neg))
    return clauses


class TestDeduplication(unittest.TestCase):
    def test_shared_residual_keeps_one_witness(self):
        # Two clauses that leave the same residual under a
        # pattern, with different visible parts: the
        # restriction keeps exactly one witness for that
        # residual, and the extracted core counts the
        # residual once. m = 1: a_0 at bit 0, b_0 at bit 1,
        # z at bit 2, the auxiliary s at bit 3. The pattern
        # sets both pair bits, so both visible parts are
        # falsified and both clauses leave the residual s.
        s = 1 << 3
        c1 = (s, 1 << 0)        # not a_0 or s
        c2 = (s, 1 << 1)        # not b_0 or s
        c3 = (0, s)             # not s
        pattern = (1 << 0) | (1 << 1)
        witnesses = _restrict([c1, c2, c3], 1, pattern)
        self.assertEqual(len(witnesses), 2)
        self.assertIn(c1, witnesses.values())
        self.assertNotIn(c2, witnesses.values())
        core = _mu_core(witnesses, 1)
        self.assertEqual(len(core), 2)
        cap_sum = sum(3 - (_popcnt(r[0]) + _popcnt(r[1]))
                      for r, _w in core)
        self.assertEqual(cap_sum, 4)


class TestSufficiencyExpansion(unittest.TestCase):
    WANT = {0: (1, 3), 1: (2, 4), 2: (12, 5), 3: (870, 6)}

    def test_counts_capacities_and_expansion(self):
        for k, (count, cap) in self.WANT.items():
            specs, found = _mu_enumeration(k)
            self.assertEqual(len(found), count, f"k={k}")
            sums = [sum(3 - specs[c][2] for c in fam)
                    for fam in found]
            self.assertEqual(max(sums), cap, f"k={k}")
            self.assertTrue(all(s <= cap for s in sums))
            attaining = [fam for fam, s in zip(found, sums)
                         if s == cap]
            self.assertTrue(attaining, f"k={k}: no attaining "
                                       "family")
            m = cap - 1
            nvis = 2 * m + 1
            want = _R_set(m)
            todo = attaining
            for fam in todo:
                clauses = _expand_family(specs, fam, m)
                got = _projection(clauses, nvis, nvis + k)
                self.assertEqual(
                    got, want,
                    f"k={k} family={fam}: expansion does "
                    "not project to R_m")

    def test_subcapacity_expansion(self):
        # The hand proof uses spare slots when m + 1 is
        # below the capacity; pin that case too: every
        # attaining family at k = 0 to 2, expanded at
        # m = C(k, 3) - 2, one item short of its slots.
        for k in range(3):
            specs, found = _mu_enumeration(k)
            cap = max(sum(3 - specs[c][2] for c in fam)
                      for fam in found)
            attaining = [fam for fam in found
                         if sum(3 - specs[c][2] for c in fam)
                         == cap]
            m = cap - 2
            nvis = 2 * m + 1
            want = _R_set(m)
            for fam in attaining:
                clauses = _expand_family(specs, fam, m)
                got = _projection(clauses, nvis, nvis + k)
                self.assertEqual(
                    got, want,
                    f"k={k} family={fam}: subcapacity "
                    "expansion does not project to R_m")

    def test_counting_bound(self):
        for k, (_count, cap) in self.WANT.items():
            bound = sum((3 - d) * (2 ** d) * math.comb(k, d)
                        for d in range(0, 3))
            self.assertLessEqual(cap, bound, f"k={k}")


if __name__ == "__main__":
    unittest.main()
