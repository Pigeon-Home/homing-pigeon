#!/usr/bin/env python3
"""The exact 2-CNF drop checker of the joining solver.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

docs/infrastructure-documents/proofs/
joining-solver-drop-checker-supposition-2026-12-02.md states
the supposition this file pins, written before the checker
was measured:

1. The checker agrees with brute force enumeration of all
   suffix assignments on a seeded random batch, and every
   unsafe verdict carries a witness confirmed by an
   evaluation written here, independently of the checker.
2. The two part control of the source entry, three
   vertices per part with exactly one compatible pair, is
   unsafe with that pair true, and safe with the edge
   removed.
3. The width three Horn guard is refused as out of scope.
4. A capped clique search returns unknown, and the same
   instance with a generous cap returns a definite verdict.
5. The degenerate shapes follow the rule: dead dropped
   residual, covering kept row, dead kept row, empty kept
   list.
6. Every input field refuses malformed values on its own.
"""
import itertools
import os
import random
import sys
import unittest

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from runner.tools import joining_solver as JS  # noqa: E402

PAGE = os.path.join(
    ROOT, "docs", "infrastructure-documents", "proofs",
    "joining-solver-drop-checker-supposition-2026-12-02.md")


def _lit_true(lit, assignment):
    return (assignment[abs(lit)] == 1) == (lit > 0)


def _brute_force_has_missed_suffix(base, dropped, rows):
    """Enumerate every suffix assignment and ask, directly
    from the definitions, whether a missed suffix exists."""
    variables = set()
    for clause in base:
        variables.update(abs(lit) for lit in clause)
    variables.update(abs(lit) for lit in dropped)
    for row in rows:
        variables.update(abs(lit) for lit in row)
    variables = sorted(variables)
    for bits in itertools.product((0, 1), repeat=len(variables)):
        assignment = dict(zip(variables, bits))
        if any(
            len(clause) == 0
            or not any(_lit_true(lit, assignment) for lit in clause)
            for clause in base
        ):
            continue
        if not all(_lit_true(lit, assignment) for lit in dropped):
            continue
        if any(
            all(_lit_true(lit, assignment) for lit in row)
            for row in rows
        ):
            continue
        return assignment
    return None


def _independent_witness_check(base, dropped, rows, witness):
    return _brute_force_assignment_is_missed(
        base, dropped, rows, witness)


def _brute_force_assignment_is_missed(base, dropped, rows, witness):
    if witness is None:
        return False
    if any(
        len(clause) == 0
        or not any(_lit_true(lit, witness) for lit in clause)
        for clause in base
    ):
        return False
    if not all(_lit_true(lit, witness) for lit in dropped):
        return False
    return all(
        not all(_lit_true(lit, witness) for lit in row)
        for row in rows)


def _one_edge_instance(with_edge):
    """Two wide rows whose avoidance clauses have three
    literals each. The base forbids every cross pair of
    avoidance literals except the pair 1 and 4, and with
    with_edge false it forbids that pair too."""
    base = []
    for a in (1, 2, 3):
        for b in (4, 5, 6):
            if with_edge and a == 1 and b == 4:
                continue
            base.append((-a, -b))
    rows = ((-1, -2, -3), (-4, -5, -6))
    return tuple(base), (), rows


class OneEdgeControlTest(unittest.TestCase):

    def test_exactly_one_edge_is_unsafe_with_that_pair(self):
        base, dropped, rows = _one_edge_instance(True)
        result = JS.check_drop_2cnf(base, dropped, rows)
        self.assertEqual(result.verdict, "UNSAFE")
        self.assertEqual(result.wide_rows, 2)
        self.assertEqual(result.witness[1], 1)
        self.assertEqual(result.witness[4], 1)
        self.assertTrue(_independent_witness_check(
            base, dropped, rows, result.witness))
        self.assertTrue(JS.verify_drop_witness(
            base, dropped, rows, result.witness))

    def test_removing_the_edge_is_safe(self):
        base, dropped, rows = _one_edge_instance(False)
        result = JS.check_drop_2cnf(base, dropped, rows)
        self.assertEqual(result.verdict, "SAFE")
        self.assertIsNone(result.witness)
        self.assertIsNone(_brute_force_has_missed_suffix(
            base, dropped, rows))

    def test_capped_search_is_unknown(self):
        base, dropped, rows = _one_edge_instance(True)
        result = JS.check_drop_2cnf(
            base, dropped, rows, max_search_nodes=1)
        self.assertEqual(result.verdict, "UNKNOWN")
        self.assertIsNone(result.witness)

    def test_generous_cap_settles_the_capped_instance(self):
        base, dropped, rows = _one_edge_instance(True)
        result = JS.check_drop_2cnf(
            base, dropped, rows, max_search_nodes=100000)
        self.assertEqual(result.verdict, "UNSAFE")


class HornGuardBoundaryTest(unittest.TestCase):

    def test_width_three_horn_guard_is_refused(self):
        base = ((-1, -2, 3), (-3, -4))
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf(base, (), ())

    def test_the_guard_pairs_are_feasible_and_triple_is_not(self):
        # The fact that makes the guard a boundary: under the
        # plain reading, each pair among x, y, w can hold
        # while the triple cannot. A pairwise method applied
        # outside its scope would read this wrong.
        clauses = ((-1, -2, 3), (-3, -4))

        def reading(assignment):
            return all(
                any(_lit_true(lit, assignment) for lit in clause)
                for clause in clauses)

        pair_readings = (
            {1: 1, 2: 1, 3: 1, 4: 0},
            {1: 1, 2: 0, 3: 0, 4: 1},
            {1: 0, 2: 1, 3: 0, 4: 1},
        )
        for assignment in pair_readings:
            self.assertTrue(reading(assignment), assignment)
        for z in (0, 1):
            self.assertFalse(
                reading({1: 1, 2: 1, 3: z, 4: 1}))


class DegenerateShapesTest(unittest.TestCase):

    def test_dead_dropped_residual_is_safe(self):
        result = JS.check_drop_2cnf((), (1, -1), ((2,),))
        self.assertEqual(result.verdict, "SAFE")

    def test_dropped_residual_dead_by_base_is_safe(self):
        result = JS.check_drop_2cnf(((-1,),), (1,), ((2,),))
        self.assertEqual(result.verdict, "SAFE")

    def test_kept_row_with_no_units_covers_everything(self):
        result = JS.check_drop_2cnf((), (1,), ((), (2,)))
        self.assertEqual(result.verdict, "SAFE")

    def test_empty_kept_list_is_unsafe_with_a_witness(self):
        result = JS.check_drop_2cnf((), (1,), ())
        self.assertEqual(result.verdict, "UNSAFE")
        self.assertEqual(result.witness[1], 1)

    def test_empty_everything_is_unsafe(self):
        result = JS.check_drop_2cnf((), (), ())
        self.assertEqual(result.verdict, "UNSAFE")
        self.assertEqual(result.witness, {})

    def test_dead_kept_row_changes_nothing(self):
        live_only = JS.check_drop_2cnf((), (1,), ((2,),))
        with_dead = JS.check_drop_2cnf((), (1,), ((2,), (3, -3)))
        self.assertEqual(live_only.verdict, with_dead.verdict)

    def test_kept_row_equal_to_dropped_is_safe(self):
        result = JS.check_drop_2cnf((), (1, 2), ((1, 2),))
        self.assertEqual(result.verdict, "SAFE")

    def test_kept_row_implied_by_dropped_is_safe(self):
        result = JS.check_drop_2cnf(((-1, 2),), (1,), ((2,),))
        self.assertEqual(result.verdict, "SAFE")

    def test_dropped_unit_escapes_a_row_automatically(self):
        # The dropped residual sets variable 2 false, which
        # falsifies the only unit of the kept row.
        result = JS.check_drop_2cnf((), (-2,), ((2,),))
        self.assertEqual(result.verdict, "UNSAFE")
        self.assertTrue(_independent_witness_check(
            (), (-2,), ((2,),), result.witness))

    def test_empty_base_clause_makes_the_drop_safe(self):
        result = JS.check_drop_2cnf(((),), (1,), ())
        self.assertEqual(result.verdict, "SAFE")

    def test_tautological_base_clause_is_inert(self):
        plain = JS.check_drop_2cnf((), (1,), ((2,),))
        padded = JS.check_drop_2cnf(((1, -1),), (1,), ((2,),))
        self.assertEqual(plain.verdict, padded.verdict)

    def test_duplicate_units_and_clauses_are_inert(self):
        plain = JS.check_drop_2cnf((), (1,), ((2, 3),))
        padded = JS.check_drop_2cnf((), (1, 1), ((2, 3, 3),))
        self.assertEqual(plain.verdict, padded.verdict)
        self.assertEqual(padded.verdict, "UNSAFE")

    def test_unit_base_clause_restricts_the_witness(self):
        result = JS.check_drop_2cnf(((-2,),), (1,), ((2,),))
        self.assertEqual(result.verdict, "UNSAFE")
        self.assertEqual(result.witness[2], 0)

    def test_two_wide_rows_and_one_narrow_row(self):
        base, dropped, rows = _one_edge_instance(True)
        rows = rows + ((7,),)
        result = JS.check_drop_2cnf(base, dropped, rows)
        self.assertEqual(result.verdict, "UNSAFE")
        self.assertEqual(result.witness[7], 0)
        self.assertTrue(_independent_witness_check(
            base, dropped, rows, result.witness))

    def test_three_wide_rows_with_a_clique(self):
        rows = ((-1, -2, -3), (-4, -5, -6), (-7, -8, -9))
        result = JS.check_drop_2cnf((), (), rows)
        self.assertEqual(result.verdict, "UNSAFE")
        self.assertEqual(result.wide_rows, 3)
        self.assertTrue(_independent_witness_check(
            (), (), rows, result.witness))

    def test_three_wide_rows_without_a_clique(self):
        # Every pair of first choices across rows 1 and 2 is
        # forbidden, so no clique exists.
        base = tuple(
            (-a, -b) for a in (1, 2, 3) for b in (4, 5, 6))
        rows = ((-1, -2, -3), (-4, -5, -6), (-7, -8, -9))
        result = JS.check_drop_2cnf(base, (), rows)
        self.assertEqual(result.verdict, "SAFE")


class VerifyWitnessTest(unittest.TestCase):

    def test_verify_rejects_a_witness_that_covers_a_row(self):
        self.assertFalse(JS.verify_drop_witness(
            (), (1,), ((1,),), {1: 1}))

    def test_verify_rejects_a_witness_missing_a_variable(self):
        self.assertFalse(JS.verify_drop_witness(
            (), (1,), ((2,),), {1: 1}))

    def test_verify_rejects_a_non_dict_witness(self):
        self.assertFalse(JS.verify_drop_witness(
            (), (1,), ((2,),), (1, 0)))

    def test_verify_rejects_a_boolean_value(self):
        self.assertFalse(JS.verify_drop_witness(
            (), (1,), ((2,),), {1: True, 2: 0}))

    def test_verify_accepts_a_genuine_witness(self):
        self.assertTrue(JS.verify_drop_witness(
            (), (1,), ((2,),), {1: 1, 2: 0}))


class RandomAgreementTest(unittest.TestCase):
    """The checker against brute force on a seeded batch of
    small instances, every field randomised."""

    def test_seeded_batch_agrees_with_brute_force(self):
        rng = random.Random(20261129)
        verdicts = {"SAFE": 0, "UNSAFE": 0}
        for _ in range(300):
            nvars = rng.randint(1, 6)
            variables = list(range(1, nvars + 1))

            def random_lit():
                var = rng.choice(variables)
                return var if rng.random() < 0.5 else -var

            base = []
            for _ in range(rng.randint(0, 6)):
                width = rng.randint(1, 2)
                base.append(tuple(
                    random_lit() for _ in range(width)))
            dropped = tuple(
                random_lit() for _ in range(rng.randint(0, 3)))
            rows = tuple(
                tuple(
                    random_lit()
                    for _ in range(rng.randint(0, 3)))
                for _ in range(rng.randint(0, 3)))
            result = JS.check_drop_2cnf(
                tuple(base), dropped, rows)
            self.assertIn(result.verdict, ("SAFE", "UNSAFE"))
            verdicts[result.verdict] += 1
            missed = _brute_force_has_missed_suffix(
                tuple(base), dropped, rows)
            if result.verdict == "UNSAFE":
                self.assertIsNotNone(missed, (base, dropped, rows))
                self.assertTrue(
                    _brute_force_assignment_is_missed(
                        tuple(base), dropped, rows, result.witness),
                    (base, dropped, rows, result.witness))
            else:
                self.assertIsNone(missed, (base, dropped, rows))
        # The batch is a real mix, not a degenerate one.
        self.assertGreater(verdicts["SAFE"], 0)
        self.assertGreater(verdicts["UNSAFE"], 0)

    def test_seeded_batch_with_wide_rows_agrees(self):
        rng = random.Random(20261130)
        verdicts = {"SAFE": 0, "UNSAFE": 0}
        for _ in range(200):
            variables = list(range(1, 10))

            def random_lit(pool):
                var = rng.choice(pool)
                return var if rng.random() < 0.5 else -var

            base = []
            for _ in range(rng.randint(0, 8)):
                base.append(tuple(
                    random_lit(variables)
                    for _ in range(rng.randint(1, 2))))
            dropped = tuple(
                random_lit(variables)
                for _ in range(rng.randint(0, 2)))
            rows = tuple(
                tuple(
                    random_lit(variables)
                    for _ in range(rng.randint(3, 4)))
                for _ in range(rng.randint(1, 3)))
            result = JS.check_drop_2cnf(
                tuple(base), dropped, rows)
            self.assertIn(result.verdict, ("SAFE", "UNSAFE"))
            verdicts[result.verdict] += 1
            missed = _brute_force_has_missed_suffix(
                tuple(base), dropped, rows)
            self.assertEqual(
                result.verdict == "UNSAFE", missed is not None,
                (base, dropped, rows))
            if result.verdict == "UNSAFE":
                self.assertTrue(
                    _brute_force_assignment_is_missed(
                        tuple(base), dropped, rows, result.witness))
        self.assertGreater(verdicts["SAFE"], 0)
        self.assertGreater(verdicts["UNSAFE"], 0)


class ValidationBaseFieldTest(unittest.TestCase):

    def test_clause_wider_than_two(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf(((1, 2, 3),), (), ())

    def test_zero_literal_in_a_clause(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf(((0, 1),), (), ())

    def test_string_literal_in_a_clause(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((("x",),), (), ())

    def test_symbol_literals_in_a_clause(self):
        for bad in ("-", ";", "--", "/*"):
            with self.assertRaises(ValueError):
                JS.check_drop_2cnf(((bad,),), (), ())

    def test_boolean_literal_in_a_clause(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf(((True,),), (), ())

    def test_float_literal_in_a_clause(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf(((1.5,),), (), ())

    def test_none_clause(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((None,), (), ())

    def test_string_as_the_clause_list(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf("(1,)", (), ())

    def test_none_as_the_clause_list(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf(None, (), ())


class ValidationDroppedFieldTest(unittest.TestCase):

    def test_zero_dropped_unit(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), (0,), ())

    def test_string_dropped_unit(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), ("1",), ())

    def test_boolean_dropped_unit(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), (False,), ())

    def test_none_as_dropped_units(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), None, ())

    def test_string_as_dropped_units(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), "12", ())


class ValidationKeptFieldTest(unittest.TestCase):

    def test_zero_literal_in_a_kept_row(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), (), ((0,),))

    def test_string_literal_in_a_kept_row(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), (), (("a", "b", "c"),))

    def test_boolean_literal_in_a_kept_row(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), (), ((True,),))

    def test_none_as_a_kept_row(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), (), (None,))

    def test_none_as_the_kept_rows(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), (), None)

    def test_string_as_the_kept_rows(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), (), "rows")


class ValidationCapFieldTest(unittest.TestCase):

    def test_zero_cap(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), (), (), max_search_nodes=0)

    def test_negative_cap(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), (), (), max_search_nodes=-5)

    def test_boolean_cap(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), (), (), max_search_nodes=True)

    def test_float_cap(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), (), (), max_search_nodes=2.5)

    def test_string_cap(self):
        with self.assertRaises(ValueError):
            JS.check_drop_2cnf((), (), (), max_search_nodes="10")


class DropCheckerPageTest(unittest.TestCase):

    def test_page_names_the_checker_and_its_supposition(self):
        with open(PAGE, encoding="utf-8") as handle:
            text = handle.read()
        for phrase in (
            "## Supposition, written before the tests ran",
            "check_drop_2cnf",
            "## Conclusions against the supposition",
        ):
            self.assertIn(phrase, text)


if __name__ == "__main__":
    unittest.main()
