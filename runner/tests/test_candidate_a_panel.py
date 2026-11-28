"""Tests for the candidate A teaching scope panel
(runner/tools/candidate_a_panel.py).

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The panel plots candidate A's coverage curve over the 1
scope where a true curve is possible today: the finite
map's teaching universe, enumerated completely. These
tests pin the deterministic substrate the panel rests on:
the enumeration and its size split, the behaviour ids, the
truth table settlement, the witness recount at the cell
(1, 1) with its exact cost, the finite map record's data
hash that anchors the first count, the panel record's
counts and gap, and the figure's own face, which must
carry its scope and borrow no other quantity's denominator.
"""

import hashlib
import json
import unittest
import xml.etree.ElementTree as ET

from runner.tools import candidate_a_panel as PANEL
from runner.tools import finite_map as FM

FORMULAS = FM.all_formulas()
SATISFIABLE = None
UNSATISFIABLE = None
RECOUNT = None
RECORD = None
RECOUNT_DATE = "2026-11-28"


def setUpModule():
    global SATISFIABLE, UNSATISFIABLE, RECOUNT, RECORD
    SATISFIABLE, UNSATISFIABLE = PANEL.settle(FORMULAS)
    RECOUNT = PANEL.witness_recount(SATISFIABLE)
    RECORD = PANEL.build_record(RECOUNT_DATE)


class TeachingUniverseTest(unittest.TestCase):

    def test_domain_size_and_size_split(self):
        self.assertEqual(len(FORMULAS), 2952)
        by_size = [0, 0, 0, 0]
        for formula in FORMULAS:
            by_size[len(formula)] += 1
        self.assertEqual(by_size, [1, 26, 325, 2600])

    def test_max_encoded_length(self):
        self.assertEqual(
            max(FM.encoded_length(formula) for formula in FORMULAS), 20)

    def test_behaviour_ids_are_distinct(self):
        ids = [PANEL.behaviour_id(formula) for formula in FORMULAS]
        self.assertEqual(len(ids), 2952)
        self.assertEqual(len(set(ids)), 2952)

    def test_behaviour_ids_round_trip_through_decode(self):
        for formula in FORMULAS:
            self.assertEqual(FM.decode(PANEL.behaviour_id(formula)),
                             formula)

    def test_behaviour_id_matches_the_encoding(self):
        for formula in FORMULAS:
            self.assertEqual(PANEL.behaviour_id(formula),
                             FM.encode(formula))
            self.assertEqual(len(PANEL.behaviour_id(formula)),
                             FM.encoded_length(formula))


class SettlementTest(unittest.TestCase):

    def test_truth_table_settles_every_formula(self):
        self.assertEqual(len(SATISFIABLE) + len(UNSATISFIABLE), 2952)

    def test_satisfiable_and_unsatisfiable_counts(self):
        self.assertEqual(len(SATISFIABLE), 2853)
        self.assertEqual(len(UNSATISFIABLE), 99)

    def test_every_satisfiable_formula_has_a_satisfying_assignment(self):
        for formula in SATISFIABLE:
            witnesses = FM.satisfying_assignments(formula)
            self.assertTrue(witnesses)
            for assignment in witnesses:
                self.assertTrue(FM.verify_witness(formula, assignment))

    def test_every_unsatisfiable_formula_fails_all_8_assignments(self):
        import itertools
        for formula in UNSATISFIABLE:
            for assignment in itertools.product((0, 1), repeat=3):
                self.assertFalse(FM.verify_witness(formula, assignment))


class WitnessRecountTest(unittest.TestCase):

    def test_recount_is_complete(self):
        self.assertTrue(RECOUNT["complete"])

    def test_every_satisfiable_formula_is_witnessed_and_verified(self):
        self.assertEqual(RECOUNT["witnessed_satisfiable"], 2853)
        self.assertEqual(RECOUNT["witnesses_verified"], 2853)

    def test_recount_cost_matches_the_finite_map_record(self):
        self.assertEqual(RECOUNT["programs_run"], 12945)
        self.assertEqual(RECOUNT["steps_used"], 21669)

    def test_named_witnesses(self):
        empty = ()
        result = FM.candidate_search(empty, 1, 1)
        self.assertEqual(result["status"], FM.FOUND)
        self.assertEqual(result["witness_assignment"], (0, 0, 0))
        self.assertEqual(result["programs_run"], 1)
        x2 = ((FM.ABSENT, FM.ABSENT, FM.POSITIVE),)
        result = FM.candidate_search(x2, 1, 1)
        self.assertEqual(result["status"], FM.FOUND)
        self.assertEqual(result["witness_assignment"], (0, 0, 1))
        self.assertEqual(result["witness_program_length"], 3)
        self.assertEqual(result["witness_program_value"], 4)
        self.assertEqual(result["programs_run"], 12)


class FirstCountAnchorTest(unittest.TestCase):

    def test_finite_map_grid_record_reproduces_its_published_hash(self):
        grid = FM.run_grid()
        self.assertEqual(grid["data_sha256"],
                         PANEL.FINITE_MAP_DATA_SHA256)
        self.assertEqual(grid["domain_size"], 2952)

    def test_first_count_cell_in_the_record(self):
        anchor = RECORD["finite_map_record"]
        self.assertTrue(anchor["hash_matches"])
        self.assertEqual(anchor["data_sha256_recomputed"],
                         PANEL.FINITE_MAP_DATA_SHA256)
        self.assertEqual(anchor["witness_cell_state"], FM.PASS)
        self.assertEqual(anchor["witness_cell_formulas_checked"], 2853)
        self.assertEqual(anchor["witness_cell_programs_run"], 12945)
        self.assertEqual(anchor["witness_cell_steps_used"], 21669)


class PanelRecordTest(unittest.TestCase):

    def test_universe_and_composition(self):
        self.assertEqual(RECORD["universe_size"], 2952)
        self.assertEqual(RECORD["behaviour_ids_distinct"], 2952)
        self.assertEqual(RECORD["satisfiable"], 2853)
        self.assertEqual(RECORD["unsatisfiable"], 99)

    def test_counts_are_the_2_dated_counts(self):
        counts = RECORD["counts"]
        self.assertEqual(len(counts), 2)
        self.assertEqual(counts[0]["date"], "2026-11-23")
        self.assertEqual(counts[0]["witnessed"], 2952)
        self.assertEqual(counts[1]["date"], RECOUNT_DATE)
        self.assertEqual(counts[1]["witnessed"], 2952)

    def test_no_count_exceeds_the_universe(self):
        for count in RECORD["counts"]:
            self.assertGreaterEqual(count["witnessed"], 0)
            self.assertLessEqual(count["witnessed"],
                                 RECORD["universe_size"])

    def test_gap_is_universe_minus_latest_witnessed(self):
        self.assertEqual(
            RECORD["gap"],
            RECORD["universe_size"] - RECORD["counts"][-1]["witnessed"])
        self.assertEqual(RECORD["gap"], 0)

    def test_record_hash_follows_the_canonical_rule(self):
        body = {key: value for key, value in RECORD.items()
                if key != "data_sha256"}
        canonical = json.dumps(body, sort_keys=True, default=str)
        self.assertEqual(
            RECORD["data_sha256"],
            hashlib.sha256(canonical.encode("utf-8")).hexdigest())


class PanelFigureTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.svg = PANEL.render_svg(RECORD)

    def test_figure_is_well_formed_xml(self):
        root = ET.fromstring(self.svg)
        self.assertTrue(root.tag.endswith("svg"))

    def test_figure_carries_its_scope_on_its_face(self):
        self.assertIn("teaching universe", self.svg)
        self.assertIn("not the", self.svg)
        self.assertIn("permitted set", self.svg)
        self.assertIn("U0-1.0", self.svg)

    def test_figure_carries_the_counts_and_the_gap(self):
        self.assertIn("2,952", self.svg)
        self.assertIn("2026-11-23", self.svg)
        self.assertIn(RECOUNT_DATE, self.svg)
        self.assertIn("Gap at the latest count: 0", self.svg)
        self.assertIn("2,853 satisfiable", self.svg)
        self.assertIn("99 unsatisfiable", self.svg)

    def test_figure_carries_the_record_hash(self):
        self.assertIn(RECORD["data_sha256"], self.svg)

    def test_figure_borrows_no_other_denominator(self):
        self.assertNotIn("651,086,719", self.svg)
        self.assertNotIn("208,556,359", self.svg)
        self.assertNotIn("3,393,230", self.svg)
        self.assertNotIn("651086719", self.svg)

    def test_figure_names_the_ceiling_as_counted(self):
        self.assertIn("enumerated completely", self.svg)
        self.assertIn("solid because", self.svg)


if __name__ == "__main__":
    unittest.main()
