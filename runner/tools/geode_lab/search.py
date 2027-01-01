"""Weighted A* over a judge, with the plan's accounting.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The search is shaped after claybabe's published benchmark solver:
a weighted A* (his astar reading ran at weight 3.0) with canonical
opposite-face pruning, guided by a scalar summary of the judge's
distance distribution and ordered within a priority by the
judge's policy. Two honest differences from his solver stand.
His runs batched on a graphics card (his B is 512 states judged
per pass); this laboratory's runs serially on a processor, one
state per judgement. And his solutions are reduced to canonical
normal form before verification; these are verified as they
stand, which is the stronger check on the path itself.

The accounting follows the test plan's honesty standards.
Positions examined counts the states the search took off its
frontier. Neural evaluations counts every judgement the network
(or the exact table) was asked for, multiplied by the views each
judgement averaged, so a consensus reading cannot hide its cost
inside a single position count. A run that reaches its expansion
cap is reported as censored, with the count of positions left
unsolved standing beside it, never averaged away.
"""

import heapq

from . import cube
from .judges import JudgeUnavailable, summarise

_OPPOSITE = {0: 3, 3: 0, 1: 4, 4: 1, 2: 5, 5: 2}


def _canonical_ok(prev_move, move):
    """Canonical pruning: no face twice in a row, and opposite
    faces only in increasing face order, so each state is reached
    by one canonical path shape."""
    if prev_move is None:
        return True
    prev_face, face = prev_move // 3, move // 3
    if face == prev_face:
        return False
    if _OPPOSITE[prev_face] == face and face < prev_face:
        return False
    return True


class SolveReading:
    def __init__(self):
        self.solved = False
        self.censored = False
        self.path = None
        self.positions_examined = 0
        self.states_judged = 0
        self.neural_evals = 0
        self.excess_moves = None

    def as_dict(self, exact_distance=None):
        return {
            "solved": self.solved,
            "censored": self.censored,
            "path_length": None if self.path is None else len(self.path),
            "positions_examined": self.positions_examined,
            "states_judged": self.states_judged,
            "neural_evals": self.neural_evals,
            "excess_moves": (None if exact_distance is None or self.path is None
                             else len(self.path) - exact_distance),
        }


def solve(start, judge, weight=3.0, summary="ev", q=0.25,
          max_expansions=200000, exact_distance=None):
    """Solve start to solved under judge, or report the censoring.

    The judge is any object with judge(state) -> (dist, policy)
    and a views attribute. Returns a SolveReading whose path, when
    present, is verified against the group before it is returned:
    a path that does not compose to solved is a defect in this
    code, and it raises rather than reporting.
    """
    reading = SolveReading()
    if cube.is_solved(start):
        reading.solved = True
        reading.path = []
        reading.excess_moves = 0 if exact_distance is not None else None
        return reading

    cache = {}

    def judged(state):
        if state not in cache:
            cache[state] = judge.judge(state)
            reading.states_judged += 1
            reading.neural_evals += getattr(judge, "views", 1)
        return cache[state]

    dist0, _ = judged(start)
    h0 = summarise(dist0, summary, q)
    # Frontier entries: (f, -policy preference, g, state, path).
    frontier = [(weight * h0, 0.0, 0, start, ())]
    best_g = {start: 0}
    expansions = 0
    while frontier:
        _f, _pref, g, state, path = heapq.heappop(frontier)
        if g > best_g.get(state, 1 << 30):
            continue
        reading.positions_examined += 1
        if cube.is_solved(state):
            check = cube.apply_sequence(start, list(path))
            if not cube.is_solved(check):
                raise AssertionError("search returned an unverified path")
            reading.solved = True
            reading.path = list(path)
            if exact_distance is not None:
                reading.excess_moves = len(path) - exact_distance
            return reading
        expansions += 1
        if expansions > max_expansions:
            reading.censored = True
            return reading
        _dist, policy = judged(state)
        prev = path[-1] if path else None
        children = []
        for move in range(18):
            if not _canonical_ok(prev, move):
                continue
            ns = cube.apply_move(state, move)
            ng = g + 1
            if ng < best_g.get(ns, 1 << 30):
                best_g[ns] = ng
                children.append((move, ns, ng))
        for move, ns, ng in children:
            try:
                ndist, _np = judged(ns)
            except JudgeUnavailable:
                # A judge that holds no label for this state (the
                # exact judge beyond its table) cannot price it, so
                # the child is not pushed. For the exact judge the
                # skip is safe: a shortest path from a tabled state
                # descends through tabled states only.
                continue
            nh = summarise(ndist, summary, q)
            heapq.heappush(frontier, (ng + weight * nh, -policy[move],
                                      ng, ns, path + (move,)))
    reading.censored = True
    return reading


def solve_to_target(start, start_sequence, target_sequence, judge,
                    **kwargs):
    """The any-target reduction, as a standing check.

    A target named by a sequence from solved is folded into the
    start by the group's own inverse: the relative state is
    T^-1 S, built by applying the start's sequence to the inverse
    target's pattern. A path solving the relative state is then
    itself a path from the start to the target (the algebra is
    associativity: T^-1 S p = e gives S p = T), so no suffix is
    appended; the landing is verified against the target before
    the path is returned.
    """
    target_inverse = cube.apply_sequence(
        cube.SOLVED, cube.inverse_sequence(target_sequence))
    relative = cube.apply_sequence(target_inverse, start_sequence)
    reading = solve(relative, judge, **kwargs)
    if not reading.solved:
        return reading, None
    path = reading.path
    landed = cube.apply_sequence(start, path)
    target = cube.apply_sequence(cube.SOLVED, target_sequence)
    if landed != target:
        raise AssertionError("any-target path did not land on its target")
    return reading, path
