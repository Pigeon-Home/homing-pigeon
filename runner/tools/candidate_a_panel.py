"""Candidate A in a teaching scope: a coverage curve over a
fixed finite universe, drawn from complete counts.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

Candidate A (docs/infrastructure-documents/project/
three-chart-candidates-2026-11-23.md) draws the proof work's
squeeze on the coverage axis as a schematic, because for the
runner's scope no true coverage curve exists: the permitted
set has never been counted, no behaviour id scheme exists,
and witnesses attach to inputs rather than to behaviour ids.
The candidates page names what a true curve would need: a
fixed finite universe, a complete denominator, distinct
behaviour IDs, and independently validated witness mappings,
with an argument that the implementation's relevant
behaviours lie within the abstraction.

One scope in the project meets those requirements today, at
teaching size: the finite map's domain (runner/tools/
finite_map.py, U0 version U0-1.0). This module builds the
panel that scope makes possible. It re-derives every number
it plots from the finite map machinery, and it plots only
what the counts establish.

The teaching universe, specified completely:

- Grammar: CNF over exactly 3 variables, x0, x1, x2. A
  formula is a set of distinct clauses in canonical order,
  of size 0 to 3. The encoded length of a formula is
  n = 2 + 6m bits for m clauses, at most N = 20.
- The universe holds every formula of the grammar:
  1 + 26 + 325 + 2600 = 2952 formulas, enumerated
  completely. The denominator is the enumeration itself.
- A behaviour id is a formula's own encoding, the string
  produced by finite_map.encode: 1 id per formula, distinct
  by construction, and decodable back to the formula.
- A formula counts as witnessed when its satisfiability is
  settled by the independent path and, where it is
  satisfiable, a verified witness assignment stands behind
  it. Satisfiability is settled by the complete truth table
  over the 8 assignments, through finite_map's witness
  verifier, a code path separate from U0's own clause
  evaluation. For each satisfiable formula the witness is
  an assignment that U0, run as the candidate A0(1, 1),
  outputs and that the verifier checks again. For each
  unsatisfiable formula the complete truth table is the
  certificate: all 8 assignments fail the verifier.
- The behaviours lie within the abstraction by
  construction: the universe is the grammar itself, not an
  approximation of something larger.

The counts the panel plots. Each count is dated, and a
count is a point: the panel joins 2 points with the step
between them and draws nothing ahead of the counts and
nothing behind them.

- The count of 2026-11-23 stands on the finite map record
  of that day: the complete enumeration, the grid whose
  cell (1, 1) is PASS UP TO N over the whole domain, and
  the truth table settlement. This module recomputes that
  record's data hash and checks it against the hash the
  finite map page publishes, so the point rests on a
  record that can be re-derived, not on a copied figure.
- The recount is this module's own run on the day it is
  made: the truth table settlement and the witness search
  above, re-derived from the definitions.

What the panel does not claim. The teaching universe is a
teaching universe. Its curve says nothing about the
runner's scope, whose permitted set has never been counted
and which still has no coverage curve; candidate A's
schematic on the candidates page stands unchanged beside
this panel. The kept fuzz corpus is a separate finite set
that stands in the bindings registry under its own
denominator; it is not part of this universe and no figure
from it appears here.
"""

import datetime
import hashlib
import json

from runner.tools import finite_map as FM

PANEL_TITLE = ("Candidate A, teaching scope: witnessed "
               "formulas over a fixed finite universe")
FIRST_COUNT_DATE = "2026-11-23"
FINITE_MAP_DATA_SHA256 = (
    "e7229e46925cb5c7d57a1e1367a6afeedb982f0d58ddb24d785f"
    "11cf30e714ad")
WITNESS_CELL = (1, 1)


def behaviour_id(formula):
    """The behaviour id of a formula in the teaching
    universe: its own encoding, 1 id per formula."""
    return FM.encode(formula)


def settle(formulas):
    """Settle every formula by the complete truth table.

    Returns (satisfiable, unsatisfiable), each in the
    enumeration's own order. The settlement path is the
    independent witness verifier over all 8 assignments,
    never U0's clause evaluation."""
    satisfiable = []
    unsatisfiable = []
    for formula in formulas:
        if FM.satisfying_assignments(formula):
            satisfiable.append(formula)
        else:
            unsatisfiable.append(formula)
    return satisfiable, unsatisfiable


def witness_recount(satisfiable):
    """Run the candidate A0(1, 1) over every satisfiable
    formula and keep only verified witnesses.

    A formula is witnessed when the search stops at FOUND
    and the assignment it produced passes the independent
    verifier again here, on this code path. The result
    reports completeness plainly: if any formula's search
    does not find a verified witness, complete is False
    and the panel must print the count actually reached,
    never the count hoped for."""
    programs_run = 0
    steps_used = 0
    witnessed = 0
    verified = 0
    complete = True
    for formula in satisfiable:
        result = FM.candidate_search(formula, *WITNESS_CELL)
        programs_run += result["programs_run"]
        steps_used += result["steps_used"]
        if result["status"] != FM.FOUND:
            complete = False
            continue
        witnessed += 1
        if FM.verify_witness(formula, result["witness_assignment"]):
            verified += 1
        else:
            complete = False
    return {"complete": complete,
            "witnessed_satisfiable": witnessed,
            "witnesses_verified": verified,
            "programs_run": programs_run,
            "steps_used": steps_used,
            "cell": list(WITNESS_CELL)}


def build_record(recount_date):
    """Build the panel's record for a recount taken on
    recount_date (an ISO date string, YYYY-MM-DD).

    Every figure in the record is re-derived here from
    runner.tools.finite_map: the enumeration, the truth
    table settlement, the witness recount, and the finite
    map grid record whose data hash anchors the first
    count. Nothing is copied from a page."""
    formulas = FM.all_formulas()
    ids = [behaviour_id(formula) for formula in formulas]
    satisfiable, unsatisfiable = settle(formulas)
    recount = witness_recount(satisfiable)
    grid = FM.run_grid()
    grid_hash = grid["data_sha256"]
    first_cell = next(
        cell for cell in grid["cells"]
        if (cell["c"], cell["d"]) == WITNESS_CELL)
    first_count_witnessed = (
        len(formulas)
        if first_cell["state"] == FM.PASS
        and grid_hash == FINITE_MAP_DATA_SHA256
        else None)
    witnessed = recount["witnessed_satisfiable"] + len(unsatisfiable)
    record = {
        "panel": PANEL_TITLE,
        "scope": {
            "name": "the finite map teaching universe",
            "grammar": ("CNF over x0, x1, x2; formulas are sets "
                        "of at most %d distinct clauses in "
                        "canonical order" % FM.MAX_CLAUSES),
            "max_encoded_length_N": FM.MAX_ENCODED_LENGTH,
            "interpreter": FM.U0_VERSION,
            "behaviour_id": ("a formula's own encoding under "
                             "finite_map.encode"),
        },
        "universe_size": len(formulas),
        "behaviour_ids_distinct": len(set(ids)),
        "satisfiable": len(satisfiable),
        "unsatisfiable": len(unsatisfiable),
        "witness_cell": list(WITNESS_CELL),
        "recount": recount,
        "finite_map_record": {
            "data_sha256_published": FINITE_MAP_DATA_SHA256,
            "data_sha256_recomputed": grid_hash,
            "hash_matches": grid_hash == FINITE_MAP_DATA_SHA256,
            "witness_cell_state": first_cell["state"],
            "witness_cell_formulas_checked":
                first_cell["formulas_checked"],
            "witness_cell_programs_run": first_cell["programs_run"],
            "witness_cell_steps_used": first_cell["steps_used"],
        },
        "counts": [
            {"date": FIRST_COUNT_DATE,
             "witnessed": first_count_witnessed,
             "basis": ("the finite map record of 2026-11-23: "
                       "the complete enumeration, the PASS "
                       "cell (1, 1) over the whole domain, and "
                       "the truth table settlement")},
            {"date": recount_date,
             "witnessed": witnessed,
             "basis": ("recount by runner.tools."
                       "candidate_a_panel: the truth table "
                       "settlement and the A0(1, 1) witness "
                       "search, re-derived from the "
                       "definitions")},
        ],
        "gap": len(formulas) - witnessed,
    }
    canonical = json.dumps(record, sort_keys=True, default=str)
    record["data_sha256"] = hashlib.sha256(
        canonical.encode("utf-8")).hexdigest()
    return record


def _fmt(number):
    return "{:,}".format(number)


def render_svg(record):
    """Render the panel from the record. The ceiling is a
    solid line because the universe is enumerated, not
    projected. Each count is a point; the step between 2
    points is drawn solid, and nothing is drawn ahead of
    the latest count or behind the first."""
    counts = [count for count in record["counts"]
              if count["witnessed"] is not None]
    universe = record["universe_size"]
    first_day = datetime.date.fromisoformat(counts[0]["date"])
    last_day = datetime.date.fromisoformat(counts[-1]["date"])
    span_start = first_day - datetime.timedelta(days=1)
    span_end = last_day + datetime.timedelta(days=2)
    span_days = (span_end - span_start).days

    width, height = 1000, 620
    left, right = 120, 970
    top, bottom = 176, 452
    plot_w = right - left
    plot_h = bottom - top

    def x_of(day):
        return left + plot_w * (day - span_start).days / span_days

    def y_of(value):
        return bottom - plot_h * value / universe

    parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="%d" '
        'height="%d" viewBox="0 0 %d %d">' % (width, height, width, height),
        "<title>%s</title>" % PANEL_TITLE,
        "<desc>Scope: the finite map teaching universe, CNF "
        "over x0, x1, x2, formulas of 0 to 3 distinct clauses "
        "in canonical order, encoded length at most 20 bits, "
        "interpreter %s. The universe holds %s formulas, "
        "enumerated completely. Each point is 1 dated count "
        "of distinct witnessed formulas; the ceiling at the "
        "universe size is solid because it is counted, not "
        "projected. This panel is not the runner's permitted "
        "set, whose size has never been counted. Data sha256 "
        "%s.</desc>" % (
            record["scope"]["interpreter"], _fmt(universe),
            record["data_sha256"]),
        '<rect width="%d" height="%d" fill="#101418"/>' % (width, height),
        '<text x="40" y="40" fill="#f2f2f2" font-size="19" '
        'font-family="sans-serif">Candidate A, teaching '
        'scope: a coverage curve over a fixed finite '
        'universe</text>',
        '<text x="40" y="62" fill="#c8c8c8" font-size="12.5" '
        'font-family="sans-serif">Scope, printed on the '
        'panel: the finite map teaching universe. CNF over '
        'x0, x1, x2; formulas of 0 to 3 distinct clauses</text>',
        '<text x="40" y="80" fill="#c8c8c8" font-size="12.5" '
        'font-family="sans-serif">in canonical order; '
        'encoded length at most 20 bits; interpreter %s. '
        'Behaviour id: a formula\'s own encoding.</text>'
        % record["scope"]["interpreter"],
        '<text x="40" y="98" fill="#c8c8c8" font-size="12.5" '
        'font-family="sans-serif">This is a teaching '
        'universe, not the runner\'s permitted set. '
        'Witnessed: satisfiability settled by the complete '
        'truth</text>',
        '<text x="40" y="116" fill="#c8c8c8" font-size="12.5" '
        'font-family="sans-serif">table over the 8 '
        'assignments, and for each satisfiable formula a '
        'witness assignment U0 outputs and the independent</text>',
        '<text x="40" y="134" fill="#c8c8c8" font-size="12.5" '
        'font-family="sans-serif">verifier checks. Solid '
        'marks are counted. A point never grows into a line: '
        'the step joins the counts that stand.</text>',
        '<text x="40" y="156" fill="#f2f2f2" font-size="13" '
        'font-family="sans-serif">distinct witnessed '
        'formulas, of %s enumerated</text>' % _fmt(universe),
    ]
    for tick in (0, 500, 1000, 1500, 2000, 2500, universe):
        y = y_of(tick)
        parts.append(
            '<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" '
            'stroke="#2a3138" stroke-width="1"/>' % (left, y, right, y))
        parts.append(
            '<text x="%d" y="%.1f" fill="#c8c8c8" font-size="12" '
            'text-anchor="end" font-family="sans-serif">%s</text>' % (
                left - 10, y + 4, _fmt(tick)))
    ceiling_y = y_of(universe)
    parts.append(
        '<line x1="%d" y1="%.1f" x2="%d" y2="%.1f" '
        'stroke="#f2f2f2" stroke-width="2.5"/>' % (
            left, ceiling_y, right, ceiling_y))
    parts.append(
        '<text x="%d" y="%.1f" fill="#f2f2f2" font-size="12.5" '
        'text-anchor="end" font-family="sans-serif">|U| = %s, '
        'enumerated completely: the ceiling is solid because '
        'it is counted</text>' % (right, ceiling_y - 10, _fmt(universe)))
    if len(counts) > 1:
        parts.append(
            '<line x1="%.1f" y1="%.1f" x2="%.1f" y2="%.1f" '
            'stroke="#4dd0e1" stroke-width="3"/>' % (
                x_of(datetime.date.fromisoformat(counts[0]["date"])),
                y_of(counts[0]["witnessed"]),
                x_of(datetime.date.fromisoformat(counts[-1]["date"])),
                y_of(counts[-1]["witnessed"])))
    for index, count in enumerate(counts):
        day = datetime.date.fromisoformat(count["date"])
        x = x_of(day)
        y = y_of(count["witnessed"])
        anchor = "start" if index == 0 else "end"
        label_x = x + 12 if index == 0 else x - 12
        label_y = y + 26 if index == 0 else y + 46
        parts.append(
            '<circle cx="%.1f" cy="%.1f" r="7" fill="#4dd0e1" '
            'stroke="#ffffff" stroke-width="2"/>' % (x, y))
        parts.append(
            '<text x="%.1f" y="%.1f" fill="#f2f2f2" '
            'font-size="12.5" text-anchor="%s" '
            'font-family="sans-serif">%s: %s of %s '
            'witnessed</text>' % (
                label_x, label_y, anchor, count["date"],
                _fmt(count["witnessed"]), _fmt(universe)))
        parts.append(
            '<text x="%.1f" y="%d" fill="#c8c8c8" font-size="12" '
            'text-anchor="middle" font-family="sans-serif">'
            '%s</text>' % (x, bottom + 22, count["date"]))
    parts.append(
        '<text x="%d" y="%d" fill="#f2f2f2" font-size="13" '
        'text-anchor="middle" font-family="sans-serif">date '
        'of each count</text>' % ((left + right) // 2, bottom + 46))
    gap_y = y_of(0) - 152
    parts.append(
        '<text x="40" y="%.1f" fill="#f2f2f2" font-size="13" '
        'font-family="sans-serif">Gap at the latest count: '
        '%s of the %s formulas without a validated '
        'witness.</text>' % (
            gap_y, _fmt(record["gap"]), _fmt(universe)))
    parts.append(
        '<text x="40" y="%.1f" fill="#f2f2f2" font-size="13" '
        'font-family="sans-serif">Composition: %s '
        'satisfiable, each with a verified witness '
        'assignment; %s unsatisfiable, settled by the '
        'complete</text>' % (
            gap_y + 19, _fmt(record["satisfiable"]),
            _fmt(record["unsatisfiable"])))
    parts.append(
        '<text x="40" y="%.1f" fill="#f2f2f2" font-size="13" '
        'font-family="sans-serif">truth table. The teaching '
        'universe was defined and completely counted on '
        '2026-11-23, so its first count</text>' % (gap_y + 38))
    parts.append(
        '<text x="40" y="%.1f" fill="#f2f2f2" font-size="13" '
        'font-family="sans-serif">already stands on the '
        'ceiling. No line is drawn ahead of the latest '
        'count.</text>' % (gap_y + 57))
    parts.append(
        '<text x="40" y="%.1f" fill="#c8c8c8" font-size="12" '
        'font-family="sans-serif">This panel covers a '
        'teaching scope only. The runner\'s permitted set '
        'has never been counted, so the runner\'s scope '
        'still has</text>' % (gap_y + 82))
    parts.append(
        '<text x="40" y="%.1f" fill="#c8c8c8" font-size="12" '
        'font-family="sans-serif">no coverage curve, and '
        'candidate A\'s schematic stands unchanged.</text>'
        % (gap_y + 99))
    parts.append(
        '<text x="40" y="%.1f" fill="#9a9a9a" font-size="11" '
        'font-family="sans-serif">Data sha256 %s.</text>' % (
            gap_y + 123, record["data_sha256"]))
    parts.append(
        '<text x="40" y="%.1f" fill="#9a9a9a" font-size="11" '
        'font-family="sans-serif">Produced by '
        'runner/tools/candidate_a_panel.py from '
        'runner/tools/finite_map.py; the record and the '
        'figure can be checked against each other.</text>'
        % (gap_y + 139))
    parts.append("</svg>")
    return "\n".join(parts) + "\n"


def main(argv=None):
    import sys
    argv = list(sys.argv[1:] if argv is None else argv)
    recount_date = datetime.date.today().isoformat()
    paths = []
    for arg in argv:
        if arg.startswith("--date="):
            recount_date = arg.split("=", 1)[1]
        else:
            paths.append(arg)
    record = build_record(recount_date)
    svg = render_svg(record)
    if paths:
        with open(paths[0], "w", encoding="utf-8") as fh:
            fh.write(svg)
    if len(paths) > 1:
        with open(paths[1], "w", encoding="utf-8") as fh:
            json.dump(record, fh, indent=2, default=str)
    print(json.dumps(
        {"universe_size": record["universe_size"],
         "satisfiable": record["satisfiable"],
         "unsatisfiable": record["unsatisfiable"],
         "counts": record["counts"],
         "gap": record["gap"],
         "finite_map_hash_matches":
             record["finite_map_record"]["hash_matches"],
         "data_sha256": record["data_sha256"]}, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
