"""Tests for the finite map (runner/tools/finite_map.py).

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The map is an executable miniature of candidate C's (c, d)
plane: U0, a tiny deterministic interpreter; a finite CNF
grammar enumerated completely; and the candidate A0(c, d)
checked over the whole domain. These tests pin the U0
specification, the domain's completeness, the 3 cell states,
and the monotonicity property the map exists to show: for
the same formula and the same interpreter, raising c or d
never removes a program or a step.
"""
import hashlib
import itertools
import json
import string
import unittest

from runner.tools import finite_map as TM

FORMULAS = TM.all_formulas()
RECORD = None


def setUpModule():
    global RECORD
    RECORD = TM.run_grid()


def _formula(*clauses):
    return tuple(sorted(clauses))


X0 = ((TM.POSITIVE, TM.ABSENT, TM.ABSENT),)
NOT_X0 = ((TM.NEGATIVE, TM.ABSENT, TM.ABSENT),)
X2 = ((TM.ABSENT, TM.ABSENT, TM.POSITIVE),)
X0_AND_X1 = _formula(
    (TM.POSITIVE, TM.ABSENT, TM.ABSENT),
    (TM.ABSENT, TM.POSITIVE, TM.ABSENT))
CONTRADICTION = _formula(
    (TM.POSITIVE, TM.ABSENT, TM.ABSENT),
    (TM.NEGATIVE, TM.ABSENT, TM.ABSENT))


class TestDomain(unittest.TestCase):
    def test_domain_is_complete_and_counted(self):
        self.assertEqual(len(FORMULAS), 2952)
        self.assertEqual(len(FORMULAS), 1 + 26 + 325 + 2600)
        self.assertEqual(len(set(FORMULAS)), 2952)

    def test_every_formula_within_N(self):
        for formula in FORMULAS:
            self.assertLessEqual(
                TM.encoded_length(formula), TM.MAX_ENCODED_LENGTH)
            self.assertEqual(
                len(TM.encode(formula)), TM.encoded_length(formula))

    def test_clause_universe_is_26(self):
        self.assertEqual(len(TM.all_clauses()), 26)


class TestEncoding(unittest.TestCase):
    def test_round_trip_over_the_whole_domain(self):
        for formula in FORMULAS:
            self.assertEqual(TM.decode(TM.encode(formula)), formula)

    def test_decode_rejects_the_11_code(self):
        with self.assertRaises(ValueError):
            TM.decode("01" + "11" + "0000")

    def test_decode_rejects_wrong_length(self):
        with self.assertRaises(ValueError):
            TM.decode("01" + "010000" + "0")
        with self.assertRaises(ValueError):
            TM.decode("01" + "01000")

    def test_decode_rejects_non_binary_and_empty(self):
        for bad in ("", "0", "012", "ab", "01 0000"):
            with self.assertRaises(ValueError):
                TM.decode(bad)

    def test_decode_bookended_encodings_always_rejected(self):
        # The bookend rule: every ASCII symbol, front and back,
        # around a real encoding must never decode.
        good = TM.encode(X0)
        symbols = "".join(
            ch for ch in string.printable if ch not in "01")
        for ch in symbols:
            with self.assertRaises(ValueError):
                TM.decode(ch + good)
            with self.assertRaises(ValueError):
                TM.decode(good + ch)
            with self.assertRaises(ValueError):
                TM.decode(ch + good + ch)
        for edge in ("\x00", "\t", "\r", "\n"):
            with self.assertRaises(ValueError):
                TM.decode(edge + good + edge)

    def test_decode_rejects_unsorted_or_duplicated_clauses(self):
        clause_a = (TM.POSITIVE, TM.ABSENT, TM.ABSENT)
        clause_b = (TM.ABSENT, TM.POSITIVE, TM.ABSENT)
        # Canonical order sorts clause_b before clause_a, so
        # clause_a first is not a legal encoding.
        bits = "10" + TM.encode((clause_a,))[2:] + TM.encode((clause_b,))[2:]
        with self.assertRaises(ValueError):
            TM.decode(bits)
        bits = "10" + TM.encode((clause_a,))[2:] + TM.encode((clause_a,))[2:]
        with self.assertRaises(ValueError):
            TM.decode(bits)


class TestU0AndVerifier(unittest.TestCase):
    def test_verifier_truth_table_known_formulas(self):
        self.assertEqual(TM.satisfying_assignments(()),
                         list(itertools.product((0, 1), repeat=3)))
        self.assertEqual(TM.satisfying_assignments(CONTRADICTION), [])
        self.assertIn((0, 0, 1), TM.satisfying_assignments(X2))
        self.assertNotIn((0, 0, 0), TM.satisfying_assignments(X2))
        self.assertIn((1, 0, 0), TM.satisfying_assignments(X0))
        self.assertIn((0, 0, 0), TM.satisfying_assignments(NOT_X0))

    def test_u0_output_always_verifies_and_matches_truth_table(self):
        # For every formula and every program of length at most
        # 3, with steps enough, U0 returns exactly the decoded
        # assignment when the independent verifier says that
        # assignment satisfies the formula, and returns no
        # output otherwise. Both directions are asserted for
        # every program, with no skip: an earlier shape of this
        # test continued past every None output, and a U0 that
        # never outputs anything passed it untouched.
        for formula in FORMULAS:
            for length in range(4):
                for value in range(2 ** length):
                    output, _ = TM.u0_run(value, length, formula, 99)
                    decoded = tuple(
                        (value >> var) & 1 if var < length else 0
                        for var in range(TM.VARIABLE_COUNT))
                    if TM.verify_witness(formula, decoded):
                        self.assertEqual(output, decoded)
                    else:
                        self.assertIsNone(output)

    def test_u0_step_counter_counts_clause_checks(self):
        output, steps = TM.u0_run(0b011, 3, X0_AND_X1, 99)
        self.assertEqual(output, (1, 1, 0))
        self.assertEqual(steps, 2)
        # A falsified first clause costs exactly 1 step.
        output, steps = TM.u0_run(0, 0, X0_AND_X1, 99)
        self.assertIsNone(output)
        self.assertEqual(steps, 1)

    def test_u0_step_limit_cuts_the_run(self):
        output, steps = TM.u0_run(0b011, 3, X0_AND_X1, 1)
        self.assertIsNone(output)
        self.assertEqual(steps, 1)

    def test_u0_is_deterministic(self):
        for formula in (X0, X2, X0_AND_X1, CONTRADICTION):
            first = TM.u0_run(5, 3, formula, 7)
            for _ in range(5):
                self.assertEqual(TM.u0_run(5, 3, formula, 7), first)


class TestCapsAndBudgets(unittest.TestCase):
    def test_cap_and_budget_values(self):
        # n = 8 for 1 clause: log2(10) is between 3 and 4.
        self.assertEqual(TM.program_cap(X0, 0), 0)
        self.assertEqual(TM.program_cap(X0, 1), 3)
        self.assertEqual(TM.program_cap(X0, 2), 6)
        self.assertEqual(TM.step_budget(X0, 0), 1)
        self.assertEqual(TM.step_budget(X0, 1), 10)
        self.assertEqual(TM.step_budget(X0, 2), 100)

    def test_caps_and_budgets_never_shrink(self):
        for formula in FORMULAS[::53]:
            for c in (0, 1):
                self.assertLessEqual(TM.program_cap(formula, c),
                                     TM.program_cap(formula, c + 1))
            for d in (0, 1):
                self.assertLessEqual(TM.step_budget(formula, d),
                                     TM.step_budget(formula, d + 1))


class TestCandidateSearch(unittest.TestCase):
    def test_finds_the_witness_when_the_pair_permits_it(self):
        result = TM.candidate_search(X2, 1, 1)
        self.assertTrue(result["found"])
        self.assertEqual(result["witness_assignment"], (0, 0, 1))
        self.assertTrue(TM.verify_witness(
            X2, result["witness_assignment"]))

    def test_zero_c_reaches_only_the_all_zero_assignment(self):
        self.assertFalse(TM.candidate_search(X0, 0, 2)["found"])
        self.assertTrue(TM.candidate_search(NOT_X0, 0, 2)["found"])

    def test_zero_d_starves_a_two_clause_formula(self):
        self.assertFalse(TM.candidate_search(X0_AND_X1, 2, 0)["found"])
        self.assertTrue(TM.candidate_search(X0_AND_X1, 2, 1)["found"])

    def test_failed_search_enumerates_every_permitted_program(self):
        result = TM.candidate_search(X0, 0, 2)
        cap = TM.program_cap(X0, 0)
        self.assertEqual(result["programs_run"], 2 ** (cap + 1) - 1)


class TestProgramBudgetEnforcement(unittest.TestCase):
    """The per cell program budget is a hard limit, checked
    before every program. The control is ChatGPT's, from the
    signed reviews of 2026-11-23: (x0) and (x1) at c = 2,
    d = 0 with a per cell budget of 1 reported UNKNOWN after
    511 programs, because the budget was checked only after
    a whole formula's search completed."""

    def test_the_statuses_are_three_and_distinct(self):
        self.assertEqual(len({TM.FOUND, TM.EXHAUSTED, TM.STOPPED}), 3)

    def test_the_control_from_the_review(self):
        cell = TM.evaluate_cell(2, 0, [X0_AND_X1], program_budget=1)
        self.assertEqual(cell["state"], TM.UNKNOWN)
        self.assertEqual(cell["programs_run"], 1)
        cell = TM.evaluate_cell(2, 0, [X0_AND_X1], program_budget=0)
        self.assertEqual(cell["state"], TM.UNKNOWN)
        self.assertEqual(cell["programs_run"], 0)

    def test_allowance_zero_stops_before_any_program(self):
        result = TM.candidate_search(
            X0_AND_X1, 2, 1, program_allowance=0)
        self.assertEqual(result["status"], TM.STOPPED)
        self.assertEqual(result["programs_run"], 0)
        self.assertFalse(result["found"])

    def test_allowance_one_runs_exactly_one_program(self):
        result = TM.candidate_search(
            X0_AND_X1, 2, 1, program_allowance=1)
        self.assertEqual(result["status"], TM.STOPPED)
        self.assertEqual(result["programs_run"], 1)

    def test_exactly_enough_allowance_finds_the_witness(self):
        # The witness (1, 1, 0) is the 7th program in the
        # enumeration order at c = 2, d = 1.
        result = TM.candidate_search(
            X0_AND_X1, 2, 1, program_allowance=7)
        self.assertEqual(result["status"], TM.FOUND)
        self.assertTrue(result["found"])
        self.assertEqual(result["programs_run"], 7)
        self.assertEqual(result["witness_assignment"], (1, 1, 0))

    def test_one_short_of_the_witness_is_stopped_not_exhausted(self):
        result = TM.candidate_search(
            X0_AND_X1, 2, 1, program_allowance=6)
        self.assertEqual(result["status"], TM.STOPPED)
        self.assertEqual(result["programs_run"], 6)
        self.assertFalse(result["found"])

    def test_exhausted_needs_the_whole_enumeration(self):
        # At d = 0 no program can succeed on a 2 clause
        # formula, and the permitted enumeration at c = 2
        # is 511 programs.
        result = TM.candidate_search(
            X0_AND_X1, 2, 0, program_allowance=511)
        self.assertEqual(result["status"], TM.EXHAUSTED)
        self.assertEqual(result["programs_run"], 511)
        result = TM.candidate_search(
            X0_AND_X1, 2, 0, program_allowance=510)
        self.assertEqual(result["status"], TM.STOPPED)
        self.assertEqual(result["programs_run"], 510)

    def test_fail_comes_only_from_a_completed_enumeration(self):
        cell = TM.evaluate_cell(2, 0, [X0_AND_X1], program_budget=511)
        self.assertEqual(cell["state"], TM.FAIL)
        self.assertEqual(cell["programs_run"], 511)
        cell = TM.evaluate_cell(2, 0, [X0_AND_X1], program_budget=510)
        self.assertEqual(cell["state"], TM.UNKNOWN)
        self.assertEqual(cell["programs_run"], 510)

    def test_programs_run_never_pass_the_budget(self):
        for budget in (0, 1, 2, 3, 10, 100, 1000):
            cell = TM.evaluate_cell(2, 2, FORMULAS, program_budget=budget)
            self.assertLessEqual(cell["programs_run"], budget)
            self.assertEqual(cell["state"], TM.UNKNOWN)

    def test_no_allowance_keeps_the_unbounded_behaviour(self):
        result = TM.candidate_search(X0_AND_X1, 2, 1)
        self.assertEqual(result["status"], TM.FOUND)
        self.assertEqual(result["programs_run"], 7)
        result = TM.candidate_search(X0_AND_X1, 2, 0)
        self.assertEqual(result["status"], TM.EXHAUSTED)
        self.assertEqual(result["programs_run"], 511)


class TestCellReportingHonesty(unittest.TestCase):
    """The cell record says only what the work supports:
    formulas_checked counts completed searches, never a
    search the budget stopped mid enumeration, and a PASS
    earned over a supplied subset names that subset rather
    than claiming the domain. Both points are ChatGPT's,
    from the signed review of 2026-11-23: a limit of zero
    returned formulas_checked = 1 with zero programs run,
    because the count was incremented before the stopped
    branch."""

    def test_budget_zero_checks_no_formula(self):
        cell = TM.evaluate_cell(2, 0, [X0_AND_X1], program_budget=0)
        self.assertEqual(cell["state"], TM.UNKNOWN)
        self.assertEqual(cell["programs_run"], 0)
        self.assertEqual(cell["formulas_checked"], 0)

    def test_a_budget_of_one_stops_inside_the_first_formula(self):
        cell = TM.evaluate_cell(2, 0, [X0_AND_X1], program_budget=1)
        self.assertEqual(cell["state"], TM.UNKNOWN)
        self.assertEqual(cell["programs_run"], 1)
        self.assertEqual(cell["formulas_checked"], 0)

    def test_a_stopped_search_is_attempted_not_checked(self):
        # NOT_X0 is found by the first program at (2, 1);
        # X0_AND_X1 needs 7 programs there. A budget of 4
        # completes the first search and stops inside the
        # second, so exactly 1 formula stands checked.
        cell = TM.evaluate_cell(
            2, 1, [NOT_X0, X0_AND_X1], program_budget=4)
        self.assertEqual(cell["state"], TM.UNKNOWN)
        self.assertEqual(cell["programs_run"], 4)
        self.assertEqual(cell["formulas_checked"], 1)

    def test_completed_searches_are_counted(self):
        cell = TM.evaluate_cell(2, 1, [NOT_X0], program_budget=10)
        self.assertEqual(cell["state"], TM.PASS)
        self.assertEqual(cell["formulas_checked"], 1)
        # An exhausted search is completed work too: the
        # FAIL cell counts the formula it exhausted.
        cell = TM.evaluate_cell(2, 0, [X0_AND_X1], program_budget=511)
        self.assertEqual(cell["state"], TM.FAIL)
        self.assertEqual(cell["formulas_checked"], 1)

    def test_pass_over_a_subset_names_the_subset(self):
        cell = TM.evaluate_cell(2, 1, [NOT_X0, X2], program_budget=100)
        self.assertEqual(cell["state"], TM.PASS)
        self.assertEqual(cell["formulas_checked"], 2)
        self.assertIn("the supplied set of 2 formulas", cell["reason"])
        self.assertNotIn("in the domain", cell["reason"])

    def test_pass_over_a_named_set_uses_the_name(self):
        cell = TM.evaluate_cell(
            2, 1, [NOT_X0], program_budget=10,
            set_name="the one formula probe set")
        self.assertEqual(cell["state"], TM.PASS)
        self.assertIn("the one formula probe set", cell["reason"])
        self.assertNotIn("in the domain", cell["reason"])

    def test_the_grid_keeps_the_domain_wording(self):
        # The grid driver evaluates the whole domain, so its
        # PASS cells keep the full domain wording, and the
        # published record is untouched by the subset rule.
        for cell in RECORD["cells"]:
            if cell["state"] == TM.PASS:
                self.assertIn("in the domain", cell["reason"])


class TestGridStates(unittest.TestCase):
    def _cell(self, c, d):
        for cell in RECORD["cells"]:
            if cell["c"] == c and cell["d"] == d:
                return cell
        self.fail("cell missing")

    def test_the_measured_staircase(self):
        expected = {
            (0, 0): TM.FAIL, (1, 0): TM.FAIL, (2, 0): TM.FAIL,
            (0, 1): TM.FAIL, (1, 1): TM.PASS, (2, 1): TM.PASS,
            (0, 2): TM.FAIL, (1, 2): TM.PASS, (2, 2): TM.PASS,
        }
        for pair, state in expected.items():
            self.assertEqual(self._cell(*pair)["state"], state, pair)

    def test_fail_cells_name_a_real_counterexample(self):
        for cell in RECORD["cells"]:
            if cell["state"] != TM.FAIL:
                continue
            counter = cell["counterexample"]
            formula = TM.decode(counter["encoding"])
            self.assertIn(tuple(counter["satisfying_assignment"]),
                          TM.satisfying_assignments(formula))
            # The negative is the enumeration, checked again
            # here in full: no permitted program succeeds.
            again = TM.candidate_search(formula, cell["c"], cell["d"])
            self.assertFalse(again["found"])
            self.assertEqual(again["programs_run"],
                             counter["programs_run_for_formula"])

    def test_pass_cells_checked_satisfiable_formulas(self):
        satisfiable = sum(
            1 for formula in FORMULAS if TM.satisfying_assignments(formula))
        for cell in RECORD["cells"]:
            if cell["state"] == TM.PASS:
                self.assertEqual(cell["formulas_checked"], satisfiable)

    def test_unknown_when_the_budget_stops_the_work(self):
        cell = TM.evaluate_cell(2, 2, FORMULAS, program_budget=10)
        self.assertEqual(cell["state"], TM.UNKNOWN)
        self.assertIsNone(cell["counterexample"])
        self.assertEqual(cell["programs_run"], 10)

    def test_no_unknown_at_the_stated_budget(self):
        for cell in RECORD["cells"]:
            self.assertNotEqual(cell["state"], TM.UNKNOWN)

    def test_states_are_three_and_distinct(self):
        self.assertEqual(len({TM.FAIL, TM.PASS, TM.UNKNOWN}), 3)


class TestMonotonicity(unittest.TestCase):
    PAIRS = [(c, d) for d in TM.GRID_D for c in TM.GRID_C]

    def _weaker(self, a, b):
        return a[0] <= b[0] and a[1] <= b[1] and a != b

    def test_success_persists_upward_per_formula(self):
        sample = FORMULAS[::37] + [X0, X2, X0_AND_X1, CONTRADICTION]
        for formula in sample:
            found = {pair: TM.candidate_search(formula, *pair)["found"]
                     for pair in self.PAIRS}
            for weaker in self.PAIRS:
                for stronger in self.PAIRS:
                    if self._weaker(weaker, stronger) and found[weaker]:
                        self.assertTrue(
                            found[stronger],
                            "%s found at %s but not at %s" % (
                                TM.formula_name(formula), weaker, stronger))

    def test_counterexamples_defeat_every_weaker_pair(self):
        for cell in RECORD["cells"]:
            if cell["state"] != TM.FAIL:
                continue
            formula = TM.decode(cell["counterexample"]["encoding"])
            for pair in self.PAIRS:
                if self._weaker(pair, (cell["c"], cell["d"])):
                    self.assertFalse(
                        TM.candidate_search(formula, *pair)["found"],
                        "%s defeats %s, so it must defeat %s" % (
                            TM.formula_name(formula),
                            (cell["c"], cell["d"]), pair))

    def test_the_cell_staircase_is_monotone(self):
        states = {(cell["c"], cell["d"]): cell["state"]
                  for cell in RECORD["cells"]}
        for weaker in self.PAIRS:
            for stronger in self.PAIRS:
                if not self._weaker(weaker, stronger):
                    continue
                if states[weaker] == TM.PASS:
                    self.assertEqual(states[stronger], TM.PASS)
                if states[stronger] == TM.FAIL:
                    self.assertEqual(states[weaker], TM.FAIL)


class TestProvenanceAndFigure(unittest.TestCase):
    def test_record_carries_the_provenance(self):
        for key in ("u0_version", "grammar", "max_encoded_length_N",
                    "domain_size", "grid_c", "grid_d",
                    "program_cap_rule", "step_budget_rule",
                    "enumeration_rule", "program_budget_per_cell",
                    "witness_verification", "cells",
                    "total_programs_run", "total_steps_used",
                    "data_sha256"):
            self.assertIn(key, RECORD)
        self.assertEqual(RECORD["u0_version"], TM.U0_VERSION)
        self.assertEqual(RECORD["domain_size"], 2952)
        self.assertEqual(
            RECORD["total_programs_run"],
            sum(cell["programs_run"] for cell in RECORD["cells"]))

    def test_data_hash_recomputes(self):
        canonical = json.dumps(
            {key: value for key, value in RECORD.items()
             if key not in ("wall_seconds", "data_sha256")},
            sort_keys=True, default=str)
        self.assertEqual(
            hashlib.sha256(canonical.encode("utf-8")).hexdigest(),
            RECORD["data_sha256"])

    def test_svg_shapes_match_the_states(self):
        svg = TM.render_svg(RECORD)
        states = [cell["state"] for cell in RECORD["cells"]]
        self.assertEqual(svg.count("<circle"), states.count(TM.PASS))
        self.assertEqual(svg.count("<rect x="), states.count(TM.FAIL))
        self.assertEqual(svg.count("M ") >= states.count(TM.FAIL), True)
        self.assertIn(RECORD["data_sha256"], svg)
        self.assertIn("nothing", svg)  # the honesty line is on the figure


if __name__ == "__main__":
    unittest.main()


class TestProgramIds(unittest.TestCase):
    def test_id_round_trip_over_the_511_inventory(self):
        for pid in range(511):
            length, value = TM.program_from_id(pid)
            self.assertEqual(TM.program_id(length, value), pid)

    def test_known_ids(self):
        self.assertEqual(TM.program_id(0, 0), 0)
        self.assertEqual(TM.program_id(2, 3), 6)
        self.assertEqual(TM.program_id(3, 4), 11)
        self.assertEqual(TM.program_from_id(11), (3, 4))
        self.assertEqual(TM.program_from_id(6), (2, 3))

    def test_negative_id_rejected(self):
        with self.assertRaises(ValueError):
            TM.program_from_id(-1)

    def test_inventory_sizes(self):
        self.assertEqual(TM.inventory_size(8), 511)
        self.assertEqual(TM.inventory_size(3), 15)
        self.assertEqual(TM.inventory_size(0), 1)
        self.assertEqual(TM.inventory_size(-1), 0)


class TestDecoderPartition(unittest.TestCase):
    """The decoder partition of ChatGPT's 2026-11-29 trace
    sharing entry: the 511 program inventory at cap 8 splits
    by decoded assignment into 8 groups, checked here against
    an independent rebuild by program ID."""

    def test_the_511_multiplicities(self):
        check = TM.verify_decoder_partition(8)
        self.assertTrue(check["verified"])
        self.assertEqual(check["total_programs"], 511)
        self.assertEqual(check["groups"], 8)
        self.assertEqual(check["multiplicities"],
                         [66, 63, 64, 63, 65, 63, 64, 63])
        self.assertEqual(sum(check["multiplicities"]), 511)

    def test_groups_are_in_lexicographic_assignment_order(self):
        partition = TM.decoder_partition(8)
        self.assertEqual(
            [group["assignment"] for group in partition],
            list(itertools.product((0, 1), repeat=3)))

    def test_every_member_decodes_to_its_group(self):
        for group in TM.decoder_partition(5):
            for pid in group["program_ids"]:
                length, value = TM.program_from_id(pid)
                self.assertEqual(
                    TM.decoded_assignment(value, length),
                    group["assignment"])

    def test_partition_verified_at_every_small_cap(self):
        for cap in range(-1, 9):
            self.assertTrue(
                TM.verify_decoder_partition(cap)["verified"], cap)

    def test_single_program_inventory_at_cap_zero(self):
        partition = TM.decoder_partition(0)
        self.assertEqual(len(partition), 8)
        nonempty = [group for group in partition
                    if group["multiplicity"] > 0]
        self.assertEqual(len(nonempty), 1)
        self.assertEqual(nonempty[0]["assignment"], (0, 0, 0))
        self.assertEqual(nonempty[0]["program_ids"], [0])

    def test_padding_at_short_lengths(self):
        # No program of length at most 2 can set x2, and the
        # missing trailing bits read as 0, so the short lengths
        # add copies only to assignments with trailing zeros.
        check = TM.verify_decoder_partition(2)
        self.assertTrue(check["verified"])
        self.assertEqual(check["total_programs"], 7)
        self.assertEqual(check["multiplicities"],
                         [3, 0, 1, 0, 2, 0, 1, 0])

    def test_empty_inventory_at_negative_cap(self):
        self.assertEqual(TM.decoder_partition(-1), [])
        check = TM.verify_decoder_partition(-1)
        self.assertTrue(check["verified"])
        self.assertEqual(check["total_programs"], 0)
        self.assertEqual(check["multiplicities"], [])


class TestPartitionSearch(unittest.TestCase):
    def test_the_511_control_is_found_by_decoded_executions(self):
        result = TM.partition_search(X0_AND_X1, 2, 2)
        self.assertEqual(result["status"], TM.FOUND)
        self.assertTrue(result["found"])
        self.assertEqual(result["witness_assignment"], (1, 1, 0))
        self.assertEqual(result["total_programs"], 511)
        self.assertEqual(result["multiplicities"],
                         [66, 63, 64, 63, 65, 63, 64, 63])
        self.assertLessEqual(result["decoded_executions"], 8)
        self.assertEqual(result["witness_group_multiplicity"], 64)

    def test_exhaustion_costs_exactly_8_decoded_executions(self):
        result = TM.partition_search(X0_AND_X1, 2, 0)
        self.assertEqual(result["status"], TM.EXHAUSTED)
        self.assertFalse(result["found"])
        self.assertEqual(result["decoded_executions"], 8)
        self.assertEqual(result["total_programs"], 511)

    def test_partition_search_agrees_with_plain_search(self):
        sample = FORMULAS[::61] + [X0, X2, X0_AND_X1, CONTRADICTION]
        for formula in sample:
            for pair in ((2, 2), (2, 0), (1, 1), (0, 2)):
                self.assertEqual(
                    TM.partition_search(formula, *pair)["found"],
                    TM.candidate_search(formula, *pair)["found"],
                    (TM.formula_name(formula), pair))

    def test_single_program_partition_search(self):
        found = TM.partition_search(NOT_X0, 0, 2)
        self.assertTrue(found["found"])
        self.assertEqual(found["decoded_executions"], 1)
        self.assertEqual(found["total_programs"], 1)
        missed = TM.partition_search(X0, 0, 2)
        self.assertEqual(missed["status"], TM.EXHAUSTED)
        self.assertEqual(missed["decoded_executions"], 1)

    def test_empty_inventory_partition_search(self):
        result = TM.partition_search(X0_AND_X1, -1, 1)
        self.assertEqual(result["status"], TM.EXHAUSTED)
        self.assertEqual(result["decoded_executions"], 0)
        self.assertEqual(result["total_programs"], 0)


class TestDelayedControl(unittest.TestCase):
    """ChatGPT's 2026-11-29 control on (x0) and (x1) at
    n = 14, c = d = 2, with a declared startup delay added
    to every program. The last witness bit is emitted by the
    program's own clause run and recognized by the
    independent verifier only when the complete assignment
    arrives within the budget: at delay 254 the arrival is
    step 256, inside the budget, and at delay 255 it is
    step 257, outside it."""

    def test_delay_254_found_at_step_256(self):
        result = TM.delayed_candidate_search(X0_AND_X1, 2, 2, 254)
        self.assertEqual(result["status"], TM.FOUND)
        self.assertEqual(result["programs_run"], 7)
        self.assertEqual(result["program_id"], 6)
        self.assertEqual(result["witness_program_length"], 2)
        self.assertEqual(result["witness_program_value"], 3)
        self.assertEqual(result["witness_assignment"], (1, 1, 0))
        self.assertEqual(result["arrival_step"], 256)

    def test_delay_254_census_counts_127_witness_programs(self):
        self.assertEqual(
            TM.delayed_witness_census(X0_AND_X1, 2, 2, 254), 127)

    def test_delay_255_exhausted_over_all_511(self):
        result = TM.delayed_candidate_search(X0_AND_X1, 2, 2, 255)
        self.assertEqual(result["status"], TM.EXHAUSTED)
        self.assertFalse(result["found"])
        self.assertEqual(result["programs_run"], 511)
        self.assertEqual(
            TM.delayed_witness_census(X0_AND_X1, 2, 2, 255), 0)

    def test_the_candidate_100_fails_the_verifier(self):
        self.assertFalse(TM.verify_witness(X0_AND_X1, (1, 0, 0)))

    def test_zero_delay_matches_the_plain_search(self):
        delayed = TM.delayed_candidate_search(X0_AND_X1, 2, 2, 0)
        plain = TM.candidate_search(X0_AND_X1, 2, 2)
        self.assertEqual(delayed["status"], plain["status"])
        self.assertEqual(delayed["programs_run"],
                         plain["programs_run"])
        self.assertEqual(delayed["arrival_step"], 2)


class TestWitnessControlX2(unittest.TestCase):
    """ChatGPT's 2026-11-30 witness control: the formula
    (x2) at n = 8, c = d = 1, where ID 11 names the length 3
    program of value 4 and 12 attempts are needed."""

    def test_the_pair_values(self):
        self.assertEqual(TM.encoded_length(X2), 8)
        self.assertEqual(TM.program_cap(X2, 1), 3)
        self.assertEqual(TM.step_budget(X2, 1), 10)
        self.assertEqual(TM.inventory_size(3), 15)

    def test_id_11_is_program_100(self):
        length, value = TM.program_from_id(11)
        self.assertEqual((length, value), (3, 4))
        self.assertEqual(format(value, "03b"), "100")
        output, steps = TM.u0_run(value, length, X2, 10)
        self.assertEqual(output, (0, 0, 1))
        self.assertEqual(steps, 1)

    def test_first_success_on_attempt_12(self):
        result = TM.candidate_search(X2, 1, 1)
        self.assertEqual(result["status"], TM.FOUND)
        self.assertEqual(result["programs_run"], 12)
        self.assertEqual(result["witness_assignment"], (0, 0, 1))
        self.assertEqual(
            TM.program_id(result["witness_program_length"],
                          result["witness_program_value"]), 11)

    def test_ids_before_11_fail_and_11_through_14_succeed(self):
        for pid in range(15):
            length, value = TM.program_from_id(pid)
            output, _steps = TM.u0_run(value, length, X2, 10)
            if pid < 11:
                self.assertIsNone(output, pid)
            else:
                self.assertIsNotNone(output, pid)
                self.assertTrue(TM.verify_witness(X2, output))

    def test_allowance_11_stops_and_12_finds(self):
        stopped = TM.candidate_search(X2, 1, 1, program_allowance=11)
        self.assertEqual(stopped["status"], TM.STOPPED)
        self.assertEqual(stopped["programs_run"], 11)
        found = TM.candidate_search(X2, 1, 1, program_allowance=12)
        self.assertEqual(found["status"], TM.FOUND)
        self.assertEqual(found["programs_run"], 12)


class TestWorkedCalibration(unittest.TestCase):
    """The six renamed formulas (xi) and (not xj) of
    ChatGPT's 2026-11-27 worked calibration, in the order
    (0, 1), (0, 2), (1, 0), (1, 2), (2, 0), (2, 1)."""

    EXPECTED = [
        # (i, j, masks, attempts, witness ID, Levin cost,
        #  budget threshold, first diagonal k)
        (0, 1, [1, 5], 3, 2, 3, 3, 1),
        (0, 2, [1, 3], 3, 2, 3, 3, 1),
        (1, 0, [2, 6], 6, 5, 4, 4, 1),
        (1, 2, [2, 3], 6, 5, 4, 4, 1),
        (2, 0, [4, 6], 12, 11, 5, 5, 1),
        (2, 1, [4, 5], 12, 11, 5, 5, 1),
    ]

    def test_the_six_rows(self):
        rows = TM.run_calibration()
        self.assertEqual(len(rows), 6)
        for row, expected in zip(rows, self.EXPECTED):
            (i, j, masks, attempts, witness_id, levin,
             threshold, diagonal) = expected
            self.assertEqual((row["i"], row["j"]), (i, j))
            self.assertEqual(row["satisfying_masks"], masks)
            self.assertEqual(len(row["satisfying_assignments"]), 2)
            self.assertEqual(row["attempts"], attempts)
            self.assertEqual(row["witness_program_id"], witness_id)
            self.assertEqual(row["levin_cost"], levin)
            self.assertEqual(row["levin_budget_threshold"], threshold)
            self.assertEqual(row["first_diagonal_k"], diagonal)
            self.assertEqual(row["steps"], 2)
            self.assertEqual(row["encoded_length"], 14)

    def test_the_rows_are_renamings_of_one_shape(self):
        rows = TM.run_calibration()
        for row in rows:
            formula = TM.calibration_formula(row["i"], row["j"])
            self.assertEqual(len(formula), 2)
            self.assertEqual(TM.encoded_length(formula), 14)
            for assignment in row["satisfying_assignments"]:
                self.assertTrue(TM.verify_witness(formula, assignment))
                self.assertEqual(assignment[row["i"]], 1)
                self.assertEqual(assignment[row["j"]], 0)

    def test_no_diagonal_below_1_passes(self):
        for i in range(3):
            for j in range(3):
                if i != j:
                    self.assertFalse(TM.candidate_search(
                        TM.calibration_formula(i, j), 0, 0)["found"])

    def test_calibration_pairs_must_be_distinct_and_in_range(self):
        for bad in ((0, 0), (2, 2), (0, 3), (3, 0), (-1, 0)):
            with self.assertRaises(ValueError):
                TM.calibration_formula(*bad)


class TestCoverageReceipt(unittest.TestCase):
    """The receipt controls of ChatGPT's 2026-11-30 proof
    week entry. A coverage receipt over an inventory of
    program IDs certifies exhaustion only when the sorted
    half open ranges are exactly adjacent from 0 through
    the inventory size and the IDs of every range were
    actually attempted within that range, with retries
    deduplicated by candidate identity and the attempt
    count retained separately. The 4 cheap summaries of an
    inventory, its count, its sum, its sum of squares, and
    the XOR of its IDs, are diagnostics only: the corrupted
    inventory below matches the true inventory on all 4
    and still covers only 11 of its 15 IDs."""

    CORRUPTED = [0, 0, 3, 3, 5, 5, 6, 6,
                 8, 9, 10, 11, 12, 13, 14]

    def test_the_true_inventory_summaries(self):
        self.assertEqual(
            TM.expected_inventory_summaries(3),
            {"count": 15, "sum": 105,
             "sum_of_squares": 1015, "xor": 15})
        self.assertEqual(
            TM.inventory_summaries(range(15)),
            TM.expected_inventory_summaries(3))
        self.assertEqual(
            TM.expected_inventory_summaries(8),
            {"count": 511, "sum": 130305,
             "sum_of_squares": 44347135, "xor": 511})

    def test_encode_x2_is_the_stated_8_bits(self):
        self.assertEqual(TM.encode(X2), "01000001")
        self.assertEqual(TM.decode("01000001"), X2)
        self.assertEqual(TM.encoded_length(X2), 8)

    def test_a_replayed_receipt_certifies(self):
        receipt = TM.replay_coverage_receipt(
            3, [(0, 5), (5, 10), (10, 15)])
        verdict = TM.verify_coverage_receipt(3, receipt)
        self.assertTrue(verdict["certified"])
        self.assertEqual(verdict["inventory_size"], 15)
        self.assertEqual(verdict["attempts"], 15)
        self.assertEqual(verdict["distinct_covered"], 15)
        self.assertEqual(verdict["missing_ids"], [])
        self.assertEqual(verdict["duplicated_ids"], [])
        self.assertEqual(verdict["uncovered_intervals"], [])
        self.assertTrue(verdict["summaries_match"])

    def test_a_single_range_receipt_certifies(self):
        verdict = TM.verify_coverage_receipt(
            3, TM.replay_coverage_receipt(3, [(0, 15)]))
        self.assertTrue(verdict["certified"])
        self.assertEqual(verdict["attempts"], 15)

    def test_a_retry_is_deduplicated_and_still_certifies(self):
        receipt = [{"start": 0, "end": 15,
                    "attempted_ids": list(range(15)) + [7]}]
        verdict = TM.verify_coverage_receipt(3, receipt)
        self.assertTrue(verdict["certified"])
        self.assertEqual(verdict["attempts"], 16)
        self.assertEqual(verdict["distinct_covered"], 15)
        self.assertEqual(verdict["duplicated_ids"], [7])

    def test_the_511_receipt_and_its_missing_last_id(self):
        bounds = [(0, 128), (128, 256), (256, 384), (384, 511)]
        verdict = TM.verify_coverage_receipt(
            8, TM.replay_coverage_receipt(8, bounds))
        self.assertTrue(verdict["certified"])
        self.assertEqual(verdict["distinct_covered"], 511)
        receipt = TM.replay_coverage_receipt(8, bounds)
        receipt[-1]["attempted_ids"] = \
            receipt[-1]["attempted_ids"][:-1]
        verdict = TM.verify_coverage_receipt(8, receipt)
        self.assertFalse(verdict["certified"])
        self.assertEqual(verdict["missing_ids"], [510])

    def test_the_overlap_control_cannot_certify(self):
        receipt = TM.replay_coverage_receipt(
            3, [(0, 5), (4, 9), (10, 15)])
        verdict = TM.verify_coverage_receipt(3, receipt)
        self.assertFalse(verdict["certified"])
        self.assertEqual(verdict["attempts"], 15)
        self.assertEqual(verdict["distinct_covered"], 14)
        self.assertEqual(verdict["duplicated_ids"], [4])
        self.assertEqual(verdict["missing_ids"], [9])
        self.assertEqual(verdict["overlapping_intervals"], [[4, 5]])
        self.assertEqual(verdict["uncovered_intervals"], [[9, 10]])

    def test_the_corrupted_inventory_passes_every_summary(self):
        receipt = [{"start": 0, "end": 15,
                    "attempted_ids": list(self.CORRUPTED)}]
        verdict = TM.verify_coverage_receipt(3, receipt)
        self.assertTrue(verdict["summaries_match"])
        self.assertEqual(
            verdict["claimed_summaries"],
            {"count": 15, "sum": 105,
             "sum_of_squares": 1015, "xor": 15})
        self.assertFalse(verdict["certified"])
        self.assertEqual(verdict["distinct_covered"], 11)
        self.assertEqual(verdict["missing_ids"], [1, 2, 4, 7])
        self.assertEqual(verdict["duplicated_ids"], [0, 3, 5, 6])

    def test_a_short_final_range_leaves_an_uncovered_interval(self):
        verdict = TM.verify_coverage_receipt(
            3, TM.replay_coverage_receipt(
                3, [(0, 5), (5, 10), (10, 14)]))
        self.assertFalse(verdict["certified"])
        self.assertEqual(verdict["uncovered_intervals"], [[14, 15]])
        self.assertEqual(verdict["missing_ids"], [14])

    def test_an_id_outside_the_inventory_is_named(self):
        attempted = list(range(15))
        attempted[3] = 15
        verdict = TM.verify_coverage_receipt(
            3, [{"start": 0, "end": 15,
                 "attempted_ids": attempted}])
        self.assertFalse(verdict["certified"])
        self.assertEqual(verdict["out_of_range_ids"], [15])
        self.assertEqual(verdict["missing_ids"], [3])

    def test_an_id_attempted_in_the_wrong_range_is_named(self):
        receipt = [
            {"start": 0, "end": 5,
             "attempted_ids": [0, 1, 2, 3]},
            {"start": 5, "end": 15,
             "attempted_ids": [4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14]},
        ]
        verdict = TM.verify_coverage_receipt(3, receipt)
        self.assertFalse(verdict["certified"])
        self.assertEqual(verdict["distinct_covered"], 15)
        self.assertEqual(verdict["missing_ids"], [])
        self.assertEqual(verdict["misplaced_ids"], [4])

    def test_an_empty_receipt_covers_nothing(self):
        verdict = TM.verify_coverage_receipt(3, [])
        self.assertFalse(verdict["certified"])
        self.assertEqual(verdict["uncovered_intervals"], [[0, 15]])
        self.assertEqual(verdict["distinct_covered"], 0)
        self.assertEqual(verdict["missing_ids"], list(range(15)))

    def test_the_empty_inventory_certifies_vacuously(self):
        verdict = TM.verify_coverage_receipt(-1, [])
        self.assertTrue(verdict["certified"])
        self.assertEqual(verdict["inventory_size"], 0)
        self.assertEqual(verdict["attempts"], 0)
        self.assertEqual(verdict["distinct_covered"], 0)

    def test_the_witness_boundary_in_receipt_form(self):
        # 11 attempts leave the IDs 11 through 14 unread: the
        # receipt form of the allowance boundary pinned for
        # the search itself in TestWitnessControlX2.
        verdict = TM.verify_coverage_receipt(
            3, TM.replay_coverage_receipt(3, [(0, 11)]))
        self.assertFalse(verdict["certified"])
        self.assertEqual(verdict["uncovered_intervals"], [[11, 15]])
        self.assertEqual(verdict["missing_ids"], [11, 12, 13, 14])
        result = TM.candidate_search(X2, 1, 1)
        self.assertEqual(result["programs_run"], 12)
        self.assertEqual(
            TM.program_id(result["witness_program_length"],
                          result["witness_program_value"]), 11)
        stopped = TM.candidate_search(
            X2, 1, 1, program_allowance=11)
        self.assertEqual(stopped["status"], TM.STOPPED)
        found = TM.candidate_search(
            X2, 1, 1, program_allowance=12)
        self.assertEqual(found["status"], TM.FOUND)
