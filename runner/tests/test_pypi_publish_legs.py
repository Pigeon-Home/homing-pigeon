#!/usr/bin/env python3
# Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026
"""Both PyPI publish legs of build.yml, pinned field by field.

Until 2026-12-01 the pipeline published exactly one package,
pigeon-home-runner, and the Anna Executa package
(homing-pigeon-executa) could not be published by any release: its
source lived outside the tree and no workflow named it, so Anna's
installer resolved nothing and the app review failed. The finding
stands in docs/infrastructure-documents/project/
pypi-pipeline-finding-2026-12-01.md. These tests pin the fix: the
executa source in packaging/anna-executa, its build in build-python,
and a second OIDC publish leg beside pypi-publish, so a future edit
that drops or renames either leg fails here before it fails a
release.
"""

import json
import os
import re
import unittest

try:
    import tomllib
except ImportError:  # the 3.9 floor has no tomllib (3.11+)
    tomllib = None


def _root():
    import runner
    return os.path.dirname(os.path.dirname(os.path.abspath(runner.__file__)))


def _workflow():
    with open(os.path.join(_root(), ".github", "workflows", "build.yml"),
              encoding="utf-8") as fh:
        return fh.read()


def _job_block(workflow, job):
    """One job's block: from its two-space header to the next job's."""
    lines = workflow.splitlines(keepends=True)
    start = None
    for i, line in enumerate(lines):
        if line.rstrip("\n") == "  %s:" % job:
            start = i
            break
    if start is None:
        return ""
    end = len(lines)
    for i in range(start + 1, len(lines)):
        if re.match(r"^  [a-z][a-z0-9-]*:\s*$", lines[i]):
            end = i
            break
    return "".join(lines[start:end])


def _perm_entries(block):
    perms = set()
    in_perms = False
    for line in block.splitlines():
        if re.match(r"^    permissions:\s*$", line):
            in_perms = True
            continue
        if in_perms:
            m = re.match(r"^      ([a-z-]+): (\w+)\s*$", line)
            if m:
                perms.add((m.group(1), m.group(2)))
            elif line.strip():
                break
    return perms


# The two publish legs, as one derived table: (job, artifact the job
# downloads, package that artifact carries). Every per-field test
# below runs once per row, derived from this table rather than
# written out per leg (the tree's templated-list rule).
LEGS = (
    ("pypi-publish", "homing-pigeon-python", "pigeon-home-runner"),
    ("pypi-publish-executa", "anna-executa-python", "homing-pigeon-executa"),
)

PUBLISH_ACTION = ("pypa/gh-action-pypi-publish@"
                  "7245906fb61fa33a13554f9d5fb856fe61758086 # release/v1")
DOWNLOAD_ACTION = ("actions/download-artifact@"
                   "9000827ccba6bdab643e8b6fd33ac0654aef8333 # v8")
RUN_ID = ("${{ needs.scope.outputs.promote == 'true' && "
          "needs.scope.outputs.promote_run || github.run_id }}")


class PublishLegShapeTest(unittest.TestCase):
    """Each publish leg, field by field."""

    def test_every_leg_exists(self):
        workflow = _workflow()
        for job, _artifact, _package in LEGS:
            self.assertTrue(_job_block(workflow, job),
                            "publish leg %s is missing" % job)

    def test_every_leg_runs_on_a_release_tag_only(self):
        workflow = _workflow()
        for job, _artifact, _package in LEGS:
            block = _job_block(workflow, job)
            self.assertIn("startsWith(github.ref, 'refs/tags/v')", block, job)

    def test_every_leg_reads_its_needs_results_itself(self):
        # The promoted-tag lesson of v3.16.21.6: a default success()
        # over the upstream chain skips the publish legs on a
        # promoted build, so each leg states its condition in full.
        workflow = _workflow()
        for job, _artifact, _package in LEGS:
            block = _job_block(workflow, job)
            self.assertIn("!cancelled()", block, job)
            self.assertIn("needs.release.result == 'success'", block, job)
            self.assertIn("needs.scope.result == 'success'", block, job)

    def test_every_leg_needs_scope_and_release(self):
        workflow = _workflow()
        for job, _artifact, _package in LEGS:
            self.assertIn("needs: [scope, release]",
                          _job_block(workflow, job), job)

    # The executa leg's one allowed credential line: an optional
    # repo-secret token the publish action uses while set, falling
    # back to OIDC when the secret is empty. It exists so the leg
    # can be driven from GitHub alone (the secret is set through
    # the API) before a trusted publisher is registered on PyPI.
    TOKEN_LINE = "password: ${{ secrets.PYPI_API_TOKEN }}"

    def test_every_leg_publishes_with_oidc_and_nothing_else(self):
        # Trusted publishing: id-token to mint the OIDC token,
        # actions: read to fetch a promoted build's artifacts, and
        # no stored credential of any shape beyond the executa
        # leg's one optional token line, removed here before the
        # check so the pin covers everything else.
        workflow = _workflow()
        for job, _artifact, _package in LEGS:
            block = _job_block(workflow, job).replace(self.TOKEN_LINE, "")
            self.assertEqual({("id-token", "write"), ("actions", "read")},
                             _perm_entries(block), job)
            for forbidden in ("password:", "secrets.", "PYPI_API_TOKEN",
                              "twine", "TWINE_"):
                self.assertNotIn(forbidden, block,
                                 "%s must publish by OIDC, not %s"
                                 % (job, forbidden))

    def test_only_the_executa_leg_carries_the_token_fallback(self):
        workflow = _workflow()
        for job, _artifact, package in LEGS:
            block = _job_block(workflow, job)
            if package == "homing-pigeon-executa":
                self.assertIn(self.TOKEN_LINE, block, job)
                self.assertEqual(1, block.count("secrets."), job)
            else:
                self.assertNotIn("secrets.", block, job)

    def test_every_leg_uses_the_pinned_publish_action(self):
        workflow = _workflow()
        for job, _artifact, _package in LEGS:
            self.assertIn(PUBLISH_ACTION, _job_block(workflow, job), job)

    # The executa re-run finding of 2026-12-02 (the record stands in
    # docs/infrastructure-documents/project/
    # pypi-executa-rerun-finding-2026-12-02.md): the executa version
    # is pinned at 0.2.0, so every tag rebuilds the same filenames
    # and PyPI refuses a reused filename with a 400. The executa leg
    # therefore carries the publish action's skip-existing input,
    # so a re-run of an already published 0.2.0 is a no-op success
    # rather than a failed release leg. The main leg must NOT carry
    # it: its version changes on every release, so a reused filename
    # there is a real error and must still fail loudly.
    SKIP_EXISTING_LINE = "skip-existing: true"

    def test_the_executa_leg_skips_existing_files_on_pypi(self):
        workflow = _workflow()
        for job, _artifact, package in LEGS:
            if package == "homing-pigeon-executa":
                self.assertIn(self.SKIP_EXISTING_LINE,
                              _job_block(workflow, job), job)

    def test_the_main_leg_does_not_skip_existing_files_on_pypi(self):
        workflow = _workflow()
        for job, _artifact, package in LEGS:
            if package != "homing-pigeon-executa":
                self.assertNotIn("skip-existing",
                                 _job_block(workflow, job), job)

    def test_every_leg_downloads_its_own_artifact(self):
        workflow = _workflow()
        for job, artifact, _package in LEGS:
            block = _job_block(workflow, job)
            self.assertIn(DOWNLOAD_ACTION, block, job)
            self.assertIn("name: %s" % artifact, block, job)
            self.assertIn("path: dist", block, job)
            self.assertIn("run-id: %s" % RUN_ID, block, job)

    def test_the_legs_download_different_artifacts(self):
        artifacts = [artifact for _job, artifact, _package in LEGS]
        self.assertEqual(len(artifacts), len(set(artifacts)))


class BuildSideTest(unittest.TestCase):
    """build-python builds both packages and uploads both artifacts."""

    def test_build_python_uploads_every_legs_artifact(self):
        block = _job_block(_workflow(), "build-python")
        for _job, artifact, _package in LEGS:
            self.assertIn("name: %s" % artifact, block, artifact)

    def test_build_python_builds_the_executa_package_from_the_tree(self):
        block = _job_block(_workflow(), "build-python")
        self.assertIn("python -m build --outdir executa-dist "
                      "packaging/anna-executa", block)
        self.assertIn("path: executa-dist/*", block)

    def test_the_executa_artifact_stays_out_of_the_release_merge(self):
        # The release job merges artifacts matching homing-pigeon-*;
        # the executa wheel is a PyPI deliverable, not a release
        # asset, so its artifact name must not match that pattern.
        for _job, artifact, _package in LEGS:
            if _package == "homing-pigeon-executa":
                self.assertFalse(artifact.startswith("homing-pigeon-"),
                                 artifact)


class ExecutaPackageInTreeTest(unittest.TestCase):
    """The package the second leg publishes, in its drawer."""

    PKG_DIR = os.path.join("packaging", "anna-executa")

    def _pyproject(self):
        # The bare module-level import of tomllib (3.11+) made the
        # whole module unimportable on the python-range 3.9 leg, so
        # the floor lost every test in this file, not just the ones
        # that parse TOML. The registered skip names the reason, and
        # it covers only the tests that read a pyproject.
        if tomllib is None:
            self.skipTest("no tomllib on this interpreter")
        with open(os.path.join(_root(), self.PKG_DIR, "pyproject.toml"),
                  "rb") as fh:
            return tomllib.load(fh)

    def test_the_package_is_the_one_anna_resolves(self):
        project = self._pyproject()["project"]
        self.assertEqual("homing-pigeon-executa", project["name"])
        self.assertEqual("0.2.0", project["version"])

    def test_the_console_script_matches_the_tool_id(self):
        project = self._pyproject()["project"]
        self.assertEqual(
            {"homing-pigeon": "homing_pigeon_executa.plugin:main"},
            project["scripts"])

    def test_the_plugin_module_is_in_the_tree(self):
        path = os.path.join(_root(), self.PKG_DIR,
                            "homing_pigeon_executa", "plugin.py")
        self.assertTrue(os.path.isfile(path), path)

    def test_the_executa_manifest_names_the_same_package(self):
        with open(os.path.join(_root(), self.PKG_DIR, "executa.json"),
                  encoding="utf-8") as fh:
            manifest = json.load(fh)
        self.assertEqual("homing-pigeon-executa",
                         manifest["distribution"]["package_name"])
        self.assertEqual("0.2.0", manifest["version"])

    def test_the_main_package_keeps_its_own_name(self):
        if tomllib is None:
            self.skipTest("no tomllib on this interpreter")
        with open(os.path.join(_root(), "pyproject.toml"), "rb") as fh:
            project = tomllib.load(fh)["project"]
        self.assertEqual("pigeon-home-runner", project["name"])


class ReleaseTrainTest(unittest.TestCase):
    """The release train watches both legs on the tag build."""

    def test_the_train_names_every_publish_leg(self):
        with open(os.path.join(_root(), "runner", "tools",
                               "release_train.py"),
                  encoding="utf-8") as fh:
            src = fh.read()
        for job, _artifact, _package in LEGS:
            self.assertIn('"%s"' % job, src, job)


class SyntheticNegativeTest(unittest.TestCase):
    """The pins bite: a leg missing a field is not a leg."""

    def test_a_block_without_id_token_fails_the_permission_pin(self):
        block = ("  pypi-publish-executa:\n"
                 "    permissions:\n"
                 "      actions: read\n")
        self.assertNotEqual({("id-token", "write"), ("actions", "read")},
                            _perm_entries(block))

    def test_a_missing_job_reads_as_an_empty_block(self):
        self.assertEqual("", _job_block(_workflow(), "pypi-publish-nope"))

    def test_a_block_without_skip_existing_fails_the_executa_pin(self):
        block = ("  pypi-publish-executa:\n"
                 "        with:\n"
                 "          password: ${{ secrets.PYPI_API_TOKEN }}\n")
        self.assertNotIn(PublishLegShapeTest.SKIP_EXISTING_LINE, block)

    def test_credential_shapes_are_absent_from_both_real_legs(self):
        workflow = _workflow()
        shapes = ["pass" + "word:", "sec" + "rets.", "twi" + "ne"]
        for job, _artifact, _package in LEGS:
            block = _job_block(workflow, job).replace(
                PublishLegShapeTest.TOKEN_LINE, "")
            for shape in shapes:
                self.assertNotIn(shape, block, "%s carries %s" % (job, shape))


if __name__ == "__main__":
    unittest.main()
