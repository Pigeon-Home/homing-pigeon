#!/usr/bin/env python3
"""The GPU Playground Argon research record of 2026-12-02 exists on
main and keeps its honest figures pinned: the proof verdict, the
certificate stage count, the frontier mismatch, the ratchet figure,
the final standing figure, and the money."""
import os
import unittest

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

DOC = os.path.join(
    REPO, "docs", "infrastructure-documents", "project",
    "gpu-playground-argon-research-2026-12-02.md")


class GpuPlaygroundArgonResearchDocTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with open(DOC, encoding="utf-8") as fh:
            cls.text = fh.read()

    def test_doc_exists(self):
        self.assertTrue(os.path.exists(DOC))

    def test_proof_verdict_is_stated_not_proved(self):
        # The record's standing fact: the corpus result is not a proof.
        self.assertIn("B(9) = 46 is not proved", self.text)

    def test_certificate_stage_figures(self):
        self.assertIn("27,507 solved and 141 unsolved", self.text)
        self.assertIn("27,507 verified, 0 invalid", self.text)
        self.assertIn("mean predicted distance 19.987", self.text)

    def test_frontier_mismatch_is_recorded_honestly(self):
        # The K=32 frontier run did NOT match the certificates at
        # full scale, and the record says so with both counts.
        self.assertIn("27,493 solved against 27,507", self.text)
        self.assertIn("93 are unsolved in both", self.text)

    def test_ratchet_figure(self):
        self.assertIn("27,555 of 27,648 solved, 99.7 percent", self.text)
        self.assertIn("with 93 unsolved", self.text)

    def test_final_standing_figure(self):
        # After the siege on the 93, replay verified on the full set.
        self.assertIn("27,648 of 27,648 solved, 100.0 percent", self.text)
        self.assertIn("27,648 verified, 0 invalid, 0 unsolved", self.text)

    def test_money_figures(self):
        self.assertIn("about $0.35", self.text)
        self.assertIn("about $41.80", self.text)
        self.assertIn("$10.08 per day", self.text)

    def test_four_proof_gaps_are_named(self):
        for marker in ("Certificates.", "An exact solver for the holdouts.",
                       "The bound gap between 44 and 46.",
                       "The reduction lemma."):
            self.assertIn(marker, self.text)


if __name__ == "__main__":
    unittest.main(verbosity=2)
