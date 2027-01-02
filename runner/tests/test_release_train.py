#!/usr/bin/env python3
"""runner/tools/release_train.py: the release cycle's mechanical
steps, pinned on scratch trees and sample logs.

The tool exists because the 3.16.20.10 cycle of 2026-11-11 took
three hours of attention for steps a tool can take: the version
moves one step on its rightmost component in three carriers, the
changelog takes its entry before the newest heading, the gate's
job names come from one rule (runner/tools/cut_gate.py, which the
cut and the promotion check read too) rather than a second place,
and a mirror's own words are read out of its publish job's log."""
import contextlib
import importlib.util
import io
import json
import os
import shutil
import sys
import tempfile
import unittest
from unittest import mock

REPO = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
_spec = importlib.util.spec_from_file_location(
    "release_train", os.path.join(REPO, "runner", "tools", "release_train.py"))
rt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(rt)


class VersionTest(unittest.TestCase):
    def test_bump_moves_the_rightmost_component(self):
        self.assertEqual(rt.bump("3.16.20.10"), "3.16.20.11")
        self.assertEqual(rt.bump("3.16.20.9"), "3.16.20.10")
        self.assertEqual(rt.bump("3.15.18.5"), "3.15.18.6")

    def test_the_carriers_are_read_and_written_together(self):
        with tempfile.TemporaryDirectory() as d:
            os.makedirs(os.path.join(d, "runner", "ops"))
            with open(os.path.join(d, "pyproject.toml"), "w") as fh:
                fh.write('[project]\nname = "x"\nversion = "3.16.20.10"\n')
            with open(os.path.join(d, "runner", "_version.py"), "w") as fh:
                fh.write('"""doc"""\n\n__version__ = "3.16.20.10"\n')
            with open(os.path.join(d, "runner", "ops", "install.py"), "w") as fh:
                fh.write('# frozen\n__version__ = "3.16.20.10"\n\nSERVICE = "hp"\n')
            self.assertEqual(set(rt.carriers(d).values()), {"3.16.20.10"})
            rt.write_carriers("3.16.20.11", d)
            self.assertEqual(set(rt.carriers(d).values()), {"3.16.20.11"})
            with open(os.path.join(d, "runner", "ops", "install.py")) as fh:
                self.assertIn('SERVICE = "hp"', fh.read())

    def test_next_version_asks_version4_and_falls_back_to_the_counter(self):
        with mock.patch.object(rt.subprocess, "run",
                               lambda *a, **k: mock.Mock(returncode=0, stdout="measuring...\n3.16.22.1\n", stderr="")):
            self.assertEqual(rt.next_version("3.16.21.10"), "3.16.22.1")
        with mock.patch.object(rt.subprocess, "run",
                               lambda *a, **k: mock.Mock(returncode=1, stdout="", stderr="boom")), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(rt.next_version("3.16.21.10"), "3.16.21.11")
        self.assertIn("moving the counter alone", out.getvalue())

    def test_the_live_carriers_agree(self):
        self.assertEqual(len(set(rt.carriers(REPO).values())), 1)


class ChangelogTest(unittest.TestCase):
    def test_the_entry_lands_before_the_newest_heading(self):
        with tempfile.TemporaryDirectory() as d:
            path = os.path.join(d, rt.CHANGELOG)
            os.makedirs(os.path.dirname(path))
            with open(path, "w") as fh:
                fh.write("# Changelog\n\nIntro.\n\n## 3.16.20.10 - 2026-11-11\n\n- old\n")
            rt.write_changelog("3.16.20.11", ["Fix: a thing", " Fix: another "], "2026-11-12", d)
            with open(path) as fh:
                text = fh.read()
            self.assertIn("Intro.\n\n## 3.16.20.11 - 2026-11-12\n\n- Fix: a thing\n- Fix: another\n\n## 3.16.20.10", text)
            with self.assertRaises(RuntimeError):
                rt.write_changelog("3.16.20.11", ["again"], "2026-11-12", d)


class GateTest(unittest.TestCase):
    def test_the_gate_jobs_are_the_cut_gates_legs(self):
        need = rt.gate_jobs()
        self.assertIn("build-windows", need)
        self.assertIn("build-python", need)
        # exactly the cut gate's legs, a parked leg aside: the count
        # stood at eight until the conductor parked the arm64 Mac
        # leg on 2026-12-16, and the gate reads the same rule
        self.assertEqual(need, set(rt.cut_gate.LEGS) - rt.cut_gate.parked_legs())

    def test_the_verdict_reads_the_newest_uncancelled_run(self):
        # ... of main, by a push or a dispatch: a pull_request run
        # (its tree is the head merged into the base) and a tag build
        # on the same sha are not the gate's build, however new.
        runs = {"workflow_runs": [
            {"id": 1, "conclusion": "cancelled", "event": "push", "head_branch": "main"},
            {"id": 5, "conclusion": "success", "event": "pull_request", "head_branch": "work/next"},
            {"id": 4, "conclusion": "success", "event": "workflow_dispatch", "head_branch": "v3.16.21.4"},
            {"id": 3, "conclusion": "success", "event": "push", "head_branch": "main"},
            {"id": 2, "conclusion": "failure", "event": "push", "head_branch": "main"}]}
        jobs = {"jobs": [{"name": n, "status": "completed", "conclusion": "success"}
                         for n in rt.gate_jobs()]}

        def fake_api(path, method="GET", body=None, raw=False):
            if "/runs?head_sha" in path:
                return runs
            if "/runs/3/jobs" in path:
                return jobs
            raise AssertionError(path)
        with mock.patch.object(rt, "api", fake_api):
            state, detail = rt.gate_verdict("abc")
        self.assertEqual(state, "green")
        self.assertIn("run 3", detail)

    def test_a_red_gate_job_and_a_pending_one(self):
        need = sorted(rt.gate_jobs())
        jobs = [{"name": n, "status": "completed", "conclusion": "success"} for n in need]
        jobs[0]["conclusion"] = "failure"
        jobs[1]["status"] = "in_progress"
        main_run = {"workflow_runs": [{"id": 7, "conclusion": None, "event": "push", "head_branch": "main"}]}
        with mock.patch.object(rt, "api", lambda path, **kw: main_run if "head_sha" in path else {"jobs": jobs}):
            state, detail = rt.gate_verdict("abc")
        self.assertEqual(state, "red")
        self.assertIn(need[0], detail)
        jobs[0]["conclusion"] = "success"
        with mock.patch.object(rt, "api", lambda path, **kw: main_run if "head_sha" in path else {"jobs": jobs}):
            state, detail = rt.gate_verdict("abc")
        self.assertEqual(state, "running")
        self.assertIn(need[1], detail)

    def test_no_run_is_no_verdict(self):
        with mock.patch.object(rt, "api", lambda path, **kw: {"workflow_runs": [
                {"id": 1, "conclusion": "cancelled", "event": "push", "head_branch": "main"},
                {"id": 2, "conclusion": "success", "event": "pull_request", "head_branch": "work/next"}]}):
            self.assertEqual(rt.gate_verdict("abc")[0], "none")


class MirrorEvidenceTest(unittest.TestCase):
    PYPI = ("2026-11-12T04:29:40Z Uploading pigeon_home_runner-3.16.20.10-py3-none-any.whl\n"
            "2026-11-12T04:29:41Z Uploading pigeon_home_runner-3.16.20.10.tar.gz\n"
            "2026-11-12T04:29:42Z View at:\n2026-11-12T04:29:42Z https://pypi.org/project/pigeon-home-runner/3.16.20.10/\n")
    SF = ('2026-11-12T04:30:00Z {"result": {"crtime": 1, "name": "homing-pigeon-linux-x86_64-3.16.20.10.tar.gz", "path": "/v3.16.20.10", "size": 1}}'
          "default linux -> homing-pigeon-linux-x86_64-3.16.20.10.tar.gz\n"
          "2026-11-12T04:30:30Z  * [new tag]           v3.16.20.10 -> v3.16.20.10\n"
          "2026-11-12T04:30:31Z source mirrored to SourceForge git (main + tags)\n")
    GL = "2026-11-12T04:30:00Z uploaded SHA384SUMS\n2026-11-12T04:30:01Z uploaded x.whl\n2026-11-12T04:30:02Z gitlab release v3.16.20.10 created\n"

    def test_each_mirrors_own_lines_are_read(self):
        self.assertEqual(rt.mirror_evidence("pypi-publish", self.PYPI),
                         ["https://pypi.org/project/pigeon-home-runner/3.16.20.10/",
                          "Uploading pigeon_home_runner-3.16.20.10-py3-none-any.whl",
                          "Uploading pigeon_home_runner-3.16.20.10.tar.gz"])
        sf = rt.mirror_evidence("sourceforge", self.SF)
        self.assertIn("default linux -> homing-pigeon-linux-x86_64-3.16.20.10.tar.gz", sf)
        self.assertIn("source mirrored to SourceForge git", sf)
        self.assertTrue(any("v3.16.20.10 -> v3.16.20.10" in x for x in sf))
        self.assertTrue(any('"name": "homing-pigeon-linux-x86_64-3.16.20.10.tar.gz"' in x for x in sf))
        self.assertEqual(rt.mirror_evidence("gitlab", self.GL),
                         ["uploaded SHA384SUMS", "uploaded x.whl", "gitlab release v3.16.20.10 created"])
        self.assertEqual(rt.mirror_evidence("release", self.GL), [])

    def test_image_tags(self):
        self.assertEqual(rt.image_tags("pushing ghcr.io/pigeon-home/homing-pigeon:v3.16.20.10 and ghcr.io/pigeon-home/homing-pigeon:latest ghcr.io/pigeon-home/homing-pigeon:latest"),
                         ["ghcr.io/pigeon-home/homing-pigeon:latest", "ghcr.io/pigeon-home/homing-pigeon:v3.16.20.10"])


class ClockTest(unittest.TestCase):
    """One cycle's timeline, read from a scripted record: the main
    build (not the tag build on the same sha) gives the gate time,
    the cut-release dispatches between the commit and the tag are
    the cycle's, and rows the record lacks read as owed."""
    SHA = "8ef9627fe5a1e9fb5f5ec2513db95f9a39a6a12e"

    def _record(self, path, **kw):
        if path.startswith("/git/ref/tags/"):
            return {"object": {"type": "tag", "sha": "t" * 40}}
        if path.startswith("/git/tags/"):
            return {"tagger": {"date": "2026-11-12T06:37:07Z"}, "object": {"sha": self.SHA}}
        if path.startswith("/commits/"):
            return {"commit": {"committer": {"date": "2026-11-12T06:17:22Z"}}}
        if "/build.yml/runs?head_sha" in path:
            return {"workflow_runs": [
                {"id": 2, "head_branch": "v3.16.21.1", "event": "workflow_dispatch", "conclusion": None,
                 "status": "in_progress",
                 "run_started_at": "2026-11-12T06:37:13Z", "created_at": "2026-11-12T06:37:13Z"},
                {"id": 1, "head_branch": "main", "event": "push", "conclusion": "success", "status": "completed",
                 "run_started_at": "2026-11-12T06:17:27Z", "updated_at": "2026-11-12T06:38:09Z"}]}
        if "/build.yml/runs?branch=v3.16.21.1" in path:
            return {"workflow_runs": [{"id": 2, "status": "in_progress",
                                       "run_started_at": "2026-11-12T06:37:13Z"}]}
        # the cut's reading of main's suite: nothing red before the
        # release commit's own build
        if "/build.yml/runs?branch=main" in path:
            return {"workflow_runs": [{"id": 1, "event": "push", "head_sha": self.SHA}]}
        # the cut gate's rule: a docs-only release, the legs alone
        if path.startswith("/releases?"):
            return [{"tag_name": "v3.16.20.10", "draft": False, "published_at": "2026-11-12T04:29:30Z"}]
        if path.startswith("/compare/"):
            return {"files": [{"filename": "docs/infrastructure-documents/changelog.md"}]}
        if path.startswith("/actions/runs/1/jobs"):
            return {"jobs": [{"name": n, "status": "completed", "conclusion": "success",
                              "completed_at": "2026-11-12T06:2%d:51Z" % (i % 10)}
                             for i, n in enumerate(sorted(rt.gate_jobs()))]}
        if path.startswith("/actions/runs/2/jobs"):
            return {"jobs": [{"name": "release", "status": "in_progress", "conclusion": None,
                              "completed_at": None}]}
        if path.startswith("/actions/runs/7/jobs"):
            return {"jobs": [{"name": "cut", "steps": [{"name": "the build on this commit is green",
                                                        "conclusion": "failure"}]}]}
        if "/cut-release.yml/runs" in path:
            return {"workflow_runs": [
                {"id": 9, "created_at": "2026-11-12T09:00:00Z", "conclusion": "success"},   # a later cycle
                {"id": 7, "created_at": "2026-11-12T06:30:00Z", "conclusion": "failure"},
                {"id": 5, "created_at": "2026-11-12T05:00:00Z", "conclusion": "success"}]}  # the cycle before
        if path.startswith("/releases/tags/"):
            return {}
        raise AssertionError(path)

    def test_the_timeline_reads_the_record(self):
        with mock.patch.object(rt, "api", self._record):
            rows = rt.cycle_clock("3.16.21.1", since="2026-11-12T06:19:58Z")
        labels = [r[0] for r in rows]
        self.assertEqual(labels[0], "asked for")
        self.assertIn("release commit 8ef9627f", labels)
        self.assertIn("build 1 started", labels)
        self.assertIn("gate green (%d legs)" % len(rt.gate_jobs()), labels)
        self.assertIn("cut-release 7: failure at 'the build on this commit is green'", labels)
        self.assertFalse(any(l.startswith("cut-release 9") or l.startswith("cut-release 5") for l in labels))
        self.assertIn("tag v3.16.21.1", labels)
        self.assertIn("tag build 2 started", labels)
        self.assertIn("release: in_progress", labels)
        self.assertIn("pypi-publish: pending", labels)
        self.assertEqual(dict(rows)["release published (0 assets)"], None)
        text = rt.clock_report(rows)
        # chronological: the commit and its build came before the ask
        self.assertIn("asked for", text.splitlines()[2])
        self.assertRegex(text, r"release published \(0 assets\)\s+--$")
        # the last leg's completion is the gate's instant: the
        # scripted record completes a leg a minute, and with the
        # arm64 Mac leg parked the gate reads seven legs, so the
        # seventh leg's 06:26:51Z stands where the eighth's stood
        self.assertRegex(text, r"gate green \(\d+ legs\)\s+06:26:51Z\s+\+[\d.]+\s+9\.5 min")


class PromoteCheckTest(unittest.TestCase):
    """The tag build's reading of the gate build it promotes: a
    build.yml run on exactly the tag's commit, not cancelled, every
    gate job green. Anything less is named and refused, and a record
    that cannot be read refuses too."""
    SHA = "ea071cb16745efe6032ceefb9564c71b3681239f"

    def _run(self, **kw):
        run = {"id": 43179987340, "head_sha": self.SHA, "path": ".github/workflows/build.yml",
               "conclusion": "success", "event": "push", "head_branch": "main"}
        run.update(kw)
        return run

    def _jobs(self, **kw):
        jobs = {n: {"name": n, "status": "completed", "conclusion": "success"}
                for n in rt.gate_jobs()}
        for n, v in kw.items():
            jobs[n].update(v)
        return jobs

    def _artifacts(self, drop=None, expire=None):
        names = ["ci-test-log", "ci-test-log-macos", "homing-pigeon-python"] + [
            p + "3.16.21.4" for p in rt.PROMOTED_ARTIFACTS if p.endswith("-")]
        out = [{"name": n, "expired": n == expire} for n in names if n != drop]
        return out

    def _ok(self, **kw):
        args = dict(run=self._run(), jobs=self._jobs(), artifacts=self._artifacts())
        args.update(kw)
        return rt.promote_problem("43179987340", self.SHA, **args)

    def test_a_green_build_of_the_commit_passes(self):
        self.assertIsNone(self._ok())
        # the whole run may still be going (the advisory suites), or
        # have been cancelled after the legs completed: the legs are
        # the verdict
        self.assertIsNone(self._ok(run=self._run(conclusion=None, status="in_progress")))
        self.assertIsNone(self._ok(run=self._run(conclusion="cancelled")))
        self.assertIsNone(self._ok(run=self._run(event="workflow_dispatch")))

    def test_every_refusal_is_named(self):
        need = sorted(rt.gate_jobs())
        self.assertIn("not a run id", rt.promote_problem("latest", self.SHA))
        self.assertIn("not a run id", rt.promote_problem("\u0663", self.SHA))
        self.assertIn("cannot be read", rt.promote_problem("1", self.SHA, run={}, jobs={}))
        self.assertIn("is on ", self._ok(run=self._run(head_sha="f" * 40)))
        self.assertIn("not build.yml", self._ok(run=self._run(path=".github/workflows/docker.yml")))
        # a pull_request run's tree is the head merged into the base
        self.assertIn("pull_request run", self._ok(run=self._run(event="pull_request")))
        # a tag build on the same sha, or a branch build
        self.assertIn("build of v3.16.21.4, not of main", self._ok(run=self._run(head_branch="v3.16.21.4")))
        jobs = self._jobs(); del jobs[need[0]]
        self.assertIn("no job for: " + need[0], self._ok(jobs=jobs))
        self.assertIn("%s=completed/failure" % need[1],
                      self._ok(jobs=self._jobs(**{need[1]: {"conclusion": "failure"}})))
        self.assertIn("%s=in_progress/None" % need[2],
                      self._ok(jobs=self._jobs(**{need[2]: {"status": "in_progress", "conclusion": None}})))
        with mock.patch.object(rt, "api", lambda path, **kw: {}):
            self.assertIn("artifacts cannot be read", self._ok(artifacts=None))
        self.assertIn("no artifact for: homing-pigeon-python",
                      self._ok(artifacts=self._artifacts(drop="homing-pigeon-python")))
        self.assertIn("no artifact for: homing-pigeon-windows-x86_64-",
                      self._ok(artifacts=self._artifacts(expire="homing-pigeon-windows-x86_64-3.16.21.4")))

    def test_the_command_reads_the_record_and_exits_by_the_verdict(self):
        def fake_api(path, method="GET", body=None, raw=False):
            if path == "/actions/runs/43179987340":
                return self._run()
            if path.startswith("/actions/runs/43179987340/jobs"):
                return {"jobs": list(self._jobs().values())}
            if path.startswith("/actions/runs/43179987340/artifacts"):
                return {"artifacts": self._artifacts()}
            if path.startswith("/releases?"):
                return [{"tag_name": "v3.16.21.2", "draft": False, "published_at": "2026-11-12T07:21:18Z"}]
            if path.startswith("/compare/"):
                return {"files": [{"filename": "docs/steady/overview.md"}]}
            raise AssertionError(path)
        with mock.patch.object(rt, "api", fake_api), contextlib.redirect_stdout(io.StringIO()) as out:
            rc = rt.main(["promote-check", "--run", "43179987340", "--sha", self.SHA])
        self.assertEqual(rc, 0)
        self.assertIn("promoting its artifacts", out.getvalue())
        with mock.patch.object(rt, "api", fake_api), contextlib.redirect_stdout(io.StringIO()) as out:
            rc = rt.main(["promote-check", "--run", "43179987340", "--sha", "0" * 40])
        self.assertEqual(rc, 1)
        self.assertIn("::error title=promotion::run 43179987340 is on ea071cb16745, not 000000000000", out.getvalue())

    def test_waitable_names_only_unconcluded_jobs(self):
        # a refusal that names only jobs that have not concluded is
        # a matter of time; every other refusal is final at once
        self.assertFalse(rt.promote_problem_waitable(None))
        self.assertTrue(rt.promote_problem_waitable(
            "run 1 has no job for: test"))
        self.assertTrue(rt.promote_problem_waitable(
            "run 1: test=in_progress/None"))
        self.assertTrue(rt.promote_problem_waitable(
            "run 1: test=in_progress/None, test-macos=in_progress/None"))
        self.assertFalse(rt.promote_problem_waitable(
            "run 1: test=completed/failure"))
        self.assertFalse(rt.promote_problem_waitable(
            "run 1: test=completed/failure, test-macos=in_progress/None"))
        self.assertFalse(rt.promote_problem_waitable(
            "run 1 is on ea071cb16745, not 000000000000"))
        self.assertFalse(rt.promote_problem_waitable(
            "run 1 cannot be read"))
        self.assertFalse(rt.promote_problem_waitable(
            "run 1 has no artifact for: homing-pigeon-python"))
        self.assertFalse(rt.promote_problem_waitable(
            "promote_from 'latest' is not a run id"))

    def test_the_parked_leg_and_its_artifact_are_set_aside(self):
        # the v4.1.51.8 shape, as the gate build recorded it: the
        # arm64 Mac leg stands parked at the conductor's word, so it
        # concludes skipped in the run and its tarball is absent,
        # while every leg the workflow runs stands green with its
        # artifact on the shelf. The unamended gate read the skip
        # as a concluded failure, refused at once beside suites
        # still running, and would have refused again on the empty
        # shelf; the promotion passes now.
        jobs = self._jobs()
        jobs["build-macos"] = {"name": "build-macos", "status": "completed",
                               "conclusion": "skipped"}
        artifacts = [a for a in self._artifacts()
                     if not a["name"].startswith("homing-pigeon-macos-arm64-")]
        self.assertIsNone(self._ok(jobs=jobs, artifacts=artifacts))

    def test_a_running_leg_still_refuses_when_skipped_or_unshipped(self):
        # the setting-aside is the parked leg's alone: a leg the
        # workflow runs that concludes skipped is named a refusal,
        # and so is an active leg's missing artifact
        self.assertIn("build-linux=completed/skipped",
                      self._ok(jobs=self._jobs(**{"build-linux": {"conclusion": "skipped"}})))
        artifacts = [a for a in self._artifacts()
                     if not a["name"].startswith("homing-pigeon-linux-x86_64-")]
        self.assertIn("no artifact for: homing-pigeon-linux-x86_64-",
                      self._ok(artifacts=artifacts))

    def _fake_api(self, jobs_reads):
        """The hosted record, with the gate build's jobs read from
        `jobs_reads`: one job list per read of the jobs endpoint,
        the last one standing for every later read."""
        state = {"reads": 0}

        def fake_api(path, method="GET", body=None, raw=False):
            if path == "/actions/runs/43179987340":
                return self._run()
            if path.startswith("/actions/runs/43179987340/jobs"):
                jobs = jobs_reads[min(state["reads"], len(jobs_reads) - 1)]
                state["reads"] += 1
                return {"jobs": list(jobs.values())}
            if path.startswith("/actions/runs/43179987340/artifacts"):
                return {"artifacts": self._artifacts()}
            if path.startswith("/releases?"):
                return [{"tag_name": "v3.16.21.2", "draft": False, "published_at": "2026-11-12T07:21:18Z"}]
            if path.startswith("/compare/"):
                return {"files": [{"filename": "docs/steady/overview.md"}]}
            raise AssertionError(path)

        return fake_api, state

    def test_the_command_waits_for_a_gate_build_still_running(self):
        # the race of the first v4.1.44.0 placement: the tag landed
        # while the gate build was still running its suites, and the
        # check refused on the pending jobs. It waits now, and
        # promotes when the gate concludes green.
        need = sorted(rt.gate_jobs())
        running = self._jobs(**{need[0]: {"status": "in_progress", "conclusion": None}})
        fake_api, state = self._fake_api([running, self._jobs()])
        with mock.patch.object(rt, "api", fake_api), \
                mock.patch.object(rt, "PROMOTE_POLL_SECONDS", 0), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            rc = rt.main(["promote-check", "--run", "43179987340", "--sha", self.SHA])
        self.assertEqual(rc, 0)
        self.assertIn("waiting for the gate build", out.getvalue())
        self.assertIn("promoting its artifacts", out.getvalue())
        self.assertGreaterEqual(state["reads"], 2)

    def test_the_command_refuses_a_failed_gate_job_without_waiting(self):
        need = sorted(rt.gate_jobs())
        failed = self._jobs(**{need[0]: {"conclusion": "failure"}})
        fake_api, state = self._fake_api([failed])
        with mock.patch.object(rt, "api", fake_api), \
                mock.patch.object(rt, "PROMOTE_POLL_SECONDS", 0), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            rc = rt.main(["promote-check", "--run", "43179987340", "--sha", self.SHA])
        self.assertEqual(rc, 1)
        self.assertIn("=completed/failure", out.getvalue())
        self.assertEqual(state["reads"], 1)

    def test_the_command_gives_up_when_the_wait_runs_out(self):
        need = sorted(rt.gate_jobs())
        running = self._jobs(**{need[0]: {"status": "in_progress", "conclusion": None}})
        fake_api, state = self._fake_api([running])
        with mock.patch.object(rt, "api", fake_api), \
                mock.patch.object(rt, "PROMOTE_WAIT_MINUTES", 0), \
                mock.patch.object(rt, "PROMOTE_POLL_SECONDS", 0), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            rc = rt.main(["promote-check", "--run", "43179987340", "--sha", self.SHA])
        self.assertEqual(rc, 1)
        self.assertIn("=in_progress/None", out.getvalue())
        self.assertEqual(state["reads"], 1)


class ReleaseCheckTest(unittest.TestCase):
    """The release job's draft-first reading: a published release
    already standing on the tag is immutable, so the publish
    step's finalize over it is refused by GitHub forever and the
    tag stands burned -- v4.1.51.9, hand-published ahead of its
    pipeline on 2027-01-01. A draft on the tag is the pipeline's
    own shape (made first, the paper assets placed in it, the
    publish step finalizing it) and passes; no release at all
    passes; a record that cannot be read refuses."""
    TAG = "v4.1.51.9"

    def _api(self, direct=None, listing=None):
        def fake(path, method="GET", body=None, raw=False):
            if path.startswith("/releases/tags/"):
                return direct
            if path.startswith("/releases?"):
                return listing
            raise AssertionError(path)
        return fake

    def _published(self, **kw):
        rel = {"id": 507040167, "tag_name": self.TAG, "draft": False,
               "published_at": "2027-01-01T23:52:01Z"}
        rel.update(kw)
        return rel

    def test_a_published_release_on_the_tag_refuses_by_name(self):
        with mock.patch.object(rt, "api", self._api(direct=self._published())):
            problem = rt.published_release_problem(self.TAG)
        self.assertIn(self.TAG, problem)
        self.assertIn("immutable", problem)
        # the version without its v reads the same tag
        with mock.patch.object(rt, "api", self._api(direct=self._published())):
            self.assertIn(self.TAG, rt.published_release_problem("4.1.51.9"))

    def test_a_draft_on_the_tag_is_the_pipelines_own_shape(self):
        draft = self._published(draft=True, published_at=None)
        with mock.patch.object(rt, "api", self._api(direct=draft)):
            self.assertIsNone(rt.published_release_problem(self.TAG))

    def test_no_release_on_the_tag_passes(self):
        # a missing release reads two ways through the two
        # transports: a 404's message body through curl, a failed
        # call (None) through gh; the listing settles both
        listing = [{"tag_name": "v4.1.51.8", "draft": False,
                    "published_at": "2027-01-01T20:41:00Z"}]
        with mock.patch.object(rt, "api", self._api(direct={"message": "Not Found"},
                                                    listing=listing)):
            self.assertIsNone(rt.published_release_problem(self.TAG))
        with mock.patch.object(rt, "api", self._api(direct=None, listing=listing)):
            self.assertIsNone(rt.published_release_problem(self.TAG))

    def test_the_listing_finds_what_the_direct_read_missed(self):
        with mock.patch.object(rt, "api", self._api(direct=None,
                                                    listing=[self._published()])):
            problem = rt.published_release_problem(self.TAG)
        self.assertIn(self.TAG, problem)
        self.assertIn("immutable", problem)
        draft = self._published(draft=True, published_at=None)
        with mock.patch.object(rt, "api", self._api(direct=None, listing=[draft])):
            self.assertIsNone(rt.published_release_problem(self.TAG))

    def test_an_unreadable_record_refuses(self):
        with mock.patch.object(rt, "api", self._api(direct=None, listing=None)):
            self.assertIn("cannot be read", rt.published_release_problem(self.TAG))
        with mock.patch.object(rt, "api", self._api(direct={"message": "Server Error"},
                                                    listing={})):
            self.assertIn("cannot be read", rt.published_release_problem(self.TAG))

    def test_the_command_exits_by_the_verdict(self):
        with mock.patch.object(rt, "api", self._api(direct=self._published())), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            rc = rt.main(["release-check", "--tag", self.TAG])
        self.assertEqual(rc, 1)
        self.assertIn("::error title=release::", out.getvalue())
        self.assertIn(self.TAG, out.getvalue())
        draft = self._published(draft=True, published_at=None)
        with mock.patch.object(rt, "api", self._api(direct=draft)), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            rc = rt.main(["release-check", "--tag", self.TAG])
        self.assertEqual(rc, 0)
        self.assertIn("no published release stands on " + self.TAG, out.getvalue())


class WatchTest(unittest.TestCase):
    def test_the_publish_jobs_are_the_verdict_while_an_advisory_suite_still_runs(self):
        jobs = [{"name": n, "id": i, "status": "completed", "conclusion": "success"}
                for i, n in enumerate(("release", "pypi-publish", "pypi-publish-executa", "sourceforge", "gitlab"))]
        jobs.append({"name": "test-macos", "id": 9, "status": "in_progress", "conclusion": None})

        def fake_api(path, method="GET", body=None, raw=False):
            if "/build.yml/runs?branch=" in path:
                return {"workflow_runs": [{"id": 5, "status": "in_progress", "conclusion": None}]}
            if "/runs/5/jobs" in path:
                return {"jobs": jobs}
            if "/logs" in path:
                return b""
            if path.startswith("/releases/tags/"):
                return {"assets": [{"name": "homing-pigeon-windows-x86_64-3.16.21.2.zip"}]}
            if "/docker.yml/runs" in path:
                return {"workflow_runs": []}
            raise AssertionError(path)
        out = io.StringIO()
        with mock.patch.object(rt, "api", fake_api), mock.patch.object(rt.time, "sleep"), \
                contextlib.redirect_stdout(out):
            rc = rt.watch_tag_build("3.16.21.2", 1)
        self.assertEqual(rc, 0)
        self.assertIn("tag build 5: in_progress (publish jobs done)", out.getvalue())
        self.assertIn("release: 1 assets", out.getvalue())
        jobs[1]["conclusion"] = "failure"
        with mock.patch.object(rt, "api", fake_api), mock.patch.object(rt.time, "sleep"), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(rt.watch_tag_build("3.16.21.2", 1), 1)


class SecondCutRunTest(unittest.TestCase):
    """A second cut-release run on the same commit is refused the
    tag the first has placed (3.16.25.5, 2026-11-13: two runs 32
    seconds apart). The train reads every run of the cycle: one
    success is the cut, and a refusal beside it is not a failure."""

    VERSION = "3.16.25.5"
    SHA = "e0c08446" + "0" * 32

    def _cut(self, cut_runs, tag_on=None, steps=None, tag_before=None):
        """cmd_cut over stubbed seams. `cut_runs` is the cut-release
        runs the record lists after the dispatch, newest first;
        `tag_on` the commit the tag stands on once asked a second
        time (the first asking, before the dispatch, finds none
        unless `tag_before` names the commit a tag already stands
        on then -- '' for a tag whose commit cannot be read).
        What the cut went on to do is left on the test: `asked`
        (the dispatch among it) and `watched` (each tag build it
        turned to)."""
        asked = self.asked = {"tag": 0, "dispatched": False}
        watched = self.watched = []

        def fake_api(path, method="GET", body=None, raw=False):
            if path.startswith("/git/ref/tags/"):
                asked["tag"] += 1
                if not asked["dispatched"]:
                    return None if tag_before is None else {"object": {"type": "tag", "sha": "b" * 40}}
                if tag_on is None:
                    return None
                return {"object": {"type": "tag", "sha": "a" * 40}}
            if path.startswith("/git/tags/"):
                commit = tag_on if asked["dispatched"] else tag_before
                return {"object": {"type": "commit", "sha": commit}} if commit else None
            if "cut-release.yml/dispatches" in path:
                asked["dispatched"] = True
                return {}
            if "cut-release.yml/runs" in path:
                return {"workflow_runs": list(cut_runs) if asked["dispatched"] else []}
            if path.startswith("/actions/runs/") and "/jobs" in path:
                return {"jobs": [{"name": "cut", "steps": [{"name": (steps or {}).get(int(path.split("/")[3]), "tag"),
                                                            "conclusion": "failure"}]}]}
            if path == "/commits/main":
                return {"sha": self.SHA}
            raise AssertionError(path)

        args = mock.Mock(watch=False, sha=self.SHA, version=None, limit=5)
        out = io.StringIO()
        with mock.patch.object(rt, "latent_warning", lambda *a, **k: ""), \
                mock.patch.object(rt, "red_main_warning", lambda *a, **k: ""), \
                mock.patch.object(rt, "carriers", lambda root=None: {"pyproject.toml": self.VERSION}), \
                mock.patch.object(rt, "_git", lambda *a, **k: self.SHA), \
                mock.patch.object(rt, "api", fake_api), \
                mock.patch.object(rt, "watch_tag_build", lambda version, limit: watched.append((version, limit)) or 0), \
                mock.patch.object(rt, "gate_verdict", lambda sha, version=None: ("green", "run 1: green")), \
                mock.patch.object(rt.cut_gate, "need", lambda sha, version, api=None: (set(), "the legs")), \
                mock.patch.object(rt, "_wait", self._one_asking), \
                contextlib.redirect_stdout(out):
            rc = rt.cmd_cut(args)
        return rc, out.getvalue()

    class StillWaiting(Exception):
        """The probe had no verdict; the real wait would ask again."""

    @classmethod
    def _one_asking(cls, label, probe, interval, limit):
        out = probe()
        if out is None:
            raise cls.StillWaiting(label)
        return out

    def _run(self, rid, conclusion, status="completed"):
        return {"id": rid, "status": status, "conclusion": conclusion,
                "html_url": "https://example.invalid/cut/%d" % rid}

    def test_a_refused_second_run_beside_a_success_is_the_cut_made(self):
        rc, out = self._cut([self._run(43387602684, "failure"), self._run(43387542058, "success")])
        self.assertEqual(rc, 0)
        self.assertIn("tagged v3.16.25.5", out)
        # and while the second run is still going, the first's success is already the cut
        rc, out = self._cut([self._run(43387602684, None, "in_progress"), self._run(43387542058, "success")])
        self.assertEqual(rc, 0)

    def test_a_refusal_alone_is_the_cut_made_when_the_tag_stands_on_the_commit(self):
        # a run started outside this train placed the tag first
        rc, out = self._cut([self._run(8, "failure")], tag_on=self.SHA,
                            steps={8: "the tag does not exist yet"})
        self.assertEqual(rc, 0)
        self.assertIn("cut-release 8 was refused a second tag; v3.16.25.5 already stands on e0c08446", out)

    def test_a_failure_with_no_tag_on_the_commit_is_still_a_failure(self):
        with self.assertRaises(RuntimeError) as cm:
            self._cut([self._run(8, "failure")], steps={8: "the build on this commit is green"})
        self.assertIn("cut-release 8 concluded failure at step 'the build on this commit is green'", str(cm.exception))
        # a tag of that name on another commit is no cut of this one
        with self.assertRaises(RuntimeError):
            self._cut([self._run(8, "failure")], tag_on="f" * 40, steps={8: "the tag does not exist yet"})
        # every run of the cycle failed: the newest is named
        with self.assertRaises(RuntimeError) as cm:
            self._cut([self._run(9, "failure"), self._run(8, "failure")])
        self.assertIn("cut-release 9 concluded failure", str(cm.exception))

    def test_the_cut_waits_while_a_run_of_the_cycle_is_still_going(self):
        # nothing has succeeded and one run has not finished: no
        # verdict yet, whatever the finished one concluded
        with self.assertRaises(self.StillWaiting) as cm:
            self._cut([self._run(9, None, "in_progress"), self._run(8, "failure")])
        self.assertEqual(str(cm.exception), "the cut")
        with self.assertRaises(self.StillWaiting):
            self._cut([])

    def test_a_tag_already_on_the_commit_is_the_cut_made_and_nothing_is_dispatched(self):
        # 3.16.26.3, 2026-11-14: a cut this train did not start
        # placed the tag while the train waited on the build, 23
        # seconds after the suites read green. The release was
        # going out; the train turns to its tag build.
        rc, out = self._cut([], tag_before=self.SHA)
        self.assertEqual(rc, 0)
        self.assertIn("v3.16.25.5 already stands on e0c08446: a cut this train did not start placed it; "
                      "watching its tag build", out)
        self.assertFalse(self.asked["dispatched"])
        self.assertEqual(self.watched, [(self.VERSION, 5)])
        self.assertNotIn("cut-release dispatched", out)
        self.assertNotIn("tagged v", out)

    def test_a_tag_of_that_name_on_another_commit_still_asks_for_a_new_version(self):
        with self.assertRaises(RuntimeError) as cm:
            self._cut([], tag_before="f" * 40)
        self.assertEqual(str(cm.exception), "tag v3.16.25.5 already exists on ffffffff; prepare a new version")
        self.assertFalse(self.asked["dispatched"])
        self.assertEqual(self.watched, [])
        # a tag whose commit cannot be read is no cut of this commit either
        with self.assertRaises(RuntimeError) as cm:
            self._cut([], tag_before="")
        self.assertEqual(str(cm.exception), "tag v3.16.25.5 already exists; prepare a new version")
        self.assertFalse(self.asked["dispatched"])
        self.assertEqual(self.watched, [])

    def test_the_cut_that_places_its_own_tag_reads_the_tag_once_before_the_dispatch(self):
        # the ordinary cut is as it was: no tag before, one dispatch, one watch
        rc, out = self._cut([self._run(8, "success")])
        self.assertEqual(rc, 0)
        self.assertTrue(self.asked["dispatched"])
        self.assertEqual(self.asked["tag"], 1)
        self.assertEqual(self.watched, [(self.VERSION, 5)])
        self.assertIn("cut-release dispatched on e0c08446", out)
        self.assertIn("tagged v3.16.25.5", out)

    def test_the_tag_is_read_through_to_its_commit(self):
        def api(path, *a, **k):
            if path == "/git/ref/tags/v1.2.3.4":
                return {"object": {"type": "tag", "sha": "a" * 40}}
            if path == "/git/tags/" + "a" * 40:
                return {"object": {"type": "commit", "sha": "c" * 40}}
            if path == "/git/ref/tags/v1.2.3.5":
                return {"object": {"type": "commit", "sha": "d" * 40}}
            return None
        with mock.patch.object(rt, "api", api):
            self.assertEqual(rt.tag_commit("1.2.3.4"), "c" * 40)
            self.assertEqual(rt.tag_commit("1.2.3.5"), "d" * 40)
            self.assertIsNone(rt.tag_commit("9.9.9.9"))


class RedMainWarningTest(unittest.TestCase):
    """A release of tests, tools or docs does not wait for the
    suites, so it can be prepared on a main whose suite is red; the
    train names that red where the seat preparing reads it, and
    never refuses on it."""

    def _api(self, runs, jobs):
        def api(path, *a, **k):
            if path.startswith("/actions/workflows/build.yml/runs?branch=main"):
                return {"workflow_runs": runs}
            for rid, js in jobs.items():
                if path.startswith("/actions/runs/%s/jobs" % rid):
                    return {"jobs": js}
            raise AssertionError(path)
        return api

    def _job(self, name, conclusion, status="completed"):
        return {"name": name, "status": status, "conclusion": conclusion}

    def test_the_newest_suite_verdict_is_named_when_red(self):
        # The record of 13 Nov 2026, in small: the head's suite is
        # still running, a docs landing skipped the suite, a
        # superseded head was cancelled before its suite finished,
        # and the newest verdict stands on a run a later head
        # cancelled after its Linux suite and one Windows part had
        # already failed.
        runs = [
            {"id": 6, "event": "push", "conclusion": None, "head_sha": "f" * 40},
            {"id": 5, "event": "push", "conclusion": "success", "head_sha": "e" * 40},
            {"id": 4, "event": "push", "conclusion": "cancelled", "head_sha": "d" * 40},
            {"id": 3, "event": "pull_request", "conclusion": "failure", "head_sha": "c" * 40},
            {"id": 2, "event": "push", "conclusion": "cancelled", "head_sha": "b" * 40},
            {"id": 1, "event": "push", "conclusion": "success", "head_sha": "a" * 40},
        ]
        jobs = {
            6: [self._job("test", None, "in_progress"), self._job("test-windows (1)", None, "in_progress")],
            5: [self._job("docs", "success"), self._job("test", "skipped")],
            4: [self._job("test", "cancelled"), self._job("test-windows", "cancelled")],
            2: [self._job("test", "failure"), self._job("test-windows (1)", "failure"),
                self._job("test-windows (2)", "success"), self._job("test-macos", "cancelled")],
            1: [self._job("test", "success")],
        }
        with mock.patch.object(rt, "api", self._api(runs, jobs)):
            text = rt.red_main_warning()
        self.assertIn("main's suite is red: test, test-windows (1) failed on bbbbbbbb (build run 2, the newest "
                      "build of main with a suite verdict; 3 newer builds of main carry none)", text)
        self.assertIn("a release cut over it waits at the gate for the suites on its own commit", text)
        # the red on the newest build of all is named without the count
        with mock.patch.object(rt, "api", self._api(runs[4:], jobs)):
            self.assertIn("(build run 2, the newest build of main with a suite verdict).", rt.red_main_warning())
        # a pull request's build is another tree's: read past, uncounted
        with mock.patch.object(rt, "api", self._api(runs[3:], jobs)):
            self.assertIn("(build run 2, the newest build of main with a suite verdict).", rt.red_main_warning())
        with mock.patch.object(rt, "api", self._api(runs[2:], jobs)):
            self.assertIn("; 1 newer build of main carries none)", rt.red_main_warning())

    def test_a_part_that_failed_is_red_while_the_linux_suite_still_runs(self):
        # 13 Nov 2026, the build of 1ff0cd49: the shape check read
        # red at 05:24:10Z, 36 seconds after the push, Windows part
        # 2 at 05:31 and the Linux suite at 05:37. A reading that
        # waits for the Linux suite finds the last green build for
        # those thirteen minutes.
        runs = [{"id": 9, "event": "push", "conclusion": None, "head_sha": "9" * 40},
                {"id": 8, "event": "push", "conclusion": "cancelled", "head_sha": "8" * 40}]
        jobs = {9: [self._job("shape", "failure"), self._job("test", None, "in_progress"),
                    self._job("test-windows (1)", None, "in_progress"), self._job("test-windows (2)", None, "in_progress")],
                8: [self._job("shape", "success"), self._job("test", "success")]}
        with mock.patch.object(rt, "api", self._api(runs, jobs)):
            text = rt.red_main_warning()
        self.assertIn("main's suite is red: shape failed on 99999999 (build run 9, the newest "
                      "build of main with a suite verdict).", text)
        jobs[9] = [self._job("shape", "success"), self._job("test", None, "in_progress"),
                   self._job("test-windows (1)", None, "in_progress"), self._job("test-windows (2)", "failure")]
        with mock.patch.object(rt, "api", self._api(runs, jobs)):
            self.assertIn("main's suite is red: test-windows (2) failed on 99999999 (build run 9,", rt.red_main_warning())
        # a green shape check alone is no verdict: the build before it is read
        jobs[9] = [self._job("shape", "success"), self._job("test", None, "in_progress")]
        jobs[8] = [self._job("shape", "success"), self._job("test", "failure")]
        with mock.patch.object(rt, "api", self._api(runs, jobs)):
            self.assertIn("main's suite is red: test failed on 88888888 (build run 8, the newest "
                          "build of main with a suite verdict; 1 newer build of main carries none)", rt.red_main_warning())
        jobs[8] = [self._job("shape", "success"), self._job("test", "success")]
        # a part still running beside a green Linux suite is green so far
        jobs[9] = [self._job("test", "success"), self._job("test-windows (1)", None, "in_progress")]
        with mock.patch.object(rt, "api", self._api(runs, jobs)):
            self.assertEqual(rt.red_main_warning(), "")

    def test_a_green_newest_verdict_says_nothing_whatever_came_before(self):
        runs = [{"id": 2, "event": "push", "conclusion": None, "head_sha": "b" * 40},
                {"id": 1, "event": "push", "conclusion": "failure", "head_sha": "a" * 40}]
        jobs = {2: [self._job("test", "success"), self._job("test-windows (1)", None, "in_progress")],
                1: [self._job("test", "failure")]}
        with mock.patch.object(rt, "api", self._api(runs, jobs)):
            self.assertEqual(rt.red_main_warning(), "")
        with mock.patch.object(rt, "api", self._api([], {})):
            self.assertEqual(rt.red_main_warning(), "")

    def test_a_record_it_cannot_read_says_nothing(self):
        def down(path, *a, **k):
            raise RuntimeError("no GH_TOKEN/GITHUB_TOKEN and no gh on PATH")
        with mock.patch.object(rt, "api", down):
            self.assertEqual(rt.red_main_warning(), "")
        with mock.patch.object(rt, "api", lambda path, *a, **k: None):
            self.assertEqual(rt.red_main_warning(), "")

    def test_prepare_cut_and_status_carry_it(self):
        import inspect
        for fn in (rt.cmd_prepare, rt.cmd_cut, rt.cmd_status):
            self.assertIn("red_main_warning()", inspect.getsource(fn), fn.__name__)
        # and the release commit's message carries it beside the
        # latent-code warning
        self.assertIn('message += "\\n" + red + "\\n"', inspect.getsource(rt.cmd_prepare))


class ReleaseDayTest(unittest.TestCase):
    """A release is dated by the UTC day, whichever machine cuts:
    the changelog's dates ran 12, 13, 12 down one evening while two
    seats dated their cuts by two local clocks."""

    def test_the_day_is_the_utc_day_whatever_the_local_clock(self):
        import datetime
        west = datetime.timezone(datetime.timedelta(hours=-8))
        east = datetime.timezone(datetime.timedelta(hours=14))
        # 12 Nov, 8:57 in the evening eight hours behind UTC: the 13th
        self.assertEqual(rt.release_day(datetime.datetime(2026, 11, 12, 20, 57, tzinfo=west)), "2026-11-13")
        # 14 Nov, early morning fourteen hours ahead of UTC: still the 13th
        self.assertEqual(rt.release_day(datetime.datetime(2026, 11, 14, 5, 0, tzinfo=east)), "2026-11-13")
        self.assertEqual(rt.release_day(),
                         datetime.datetime.now(datetime.timezone.utc).date().isoformat())

    def test_no_tool_that_dates_a_release_reads_the_local_day(self):
        for rel in ("runner/tools/release_train.py", "runner/tools/refresh_figures.py"):
            with open(os.path.join(REPO, rel), encoding="utf-8") as fh:
                self.assertNotIn("date.today()", fh.read(), rel)


class HeadBuildLineTest(unittest.TestCase):
    """The loop's first step reads `status`; a head of docs alone
    built no legs, and the line must not call that a red build."""

    def test_skipped_legs_are_not_a_red_build(self):
        line = rt.head_build_line("46d03b067c1c", "red",
                                  "run 43369036184: build-linux=completed/skipped, build-macos=completed/skipped")
        self.assertEqual(line, "build on HEAD 46d03b06: no legs on this head (run 43369036184 skipped them: "
                               "a push of docs alone; a release commit builds its own)")
        self.assertNotIn("red", line)

    def test_a_leg_that_failed_is_red_and_the_rest_read_as_before(self):
        self.assertEqual(
            rt.head_build_line("0123456789", "red", "run 7: build-linux=completed/failure, build-macos=completed/skipped"),
            "build on HEAD 01234567: red (run 7: build-linux=completed/failure, build-macos=completed/skipped)")
        self.assertEqual(rt.head_build_line("0123456789", "green", "run 7: 8 gate jobs green"),
                         "build on HEAD 01234567: green (run 7: 8 gate jobs green)")
        self.assertEqual(rt.head_build_line("0123456789", "none", "no build run on this commit (cancelled runs are not verdicts)"),
                         "build on HEAD 01234567: none (no build run on this commit (cancelled runs are not verdicts))")


class ReferenceDeflateTest(unittest.TestCase):
    """The as-assembled zip figure is re-recorded only under the
    reference zlib: zlib-ng packs the same tree to another size
    (856,590 where the reference gives 855,207), and releases cut
    from a machine linking it carried that machine's figure."""

    def test_the_reference_names_itself_by_digits_alone(self):
        self.assertTrue(rt.reference_deflate("1.3.1"))
        self.assertTrue(rt.reference_deflate("1.2.13"))
        self.assertFalse(rt.reference_deflate("1.3.1.zlib-ng"))
        self.assertFalse(rt.reference_deflate("1.2.11.1-motley"))
        self.assertFalse(rt.reference_deflate("unknown"))
        self.assertFalse(rt.reference_deflate(""))

    def test_another_deflate_leaves_the_zip_figure_standing(self):
        import inspect
        src = inspect.getsource(rt.record_core_measure)
        self.assertIn("if reference_deflate():", src)
        self.assertIn("zip_bytes = core.AS_ASSEMBLED_ZIP_BYTES", src)
        self.assertIn("left at", src)


class DropBytecodeTest(unittest.TestCase):
    """A re-record that keeps a source file's size, inside the
    second the file was last written, leaves its cached bytecode
    looking current; the guards the train runs next would read
    the constants from before."""

    def test_the_cached_file_goes_and_the_source_is_read_again(self):
        import importlib.util
        import py_compile
        with tempfile.TemporaryDirectory() as tmp:
            src = os.path.join(tmp, "consts.py")
            with open(src, "w", encoding="utf-8") as fh:
                fh.write("VALUE = 66898\n")
            cached = importlib.util.cache_from_source(src)
            py_compile.compile(src, cfile=cached, doraise=True)
            self.assertTrue(os.path.exists(cached))
            rt.drop_bytecode(src)
            self.assertFalse(os.path.exists(cached))
            # Nothing cached is not an error.
            rt.drop_bytecode(src)
            rt.drop_bytecode(os.path.join(tmp, "absent.py"))

    def test_the_re_record_drops_it_for_every_python_file_it_writes(self):
        import inspect
        src = inspect.getsource(rt.record_core_measure)
        self.assertIn('if rel.endswith(".py"):', src)
        self.assertIn("drop_bytecode(path)", src)
        self.assertLess(src.index("fh.write(text)"),
                        src.index("drop_bytecode(path)"))


class MeasureTest(unittest.TestCase):
    def test_measure_re_records_and_reads_the_guards(self):
        calls = []
        with mock.patch.object(rt, "record_core_measure", lambda *a, **k: calls.append("measure") or {"runner/ops": 22585, "runner/runner.py": 7153}), \
                mock.patch.object(rt.subprocess, "run", lambda *a, **k: calls.append("figures") or mock.Mock(returncode=0, stdout="", stderr="")), \
                mock.patch.object(rt, "local_guards", lambda *a, **k: calls.append("guards") or ""), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            rc = rt.main(["measure"])
        self.assertEqual(rc, 0)
        self.assertEqual(calls, ["measure", "figures", "guards"])
        self.assertIn("runner/ops 22585", out.getvalue())
        self.assertIn("commit them with the landing", out.getvalue())

    def test_red_guards_name_themselves(self):
        with mock.patch.object(rt, "record_core_measure", lambda *a, **k: {}), \
                mock.patch.object(rt.subprocess, "run", lambda *a, **k: mock.Mock(returncode=0, stdout="", stderr="")), \
                mock.patch.object(rt, "local_guards", lambda *a, **k: "FAIL: test_x (runner.tests.test_core.CorePartsTest)"), \
                contextlib.redirect_stdout(io.StringIO()), contextlib.redirect_stderr(io.StringIO()) as err:
            rc = rt.main(["measure"])
        self.assertEqual(rc, 1)
        self.assertIn("the local guards are red over the re-measure", err.getvalue())
        self.assertIn("test_core.CorePartsTest", err.getvalue())


class CoreDriftTest(unittest.TestCase):
    """`measure --check`: the record read against the tree, with
    nothing written. A landing that grows a core file and leaves
    the recorded figures standing is red on every leg at
    test_core's pins; this is the same reading before the push.
    The tree here is a scratch one with its own small list and
    its own record, so these hold whatever the real record says."""

    FILES = {
        "runner/runner.py": "one\n\ntwo\n",
        "runner/ops/b.py": "a\nb\n\nc\n",
        "runner/ops/c.py": "x\n",
    }
    RUNNER_TEXT = "# a suite runner\npass\n"

    def setUp(self):
        self.tmp = tempfile.mkdtemp(prefix="hp-core-drift-")
        self.addCleanup(shutil.rmtree, self.tmp, True)
        for name, text in self.FILES.items():
            self._write(name, text)
        for name in rt.SUITE_RUNNERS:
            self._write(name, self.RUNNER_TEXT)
        self.record = {
            "files": 6, "lines": 14, "nonblank": 12,
            "parts": {"runner/runner.py": 3, "runner/ops": 5, "runner/tools": 6},
        }
        self._write_record(zip_bytes=self._live_zip())

    def _write(self, name, text):
        path = os.path.join(self.tmp, name)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8", newline="") as fh:
            fh.write(text)

    def _assembled(self):
        return tuple(sorted(set(self.FILES) | set(rt.SUITE_RUNNERS)))

    def _live_zip(self):
        return len(rt.core_at(REPO).core_zip_bytes(self.tmp, files=self._assembled()))

    def _write_record(self, zip_bytes, core_files=None, **over):
        record = dict(self.record, **over)
        listed = sorted(self.FILES) if core_files is None else core_files
        self._write("runner/ops/core.py", (
            "from runner.ops.core import core_zip_bytes  # the builder under test is the tree's own\n"
            "CORE_FILES = %r\n"
            "AS_ASSEMBLED_FILES = %d\n"
            "AS_ASSEMBLED_ZIP_BYTES = %d\n"
            "AS_ASSEMBLED_LINES = %d\n"
            "AS_ASSEMBLED_NONBLANK_LINES = %d\n"
            "AS_ASSEMBLED_PART_LINES = %r\n"
        ) % (tuple(listed), record["files"], zip_bytes, record["lines"],
             record["nonblank"], record["parts"]))

    def test_a_current_record_is_not_behind(self):
        self.assertEqual(rt.core_drift(self.tmp), [])

    def test_a_grown_core_file_is_named_figure_by_figure(self):
        with open(os.path.join(self.tmp, "runner/ops/b.py"), "a", encoding="utf-8") as fh:
            fh.write("grown\n\nagain\n")
        with mock.patch.object(rt, "reference_deflate", lambda name=None: False):
            behind = rt.core_drift(self.tmp)
        self.assertEqual(behind, [
            "lines: 14 recorded, 17 in the tree (+3)",
            "non-blank lines: 12 recorded, 14 in the tree (+2)",
            "lines in runner/ops: 5 recorded, 8 in the tree (+3)",
        ])

    def test_a_shrunk_core_file_reads_with_its_sign(self):
        self._write("runner/runner.py", "one\n")
        with mock.patch.object(rt, "reference_deflate", lambda name=None: False):
            behind = rt.core_drift(self.tmp)
        self.assertIn("lines: 14 recorded, 12 in the tree (-2)", behind)
        self.assertIn("lines in runner/runner.py: 3 recorded, 1 in the tree (-2)", behind)

    def test_the_zip_figure_is_read_under_the_reference_deflate_alone(self):
        live = self._live_zip()
        self._write_record(zip_bytes=live + 7)
        with mock.patch.object(rt, "reference_deflate", lambda name=None: True):
            self.assertEqual(rt.core_drift(self.tmp),
                             ["zip bytes: %s recorded, %s in the tree (-7)"
                              % (format(live + 7, ","), format(live, ","))])
        # Another deflate packs the same tree to another size, so
        # there the figure is left for a machine that can read it:
        # the re-record leaves it standing there too.
        with mock.patch.object(rt, "reference_deflate", lambda name=None: False):
            self.assertEqual(rt.core_drift(self.tmp), [])

    def test_a_file_added_to_the_list_names_the_count_set_by_hand(self):
        self._write("runner/ops/d.py", "new\n")
        self._write_record(zip_bytes=self._live_zip(),
                           core_files=sorted(list(self.FILES) + ["runner/ops/d.py"]))
        with mock.patch.object(rt, "reference_deflate", lambda name=None: False):
            behind = rt.core_drift(self.tmp)
        self.assertEqual(behind[0], "files: 6 recorded, 7 in the tree (+1); "
                                    "AS_ASSEMBLED_FILES is set by hand, beside the list")
        self.assertIn("lines in runner/ops: 5 recorded, 6 in the tree (+1)", behind)

    def test_a_part_the_record_never_named_is_read_from_nothing(self):
        self._write("runner/wire/e.py", "w\n")
        self._write_record(zip_bytes=self._live_zip(), files=7,
                           core_files=sorted(list(self.FILES) + ["runner/wire/e.py"]))
        with mock.patch.object(rt, "reference_deflate", lambda name=None: False):
            behind = rt.core_drift(self.tmp)
        self.assertIn("lines in runner/wire: 0 recorded, 1 in the tree (+1)", behind)

    def test_the_check_writes_nothing(self):
        with open(os.path.join(self.tmp, "runner/ops/b.py"), "a", encoding="utf-8") as fh:
            fh.write("grown\n")

        def snapshot():
            seen = {}
            for folder, _dirs, names in os.walk(self.tmp):
                for name in names:
                    if name.endswith(".pyc"):
                        continue
                    path = os.path.join(folder, name)
                    with open(path, "rb") as fh:
                        seen[os.path.relpath(path, self.tmp)] = fh.read()
            return seen
        before = snapshot()
        self.assertTrue(rt.core_drift(self.tmp))
        self.assertEqual(snapshot(), before)

    def test_the_record_is_read_from_the_tree_s_own_file_each_time(self):
        # The same size, inside the second the file was last
        # written: the shape a cached bytecode file reads as
        # current (see drop_bytecode). The check compiles the
        # source on every read, and leaves no cache behind it.
        path_before = list(sys.path)
        with mock.patch.object(rt, "reference_deflate", lambda name=None: False):
            self.assertEqual(rt.core_drift(self.tmp), [])
            self._write_record(zip_bytes=self._live_zip(), lines=15)
            self.assertEqual(rt.core_drift(self.tmp),
                             ["lines: 15 recorded, 14 in the tree (-1)"])
            self._write_record(zip_bytes=self._live_zip(), lines=14)
            self.assertEqual(rt.core_drift(self.tmp), [])
        self.assertEqual(rt.core_at(self.tmp).AS_ASSEMBLED_LINES, 14)
        self.assertEqual(rt.core_at(self.tmp).CORE_FILES, tuple(sorted(self.FILES)))
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "runner", "ops", "__pycache__")))
        # The tree stands on the import path only while it is read.
        self.assertEqual(sys.path, path_before)

    def test_the_re_record_and_the_check_count_with_one_routine(self):
        import inspect
        for fn in (rt.record_core_measure, rt.core_drift):
            self.assertIn("total, nonblank, parts = assembled_lines(root, files)",
                          inspect.getsource(fn), fn.__name__)
        self.assertEqual(rt.assembled_lines(self.tmp, self._assembled()),
                         (14, 12, {"runner/runner.py": 3, "runner/ops": 5, "runner/tools": 6}))

    def test_check_on_a_current_record_exits_0_and_re_records_nothing(self):
        def never(*a, **k):
            raise AssertionError("--check must not re-record")
        with mock.patch.object(rt, "core_drift", lambda *a, **k: []), \
                mock.patch.object(rt, "reference_deflate", lambda name=None: True), \
                mock.patch.object(rt, "record_core_measure", never), \
                mock.patch.object(rt, "local_guards", never), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            rc = rt.main(["measure", "--check"])
        self.assertEqual(rc, 0)
        self.assertEqual(out.getvalue(), "the core's recorded figures stand with the tree\n")

    def test_check_on_a_record_behind_exits_1_and_names_the_re_record(self):
        def never(*a, **k):
            raise AssertionError("--check must not re-record")
        behind = ["lines: 69,585 recorded, 69,614 in the tree (+29)",
                  "lines in runner/tools: 10,063 recorded, 10,092 in the tree (+29)"]
        with mock.patch.object(rt, "core_drift", lambda *a, **k: behind), \
                mock.patch.object(rt, "reference_deflate", lambda name=None: True), \
                mock.patch.object(rt, "record_core_measure", never), \
                mock.patch.object(rt, "local_guards", never), \
                contextlib.redirect_stdout(io.StringIO()) as out, \
                contextlib.redirect_stderr(io.StringIO()) as err:
            rc = rt.main(["measure", "--check"])
        self.assertEqual(rc, 1)
        self.assertEqual(out.getvalue().splitlines(), ["behind the tree: " + line for line in behind])
        self.assertIn("the core's recorded figures are behind the tree", err.getvalue())
        self.assertIn("`python3 runner/tools/release_train.py measure` re-records them", err.getvalue())

    def test_check_says_when_the_zip_figure_is_not_read(self):
        with mock.patch.object(rt, "core_drift", lambda *a, **k: []), \
                mock.patch.object(rt, "reference_deflate", lambda name=None: False), \
                mock.patch.object(rt, "deflate_name", lambda: "1.3.1.zlib-ng"), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            rc = rt.main(["measure", "--check"])
        self.assertEqual(rc, 0)
        self.assertEqual(out.getvalue().splitlines(), [
            "the as-assembled zip figure is not read here: this machine's deflate is "
            "1.3.1.zlib-ng, not the reference zlib",
            "the core's recorded figures stand with the tree"])

    def test_plain_measure_still_re_records(self):
        calls = []
        with mock.patch.object(rt, "core_drift", lambda *a, **k: calls.append("check") or []), \
                mock.patch.object(rt, "record_core_measure", lambda *a, **k: calls.append("measure") or {}), \
                mock.patch.object(rt.subprocess, "run", lambda *a, **k: mock.Mock(returncode=0, stdout="", stderr="")), \
                mock.patch.object(rt, "local_guards", lambda *a, **k: ""), \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(rt.main(["measure"]), 0)
        self.assertEqual(calls, ["measure"])


class PreparePushRetryTest(unittest.TestCase):
    def test_a_rejected_push_rebases_and_pushes_again(self):
        calls = []
        pushes = iter([RuntimeError("git push origin HEAD:main: ! [rejected] HEAD -> main (fetch first)"), None])

        def fake_git(*args, check=True):
            calls.append(args)
            if args[:2] == ("push", "origin"):
                exc = next(pushes)
                if exc:
                    raise exc
                return ""
            if args[0] == "rev-parse":
                return "abc123def456"
            return ""
        args = mock.Mock(note=["x"], subject=None, trailer=[])
        with mock.patch.object(rt, "_git", fake_git), \
                mock.patch.object(rt, "carriers", lambda root=None: {"pyproject.toml": "3.16.24.5", "runner/_version.py": "3.16.24.5", "runner/ops/install.py": "3.16.24.5"}), \
                mock.patch.object(rt, "next_version", lambda v, root=None: "3.16.24.6"), \
                mock.patch.object(rt, "api", lambda path, **kw: {}), \
                mock.patch.object(rt, "write_carriers", lambda *a, **k: None), \
                mock.patch.object(rt, "write_changelog", lambda *a, **k: None), \
                mock.patch.object(rt, "record_core_measure", lambda *a, **k: None), \
                mock.patch.object(rt, "local_guards", lambda *a, **k: None), \
                mock.patch.object(rt.subprocess, "run", lambda *a, **k: mock.Mock(returncode=0, stdout="", stderr="")), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            sha = rt.cmd_prepare(args)
        self.assertEqual(sha, "abc123def456")
        tail = [c for c in calls if c[0] in ("push", "fetch", "rebase")]
        self.assertEqual([c[0] for c in tail][-4:], ["push", "fetch", "rebase", "push"])
        self.assertIn("rebasing the release commit onto main", out.getvalue())


class RunRetryTest(unittest.TestCase):
    def test_run_prepares_again_when_main_moved_past_the_commit(self):
        calls = []

        def prepare(args):
            calls.append(("prepare", list(args.note)))
            return "sha%d" % sum(1 for c in calls if c[0] == "prepare")

        def cut(args, sha=None):
            calls.append(("cut", sha))
            if sha == "sha1":
                raise RuntimeError("cut-release 9 concluded failure at step 'tag': url; the workflow's "
                                   "token could not place the tag (main's head abcdef12 has moved past "
                                   "the commit; the token tags the head's tree, so cut the head or prepare again)")
            return 0
        args = mock.Mock(note=["Fix: a thing"], no_retry=False)
        with mock.patch.object(rt, "cmd_prepare", prepare), mock.patch.object(rt, "cmd_cut", cut), \
                mock.patch.object(rt, "carriers", lambda root=None: {"pyproject.toml": "3.16.21.4"}), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(rt.cmd_run(args), 0)
        self.assertEqual([c[0] for c in calls], ["prepare", "cut", "prepare", "cut"])
        self.assertEqual(calls[3], ("cut", "sha2"))
        self.assertIn("Re-cut of 3.16.21.4, which never published", calls[2][1][-1])
        self.assertIn("preparing the next version at the head", out.getvalue())

    def test_run_takes_a_tag_already_on_its_commit_as_the_cut_and_prepares_nothing_more(self):
        # the whole run over the same seams as a cut: the release
        # commit is prepared once, the tag another cut placed on it
        # is found after the build, and the run ends on the tag
        # build's verdict
        prepared, watched, dispatched = [], [], []
        sha = "196ca228" + "0" * 32

        def api(path, method="GET", body=None, raw=False):
            if path == "/git/ref/tags/v3.16.26.3":
                return {"object": {"type": "tag", "sha": "b" * 40}}
            if path == "/git/tags/" + "b" * 40:
                return {"object": {"type": "commit", "sha": sha}}
            if "dispatches" in path:
                dispatched.append(path)
                return {}
            raise AssertionError(path)
        args = mock.Mock(note=["Fix: a thing"], no_retry=False, watch=False, sha=None, version=None, limit=7)
        with mock.patch.object(rt, "cmd_prepare", lambda a: prepared.append(1) or sha), \
                mock.patch.object(rt, "latent_warning", lambda *a, **k: ""), \
                mock.patch.object(rt, "red_main_warning", lambda *a, **k: ""), \
                mock.patch.object(rt, "carriers", lambda root=None: {"pyproject.toml": "3.16.26.3"}), \
                mock.patch.object(rt, "_git", lambda *a, **k: sha), \
                mock.patch.object(rt, "api", api), \
                mock.patch.object(rt, "watch_tag_build", lambda version, limit: watched.append((version, limit)) or 0), \
                mock.patch.object(rt, "gate_verdict", lambda s, version=None: ("green", "run 1: 10 gate jobs green")), \
                mock.patch.object(rt.cut_gate, "need", lambda s, version, api=None: (set(), "the suites too")), \
                mock.patch.object(rt, "_wait", lambda label, probe, interval, limit: probe()), \
                contextlib.redirect_stdout(io.StringIO()) as out:
            self.assertEqual(rt.cmd_run(args), 0)
        self.assertEqual(prepared, [1])
        self.assertEqual(dispatched, [])
        self.assertEqual(watched, [("3.16.26.3", 7)])
        self.assertIn("v3.16.26.3 already stands on 196ca228", out.getvalue())

    def test_any_other_refusal_and_no_retry_are_reported_as_they_stand(self):
        def cut(args, sha=None):
            raise RuntimeError("cut-release 9 concluded failure at step 'the build on this commit is green': url")
        args = mock.Mock(note=["x"], no_retry=False)
        with mock.patch.object(rt, "cmd_prepare", lambda a: "sha1"), mock.patch.object(rt, "cmd_cut", cut):
            with self.assertRaises(RuntimeError):
                rt.cmd_run(args)

        def cut2(args, sha=None):
            raise RuntimeError("... has moved past the commit ...")
        args = mock.Mock(note=["x"], no_retry=True)
        with mock.patch.object(rt, "cmd_prepare", lambda a: "sha1"), mock.patch.object(rt, "cmd_cut", cut2), \
                mock.patch.object(rt, "carriers", lambda root=None: {"pyproject.toml": "3.16.21.4"}):
            with self.assertRaises(RuntimeError):
                rt.cmd_run(args)


class LatentWarningTest(unittest.TestCase):
    """The latent-code warning: it warns, and it never refuses.

    The check reads the figure recorded in the statistics
    record (near copies plus exact copies). Under 4% it is
    silent; from 4% it warns and the cut proceeds; at or over
    the standing 5% limit it warns at its loudest and the cut
    still proceeds; a figure that cannot be read warns too.
    Every case returns a string — the function has no refusal
    path — and these tests pin exactly that.
    """

    def _root(self, facts=None, raw=None):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        if facts is not None or raw is not None:
            path = os.path.join(tmp.name, "docs",
                                "infrastructure-documents", "project")
            os.makedirs(path)
            with open(os.path.join(path, "statistics.md"), "w",
                      encoding="utf-8") as fh:
                if raw is not None:
                    fh.write(raw)
                else:
                    fh.write("# statistics\n\n```json\n%s\n```\n"
                             % json.dumps(facts))
        return tmp.name

    def _facts(self, near, exact):
        return {"latent_near_percent": near,
                "latent_exact_percent": exact,
                "audit_date": "2026-11-12"}

    def test_under_four_percent_is_silent(self):
        root = self._root(self._facts(3.1, 0.02))
        self.assertEqual("", rt.latent_warning(root))
        root = self._root(self._facts(3.97, 0.02))
        self.assertEqual("", rt.latent_warning(root))

    def test_from_four_percent_it_warns_and_proceeds(self):
        for near, exact in ((3.98, 0.02), (4.5, 0.25)):
            root = self._root(self._facts(near, exact))
            warn = rt.latent_warning(root)
            self.assertIn("WARNING", warn)
            self.assertIn("approaching the standing limit", warn)
            self.assertIn("proceeds", warn)

    def test_at_or_over_five_percent_it_warns_at_its_loudest(self):
        for near, exact in ((4.98, 0.02), (6.0, 0.3)):
            root = self._root(self._facts(near, exact))
            warn = rt.latent_warning(root)
            self.assertIn("AT OR OVER THE STANDING LIMIT", warn)
            self.assertIn("never stops shipping", warn)
            self.assertIn("duplication_audit.py", warn)

    def test_an_unreadable_figure_warns_and_proceeds(self):
        cases = [
            self._root(),                                   # no file at all
            self._root(raw="# statistics, no facts block\n"),
            self._root(raw="```json\nnot json\n```\n"),    # malformed facts
            self._root({"audit_date": "2026-11-12"}),       # keys missing
            self._root(self._facts("3.1", 0.02)),           # not a number
        ]
        for root in cases:
            warn = rt.latent_warning(root)
            self.assertIn("could not be read", warn)
            self.assertIn("proceeds", warn)

    def test_the_live_record_is_under_the_warning_line(self):
        self.assertEqual("", rt.latent_warning(REPO))


class WaitTest(unittest.TestCase):
    def test_wait_returns_the_first_value_and_gives_up_on_time(self):
        hits = iter([None, None, "done"])
        with mock.patch.object(rt.time, "sleep"):
            self.assertEqual(rt._wait("x", lambda: next(hits), 1, 5), "done")
        clock = iter([0, 1000, 2000, 3000])
        with mock.patch.object(rt.time, "sleep"), \
                mock.patch.object(rt.time, "monotonic", lambda: next(clock)):
            with self.assertRaises(RuntimeError):
                rt._wait("x", lambda: None, 1, 1)



class PollIntervalTest(unittest.TestCase):
    """Q205 (2026-11-19): the train's polls sit on the owner's wait.

    On the measured cycles (3.17.30.7 to 3.17.30.11, the hosted
    record read first hand by the answering seat) the gate read
    green 99 to 119 seconds after its build started, and the
    cut-release run was created 22 to 60 seconds after gate green
    at the old 45 second build poll; the cut job itself ran 22 to
    27 seconds against a 20 second poll; and the publish jobs
    ended 1 to 2 minutes after the release was out against a 60
    second tag build poll. The intervals are pinned here so the
    dead time cannot grow back unnoticed: the build at 15, the
    cut at 10, the tag build at 20.
    """

    SHA = "e0c08446" + "0" * 32
    VERSION = "3.17.30.12"

    def _record(self, waits):
        def fake_wait(label, probe, interval, limit):
            waits.append((label, interval))
            out = probe()
            if out is None:
                raise AssertionError("probe for %s had no verdict" % label)
            return out
        return fake_wait

    def test_the_cut_polls_the_build_at_15_and_the_cut_at_10(self):
        waits, watched = [], []
        state = {"dispatched": False}

        def fake_api(path, method="GET", body=None, raw=False):
            if path.startswith("/git/ref/tags/"):
                return None
            if "cut-release.yml/dispatches" in path:
                state["dispatched"] = True
                return {}
            if "cut-release.yml/runs" in path:
                runs = [{"id": 8, "status": "completed", "conclusion": "success",
                         "html_url": "https://example.invalid/cut/8"}] if state["dispatched"] else []
                return {"workflow_runs": runs}
            raise AssertionError(path)

        args = mock.Mock(watch=False, sha=self.SHA, version=None, limit=5)
        with mock.patch.object(rt, "latent_warning", lambda *a, **k: ""), \
                mock.patch.object(rt, "red_main_warning", lambda *a, **k: ""), \
                mock.patch.object(rt, "carriers", lambda root=None: {"pyproject.toml": self.VERSION}), \
                mock.patch.object(rt, "_git", lambda *a, **k: self.SHA), \
                mock.patch.object(rt, "api", fake_api), \
                mock.patch.object(rt, "gate_verdict", lambda sha, version=None: ("green", "run 1: green")), \
                mock.patch.object(rt.cut_gate, "need", lambda sha, version, api=None: (set(), "the legs alone")), \
                mock.patch.object(rt, "watch_tag_build", lambda version, limit: watched.append((version, limit)) or 0), \
                mock.patch.object(rt, "_wait", self._record(waits)), \
                contextlib.redirect_stdout(io.StringIO()):
            rc = rt.cmd_cut(args)
        self.assertEqual(rc, 0)
        self.assertEqual(waits, [("the build", 15), ("the cut", 10)])
        self.assertEqual(watched, [(self.VERSION, 5)])

    def test_the_watch_polls_the_tag_build_at_20(self):
        waits = []
        jobs = [{"name": n, "id": i, "status": "completed", "conclusion": "success"}
                for i, n in enumerate(("release", "pypi-publish", "pypi-publish-executa", "sourceforge", "gitlab"))]

        def fake_api(path, method="GET", body=None, raw=False):
            if "/build.yml/runs?branch=" in path:
                return {"workflow_runs": [{"id": 5, "status": "completed", "conclusion": "success"}]}
            if "/runs/5/jobs" in path:
                return {"jobs": jobs}
            if "/logs" in path:
                return b""
            if path.startswith("/releases/tags/"):
                return {"assets": [{"name": "homing-pigeon-windows-x86_64-3.17.30.12.zip"}]}
            if "/docker.yml/runs" in path:
                return {"workflow_runs": []}
            raise AssertionError(path)

        with mock.patch.object(rt, "api", fake_api), \
                mock.patch.object(rt, "_wait", self._record(waits)), \
                contextlib.redirect_stdout(io.StringIO()):
            rc = rt.watch_tag_build(self.VERSION, 5)
        self.assertEqual(rc, 0)
        self.assertEqual(waits, [("the tag build", 20)])


class CutWatchShaTest(unittest.TestCase):
    """The cut's --watch/--sha ordering, pinned (the fix of the
    5:29 PM PST landing, 2026-11-12).

    Suppositions, recorded before the tests ran:
    S1: watch with a sha, given as cmd_cut's parameter or as
        args.sha, does NOT take the watch-only early return: the
        gate is read for that sha, cut-release is dispatched with
        that sha, and only then is the tag build watched, once,
        for the carriers' version; the watch's result is returned.
    S2: watch with no sha anywhere takes the watch-only path: it
        returns watch_tag_build's result for the version it is
        handed (args.version with a leading "v" stripped, else the
        carriers'), and it cuts nothing -- no gate read, no
        dispatch, and (the early return now stands before the sha
        is resolved) no git call at all.
    S3: no watch with a sha takes the plain cut path, unchanged.
    S4: an empty-string sha is no sha, from either seat; a real
        sha on the other seat still cuts.
    Against the pre-fix shape (the watch checked after the sha was
    resolved, whatever sha there was) S1 and the cutting half of
    S4 fail: the watch returned at once and nothing was cut. S2's
    no-git-call half fails there too -- the sha was resolved
    first. The heavy seams (the gate rule, the API, git, the
    watch itself) are stubbed in the file's established style, so
    the pin is the ordering, not the hosted record."""

    VERSION = "3.16.21.4"
    SHA = "0123456789abcdef0123456789abcdef01234567"
    WATCH_RC = 7

    def _drive(self, watch, sha_param, args_sha, args_version=None):
        """Run cmd_cut over stubbed seams; return (rc, calls).

        sha_param is cmd_cut's own argument (None calls it the way
        main does, with no parameter); args_sha is args.sha."""
        calls = {"git": [], "need": [], "gate": [], "dispatch": [],
                 "watch": [], "order": []}
        state = {"dispatched": False}

        def fake_git(*a, **k):
            calls["git"].append(a)
            if a and a[0] == "rev-parse" and len(a) > 1:
                return self.SHA if a[1] == "HEAD" else a[1]
            return ""

        def fake_api(path, method="GET", body=None, raw=False):
            if path.startswith("/git/ref/tags/"):
                return None
            if "cut-release.yml/dispatches" in path:
                state["dispatched"] = True
                calls["dispatch"].append(body)
                calls["order"].append("dispatch")
                return {}
            if "cut-release.yml/runs" in path:
                if state["dispatched"]:
                    return {"workflow_runs": [
                        {"id": 999, "status": "completed",
                         "conclusion": "success",
                         "html_url": "https://example.invalid/cut/999"}]}
                return {"workflow_runs": []}
            raise AssertionError(path)

        def fake_watch(version, limit):
            calls["watch"].append((version, limit))
            calls["order"].append("watch")
            return self.WATCH_RC

        def fake_need(sha, version, api=None):
            calls["need"].append((sha, version))
            calls["order"].append("need")
            return set(), "the legs"

        def fake_gate(sha, version=None):
            calls["gate"].append((sha, version))
            return "green", "run 1: green"

        args = mock.Mock(watch=watch, sha=args_sha,
                         version=args_version, limit=5)
        with mock.patch.object(rt, "latent_warning", lambda *a, **k: ""), \
                mock.patch.object(rt, "red_main_warning", lambda *a, **k: ""), \
                mock.patch.object(rt, "carriers",
                                  lambda root=None: {"pyproject.toml": self.VERSION}), \
                mock.patch.object(rt, "_git", fake_git), \
                mock.patch.object(rt, "api", fake_api), \
                mock.patch.object(rt, "watch_tag_build", fake_watch), \
                mock.patch.object(rt, "gate_verdict", fake_gate), \
                mock.patch.object(rt.cut_gate, "need", fake_need), \
                mock.patch.object(rt, "_wait",
                                  lambda label, probe, interval, limit: probe()), \
                contextlib.redirect_stdout(io.StringIO()):
            if sha_param is None:
                rc = rt.cmd_cut(args)
            else:
                rc = rt.cmd_cut(args, sha=sha_param)
        return rc, calls

    def _assert_cut_then_watch(self, rc, calls):
        self.assertEqual(rc, self.WATCH_RC)
        self.assertEqual(calls["need"], [(self.SHA, self.VERSION)])
        self.assertEqual(len(calls["gate"]), 1)
        self.assertEqual(len(calls["dispatch"]), 1)
        self.assertEqual(calls["dispatch"][0]["inputs"]["sha"], self.SHA)
        self.assertEqual(calls["watch"], [(self.VERSION, 5)])
        self.assertEqual(calls["order"], ["need", "dispatch", "watch"])

    def _assert_watch_only(self, rc, calls, version=None):
        self.assertEqual(rc, self.WATCH_RC)
        self.assertEqual(calls["watch"], [(version or self.VERSION, 5)])
        self.assertEqual(calls["need"], [])
        self.assertEqual(calls["gate"], [])
        self.assertEqual(calls["dispatch"], [])

    def test_watch_with_a_sha_parameter_cuts_first_then_watches(self):
        self._assert_cut_then_watch(*self._drive(True, self.SHA, None))

    def test_watch_with_a_sha_on_the_args_cuts_first_then_watches(self):
        self._assert_cut_then_watch(*self._drive(True, None, self.SHA))

    def test_watch_without_a_sha_only_watches(self):
        rc, calls = self._drive(True, None, None)
        self._assert_watch_only(rc, calls)
        # The early return stands before the sha is resolved: a
        # watch alone never reaches for git.
        self.assertEqual(calls["git"], [])

    def test_no_watch_with_a_sha_takes_the_cut_path(self):
        # The cut's own last step watches the tag build it placed;
        # what pins "no early watch" here is that the gate was read
        # and the dispatch sent before that one watch.
        self._assert_cut_then_watch(*self._drive(False, self.SHA, None))

    def test_an_empty_sha_is_no_sha(self):
        for sha_param, args_sha, cuts in (
                ("", None, False),
                (None, "", False),
                ("", self.SHA, True),
                (self.SHA, "", True)):
            with self.subTest(sha_param=sha_param, args_sha=args_sha):
                rc, calls = self._drive(True, sha_param, args_sha)
                if cuts:
                    self._assert_cut_then_watch(rc, calls)
                else:
                    self._assert_watch_only(rc, calls)

    def test_watch_only_strips_a_leading_v_from_the_version(self):
        rc, calls = self._drive(True, None, None, args_version="v3.16.21.9")
        self._assert_watch_only(rc, calls, version="3.16.21.9")

    def test_a_cut_with_a_sha_watches_the_carriers_version(self):
        # args.version names what a watch ALONE watches; a cut
        # watches the version it cut, the carriers'.
        rc, calls = self._drive(True, self.SHA, None, args_version="v9.9.9.9")
        self._assert_cut_then_watch(rc, calls)


if __name__ == "__main__":
    unittest.main()
