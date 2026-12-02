"""Tests for the A times B transpose kernel calibration
(runner/tools/abt_kernel.py).

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

Known answers were worked out by hand before the kernel ran;
the supposition and the conclusions stand in
docs/infrastructure-documents/reports/abt-kernel-calibration.md.
"""

import unittest

from runner.tools import abt_kernel as K

UNIT = [[(0, True)], [(1, True)]]
CROSSING = [[(0, True), (2, True)], [(1, False)]]


class TestKnownAnswers(unittest.TestCase):
    def test_unit_pair_matrix(self):
        a, b = K.build_matrices(UNIT, 2, 1)
        self.assertEqual(K.kernel_product(a, b), [[2, 1], [1, 0]])

    def test_unit_pair_matrices(self):
        a, b = K.build_matrices(UNIT, 2, 1)
        self.assertEqual(a, [[1, 1], [0, 1]])
        self.assertEqual(b, [[1, 1], [1, 0]])

    def test_satisfying_pair_is_unique_zero(self):
        a, b = K.build_matrices(UNIT, 2, 1)
        counts = K.kernel_product(a, b)
        zeros = [
            (p, s)
            for p, row in enumerate(counts)
            for s, value in enumerate(row)
            if value == 0
        ]
        self.assertEqual(zeros, [(1, 1)])

    def test_crossing_matrix(self):
        a, b = K.build_matrices(CROSSING, 3, 1)
        self.assertEqual(
            K.kernel_product(a, b), [[1, 2, 0, 1], [0, 1, 0, 1]]
        )

    def test_empty_prefix(self):
        a, b = K.build_matrices(UNIT, 2, 0)
        self.assertEqual(a, [[1, 1]])
        self.assertEqual(K.kernel_product(a, b), [[2, 1, 1, 0]])

    def test_empty_suffix(self):
        a, b = K.build_matrices(UNIT, 2, 2)
        self.assertEqual(b, [[1, 1]])
        self.assertEqual(
            K.kernel_product(a, b), [[2], [1], [1], [0]]
        )

    def test_empty_formula_counts_zero(self):
        a, b = K.build_matrices([], 2, 1)
        self.assertEqual(K.kernel_product(a, b), [[0, 0], [0, 0]])

    def test_clause_with_no_literals_is_always_violated(self):
        a, b = K.build_matrices([[]], 1, 1)
        self.assertEqual(K.kernel_product(a, b), [[1], [1]])


class TestBitsetBaseline(unittest.TestCase):
    def check(self, clauses, n_vars, cut):
        a, b = K.build_matrices(clauses, n_vars, cut)
        kernel = K.kernel_product(a, b)
        a_bits, b_bits = K.clause_bitsets(clauses, n_vars, cut)
        self.assertEqual(K.bitset_counts(a_bits, b_bits), kernel)
        self.assertEqual(K.direct_counts(clauses, n_vars, cut), kernel)
        return kernel

    def test_unit(self):
        self.check(UNIT, 2, 1)

    def test_crossing(self):
        self.check(CROSSING, 3, 1)

    def test_bitsets_match_matrix_rows(self):
        a, _b = K.build_matrices(CROSSING, 3, 1)
        a_bits, _bb = K.clause_bitsets(CROSSING, 3, 1)
        for row, bits in zip(a, a_bits):
            self.assertEqual(
                bits,
                sum(value << c for c, value in enumerate(row)),
            )

    def test_pivot_recompute_selected_pairs(self):
        for p, s, expected in [(0, 1, 2), (1, 0, 0), (0, 2, 0), (1, 3, 1)]:
            self.assertEqual(
                K.direct_pair_count(CROSSING, 3, 1, p, s), expected
            )

    def test_zero_means_satisfies_everywhere(self):
        for kind in ("dense", "sparse"):
            clauses, n_vars, cut = K.synthetic_case(kind)
            counts = self.check(clauses, n_vars, cut)
            for p, row in enumerate(counts):
                for s, value in enumerate(row):
                    direct = K.direct_pair_count(clauses, n_vars, cut, p, s)
                    self.assertEqual(value == 0, direct == 0)


class TestDenseSparse(unittest.TestCase):
    def test_dense_shape_and_agreement(self):
        clauses, n_vars, cut = K.synthetic_case("dense")
        self.assertEqual((n_vars, cut, len(clauses)), (6, 3, 24))
        both_sides = sum(
            1
            for clause in clauses
            if any(var < cut for var, _ in clause)
            and any(var >= cut for var, _ in clause)
        )
        self.assertGreater(both_sides, len(clauses) // 2)
        report = K.run_calibration(
            [{"name": "dense", "clauses": clauses, "n_vars": n_vars, "cut": cut}]
        )
        self.assertTrue(report["all_checks_passed"])

    def test_sparse_shape_and_agreement(self):
        clauses, n_vars, cut = K.synthetic_case("sparse")
        self.assertEqual((n_vars, cut, len(clauses)), (8, 4, 24))
        one_side = sum(
            1
            for clause in clauses
            if not (
                any(var < cut for var, _ in clause)
                and any(var >= cut for var, _ in clause)
            )
        )
        self.assertGreater(one_side, len(clauses) // 2)
        report = K.run_calibration(
            [{"name": "sparse", "clauses": clauses, "n_vars": n_vars, "cut": cut}]
        )
        self.assertTrue(report["all_checks_passed"])

    def test_synthetic_cases_are_deterministic(self):
        self.assertEqual(K.synthetic_case("dense"), K.synthetic_case("dense"))
        self.assertEqual(K.synthetic_case("sparse"), K.synthetic_case("sparse"))


class TestAccumulator(unittest.TestCase):
    def test_bits(self):
        self.assertEqual(K.accumulator_bits(0), 1)
        self.assertEqual(K.accumulator_bits(1), 1)
        self.assertEqual(K.accumulator_bits(255), 8)
        self.assertEqual(K.accumulator_bits(256), 9)
        self.assertEqual(K.accumulator_bits(100000), 17)

    def test_widths(self):
        self.assertEqual(K.accumulator_width(255), 8)
        self.assertEqual(K.accumulator_width(256), 16)
        self.assertEqual(K.accumulator_width(65536), 32)
        self.assertEqual(K.accumulator_width(100000), 32)

    def test_width_beyond_64_raises(self):
        with self.assertRaises(ValueError):
            K.accumulator_width(1 << 64)

    def test_large_clause_count_exact_count(self):
        clauses = [[(0, True)]] * 100000
        a, b = K.build_matrices(clauses, 1, 1)
        self.assertEqual(K.kernel_product(a, b), [[100000], [0]])
        a_bits, b_bits = K.clause_bitsets(clauses, 1, 1)
        self.assertEqual(K.bitset_counts(a_bits, b_bits), [[100000], [0]])


class TestHarnessAccounting(unittest.TestCase):
    def test_report_fields_and_costs(self):
        report = K.run_calibration(K.default_cases())
        self.assertTrue(report["all_checks_passed"])
        self.assertEqual(report["backend"], "cpu-reference")
        by_name = {entry["name"]: entry for entry in report["cases"]}
        unit = by_name["unit-pair"]
        self.assertEqual(unit["pairs"], 4)
        self.assertEqual(unit["satisfying_pairs"], 1)
        self.assertEqual(unit["max_violated"], 2)
        self.assertEqual(unit["encode_bytes"], (2 + 2) * 2)
        self.assertEqual(unit["transfer_in_bytes"], unit["encode_bytes"])
        self.assertEqual(unit["transfer_out_bytes"], 4 * 1)
        self.assertGreater(unit["transfer_seconds_model"], 0)
        self.assertGreaterEqual(
            unit["total_charged_seconds"],
            unit["encode_seconds"] + unit["kernel_seconds"],
        )
        for entry in report["cases"]:
            self.assertTrue(entry["exact_dependence_check"])
            for field in (
                "encode_seconds",
                "kernel_seconds",
                "baseline_bitset_seconds",
                "accumulator_width_bits",
            ):
                self.assertIn(field, entry)

    def test_gpu_placeholder_spends_nothing_and_raises(self):
        backend = K.GpuBackendPlaceholder()
        self.assertFalse(backend.available)
        with self.assertRaises(NotImplementedError):
            backend.product([[1]], [[1]])

    def test_validation(self):
        with self.assertRaises(ValueError):
            K.build_matrices(UNIT, 2, 3)
        with self.assertRaises(ValueError):
            K.build_matrices([[(5, True)]], 2, 1)
        with self.assertRaises(ValueError):
            K.build_matrices([[(0, True), (0, False)]], 2, 1)


if __name__ == "__main__":
    unittest.main()
