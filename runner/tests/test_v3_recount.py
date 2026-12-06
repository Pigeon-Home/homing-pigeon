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




# Pins for the second recount, 2026-12-03 (cycle 8). Argon review
# directed that this module pin every snapshot rather than a new
# file per snapshot. The run record is
# docs/infrastructure-documents/project/version-3-recount-2-run-2026-12-03.md
# and its supposition is
# docs/infrastructure-documents/project/version-3-recount-2-supposition-2026-12-03.md.

WHOLE_TREE_2 = 38_267_608
RUN_LOG_2 = 21_310_773
EVERYTHING_ELSE_2 = 16_956_835
BAND_LOW_2 = 16_940_000
BAND_HIGH_2 = 17_060_000


class TestV3Recount2Arithmetic(unittest.TestCase):
    def test_split_adds_up(self):
        self.assertEqual(RUN_LOG_2 + EVERYTHING_ELSE_2, WHOLE_TREE_2)

    def test_gap_is_limit_minus_counted(self):
        self.assertEqual(STANDING_LIMIT - EVERYTHING_ELSE_2, 986_699)

    def test_share_rounds_to_one_decimal(self):
        share = round(100.0 * EVERYTHING_ELSE_2 / STANDING_LIMIT, 1)
        self.assertEqual(share, 94.5)

    def test_distance_to_ninety_five_mark(self):
        self.assertEqual(NINETY_FIVE_MARK - EVERYTHING_ELSE_2, 89_522)

    def test_ninety_five_mark_not_locked(self):
        self.assertLess(EVERYTHING_ELSE_2, NINETY_FIVE_MARK)

    def test_count_inside_supposition_band(self):
        self.assertGreaterEqual(EVERYTHING_ELSE_2, BAND_LOW_2)
        self.assertLessEqual(EVERYTHING_ELSE_2, BAND_HIGH_2)
        self.assertEqual(EVERYTHING_ELSE_2 - BAND_LOW_2, 16_835)

    def test_growth_since_first_recount(self):
        self.assertEqual(EVERYTHING_ELSE_2 - EVERYTHING_ELSE, 60_530)

    def test_growth_since_last_count(self):
        self.assertEqual(
            EVERYTHING_ELSE_2 - LAST_COUNT_EVERYTHING_ELSE, 876_414)

    def test_run_log_unchanged(self):
        self.assertEqual(RUN_LOG_2, RUN_LOG)

    def test_whole_tree_above_first_recount(self):
        self.assertGreater(WHOLE_TREE_2, WHOLE_TREE)

    def test_required_rate_to_dec_7_reads_red(self):
        # The gap over the 4 days left, against the plan gates:
        # red above 220,000 a day.
        required = (STANDING_LIMIT - EVERYTHING_ELSE_2) / 4
        self.assertGreater(required, 220_000)
        self.assertAlmostEqual(required, 246_675, delta=1)

class TestV3RecountResolution(unittest.TestCase):
    """Pins for the resolution of the 94.5 against 94.2 discrepancy.

    The resolution record is
    docs/infrastructure-documents/project/version-3-recount-resolution-2026-12-03.md.
    On 2026-12-03 an independent remeasure in 2 clean clones, 1 at
    each counted head, reproduced both recounts to the token. The
    split is growth between the heads, not an error in either count:
    everything else grew by 60,530, the run log did not move, and
    60,530 against the standing limit is the whole 0.3 split at one
    decimal. The governing figure is the later count, stated with
    its head: 94.5 percent (at be1c19efc, cycle 8).
    """

    def test_both_splits_add_up(self):
        self.assertEqual(RUN_LOG + EVERYTHING_ELSE, WHOLE_TREE)
        self.assertEqual(RUN_LOG_2 + EVERYTHING_ELSE_2, WHOLE_TREE_2)

    def test_run_log_identical_at_both_heads(self):
        self.assertEqual(RUN_LOG_2, RUN_LOG)

    def test_delta_is_the_whole_growth(self):
        self.assertEqual(EVERYTHING_ELSE_2 - EVERYTHING_ELSE, 60_530)
        self.assertEqual(WHOLE_TREE_2 - WHOLE_TREE, 60_530)

    def test_unrounded_shares_round_to_the_2_stated_figures(self):
        share_1 = 100.0 * EVERYTHING_ELSE / STANDING_LIMIT
        share_2 = 100.0 * EVERYTHING_ELSE_2 / STANDING_LIMIT
        self.assertAlmostEqual(share_1, 94.1638, delta=0.001)
        self.assertAlmostEqual(share_2, 94.5011, delta=0.001)
        self.assertEqual(round(share_1, 1), 94.2)
        self.assertEqual(round(share_2, 1), 94.5)

    def test_delta_share_is_the_split(self):
        delta_share = 100.0 * 60_530 / STANDING_LIMIT
        self.assertAlmostEqual(delta_share, 0.337, delta=0.001)
        share_1 = round(100.0 * EVERYTHING_ELSE / STANDING_LIMIT, 1)
        share_2 = round(100.0 * EVERYTHING_ELSE_2 / STANDING_LIMIT, 1)
        self.assertAlmostEqual(share_2 - share_1, 0.3, delta=0.05)

    def test_gaps_differ_by_the_delta(self):
        gap_1 = STANDING_LIMIT - EVERYTHING_ELSE
        gap_2 = STANDING_LIMIT - EVERYTHING_ELSE_2
        self.assertEqual(gap_1 - gap_2, 60_530)

    def test_later_count_governs(self):
        # The later head counted more of the line on every figure.
        self.assertGreater(EVERYTHING_ELSE_2, EVERYTHING_ELSE)
        self.assertGreater(WHOLE_TREE_2, WHOLE_TREE)


# Pins for the third recount, 2026-12-04 (cycle 45). The run
# record is
# docs/infrastructure-documents/project/version-3-recount-3-run-2026-12-04.md
# and its supposition is
# docs/infrastructure-documents/project/version-3-recount-3-supposition-2026-12-04.md.
# The counted head is 092074576f, the head carrying the
# supposition itself.

WHOLE_TREE_3 = 38_566_200
RUN_LOG_3 = 21_310_773
EVERYTHING_ELSE_3 = 17_255_427
BAND_LOW_3 = 17_030_000
BAND_HIGH_3 = 17_330_000


class TestV3Recount3Arithmetic(unittest.TestCase):
    def test_split_adds_up(self):
        self.assertEqual(RUN_LOG_3 + EVERYTHING_ELSE_3, WHOLE_TREE_3)

    def test_gap_is_limit_minus_counted(self):
        self.assertEqual(STANDING_LIMIT - EVERYTHING_ELSE_3, 688_107)

    def test_share_rounds_to_one_decimal(self):
        share = round(100.0 * EVERYTHING_ELSE_3 / STANDING_LIMIT, 1)
        self.assertEqual(share, 96.2)

    def test_ninety_five_mark_locked(self):
        self.assertGreaterEqual(EVERYTHING_ELSE_3, NINETY_FIVE_MARK)
        self.assertEqual(EVERYTHING_ELSE_3 - NINETY_FIVE_MARK, 209_070)

    def test_count_inside_supposition_band(self):
        self.assertGreaterEqual(EVERYTHING_ELSE_3, BAND_LOW_3)
        self.assertLessEqual(EVERYTHING_ELSE_3, BAND_HIGH_3)
        self.assertEqual(BAND_HIGH_3 - EVERYTHING_ELSE_3, 74_573)

    def test_growth_since_second_recount(self):
        self.assertEqual(EVERYTHING_ELSE_3 - EVERYTHING_ELSE_2, 298_592)

    def test_growth_since_last_count(self):
        self.assertEqual(
            EVERYTHING_ELSE_3 - LAST_COUNT_EVERYTHING_ELSE, 1_175_006)

    def test_run_log_unchanged(self):
        self.assertEqual(RUN_LOG_3, RUN_LOG_2)

    def test_whole_tree_above_second_recount(self):
        self.assertGreater(WHOLE_TREE_3, WHOLE_TREE_2)

    def test_required_rate_to_dec_7_reads_red(self):
        # The gap over the 3 days left, against the plan gates:
        # red above 220,000 a day.
        required = (STANDING_LIMIT - EVERYTHING_ELSE_3) / 3
        self.assertGreater(required, 220_000)
        self.assertAlmostEqual(required, 229_369, delta=1)


# Pins for the fourth recount, 2026-12-05 (cycle 124). The run
# record is
# docs/infrastructure-documents/project/version-3-recount-4-run-2026-12-05.md
# and its supposition is
# docs/infrastructure-documents/project/version-3-recount-4-supposition-2026-12-05.md.
# The counted head is 845d7e59d, the head carrying the
# supposition itself.

WHOLE_TREE_4 = 44_114_602
RUN_LOG_4 = 26_230_636
EVERYTHING_ELSE_4 = 17_883_966
BAND_LOW_4 = 17_430_000
BAND_HIGH_4 = 17_750_000


class TestV3Recount4Arithmetic(unittest.TestCase):
    def test_split_adds_up(self):
        self.assertEqual(RUN_LOG_4 + EVERYTHING_ELSE_4, WHOLE_TREE_4)

    def test_gap_is_limit_minus_counted(self):
        self.assertEqual(STANDING_LIMIT - EVERYTHING_ELSE_4, 59_568)

    def test_share_rounds_to_one_decimal(self):
        share = round(100.0 * EVERYTHING_ELSE_4 / STANDING_LIMIT, 1)
        self.assertEqual(share, 99.7)

    def test_ninety_five_mark_passed(self):
        self.assertGreaterEqual(EVERYTHING_ELSE_4, NINETY_FIVE_MARK)
        self.assertEqual(EVERYTHING_ELSE_4 - NINETY_FIVE_MARK, 837_609)

    def test_hundred_percent_not_reached(self):
        self.assertLess(EVERYTHING_ELSE_4, STANDING_LIMIT)

    def test_count_above_supposition_band(self):
        # Supposition point 1 missed high, by 133,966.
        self.assertGreater(EVERYTHING_ELSE_4, BAND_HIGH_4)
        self.assertEqual(EVERYTHING_ELSE_4 - BAND_HIGH_4, 133_966)

    def test_growth_since_third_recount(self):
        self.assertEqual(EVERYTHING_ELSE_4 - EVERYTHING_ELSE_3, 628_539)

    def test_growth_since_last_count(self):
        self.assertEqual(
            EVERYTHING_ELSE_4 - LAST_COUNT_EVERYTHING_ELSE, 1_803_545)

    def test_run_log_grew(self):
        # Supposition point 2 held: the run log absorbed most of
        # the whole tree rise since the third recount.
        self.assertGreater(RUN_LOG_4, RUN_LOG_3)
        self.assertEqual(RUN_LOG_4 - RUN_LOG_3, 4_919_863)

    def test_whole_tree_growth_split(self):
        whole_growth = WHOLE_TREE_4 - WHOLE_TREE_3
        self.assertEqual(whole_growth, 5_548_402)
        self.assertEqual(
            (RUN_LOG_4 - RUN_LOG_3)
            + (EVERYTHING_ELSE_4 - EVERYTHING_ELSE_3),
            whole_growth)

    def test_required_rate_to_dec_7_reads_green(self):
        # The gap over the 1.3 days left, against the plan gates:
        # green at or under 160,000 a day.
        required = (STANDING_LIMIT - EVERYTHING_ELSE_4) / 1.3
        self.assertLessEqual(required, 160_000)
        self.assertAlmostEqual(required, 45_822, delta=1)


# Pins for the fifth recount, 2026-12-05 (cycle 125). The run
# record is
# docs/infrastructure-documents/project/version-3-recount-5-run-2026-12-05.md
# and its supposition is
# docs/infrastructure-documents/project/version-3-recount-5-supposition-2026-12-05.md.
# The counted head is 586c2af3a, the head carrying the
# supposition itself.

WHOLE_TREE_5 = 44_126_605
RUN_LOG_5 = 26_230_636
EVERYTHING_ELSE_5 = 17_895_969
BAND_LOW_5 = 17_885_000
BAND_HIGH_5 = 17_940_000


class TestV3Recount5Arithmetic(unittest.TestCase):
    def test_split_adds_up(self):
        self.assertEqual(RUN_LOG_5 + EVERYTHING_ELSE_5, WHOLE_TREE_5)

    def test_gap_is_limit_minus_counted(self):
        self.assertEqual(STANDING_LIMIT - EVERYTHING_ELSE_5, 47_565)

    def test_share_rounds_to_one_decimal(self):
        share = round(100.0 * EVERYTHING_ELSE_5 / STANDING_LIMIT, 1)
        self.assertEqual(share, 99.7)

    def test_ninety_five_mark_passed(self):
        self.assertGreaterEqual(EVERYTHING_ELSE_5, NINETY_FIVE_MARK)
        self.assertEqual(EVERYTHING_ELSE_5 - NINETY_FIVE_MARK, 849_612)

    def test_hundred_percent_not_reached(self):
        self.assertLess(EVERYTHING_ELSE_5, STANDING_LIMIT)

    def test_count_inside_supposition_band(self):
        self.assertGreaterEqual(EVERYTHING_ELSE_5, BAND_LOW_5)
        self.assertLessEqual(EVERYTHING_ELSE_5, BAND_HIGH_5)

    def test_growth_since_fourth_recount(self):
        self.assertEqual(EVERYTHING_ELSE_5 - EVERYTHING_ELSE_4, 12_003)

    def test_run_log_unchanged(self):
        self.assertEqual(RUN_LOG_5, RUN_LOG_4)


# Pins for the sixth recount, 2026-12-05 (cycle 126). The run
# record is
# docs/infrastructure-documents/project/version-3-recount-6-run-2026-12-05.md
# and its supposition is
# docs/infrastructure-documents/project/version-3-recount-6-supposition-2026-12-05.md.
# The counted head is bb0e4278c, the head carrying the
# supposition itself.

WHOLE_TREE_6 = 44_135_791
RUN_LOG_6 = 26_230_636
EVERYTHING_ELSE_6 = 17_905_155
BAND_LOW_6 = 17_900_000
BAND_HIGH_6 = 17_940_000


class TestV3Recount6Arithmetic(unittest.TestCase):
    def test_split_adds_up(self):
        self.assertEqual(RUN_LOG_6 + EVERYTHING_ELSE_6, WHOLE_TREE_6)

    def test_gap_is_limit_minus_counted(self):
        self.assertEqual(STANDING_LIMIT - EVERYTHING_ELSE_6, 38_379)

    def test_share_rounds_to_one_decimal(self):
        share = round(100.0 * EVERYTHING_ELSE_6 / STANDING_LIMIT, 1)
        self.assertEqual(share, 99.8)

    def test_ninety_five_mark_passed(self):
        self.assertGreaterEqual(EVERYTHING_ELSE_6, NINETY_FIVE_MARK)
        self.assertEqual(EVERYTHING_ELSE_6 - NINETY_FIVE_MARK, 858_798)

    def test_hundred_percent_not_reached(self):
        self.assertLess(EVERYTHING_ELSE_6, STANDING_LIMIT)

    def test_count_inside_supposition_band(self):
        self.assertGreaterEqual(EVERYTHING_ELSE_6, BAND_LOW_6)
        self.assertLessEqual(EVERYTHING_ELSE_6, BAND_HIGH_6)
        self.assertEqual(EVERYTHING_ELSE_6 - BAND_LOW_6, 5_155)

    def test_growth_since_fifth_recount(self):
        self.assertEqual(EVERYTHING_ELSE_6 - EVERYTHING_ELSE_5, 9_186)

    def test_run_log_unchanged(self):
        self.assertEqual(RUN_LOG_6, RUN_LOG_5)

    def test_required_rate_to_dec_7_reads_green(self):
        # The gap over the about 1.3 days left, against the plan
        # gates: green at or under 160,000 a day.
        required = (STANDING_LIMIT - EVERYTHING_ELSE_6) / 1.3
        self.assertLessEqual(required, 160_000)
        self.assertAlmostEqual(required, 29_522, delta=1)



# Pins for the seventh recount, 2026-12-05 (cycle 129). The run
# record is
# docs/infrastructure-documents/project/version-3-recount-7-run-2026-12-05.md
# and its supposition is
# docs/infrastructure-documents/project/version-3-recount-7-supposition-2026-12-05.md.
# The counted head is 1fdb87d9f, the head carrying the
# supposition itself.

WHOLE_TREE_7 = 44_149_488
RUN_LOG_7 = 26_230_636
EVERYTHING_ELSE_7 = 17_918_852
BAND_LOW_7 = 17_915_000
BAND_HIGH_7 = 17_975_000


class TestV3Recount7Arithmetic(unittest.TestCase):
    def test_split_adds_up(self):
        self.assertEqual(RUN_LOG_7 + EVERYTHING_ELSE_7, WHOLE_TREE_7)

    def test_gap_is_limit_minus_counted(self):
        self.assertEqual(STANDING_LIMIT - EVERYTHING_ELSE_7, 24_682)

    def test_share_rounds_to_one_decimal(self):
        share = round(100.0 * EVERYTHING_ELSE_7 / STANDING_LIMIT, 1)
        self.assertEqual(share, 99.9)

    def test_ninety_five_mark_passed(self):
        self.assertGreaterEqual(EVERYTHING_ELSE_7, NINETY_FIVE_MARK)
        self.assertEqual(EVERYTHING_ELSE_7 - NINETY_FIVE_MARK, 872_495)

    def test_hundred_percent_not_reached(self):
        self.assertLess(EVERYTHING_ELSE_7, STANDING_LIMIT)

    def test_count_inside_supposition_band(self):
        self.assertGreaterEqual(EVERYTHING_ELSE_7, BAND_LOW_7)
        self.assertLessEqual(EVERYTHING_ELSE_7, BAND_HIGH_7)
        self.assertEqual(EVERYTHING_ELSE_7 - BAND_LOW_7, 3_852)

    def test_growth_since_sixth_recount(self):
        self.assertEqual(EVERYTHING_ELSE_7 - EVERYTHING_ELSE_6, 13_697)

    def test_run_log_unchanged(self):
        self.assertEqual(RUN_LOG_7, RUN_LOG_6)

    def test_required_rate_to_dec_7_reads_green(self):
        # The gap over the about 1.3 days left, against the plan
        # gates: green at or under 160,000 a day.
        required = (STANDING_LIMIT - EVERYTHING_ELSE_7) / 1.3
        self.assertLessEqual(required, 160_000)
        self.assertAlmostEqual(required, 18_986, delta=1)

if __name__ == "__main__":
    unittest.main()


# Pins for the eighth recount, 2026-12-05 (cycle 131, completing
# the closing landing cycle 130 left open). The run record is
# docs/infrastructure-documents/project/version-3-recount-8-run-2026-12-05.md
# and its supposition is
# docs/infrastructure-documents/project/version-3-recount-8-supposition-2026-12-05.md.
# The counted head is 6f14d64e4, the head carrying the
# supposition itself.

WHOLE_TREE_8 = 44_153_888
RUN_LOG_8 = 26_230_636
EVERYTHING_ELSE_8 = 17_923_252
BAND_LOW_8 = 17_925_000
BAND_HIGH_8 = 17_955_000


class TestV3Recount8Arithmetic(unittest.TestCase):
    def test_split_adds_up(self):
        self.assertEqual(RUN_LOG_8 + EVERYTHING_ELSE_8, WHOLE_TREE_8)

    def test_gap_is_limit_minus_counted(self):
        self.assertEqual(STANDING_LIMIT - EVERYTHING_ELSE_8, 20_282)

    def test_share_rounds_to_one_decimal(self):
        share = round(100.0 * EVERYTHING_ELSE_8 / STANDING_LIMIT, 1)
        self.assertEqual(share, 99.9)

    def test_ninety_five_mark_passed(self):
        self.assertGreaterEqual(EVERYTHING_ELSE_8, NINETY_FIVE_MARK)
        self.assertEqual(EVERYTHING_ELSE_8 - NINETY_FIVE_MARK, 876_895)

    def test_hundred_percent_not_reached(self):
        self.assertLess(EVERYTHING_ELSE_8, STANDING_LIMIT)

    def test_count_below_supposition_band(self):
        self.assertLess(EVERYTHING_ELSE_8, BAND_LOW_8)
        self.assertEqual(BAND_LOW_8 - EVERYTHING_ELSE_8, 1_748)

    def test_growth_since_seventh_recount(self):
        self.assertEqual(EVERYTHING_ELSE_8 - EVERYTHING_ELSE_7, 4_400)

    def test_run_log_unchanged(self):
        self.assertEqual(RUN_LOG_8, RUN_LOG_7)

    def test_required_rate_to_dec_7_reads_green(self):
        # The gap over the about 1.3 days left, against the plan
        # gates: green at or under 160,000 a day.
        required = (STANDING_LIMIT - EVERYTHING_ELSE_8) / 1.3
        self.assertLessEqual(required, 160_000)
        self.assertAlmostEqual(required, 15_602, delta=1)


# Pins for the ninth recount, the finish count, 2026-12-05.
# The run record is
# docs/infrastructure-documents/project/version-3-recount-9-run-2026-12-05.md.
# The counted head is 8ea39da1c, the head carrying the cycle 135
# hold verification. The count was executed by the main agent by
# the method of record under Gate 2 of the cycle 134 analytical
# hold, and the lock is claimed on it.

WHOLE_TREE_9 = 44_180_424
RUN_LOG_9 = 26_230_636
EVERYTHING_ELSE_9 = 17_949_788
CROSSING_MARGIN_9 = 6_254


class TestV3Recount9Arithmetic(unittest.TestCase):
    def test_split_adds_up(self):
        self.assertEqual(RUN_LOG_9 + EVERYTHING_ELSE_9, WHOLE_TREE_9)

    def test_limit_crossed_by_margin(self):
        self.assertEqual(EVERYTHING_ELSE_9 - STANDING_LIMIT,
                         CROSSING_MARGIN_9)

    def test_share_rounds_to_one_decimal(self):
        share = round(100.0 * EVERYTHING_ELSE_9 / STANDING_LIMIT, 1)
        self.assertEqual(share, 100.0)

    def test_ninety_five_mark_passed(self):
        self.assertGreaterEqual(EVERYTHING_ELSE_9, NINETY_FIVE_MARK)
        self.assertEqual(EVERYTHING_ELSE_9 - NINETY_FIVE_MARK, 903_431)

    def test_hundred_percent_reached(self):
        self.assertGreaterEqual(EVERYTHING_ELSE_9, STANDING_LIMIT)

    def test_growth_since_eighth_recount(self):
        self.assertEqual(EVERYTHING_ELSE_9 - EVERYTHING_ELSE_8, 26_536)

    def test_run_log_unchanged(self):
        self.assertEqual(RUN_LOG_9, RUN_LOG_8)
