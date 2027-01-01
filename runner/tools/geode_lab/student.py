"""A small student network over the pair features, in pure Python.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The student is a single-hidden-layer perceptron over claybabe's
1,431 pair features, with two heads in his shape: a 21-way
distance distribution and an 18-way move policy. (His teacher's
backbone is two hidden layers of 4,096 and 2,048 at 14.3 million
parameters; the student shape here is deliberately the small,
legible end of the size question, and its sizes are stated beside
every reading it produces.) The first layer is computed sparsely:
a state activates exactly 216 features, so the layer sums the 216
named rows rather than multiplying by the 1,431.

Weights are initialised from the laboratory's own SplitMix64
stream, so a size and a seed name a student exactly, on any
machine. Training is hand-written backpropagation in distill.py;
this module holds the forward pass, the backward pass, and the
parameter accounting.
"""

import math
from array import array

from .features import FEATURE_COUNT, active_features
from .suites import SplitMix64

DISTANCES = 21
MOVES = 18

# The student sizes this laboratory reads. Parameter counts are
# computed, not asserted, in parameter_count() and stated in the
# readings.
SIZES = {"pocket": 48, "small": 192, "mid": 512}


def _gauss(rng):
    u1 = max(rng.next() / float(1 << 64), 1e-12)
    u2 = rng.next() / float(1 << 64)
    return math.sqrt(-2.0 * math.log(u1)) * math.cos(2.0 * math.pi * u2)


class Student:
    def __init__(self, hidden, seed=7101):
        self.hidden = hidden
        rng = SplitMix64(seed)
        scale1 = math.sqrt(2.0 / FEATURE_COUNT)
        self.w1 = [array("d", (_gauss(rng) * scale1
                               for _ in range(hidden)))
                   for _ in range(FEATURE_COUNT)]
        self.b1 = array("d", [0.0] * hidden)
        scale2 = math.sqrt(2.0 / hidden)
        self.wd = [array("d", (_gauss(rng) * scale2
                               for _ in range(DISTANCES)))
                   for _ in range(hidden)]
        self.bd = array("d", [0.0] * DISTANCES)
        self.wp = [array("d", (_gauss(rng) * scale2
                               for _ in range(MOVES)))
                   for _ in range(hidden)]
        self.bp = array("d", [0.0] * MOVES)
        self._cache = None

    def parameter_count(self):
        h = self.hidden
        return (FEATURE_COUNT * h + h + h * DISTANCES + DISTANCES
                + h * MOVES + MOVES)

    def forward(self, features):
        """Run the network on a state's active feature indices.

        Returns (dist_probs, policy_probs); the intermediates are
        kept for backward().
        """
        h = self.hidden
        pre = list(self.b1)
        for idx in features:
            row = self.w1[idx]
            for j in range(h):
                pre[j] += row[j]
        act = [x if x > 0.0 else 0.0 for x in pre]
        dl = list(self.bd)
        pl = list(self.bp)
        for j in range(h):
            a = act[j]
            if a == 0.0:
                continue
            rowd = self.wd[j]
            rowp = self.wp[j]
            for k in range(DISTANCES):
                dl[k] += a * rowd[k]
            for k in range(MOVES):
                pl[k] += a * rowp[k]
        dist = _softmax(dl)
        policy = _softmax(pl)
        self._cache = (features, pre, act, dist, policy)
        return dist, policy

    def judge(self, state):
        return self.forward(active_features(state))

    def backward(self, dz_dist, dz_policy, grads):
        """Accumulate parameter gradients into grads.

        dz_dist and dz_policy are the gradients of the loss with
        respect to the two heads' logits, for the state of the
        last forward() call. grads is a dict of zeroed buffers in
        the shapes zero_grads() returns.
        """
        features, pre, act, _dist, _policy = self._cache
        h = self.hidden
        dh = [0.0] * h
        for j in range(h):
            if act[j] == 0.0:
                continue
            rowd = self.wd[j]
            rowp = self.wp[j]
            gd = grads["wd"][j]
            gp = grads["wp"][j]
            acc = 0.0
            for k in range(DISTANCES):
                gd[k] += act[j] * dz_dist[k]
                acc += dz_dist[k] * rowd[k]
            for k in range(MOVES):
                gp[k] += act[j] * dz_policy[k]
                acc += dz_policy[k] * rowp[k]
            dh[j] = acc
        for k in range(DISTANCES):
            grads["bd"][k] += dz_dist[k]
        for k in range(MOVES):
            grads["bp"][k] += dz_policy[k]
        for idx in features:
            grow = grads["w1"][idx]
            for j in range(h):
                if pre[j] > 0.0:
                    grow[j] += dh[j]
        for j in range(h):
            if pre[j] > 0.0:
                grads["b1"][j] += dh[j]

    def zero_grads(self):
        h = self.hidden
        return {
            "w1": [array("d", [0.0]) * h for _ in range(FEATURE_COUNT)],
            "b1": array("d", [0.0]) * h,
            "wd": [array("d", [0.0]) * DISTANCES for _ in range(h)],
            "bd": array("d", [0.0]) * DISTANCES,
            "wp": [array("d", [0.0]) * MOVES for _ in range(h)],
            "bp": array("d", [0.0]) * MOVES,
        }

    def apply_grads(self, grads, velocity, lr, momentum=0.9,
                    weight_decay=0.0, w1_rows=None):
        """One SGD-with-momentum step, in place.

        When w1_rows is given, only those first-layer rows are
        stepped; the velocity of an untouched row is left as it
        stands and resumes when the row is next touched. The
        triangle pass in distill.py steps this way, because it
        updates from a single pair of states and a dense step over
        all 1,431 rows per pair would cost more than the training
        it serves. The batch path steps densely.
        """
        def step(param, grad, vel):
            for i in range(len(param)):
                vel[i] = momentum * vel[i] - lr * (grad[i] + weight_decay * param[i])
                param[i] += vel[i]

        if w1_rows is None:
            w1_rows = range(len(self.w1))
        for idx in w1_rows:
            step(self.w1[idx], grads["w1"][idx], velocity["w1"][idx])
        for rows_p, rows_g, rows_v in (
                (self.wd, grads["wd"], velocity["wd"]),
                (self.wp, grads["wp"], velocity["wp"])):
            for p, g, v in zip(rows_p, rows_g, rows_v):
                step(p, g, v)
        step(self.b1, grads["b1"], velocity["b1"])
        step(self.bd, grads["bd"], velocity["bd"])
        step(self.bp, grads["bp"], velocity["bp"])

    def zero_velocity(self):
        return self.zero_grads()


def _softmax(logits):
    top = max(logits)
    exps = [math.exp(x - top) for x in logits]
    total = sum(exps)
    return [e / total for e in exps]
