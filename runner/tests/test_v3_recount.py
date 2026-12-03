"""Pins for the version 3 recount of 2026-12-02.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The recount lane of the version 3 plan counted the tree at commit
f15f9c22b0, the head of main carrying the recount supposition, by
the estimator rule of runner/ops/version4.py: the whole tree, the
run log file on its own, and everything else as the difference.
The run record is
docs/infrastructure-documents/project/version-3-recount-run-2026-12-02.md
and the supposition that preceded the count is
docs/infrastructure-documents/project/version-3-recount-supposition-2026-12-02.md.

These tests pin the arithmetic of that record: the split, the
share against the standing limit, the gap, the distance to the
95 percent mark, and the honest scoring of the supposition band.
A pin here is a record pin, not a recount: the count itself was
taken once, at the head named, by the measure named in the
record.
"""

import unittest

WHOLE_TREE = 38_207_078
RUN_LOG = 21_310_773
EVERYTHING_ELSE = 16_896_305
STANDING_LIMIT = 17_943_534
LAST_COUNT_EVERYTHING_ELSE = 16_080_421
NINETY_FIVE_MARK = 17_046_357
BAND_LOW = 16_980_000
BAND_HIGH = 17_772_000


class TestV3RecountArithmetic(unittest.TestCase):
    def test_split_adds_up(self):
        self.assertEqual(RUN_LOG + EVERYTHING_ELSE, WHOLE_TREE)

    def test_gap_is_limit_minus_counted(self):
        self.assertEqual(STANDING_LIMIT - EVERYTHING_ELSE, 1_047_229)

    def test_share_rounds_to_one_decimal(self):
        share = round(100.0 * EVERYTHING_ELSE / STANDING_LIMIT, 1)
        self.assertEqual(share, 94.2)

    def test_ninety_five_mark_is_five_percent_short_of_limit(self):
        self.assertEqual(round(0.95 * STANDING_LIMIT), NINETY_FIVE_MARK)

    def test_distance_to_ninety_five_mark(self):
        self.assertEqual(NINETY_FIVE_MARK - EVERYTHING_ELSE, 150_052)

    def test_growth_since_last_count(self):
        self.assertEqual(
            EVERYTHING_ELSE - LAST_COUNT_EVERYTHING_ELSE, 815_884)

    def test_count_falls_below_supposition_band(self):
        # The record scores supposition 1 as a miss, by 83,695.
        self.assertLess(EVERYTHING_ELSE, BAND_LOW)
        self.assertEqual(BAND_LOW - EVERYTHING_ELSE, 83_695)

    def test_count_below_band_high(self):
        self.assertLess(EVERYTHING_ELSE, BAND_HIGH)

    def test_whole_tree_above_prior_measure(self):
        # Supposition 2 of the recount supposition page.
        self.assertGreater(WHOLE_TREE, 38_192_840)

    def test_required_rate_to_dec_7_reads_yellow(self):
        # The gap over 5 days, against the plan gates: green at or
        # under 160,000 a day, yellow to 210,000, red above 220,000.
        required = (STANDING_LIMIT - EVERYTHING_ELSE) / 5
        self.assertGreater(required, 160_000)
        self.assertLessEqual(required, 210_000)


if __name__ == "__main__":
    unittest.main()
