#!/usr/bin/env python3
"""The fuzz funnel ranker: a learned ranker for the fuzz funnel.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The one candidate the GPU match test picked (docs/infrastructure-
documents/project/gpu-candidate-match-research-2026-11-28.md): a
small model trained on the project's own recorded fuzz outcomes,
batch scoring candidate inputs and handing the CPU fleet a ranked
queue. The technique pattern is claybabe's, from claybabe/neuralcube:
train on exactly labelled outcomes, never score candidates one at a
time (always present the whole frontier in one batched pass), and let
exact machinery judge everything the model proposes. His cube, his
weights and his code stayed in his repository; what stands here is
the shape, rebuilt in the project's own stack: pure Python, no ML
framework, no imports beyond the standard library, because the tree
carries no ML imports and this tool adds none.

Labels come from the de_dust corpus record (runner/tests/de_dust):
each entry carries `arcs`, the count of line arcs the entry reached
first. The gain is 1 when arcs is above 0 (the entry witnessed
something new) and 0 when arcs is 0 (it re-witnessed the known).

The loss is the one the KL research note settled for this surface
(docs/infrastructure-documents/project/clayton-kl-ranker-research-
2026-11-28.md): forward KL from a soft teacher at queue level, the
ListNet shape. For one target's queue the teacher is p_i
proportional to exp(gain_i / T); the student is the softmax of the
scores over the same queue. Minimising forward KL over the model is
minimising cross entropy to that teacher, and forward KL is the
mass covering direction: the student is punished wherever the
teacher has mass and the student has none, which is the funnel's
expensive error. The hard label reduction, binary cross entropy per
candidate, stands beside it as the `bce` configuration, exactly
where the note put it.

Augmentation: none, on purpose. A transform may carry a label only
where label preservation is proved (the theorem rule of the same
note). No transform of a fuzz input is proved outcome preserving for
these targets, so the registry below admits a transform only with a
proof note attached, and it stands empty.

    python runner/tools/fuzz_ranker.py evaluate [--corpus DIR]
        [--loss kl|bce] [--epochs N] [--temperature T]
        [--exclude-seeds]
    python runner/tools/fuzz_ranker.py fields
"""

import argparse
import glob
import json
import math
import os
import sys
import time

STAMP = "00000000-muse-7e57-d0c5-58316a922026"

DEFAULT_TEMPERATURE = 1.0
DEFAULT_EPOCHS = 300
DEFAULT_LR = 0.5
DEFAULT_L2 = 1e-3
MIN_TARGET_ENTRIES = 4


# ----------------------------------------------------------------
# Corpus loading
# ----------------------------------------------------------------

class Entry(object):
    """One recorded fuzz outcome, as the corpus record carries it."""

    __slots__ = ("target", "kind", "mutator", "parent", "data",
                 "arcs", "order")

    def __init__(self, target, kind, mutator, parent, data, arcs,
                 order):
        self.target = target
        self.kind = kind
        self.mutator = mutator
        self.parent = parent
        self.data = data
        self.arcs = arcs
        self.order = order

    @property
    def gain(self):
        """1.0 when the entry witnessed something new, else 0.0."""
        return 1.0 if self.arcs > 0 else 0.0

    @property
    def raw_text(self):
        """The input as text: the data itself when it is a string,
        else its canonical JSON rendering. A payload nested past
        the interpreter's own recursion limit falls back to repr:
        a field of the ranker must be total on hostile inputs."""
        if isinstance(self.data, str):
            return self.data
        try:
            return json.dumps(self.data, sort_keys=True)
        except RecursionError:
            return repr(self.data)


def load_corpus(corpus_dir):
    """Every recorded entry of the corpus, in stream order.

    Stream order is targets sorted by file name, entries in file
    order inside each target (the order the corpus grew in). The
    run log (runs.jsonl) and any .crashes.jsonl file are not funnel
    stream and are skipped. The first line of each file is a header
    and is skipped; a line without an `arcs` field is not an entry.
    """
    entries = []
    paths = sorted(glob.glob(os.path.join(corpus_dir, "*.jsonl")))
    for path in paths:
        name = os.path.basename(path)
        if name == "runs.jsonl" or ".crashes." in name:
            continue
        target = name[:-len(".jsonl")]
        with open(path, "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if not line:
                    continue
                rec = json.loads(line)
                if "arcs" not in rec or "data" not in rec:
                    continue
                entries.append(Entry(
                    target=target,
                    kind=rec.get("kind", ""),
                    mutator=rec.get("mutator", ""),
                    parent=rec.get("from", ""),
                    data=rec["data"],
                    arcs=rec["arcs"],
                    order=len(entries)))
    return entries


def exclude_seed_entries(entries):
    """The eligible population: every entry the is-seed test does
    not call a seed. The funnel already ran the seeds, so a queue
    that still holds them ranks a population the funnel will never
    meet, and on the kept corpus the label is nearly the not-a-seed
    boolean itself. Returns (kept, removed_count); stream order is
    preserved."""
    kept = [e for e in entries if not f_is_seed(e)]
    return kept, len(entries) - len(kept)


def split_by_time(entries):
    """Earlier half trains, later half tests, per target.

    No shuffling across the split. A target with fewer than
    MIN_TARGET_ENTRIES entries goes entirely to training. Returns
    (train, test, train_only_targets).
    """
    by_target = {}
    for e in entries:
        by_target.setdefault(e.target, []).append(e)
    train, test, train_only = [], [], []
    for target in sorted(by_target):
        rows = by_target[target]
        if len(rows) < MIN_TARGET_ENTRIES:
            train.extend(rows)
            train_only.append(target)
            continue
        half = len(rows) // 2
        train.extend(rows[:half])
        test.extend(rows[half:])
    train.sort(key=lambda e: e.order)
    test.sort(key=lambda e: e.order)
    return train, test, train_only


# ----------------------------------------------------------------
# Features: the fixed field list. Every field is a function of the
# entry alone, computable before the entry is run. The tests pin
# each field on its own (one test per field).
# ----------------------------------------------------------------

def _bytes_of(entry):
    return entry.raw_text.encode("utf-8", "replace")


def _json_value(entry):
    try:
        return json.loads(entry.raw_text), True
    except (ValueError, TypeError, RecursionError):
        return None, False


DEPTH_CAP = 64


def _json_depth(value):
    """Nesting depth, computed with an explicit stack and capped
    at DEPTH_CAP. The funnel's inputs are adversarial by design:
    a recursive walk of a deeply nested input is a crash the
    corpus already contains, so this field is iterative and the
    cap is part of its definition."""
    depth = 0
    stack = [(value, 0)]
    while stack:
        node, d = stack.pop()
        if isinstance(node, dict):
            depth = max(depth, d + 1)
            if d + 1 >= DEPTH_CAP:
                return DEPTH_CAP
            for v in node.values():
                stack.append((v, d + 1))
        elif isinstance(node, list):
            depth = max(depth, d + 1)
            if d + 1 >= DEPTH_CAP:
                return DEPTH_CAP
            for v in node:
                stack.append((v, d + 1))
    return depth


def _json_leaves(value, kind):
    count = 0
    stack = [value]
    while stack:
        node = stack.pop()
        if isinstance(node, dict):
            stack.extend(node.values())
        elif isinstance(node, list):
            stack.extend(node)
        elif kind == "number" and isinstance(node, (int, float)) \
                and not isinstance(node, bool):
            count += 1
        elif kind == "string" and isinstance(node, str):
            count += 1
    return count


def f_log_len(e):
    return math.log1p(len(_bytes_of(e)))


def f_entropy(e):
    data = _bytes_of(e)
    if not data:
        return 0.0
    counts = [0] * 256
    for b in data:
        counts[b] += 1
    n = float(len(data))
    ent = 0.0
    for c in counts:
        if c:
            p = c / n
            ent -= p * math.log2(p)
    return ent


def _frac(e, pred):
    data = _bytes_of(e)
    if not data:
        return 0.0
    return sum(1 for b in data if pred(b)) / float(len(data))


def f_frac_digit(e):
    return _frac(e, lambda b: 0x30 <= b <= 0x39)


def f_frac_alpha(e):
    return _frac(e, lambda b: (0x41 <= b <= 0x5A) or
                 (0x61 <= b <= 0x7A))


def f_frac_space(e):
    return _frac(e, lambda b: b in (0x20, 0x09, 0x0D, 0x0A))


def f_frac_punct(e):
    return _frac(e, lambda b: (0x21 <= b <= 0x2F) or
                 (0x3A <= b <= 0x40) or (0x5B <= b <= 0x5E) or
                 b == 0x60 or (0x7B <= b <= 0x7E))


def f_frac_control(e):
    return _frac(e, lambda b: b < 0x09 or b in (0x0B, 0x0C) or
                 (0x0E <= b <= 0x1F) or b == 0x7F)


def f_frac_high(e):
    return _frac(e, lambda b: b >= 0x80)


def f_distinct_bytes(e):
    return len(set(_bytes_of(e))) / 256.0


def f_has_nul(e):
    return 1.0 if b"\x00" in _bytes_of(e) else 0.0


def f_bookend_symbol(e):
    data = _bytes_of(e)
    if not data:
        return 0.0
    punct = lambda b: (0x21 <= b <= 0x2F) or (0x3A <= b <= 0x40) or \
        (0x5B <= b <= 0x5E) or b == 0x60 or (0x7B <= b <= 0x7E)
    return 1.0 if (punct(data[0]) or punct(data[-1])) else 0.0


def f_is_json(e):
    return 1.0 if _json_value(e)[1] else 0.0


def f_json_top_keys(e):
    value, ok = _json_value(e)
    if ok and isinstance(value, dict):
        return float(len(value))
    return 0.0


def f_json_depth(e):
    value, ok = _json_value(e)
    return float(_json_depth(value)) if ok else 0.0


def f_json_numbers(e):
    value, ok = _json_value(e)
    return float(_json_leaves(value, "number")) if ok else 0.0


def f_json_strings(e):
    value, ok = _json_value(e)
    return float(_json_leaves(value, "string")) if ok else 0.0


def f_has_sig_key(e):
    value, ok = _json_value(e)
    return 1.0 if (ok and isinstance(value, dict)
                   and "sig" in value) else 0.0


def f_kind_payload(e):
    return 1.0 if e.kind == "payload" else 0.0


def f_is_seed(e):
    return 1.0 if (e.mutator == "seed"
                   or e.parent.startswith("seed")) else 0.0


SCALAR_FIELDS = [
    ("log_len", f_log_len),
    ("entropy", f_entropy),
    ("frac_digit", f_frac_digit),
    ("frac_alpha", f_frac_alpha),
    ("frac_space", f_frac_space),
    ("frac_punct", f_frac_punct),
    ("frac_control", f_frac_control),
    ("frac_high", f_frac_high),
    ("distinct_bytes", f_distinct_bytes),
    ("has_nul", f_has_nul),
    ("bookend_symbol", f_bookend_symbol),
    ("is_json", f_is_json),
    ("json_top_keys", f_json_top_keys),
    ("json_depth", f_json_depth),
    ("json_numbers", f_json_numbers),
    ("json_strings", f_json_strings),
    ("has_sig_key", f_has_sig_key),
    ("kind_payload", f_kind_payload),
    ("is_seed", f_is_seed),
]


class Featurizer(object):
    """The full field list: the scalar fields, then a one hot over
    the training targets, then a one hot over the training mutators.
    A target or mutator the training split never saw reads as all
    zeros: the model has no opinion about it beyond the scalars."""

    def __init__(self, train_entries):
        self.targets = sorted({e.target for e in train_entries})
        self.mutators = sorted({e.mutator for e in train_entries})
        self.names = ([name for name, _ in SCALAR_FIELDS]
                      + ["target=" + t for t in self.targets]
                      + ["mutator=" + m for m in self.mutators])
        self.dim = len(self.names)

    def vector(self, entry):
        vec = [fn(entry) for _, fn in SCALAR_FIELDS]
        vec.extend(1.0 if entry.target == t else 0.0
                   for t in self.targets)
        vec.extend(1.0 if entry.mutator == m else 0.0
                   for m in self.mutators)
        return vec

    def vectors(self, entries):
        """Featurise a whole list in one pass: the batched shape."""
        return [self.vector(e) for e in entries]


# ----------------------------------------------------------------
# Augmentation registry: the theorem rule, in code. A transform is
# admitted only with a proof note; the registry stands empty
# because no transform of a fuzz input is proved outcome preserving
# for these targets.
# ----------------------------------------------------------------

class Transform(object):
    def __init__(self, name, fn, proof_note):
        if not proof_note:
            raise ValueError(
                "transform %r refused: no proof note; a transform "
                "may carry a label only where label preservation "
                "is proved" % (name,))
        self.name = name
        self.fn = fn
        self.proof_note = proof_note


TRANSFORMS = []


def register_transform(name, fn, proof_note):
    t = Transform(name, fn, proof_note)
    TRANSFORMS.append(t)
    return t


# ----------------------------------------------------------------
# The model: a linear scorer, trained by full batch gradient
# descent. Deterministic: zero initialisation, no randomness, no
# shuffling, so a run is a function of the corpus record alone.
# ----------------------------------------------------------------

class Ranker(object):
    def __init__(self, dim):
        self.dim = dim
        self.w = [0.0] * dim
        self.b = 0.0
        self.mean = [0.0] * dim
        self.std = [1.0] * dim

    def _standardize(self, vec):
        return [(v - m) / s for v, m, s in
                zip(vec, self.mean, self.std)]

    def score(self, vec):
        x = self._standardize(vec)
        return self.b + sum(wi * xi for wi, xi in zip(self.w, x))

    def score_batch(self, vectors):
        """Score a whole list in one pass, returning the scores in
        the order of the input: the batched frontier discipline."""
        return [self.score(v) for v in vectors]


def _softmax(scores):
    top = max(scores)
    exps = [math.exp(s - top) for s in scores]
    total = sum(exps)
    return [v / total for v in exps]


def teacher_distribution(gains, temperature):
    """The soft teacher over one queue: p_i proportional to
    exp(gain_i / T). Sums to 1."""
    scaled = [g / temperature for g in gains]
    return _softmax(scaled)


def _fit_standardizer(ranker, vectors):
    n = len(vectors)
    dim = len(vectors[0])
    mean = [0.0] * dim
    for v in vectors:
        for i, x in enumerate(v):
            mean[i] += x
    mean = [m / n for m in mean]
    var = [0.0] * dim
    for v in vectors:
        for i, x in enumerate(v):
            var[i] += (x - mean[i]) ** 2
    std = []
    for i in range(dim):
        s = math.sqrt(var[i] / n)
        std.append(s if s > 0 else 1.0)
    ranker.mean = mean
    ranker.std = std


def train(ranker, entries, vectors, loss="kl",
          temperature=DEFAULT_TEMPERATURE, epochs=DEFAULT_EPOCHS,
          lr=DEFAULT_LR, l2=DEFAULT_L2):
    """Train on the training split. Groups are the per target
    queues for the KL loss; the BCE loss reads candidates one by
    one. Returns the final training loss."""
    if not vectors:
        return None
    _fit_standardizer(ranker, vectors)
    xs = [ranker._standardize(v) for v in vectors]
    gains = [e.gain for e in entries]
    groups = {}
    for i, e in enumerate(entries):
        groups.setdefault(e.target, []).append(i)
    final = None
    for _ in range(epochs):
        grad_w = [0.0] * len(ranker.w)
        grad_b = 0.0
        total_loss = 0.0
        if loss == "kl":
            parts = 0
            for target in sorted(groups):
                idx = groups[target]
                scores = [ranker.b + sum(ranker.w[j] * xs[i][j]
                            for j in range(len(ranker.w)))
                          for i in idx]
                p = teacher_distribution([gains[i] for i in idx],
                                         temperature)
                q = _softmax(scores)
                for k, i in enumerate(idx):
                    total_loss -= p[k] * math.log(max(q[k], 1e-300))
                    d = (q[k] - p[k]) / len(idx)
                    for j in range(len(ranker.w)):
                        grad_w[j] += d * xs[i][j]
                    grad_b += d
                parts += 1
            total_loss /= max(parts, 1)
            grad_w = [g / max(parts, 1) for g in grad_w]
            grad_b /= max(parts, 1)
        elif loss == "bce":
            n = len(xs)
            for i in range(n):
                s = ranker.b + sum(ranker.w[j] * xs[i][j]
                                   for j in range(len(ranker.w)))
                q = 1.0 / (1.0 + math.exp(-s)) if s > -700 else 0.0
                y = gains[i]
                total_loss -= (y * math.log(max(q, 1e-300))
                               + (1 - y) * math.log(max(1 - q,
                                                       1e-300)))
                d = (q - y) / n
                for j in range(len(ranker.w)):
                    grad_w[j] += d * xs[i][j]
                grad_b += d
            total_loss /= n
        else:
            raise ValueError("unknown loss %r" % (loss,))
        for j in range(len(ranker.w)):
            ranker.w[j] -= lr * (grad_w[j] + l2 * ranker.w[j])
        ranker.b -= lr * grad_b
        final = total_loss
    return final


# ----------------------------------------------------------------
# Evaluation
# ----------------------------------------------------------------

def top_decile(rows):
    """rows: list of (gain, tiebreak). Returns the top decile's
    size and witnessed new rate. The decile is at least 1."""
    k = max(1, int(math.ceil(0.1 * len(rows))))
    return k, sum(g for g, _ in rows[:k]) / float(k)


def mutator_table(train_entries, test_entries):
    """The free baseline on the same cut as the model.

    Each test row is scored by its mutator's positive rate on the
    training half. A mutator the training half never saw takes the
    training base rate. Ties break by stream order, so the figure
    is deterministic. Returns the pooled top-decile witnessed-new
    rate, and the median within-target lift on targets with at
    least 10 test rows. A target whose base rate is 0 has no lift.
    """
    sums = {}
    counts = {}
    for entry in train_entries:
        sums[entry.mutator] = sums.get(entry.mutator, 0.0) + entry.gain
        counts[entry.mutator] = counts.get(entry.mutator, 0) + 1
    total = sum(counts.values())
    overall = (sum(sums.values()) / float(total)) if total else 0.0
    rates = {name: sums[name] / float(counts[name]) for name in sums}

    def rate_of(entry):
        return rates.get(entry.mutator, overall)

    ranked = sorted(test_entries, key=lambda e: (-rate_of(e), e.order))
    _, pooled = top_decile([(e.gain, 0) for e in ranked])

    by_target = {}
    for entry in test_entries:
        by_target.setdefault(entry.target, []).append(entry)
    lifts = []
    for target in sorted(by_target):
        rows = by_target[target]
        base = sum(e.gain for e in rows) / float(len(rows))
        ordered = sorted(rows, key=lambda e: (-rate_of(e), e.order))
        _, trate = top_decile([(e.gain, 0) for e in ordered])
        if len(rows) >= 10 and base > 0:
            lifts.append(trate / base)
    lifts.sort()
    median = lifts[len(lifts) // 2] if lifts else None
    return pooled, median


def evaluate(corpus_dir, loss="kl", epochs=DEFAULT_EPOCHS,
             temperature=DEFAULT_TEMPERATURE, exclude_seeds=False):
    entries = load_corpus(corpus_dir)
    excluded_seeds = 0
    if exclude_seeds:
        entries, excluded_seeds = exclude_seed_entries(entries)
    train_entries, test_entries, train_only = split_by_time(entries)
    featurizer = Featurizer(train_entries)
    train_vectors = featurizer.vectors(train_entries)
    test_vectors = featurizer.vectors(test_entries)

    ranker = Ranker(featurizer.dim)
    t0 = time.time()
    final_loss = train(ranker, train_entries, train_vectors,
                       loss=loss, epochs=epochs,
                       temperature=temperature)
    train_seconds = time.time() - t0

    t0 = time.time()
    scores = ranker.score_batch(test_vectors)
    score_seconds = time.time() - t0
    per_second = (len(test_vectors) / score_seconds
                  if score_seconds > 0 else float("inf"))

    gains = [e.gain for e in test_entries]
    base_rate = sum(gains) / float(len(gains)) if gains else 0.0

    ranked = sorted(zip(gains, scores), key=lambda r: -r[1])
    k, decile_rate = top_decile(ranked)
    chrono = [(g, 0) for g in gains]
    _, chrono_rate = top_decile(chrono)
    table_rate, table_median = mutator_table(
        train_entries, test_entries)

    # Ranking quality: the Mann Whitney AUC over the test split.
    pos = [s for g, s in zip(gains, scores) if g > 0]
    neg = [s for g, s in zip(gains, scores) if g == 0]
    auc = None
    if pos and neg:
        wins = 0.0
        for ps in pos:
            for ns in neg:
                if ps > ns:
                    wins += 1.0
                elif ps == ns:
                    wins += 0.5
        auc = wins / (len(pos) * len(neg))

    per_target = {}
    by_target = {}
    for e, s in zip(test_entries, scores):
        by_target.setdefault(e.target, []).append((e.gain, s))
    lifts = []
    for target in sorted(by_target):
        rows = by_target[target]
        tg = [g for g, _ in rows]
        tbase = sum(tg) / float(len(tg))
        _, trate = top_decile(sorted(rows, key=lambda r: -r[1]))
        lift = (trate / tbase) if tbase > 0 else None
        per_target[target] = {
            "n": len(rows), "base_rate": tbase,
            "decile_rate": trate, "lift": lift}
        if len(rows) >= 10 and lift is not None:
            lifts.append(lift)
    lifts.sort()
    median_lift = (lifts[len(lifts) // 2] if lifts else None)

    return {
        "exclude_seeds": bool(exclude_seeds),
        "excluded_seeds": excluded_seeds,
        "entries": len(entries),
        "targets": len({e.target for e in entries}),
        "train": len(train_entries),
        "test": len(test_entries),
        "train_only_targets": train_only,
        "train_positives": int(sum(e.gain for e in train_entries)),
        "test_positives": int(sum(gains)),
        "test_base_rate": base_rate,
        "loss": loss,
        "final_train_loss": final_loss,
        "decile_k": k,
        "decile_rate": decile_rate,
        "decile_lift": (decile_rate / base_rate
                        if base_rate > 0 else None),
        "chrono_decile_rate": chrono_rate,
        "mutator_table_decile_rate": table_rate,
        "mutator_table_decile_lift": (table_rate / base_rate
                                      if base_rate > 0 else None),
        "mutator_table_per_target_median_lift": table_median,
        "auc": auc,
        "per_target_median_lift": median_lift,
        "per_target": per_target,
        "train_seconds": train_seconds,
        "score_per_second": per_second,
        "features": featurizer.names,
    }


def _fmt(x, digits=4):
    if x is None:
        return "n/a"
    if x == float("inf"):
        return "inf"
    return ("%.*f" % (digits, x))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    sub = ap.add_subparsers(dest="cmd")
    ev = sub.add_parser("evaluate")
    ev.add_argument("--corpus", default=os.path.join(
        os.path.dirname(os.path.dirname(os.path.dirname(
            os.path.abspath(__file__)))), "runner", "tests",
        "de_dust"))
    ev.add_argument("--loss", default="kl", choices=["kl", "bce"])
    ev.add_argument("--epochs", type=int, default=DEFAULT_EPOCHS)
    ev.add_argument("--temperature", type=float,
                    default=DEFAULT_TEMPERATURE)
    ev.add_argument("--exclude-seeds", action="store_true",
                    help="drop seed entries from the population "
                         "before the time split, so the training "
                         "half, the test queue and the mutator "
                         "table are all computed inside the "
                         "eligible non-seed population")
    ev.add_argument("--json", action="store_true")
    sub.add_parser("fields")
    args = ap.parse_args(argv)

    if args.cmd == "fields":
        for name, _ in SCALAR_FIELDS:
            print(name)
        print("target=<one hot over the training targets>")
        print("mutator=<one hot over the training mutators>")
        return 0
    if args.cmd == "evaluate":
        rec = evaluate(args.corpus, loss=args.loss,
                       epochs=args.epochs,
                       temperature=args.temperature,
                       exclude_seeds=args.exclude_seeds)
        if args.json:
            print(json.dumps(rec, indent=2, sort_keys=True))
            return 0
        print("entries %d over %d targets; train %d, test %d "
              "(train only targets: %s)"
              % (rec["entries"], rec["targets"], rec["train"],
                 rec["test"],
                 ", ".join(rec["train_only_targets"]) or "none"))
        if rec["exclude_seeds"]:
            print("seed entries excluded from the population: %d"
                  % rec["excluded_seeds"])
        print("test base rate %s (%d of %d witnessed new)"
              % (_fmt(rec["test_base_rate"]),
                 rec["test_positives"], rec["test"]))
        print("loss %s, final train loss %s"
              % (rec["loss"], _fmt(rec["final_train_loss"])))
        print("top decile (k=%d): rate %s, lift %s"
              % (rec["decile_k"], _fmt(rec["decile_rate"]),
                 _fmt(rec["decile_lift"], 3)))
        print("chronological top decile: rate %s"
              % _fmt(rec["chrono_decile_rate"]))
        print("mutator table top decile: rate %s, lift %s; "
              "per target median lift %s"
              % (_fmt(rec["mutator_table_decile_rate"]),
                 _fmt(rec["mutator_table_decile_lift"], 3),
                 _fmt(rec["mutator_table_per_target_median_lift"],
                      3)))
        print("AUC %s; per target median lift %s"
              % (_fmt(rec["auc"], 3),
                 _fmt(rec["per_target_median_lift"], 3)))
        print("train %.2f s on CPU; scoring %s candidates per "
              "second" % (rec["train_seconds"],
                          _fmt(rec["score_per_second"], 1)))
        return 0
    ap.print_help()
    return 2


if __name__ == "__main__":
    sys.exit(main())
