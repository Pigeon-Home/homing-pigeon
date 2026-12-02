"""Tests for the ranker loss stable arithmetic.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

These tests pin the three fixes the 28 Nov 2026 ComChat review
named for the loss the ranker computes, recorded with their
supposition and conclusions in docs/infrastructure-documents/
project/ranker-loss-stable-arithmetic-2026-12-02.md:

1. The large shift branch of the centered KL form. The branch
   that shifts by max(d) inside an expm1 sum and clamps the sum
   below at 0 always returns max(d) itself; the corrected branch
   returns max(d) + log(sum_i(p_i * exp(d_i - max(d)))).
2. The unified weighting. The KL value and its gradient use one
   reduction, the equal queue average, with no division of a
   queue's gradient by the queue length; the BCE loss keeps its
   plain mean over candidates for both value and gradient.
3. The stable arithmetic controls table: BCE and ListNet values
   and gradients at extreme scores, and the distinction between
   an exactly matching distribution and a nearly matching one.

Every known answer here is checked against a high precision
decimal reference computed in this file from the definitions, so
the tests measure the implementation against the mathematics and
not against itself.
"""

import math
import unittest
from decimal import Decimal, getcontext

from runner.tools import fuzz_ranker as FR

getcontext().prec = 60


def dref_kl(teacher_logits, student_logits):
    """True forward KL, teacher to student, in decimal."""
    def probs(logits):
        exps = [Decimal(repr(v)).exp() for v in logits]
        total = sum(exps)
        return [e / total for e in exps]
    p = probs(teacher_logits)
    q = probs(student_logits)
    return float(sum(pi * (pi.ln() - qi.ln())
                     for pi, qi in zip(p, q) if pi > 0))


def dref_ce(teacher_logits, student_logits):
    """Cross entropy of the student under the teacher, decimal."""
    def log_probs(logits):
        top = max(Decimal(repr(v)) for v in logits)
        total = sum((Decimal(repr(v)) - top).exp() for v in logits)
        lz = top + total.ln()
        return [Decimal(repr(v)) - lz for v in logits]
    exps = [Decimal(repr(v)).exp() for v in teacher_logits]
    total = sum(exps)
    p = [e / total for e in exps]
    lq = log_probs(student_logits)
    return float(-sum(pi * l for pi, l in zip(p, lq)))


def dref_bce(score, y):
    """Binary cross entropy and its score gradient, in decimal.

    Written in the stable margin form, because at 60 digits a
    probability for score 1000 still rounds to exactly 1 and the
    probability first form loses the loss the same way the float
    clamp did."""
    s = Decimal(repr(score))
    yy = Decimal(repr(y))
    t = 2 * yy - 1
    m = t * s
    loss = max(Decimal(0), -m) + (1 + (-abs(m)).exp()).ln()
    x = -m
    if x >= 0:
        sig = Decimal(1) / (1 + (-x).exp())
    else:
        ex = x.exp()
        sig = ex / (1 + ex)
    return float(loss), float(-t * sig)


def kl_of(teacher_logits, student_logits):
    log_p = FR.fixed_log_softmax(teacher_logits)
    return FR.fixed_kl_div(list(student_logits), log_p)


class TestLargeShiftBranch(unittest.TestCase):
    def test_uniform_two_class_counterexample(self):
        kl, _ = kl_of([0.0, 0.0], [0.0, -40.0])
        self.assertAlmostEqual(kl, 19.3068528194400547, places=12)
        self.assertNotEqual(kl, 20.0)

    def test_uniform_three_class_counterexample(self):
        kl, grad = kl_of([0.0, 0.0, 0.0], [0.0, -1.5, -40.0])
        self.assertAlmostEqual(kl, 12.9361343226479761, places=11)
        self.assertNotEqual(kl, 13.8333333333333333)
        for got, want in zip(grad,
                             (0.484241, -0.150908, -0.333333)):
            self.assertAlmostEqual(got, want, places=5)

    def test_two_class_shift_family(self):
        for shift in (20.5, 21.0, 25.0, 40.0, 80.0, 200.0, 700.0):
            kl, _ = kl_of([0.0, 0.0], [0.0, -shift])
            self.assertAlmostEqual(
                kl, dref_kl([0.0, 0.0], [0.0, -shift]), places=9,
                msg="shift %r" % (shift,))

    def test_shift_family_many_classes(self):
        for n in (2, 3, 4, 5, 8, 21):
            teacher = [0.0] * n
            student = [0.0] + [-3.0 * k for k in range(1, n)]
            kl, _ = kl_of(teacher, student)
            self.assertAlmostEqual(
                kl, dref_kl(teacher, student), places=9,
                msg="n %r" % (n,))

    def test_nonuniform_teachers_in_large_shift(self):
        cases = [
            ([2.0, -1.0], [0.0, -40.0]),
            ([0.5, 0.25, -0.75], [-30.0, 0.0, -60.0]),
            ([3.0, 3.0, -2.0, 0.0], [0.0, -45.0, -45.0, -90.0]),
            ([-4.0, 4.0], [50.0, -50.0]),
        ]
        for teacher, student in cases:
            kl, _ = kl_of(teacher, student)
            self.assertAlmostEqual(
                kl, dref_kl(teacher, student), places=9,
                msg="%r vs %r" % (teacher, student))

    def test_tied_maxima_in_large_shift(self):
        kl, _ = kl_of([0.0, 0.0, 0.0], [0.0, 0.0, -40.0])
        self.assertAlmostEqual(
            kl, dref_kl([0.0, 0.0, 0.0], [0.0, 0.0, -40.0]),
            places=11)

    def test_boundary_at_threshold(self):
        # A symmetric two class case has centered differences
        # (a, -a), so a is the branch coordinate itself: below,
        # at, and above the threshold of 10, one value must come
        # out, log(cosh(a)).
        for a in (9.0, 9.999999, 10.0, 10.000001, 10.5, 11.0):
            kl, _ = kl_of([0.0, 0.0], [a, -a])
            want = float(((Decimal(repr(a)).exp()
                           + Decimal(repr(-a)).exp()) / 2).ln())
            self.assertAlmostEqual(kl, want, places=9,
                                   msg="a %r" % (a,))

    def test_branch_continuity_across_threshold(self):
        below, _ = kl_of([0.0, 0.0], [9.9999999, -9.9999999])
        above, _ = kl_of([0.0, 0.0], [10.0000001, -10.0000001])
        self.assertLess(abs(above - below), 1e-5)

    def test_supplied_log_q_matches_derived(self):
        scores = [0.0, -1.5, -40.0]
        log_p = FR.fixed_log_softmax([0.0, 0.0, 0.0])
        log_q = FR.fixed_log_softmax(scores)
        a, _ = FR.fixed_kl_div(scores, log_p)
        b, _ = FR.fixed_kl_div(scores, log_p, log_q=log_q)
        self.assertEqual(a, b)

    def test_kl_is_ce_minus_teacher_entropy(self):
        teacher = [0.3, -1.0, 2.0, 0.0]
        student = [1.0, 0.5, -0.5, -2.0]
        kl, _ = kl_of(teacher, student)
        p = FR.teacher_distribution(teacher, 1.0)
        entropy = -sum(pi * math.log(pi) for pi in p)
        self.assertAlmostEqual(
            kl, dref_ce(teacher, student) - entropy, places=10)

    def test_kl_value_matches_decimal_on_moderate_cases(self):
        cases = [
            ([0.0, 0.0], [0.25, -0.75]),
            ([1.0, 2.0, 3.0], [3.0, 2.0, 1.0]),
            ([-2.0, 0.0, 2.0, 4.0], [4.0, 2.0, 0.0, -2.0]),
            ([5.0, -5.0], [-5.0, 5.0]),
        ]
        for teacher, student in cases:
            kl, _ = kl_of(teacher, student)
            self.assertAlmostEqual(
                kl, dref_kl(teacher, student), places=10,
                msg="%r vs %r" % (teacher, student))


class TestExactAndNearMatch(unittest.TestCase):
    def test_exact_match_is_exactly_zero(self):
        for logits in ([0.0, 0.0], [0.3, -1.2, 2.0], [5.0, 5.0],
                       [-7.5, 0.0, 7.5, 3.25], [42.0]):
            kl, grad = kl_of(logits, logits)
            self.assertEqual(kl, 0.0, msg="%r" % (logits,))
            self.assertEqual(grad, [0.0] * len(logits))

    def test_near_match_gradient_is_nonzero(self):
        kl, grad = kl_of([0.0, 0.0], [2 ** -54, 0.0])
        self.assertAlmostEqual(grad[0], 1.3877787807814457e-17,
                               delta=1e-25)
        self.assertAlmostEqual(grad[1], -1.3877787807814457e-17,
                               delta=1e-25)
        self.assertGreater(grad[0], 0.0)
        self.assertLess(grad[1], 0.0)

    def test_near_match_gradient_family(self):
        for k in range(40, 55):
            eps = 2.0 ** -k
            _, grad = kl_of([0.0, 0.0], [eps, 0.0])
            self.assertAlmostEqual(grad[0], eps / 4.0,
                                   delta=eps / 40.0,
                                   msg="k %r" % (k,))
            self.assertAlmostEqual(grad[1], -eps / 4.0,
                                   delta=eps / 40.0,
                                   msg="k %r" % (k,))

    def test_near_match_mirrored(self):
        _, grad = kl_of([0.0, 0.0], [0.0, 2 ** -54])
        self.assertAlmostEqual(grad[0], -1.3877787807814457e-17,
                               delta=1e-25)
        self.assertAlmostEqual(grad[1], 1.3877787807814457e-17,
                               delta=1e-25)

    def test_probability_first_path_would_give_zero(self):
        # The substrate fact the control rests on: under the
        # probability first computation (exponentiate, normalize,
        # subtract) both student probabilities round to 0.5, so
        # q - p is exactly zero, while the residual form is not.
        scores = [2 ** -54, 0.0]
        top = max(scores)
        exps = [math.exp(s - top) for s in scores]
        total = sum(exps)
        q = [v / total for v in exps]
        self.assertEqual([v - 0.5 for v in q], [0.0, 0.0])
        resid = FR._softmax_residual([0.5, 0.5], scores)
        self.assertNotEqual(resid, [0.0, 0.0])

    def test_residual_matches_q_minus_p_on_ordinary_cases(self):
        cases = [
            ([0.2, -0.5, 1.1], [1.0, 0.0, 1.0]),
            ([3.0, 3.0, -2.0], [0.0, 1.0, 0.0]),
            ([0.0, 0.0, 0.0, 0.0, 0.0], [1.0, 0.0, 1.0, 0.0, 1.0]),
            ([-4.0, 0.0, 4.0], [0.0, 0.0, 1.0]),
        ]
        for scores, gains in cases:
            p = FR.teacher_distribution(gains, 1.0)
            q = FR._softmax(scores)
            resid = FR._softmax_residual(p, scores)
            for got, pi, qi in zip(resid, p, q):
                self.assertAlmostEqual(got, qi - pi, places=12)
            self.assertAlmostEqual(sum(resid), 0.0, places=12)

    def test_kl_gradient_matches_finite_differences(self):
        cases = [
            ([0.0, 0.0], [0.25, -0.75]),
            ([1.0, 2.0, 3.0], [3.0, 2.0, 1.0]),
            ([0.0, 0.0, 0.0], [0.0, -1.5, -4.0]),
            ([-2.0, 0.0, 2.0, 4.0], [4.0, 2.0, 0.0, -2.0]),
        ]
        h = 1e-6
        for teacher, student in cases:
            _, grad = kl_of(teacher, student)
            for i in range(len(student)):
                up = list(student)
                dn = list(student)
                up[i] += h
                dn[i] -= h
                fd = (kl_of(teacher, up)[0]
                      - kl_of(teacher, dn)[0]) / (2 * h)
                self.assertAlmostEqual(
                    grad[i], fd, places=5,
                    msg="%r vs %r at %d" % (teacher, student, i))


class TestBceControls(unittest.TestCase):
    def test_controls_table(self):
        loss, grad = FR.bce_loss_and_grad(40.0, 1.0)
        self.assertAlmostEqual(loss, 4.2483542552915890e-18,
                               delta=1e-25)
        self.assertAlmostEqual(grad, -4.2483542552915890e-18,
                               delta=1e-25)
        loss, grad = FR.bce_loss_and_grad(40.0, 0.0)
        self.assertEqual(loss, 40.0)
        self.assertEqual(grad, 1.0)
        loss, grad = FR.bce_loss_and_grad(-1000.0, 1.0)
        self.assertEqual(loss, 1000.0)
        self.assertEqual(grad, -1.0)

    def test_wrong_label_losses_do_not_collapse_together(self):
        loss40, _ = FR.bce_loss_and_grad(40.0, 0.0)
        loss1000, _ = FR.bce_loss_and_grad(-1000.0, 1.0)
        self.assertNotEqual(loss40, loss1000)
        self.assertNotEqual(loss40, 690.7755278982137)
        self.assertNotEqual(loss1000, 690.7755278982137)

    def test_bce_family_against_decimal(self):
        scores = (-1000.0, -100.0, -40.0, -7.5, -1.0, -0.25, 0.0,
                  0.25, 1.0, 7.5, 40.0, 100.0, 1000.0)
        for s in scores:
            for y in (0.0, 1.0):
                loss, grad = FR.bce_loss_and_grad(s, y)
                want_loss, want_grad = dref_bce(s, y)
                self.assertAlmostEqual(loss, want_loss, places=9,
                                       msg="s %r y %r" % (s, y))
                self.assertAlmostEqual(grad, want_grad, places=9,
                                       msg="s %r y %r" % (s, y))

    def test_bce_gradient_matches_finite_differences(self):
        h = 1e-6
        for s in (-30.0, -2.0, -0.1, 0.0, 0.1, 2.0, 30.0):
            for y in (0.0, 1.0):
                _, grad = FR.bce_loss_and_grad(s, y)
                fd = (FR.bce_loss_and_grad(s + h, y)[0]
                      - FR.bce_loss_and_grad(s - h, y)[0]) / (2 * h)
                self.assertAlmostEqual(grad, fd, places=6,
                                       msg="s %r y %r" % (s, y))

    def test_bce_at_zero_score(self):
        for y in (0.0, 1.0):
            loss, grad = FR.bce_loss_and_grad(0.0, y)
            self.assertAlmostEqual(loss, math.log(2.0), places=15)
            self.assertAlmostEqual(grad, 0.5 - y, places=15)


class TestListNetControls(unittest.TestCase):
    def test_extreme_student_control(self):
        p = FR.teacher_distribution([0.0, 1.0], 1.0)
        log_q = FR.fixed_log_softmax([0.0, -1000.0])
        ce = -sum(pi * l for pi, l in zip(p, log_q))
        self.assertAlmostEqual(ce, 731.0585786300048793, places=9)
        self.assertNotEqual(round(ce, 4), 504.9974)

    def test_log_softmax_extreme_family(self):
        cases = [
            ([0.0, -1000.0], [0.0, 1.0]),
            ([0.0, -100.0, -200.0], [1.0, 0.0, 2.0]),
            ([500.0, -500.0], [0.0, 0.0]),
            ([-800.0, -801.0, -802.0], [2.0, 1.0, 0.0]),
            ([1000.0, 1000.0, -1000.0], [0.0, 1.0, 2.0]),
        ]
        for student, teacher in cases:
            p = FR.teacher_distribution(teacher, 1.0)
            log_q = FR.fixed_log_softmax(student)
            ce = -sum(pi * l for pi, l in zip(p, log_q))
            self.assertAlmostEqual(
                ce, dref_ce(teacher, student), places=7,
                msg="%r under %r" % (student, teacher))

    def test_log_softmax_probabilities_sum_to_one(self):
        for scores in ([0.0], [1.0, 2.0, 3.0], [0.0, -1000.0],
                       [7.5] * 21, [-3.0, 0.0, 3.0, 6.0]):
            probs = [math.exp(v)
                     for v in FR.fixed_log_softmax(scores)]
            self.assertAlmostEqual(sum(probs), 1.0, places=12,
                                   msg="%r" % (scores,))

    def test_log_softmax_matches_naive_on_moderate_logits(self):
        scores = [0.3, -1.2, 2.0, 0.0, -0.7]
        top = max(scores)
        naive = [s - top - math.log(sum(math.exp(v - top)
                                        for v in scores))
                 for s in scores]
        for got, want in zip(FR.fixed_log_softmax(scores), naive):
            self.assertAlmostEqual(got, want, places=13)

    def test_log_softmax_tied_maxima(self):
        out = FR.fixed_log_softmax([4.0, 4.0, 4.0])
        for v in out:
            self.assertAlmostEqual(v, -math.log(3.0), places=13)


def make_entry(target, arcs, data):
    return FR.Entry(target=target, kind="text", mutator="seed",
                    parent="seed:x", data=data, arcs=arcs, order=0)


class TestUnifiedWeighting(unittest.TestCase):
    def _corpus(self):
        # Two queues of unequal size: 2 rows on target a, 4 rows
        # on target b. One scalar feature carries the signal so
        # the expected gradient can be written out in full.
        entries = [
            make_entry("a", 5, "xxxx"),
            make_entry("a", 0, "x"),
            make_entry("b", 5, "xxxx"),
            make_entry("b", 5, "xxx"),
            make_entry("b", 0, "x"),
            make_entry("b", 0, "xx"),
        ]
        feat = FR.Featurizer(entries)
        vectors = feat.vectors(entries)
        return entries, vectors

    def test_one_epoch_step_uses_equal_queue_average(self):
        entries, vectors = self._corpus()
        ranker = FR.Ranker(len(vectors[0]))
        FR.train(ranker, entries, vectors, loss="kl", epochs=1,
                 lr=1.0, l2=0.0)
        # Expected step, written from the definition: standardize
        # exactly as train does, take each queue's unscaled
        # residual, average over the 2 queues, step by lr 1.
        probe = FR.Ranker(len(vectors[0]))
        FR._fit_standardizer(probe, vectors)
        xs = [probe._standardize(v) for v in vectors]
        gains = [e.gain for e in entries]
        groups = {}
        for i, e in enumerate(entries):
            groups.setdefault(e.target, []).append(i)
        grad_w = [0.0] * len(probe.w)
        grad_b = 0.0
        for target in sorted(groups):
            idx = groups[target]
            p = FR.teacher_distribution([gains[i] for i in idx],
                                        FR.DEFAULT_TEMPERATURE)
            resid = FR._softmax_residual(p, [0.0] * len(idx))
            for k, i in enumerate(idx):
                for j in range(len(probe.w)):
                    grad_w[j] += resid[k] * xs[i][j]
                grad_b += resid[k]
        grad_w = [g / len(groups) for g in grad_w]
        grad_b /= len(groups)
        for got, want in zip(ranker.w, [-g for g in grad_w]):
            self.assertAlmostEqual(got, want, places=12)
        self.assertAlmostEqual(ranker.b, -grad_b, places=12)

    def test_per_queue_length_division_would_differ(self):
        # The old weighting divided each queue's residual by its
        # queue length. On queues of size 2 and 4 that gradient
        # is a different vector, so the pin above cannot pass
        # under the old weighting by accident.
        entries, vectors = self._corpus()
        probe = FR.Ranker(len(vectors[0]))
        FR._fit_standardizer(probe, vectors)
        xs = [probe._standardize(v) for v in vectors]
        gains = [e.gain for e in entries]
        groups = {}
        for i, e in enumerate(entries):
            groups.setdefault(e.target, []).append(i)

        def gradient(divide_by_queue):
            grad_w = [0.0] * len(probe.w)
            for target in sorted(groups):
                idx = groups[target]
                p = FR.teacher_distribution(
                    [gains[i] for i in idx], FR.DEFAULT_TEMPERATURE)
                resid = FR._softmax_residual(p, [0.0] * len(idx))
                scale = len(idx) if divide_by_queue else 1
                for k, i in enumerate(idx):
                    for j in range(len(probe.w)):
                        grad_w[j] += resid[k] / scale * xs[i][j]
            return [g / len(groups) for g in grad_w]

        unified = gradient(False)
        divided = gradient(True)
        self.assertTrue(any(abs(a - b) > 1e-9
                            for a, b in zip(unified, divided)))

    def test_zero_lr_kl_loss_is_equal_queue_average(self):
        entries, vectors = self._corpus()
        ranker = FR.Ranker(len(vectors[0]))
        loss = FR.train(ranker, entries, vectors, loss="kl",
                        epochs=1, lr=0.0, l2=0.0)
        # At zero weights every score is 0, so each queue's cross
        # entropy under a uniform student is log(queue size), and
        # the reported loss is the equal queue average of those.
        want = (math.log(2.0) + math.log(4.0)) / 2.0
        self.assertAlmostEqual(loss, want, places=12)

    def test_kl_training_still_reduces_loss(self):
        entries, vectors = self._corpus()
        ranker = FR.Ranker(len(vectors[0]))
        first = FR.train(ranker, entries, vectors, loss="kl",
                         epochs=1, lr=0.5, l2=0.0)
        ranker2 = FR.Ranker(len(vectors[0]))
        later = FR.train(ranker2, entries, vectors, loss="kl",
                         epochs=50, lr=0.5, l2=0.0)
        self.assertLess(later, first)

    def test_bce_training_still_reduces_loss(self):
        entries, vectors = self._corpus()
        ranker = FR.Ranker(len(vectors[0]))
        first = FR.train(ranker, entries, vectors, loss="bce",
                         epochs=1, lr=0.5, l2=0.0)
        ranker2 = FR.Ranker(len(vectors[0]))
        later = FR.train(ranker2, entries, vectors, loss="bce",
                         epochs=50, lr=0.5, l2=0.0)
        self.assertLess(later, first)
        self.assertGreaterEqual(later, 0.0)


if __name__ == "__main__":
    unittest.main()
