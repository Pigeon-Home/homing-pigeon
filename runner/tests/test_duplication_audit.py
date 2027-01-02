# Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026
"""runner/tools/duplication_audit.py: the dormant-code measure.

The method is the standing audit's (2026-11-03): a sliding
window of 8 normalized non-blank, non-comment lines over the
Python files for near-duplicates, exact copies by file hash,
and a scan for Python files nothing references. These tests
pin the method on synthetic trees where the answer is known
by construction:

- a block of 8 lines shared by 2 files counts on both sides,
  and a block repeated inside 1 file counts there;
- a repetition shorter than the window does not count;
- normalization is real: blocks differing only in
  indentation, blank lines, and comment lines are the same
  block;
- exact copies charge every copy past the first, and only
  those;
- a module named by another file is referenced, a module
  named nowhere is reported, and a test file is reached by
  discovery rather than by name;
- a templated list (AGENTS.md rule 16, Q172): lines of a
  written-out list equal once the one varying token is
  masked count at the repetition scale of 8, a group of 7
  does not count, the same shapes outside a list do not
  count, single-token lines count only by exact
  repetition, and the whole measure's total latent figure
  unions the near and templated marks instead of adding
  them;
- the whole-tree measure carries the keys the audit record
  and the statistics facts are written from, and the
  non-latent figure is 100 minus the total latent share;
  the near-only complement stands under its own name, and
  fixtures where exact or templated marks sit outside the
  near marks pin the two quantities apart;
- the Python-only figure (2027-01-02): the same total
  latent measure over the Python lines alone, with its
  own complement and its latent lines split between the
  tests and production; a Python file that is itself an
  exact copy is charged its whole length to it, a
  non-Python copy is not charged to it at all, and a
  tree swelled by non-Python lines dilutes the tree
  figure while the Python figure stands;
- the production-only figure (2027-01-02): the
  Python-only measure over the production Python lines
  alone, so the tests' bulk and repetition cannot move
  it; a tree with no production Python reads it as 0,
  and the summary states it beside the Python figure.
"""
import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__)))))

from runner.tools import duplication_audit as DA  # noqa: E402

BLOCK = ["value_%d = compute(%d)" % (i, i) for i in range(8)]


def _write(root, rel, lines):
    path = os.path.join(root, rel)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write("\n".join(lines) + "\n")


class NearDuplicateTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = self._tmp.name

    def tearDown(self):
        self._tmp.cleanup()

    def test_shared_block_counts_on_both_sides(self):
        _write(self.root, "a.py", ["alpha = 1"] + BLOCK + ["omega = 2"])
        _write(self.root, "b.py", ["beta = 1"] + BLOCK + ["zeta = 2"])
        per_file = DA.near_duplicate_lines(self.root, ["a.py", "b.py"])
        self.assertEqual(8, per_file["a.py"][2])
        self.assertEqual(8, per_file["b.py"][2])

    def test_block_repeated_inside_one_file_counts(self):
        _write(self.root, "a.py", BLOCK + ["middle = 0"] + BLOCK)
        per_file = DA.near_duplicate_lines(self.root, ["a.py"])
        self.assertEqual(16, per_file["a.py"][2])

    def test_seven_line_repetition_does_not_count(self):
        _write(self.root, "a.py", BLOCK[:7] + ["unique_a = 1"])
        _write(self.root, "b.py", BLOCK[:7] + ["unique_b = 1"])
        per_file = DA.near_duplicate_lines(self.root, ["a.py", "b.py"])
        self.assertEqual(0, per_file["a.py"][2])
        self.assertEqual(0, per_file["b.py"][2])

    def test_normalization_ignores_indent_blanks_and_comments(self):
        dressed = []
        for line in BLOCK:
            dressed.append("    " + line)
            dressed.append("")
            dressed.append("# a comment between the lines")
        _write(self.root, "a.py", BLOCK)
        _write(self.root, "b.py", dressed)
        per_file = DA.near_duplicate_lines(self.root, ["a.py", "b.py"])
        self.assertEqual(8, per_file["a.py"][2])
        self.assertEqual(8, per_file["b.py"][2])

    def test_unique_code_counts_nothing(self):
        _write(self.root, "a.py",
               ["line_%d = %d" % (i, i) for i in range(40)])
        per_file = DA.near_duplicate_lines(self.root, ["a.py"])
        self.assertEqual(0, per_file["a.py"][2])


class TemplatedTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = self._tmp.name

    def tearDown(self):
        self._tmp.cleanup()

    def _list_file(self, rel, entries):
        _write(self.root, rel,
               ["ENTRIES = ["] + entries + ["]"])

    def test_lines_differing_in_one_token_count(self):
        entries = ['    "entry shape sep_%s fires",' % ch
                   for ch in "abcdefghij"]
        self._list_file("list.py", entries)
        per_file = DA.templated_lines(self.root, ["list.py"])
        self.assertEqual(10, per_file["list.py"][2])
        # The window measure sees no repeated window in the
        # same file: the templated measure is what names it.
        near = DA.near_duplicate_lines(self.root, ["list.py"])
        self.assertEqual(0, near["list.py"][2])

    def test_the_varying_token_may_stand_anywhere(self):
        first = ['    "sep_%s case fires",' % ch
                 for ch in "abcdefgh"]
        last = ['    "case fires sep_%s",' % ch
                for ch in "abcdefgh"]
        self._list_file("a.py", first)
        self._list_file("b.py", last)
        per_file = DA.templated_lines(self.root, ["a.py", "b.py"])
        self.assertEqual(8, per_file["a.py"][2])
        self.assertEqual(8, per_file["b.py"][2])

    def test_lines_outside_a_list_do_not_count(self):
        # The same shapes written as plain statements are
        # ordinary code, not a templated list: the measure
        # names lists, and leaves the rest to the window.
        lines = ['entry = shape("sep_%s")' % ch
                 for ch in "abcdefghij"]
        _write(self.root, "plain.py", lines)
        per_file = DA.templated_lines(self.root, ["plain.py"])
        self.assertEqual(0, per_file["plain.py"][2])

    def test_a_masked_group_of_seven_does_not_count(self):
        entries = ['    "entry shape sep_%s fires",' % ch
                   for ch in "abcdefg"]
        self._list_file("list.py", entries)
        per_file = DA.templated_lines(self.root, ["list.py"])
        self.assertEqual(0, per_file["list.py"][2])

    def test_a_list_under_the_scale_does_not_count(self):
        entries = ['    "entry shape sep_%s fires",' % ch
                   for ch in "abcdefg"]
        entries += ['    "other shape sep_%s fires",' % ch
                    for ch in "xyz"]
        # Seven entries of one template and three of another:
        # neither masked group stands at the scale of 8.
        self._list_file("list.py", entries)
        per_file = DA.templated_lines(self.root, ["list.py"])
        self.assertEqual(0, per_file["list.py"][2])

    def test_single_token_lines_count_only_exactly(self):
        distinct = ['    "alpha",', '    "beta",',
                    '    "gamma",', '    "delta",',
                    '    "epsilon",', '    "zeta",',
                    '    "eta",', '    "theta",']
        self._list_file("a.py", distinct)
        per_file = DA.templated_lines(self.root, ["a.py"])
        self.assertEqual(0, per_file["a.py"][2])
        self._list_file("b.py", ['    "same",'] * 8)
        per_file = DA.templated_lines(self.root, ["b.py"])
        self.assertEqual(8, per_file["b.py"][2])

    def test_exact_repetition_counts_as_templated(self):
        self._list_file("a.py", ['    "value computes 1",'] * 8)
        per_file = DA.templated_lines(self.root, ["a.py"])
        self.assertEqual(8, per_file["a.py"][2])

    def test_unique_code_counts_nothing_templated(self):
        entries = ['    "line_%d value_%d other_%d",' % (i, i, i)
                   for i in range(40)]
        self._list_file("a.py", entries)
        per_file = DA.templated_lines(self.root, ["a.py"])
        self.assertEqual(0, per_file["a.py"][2])

    def test_total_latent_unions_near_and_templated(self):
        # BLOCK repeated in two files is near (the window
        # repeats); the templated list beside it adds its
        # own lines once to the total latent figure.
        _write(self.root, "first.py",
               ["alpha = 1"] + BLOCK + ["omega = 2"])
        _write(self.root, "second.py",
               ["beta = 1"] + BLOCK + ["zeta = 2"])
        self._list_file("list.py",
                        ['    "entry shape sep_%s fires",' % ch
                         for ch in "abcdefghij"])
        result = DA.audit(self.root)
        self.assertEqual(10, result["templated_lines"])
        self.assertEqual(16, result["near_duplicate_lines"])
        self.assertEqual(
            26, result["total_latent_lines"])
        self.assertEqual(
            result["templated_lines"],
            sum(f["templated_lines"]
                for f in result["top_templated_files"]))


class ExactCopyTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = self._tmp.name

    def tearDown(self):
        self._tmp.cleanup()

    def test_copies_past_the_first_are_charged(self):
        body = ["line %d" % i for i in range(10)]
        _write(self.root, "x.txt", body)
        _write(self.root, "y.txt", body)
        _write(self.root, "z.txt", body)
        _write(self.root, "other.txt", ["different"])
        total, groups = DA.exact_copies(
            self.root, DA.tracked_files(self.root))
        self.assertEqual(20, total)
        self.assertEqual(1, len(groups))

    def test_distinct_files_charge_nothing(self):
        _write(self.root, "x.txt", ["one"])
        _write(self.root, "y.txt", ["two"])
        total, groups = DA.exact_copies(
            self.root, DA.tracked_files(self.root))
        self.assertEqual(0, total)
        self.assertEqual([], groups)


class ReferenceTests(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = self._tmp.name

    def tearDown(self):
        self._tmp.cleanup()

    def test_named_module_is_referenced_lonely_one_is_not(self):
        _write(self.root, os.path.join("pkg", "named_mod.py"),
               ["X = 1"])
        _write(self.root, os.path.join("pkg", "lonely_mod.py"),
               ["Y = 2"])
        _write(self.root, "user.py",
               ["from pkg import named_mod", "print(named_mod.X)"])
        _write(self.root, "notes.txt",
               ["the entry point is user.py, run by hand"])
        files = DA.tracked_files(self.root)
        python_files = [f for f in files if f.endswith(".py")]
        unreferenced = DA.unreferenced_python(
            self.root, files, set(python_files))
        self.assertEqual(
            [os.path.join("pkg", "lonely_mod.py")], unreferenced)

    def test_test_files_are_reached_by_discovery(self):
        _write(self.root,
               os.path.join("runner", "tests", "test_lonely.py"),
               ["import unittest"])
        _write(self.root, "main.py", ["print('hi')"])
        files = DA.tracked_files(self.root)
        python_files = [f for f in files if f.endswith(".py")]
        unreferenced = DA.unreferenced_python(
            self.root, files, set(python_files))
        self.assertNotIn(
            os.path.join("runner", "tests", "test_lonely.py"),
            unreferenced)


class GeneratedMarkerTests(unittest.TestCase):
    def test_generated_marker_is_named(self):
        with tempfile.TemporaryDirectory() as root:
            _write(root, "made.py",
                   ["# generated by a tool", "X = 1"])
            _write(root, "hand.py", ["# written by hand", "Y = 2"])
            marked = DA.generated_marked(root, DA.tracked_files(root))
            self.assertEqual(["made.py"], marked)


class WholeMeasureTests(unittest.TestCase):
    def test_measure_shape_and_non_latent_derivation(self):
        with tempfile.TemporaryDirectory() as root:
            _write(root, "first.py",
                   ["alpha = 1"] + BLOCK + ["omega = 2"])
            _write(root, "second.py",
                   ["beta = 1"] + BLOCK + ["zeta = 2"])
            _write(root, "notes.txt",
                   ["first and second share a block"])
            result = DA.audit(root)
            for key in ("tree_lines", "python_files", "python_lines",
                        "near_duplicate_lines",
                        "near_duplicate_percent_tree",
                        "near_duplicate_percent_python",
                        "near_duplicate_test_lines",
                        "near_duplicate_production_lines",
                        "non_latent_percent",
                        "not_near_duplicate_percent_tree",
                        "exact_copy_lines",
                        "templated_lines",
                        "templated_percent_tree",
                        "templated_percent_python",
                        "templated_test_lines",
                        "templated_production_lines",
                        "total_latent_lines",
                        "total_latent_percent_tree",
                        "python_latent_lines",
                        "python_latent_percent",
                        "python_non_latent_percent",
                        "python_latent_test_lines",
                        "python_latent_production_lines",
                        "python_production_lines",
                        "python_latent_production_percent",
                        "top_templated_files",
                        "exact_copy_percent_tree",
                        "unreferenced_python", "generated_marked",
                        "top_files"):
                self.assertIn(key, result)
            self.assertEqual(16, result["near_duplicate_lines"])
            self.assertEqual(
                round(100.0 - result["total_latent_percent_tree"], 2),
                result["non_latent_percent"])
            self.assertEqual(
                round(100.0 - result["near_duplicate_percent_tree"], 2),
                result["not_near_duplicate_percent_tree"])
            # On this fixture every latent mark is a near
            # mark, so the two quantities coincide; the
            # NonLatentDefinitionTests fixtures are where
            # they separate.
            self.assertEqual(
                result["non_latent_percent"],
                result["not_near_duplicate_percent_tree"])
            self.assertEqual([], result["unreferenced_python"])


class NonLatentDefinitionTests(unittest.TestCase):
    """The name non-latent names one quantity: the complement
    of the total latent figure, the definition the statistics
    record carries. The near-only complement is a different
    quantity under its own name. These fixtures hold marks
    outside the near marks, so the two definitions provably
    differ on them (the resolution is recorded in
    docs/infrastructure-documents/project/
    non-latent-definition-fix-2026-11-23.md)."""

    def test_exact_marks_outside_near_marks_separate_them(self):
        with tempfile.TemporaryDirectory() as root:
            body = ["alpha line", "beta line"]
            _write(root, "x.txt", body)
            _write(root, "y.txt", body)
            result = DA.audit(root)
            self.assertEqual(4, result["tree_lines"])
            self.assertEqual(
                0.0, result["near_duplicate_percent_tree"])
            self.assertEqual(
                50.0, result["exact_copy_percent_tree"])
            self.assertEqual(
                50.0, result["total_latent_percent_tree"])
            self.assertEqual(50.0, result["non_latent_percent"])
            self.assertEqual(
                100.0, result["not_near_duplicate_percent_tree"])

    def test_templated_marks_outside_near_marks_separate_them(self):
        with tempfile.TemporaryDirectory() as root:
            entries = ['    "entry shape sep_%s fires",' % ch
                       for ch in "abcdefghij"]
            _write(root, "list.py",
                   ["ENTRIES = ["] + entries + ["]"])
            result = DA.audit(root)
            self.assertEqual(12, result["tree_lines"])
            self.assertEqual(10, result["templated_lines"])
            self.assertEqual(0, result["near_duplicate_lines"])
            self.assertEqual(10, result["total_latent_lines"])
            self.assertEqual(
                83.33, result["total_latent_percent_tree"])
            self.assertEqual(16.67, result["non_latent_percent"])
            self.assertEqual(
                100.0, result["not_near_duplicate_percent_tree"])

    def test_summary_labels_each_figure_by_its_definition(self):
        with tempfile.TemporaryDirectory() as root:
            body = ["alpha line", "beta line"]
            _write(root, "x.txt", body)
            _write(root, "y.txt", body)
            summary = DA._summary(DA.audit(root))
            self.assertIn(
                "non-latent (the complement of total latent): "
                "50.0%", summary)
            self.assertIn(
                "not marked near-duplicate: 100.0% of the tree",
                summary)


class PythonOnlyFigureTests(unittest.TestCase):
    """The Python-only latent figure (2027-01-02): the total
    latent measure over the Python lines alone, carried
    beside the tree-wide figure. Its denominator is the
    Python lines, so bulk outside the Python -- the data
    banks, the documents -- cannot dilute it; its latent
    lines are the union marks in the Python files plus a
    Python file that is itself a copy past the first,
    charged whole, and they split between the tests and
    production as the near and templated figures split
    theirs."""

    def test_the_marks_over_python_alone(self):
        with tempfile.TemporaryDirectory() as root:
            _write(root, "first.py",
                   ["alpha = 1"] + BLOCK + ["omega = 2"])
            _write(root, "second.py",
                   ["beta = 1"] + BLOCK + ["zeta = 2"])
            _write(root, "notes.txt",
                   ["first and second share a block"])
            result = DA.audit(root)
            self.assertEqual(20, result["python_lines"])
            self.assertEqual(16, result["python_latent_lines"])
            self.assertEqual(
                80.0, result["python_latent_percent"])
            self.assertEqual(
                20.0, result["python_non_latent_percent"])
            self.assertEqual(
                0, result["python_latent_test_lines"])
            self.assertEqual(
                16, result["python_latent_production_lines"])
            # The one text line outside the Python enters
            # the tree figure's denominator only.
            self.assertEqual(
                76.19, result["total_latent_percent_tree"])

    def test_the_split_follows_the_tests_prefix(self):
        with tempfile.TemporaryDirectory() as root:
            _write(root, "prod.py",
                   BLOCK + ["prod_a = 1", "prod_b = 2"])
            _write(root, os.path.join(
                "runner", "tests", "test_dup.py"),
                BLOCK + ["test_a = 1", "test_b = 2"])
            result = DA.audit(root)
            self.assertEqual(
                8, result["python_latent_test_lines"])
            self.assertEqual(
                8, result["python_latent_production_lines"])
            self.assertEqual(
                16, result["python_latent_lines"])

    def test_a_python_exact_copy_is_charged_whole(self):
        with tempfile.TemporaryDirectory() as root:
            body = ["x = 1", "y = 2", "z = 3"]
            _write(root, "a.py", body)
            _write(root, "b.py", body)
            result = DA.audit(root)
            self.assertEqual(3, result["exact_copy_lines"])
            self.assertEqual(3, result["python_latent_lines"])
            self.assertEqual(
                50.0, result["python_latent_percent"])
            self.assertEqual(3, result["total_latent_lines"])

    def test_a_non_python_copy_is_not_charged_to_it(self):
        with tempfile.TemporaryDirectory() as root:
            body = ["alpha line", "beta line"]
            _write(root, "x.txt", body)
            _write(root, "y.txt", body)
            result = DA.audit(root)
            self.assertEqual(2, result["total_latent_lines"])
            self.assertEqual(0, result["python_lines"])
            self.assertEqual(0, result["python_latent_lines"])
            self.assertEqual(
                0.0, result["python_latent_percent"])
            self.assertEqual(
                100.0, result["python_non_latent_percent"])

    def test_data_bulk_dilutes_the_tree_figure_not_this_one(self):
        with tempfile.TemporaryDirectory() as root:
            _write(root, "data.txt",
                   ["row %d stands alone here" % i
                    for i in range(200)])
            _write(root, "first.py",
                   ["alpha = 1"] + BLOCK + ["omega = 2"])
            _write(root, "second.py",
                   ["beta = 1"] + BLOCK + ["zeta = 2"])
            result = DA.audit(root)
            self.assertEqual(
                7.27, result["total_latent_percent_tree"])
            self.assertEqual(
                80.0, result["python_latent_percent"])
            self.assertGreater(
                result["python_latent_percent"],
                result["total_latent_percent_tree"])

    def test_the_summary_states_the_python_figure(self):
        with tempfile.TemporaryDirectory() as root:
            _write(root, "first.py",
                   ["alpha = 1"] + BLOCK + ["omega = 2"])
            _write(root, "second.py",
                   ["beta = 1"] + BLOCK + ["zeta = 2"])
            summary = DA._summary(DA.audit(root))
            self.assertIn(
                "python-only latent (the same measure over "
                "the Python lines alone): 16 lines", summary)
            self.assertIn("80.0% of the Python", summary)
            self.assertIn(
                "python non-latent (the complement of the "
                "python-only figure): 20.0%", summary)


class ProductionOnlyFigureTests(unittest.TestCase):
    """The production-only latent figure (2027-01-02): the
    Python-only measure taken over the production Python
    lines alone -- the Python outside runner/tests/. Its
    denominator is python_production_lines, so the tests'
    bulk and their deliberate repetition cannot move it,
    and the data banks never enter it at all: it is the
    watch on the code that ships, the figure the
    statistics record keeps its baseline against."""

    def test_the_production_share_over_production_lines(self):
        with tempfile.TemporaryDirectory() as root:
            _write(root, "first.py",
                   ["alpha = 1"] + BLOCK + ["omega = 2"])
            _write(root, "second.py",
                   ["beta = 1"] + BLOCK + ["zeta = 2"])
            _write(root, "notes.txt",
                   ["first and second share a block"])
            result = DA.audit(root)
            self.assertEqual(20, result["python_lines"])
            self.assertEqual(
                20, result["python_production_lines"])
            self.assertEqual(
                16, result["python_latent_production_lines"])
            self.assertEqual(
                80.0, result["python_latent_production_percent"])

    def test_the_tests_bulk_does_not_move_it(self):
        with tempfile.TemporaryDirectory() as root:
            _write(root, "prod.py",
                   BLOCK + ["prod_a = 1", "prod_b = 2"])
            _write(root, os.path.join(
                "runner", "tests", "test_dup.py"),
                BLOCK + ["test_a = 1", "test_b = 2"])
            _write(root, os.path.join(
                "runner", "tests", "test_bulk.py"),
                ["bulk_%d = %d" % (i, i) for i in range(200)])
            result = DA.audit(root)
            self.assertEqual(220, result["python_lines"])
            self.assertEqual(
                10, result["python_production_lines"])
            self.assertEqual(
                8, result["python_latent_production_lines"])
            self.assertEqual(
                80.0, result["python_latent_production_percent"])
            # The Python-wide figure takes the tests'
            # denominator and falls; the production
            # figure stands where the production code
            # put it.
            self.assertEqual(
                7.27, result["python_latent_percent"])

    def test_no_production_python_reads_zero(self):
        with tempfile.TemporaryDirectory() as root:
            _write(root, os.path.join(
                "runner", "tests", "test_only.py"),
                BLOCK + ["test_a = 1", "test_b = 2"])
            _write(root, "notes.txt", ["nothing ships here"])
            result = DA.audit(root)
            self.assertEqual(
                0, result["python_production_lines"])
            self.assertEqual(
                0, result["python_latent_production_lines"])
            self.assertEqual(
                0.0, result["python_latent_production_percent"])

    def test_the_summary_states_the_production_figure(self):
        with tempfile.TemporaryDirectory() as root:
            _write(root, "first.py",
                   ["alpha = 1"] + BLOCK + ["omega = 2"])
            _write(root, "second.py",
                   ["beta = 1"] + BLOCK + ["zeta = 2"])
            summary = DA._summary(DA.audit(root))
            self.assertIn(
                "production-only latent (over the "
                "production Python lines alone): 80.0% "
                "of 20 lines", summary)


if __name__ == "__main__":
    unittest.main()
