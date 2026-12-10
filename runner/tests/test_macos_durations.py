# Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026
# Tests for runner/tools/macos_durations.json and the
# test-macos leg's --duration-table mode: the duration-
# balanced macOS split.
#
# The split this pins replaces the macOS leg's test-count
# split, whose shards balanced by number while their walls
# ran 583.7s, 905.7s and past the 20-minute wall (build
# 48448114517, 2026-12-09: shard 2 killed at 1,200.9s inside
# test_proof_content_rung_cap's boundary test, a test that
# had passed at 76.4s in the prior build, whose own shard 2
# finished 1,053.8s -- 146s under the wall). Counts hid the
# suite's shape on macOS the way they had on Windows before
# Q136: a few proof-content files carry most of the wall
# time and almost none of the tests. The table is estimated
# from the two builds' test-macos job logs by the same
# estimator that keeps the Windows table, each file keeping
# its largest estimate across the logs, and the leg packs
# from it under the same 720s budget against the same
# 20-minute wall. The packer itself is pinned in
# test_windows_durations.py; what is pinned here is the
# macOS table's shape, its heavy files' prices, and the
# workflow wiring.

import importlib.util
import os
import unittest

REPO = os.path.dirname(os.path.dirname(
    os.path.dirname(os.path.abspath(__file__))))


def _load(name, relpath):
    spec = importlib.util.spec_from_file_location(
        name, os.path.join(REPO, relpath))
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


wd = _load("windows_durations_for_macos",
           "runner/tools/windows_durations.py")
rtp = _load("run_tests_parallel_for_macos",
            "runner/tools/run_tests_parallel.py")

TABLE = os.path.join(REPO, "runner", "tools",
                     "macos_durations.json")
RUNG_CAP = "runner.tests.test_proof_content_rung_cap"


class MacosTableGuardTest(unittest.TestCase):
    def test_the_checked_in_table_passes_its_own_check(self):
        # Canonical form, the 720s budget and 20-minute
        # wall the check pins, every key a real test file,
        # and the table's own packing within budget.
        self.assertEqual(wd.check_table(REPO, TABLE), [])

    def test_the_table_describes_the_macos_leg(self):
        table = wd.load_table_file(TABLE)
        self.assertIn("macOS", table["raw"]["about"])
        self.assertIn("test-macos", table["raw"]["about"])

    def test_the_workflow_packs_from_the_checked_in_table(self):
        with open(os.path.join(REPO, ".github", "workflows",
                               "build.yml"),
                  encoding="utf-8") as fh:
            workflow = fh.read()
        block = workflow.split("  test-macos:", 1)[1]
        block = block.split("  test-windows:", 1)[0]
        self.assertIn("--duration-table "
                      "runner/tools/macos_durations.json", block)
        self.assertIn("--wall-clock 20", block)
        # The count split is what this replaces; the leg
        # must not quietly keep it beside the table.
        self.assertNotIn("--jobs", block)
        self.assertTrue(os.path.isfile(TABLE))

    def test_the_killed_boundary_module_keeps_its_green_price(self):
        # In the killed build the module's own shard
        # printed no durations block, so that log alone
        # prices it at a 4-test residual share (0.9s). The
        # green build measured its two slowest tests at
        # 76.405s and 71.317s, and the table keeps the
        # largest estimate across the logs: a price under
        # those two tests alone would let the packer
        # rebuild the shard that died.
        durations = wd.load_table_file(TABLE)["durations"]
        self.assertGreaterEqual(durations[RUNG_CAP], 140.0)
        self.assertGreaterEqual(
            durations["runner.tests.test_proof_content_cap"],
            100.0)
        self.assertGreaterEqual(
            durations["runner.tests.test_proof_content_rung500000"],
            100.0)

    def test_the_split_module_is_priced_as_one_module(self):
        # test_briefing_contradiction rides the leg as its
        # classes (runner/tools/split_modules.json); the
        # estimator hears its listed tests under class
        # names, and the table folds them back to the
        # module, whose classes take shares by test count
        # at pack time -- the shape the Windows table
        # carries for the same module.
        durations = wd.load_table_file(TABLE)["durations"]
        self.assertIn(
            "runner.tests.test_briefing_contradiction",
            durations)
        for name in durations:
            self.assertEqual(
                len(name.split(".")), 3,
                "%s is not a module name" % name)

    def test_the_runner_packs_the_boundary_module_from_the_table(self):
        durations = wd.load_table_file(TABLE)["durations"]
        shards, loads, budget = rtp.duration_shards(
            {RUNG_CAP: 4}, TABLE)
        self.assertEqual(shards, [[RUNG_CAP]])
        self.assertEqual(loads, [durations[RUNG_CAP]])
        self.assertEqual(budget, 720.0)


if __name__ == "__main__":
    unittest.main()
