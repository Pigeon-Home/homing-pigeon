# Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026
"""One shared stand-aside for tests that measure the tree (Q170).

mutmut runs the suite inside a copy (`mutants/`): no git index,
the mutated file ballooned with one copy per mutant, sources
trampolined. A test that measures the tree it stands in -- a
tracked-tree scan, a live count held against a recorded figure
-- cannot hold there, and its failure in mutmut's stats pass
ends the run before any mutant is tested. Those tests stand
aside inside a mutant copy and run exactly as before outside
one, through this one helper:

- as a class decorator: ``@skip_in_mutant_copy`` over a
  ``unittest.TestCase`` subclass skips the whole class;
- as a call at the top of a test method:
  ``skip_in_mutant_copy(self)`` skips that test.

mutmut sets `MUTANT_UNDER_TEST` for the stats pass (to
``stats``) and for every mutant (to the mutant's id), so the
helper keys on the variable's presence, any value. The reason
is registered in `runner/tests/test_skip_registry.py`.

The variable alone proved not to be enough: in the hosted
runner's stats pass (mutation-seeded, 2026-12-31) it never
reached the test process -- mutmut's fork path there does not
carry the parent's late env write -- and the tree-walk test
failed the stats pass on mutmut's own ``__mutmut_orig``
copies. The copy's location is the same fact stated without
the environment: this module's own file lives under a
directory named ``mutants`` exactly when the suite runs in
the copy (mutmut's default layout, which this tree uses),
so the helper reads that too.
"""
import os
import unittest


def in_mutant_copy():
    """True when this process runs inside a mutmut copy."""
    if "MUTANT_UNDER_TEST" in os.environ:
        return True
    parts = os.path.abspath(__file__).split(os.sep)
    return "mutants" in parts


def skip_in_mutant_copy(target=None):
    """Skip the decorated class, or the calling test, inside a
    mutant copy; a no-op outside one."""
    if isinstance(target, type):
        return unittest.skipIf(
            in_mutant_copy(),
            "inside a mutant copy: this test measures the "
            "tracked tree, and mutmut's copy is not it")(target)
    if in_mutant_copy():
        raise unittest.SkipTest(
            "inside a mutant copy: this test measures the "
            "tracked tree, and mutmut's copy is not it")
    return None
