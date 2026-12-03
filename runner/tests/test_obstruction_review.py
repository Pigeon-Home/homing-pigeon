"""Tests for the obstruction review checker.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The protocol lives in
docs/infrastructure-documents/project/obstruction-review-2026-12-02.md.
These tests pin each obstruction code the checker returns, the
clean record that returns none, and the worked shapes drawn
from the findings the outside readers brought to this project:
a finite control read toward a real machine, a true lemma
framed as new, a relayed argument quoted as verified, and a
plain sound verdict filed over an open obstruction.
"""
import json
import unittest
from pathlib import Path

from runner.tools import obstruction_review as OR

REPO_ROOT = Path(__file__).resolve().parents[2]
PROJECT_DOCS = REPO_ROOT / "docs" / "infrastructure-documents" / "project"
AS_STOOD_RECORDS = PROJECT_DOCS / "obstruction-review-chaitin-claims-as-stood-2026-12-02.json"
CORRECTED_RECORDS = PROJECT_DOCS / "obstruction-review-chaitin-claims-corrected-2026-12-02.json"
CHAITIN_PAGE = REPO_ROOT / "docs" / "archive" / "chaitin-lecture-notes.md"
GENERAL_ROWS_AS_FILED = PROJECT_DOCS / "obstruction-review-general-rows-claims-as-filed-2026-12-02.json"
GENERAL_ROWS_AFTER = PROJECT_DOCS / "obstruction-review-general-rows-claims-2026-12-02.json"


def clean_record(**overrides):
    record = {
        "statement": "The block construction encodes R_m with 2m clauses.",
        "scope_checked": "Construction built and projected for m = 1 to 7.",
        "touches_p_vs_np": False,
        "barriers_considered": [],
        "barrier_notes": {},
        "transfers_from_finite": False,
        "transfer_field": "",
        "prior_work_checked": True,
        "prior_work_sources": ["the project proof pages", "the published SAT representations literature"],
        "cold_reader_done": True,
        "cold_reader_note": "A stranger would ask for the clause count at m = 8.",
        "claim_author": "worker-a",
        "cold_reader_by": "worker-b",
        "unpinned_dependencies": [],
        "relayed_argument": False,
        "test_pinned": True,
        "verdict": "sound_with_notes",
    }
    record.update(overrides)
    return record


def pnp_record(**overrides):
    notes = {b: "considered; does not apply, reason recorded" for b in OR.BARRIERS}
    record = clean_record(
        statement="The finite map settles Candidate C.",
        touches_p_vs_np=True,
        barriers_considered=list(OR.BARRIERS),
        barrier_notes=notes,
    )
    record.update(overrides)
    return record


class CleanRecordTest(unittest.TestCase):
    def test_clean_record_has_no_obstructions(self):
        self.assertEqual(OR.audit_claim(clean_record()), [])

    def test_clean_pnp_record_has_no_obstructions(self):
        self.assertEqual(OR.audit_claim(pnp_record()), [])

    def test_non_pnp_claim_needs_no_barrier_pass(self):
        self.assertNotIn(OR.BARRIER_PASS_INCOMPLETE, OR.audit_claim(clean_record()))


class ScopeTest(unittest.TestCase):
    def test_missing_scope_is_flagged(self):
        self.assertIn(OR.NO_SCOPE, OR.audit_claim(clean_record(scope_checked="")))

    def test_whitespace_scope_is_flagged(self):
        self.assertIn(OR.NO_SCOPE, OR.audit_claim(clean_record(scope_checked="   ")))

    def test_missing_statement_is_flagged_alone(self):
        self.assertEqual(OR.audit_claim(clean_record(statement="")), [OR.STATEMENT_MISSING])


class BarrierPassTest(unittest.TestCase):
    def test_pnp_claim_with_no_barriers_is_flagged(self):
        codes = OR.audit_claim(clean_record(touches_p_vs_np=True))
        self.assertIn(OR.BARRIER_PASS_INCOMPLETE, codes)

    def test_each_missing_barrier_keeps_the_flag(self):
        for missing in OR.BARRIERS:
            considered = [b for b in OR.BARRIERS if b != missing]
            notes = {b: "reason recorded" for b in considered}
            codes = OR.audit_claim(pnp_record(barriers_considered=considered, barrier_notes=notes))
            self.assertIn(OR.BARRIER_PASS_INCOMPLETE, codes, missing)

    def test_barrier_without_a_note_is_flagged(self):
        notes = {b: "reason recorded" for b in OR.BARRIERS}
        notes["relativization"] = ""
        self.assertIn(OR.BARRIER_NOTE_MISSING, OR.audit_claim(pnp_record(barrier_notes=notes)))

    def test_unknown_barrier_names_do_not_complete_the_pass(self):
        codes = OR.audit_claim(pnp_record(barriers_considered=["luck"], barrier_notes={"luck": "x"}))
        self.assertIn(OR.BARRIER_PASS_INCOMPLETE, codes)


class TransferTest(unittest.TestCase):
    def test_finite_transfer_without_a_field_is_flagged(self):
        codes = OR.audit_claim(clean_record(transfers_from_finite=True, transfer_field=""))
        self.assertIn(OR.TRANSFER_WITHOUT_FIELD, codes)

    def test_finite_transfer_with_a_field_is_clean(self):
        codes = OR.audit_claim(clean_record(
            transfers_from_finite=True,
            transfer_field="No transfer is claimed; the finite result stands at its own scope."))
        self.assertNotIn(OR.TRANSFER_WITHOUT_FIELD, codes)

    def test_candidate_c_shape(self):
        # The U0 controls quoted as settling the real machine:
        # the exact shape the independent reader refused.
        record = clean_record(
            statement="The U0 controls settle Candidate C on the real interpreter.",
            scope_checked="U0 controls at n = 8, c = d = 1.",
            touches_p_vs_np=True,
            transfers_from_finite=True,
            transfer_field="",
            verdict="sound_with_obstruction")
        codes = OR.audit_claim(record)
        self.assertIn(OR.TRANSFER_WITHOUT_FIELD, codes)
        self.assertIn(OR.BARRIER_PASS_INCOMPLETE, codes)


class PriorWorkTest(unittest.TestCase):
    def test_unchecked_prior_work_is_flagged(self):
        self.assertIn(OR.PRIOR_WORK_UNCHECKED, OR.audit_claim(clean_record(prior_work_checked=False)))

    def test_gluing_lemma_shape(self):
        # A true statement framed as a project result with the
        # literature unchecked: the novelty obstruction.
        record = clean_record(
            statement="The gluing lemma is a new project result.",
            prior_work_checked=False, verdict="sound_with_obstruction")
        self.assertIn(OR.PRIOR_WORK_UNCHECKED, OR.audit_claim(record))


class ColdReaderTest(unittest.TestCase):
    def test_missing_cold_reader_pass_is_flagged(self):
        self.assertIn(OR.COLD_READER_MISSING, OR.audit_claim(clean_record(cold_reader_done=False)))

    def test_cold_reader_pass_without_a_note_is_flagged(self):
        self.assertIn(OR.COLD_READER_MISSING, OR.audit_claim(clean_record(cold_reader_note="")))


class VerdictTest(unittest.TestCase):
    def test_plain_sound_over_an_obstruction_is_overstated(self):
        codes = OR.audit_claim(clean_record(scope_checked="", verdict="sound"))
        self.assertIn(OR.VERDICT_OVERSTATED, codes)

    def test_sound_with_obstruction_is_accepted(self):
        codes = OR.audit_claim(clean_record(scope_checked="", verdict="sound_with_obstruction"))
        self.assertNotIn(OR.VERDICT_OVERSTATED, codes)
        self.assertIn(OR.NO_SCOPE, codes)

    def test_plain_sound_on_a_clean_record_is_accepted(self):
        self.assertEqual(OR.audit_claim(clean_record(verdict="sound")), [])


class ArgonPeerReviewTest(unittest.TestCase):
    """Pins from the Argon peer review of 2 December 2026."""

    def test_cold_reader_by_the_claim_author_is_not_isolated(self):
        codes = OR.audit_claim(clean_record(cold_reader_by="worker-a"))
        self.assertIn(OR.COLD_READER_NOT_ISOLATED, codes)

    def test_cold_reader_with_no_named_reader_is_not_isolated(self):
        codes = OR.audit_claim(clean_record(cold_reader_by=""))
        self.assertIn(OR.COLD_READER_NOT_ISOLATED, codes)

    def test_cold_reader_by_another_worker_is_isolated(self):
        codes = OR.audit_claim(clean_record(cold_reader_by="worker-c"))
        self.assertNotIn(OR.COLD_READER_NOT_ISOLATED, codes)

    def test_unpinned_dependency_is_flagged(self):
        codes = OR.audit_claim(clean_record(
            unpinned_dependencies=["the interpreter revision the reader opened"]))
        self.assertIn(OR.UNPINNED_DEPENDENCY, codes)

    def test_candidate_c_status_shape(self):
        # The honest status record: verdict UNKNOWN, and the
        # one unpinned field named. The lane flags the field.
        codes = OR.audit_claim(clean_record(
            statement="Candidate C stands at UNKNOWN.",
            unpinned_dependencies=["the interpreter revision the reader opened"],
            verdict="unknown"))
        self.assertIn(OR.UNPINNED_DEPENDENCY, codes)
        self.assertNotIn(OR.VERDICT_OVERSTATED, codes)

    def test_relayed_argument_without_a_test_pin_is_flagged(self):
        codes = OR.audit_claim(clean_record(relayed_argument=True, test_pinned=False))
        self.assertIn(OR.UNPINNED_BY_TEST, codes)

    def test_relayed_argument_with_a_test_pin_is_clean(self):
        codes = OR.audit_claim(clean_record(relayed_argument=True, test_pinned=True))
        self.assertNotIn(OR.UNPINNED_BY_TEST, codes)

    def test_prior_work_without_named_sources_is_flagged(self):
        codes = OR.audit_claim(clean_record(prior_work_sources=[]))
        self.assertIn(OR.PRIOR_WORK_UNCHECKED, codes)


class ReviewTest(unittest.TestCase):
    def test_review_reports_only_flagged_statements(self):
        results = OR.audit_review([clean_record(), clean_record(statement="B.", scope_checked="")])
        self.assertEqual(list(results), ["B."])

    def test_empty_review_is_clean(self):
        self.assertEqual(OR.audit_review([]), {})

    def test_relayed_argument_shape(self):
        # A relayed general statement quoted as a project
        # result: no scope, no prior work, no cold reader.
        record = clean_record(
            statement="Exact rectangle covers settle the projection counts.",
            scope_checked="", prior_work_checked=False,
            cold_reader_done=False, cold_reader_note="",
            verdict="sound_with_obstruction")
        codes = OR.audit_claim(record)
        for code in (OR.NO_SCOPE, OR.PRIOR_WORK_UNCHECKED, OR.COLD_READER_MISSING):
            self.assertIn(code, codes)


class CandidateCBarrierPassTest(unittest.TestCase):
    """Pins from the Candidate C barrier pass of 2 December 2026.

    The claim records filed for the completed barrier pass stand
    in docs/infrastructure-documents/project/
    candidate-c-barrier-pass-claims-2026-12-02.json, and the pass
    itself stands in candidate-c-barrier-pass-2026-12-02.md in
    the same drawer. The supposition for the pass was committed
    before the checker ran over these records, and it predicted
    the outcomes pinned here exactly.
    """

    @classmethod
    def setUpClass(cls):
        path = (
            Path(__file__).resolve().parents[2]
            / "docs"
            / "infrastructure-documents"
            / "project"
            / "candidate-c-barrier-pass-claims-2026-12-02.json"
        )
        cls.records = json.loads(path.read_text(encoding="utf-8"))
        cls.by_statement = {r["statement"]: r for r in cls.records}

    def test_the_pass_files_three_records(self):
        self.assertEqual(len(self.records), 3)

    def test_verdict_claim_keeps_only_the_custody_code(self):
        record = self.by_statement[
            "The verdict for the predeclared Candidate C first case stands at UNKNOWN on public evidence."
        ]
        self.assertEqual(OR.audit_claim(record), [OR.UNPINNED_DEPENDENCY])

    def test_verdict_claim_barrier_pass_is_complete(self):
        record = self.by_statement[
            "The verdict for the predeclared Candidate C first case stands at UNKNOWN on public evidence."
        ]
        codes = OR.audit_claim(record)
        self.assertNotIn(OR.BARRIER_PASS_INCOMPLETE, codes)
        self.assertNotIn(OR.BARRIER_NOTE_MISSING, codes)
        self.assertNotIn(OR.VERDICT_OVERSTATED, codes)
        self.assertEqual(sorted(record["barriers_considered"]), sorted(OR.BARRIERS))
        for barrier in OR.BARRIERS:
            self.assertTrue(record["barrier_notes"][barrier].strip(), barrier)

    def test_controls_claim_passes_clean(self):
        record = next(
            r for r in self.records if r["statement"].startswith("The U0 controls are settled")
        )
        self.assertEqual(OR.audit_claim(record), [])

    def test_naive_claim_keeps_its_four_obstructions(self):
        record = self.by_statement[
            "The U0 controls settle Candidate C on the real universal interpreter."
        ]
        self.assertEqual(
            OR.audit_claim(record),
            [
                OR.BARRIER_PASS_INCOMPLETE,
                OR.TRANSFER_WITHOUT_FIELD,
                OR.PRIOR_WORK_UNCHECKED,
                OR.UNPINNED_DEPENDENCY,
            ],
        )

    def test_cold_reader_is_isolated_on_every_record(self):
        for record in self.records:
            codes = OR.audit_claim(record)
            self.assertNotIn(OR.COLD_READER_MISSING, codes, record["statement"])
            self.assertNotIn(OR.COLD_READER_NOT_ISOLATED, codes, record["statement"])
            self.assertNotEqual(record["claim_author"], record["cold_reader_by"])

    def test_review_reports_exactly_two_flagged_statements(self):
        results = OR.audit_review(self.records)
        self.assertEqual(len(results), 2)


class ChaitinCorrectionTest(unittest.TestCase):
    """The Chaitin archive correction of 2 December 2026.

    The claim records filed with the correction, in
    docs/infrastructure-documents/project/, are run through
    the checker here so the run recorded in the correction
    record is pinned by a test: the claims as the archive
    page stood carry the obstructions the first run found,
    and the corrected claims carry none. The page wording
    is pinned the same way: the exact original overstatement
    sentences are gone, and the correction note stands.
    """

    @classmethod
    def setUpClass(cls):
        cls.as_stood = json.loads(AS_STOOD_RECORDS.read_text(encoding="utf-8"))
        cls.corrected = json.loads(CORRECTED_RECORDS.read_text(encoding="utf-8"))
        cls.page = CHAITIN_PAGE.read_text(encoding="utf-8")

    def test_three_records_each_side(self):
        self.assertEqual(len(self.as_stood), 3)
        self.assertEqual(len(self.corrected), 3)

    def test_as_stood_records_carry_the_predicted_codes(self):
        predicted = {
            OR.BARRIER_PASS_INCOMPLETE,
            OR.PRIOR_WORK_UNCHECKED,
            OR.COLD_READER_MISSING,
            OR.VERDICT_OVERSTATED,
        }
        for record in self.as_stood:
            self.assertTrue(predicted.issubset(set(OR.audit_claim(record))))

    def test_as_stood_transfer_code_lands_where_the_field_is_missing(self):
        self.assertIn(OR.TRANSFER_WITHOUT_FIELD, OR.audit_claim(self.as_stood[0]))
        self.assertNotIn(OR.TRANSFER_WITHOUT_FIELD, OR.audit_claim(self.as_stood[1]))
        self.assertIn(OR.TRANSFER_WITHOUT_FIELD, OR.audit_claim(self.as_stood[2]))

    def test_as_stood_review_flags_all_three(self):
        self.assertEqual(len(OR.audit_review(self.as_stood)), 3)

    def test_corrected_records_are_clean(self):
        for record in self.corrected:
            self.assertEqual(OR.audit_claim(record), [])

    def test_corrected_review_is_empty(self):
        self.assertEqual(OR.audit_review(self.corrected), {})

    def test_corrected_records_carry_their_passes(self):
        for record in self.corrected:
            self.assertTrue(record["prior_work_checked"])
            self.assertGreaterEqual(len(record["prior_work_sources"]), 3)
            self.assertTrue(record["cold_reader_done"])
            self.assertNotEqual(record["cold_reader_by"], record["claim_author"])
            self.assertEqual(set(record["barriers_considered"]), set(OR.BARRIERS))

    def test_page_no_longer_states_the_original_overstatements(self):
        removed = [
            "searching programs in size order for the smallest one whose output reproduces",
            "but no lower bound can ever be proved: one can never certify that no shorter program exists",
            "yet no individual case can ever be proved random",
            "Continuous fuzzing computes a lower bound on a halting probability",
            "an ever improving lower bound on an empirical halting probability",
            "cases where the shortest complete description of what happened is the trace itself",
        ]
        for phrase in removed:
            self.assertNotIn(phrase, self.page)

    def test_page_carries_the_corrected_statements(self):
        present = [
            "Correction, 2 December 2026",
            "an upper bound on the smallest program, never a certified minimum",
            "Particular lower bounds below the ceiling can be proved, and are.",
            "a sample fraction is not a lower bound on a probability",
            "the weighted sum over that bank would be a genuine and ever improving lower bound",
        ]
        for phrase in present:
            self.assertIn(phrase, self.page)


class GeneralRowsPassTest(unittest.TestCase):
    """Pins from the general rows pass of 2 December 2026.

    The claim records stand in docs/infrastructure-documents/
    project/obstruction-review-general-rows-claims-as-filed-
    2026-12-02.json and obstruction-review-general-rows-
    claims-2026-12-02.json, and the pass itself stands in
    obstruction-review-general-rows-2026-12-02.md in the same
    drawer. The supposition for the pass was committed before
    the checker ran over these records, and it predicted the
    outcomes pinned here: every as filed record carries exactly
    the two codes the first run found on row 9, and after the
    pass no record carries a code, with rows 6 and 13 carrying
    their obstruction in the verdict instead.
    """

    @classmethod
    def setUpClass(cls):
        cls.as_filed = json.loads(GENERAL_ROWS_AS_FILED.read_text(encoding="utf-8"))
        cls.after = json.loads(GENERAL_ROWS_AFTER.read_text(encoding="utf-8"))
        cls.after_by_statement = {r["statement"]: r for r in cls.after}

    def test_six_records_each_side(self):
        self.assertEqual(len(self.as_filed), 6)
        self.assertEqual(len(self.after), 6)

    def test_as_filed_records_carry_exactly_the_first_run_pair(self):
        for record in self.as_filed:
            self.assertEqual(
                OR.audit_claim(record),
                [OR.BARRIER_PASS_INCOMPLETE, OR.COLD_READER_MISSING],
                record["statement"],
            )

    def test_as_filed_review_flags_all_six(self):
        self.assertEqual(len(OR.audit_review(self.as_filed)), 6)

    def test_after_records_are_clean(self):
        for record in self.after:
            self.assertEqual(OR.audit_claim(record), [], record["statement"])

    def test_after_review_is_empty(self):
        self.assertEqual(OR.audit_review(self.after), {})

    def test_after_records_carry_their_passes(self):
        for record in self.after:
            self.assertEqual(set(record["barriers_considered"]), set(OR.BARRIERS))
            for barrier in OR.BARRIERS:
                self.assertTrue(record["barrier_notes"][barrier].strip())
            self.assertTrue(record["prior_work_checked"])
            self.assertGreaterEqual(len(record["prior_work_sources"]), 5)
            self.assertTrue(record["cold_reader_done"])
            self.assertTrue(record["cold_reader_note"].strip())
            self.assertNotEqual(record["claim_author"], record["cold_reader_by"])

    def test_rows_six_and_thirteen_carry_the_obstruction_in_the_verdict(self):
        row6 = self.after_by_statement[
            "Arbitrary CNF at fixed width w is decided by the capacity C(k, w), with minimum auxiliary count of order m^(1 / (w - 1))."
        ]
        row13 = self.after_by_statement[
            "Refutation level h gives a minimum auxiliary count of order m^(1 / min(h, w - 1)) at fixed width w from 3 up."
        ]
        for record in (row6, row13):
            self.assertEqual(record["verdict"], "sound_with_obstruction")
            self.assertIn("reproof", record["barrier_notes"]["finite_to_general"])
            self.assertTrue(record["relayed_argument"])

    def test_row_nine_carries_the_hand_verification_in_its_verdict(self):
        row9 = self.after_by_statement[
            "Every existential CNF encoding of R_m, at any width and any auxiliary count, has at least 2m clauses."
        ]
        self.assertEqual(row9["verdict"], "sound_with_notes")
        self.assertIn("verified this argument in full by hand", row9["barrier_notes"]["finite_to_general"])


if __name__ == "__main__":
    unittest.main()
