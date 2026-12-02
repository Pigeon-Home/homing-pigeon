"""Tests for the fuzz funnel ranker (runner/tools/fuzz_ranker.py).

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

The ranker is the first build of the one candidate the GPU match
test picked: a learned ranker for the fuzz funnel, trained on the
project's own recorded fuzz outcomes. These tests pin the
deterministic substrate it rests on: the corpus loader and its
labels, the time split, every feature field on its own (one test
per field), the featurizer's categorical fields, the teacher
distribution of the forward KL loss, the training loop in both of
its loss configurations, the batched scorer, and the augmentation
registry's theorem rule. The evaluation's measured verdict stands
in the build note, not here: what is pinned here is that the
machinery the verdict rests on does what it says.
"""

import json
import math
import os
import tempfile
import unittest

from runner.tools import fuzz_ranker as FR


def entry(data="hello", target="wire", kind="text", mutator="seed",
          parent="seed:x", arcs=0):
    return FR.Entry(target=target, kind=kind, mutator=mutator,
                    parent=parent, data=data, arcs=arcs, order=0)


class TestLoader(unittest.TestCase):
    def _write(self, dirpath, name, lines):
        with open(os.path.join(dirpath, name), "w",
                  encoding="utf-8") as fh:
            for line in lines:
                fh.write(line + "\n")

    def test_header_and_run_log_and_crashes_are_skipped(self):
        with tempfile.TemporaryDirectory() as d:
            self._write(d, "wire.jsonl", [
                json.dumps({"de_dust": 1, "target": "wire"}),
                json.dumps({"arcs": 3, "data": "a", "kind": "text",
                            "mutator": "seed", "from": "seed:a"}),
                json.dumps({"arcs": 0, "data": "b", "kind": "text",
                            "mutator": "m", "from": "x"})])
            self._write(d, "runs.jsonl", [
                json.dumps({"arcs": 9, "data": "z"})])
            self._write(d, "wire.crashes.jsonl", [
                json.dumps({"arcs": 9, "data": "z"})])
            rows = FR.load_corpus(d)
        self.assertEqual(len(rows), 2)
        self.assertEqual([r.arcs for r in rows], [3, 0])
        self.assertEqual(rows[0].target, "wire")

    def test_label_is_arcs_above_zero(self):
        self.assertEqual(entry(arcs=0).gain, 0.0)
        self.assertEqual(entry(arcs=1).gain, 1.0)
        self.assertEqual(entry(arcs=17).gain, 1.0)

    def test_stream_order_is_file_order_within_sorted_targets(self):
        with tempfile.TemporaryDirectory() as d:
            for name in ("b.jsonl", "a.jsonl"):
                self._write(d, name, [
                    json.dumps({"de_dust": 1}),
                    json.dumps({"arcs": 0, "data": name + "1"}),
                    json.dumps({"arcs": 0, "data": name + "2"})])
            rows = FR.load_corpus(d)
        self.assertEqual([r.data for r in rows],
                         ["a.jsonl1", "a.jsonl2",
                          "b.jsonl1", "b.jsonl2"])
        self.assertEqual([r.order for r in rows], [0, 1, 2, 3])

    def test_payload_data_renders_as_canonical_json(self):
        e = entry(data={"b": 1, "a": 2})
        self.assertEqual(e.raw_text, '{"a": 2, "b": 1}')


class TestSplit(unittest.TestCase):
    def test_earlier_half_trains_later_half_tests(self):
        rows = [entry(data=str(i), arcs=i % 2) for i in range(10)]
        for i, r in enumerate(rows):
            r.order = i
        train, test, only = FR.split_by_time(rows)
        self.assertEqual([r.data for r in train],
                         ["0", "1", "2", "3", "4"])
        self.assertEqual([r.data for r in test],
                         ["5", "6", "7", "8", "9"])
        self.assertEqual(only, [])

    def test_small_target_goes_entirely_to_training(self):
        rows = [entry(data=str(i)) for i in range(3)]
        train, test, only = FR.split_by_time(rows)
        self.assertEqual(len(train), 3)
        self.assertEqual(test, [])
        self.assertEqual(only, ["wire"])

    def test_no_entry_stands_in_both_halves(self):
        rows = [entry(data=str(i)) for i in range(8)]
        train, test, _ = FR.split_by_time(rows)
        self.assertFalse({id(r) for r in train}
                         & {id(r) for r in test})


class TestScalarFields(unittest.TestCase):
    """One test per scalar field of the fixed field list."""

    def test_log_len(self):
        self.assertEqual(FR.f_log_len(entry(data="")),
                         math.log1p(0))
        self.assertAlmostEqual(FR.f_log_len(entry(data="abcd")),
                               math.log1p(4))

    def test_entropy(self):
        self.assertEqual(FR.f_entropy(entry(data="")), 0.0)
        self.assertEqual(FR.f_entropy(entry(data="aaaa")), 0.0)
        self.assertAlmostEqual(FR.f_entropy(entry(data="ab")), 1.0)

    def test_frac_digit(self):
        self.assertAlmostEqual(FR.f_frac_digit(entry(data="a1b2")),
                               0.5)
        self.assertEqual(FR.f_frac_digit(entry(data="")), 0.0)

    def test_frac_alpha(self):
        self.assertAlmostEqual(FR.f_frac_alpha(entry(data="aB12")),
                               0.5)

    def test_frac_space(self):
        self.assertAlmostEqual(FR.f_frac_space(entry(data="a b\t")),
                               0.5)

    def test_frac_punct(self):
        self.assertAlmostEqual(FR.f_frac_punct(entry(data="a!b.")),
                               0.5)
        self.assertEqual(FR.f_frac_punct(entry(data="ab12")), 0.0)

    def test_frac_control(self):
        self.assertAlmostEqual(
            FR.f_frac_control(entry(data="a\x01b")), 1.0 / 3.0)
        self.assertEqual(FR.f_frac_control(entry(data="a\tb")), 0.0)

    def test_frac_high(self):
        self.assertAlmostEqual(FR.f_frac_high(entry(data="é")),
                               1.0)

    def test_distinct_bytes(self):
        self.assertAlmostEqual(FR.f_distinct_bytes(entry(data="aab")),
                               2 / 256.0)

    def test_has_nul(self):
        self.assertEqual(FR.f_has_nul(entry(data="a\x00b")), 1.0)
        self.assertEqual(FR.f_has_nul(entry(data="ab")), 0.0)

    def test_bookend_symbol(self):
        self.assertEqual(FR.f_bookend_symbol(entry(data="!ab")), 1.0)
        self.assertEqual(FR.f_bookend_symbol(entry(data="ab;")), 1.0)
        self.assertEqual(FR.f_bookend_symbol(entry(data="ab")), 0.0)
        self.assertEqual(FR.f_bookend_symbol(entry(data="")), 0.0)

    def test_is_json(self):
        self.assertEqual(FR.f_is_json(entry(data='{"a": 1}')), 1.0)
        self.assertEqual(FR.f_is_json(entry(data="nope")), 0.0)

    def test_json_top_keys(self):
        self.assertEqual(FR.f_json_top_keys(
            entry(data='{"a": 1, "b": 2}')), 2.0)
        self.assertEqual(FR.f_json_top_keys(entry(data="[1, 2]")),
                         0.0)
        self.assertEqual(FR.f_json_top_keys(entry(data="nope")), 0.0)

    def test_json_depth(self):
        self.assertEqual(FR.f_json_depth(
            entry(data='{"a": {"b": 1}}')), 2.0)
        self.assertEqual(FR.f_json_depth(entry(data='"x"')), 0.0)
        self.assertEqual(FR.f_json_depth(entry(data="nope")), 0.0)

    def test_json_numbers(self):
        self.assertEqual(FR.f_json_numbers(
            entry(data='{"a": 1, "b": [2, "x"]}')), 2.0)
        self.assertEqual(FR.f_json_numbers(
            entry(data='{"a": true}')), 0.0)

    def test_json_strings(self):
        self.assertEqual(FR.f_json_strings(
            entry(data='{"a": "x", "b": [1, "y"]}')), 2.0)

    def test_has_sig_key(self):
        self.assertEqual(FR.f_has_sig_key(
            entry(data='{"sig": "z", "v": 1}')), 1.0)
        self.assertEqual(FR.f_has_sig_key(
            entry(data='{"v": 1}')), 0.0)

    def test_kind_payload(self):
        self.assertEqual(FR.f_kind_payload(entry(kind="payload")),
                         1.0)
        self.assertEqual(FR.f_kind_payload(entry(kind="text")), 0.0)

    def test_is_seed(self):
        self.assertEqual(FR.f_is_seed(entry(mutator="seed")), 1.0)
        self.assertEqual(FR.f_is_seed(
            entry(mutator="m", parent="seed:q")), 1.0)
        self.assertEqual(FR.f_is_seed(
            entry(mutator="m", parent="abc")), 0.0)


class TestDeepNesting(unittest.TestCase):
    """Regression family for the first real corpus crash: a deeply
    nested JSON input drove the recursive depth walk past the
    interpreter's recursion limit. Every field must be total on
    hostile inputs, at every depth around the cap."""

    def _nested_list_text(self, depth):
        return "[" * depth + "1" + "]" * depth

    def test_depth_zero_and_one(self):
        self.assertEqual(FR.f_json_depth(entry(data="1")), 0.0)
        self.assertEqual(FR.f_json_depth(entry(data="[1]")), 1.0)
        self.assertEqual(FR.f_json_depth(entry(data="{}")), 1.0)

    def test_depth_just_under_cap(self):
        e = entry(data=self._nested_list_text(FR.DEPTH_CAP - 1))
        self.assertEqual(FR.f_json_depth(e),
                         float(FR.DEPTH_CAP - 1))

    def test_depth_at_cap(self):
        e = entry(data=self._nested_list_text(FR.DEPTH_CAP))
        self.assertEqual(FR.f_json_depth(e), float(FR.DEPTH_CAP))

    def test_depth_far_over_cap_is_capped_not_crashing(self):
        e = entry(data=self._nested_list_text(600))
        self.assertEqual(FR.f_json_depth(e), float(FR.DEPTH_CAP))

    def test_deep_dict_nesting_is_capped(self):
        text = "1"
        for _ in range(300):
            text = '{"a": %s}' % text
        self.assertEqual(FR.f_json_depth(entry(data=text)),
                         float(FR.DEPTH_CAP))

    def test_mixed_deep_nesting(self):
        text = "1"
        for i in range(120):
            text = ('{"a": [%s]}' % text) if i % 2 else \
                ('[%s]' % text)
        e = entry(data=text)
        self.assertEqual(FR.f_json_depth(e), float(FR.DEPTH_CAP))
        self.assertEqual(FR.f_json_numbers(e), 1.0)

    def test_deep_leaves_still_count(self):
        text = "1"
        for _ in range(200):
            text = "[%s, 2]" % text
        e = entry(data=text)
        self.assertEqual(FR.f_json_numbers(e), 201.0)

    def test_deep_payload_object_does_not_crash_raw_text(self):
        value = 1
        for _ in range(200):
            value = [value]
        e = entry(data=value)
        self.assertIsInstance(e.raw_text, str)
        self.assertEqual(FR.f_json_depth(e), float(FR.DEPTH_CAP))

    def test_unparseable_deep_text_reads_as_not_json(self):
        e = entry(data="[" * 500)
        self.assertEqual(FR.f_is_json(e), 0.0)
        self.assertEqual(FR.f_json_depth(e), 0.0)

    def test_every_scalar_field_is_total_on_deep_input(self):
        e = entry(data=self._nested_list_text(600))
        vec = [fn(e) for _, fn in FR.SCALAR_FIELDS]
        self.assertEqual(len(vec), len(FR.SCALAR_FIELDS))
        for v in vec:
            self.assertTrue(v == v)  # no NaN, no exception


class TestFeaturizer(unittest.TestCase):
    def setUp(self):
        self.train = [entry(target="wire", mutator="seed"),
                      entry(target="cloud", mutator="flip")]
        self.fz = FR.Featurizer(self.train)

    def test_vector_length_matches_names(self):
        v = self.fz.vector(entry())
        self.assertEqual(len(v), len(self.fz.names))
        self.assertEqual(len(v), self.fz.dim)

    def test_target_one_hot(self):
        v = self.fz.vector(entry(target="cloud"))
        i = self.fz.names.index("target=cloud")
        self.assertEqual(v[i], 1.0)
        j = self.fz.names.index("target=wire")
        self.assertEqual(v[j], 0.0)

    def test_unknown_target_and_mutator_read_as_zeros(self):
        v = self.fz.vector(entry(target="nope", mutator="nope"))
        for name, value in zip(self.fz.names, v):
            if name.startswith(("target=", "mutator=")):
                self.assertEqual(value, 0.0)

    def test_mutator_one_hot(self):
        v = self.fz.vector(entry(mutator="flip"))
        self.assertEqual(v[self.fz.names.index("mutator=flip")], 1.0)

    def test_batch_matches_single_vectors(self):
        rows = [entry(data="a"), entry(data="bb")]
        self.assertEqual(self.fz.vectors(rows),
                         [self.fz.vector(r) for r in rows])


class TestTeacherAndLosses(unittest.TestCase):
    def test_teacher_sums_to_one(self):
        p = FR.teacher_distribution([1.0, 0.0, 0.0], 1.0)
        self.assertAlmostEqual(sum(p), 1.0)

    def test_teacher_puts_more_mass_on_positive_gain(self):
        p = FR.teacher_distribution([1.0, 0.0], 1.0)
        self.assertGreater(p[0], p[1])

    def test_teacher_temperature_flattens(self):
        hot = FR.teacher_distribution([1.0, 0.0], 0.5)
        cold = FR.teacher_distribution([1.0, 0.0], 4.0)
        self.assertGreater(hot[0], cold[0])

    def test_kl_training_reduces_loss_and_ranks_positives_up(self):
        rows = []
        for i in range(20):
            rows.append(entry(data="sig " * 3 + str(i), arcs=3))
            rows.append(entry(data="plain " + str(i), arcs=0))
        fz = FR.Featurizer(rows)
        vecs = fz.vectors(rows)
        ranker = FR.Ranker(fz.dim)
        loss = FR.train(ranker, rows, vecs, loss="kl", epochs=120)
        scores = ranker.score_batch(vecs)
        pos = [s for e, s in zip(rows, scores) if e.gain > 0]
        neg = [s for e, s in zip(rows, scores) if e.gain == 0]
        self.assertGreater(sum(pos) / len(pos),
                           sum(neg) / len(neg))
        # The cross entropy floor is the teacher's own entropy:
        # training that reaches it has squeezed the loss dry.
        p = FR.teacher_distribution([r.gain for r in rows], 1.0)
        floor = -sum(pi * math.log(pi) for pi in p)
        self.assertAlmostEqual(loss, floor, delta=0.05)

    def test_bce_training_ranks_positives_up(self):
        rows = []
        for i in range(20):
            rows.append(entry(data='{"sig": "x", "n": %d}' % i,
                              arcs=2))
            rows.append(entry(data='{"n": %d}' % i, arcs=0))
        fz = FR.Featurizer(rows)
        vecs = fz.vectors(rows)
        ranker = FR.Ranker(fz.dim)
        FR.train(ranker, rows, vecs, loss="bce", epochs=120)
        scores = ranker.score_batch(vecs)
        pos = [s for e, s in zip(rows, scores) if e.gain > 0]
        neg = [s for e, s in zip(rows, scores) if e.gain == 0]
        self.assertGreater(sum(pos) / len(pos),
                           sum(neg) / len(neg))

    def test_unknown_loss_is_refused(self):
        rows = [entry()]
        fz = FR.Featurizer(rows)
        ranker = FR.Ranker(fz.dim)
        with self.assertRaises(ValueError):
            FR.train(ranker, rows, fz.vectors(rows), loss="nope",
                     epochs=1)

    def test_training_is_deterministic(self):
        rows = [entry(data="x" * i, arcs=i % 2) for i in range(12)]
        fz = FR.Featurizer(rows)
        vecs = fz.vectors(rows)
        a = FR.Ranker(fz.dim)
        b = FR.Ranker(fz.dim)
        FR.train(a, rows, vecs, epochs=25)
        FR.train(b, rows, vecs, epochs=25)
        self.assertEqual(a.w, b.w)
        self.assertEqual(a.b, b.b)


class TestScoring(unittest.TestCase):
    def test_score_batch_preserves_order_and_matches_single(self):
        rows = [entry(data="a"), entry(data="bbbb"), entry(data="cc")]
        fz = FR.Featurizer(rows)
        ranker = FR.Ranker(fz.dim)
        FR.train(ranker, rows, fz.vectors(rows), epochs=5)
        batch = ranker.score_batch(fz.vectors(rows))
        single = [ranker.score(fz.vector(r)) for r in rows]
        self.assertEqual(batch, single)

    def test_top_decile_is_at_least_one(self):
        k, rate = FR.top_decile([(1.0, 0), (0.0, 0), (0.0, 0)])
        self.assertEqual(k, 1)
        self.assertEqual(rate, 1.0)


class TestTransformRegistry(unittest.TestCase):
    def test_registry_stands_empty(self):
        self.assertEqual(FR.TRANSFORMS, [])

    def test_transform_without_proof_note_is_refused(self):
        with self.assertRaises(ValueError):
            FR.Transform("spin", lambda e: e, "")

    def test_transform_with_proof_note_is_admitted(self):
        t = FR.Transform("identity", lambda e: e,
                         "the identity changes nothing")
        self.assertEqual(t.name, "identity")


class TestEvaluateOnFixture(unittest.TestCase):
    def test_evaluate_runs_end_to_end_on_a_small_corpus(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, "wire.jsonl")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(json.dumps({"de_dust": 1}) + "\n")
                for i in range(20):
                    fh.write(json.dumps({
                        "arcs": 2 if i % 3 == 0 else 0,
                        "data": ('{"sig": "s", "i": %d}' % i
                                 if i % 3 == 0 else
                                 '{"i": %d}' % i),
                        "kind": "text", "mutator": "seed",
                        "from": "seed:x"}) + "\n")
            rec = FR.evaluate(d, epochs=40)
        self.assertEqual(rec["entries"], 20)
        self.assertEqual(rec["train"], 10)
        self.assertEqual(rec["test"], 10)
        self.assertGreater(rec["score_per_second"], 0)
        self.assertEqual(rec["train_only_targets"], [])
        self.assertEqual(rec["mutator_table_decile_rate"],
                         rec["chrono_decile_rate"])


class TestExcludeSeeds(unittest.TestCase):
    """The seed exclusion: the eligible population is the non-seed
    population, because the funnel already ran the seeds and on
    the kept corpus the label is nearly the not-a-seed boolean.
    The family pins the filter itself, the evaluate wiring, and
    the two degenerate populations (empty, all seeds)."""

    def _corpus(self, dirpath, rows):
        path = os.path.join(dirpath, "wire.jsonl")
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(json.dumps({"de_dust": 1}) + "\n")
            for row in rows:
                fh.write(json.dumps(row) + "\n")

    def _row(self, i, seed=False, arcs=0):
        if seed:
            return {"arcs": arcs, "data": "seed-%d" % i,
                    "kind": "text", "mutator": "seed",
                    "from": "seed:x"}
        return {"arcs": arcs, "data": "row-%d" % i,
                "kind": "text", "mutator": "m%d" % (i % 3),
                "from": "parent-%d" % i}

    def test_filter_drops_seed_mutator_and_seed_parent(self):
        rows = [entry(data="a", mutator="seed", parent="x"),
                entry(data="b", mutator="m", parent="seed:y"),
                entry(data="c", mutator="m", parent="abc"),
                entry(data="d", mutator="seed", parent="seed:z")]
        kept, removed = FR.exclude_seed_entries(rows)
        self.assertEqual([e.data for e in kept], ["c"])
        self.assertEqual(removed, 3)

    def test_filter_keeps_stream_order_and_non_seeds(self):
        rows = [entry(data=str(i), mutator="m", parent="p")
                for i in range(6)]
        kept, removed = FR.exclude_seed_entries(rows)
        self.assertEqual([e.data for e in kept],
                         ["0", "1", "2", "3", "4", "5"])
        self.assertEqual(removed, 0)

    def test_filter_on_empty_population(self):
        kept, removed = FR.exclude_seed_entries([])
        self.assertEqual(kept, [])
        self.assertEqual(removed, 0)

    def test_evaluate_excludes_seeds_before_the_split(self):
        rows = ([self._row(i, seed=True) for i in range(6)]
                + [self._row(i, arcs=2 if i % 2 else 0)
                   for i in range(14)])
        with tempfile.TemporaryDirectory() as d:
            self._corpus(d, rows)
            rec = FR.evaluate(d, epochs=10, exclude_seeds=True)
            plain = FR.evaluate(d, epochs=10)
        self.assertEqual(plain["entries"], 20)
        self.assertFalse(plain["exclude_seeds"])
        self.assertEqual(plain["excluded_seeds"], 0)
        self.assertTrue(rec["exclude_seeds"])
        self.assertEqual(rec["excluded_seeds"], 6)
        self.assertEqual(rec["entries"], 14)
        self.assertEqual(rec["train"] + rec["test"], 14)
        # The population is the non-seed stream alone, so its
        # split is that stream's own halves, 7 and 7.
        self.assertEqual(rec["train"], 7)
        self.assertEqual(rec["test"], 7)
        self.assertAlmostEqual(rec["test_base_rate"], 4 / 7.0)

    def test_empty_corpus_evaluates_to_an_empty_record(self):
        with tempfile.TemporaryDirectory() as d:
            rec = FR.evaluate(d, epochs=10, exclude_seeds=True)
        self.assertEqual(rec["entries"], 0)
        self.assertEqual(rec["excluded_seeds"], 0)
        self.assertEqual(rec["train"], 0)
        self.assertEqual(rec["test"], 0)
        self.assertIsNone(rec["auc"])
        self.assertIsNone(rec["final_train_loss"])

    def test_all_seed_corpus_excludes_to_empty(self):
        rows = [self._row(i, seed=True) for i in range(10)]
        with tempfile.TemporaryDirectory() as d:
            self._corpus(d, rows)
            rec = FR.evaluate(d, epochs=10, exclude_seeds=True)
            plain = FR.evaluate(d, epochs=10)
        self.assertEqual(plain["entries"], 10)
        self.assertEqual(rec["entries"], 0)
        self.assertEqual(rec["excluded_seeds"], 10)
        self.assertEqual(rec["train"], 0)
        self.assertEqual(rec["test"], 0)

    def test_excluded_population_still_trains_and_scores(self):
        rows = [self._row(i, seed=True) for i in range(4)]
        rows += [self._row(i, arcs=3 if i % 2 else 0)
                 for i in range(16)]
        with tempfile.TemporaryDirectory() as d:
            self._corpus(d, rows)
            rec = FR.evaluate(d, loss="bce", epochs=20,
                              exclude_seeds=True)
        self.assertEqual(rec["entries"], 16)
        self.assertGreater(rec["score_per_second"], 0)
        self.assertIsNotNone(rec["final_train_loss"])


class TestMutatorTable(unittest.TestCase):
    def _entry(self, target, mutator, arcs, order):
        return FR.Entry(target, "text", mutator, "", "x", arcs, order)

    def test_table_puts_the_training_positive_mutator_first(self):
        train = [self._entry("t", "seed", 0, i) for i in range(5)]
        train += [self._entry("t", "hit", 1, 5 + i) for i in range(5)]
        test = [self._entry("t", "seed", 0, 10 + i) for i in range(5)]
        test += [self._entry("t", "hit", 1, 15 + i) for i in range(5)]
        rate, median = FR.mutator_table(train, test)
        self.assertEqual(rate, 1.0)
        self.assertEqual(median, 2.0)

    def test_unseen_mutator_takes_the_training_base_rate(self):
        train = [self._entry("t", "seed", 0, i) for i in range(4)]
        train += [self._entry("t", "hit", 1, 4 + i) for i in range(4)]
        test = [self._entry("t", "seed", 0, 10),
                self._entry("t", "new", 1, 11)]
        rate, _median = FR.mutator_table(train, test)
        self.assertEqual(rate, 1.0)

    def test_within_target_median_needs_ten_rows(self):
        train = []
        test = []
        order = 0
        for target in ("a", "b"):
            for i in range(6):
                train.append(self._entry(target, "seed", 0, order))
                order += 1
            for i in range(6):
                train.append(self._entry(target, "hit", 1, order))
                order += 1
            for i in range(6):
                test.append(self._entry(target, "seed", 0, order))
                order += 1
            for i in range(6):
                test.append(self._entry(target, "hit", 1, order))
                order += 1
        rate, median = FR.mutator_table(train, test)
        self.assertEqual(rate, 1.0)
        self.assertEqual(median, 2.0)


class TestSoftmaxNumericalShape(unittest.TestCase):
    """The numerical properties the softmax fix assessment rests on
    (docs/infrastructure-documents/project/
    softmax-fix-fuzz-ranker-assessment-2026-11-28.md). The paper
    claybabe pointed at names two bugs in standard softmax and
    cross entropy implementations, Softmax Collapse and Softmax
    Cancellation. Both are reduced precision phenomena. These tests
    pin the properties that keep this tool's float64, closed form
    losses outside that regime, so a change that carries the loss
    code into reduced precision or a mixed precision teacher fails
    here first."""

    def test_softmax_extreme_gap_is_exact_and_sums_to_one(self):
        p = FR._softmax([1000.0, 0.0, -1000.0])
        self.assertEqual(p, [1.0, 0.0, 0.0])
        self.assertEqual(sum(p), 1.0)

    def test_softmax_gap_20_keeps_float64_resolution(self):
        # At a logit gap of 20 a float32 softmax rounds the top
        # probability to exactly 1.0 and the target gradient to
        # exactly zero (the paper's collapse). In float64 the small
        # probability survives at full resolution.
        p = FR._softmax([20.0, 0.0])
        self.assertLess(p[0], 1.0)
        self.assertGreater(p[0] - 1.0, -1e-8)
        expected = math.exp(-20.0) / (1.0 + math.exp(-20.0))
        self.assertAlmostEqual(p[1], expected, delta=1e-18)
        self.assertNotEqual(p[0] - 1.0, 0.0)

    def test_student_equals_teacher_gives_exactly_zero_gradient(self):
        # The cancellation case: student logits equal to the
        # teacher's scaled gains. Teacher and student pass through
        # the same _softmax on the same values, so the two
        # distributions agree bit for bit and every gradient
        # component is exactly zero, not a rounded residue.
        gains = [1.0, 0.0, 1.0, 0.0, 0.0, 1.0, 0.0]
        p = FR.teacher_distribution(gains, 1.0)
        q = FR._softmax([g / 1.0 for g in gains])
        self.assertEqual(q, p)
        self.assertTrue(all((qk - pk) == 0.0
                            for qk, pk in zip(q, p)))

    def test_kl_gradient_sums_to_zero(self):
        # The collapse bug's signature is gradients that no longer
        # sum to zero. Ours do, to float64 rounding, because both
        # distributions sum to one at these queue sizes.
        cases = [
            ([1.0, 0.0], [0.3, -0.2]),
            ([1.0, 0.0, 1.0, 0.0, 0.0], [2.0, -1.0, 0.5, 0.25, -0.75]),
            ([0.0] * 9 + [1.0], [0.1 * i for i in range(10)]),
            ([1.0] * 5 + [0.0] * 5, [-0.4, 0.9, 0.0, 1.3, -2.0,
                                     0.7, -0.1, 0.2, -0.6, 1.1]),
        ]
        for gains, scores in cases:
            p = FR.teacher_distribution(gains, 1.0)
            q = FR._softmax(scores)
            total = sum(qk - pk for qk, pk in zip(q, p))
            self.assertLess(abs(total), 1e-12)

    def test_teacher_probability_stays_far_from_one(self):
        # The teacher's logits are the gains themselves, so its
        # largest logit gap is 1 at any queue size and no teacher
        # probability can approach the rounding point. The worst
        # case is a queue of 2 split evenly: e / (e + 1) = 0.731.
        for n in range(2, 65):
            for gains in ([1.0] + [0.0] * (n - 1),
                          [1.0] * (n - 1) + [0.0]):
                p = FR.teacher_distribution(gains, 1.0)
                self.assertLessEqual(max(p), 0.74)


class TestKLReductionAtTheTrainingStep(unittest.TestCase):
    """The KL reduction pinned at the level of the training step
    itself, complementing the queue level pins in
    test_fuzz_ranker_loss_stability.py. The documented loss is
    the equal queue average of the per queue cross entropies,
    with no division by queue length inside a queue. The
    relayed entry of 28 Nov 2026 showed the old reduction, which
    divided each queue's gradient by its length on top of the
    queue average, can reverse an update's direction; these two
    tests pin the training step against that example and
    against finite differences of the loss train() reports."""

    def test_two_queue_example_through_the_training_step(self):
        # The entry's example, carried through train(). Queue A:
        # one positive at feature +1, one negative at -1. Queue
        # B: two positives at -3/2, two negatives at +3/2. The
        # feature is frac_digit: its raw values below are
        # 0.5 + 0.25 times the example's feature values, and
        # standardisation only rescales by a positive factor, so
        # the printed loss's derivative along this feature is
        # (0.25 / std) * c/4 with c = (e - 1) / (e + 1) at T = 1,
        # while the old reduction gives (0.25 / std) * (-c/16).
        rows = [
            entry(data="123456ab", target="A", arcs=5),
            entry(data="12abcdef", target="A", arcs=0),
            entry(data="1abcdefg", target="B", arcs=5),
            entry(data="1abcdefg", target="B", arcs=5),
            entry(data="1234567a", target="B", arcs=0),
            entry(data="1234567a", target="B", arcs=0),
        ]
        fz = FR.Featurizer(rows)
        vecs = fz.vectors(rows)
        j = fz.names.index("frac_digit")
        self.assertEqual([v[j] for v in vecs],
                         [0.75, 0.25, 0.125, 0.125, 0.875, 0.875])
        ranker = FR.Ranker(fz.dim)
        loss = FR.train(ranker, rows, vecs, loss="kl", epochs=1,
                        lr=1.0, l2=0.0)
        # At zero weights the student is uniform on each queue,
        # so the printed loss is the equal queue average of
        # log 2 (queue A) and log 4 (queue B).
        self.assertAlmostEqual(loss, 1.5 * math.log(2.0),
                               delta=1e-12)
        c = (math.e - 1.0) / (math.e + 1.0)
        std = math.sqrt(11.0 / 96.0)
        want = -(0.25 / std) * (c / 4.0)
        old = -(0.25 / std) * (-c / 16.0)
        self.assertAlmostEqual(ranker.w[j], want, delta=1e-9)
        self.assertLess(ranker.w[j], 0.0)
        # The old reduction steps this weight the other way.
        self.assertGreater(old, 0.0)
        self.assertNotAlmostEqual(ranker.w[j], old, delta=1e-3)
        self.assertAlmostEqual(ranker.b, 0.0, delta=1e-12)

    def test_training_step_gradient_matches_finite_differences(self):
        # The analytic gradient the training step uses, read off
        # one lr 1 step with no L2, against the central finite
        # difference of the loss train() itself reports at zero
        # learning rate, on a fixed case with unequal queues.
        rows = []
        for i in range(4):
            rows.append(entry(data="sig a%d" % i, target="a",
                              arcs=3))
            rows.append(entry(data="plain a%d" % i, target="a"))
        for i in range(3):
            rows.append(entry(data="sig b%d" % i, target="b",
                              arcs=1))
            rows.append(entry(data="plain b%d" % i, target="b"))
            rows.append(entry(data="other b%d" % i, target="b"))
        fz = FR.Featurizer(rows)
        vecs = fz.vectors(rows)
        base_w = [0.01 * ((k % 5) - 2) for k in range(fz.dim)]
        base_b = 0.03

        def loss_at(w, b):
            r = FR.Ranker(fz.dim)
            r.w = list(w)
            r.b = b
            return FR.train(r, rows, vecs, loss="kl", epochs=1,
                            lr=0.0, l2=0.0)

        stepped = FR.Ranker(fz.dim)
        stepped.w = list(base_w)
        stepped.b = base_b
        FR.train(stepped, rows, vecs, loss="kl", epochs=1,
                 lr=1.0, l2=0.0)
        grad_w = [bw - aw for bw, aw in zip(base_w, stepped.w)]
        grad_b = base_b - stepped.b
        h = 1e-6
        for k in range(fz.dim):
            wp = list(base_w)
            wp[k] += h
            wm = list(base_w)
            wm[k] -= h
            fd = (loss_at(wp, base_b)
                  - loss_at(wm, base_b)) / (2 * h)
            self.assertAlmostEqual(grad_w[k], fd, delta=1e-6)
        fd_b = (loss_at(base_w, base_b + h)
                - loss_at(base_w, base_b - h)) / (2 * h)
        self.assertAlmostEqual(grad_b, fd_b, delta=1e-6)


if __name__ == "__main__":
    unittest.main()


class TestDefaultCorpusPath(unittest.TestCase):
    def test_evaluate_default_corpus_is_the_in_tree_de_dust(self):
        # Regression pin for the 4.0.37.33 gate failure: the default
        # corpus path was built as "..", "tests" from runner/tools,
        # which names a retired relative path (test_layout's stale
        # path scan). It is built from the repository root as
        # "runner", "tests" instead, and resolves to the same
        # in-tree corpus directory.
        seen = {}
        orig = FR.evaluate
        FR.evaluate = lambda corpus, **kw: seen.update(
            corpus=corpus) or {}
        try:
            rc = FR.main(["evaluate", "--json"])
        finally:
            FR.evaluate = orig
        self.assertEqual(rc, 0)
        root = os.path.dirname(os.path.dirname(os.path.dirname(
            os.path.abspath(__file__))))
        expected = os.path.join(root, "runner", "tests", "de_dust")
        self.assertEqual(os.path.normpath(seen["corpus"]), expected)
        self.assertTrue(os.path.isdir(seen["corpus"]))
