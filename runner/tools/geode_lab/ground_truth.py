"""Exact ground truth from breadth-first search over the group.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The cube supplies exact distances freely, at the depths a
breadth-first search from solved can reach. This module builds
that table to a stated depth and answers the questions the test
plan grades against: the exact distance of a tabled state, the
full set of moves that reduce a state's distance (the policy's
ground truth is that whole set, never one canonical move, per the
plan's third claim), and a geodesic for a tabled state, recovered
by walking downhill through the table. A state outside the table
has no exact label here and the module says so by returning None;
nothing in the laboratory guesses a label it does not hold.
"""

from . import cube


class DistanceTable:
    """Exact HTM distances for every state within a built depth."""

    def __init__(self, max_depth):
        self.max_depth = max_depth
        self.depth_of = {cube.SOLVED: 0}
        frontier = [cube.SOLVED]
        for depth in range(1, max_depth + 1):
            nxt = []
            for state in frontier:
                for move in range(18):
                    ns = cube.apply_move(state, move)
                    if ns not in self.depth_of:
                        self.depth_of[ns] = depth
                        nxt.append(ns)
            frontier = nxt
        self.by_depth = {}
        for state, d in self.depth_of.items():
            self.by_depth.setdefault(d, []).append(state)

    def __len__(self):
        return len(self.depth_of)

    def distance(self, state):
        """The exact distance, or None when the state is not tabled."""
        return self.depth_of.get(state)

    def reducing_moves(self, state):
        """The full set of moves taking state one step closer.

        Defined for a tabled state: the moves whose image has exact
        distance one less. The empty set at solved.
        """
        d = self.depth_of.get(state)
        if d is None:
            return None
        if d == 0:
            return frozenset()
        return frozenset(m for m in range(18)
                         if self.depth_of.get(cube.apply_move(state, m)) == d - 1)

    def geodesic(self, state):
        """One shortest move sequence from state to solved.

        Recovered by walking downhill; its length is the exact
        distance, and every contiguous subword of it is itself a
        geodesic between its own endpoints, which is the reservoir
        property claybabe's first pillar rests on.
        """
        d = self.depth_of.get(state)
        if d is None:
            return None
        path = []
        cur = state
        while d > 0:
            for m in range(18):
                ns = cube.apply_move(cur, m)
                if self.depth_of.get(ns) == d - 1:
                    path.append(m)
                    cur = ns
                    d -= 1
                    break
        return path
