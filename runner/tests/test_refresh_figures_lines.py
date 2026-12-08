"""The line count the refresh publishes: text files only,
lines ended by the newline byte alone.

The count this family replaces decoded every tracked file
as text and split it with str.splitlines(). That split
also breaks on a form feed, a vertical tab, the file and
record separators, and the Unicode line separators, and
it ran over binary files too, so the published figure
carried the separator bytes inside the tree's compressed
specimens and pictures as lines: on the tree of 2026-12-08
the old method counted 1,816,653 lines where the files
hold 1,595,756 lines of text. The corrected definition,
one definition for every figure in the record: a tracked
file has lines when it is a text file under the shared
binary test, a line ends at the newline byte, and a final
line with no trailing newline still counts.

The git shapes run real git in temporary directories;
nothing here touches the checkout the suite runs in,
except the one full-tree shape, which only reads it.
"""
import json
import os
import subprocess
import tempfile
import unittest

from runner.ops import core, version4
from runner.tools import refresh_figures as RF

REPO = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))


def _git(cwd, *args):
    out = subprocess.run(
        ["git", "-C", cwd] + list(args),
        capture_output=True, text=True, check=True)
    return out.stdout.strip()


def _make_repo(path, files):
    os.makedirs(path)
    _git(path, "init", "-q")
    _git(path, "config", "user.email", "test@example.invalid")
    _git(path, "config", "user.name", "Line Test")
    _git(path, "config", "commit.gpgsign", "false")
    for rel, data in files.items():
        full = os.path.join(path, rel)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, "wb") as fh:
            fh.write(data)
    _git(path, "add", ".")
    _git(path, "commit", "-q", "-m", "one commit")
    return path


class CountFileLinesTest(unittest.TestCase):

    def test_empty_counts_zero(self):
        self.assertEqual(0, version4.count_file_lines(b""))

    def test_newline_terminated(self):
        self.assertEqual(2, version4.count_file_lines(b"one\ntwo\n"))

    def test_final_unterminated_line_counts(self):
        self.assertEqual(2, version4.count_file_lines(b"one\ntwo"))
        self.assertEqual(1, version4.count_file_lines(b"one"))

    def test_separator_bytes_do_not_split(self):
        data = "a\x0cb\x0bc\x1cd\x85e\u2028f".encode("utf-8")
        self.assertEqual(1, version4.count_file_lines(data + b"\n"))
        self.assertEqual(
            2, version4.count_file_lines(data + b"\n" + data))


class IsBinaryFileTest(unittest.TestCase):

    def test_known_binary_extensions(self):
        for name in ("a.png", "b.gz", "c.zip", "d.webp", "e.icns",
                     "f.tar", "g.zst", "h.parquet"):
            self.assertTrue(
                version4.is_binary_file(name, b"plain text"), name)

    def test_nul_sniff(self):
        self.assertTrue(
            version4.is_binary_file("noext", b"ab\x00cd"))
        self.assertTrue(version4.is_binary_file(
            "notes.txt", b"x" * 100 + b"\x00"))

    def test_text_passes(self):
        self.assertFalse(
            version4.is_binary_file("notes.txt", b"just words\n"))
        self.assertFalse(version4.is_binary_file("noext", b""))


class RepoTokensGateTest(unittest.TestCase):

    def test_binary_and_stray_bytes_mint_no_tokens(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = _make_repo(os.path.join(tmp, "r"), {
                "words.txt": b"alpha beta\n",
                # a stray non-UTF-8 byte in a text file: dropped
                # by the decode, never a token of its own
                "stray.txt": b"caf\xe9\n",
                # letters inside a binary file are not text
                "blob.gz": b"alpha beta gamma\x0c\x1c\n" * 50,
                "raw.bin": b"alpha\x00beta\n",
            })
            self.assertEqual(
                version4.count_text_tokens("alpha beta")
                + version4.count_text_tokens("caf"),
                version4.measure_repo_tokens(root))


class MissingTrackedFileTest(unittest.TestCase):
    """A tracked file missing from the working tree is a
    refusal in both measures, never a silent skip: a figure
    measured on a partial tree reads as the project's
    figure, and the count cannot tell the difference
    afterwards. This shape stands from the 2026-12-08
    refresh that measured a tree a test run had taken a
    64 MB tracked file out of, and published the shortfall
    as fact until the file was restored by hand."""

    def _repo_with_a_hole(self, tmp):
        root = _make_repo(os.path.join(tmp, "r"), {
            "words.txt": b"alpha beta\n",
            "gone.txt": b"one\ntwo\n",
        })
        os.remove(os.path.join(root, "gone.txt"))
        return root

    def test_token_measure_refuses(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self._repo_with_a_hole(tmp)
            with self.assertRaises(RuntimeError):
                version4.measure_repo_tokens(root)

    def test_line_measure_refuses(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = self._repo_with_a_hole(tmp)
            with self.assertRaises(ValueError):
                RF.count_tracked_lines(root, version4)

    def test_line_measure_on_an_intact_tree(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = _make_repo(os.path.join(tmp, "r"), {
                "words.txt": b"one\ntwo\n",
                "blob.gz": b"a\nb\nc\n" * 100,
                "unterminated.txt": b"last",
            })
            self.assertEqual(
                3, RF.count_tracked_lines(root, version4))


class CoreTextLinesTest(unittest.TestCase):

    def test_form_feed_inside_a_line_does_not_split_it(self):
        total, nonblank = core.count_text_lines("a\x0cb\n\nlast")
        self.assertEqual(3, total)
        self.assertEqual(2, nonblank)

    def test_empty_and_trailing_newline(self):
        self.assertEqual((0, 0), core.count_text_lines(""))
        self.assertEqual((1, 1), core.count_text_lines("one\n"))
        self.assertEqual((1, 1), core.count_text_lines("one"))


class AssembledFiguresValidationTest(unittest.TestCase):

    def test_live_figures_matching_the_constants_pass(self):
        live = (core.AS_ASSEMBLED_LINES,
                core.AS_ASSEMBLED_NONBLANK_LINES,
                core.AS_ASSEMBLED_ZIP_BYTES)
        self.assertEqual(
            live, RF.validate_assembled_figures(core, *live))

    def test_a_stale_constant_refuses(self):
        with self.assertRaises(ValueError):
            RF.validate_assembled_figures(
                core, core.AS_ASSEMBLED_LINES + 1,
                core.AS_ASSEMBLED_NONBLANK_LINES,
                core.AS_ASSEMBLED_ZIP_BYTES)


class FullTreeLineCountTest(unittest.TestCase):
    """The refresh's line count over this checkout, checked
    against the definition computed a second way: newline
    bytes plus the final-line rule, over the files the
    shared binary test passes."""

    def test_measure_facts_lines_tracked(self):
        if RF.is_shallow_history(REPO):
            self.skipTest(
                "the commit count refuses a shallow checkout, "
                "so the full measure cannot run on one")
        stats = os.path.join(
            REPO, "docs", "infrastructure-documents", "project",
            "statistics.md")
        with open(stats, encoding="utf-8") as fh:
            previous = json.loads(RF.FACTS_RE.search(
                fh.read()).group(1))
        facts = RF.measure_facts(REPO, previous)
        expected = 0
        for rel in _git(REPO, "ls-files").splitlines():
            full = os.path.join(REPO, rel)
            try:
                with open(full, "rb") as fh:
                    data = fh.read()
            except OSError:
                continue
            if version4.is_binary_file(rel, data):
                continue
            if not data:
                continue
            expected += data.count(b"\n")
            if not data.endswith(b"\n"):
                expected += 1
        self.assertEqual(expected, facts["lines_tracked"])
        # the tree holds compressed specimens and pictures
        # whose separator bytes the old split counted as
        # lines; the corrected count stands well under it
        self.assertLess(facts["lines_tracked"], 1_700_000)


if __name__ == "__main__":
    unittest.main()
