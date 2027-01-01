"""The claim registry and the assembly of readings.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

Every claim in the companion high level test plan
(docs/infrastructure-documents/project/
clayton-geode-high-level-test-plan-2027-01-01.md) has an entry
here, with a status this laboratory can defend. A claim read at
prototype scale says so, and says what the scale was. A claim
that cannot run yet says why, in the entry itself; the unit
tests hold this registry to that rule, so a status can never
quietly improve without the reason or the reading changing
beside it.

The prototype reading assembled by run_prototype() is the
shallow end of every curve the plan describes: exact labels
reach depth 5 in this environment, and the students are trained
and read there, with the depth-20 antipode suite graded for
error shape against its known labels. The deep readings wait
on the two things the readings record names: the GEODE teacher
loaded from claybabe's repository, and a graphics card. The
machinery here is built at the plan's full scale (the suites
are defined at 10,000) and runs at any scale it is given.
"""

import json
import platform
import time

from . import cube, distill, search, suites
from .ground_truth import DistanceTable
from .judges import ExactJudge, GeodeTeacherJudge, StudentJudge
from .student import SIZES, Student

CLAIM_REGISTRY = {
    "claim1_reproduction": {
        "status": "not_yet_runnable",
        "reason": "Reproduction runs claybabe's published weights "
                  "from his repository. The cloned repository did "
                  "not pass this environment's execution-risk "
                  "check, and loading third-party weights executes "
                  "the file's own code paths; the step waits on "
                  "the conductor's explicit approval. The suites, "
                  "the harness and the verification the claim "
                  "needs are built and are proven in this run "
                  "against the exact judge.",
    },
    "claim2_student_holds_quality": {
        "status": "read_at_prototype_scale",
        "reading": "size-versus-quality curve on the depth-4 "
                   "block of the shallow suite, students trained "
                   "on exact ground truth and graded at depths 4, "
                   "5 and 6 beside the curve; the deep end of the "
                   "curve waits on claim one's teacher.",
    },
    "claim3_heads_shrink_differently": {
        "status": "read_at_prototype_scale",
        "reading": "per-head grading against ground truth at exact "
                   "depths 4, 5 and 6 (depth 6 graded through its "
                   "reducing sets), at three student sizes.",
    },
    "claim4_pillars_teacher_form": {
        "status": "not_yet_runnable",
        "reason": "The teacher form retrains claybabe's full "
                  "five-pillar stack in both directions; that is "
                  "his training pipeline on a graphics card, "
                  "neither of which this laboratory runs.",
    },
    "claim4_pillars_student_form": {
        "status": "read_at_prototype_scale",
        "reading": "the error-shape terms (tail and triangle) "
                   "toggled on and off at the pocket size under a "
                   "matched budget, graded against ground truth.",
    },
    "claim5_view_dial": {
        "status": "read_at_prototype_scale",
        "reading": "the distance head's consensus dial over the "
                   "24 proper rotations (claybabe's dial runs over "
                   "48 views including mirrors), read on the "
                   "shallow suite on the pocket student, the size "
                   "at which the dial's expensive end stays within "
                   "this laboratory's sitting; the policy is read "
                   "single-view in this laboratory, and the "
                   "readings say so.",
    },
    "claim6_any_target": {
        "status": "standing_check",
        "reading": "the reduction is exercised and verified on "
                   "shallow start-target pairs in every run; it "
                   "rises to a full claim only under the plan's "
                   "revival condition, which does not hold here.",
    },
    "claim7_error_shape": {
        "status": "read_at_prototype_scale",
        "reading": "overshoot and undershoot graded separately at "
                   "every size, on the shallow suite and on the "
                   "superflip's certified geodesic at exact "
                   "distances 15 to 20; the summary dial "
                   "(expectation, mode, cautious quantile) is "
                   "turned on the shallow suite.",
    },
}


def _percentiles(values):
    if not values:
        return {"n": 0}
    ordered = sorted(values)
    n = len(ordered)

    def pct(p):
        idx = min(n - 1, max(0, int(round(p * (n - 1)))))
        return ordered[idx]

    return {
        "n": n,
        "mean": round(sum(ordered) / n, 2),
        "median": pct(0.5),
        "p95": pct(0.95),
        "p99": pct(0.99),
        "p999": pct(0.999),
        "worst": ordered[-1],
    }


def _suite_reading(states_with_depth, judge, **solve_kwargs):
    """Run a judge over labelled states; assemble the reading."""
    per_state = []
    times = []
    for state, depth in states_with_depth:
        started = time.time()
        reading = search.solve(state, judge, exact_distance=depth,
                               **solve_kwargs)
        times.append(time.time() - started)
        per_state.append(reading.as_dict(exact_distance=depth))
    solved = [r for r in per_state if r["solved"]]
    return {
        "states": len(per_state),
        "solved": len(solved),
        "censored": sum(1 for r in per_state if r["censored"]),
        "solve_rate": round(len(solved) / len(per_state), 4) if per_state else 0.0,
        "positions_examined": _percentiles(
            [r["positions_examined"] for r in per_state]),
        "neural_evals": _percentiles(
            [r["neural_evals"] for r in per_state]),
        "excess_moves": _percentiles(
            [r["excess_moves"] for r in solved
             if r["excess_moves"] is not None]),
        "wall_seconds_per_solve": _percentiles([round(t, 4) for t in times]),
    }


def _checkpoint(out, path):
    if path:
        with open(path, "w") as fh:
            json.dump(out, fh, indent=1, sort_keys=True)


def run_prototype(table_depth=5, train_examples=6000, seed=20270101,
                  log=print, checkpoint_path=None):
    """Assemble the prototype reading. Returns the readings dict.

    When checkpoint_path is given, the readings assembled so far
    are written after each stage, so an interrupted run leaves
    its finished stages on disk rather than nothing.
    """
    out = {
        "kind": "geode_lab prototype reading",
        "hardware": "%s, %s, python prototype on CPU" % (
            platform.machine(), platform.platform()),
        "table_depth": table_depth,
        "claims": CLAIM_REGISTRY,
        "notes": [
            "Training examples are sampled uniformly per depth. "
            "A first attempt sampled in proportion to shell size; "
            "its per-depth grading (pocket, small, mid in order) "
            "showed depth-4 expected overshoot of 0.9556, 0.9024 "
            "and 0.9184 against depth-5 overshoot of 0.0004, "
            "0.0001 and 0.0, with depth-4 argmax accuracy near "
            "zero against depth-5 accuracy at 1.0, 1.0 and 0.995: "
            "the students had learned the deep shell's prior "
            "rather than the geometry. The sample was corrected "
            "and the readings below are the corrected run's. The "
            "contrast is itself a small student-form reading for "
            "the per-depth curriculum pillar.",
            "The shallow suite is ordered depth 4 before depth 5, "
            "so the curve's first 16 states are the depth-4 block "
            "and the dials' first 6 are depth-4 states; the "
            "readings are labelled with the depths they cover.",
        ],
    }
    started = time.time()
    table = DistanceTable(table_depth)
    out["table"] = {"states": len(table),
                    "build_seconds": round(time.time() - started, 2)}
    log("table built: %d states to depth %d" % (len(table), table_depth))

    shallow = suites.shell_states(table, "shallow")
    shallow_labelled = [(s, table.distance(s)) for s in shallow]
    out["suite_manifests"] = {
        "shallow": suites.manifest("shallow", shallow),
        "scrambles42_first64": suites.manifest(
            "scrambles42", suites.scramble_states("scrambles42", 64)),
        "antipode_geodesic": suites.manifest(
            "antipode_geodesic",
            [s for s, _d in suites.antipode_states()]),
    }

    # The harness proof: the exact judge must close the shallow
    # suite completely, at weight 1, with zero excess.
    exact = ExactJudge(table)
    proof = _suite_reading(shallow_labelled, exact, weight=1.0,
                           summary="ev", max_expansions=100000)
    out["harness_proof_exact_judge"] = proof
    log("harness proof: %d/%d solved" % (proof["solved"], proof["states"]))

    # The standing check: any-target arrivals, verified.
    rng = suites.SplitMix64(seed)
    checks = []
    for _ in range(6):
        start_seq = rng.move_sequence(2)
        target_seq = rng.move_sequence(2)
        start = cube.apply_sequence(cube.SOLVED, start_seq)
        reading, path = search.solve_to_target(
            start, start_seq, target_seq, exact, weight=1.0, summary="ev")
        checks.append({"solved": reading.solved,
                       "arrived": path is not None})
    out["any_target_standing_check"] = checks

    # Students at the three sizes, full error-shape training.
    examples = distill.build_examples(table, train_examples)
    students = {}
    gradings = {}
    for name, hidden in sorted(SIZES.items(), key=lambda kv: kv[1]):
        stu = Student(hidden, seed=7101)
        record = distill.train(stu, examples, table)
        students[name] = stu
        gradings[name] = {
            "parameters": stu.parameter_count(),
            "train": record,
            "grade_depth4": distill.grade(
                stu, table, [(s, 4) for s in table.by_depth[4][:200]]),
            "grade_depth5": distill.grade(
                stu, table, [(s, 5) for s in table.by_depth[5][:200]]),
        }
        log("trained %s (%d params) in %.1fs"
            % (name, stu.parameter_count(), record["wall_seconds"]))
    out["students"] = gradings
    _checkpoint(out, checkpoint_path)

    # Depth 6 grading through reducing sets (claim three's reach).
    depth6 = []
    rng6 = suites.SplitMix64(seed + 6)
    shells5 = table.by_depth[5]
    seen6 = set()
    while len(depth6) < 200:
        base = shells5[rng6.below(len(shells5))]
        cand = cube.apply_move(base, rng6.below(18))
        if table.distance(cand) is None and cand not in seen6:
            seen6.add(cand)
            depth6.append(cand)
    for name, stu in students.items():
        gradings[name]["grade_depth6_reducing"] = _grade_depth6(stu, table, depth6)

    # Error shape at the deep end (claim seven): the superflip
    # itself, and the certified geodesic states at distances
    # 15 to 20, each with its exact label.
    geodesic = suites.antipode_states()
    deep = [(s, d) for s, d in geodesic if d >= 15]
    for name, stu in students.items():
        gradings[name]["grade_antipode_superflip"] = distill.grade(
            stu, _AntipodeTable(table), [(cube.SUPERFLIP, 20)])
        gradings[name]["grade_geodesic_deep"] = distill.grade(
            stu, _AntipodeTable(table), deep)

    # The size-versus-quality curve (claim two), locked settings.
    curve_states = shallow_labelled[:16]
    curve = {}
    for name, stu in students.items():
        judge = StudentJudge(stu, views=1)
        curve[name] = _suite_reading(curve_states, judge, weight=1.0,
                                     summary="ev", max_expansions=600)
        log("curve %s: %d/%d solved" % (name, curve[name]["solved"],
                                        curve[name]["states"]))
    out["curve_locked_search"] = curve
    _checkpoint(out, checkpoint_path)

    # The view dial and the summary dial (claims five and seven),
    # read on the pocket student: the dial multiplies the cost of
    # every judged state by the view count, and in this pure
    # Python laboratory only the smallest student keeps the
    # 24-view end of the dial within a reasonable sitting. The
    # readings name the student they were taken on.
    dial_student = students["pocket"]
    dial_states = shallow_labelled[:6]
    out["view_dial_pocket"] = {
        str(v): _suite_reading(dial_states, StudentJudge(dial_student, views=v),
                               weight=1.0, summary="ev", max_expansions=300)
        for v in (1, 4, 8, 24)
    }
    out["summary_dial_pocket"] = {
        s: _suite_reading(dial_states, StudentJudge(dial_student, views=1),
                          weight=1.0, summary=s, max_expansions=300)
        for s in ("ev", "mode", "quantile")
    }

    # The student form of the pillar claim: pocket size, matched
    # budget, error-shape terms on versus off.
    pair = {}
    for label, toggles in (("shape_terms_on", {}),
                           ("shape_terms_off", {"use_tail": False,
                                                "use_triangle": False})):
        stu = Student(SIZES["pocket"], seed=7101)
        cfg = dict(toggles)
        record = distill.train(stu, examples, table, cfg)
        pair[label] = {
            "train": record,
            "grade_depth5": distill.grade(
                stu, table, [(s, 5) for s in table.by_depth[5][:200]]),
        }
        log("ablation %s trained in %.1fs" % (label, record["wall_seconds"]))
    out["pillar_ablation_student_form"] = pair
    _checkpoint(out, checkpoint_path)

    # A censored reading on the superflip itself with the largest
    # student: the honest expectation at this scale, recorded as
    # censored rather than averaged away.
    judge = StudentJudge(students["mid"], views=1)
    cens = _suite_reading(geodesic[:1], judge,
                          weight=1.0, summary="ev", max_expansions=1500)
    out["antipode_solve_attempt_mid"] = cens
    out["wall_seconds_total"] = round(time.time() - started, 1)
    return out


class _AntipodeTable:
    """A grading shim: antipode states have exact distance 20 and
    no tabled reducing sets in this run, so policy grading is
    skipped there and the distance grading stands alone."""

    def __init__(self, table):
        self._table = table

    def reducing_moves(self, state):
        return frozenset()


def _grade_depth6(stu, table, states):
    """Policy honesty at depth 6: a depth-6 state's reducing moves
    are the moves into the table's depth-5 shell, which the table
    knows exactly even though the state itself is untabled."""
    n = len(states)
    mass = 0.0
    top1 = 0
    for state in states:
        reducing = frozenset(
            m for m in range(18)
            if table.distance(cube.apply_move(state, m)) == 5)
        _dist, policy = stu.judge(state)
        mass += sum(policy[m] for m in reducing)
        if max(range(18), key=lambda k: policy[k]) in reducing:
            top1 += 1
    return {"states": n,
            "policy_mass_on_reducing": round(mass / n, 4),
            "policy_top1_in_reducing_rate": round(top1 / n, 4)}


def main(argv=None):
    import sys
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = argv[0] if argv else "geode-lab-readings.json"
    readings = run_prototype(checkpoint_path=out_path)
    with open(out_path, "w") as fh:
        json.dump(readings, fh, indent=1, sort_keys=True)
    print("readings written to %s" % out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
