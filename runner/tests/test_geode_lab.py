"""Tests for the GEODE successor laboratory (runner/tools/geode_lab).

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The tests are wired to the claims of the companion high level
test plan (docs/infrastructure-documents/project/
clayton-geode-high-level-test-plan-2027-01-01.md): the cube is
held to the group's own axioms, the frozen suites to their
determinism, the verification harness to the group, the search to
its accounting, and the claim registry to its honesty rule (a
claim that cannot run yet must carry its reason). They run on a
depth-3 table and a pocket student, so the suite stays fast; the
readings at scale live in the laboratory's own records.
"""

import unittest

from runner.tools.geode_lab import cube, distill, features, measure, search, suites
from runner.tools.geode_lab.ground_truth import DistanceTable
from runner.tools.geode_lab.judges import (ExactJudge, GeodeTeacherJudge,
                                           JudgeUnavailable, StudentJudge,
                                           summarise)
from runner.tools.geode_lab.student import Student


class CubeAxioms(unittest.TestCase):
    def setUp(self):
        rng = suites.SplitMix64(7)
        self.state = cube.apply_sequence(cube.SOLVED, rng.move_sequence(15))

    def test_quarter_turns_have_order_four(self):
        for face in range(6):
            s = self.state
            for _ in range(4):
                s = cube.apply_move(s, face * 3)
            self.assertEqual(s, self.state)

    def test_half_turns_have_order_two(self):
        for face in range(6):
            s = cube.apply_move(cube.apply_move(self.state, face * 3 + 1),
                                face * 3 + 1)
            self.assertEqual(s, self.state)

    def test_inverse_moves_undo(self):
        for move in range(18):
            s = cube.apply_move(cube.apply_move(self.state, move),
                                cube.inverse_move(move))
            self.assertEqual(s, self.state)

    def test_sexy_move_six_times_is_identity(self):
        seq = [cube.MOVE_INDEX[n] for n in ("R", "U", "R'", "U'")]
        s = cube.SOLVED
        for _ in range(6):
            s = cube.apply_sequence(s, seq)
        self.assertEqual(s, cube.SOLVED)

    def test_superflip_is_central(self):
        # The superflip commutes with every generator, which is
        # what makes its conjugacy class a clean antipode ruler:
        # conjugation moves it, and centrality is not required for
        # the distance argument, but the commutation itself is a
        # sharp check on the derived geometry.
        for move in range(18):
            a = cube.apply_gather(cube.apply_move(cube.SOLVED, move),
                                  cube.SUPERFLIP_GATHER)
            b = cube.apply_move(cube.SUPERFLIP, move)
            self.assertEqual(a, b)

    def test_superflip_gather_matches_state(self):
        self.assertEqual(cube.apply_gather(cube.SOLVED, cube.SUPERFLIP_GATHER),
                         cube.SUPERFLIP)
        self.assertNotEqual(cube.SUPERFLIP, cube.SOLVED)

    def test_rotations_are_24_distinct_permutations(self):
        self.assertEqual(len(cube.ROTATION_GATHERS), 24)
        self.assertEqual(len(set(cube.ROTATION_GATHERS)), 24)
        for gather in cube.ROTATION_GATHERS:
            self.assertEqual(sorted(gather), list(range(54)))
            rotated = cube.apply_gather(self.state, gather)
            for colour in range(6):
                self.assertEqual(rotated.count(colour), 9)


class FeaturesTest(unittest.TestCase):
    def test_active_count_is_always_216(self):
        rng = suites.SplitMix64(11)
        for _ in range(5):
            state = cube.apply_sequence(cube.SOLVED, rng.move_sequence(30))
            active = features.active_features(state)
            self.assertEqual(len(active), features.ACTIVE_COUNT)
            self.assertEqual(len(set(active)), features.ACTIVE_COUNT)
            self.assertTrue(all(0 <= i < features.FEATURE_COUNT
                                for i in active))

    def test_pair_index_symmetric(self):
        self.assertEqual(features.pair_index(3, 40), features.pair_index(40, 3))
        self.assertEqual(features.pair_index(52, 53), features.FEATURE_COUNT - 1)


class GroundTruthTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.table = DistanceTable(3)

    def test_table_size_matches_known_shell_counts(self):
        # HTM shell sizes 1, 18, 243, 3240 are known exactly.
        self.assertEqual(len(self.table.by_depth[0]), 1)
        self.assertEqual(len(self.table.by_depth[1]), 18)
        self.assertEqual(len(self.table.by_depth[2]), 243)
        self.assertEqual(len(self.table.by_depth[3]), 3240)

    def test_geodesic_solves_and_has_exact_length(self):
        rng = suites.SplitMix64(13)
        for _ in range(10):
            state = self.table.by_depth[3][rng.below(3240)]
            path = self.table.geodesic(state)
            self.assertEqual(len(path), 3)
            self.assertTrue(cube.is_solved(cube.apply_sequence(state, path)))

    def test_reducing_moves_land_one_step_down(self):
        state = self.table.by_depth[2][0]
        reducing = self.table.reducing_moves(state)
        self.assertTrue(reducing)
        for move in reducing:
            self.assertEqual(self.table.distance(cube.apply_move(state, move)), 1)

    def test_inverse_preserves_distance(self):
        # The generating set is closed under inversion, so a state
        # and its inverse sit at the same distance; the any-target
        # reduction in search.py leans on the same symmetry when
        # it folds a target into a state by the group's inverse.
        rng = suites.SplitMix64(17)
        for _ in range(5):
            seq = rng.move_sequence(3)
            state = cube.apply_sequence(cube.SOLVED, seq)
            self.assertEqual(self.table.distance(state), 3)
            inverse = cube.apply_sequence(
                cube.SOLVED, cube.inverse_sequence(seq))
            self.assertEqual(self.table.distance(inverse), 3)

    def test_untabled_state_has_no_label(self):
        rng = suites.SplitMix64(19)
        state = cube.apply_sequence(cube.SOLVED, rng.move_sequence(25))
        self.assertIsNone(self.table.distance(state))
        self.assertIsNone(self.table.reducing_moves(state))


class SuitesTest(unittest.TestCase):
    def test_scramble_suite_is_deterministic(self):
        a = suites.scramble_states("scrambles42", 8)
        b = suites.scramble_states("scrambles42", 8)
        self.assertEqual(a, b)
        self.assertEqual(suites.manifest("scrambles42", a),
                         suites.manifest("scrambles42", b))

    def test_antipode_geodesic_is_exact_and_distinct(self):
        pairs = suites.antipode_states()
        self.assertEqual(len(pairs), 21)
        states = [s for s, _d in pairs]
        self.assertEqual(len(set(states)), 21)
        self.assertEqual(pairs[0], (cube.SUPERFLIP, 20))
        self.assertEqual(pairs[-1], (cube.SOLVED, 0))
        for (s1, d1), (s2, d2) in zip(pairs, pairs[1:]):
            self.assertEqual(d1 - d2, 1)
            self.assertNotEqual(s1, s2)
            for colour in range(6):
                self.assertEqual(s1.count(colour), 9)

    def test_superflip_solution_verifies(self):
        solution = [cube.MOVE_INDEX[name]
                    for name in suites.SUPERFLIP_SOLUTION_NAMES]
        self.assertEqual(len(solution), 20)
        self.assertEqual(cube.apply_sequence(cube.SOLVED, solution),
                         cube.SUPERFLIP)

    def test_suite_seeds_are_disjoint_streams(self):
        seeds = [spec["seed"] for spec in suites.SUITE_SPECS.values()]
        self.assertEqual(len(seeds), len(set(seeds)))


class SearchTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.table = DistanceTable(3)
        cls.judge = ExactJudge(cls.table)

    def test_exact_judge_closes_shallow_states_with_zero_excess(self):
        rng = suites.SplitMix64(23)
        for _ in range(8):
            state = self.table.by_depth[3][rng.below(3240)]
            reading = search.solve(state, self.judge, weight=1.0,
                                   summary="ev", exact_distance=3)
            self.assertTrue(reading.solved)
            self.assertEqual(reading.excess_moves, 0)
            self.assertEqual(reading.neural_evals, reading.states_judged)

    def test_any_target_arrives(self):
        rng = suites.SplitMix64(29)
        start_seq = rng.move_sequence(2)
        start = cube.apply_sequence(cube.SOLVED, start_seq)
        target_seq = rng.move_sequence(1)
        reading, path = search.solve_to_target(start, start_seq,
                                               target_seq,
                                               self.judge, weight=1.0)
        self.assertTrue(reading.solved)
        self.assertIsNotNone(path)

    def test_censored_run_reports_censoring(self):
        rng = suites.SplitMix64(31)
        state = cube.apply_sequence(cube.SOLVED, rng.move_sequence(20))
        judge = StudentJudge(Student(8, seed=3), views=1)
        reading = search.solve(state, judge, weight=1.0,
                               max_expansions=5)
        self.assertFalse(reading.solved)
        self.assertTrue(reading.censored)


class StudentTest(unittest.TestCase):
    def test_forward_gives_two_simplexes(self):
        stu = Student(16, seed=3)
        dist, policy = stu.judge(cube.SOLVED)
        self.assertAlmostEqual(sum(dist), 1.0, places=9)
        self.assertAlmostEqual(sum(policy), 1.0, places=9)
        self.assertEqual(len(dist), 21)
        self.assertEqual(len(policy), 18)

    def test_parameter_count_matches_formula(self):
        stu = Student(48, seed=3)
        self.assertEqual(stu.parameter_count(),
                         1431 * 48 + 48 + 48 * 21 + 21 + 48 * 18 + 18)

    def test_training_runs_and_grades(self):
        table = DistanceTable(2)
        stu = Student(16, seed=5)
        examples = distill.build_examples(table, 120, max_depth=2)
        record = distill.train(stu, examples, table,
                               {"epochs": 1, "tri_pairs_per_epoch": 10})
        self.assertGreater(record["examples_seen"], 0)
        graded = distill.grade(stu, table,
                               [(s, 2) for s in table.by_depth[2][:20]])
        self.assertEqual(graded["states"], 20)
        self.assertGreaterEqual(graded["distance_argmax_accuracy"], 0.0)
        self.assertLessEqual(graded["distance_argmax_accuracy"], 1.0)

    def test_tail_gradient_vanishes_at_the_truth(self):
        # A distribution already concentrated on the true distance
        # has zero overshoot and undershoot gradients: the tail
        # terms punish error shape, not correctness.
        p = [0.0] * 21
        p[7] = 1.0
        over = [float(k - 7) if k > 7 else 0.0 for k in range(21)]
        grad = distill._softmax_jacobian(p, over)
        self.assertTrue(all(abs(x) < 1e-12 for x in grad))

    def test_student_judge_views_and_summaries(self):
        stu = Student(16, seed=7)
        judge = StudentJudge(stu, views=4)
        dist, _policy = judge.judge(cube.SOLVED)
        self.assertAlmostEqual(sum(dist), 1.0, places=9)
        delta = [0.0] * 21
        delta[7] = 1.0
        self.assertEqual(summarise(delta, "ev"), 7.0)
        self.assertEqual(summarise(delta, "mode"), 7.0)
        self.assertEqual(summarise(delta, "quantile", 0.25), 7.0)


class ClaimRegistryTest(unittest.TestCase):
    def test_every_unrunnable_claim_carries_its_reason(self):
        for claim, entry in measure.CLAIM_REGISTRY.items():
            self.assertIn(entry["status"],
                          ("read_at_prototype_scale", "not_yet_runnable",
                           "standing_check"), claim)
            if entry["status"] == "not_yet_runnable":
                self.assertTrue(entry.get("reason"), claim)
            else:
                self.assertTrue(entry.get("reading"), claim)

    def test_teacher_judge_refuses_honestly(self):
        judge = GeodeTeacherJudge()
        with self.assertRaises(JudgeUnavailable):
            judge.judge(cube.SOLVED)


if __name__ == "__main__":
    unittest.main()
