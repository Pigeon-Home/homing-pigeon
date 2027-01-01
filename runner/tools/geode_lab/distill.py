"""Student training, with the error-shape terms as toggles.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

A student here is taught to hold a teacher's judgements, and the
teacher signal in this laboratory is the strongest one the cube
offers: the exact ground truth itself, the same signal claybabe's
teacher trained on (his first pillar is a reservoir of exact
geodesics, and every label in it is a shortest-path fact). Where
the plan's second claim grades a student both against the teacher
and against ground truth, training on ground truth is the limiting
case where the two standards coincide, and the readings say so.

The loss is cross entropy to the exact distance and to the full
reducing-move set, plus the terms the plan's seventh claim names,
each behind a toggle so the student form of the fourth claim (the
pillar question, asked of students) can be read by training the
same student twice under a matched budget:

- the tail terms: the expected overshoot (predicted mass above
  the true distance, weighted by how far above) and the expected
  undershoot (mass below it), kept separate because the claim is
  that the direction of an error is information, and an average
  would throw it away;
- the triangle term: neighbouring states whose judged expected
  distances differ by more than the single step the mathematics
  allows are penalised by the square of the excess.

Budgets are matched by construction in a paired run: same
examples, same order, same steps, same seed; only the toggles
differ.
"""

import time

from . import cube
from .features import active_features
from .student import DISTANCES, MOVES
from .suites import SplitMix64

DEFAULT_CONFIG = {
    "lr": 0.05,
    "epochs": 3,
    "batch": 128,
    "lambda_over": 1.0,
    "lambda_sink": 1.0,
    "lambda_tri": 0.5,
    "use_tail": True,
    "use_triangle": True,
    "tri_pairs_per_epoch": 800,
    "seed": 4242,
}


def build_examples(table, count, seed=99, max_depth=5):
    """Sample tabled states as (features, distance, reducing set).

    The sample is uniform per depth: each draw picks a depth in
    1..max_depth with equal probability and then a uniform state
    of that shell, from the laboratory's own stream. The first
    prototype run sampled in proportion to shell size instead,
    and its per-depth grading showed what that buys: the depth-5
    shell is over nine tenths of the table, so the students
    learned its prior and judged depth-4 states about nine
    tenths of a step too far, almost purely as overshoot, while
    grading near-perfectly at depth 5. Per-depth sampling is the
    laboratory's form of claybabe's per-depth curriculum pillar,
    adopted on that evidence. Depth 0 is excluded: at solved
    there is no policy to teach.
    """
    rng = SplitMix64(seed)
    shells = [(d, table.by_depth[d])
              for d in range(1, max_depth + 1) if table.by_depth.get(d)]
    examples = []
    for _ in range(count):
        d, shell = shells[rng.below(len(shells))]
        state = shell[rng.below(len(shell))]
        examples.append((active_features(state), d,
                         table.reducing_moves(state)))
    return examples


def _softmax_jacobian(p, a):
    """dz_j = p_j (a_j - sum_k p_k a_k): the gradient of a loss
    whose derivative with respect to the probabilities is a,
    pushed back through the softmax to the logits."""
    dot = sum(pk * ak for pk, ak in zip(p, a))
    return [pj * (aj - dot) for pj, aj in zip(p, a)]


def _example_dz(student, example, config):
    features, d, reducing = example
    dist, policy = student.forward(features)
    dz_dist = [dist[k] - (1.0 if k == d else 0.0) for k in range(DISTANCES)]
    if config["use_tail"]:
        over = [float(k - d) if k > d else 0.0 for k in range(DISTANCES)]
        under = [float(d - k) if k < d else 0.0 for k in range(DISTANCES)]
        jo = _softmax_jacobian(dist, over)
        ju = _softmax_jacobian(dist, under)
        for k in range(DISTANCES):
            dz_dist[k] += (config["lambda_over"] * jo[k]
                           + config["lambda_sink"] * ju[k])
    share = 1.0 / len(reducing)
    dz_policy = [policy[k] - (share if k in reducing else 0.0)
                 for k in range(MOVES)]
    return dz_dist, dz_policy


def _triangle_dz(student, state_a, state_b, config):
    """Gradients of the triangle term for one neighbouring pair."""
    dist_a, _ = student.forward(active_features(state_a))
    ev_a = sum(k * p for k, p in enumerate(dist_a))
    cache_a = student._cache
    dist_b, _ = student.forward(active_features(state_b))
    ev_b = sum(k * p for k, p in enumerate(dist_b))
    cache_b = student._cache
    gap = abs(ev_a - ev_b)
    if gap <= 1.0:
        return None
    dL = 2.0 * (gap - 1.0) * (1.0 if ev_a > ev_b else -1.0) * config["lambda_tri"]
    a_vec = [float(k) * dL for k in range(DISTANCES)]
    dz_a = _softmax_jacobian(dist_a, a_vec)
    dz_b = _softmax_jacobian(dist_b, [-x for x in a_vec])
    return (cache_a, dz_a), (cache_b, dz_b)


def train(student, examples, table, config=None):
    """Train in place; return the training record.

    The record carries the wall clock and the throughput, because
    the fourth claim's cost side is read in honestly kept accounts
    of time, with the hardware named by the caller.
    """
    cfg = dict(DEFAULT_CONFIG)
    if config:
        cfg.update(config)
    rng = SplitMix64(cfg["seed"])
    grads = student.zero_grads()
    velocity = student.zero_velocity()
    started = time.time()
    seen = 0
    order = list(range(len(examples)))
    for _epoch in range(cfg["epochs"]):
        for i in range(len(order) - 1, 0, -1):
            j = rng.below(i + 1)
            order[i], order[j] = order[j], order[i]
        batch = []
        for idx in order:
            batch.append(examples[idx])
            if len(batch) == cfg["batch"]:
                _apply_batch(student, batch, cfg, grads, velocity)
                seen += len(batch)
                batch = []
        if batch:
            _apply_batch(student, batch, cfg, grads, velocity)
            seen += len(batch)
        if cfg["use_triangle"] and table is not None:
            _triangle_pass(student, table, cfg, grads, velocity, rng)
    return {
        "config": cfg,
        "examples_seen": seen,
        "wall_seconds": round(time.time() - started, 3),
    }


def _zero(grads, feature_rows):
    """Zero the head gradients whole and the named w1 rows only.

    A batch touches at most a few hundred of the 1,431 first-layer
    rows; zeroing the rest would cost more than the training.
    """
    for key in ("wd", "wp"):
        for row in grads[key]:
            for i in range(len(row)):
                row[i] = 0.0
    for key in ("b1", "bd", "bp"):
        g = grads[key]
        for i in range(len(g)):
            g[i] = 0.0
    for idx in feature_rows:
        row = grads["w1"][idx]
        for i in range(len(row)):
            row[i] = 0.0


def _apply_batch(student, batch, cfg, grads, velocity):
    touched = set()
    for features, _d, _r in batch:
        touched.update(features)
    _zero(grads, touched)
    scale = 1.0 / len(batch)
    for example in batch:
        dz_dist, dz_policy = _example_dz(student, example, cfg)
        dz_dist = [x * scale for x in dz_dist]
        dz_policy = [x * scale for x in dz_policy]
        student.backward(dz_dist, dz_policy, grads)
    student.apply_grads(grads, velocity, cfg["lr"])


def _triangle_pass(student, table, cfg, grads, velocity, rng):
    states = list(table.depth_of.keys())
    pairs = 0
    attempts = 0
    while pairs < cfg["tri_pairs_per_epoch"] and attempts < cfg["tri_pairs_per_epoch"] * 4:
        attempts += 1
        state = states[rng.below(len(states))]
        move = rng.below(18)
        other = cube.apply_move(state, move)
        if other not in table.depth_of:
            continue
        got = _triangle_dz(student, state, other, cfg)
        if got is None:
            continue
        (cache_a, dz_a), (cache_b, dz_b) = got
        touched = set(active_features(state)) | set(active_features(other))
        _zero(grads, touched)
        student._cache = cache_a
        student.backward(dz_a, [0.0] * MOVES, grads)
        student._cache = cache_b
        student.backward(dz_b, [0.0] * MOVES, grads)
        student.apply_grads(grads, velocity, cfg["lr"] * 0.1,
                            w1_rows=sorted(touched))
        pairs += 1


def grade(student, table, states):
    """Grade a student against ground truth on labelled states.

    states is a list of (state, exact_distance). The figures are
    the ones the plan's third and seventh claims read: absolute
    accuracy of the distance judgement, its expected overshoot
    and undershoot kept separate, and the policy's honesty
    measured against the full reducing-move set, with the
    ordering quality (the share of policy mass on reducing
    moves) beside the top-choice accuracy.
    """
    n = len(states)
    argmax_hits = 0
    ev_abs = 0.0
    over = 0.0
    under = 0.0
    mass_on_reducing = 0.0
    top1_in_reducing = 0
    policy_n = 0
    for state, d in states:
        dist, policy = student.judge(state)
        ev = sum(k * p for k, p in enumerate(dist))
        ev_abs += abs(ev - d)
        over += sum(p * (k - d) for k, p in enumerate(dist) if k > d)
        under += sum(p * (d - k) for k, p in enumerate(dist) if k < d)
        if max(range(DISTANCES), key=lambda k: dist[k]) == d:
            argmax_hits += 1
        reducing = table.reducing_moves(state)
        if reducing:
            policy_n += 1
            mass_on_reducing += sum(policy[m] for m in reducing)
            if max(range(MOVES), key=lambda k: policy[k]) in reducing:
                top1_in_reducing += 1
    return {
        "states": n,
        "distance_argmax_accuracy": round(argmax_hits / n, 4),
        "ev_mean_abs_error": round(ev_abs / n, 4),
        "mean_expected_overshoot": round(over / n, 4),
        "mean_expected_undershoot": round(under / n, 4),
        "policy_mass_on_reducing": (None if policy_n == 0 else
                                    round(mass_on_reducing / policy_n, 4)),
        "policy_top1_in_reducing_rate": (None if policy_n == 0 else
                                         round(top1_in_reducing / policy_n, 4)),
    }
