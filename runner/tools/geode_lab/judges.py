"""Judges: the interface the search consumes, and its three forms.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

A judge answers two questions about a state: a probability
distribution over the 21 possible distances, and a distribution
over the 18 moves. That is the shape of claybabe's published
evaluator output (his EvalOutput carries the distance PMF, the
policy, and summaries of the PMF: its expectation, its mode, and
its quantiles), restated in this laboratory's own terms.

A judge also states how many neural evaluations one judgement
costs. A consensus judge that averages V symmetry views spends V
evaluations per judgement, and the search counts them, because
the test plan's accounting rule is that the network's effort is
counted whole: positions examined multiplied by views taken.

Three judges stand here. The exact judge answers from the ground
truth table and exists to prove the harness end to end. The
student judge wraps a trained student, with the view dial and the
distribution-summary dial the plan's fifth and seventh claims turn
on. The GEODE teacher judge is written against the published
shape of claybabe's evaluator and stands not-yet-runnable in this
tree, for the reason recorded in measure.CLAIM_REGISTRY: his
weights live in his repository, and loading them is a step this
laboratory does not take on its own authority.
"""

from . import cube

DISTANCES = 21
MOVES = 18


class JudgeUnavailable(Exception):
    """Raised when a judge cannot answer for a state or at all."""


def summarise(dist, summary, q=0.25):
    """The scalar a search reads from a distance distribution.

    "ev" is the expectation, "mode" the most likely distance, and
    "quantile" the smallest distance whose cumulative probability
    reaches q: the cautious reading the plan's seventh claim names,
    drawn from the distribution's lower reaches, the same dial
    claybabe's own solver exposes (his quantile_q defaults to
    0.25).
    """
    if summary == "ev":
        return sum(k * p for k, p in enumerate(dist))
    if summary == "mode":
        return float(max(range(DISTANCES), key=lambda k: dist[k]))
    if summary == "quantile":
        acc = 0.0
        for k, p in enumerate(dist):
            acc += p
            if acc >= q:
                return float(k)
        return float(DISTANCES - 1)
    raise ValueError("unknown summary: %r" % (summary,))


class ExactJudge:
    """Answers from the ground truth table. Proves the harness.

    The distance distribution is the delta at the exact distance;
    the policy is uniform over the full reducing-move set. A state
    outside the table raises JudgeUnavailable: the judge holds no
    label it cannot prove.
    """

    views = 1
    name = "exact"

    def __init__(self, table):
        self.table = table

    def judge(self, state):
        d = self.table.distance(state)
        if d is None:
            raise JudgeUnavailable("state outside the exact table")
        dist = [0.0] * DISTANCES
        dist[d] = 1.0
        reducing = self.table.reducing_moves(state)
        policy = [0.0] * MOVES
        if reducing:
            share = 1.0 / len(reducing)
            for m in reducing:
                policy[m] = share
        else:
            policy = [1.0 / MOVES] * MOVES
        return tuple(dist), tuple(policy)


class StudentJudge:
    """A trained student, with the view and summary dials.

    The view dial averages the distance distribution over the
    first V of the cube's 24 proper rotations (claybabe's dial
    runs over the 48-element group including mirrors; this
    laboratory's core derives the 24 proper rotations, and the
    difference is stated wherever the dial is read). The policy
    is read at the first view only, in the state's own frame;
    the distance head is the head the dial in claybabe's
    benchmarks steadies, and it is the head this dial turns here.
    """

    name = "student"

    def __init__(self, student, views=1, summary="ev", q=0.25):
        if not 1 <= views <= len(cube.ROTATION_GATHERS):
            raise ValueError("views out of range")
        self.student = student
        self.views = views
        self.summary = summary
        self.q = q

    def judge(self, state):
        dist_acc = [0.0] * DISTANCES
        policy = None
        for v in range(self.views):
            viewed = cube.apply_gather(state, cube.ROTATION_GATHERS[v])
            dist, pol = self.student.judge(viewed)
            for k in range(DISTANCES):
                dist_acc[k] += dist[k] / self.views
            if policy is None:
                policy = pol
        return tuple(dist_acc), policy

    def heuristic(self, state):
        dist, _policy = self.judge(state)
        return summarise(dist, self.summary, self.q)


class GeodeTeacherJudge:
    """claybabe's published GEODE model, as a judge.

    Written against the evaluator shape his repository publishes
    (a distance PMF and a policy per state, batched). It is not
    runnable in this tree: the weights are a file in his
    repository, and this laboratory has not taken the step of
    loading third-party weights. measure.CLAIM_REGISTRY records
    the standing. When that step is authorised, this class is
    where it lands, and claim one becomes runnable without the
    harness changing at all.
    """

    views = 4  # his published benchmark reading: 4-view consensus
    name = "geode-teacher"

    def __init__(self, repo_path=None):
        self.repo_path = repo_path

    def judge(self, state):
        raise JudgeUnavailable(
            "the GEODE teacher's weights live in claybabe's "
            "repository and have not been loaded in this tree; "
            "see measure.CLAIM_REGISTRY claim one")
