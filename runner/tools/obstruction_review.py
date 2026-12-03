"""The obstruction review checker.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The protocol this tool enforces is written in
docs/infrastructure-documents/project/obstruction-review-2026-12-02.md.
A technical review of a landing checks the landing against the
project itself. An obstruction review checks the claims a landing
carries against the world: the published literature, the barrier
results, and the difference between a finite checked statement and
the general statement it is asked to carry. Outside readers kept
finding obstructions that inside reviews missed because no review
step was scoped to look for them. This tool is that step, made
executable.

A review files one claim record per general statement a landing
carries. A claim record is a JSON object with these fields:

- statement: the general statement, in one sentence.
- scope_checked: the exact finite range or scope actually
  checked, or the empty string if none was stated.
- touches_p_vs_np: true if the statement bears on P versus NP,
  on the real universal interpreter, or on a general claim whose
  resolution would bear on either.
- barriers_considered: a list naming which of BARRIERS were
  considered for this claim. Required in full when
  touches_p_vs_np is true; each barrier the claim does not need
  is named here with its reason recorded in barrier_notes.
- barrier_notes: an object mapping each considered barrier to
  the reason it does not apply, or to the obstruction it raises.
- transfers_from_finite: true if the statement asks a finite
  instrument result to carry weight about a larger machine or
  the general case.
- transfer_field: what carries the transfer, stated plainly, or
  the empty string. A transfer with no field is an obstruction.
- prior_work_checked: true if the published literature was
  checked for this statement before it was framed as a result.
- prior_work_sources: the sources that literature check
  actually searched, named one by one. A check with no named
  sources is not a check this checker accepts: prior work
  cannot be verified from a reviewer memory alone.
- cold_reader_done: true if the claim was read once with no
  prior verdicts in context, as a stranger would meet it.
- cold_reader_note: what the stranger would say is missing, or
  the empty string if the pass was not run.
- claim_author: the worker or seat that authored the claim.
- cold_reader_by: the worker that ran the cold reader pass.
  The Argon peer review of 2 December 2026 named the flaw this
  field exists to stop: a cold reader pass filled in by the
  same run that authored the claim is theatre, not a pass.
  The two fields must name different workers.
- unpinned_dependencies: external state the claim relies on
  that is not pinned to a revision the reader can open, named
  one by one. The Candidate C interpreter revision is the
  type case.
- relayed_argument: true if the statement arrived as another
  seat argument rather than as a project construction.
- test_pinned: true if a committed project test pins the
  finite content of the statement.
- verdict: the review verdict for the landing, one of
  VERDICTS. Plain "sound" over an open obstruction is refused
  by this checker: the verdict must carry the obstruction.

audit_claim returns the list of obstruction codes for one
record. audit_review returns them for a whole review, keyed by
statement. An empty list means the record carries no
obstruction this checker can see. It does not mean the claim is
true. It means the review did the work the protocol requires.
"""

import json
import sys

AGENT_STAMP = "00000000-muse-7e57-d0c5-58316a922026"

BARRIERS = (
    "relativization",
    "natural_proofs",
    "algebrization",
    "finite_to_general",
    "prior_work",
    "definition_collision",
    "finite_transfer",
)

VERDICTS = (
    "sound",
    "sound_with_notes",
    "sound_with_obstruction",
    "obstruction",
    "unknown",
)

# Obstruction codes. Each names a shape the outside readers
# found in this project, recorded in the protocol document.
NO_SCOPE = "NO_SCOPE"
BARRIER_PASS_INCOMPLETE = "BARRIER_PASS_INCOMPLETE"
BARRIER_NOTE_MISSING = "BARRIER_NOTE_MISSING"
TRANSFER_WITHOUT_FIELD = "TRANSFER_WITHOUT_FIELD"
PRIOR_WORK_UNCHECKED = "PRIOR_WORK_UNCHECKED"
COLD_READER_MISSING = "COLD_READER_MISSING"
COLD_READER_NOT_ISOLATED = "COLD_READER_NOT_ISOLATED"
UNPINNED_DEPENDENCY = "UNPINNED_DEPENDENCY"
UNPINNED_BY_TEST = "UNPINNED_BY_TEST"
VERDICT_OVERSTATED = "VERDICT_OVERSTATED"
STATEMENT_MISSING = "STATEMENT_MISSING"


def _text(record, field):
    value = record.get(field, "")
    return value.strip() if isinstance(value, str) else ""


def audit_claim(record):
    """Return the obstruction codes for one claim record."""
    found = []
    if not _text(record, "statement"):
        found.append(STATEMENT_MISSING)
        return found
    if not _text(record, "scope_checked"):
        found.append(NO_SCOPE)
    barriers = record.get("barriers_considered") or []
    notes = record.get("barrier_notes") or {}
    if record.get("touches_p_vs_np"):
        missing = [b for b in BARRIERS if b not in barriers]
        if missing:
            found.append(BARRIER_PASS_INCOMPLETE)
        for barrier in barriers:
            if barrier in BARRIERS and not _text(notes, barrier):
                found.append(BARRIER_NOTE_MISSING)
                break
    if record.get("transfers_from_finite") and not _text(record, "transfer_field"):
        found.append(TRANSFER_WITHOUT_FIELD)
    sources = record.get("prior_work_sources") or []
    if not record.get("prior_work_checked") or not sources:
        found.append(PRIOR_WORK_UNCHECKED)
    if not record.get("cold_reader_done") or not _text(record, "cold_reader_note"):
        found.append(COLD_READER_MISSING)
    else:
        author = _text(record, "claim_author")
        reader = _text(record, "cold_reader_by")
        if not reader or (author and author == reader):
            found.append(COLD_READER_NOT_ISOLATED)
    if record.get("unpinned_dependencies"):
        found.append(UNPINNED_DEPENDENCY)
    if record.get("relayed_argument") and not record.get("test_pinned"):
        found.append(UNPINNED_BY_TEST)
    verdict = _text(record, "verdict")
    if verdict == "sound" and found:
        found.append(VERDICT_OVERSTATED)
    return found


def audit_review(records):
    """Audit a whole review: a list of claim records.

    Returns a dict mapping each statement to its obstruction
    codes, holding only the statements that carry at least one.
    """
    results = {}
    for record in records:
        codes = audit_claim(record)
        if codes:
            key = _text(record, "statement") or "<no statement>"
            results[key] = codes
    return results


def main(argv):
    if len(argv) != 2:
        print("usage: obstruction_review.py <claim-records.json>")
        return 2
    with open(argv[1], "r", encoding="utf-8") as handle:
        records = json.load(handle)
    if isinstance(records, dict):
        records = [records]
    results = audit_review(records)
    if not results:
        print("no obstructions found in %d claim record(s)" % len(records))
        return 0
    for statement, codes in results.items():
        print("%s: %s" % (statement, ", ".join(codes)))
    print("%d of %d claim record(s) carry obstructions" % (len(results), len(records)))
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
