"""Tests for the scorecard writer.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The design lives in
docs/infrastructure-documents/project/scorecard-design-2026-12-03.md.
These tests pin the deterministic substrate the design rests on:
the inputs schema, the epoch math, the STEADY and FRICTION header
rule with its sign off gate, the banned metric refusal, and the
rule that a discrepancy is shown as the conflict itself, both
figures standing, never an average.
"""
import copy
import unittest

from runner.tools import scorecard as SC


def clean_inputs(**overrides):
    inputs = {
        "cycle": {"number": 37, "closed_on": "2026-12-03"},
        "doing": {
            "cycles_run_total": 37,
            "cycles_run_today": None,
            "release_train": {
                "latest_shipped": "4.0.38.43",
                "assets": 13,
                "in_flight": "4.0.38.44",
                "burnt": ["4.0.38.16 (spent, never shipped)"],
            },
            "claims": {"reviewed": 46, "with_open_obstructions": 6},
            "relay": {"seats": 5, "state": "alive"},
        },
        "not_doing": {
            "premise": {"status": "UNKNOWN",
                        "obstructions": ["UNPINNED_DEPENDENCY"]},
            "active_obstructions": 6,
            "spank_ledger_24h": {"entries": 3,
                                 "failed_runs_dated_today": 3,
                                 "red_spank": False,
                                 "unresolved": 0},
            "discrepancies": [],
        },
        "cheap": {"gpu_pool_usd": 200,
                  "gpu_spent_usd": 19.82,
                  "fixed_infra_monthly_cap_usd": 20,
                  "cost_per_cycle_usd": None},
        "sources": {"cycles_run": "the research cycle log"},
    }
    for key, value in overrides.items():
        inputs[key] = value
    return inputs


def discrepancy(cycles=3, **overrides):
    entry = {"name": "version 3 secondary count",
             "values": [94.5, 94.2],
             "unit": "percent",
             "cycles_unreconciled": cycles}
    entry.update(overrides)
    return entry


class TestSchema(unittest.TestCase):
    def test_clean_inputs_build(self):
        card = SC.build_card(clean_inputs())
        self.assertEqual(card["cycle"], 37)
        self.assertEqual(card["header"], "STEADY")
        self.assertEqual(len(card["brags"]), 3)

    def test_missing_pillar_refused(self):
        inputs = clean_inputs()
        del inputs["cheap"]
        with self.assertRaises(SC.ScorecardError):
            SC.build_card(inputs)

    def test_missing_cycle_refused(self):
        inputs = clean_inputs()
        del inputs["cycle"]
        with self.assertRaises(SC.ScorecardError):
            SC.build_card(inputs)

    def test_bad_date_refused(self):
        inputs = clean_inputs()
        inputs["cycle"]["closed_on"] = "not a date"
        with self.assertRaises(SC.ScorecardError):
            SC.build_card(inputs)

    def test_date_before_high_frequency_epoch_refused(self):
        inputs = clean_inputs()
        inputs["cycle"]["closed_on"] = "2026-11-01"
        with self.assertRaises(SC.ScorecardError):
            SC.build_card(inputs)


class TestEpochMath(unittest.TestCase):
    def test_foundational_epoch_day_count(self):
        epochs = SC.compute_epochs("2026-12-03")
        # 11 October 2026 to 3 December 2026 is 53 elapsed days,
        # the count Argon's design carries.
        self.assertEqual(epochs["foundational"]["days_elapsed"], 53)
        self.assertEqual(epochs["foundational"]["start"], "2026-10-11")

    def test_high_frequency_epoch_opens_at_day_one(self):
        epochs = SC.compute_epochs("2026-12-03")
        self.assertEqual(epochs["high_frequency"]["day"], 1)
        self.assertEqual(epochs["high_frequency"]["start"], "2026-12-03")

    def test_high_frequency_epoch_advances(self):
        epochs = SC.compute_epochs("2026-12-10")
        self.assertEqual(epochs["high_frequency"]["day"], 8)


class TestBannedMetrics(unittest.TestCase):
    def test_lines_of_code_refused(self):
        inputs = clean_inputs()
        inputs["doing"]["lines_of_code"] = 1700000
        with self.assertRaises(SC.ScorecardError):
            SC.build_card(inputs)

    def test_commit_count_refused(self):
        inputs = clean_inputs()
        inputs["cheap"]["commit_count"] = 7430
        with self.assertRaises(SC.ScorecardError):
            SC.build_card(inputs)

    def test_percent_to_solution_refused(self):
        inputs = clean_inputs()
        inputs["not_doing"]["percent_to_pnp_solution"] = 94.5
        with self.assertRaises(SC.ScorecardError):
            SC.build_card(inputs)

    def test_banned_key_nested_deep_refused(self):
        inputs = clean_inputs()
        inputs["doing"]["release_train"]["loc"] = 12
        with self.assertRaises(SC.ScorecardError):
            SC.build_card(inputs)

    def test_banned_key_in_a_list_refused(self):
        inputs = clean_inputs()
        inputs["doing"]["extra"] = [{"commits": 5}]
        with self.assertRaises(SC.ScorecardError):
            SC.build_card(inputs)


class TestFrictionRule(unittest.TestCase):
    def test_red_spank_flips_header(self):
        inputs = clean_inputs()
        inputs["not_doing"]["spank_ledger_24h"]["red_spank"] = True
        card = SC.build_card(inputs)
        self.assertEqual(card["header"], "FRICTION")
        self.assertTrue(card["friction_reasons"])

    def test_old_discrepancy_flips_header(self):
        inputs = clean_inputs()
        inputs["not_doing"]["discrepancies"] = [discrepancy(cycles=7)]
        card = SC.build_card(inputs)
        self.assertEqual(card["header"], "FRICTION")

    def test_young_discrepancy_holds_steady(self):
        inputs = clean_inputs()
        inputs["not_doing"]["discrepancies"] = [discrepancy(cycles=6)]
        card = SC.build_card(inputs)
        self.assertEqual(card["header"], "STEADY")

    def test_signoff_clears_friction(self):
        inputs = clean_inputs()
        inputs["not_doing"]["spank_ledger_24h"]["red_spank"] = True
        inputs["argon_signoff"] = {"by": "Argon",
                                   "date": "2026-12-03",
                                   "note": "reviewed and cleared"}
        card = SC.build_card(inputs)
        self.assertEqual(card["header"], "STEADY")
        self.assertTrue(card["friction_cleared_by_signoff"])
        self.assertTrue(card["friction_reasons"])

    def test_requested_steady_without_signoff_refused(self):
        inputs = clean_inputs()
        inputs["not_doing"]["spank_ledger_24h"]["red_spank"] = True
        inputs["requested_header"] = "STEADY"
        with self.assertRaises(SC.ScorecardError):
            SC.build_card(inputs)

    def test_requested_steady_when_steady_is_fine(self):
        inputs = clean_inputs()
        inputs["requested_header"] = "STEADY"
        card = SC.build_card(inputs)
        self.assertEqual(card["header"], "STEADY")


class TestDiscrepancyDisplay(unittest.TestCase):
    def test_single_value_refused(self):
        inputs = clean_inputs()
        entry = discrepancy()
        del entry["values"]
        entry["value"] = 94.5
        inputs["not_doing"]["discrepancies"] = [entry]
        with self.assertRaises(SC.ScorecardError):
            SC.build_card(inputs)

    def test_average_refused(self):
        inputs = clean_inputs()
        entry = discrepancy()
        entry["average"] = 94.35
        inputs["not_doing"]["discrepancies"] = [entry]
        with self.assertRaises(SC.ScorecardError):
            SC.build_card(inputs)

    def test_one_figure_only_refused(self):
        inputs = clean_inputs()
        inputs["not_doing"]["discrepancies"] = [
            discrepancy(values=[94.5])]
        with self.assertRaises(SC.ScorecardError):
            SC.build_card(inputs)

    def test_both_figures_render_and_no_average(self):
        inputs = clean_inputs()
        inputs["not_doing"]["discrepancies"] = [discrepancy(cycles=29)]
        card = SC.build_card(inputs)
        digest = SC.render_digest(card)
        self.assertIn("94.5 against 94.2", digest)
        self.assertIn("UNRECONCILED", digest)
        self.assertNotIn("94.35", digest)
        brag2 = card["brags"][1]
        self.assertIn("94.5 against 94.2", brag2)


class TestRendering(unittest.TestCase):
    def test_unmeasured_metric_renders_unmeasured(self):
        card = SC.build_card(clean_inputs())
        digest = SC.render_digest(card)
        self.assertIn("unmeasured", digest)

    def test_digest_carries_header_and_brags(self):
        card = SC.build_card(clean_inputs())
        digest = SC.render_digest(card)
        self.assertIn("Header: STEADY", digest)
        for brag in card["brags"]:
            self.assertIn(brag, digest)

    def test_brag_figures_come_from_the_inputs(self):
        card = SC.build_card(clean_inputs())
        self.assertIn("37 research cycles", card["brags"][0])
        self.assertIn("4.0.38.43", card["brags"][0])
        self.assertIn("about 20 dollars", card["brags"][2])
        self.assertIn("200 dollars", card["brags"][2])

    def test_card_records_the_stamp(self):
        card = SC.build_card(clean_inputs())
        self.assertEqual(card["stamp"], SC.AGENT_STAMP)


if __name__ == "__main__":
    unittest.main()
