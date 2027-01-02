#!/usr/bin/env python3
"""The release cycle as one command: prepare, build, cut, publish, verify.

    python3 runner/tools/release_train.py status
    python3 runner/tools/release_train.py prepare --note "Fix: ..." [--note ...]
    python3 runner/tools/release_train.py cut [--sha SHA]
    python3 runner/tools/release_train.py run --note "..." [--note ...]
    python3 runner/tools/release_train.py clock [--version V] [--since ISO-TIME]
    python3 runner/tools/release_train.py promote-check --run RUN_ID --sha SHA
    python3 runner/tools/release_train.py release-check --tag TAG
    python3 runner/tools/release_train.py measure [--check]

`status` reads the tree and the hosted record: the three version
carriers and whether they agree, whether the tag for that version
exists, the newest build on HEAD and the state of the jobs the cut
gates on, and the local guards a release commit must pass (the
version-rot guard, the core measure, the figure slots, the shrink
guard).

`prepare` moves the version one step on its rightmost component in
the three carriers, writes the changelog entry from the notes given,
re-records the core measure and the figures over the tree, runs the
local guards, and commits and pushes a release-prefixed commit (the
prefix keeps the build in its own concurrency group, so another
push cannot cancel it). A cut also reads the statistics record's
recorded latent-code figure and warns — from 4% of the tree,
loudest at or over the standing 5% limit, and also when the figure
cannot be read — in its output and in the release commit's message;
at the conductor's word the warning never refuses the cut.

`cut` waits for the build on the commit, checks the jobs cut-release
gates on, dispatches cut-release with the full sha, waits for the
tag and for the tag build's publish jobs, then reads the mirrors'
own responses out of those jobs' logs (PyPI's "View at", the
SourceForge file listing and git push, the GitLab uploads and
release, the image tags) and prints the verdict. `run` is prepare
then cut.

`promote-check` is the tag build's own step: cut-release dispatches
the tag build with the gate build's run id (build.yml's promote_from
input), the tag build packages nothing, and before its release job
downloads that run's artifacts it reads the run back -- a build.yml
run on exactly the tag's commit, not cancelled, every gate job green
-- and refuses the release by name otherwise. A tag placed by hand
can land while that gate build is still running its suites, so a
refusal that names only jobs that have not concluded yet is waited
out (the gate build is re-read until its jobs conclude or the wait
runs out); every other refusal is final at once.

`release-check` is the release job's first reading, before any of
its publish work: the pipeline publishes draft-first -- a draft is
made on the tag before the tag build, the paper assets are placed
in it, and the publish step finalizes that draft -- and a
published release already standing on the tag, a hand publish
ahead of the pipeline, is immutable, so the finalize would be
refused by GitHub forever and the tag would stand burned, as
v4.1.51.9 stood burned on 2027-01-01. The check refuses by name;
a draft on the tag, or no release at all, passes, and a record
that cannot be read refuses, never passes.

`measure` is prepare's re-measure on its own, for a landing that
grows a core file: it re-records the core measure and the figures
over the tree and runs the local guards, and leaves the changes in
the working tree for the landing's own commit. A core file that
grows without it is named by the shape job on the next build (the
Q168 fix of 2026-11-12 grew runner/ops by 118 lines and the head
read red on shape until the next cut re-recorded it). `measure
--check` is the same measure read and not written: it names each
recorded figure the tree has moved past and exits 1, and the
pre-push guard (runner/tools/regression_guard.py) runs it, so the
landing hears it before the push and not from the build.

`clock` reads one cycle's timeline out of the hosted record -- the
release commit, the build's start, the gate going green, every
cut-release dispatch with its verdict and failed step, the tag, the
tag build and its publish jobs, the release's publish time -- each
with the minutes since the step before and since the start, so
"how long did that take, and where" is one command after a cycle
instead of a hand count over the Actions pages.

Why this exists: the 3.16.20.10 cycle of 2026-11-11 took three hours
of a person's attention for seven build cycles, each step a poll
and a judgment a tool can make. The GitHub API is reached through
`gh api` when gh is signed in, else curl with GH_TOKEN or
GITHUB_TOKEN; both are what the seats already carry.
"""
import argparse
import datetime
import json
import os
import re
import shutil
import subprocess
import sys
import time

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__))))
import cut_gate  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
REPO = "Pigeon-Home/homing-pigeon"
API = "https://api.github.com/repos/" + REPO
CARRIERS = (
    ("pyproject.toml", re.compile(r'^(version = ")(\d+\.\d+\.\d+\.\d+)(")$', re.M)),
    ("runner/_version.py", re.compile(r'^(__version__ = ")(\d+\.\d+\.\d+\.\d+)(")$', re.M)),
    ("runner/ops/install.py", re.compile(r'^(__version__ = ")(\d+\.\d+\.\d+\.\d+)(")$', re.M)),
)
CHANGELOG = "docs/infrastructure-documents/changelog.md"
LOCAL_GUARDS = ("runner.tests.test_version", "runner.tests.test_install_edges",
                "runner.tests.test_core", "runner.tests.test_doc_version_rot",
                "runner.tests.test_release_drop", "runner.tests.test_doc_figure_slots",
                "runner.tests.test_reader_docs_quiet")
SUITE_RUNNERS = ("runner/tools/run_tests_parallel.py",
                 "runner/tools/run_tests_shuffled.py",
                 "runner/tools/run_tests_windows_sim.py")


# ----------------------------------------------------------------
# the hosted record
# ----------------------------------------------------------------

def _token():
    return os.environ.get("GH_TOKEN") or os.environ.get("GITHUB_TOKEN") or ""


def api(path, method="GET", body=None, raw=False):
    """One GitHub API call; a dict (or bytes when raw) or None."""
    url = path if path.startswith("http") else API + path
    tok = _token()
    if tok:
        cmd = ["curl", "-sS", "-L", "-X", method, "-H", "Authorization: Bearer " + tok,
               "-H", "Accept: application/vnd.github+json"]
        if body is not None:
            cmd += ["-H", "Content-Type: application/json", "-d", json.dumps(body)]
        cmd.append(url)
    elif shutil.which("gh"):
        cmd = ["gh", "api", "-X", method, url.replace("https://api.github.com/", "")]
        if body is not None:
            cmd += ["--input", "-"]
    else:
        raise RuntimeError("no GH_TOKEN/GITHUB_TOKEN and no gh on PATH")
    proc = subprocess.run(cmd, capture_output=True,
                          input=(json.dumps(body).encode() if body is not None and cmd[0] == "gh" else None))
    if proc.returncode != 0:
        return None
    if raw:
        return proc.stdout
    if not proc.stdout.strip():
        return {}
    try:
        return json.loads(proc.stdout)
    except ValueError:
        return None


def tag_commit(version):
    """The commit the tag v<version> stands on, or None: an
    annotated tag is read through to its commit."""
    obj = (api("/git/ref/tags/v%s" % version) or {}).get("object") or {}
    if obj.get("type") == "tag":
        obj = (api("/git/tags/%s" % obj.get("sha")) or {}).get("object") or {}
    return obj.get("sha")


def failed_step(run_id):
    """The name of the first failed step of a run's first job, or ''."""
    for j in run_jobs(run_id).values():
        for st in j.get("steps", []):
            if st.get("conclusion") == "failure":
                return st.get("name", "")
    return ""


def gate_jobs(sha=None, version=None, red_main=True):
    """The job names the release on `sha` waits for: the rule in
    runner/tools/cut_gate.py, read by the cut, the promotion check
    and this train alike. Without a commit and a version, the legs
    that always gate (the artifact legs the workflow runs; a leg
    parked at the conductor's word gates nothing while it is
    parked, see cut_gate.parked_legs). `red_main` is the
    cut's reading of main's suite (see cut_gate.need); the
    promotion check passes False."""
    if sha is None or version is None:
        return set(cut_gate.LEGS) - cut_gate.parked_legs()
    need, _why = cut_gate.need(sha, version, api=api, red_main=red_main)
    return need


def build_runs(sha):
    """build.yml runs of main on `sha`, newest first: cancelled ones
    dropped, and pull_request runs never counted -- a PR run's
    head_sha is the PR's head but its tree is the head merged into
    the base, so its verdict and its artifacts are another tree's.
    A tag build on the same sha is not the gate's build either."""
    d = api("/actions/workflows/build.yml/runs?head_sha=%s&per_page=20" % sha) or {}
    runs = [r for r in d.get("workflow_runs", [])
            if r.get("conclusion") != "cancelled"
            and r.get("event") in ("push", "workflow_dispatch")
            and r.get("head_branch") == "main"]
    return sorted(runs, key=lambda r: r["id"], reverse=True)


def run_jobs(run_id):
    d = api("/actions/runs/%s/jobs?per_page=100" % run_id) or {}
    return {j["name"]: j for j in d.get("jobs", [])}


def gate_verdict(sha, version=None):
    """(state, detail): state is 'green', 'red', 'running' or 'none'.
    With the version, the gate is the release's own (the suites too
    when the release carries runner code); without, the legs."""
    runs = build_runs(sha)
    if not runs:
        return "none", "no build run on this commit (cancelled runs are not verdicts)"
    run = runs[0]
    jobs = run_jobs(run["id"])
    need = gate_jobs(sha, version)
    missing, bad, pending = cut_gate.verdict(need, jobs)
    if bad:
        return "red", "run %s: %s" % (run["id"], ", ".join(bad))
    if missing or pending:
        return "running", "run %s: waiting on %s" % (run["id"], ", ".join(sorted(set(missing) | set(pending))))
    return "green", "run %s: %d gate jobs green" % (run["id"], len(need))


# ----------------------------------------------------------------
# the tree
# ----------------------------------------------------------------

def _git(*args, check=True):
    proc = subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True)
    if check and proc.returncode != 0:
        raise RuntimeError("git %s: %s" % (" ".join(args), proc.stderr.strip()))
    return proc.stdout.strip()


def carriers(root=ROOT):
    """{path: version} for the three carriers."""
    out = {}
    for rel, rx in CARRIERS:
        with open(os.path.join(root, rel), encoding="utf-8") as fh:
            m = rx.search(fh.read())
        out[rel] = m.group(2) if m else None
    return out


def release_day(now=None):
    """The day a release is dated: the UTC day, the hosted record's
    own clock, whichever machine cuts. Two seats cut from two
    clocks -- one on UTC, one eight hours behind it -- and the
    changelog's dates ran 12, 13, 12 down one evening's releases
    while the local day stood in this place."""
    now = now or datetime.datetime.now(datetime.timezone.utc)
    return now.astimezone(datetime.timezone.utc).date().isoformat()


def bump(version):
    """The next version: the rightmost component plus one."""
    parts = version.split(".")
    parts[-1] = str(int(parts[-1]) + 1)
    return ".".join(parts)


def next_version(version, root=ROOT):
    """The next version by the house rule: runner/ops/version4.py
    measures the tree afresh at every cut, so the token component
    (the third) moves when the tree crosses a million tokens and
    the counter restarts at 1 -- 3.16.21.1 followed 3.16.20.10 that
    way. A measure that cannot be taken falls back to the counter
    alone, and says so."""
    proc = subprocess.run([sys.executable, os.path.join(root, "runner", "ops", "version4.py"),
                           "next", version, "--root", root, "--fresh"],
                          capture_output=True, text=True, cwd=root)
    out = (proc.stdout or "").strip().splitlines()
    if proc.returncode == 0 and out and re.fullmatch(r"\d+\.\d+\.\d+\.\d+", out[-1]):
        return out[-1]
    _say("version4 could not measure the tree (%s); moving the counter alone"
         % (proc.stderr or proc.stdout or "no output").strip()[:200])
    return bump(version)


def write_carriers(version, root=ROOT):
    for rel, rx in CARRIERS:
        path = os.path.join(root, rel)
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        new, n = rx.subn(lambda m: m.group(1) + version + m.group(3), text, count=1)
        if n != 1:
            raise RuntimeError("%s: no version line to carry" % rel)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(new)


def changelog_entry(version, notes, today):
    lines = ["## %s - %s" % (version, today), ""]
    lines += ["- " + n.strip() for n in notes if n.strip()]
    return "\n".join(lines) + "\n\n"


def write_changelog(version, notes, today, root=ROOT):
    path = os.path.join(root, CHANGELOG)
    with open(path, encoding="utf-8") as fh:
        text = fh.read()
    if "## %s " % version in text:
        raise RuntimeError("the changelog already carries %s" % version)
    m = re.search(r"^## \d+\.\d+\.\d+\.\d+ - ", text, re.M)
    if not m:
        raise RuntimeError("the changelog has no release heading to insert before")
    text = text[:m.start()] + changelog_entry(version, notes, today) + text[m.start():]
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)


def deflate_name():
    import zlib
    return str(getattr(zlib, "ZLIB_RUNTIME_VERSION", "") or getattr(zlib, "ZLIB_VERSION", "") or "unknown")


def reference_deflate(name=None):
    """True where the interpreter's deflate is the reference zlib --
    a runtime version of digits and dots alone ("1.3.1"). zlib-ng
    and the other variants name themselves in that string
    ("1.3.1.zlib-ng") and pack to other sizes."""
    name = deflate_name() if name is None else name
    return bool(re.fullmatch(r"\d+(\.\d+)+", name))


def drop_bytecode(path):
    """Remove the interpreter's cached bytecode for one source
    file. A cached file is judged current by its source's size
    and the second it was last written, so a re-record that
    keeps the size (66898 becomes 66948) within the second the
    source was last touched leaves the cache looking current,
    and the guards run next -- in a process of their own --
    read the constants from before and fail on a tree that is
    right (met on 2026-11-14, a comment edit and a measure in
    one second). Dropping the cache makes the next import read
    the source."""
    import importlib.util
    try:
        os.unlink(importlib.util.cache_from_source(path))
    except (OSError, ValueError, NotImplementedError):
        pass


def assembled_lines(root, files):
    """(lines, non-blank lines, lines by part) of the listed files
    under root: the one count the re-record writes down and the
    check reads the record against."""
    total = nonblank = 0
    parts = {}
    for name in files:
        with open(os.path.join(root, name), "rb") as fh:
            lines = fh.read().decode("utf-8", "replace").splitlines()
        total += len(lines)
        nonblank += sum(1 for ln in lines if ln.strip())
        top = name.split("/")
        part = "/".join(top[:2]) if len(top) > 2 else name
        parts[part] = parts.get(part, 0) + len(lines)
    return total, nonblank, parts


def core_at(root):
    """runner/ops/core.py of the tree at root, read from that file:
    the list and the recorded figures under measure are that
    tree's own, whichever copy of the module this process holds.

    The source is compiled on every read and no cached bytecode is
    consulted or written: a cache is judged current by its
    source's size and the second it was written (see
    drop_bytecode), and a record re-written inside that second
    would read as it stood before. The module's own import of its
    sibling goes through this tree's package, so the tree stands
    on the import path for the length of the read and is taken
    off it again."""
    import importlib.machinery
    import importlib.util

    class SourceAlone(importlib.machinery.SourceFileLoader):
        def get_code(self, fullname):
            return self.source_to_code(self.get_data(self.path), self.path)

    path = os.path.join(root, "runner", "ops", "core.py")
    spec = importlib.util.spec_from_file_location(
        "runner.ops.core", path, loader=SourceAlone("runner.ops.core", path))
    module = importlib.util.module_from_spec(spec)
    added = ROOT not in sys.path
    if added:
        sys.path.insert(0, ROOT)
    try:
        spec.loader.exec_module(module)
    finally:
        if added:
            sys.path.remove(ROOT)
    return module


def core_drift(root=ROOT):
    """What the record is behind the tree on: one line for each
    recorded as-assembled figure in runner/ops/core.py that a
    fresh measure of the tree at root no longer bears out, and
    none when the record is current.

    A landing that grows a core file and leaves the figures
    standing is red on every leg, at runner/tests/test_core.py's
    pins, and until this check the first to say so was the hosted
    build (the landings of 2026-11-16, twice in a day). Nothing
    is written here: record_core_measure is the re-record. The
    zip figure is read only where the deflate is the reference
    one, as it is re-recorded only there."""
    core = core_at(root)
    files = tuple(sorted(set(core.CORE_FILES) | set(SUITE_RUNNERS)))
    total, nonblank, parts = assembled_lines(root, files)
    behind = []

    def read(name, recorded, live, hint=""):
        if recorded != live:
            behind.append("%s: %s recorded, %s in the tree (%+d)%s" % (
                name, format(recorded, ","), format(live, ","),
                live - recorded, hint))

    read("files", core.AS_ASSEMBLED_FILES, len(files),
         "; AS_ASSEMBLED_FILES is set by hand, beside the list")
    read("lines", core.AS_ASSEMBLED_LINES, total)
    read("non-blank lines", core.AS_ASSEMBLED_NONBLANK_LINES, nonblank)
    for part in sorted(set(core.AS_ASSEMBLED_PART_LINES) | set(parts)):
        read("lines in " + part, core.AS_ASSEMBLED_PART_LINES.get(part, 0),
             parts.get(part, 0))
    if reference_deflate():
        read("zip bytes", core.AS_ASSEMBLED_ZIP_BYTES,
             len(core.core_zip_bytes(root, files=files)))
    return behind


def record_core_measure(root=ROOT):
    """Re-record runner/ops/core.py's as-assembled constants, the
    test pins, and the fuzzing page's part list from a fresh
    measure; returns the parts measured."""
    sys.path.insert(0, root)
    import importlib
    core = importlib.import_module("runner.ops.core")
    importlib.reload(core)
    files = tuple(sorted(set(core.CORE_FILES) | set(SUITE_RUNNERS)))
    total, nonblank, parts = assembled_lines(root, files)
    # The zip figure is re-recorded only where the deflate is the
    # reference one. core.py's zip is byte-identical between two
    # builds on one machine, and the same size across machines only
    # while they share a deflate: this train's container links
    # zlib-ng, which packs the same tree into 856,590 bytes where
    # the reference zlib gives 855,207, and five releases cut from
    # it (3.16.24.16 to .21) carried that machine's figure until
    # the outside-landing review re-recorded the standing one. On
    # any other deflate the figure is left as it stands, for a
    # machine with the reference one to re-measure.
    if reference_deflate():
        zip_bytes = len(core.core_zip_bytes(root, files=files))
    else:
        zip_bytes = core.AS_ASSEMBLED_ZIP_BYTES
        _say("the as-assembled zip figure is left at %s: this machine's deflate is %s, not the reference zlib"
             % (format(zip_bytes, ","), deflate_name()))
    runners = 0
    for name in SUITE_RUNNERS:
        with open(os.path.join(root, name), "rb") as fh:
            runners += len(fh.read().decode("utf-8", "replace").splitlines())
    fmt = lambda n: "{:,}".format(n)

    def rewrite(rel, pairs):
        path = os.path.join(root, rel)
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        for old, new in pairs:
            if old not in text:
                raise RuntimeError("%s: cannot find %r to re-record" % (rel, old))
            text = text.replace(old, new, 1)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)
        if rel.endswith(".py"):
            drop_bytecode(path)

    core_pairs = [
        ("AS_ASSEMBLED_ZIP_BYTES = %d" % core.AS_ASSEMBLED_ZIP_BYTES, "AS_ASSEMBLED_ZIP_BYTES = %d" % zip_bytes),
        ("AS_ASSEMBLED_LINES = %d" % core.AS_ASSEMBLED_LINES, "AS_ASSEMBLED_LINES = %d" % total),
        ("AS_ASSEMBLED_NONBLANK_LINES = %d" % core.AS_ASSEMBLED_NONBLANK_LINES, "AS_ASSEMBLED_NONBLANK_LINES = %d" % nonblank),
    ]
    with open(os.path.join(root, "runner/ops/core.py"), encoding="utf-8") as fh:
        core_text = fh.read()
    m = re.search(r"the as-assembled set runs to ([\d,]+) lines,\n([\d,]+) of them non-blank", core_text)
    if m:
        core_pairs.append((m.group(0), "the as-assembled set runs to %s lines,\n%s of them non-blank" % (fmt(total), fmt(nonblank))))
    for part, old_n in core.AS_ASSEMBLED_PART_LINES.items():
        if parts.get(part, old_n) != old_n:
            core_pairs.append(('    "%s": %d,' % (part, old_n), '    "%s": %d,' % (part, parts[part])))
    rewrite("runner/ops/core.py", core_pairs)
    test_pairs = [
        ("self.assertEqual(%d, core.AS_ASSEMBLED_ZIP_BYTES)" % core.AS_ASSEMBLED_ZIP_BYTES, "self.assertEqual(%d, core.AS_ASSEMBLED_ZIP_BYTES)" % zip_bytes),
        ("self.assertEqual(%d, core.AS_ASSEMBLED_LINES)" % core.AS_ASSEMBLED_LINES, "self.assertEqual(%d, core.AS_ASSEMBLED_LINES)" % total),
        ("self.assertEqual(%d, core.AS_ASSEMBLED_NONBLANK_LINES)" % core.AS_ASSEMBLED_NONBLANK_LINES, "self.assertEqual(%d, core.AS_ASSEMBLED_NONBLANK_LINES)" % nonblank),
        ('self.assertEqual(%d, core.AS_ASSEMBLED_PART_LINES["runner/runner.py"])' % core.AS_ASSEMBLED_PART_LINES["runner/runner.py"],
         'self.assertEqual(%d, core.AS_ASSEMBLED_PART_LINES["runner/runner.py"])' % parts["runner/runner.py"]),
    ]
    with open(os.path.join(root, "runner/tests/test_core.py"), encoding="utf-8") as fh:
        test_text = fh.read()
    m = re.search(r"# The 3 excluded suite runners: (\d+) lines\.\n(\s+)self\.assertEqual\(recorded - (\d+), parts\[part\]\)", test_text)
    if m and int(m.group(1)) != runners:
        test_pairs.append((m.group(0), "# The 3 excluded suite runners: %d lines.\n%sself.assertEqual(recorded - %d, parts[part])" % (runners, m.group(2), runners)))
    rewrite("runner/tests/test_core.py", test_pairs)
    fz = os.path.join(root, "docs/steady/fuzzing.md")
    with open(fz, encoding="utf-8") as fh:
        text = fh.read()
    start = text.find("The runner proper is ")
    end_marker = "- runner/_version.py: 10\n"
    end = text.find(end_marker, start)
    if start >= 0 and end >= 0:
        end += len(end_marker)
        order = ["runner/ops", "runner/tools", "runner/wire", "runner/runner.py", "runner/oracle",
                 "runner/transport_extensions", "runner/guard", "runner/cloud", "runner/hosting",
                 "runner/__init__.py", "runner/_version.py"]
        block = ("The runner proper is %s lines; the core around it is\n%s. The set as assembled, part by part (re-measured\n%s):\n\n"
                 % (fmt(parts["runner/runner.py"]), fmt(total - parts["runner/runner.py"]),
                    release_day()))
        block += "".join("- %s: %s%s\n" % (k, fmt(parts[k]), " lines" if k == "runner/ops" else "") for k in order if k in parts)
        text = text[:start] + block + text[end:]
    m = re.search(r"for ([\d,]+) of the lines, leaving ([\d,]+) in the canonical list\.", text)
    if m:
        text = text.replace(m.group(0), "for %s of the lines, leaving %s in the canonical list." % (fmt(runners), fmt(parts["runner/tools"] - runners)), 1)
    with open(fz, "w", encoding="utf-8") as fh:
        fh.write(text)
    return parts


def local_guards(root=ROOT):
    """Run the guards a release commit must pass; the failing output or ''."""
    proc = subprocess.run([sys.executable, "-m", "unittest", *LOCAL_GUARDS], cwd=root,
                          capture_output=True, text=True)
    if proc.returncode == 0:
        return ""
    return proc.stdout + proc.stderr


# ----------------------------------------------------------------
# the latent-code warning (a warning, never a gate)
# ----------------------------------------------------------------

STATISTICS = os.path.join("docs", "infrastructure-documents", "project", "statistics.md")
LATENT_WARN_PERCENT = 4.0
LATENT_LIMIT_PERCENT = 5.0
_FACTS_RE = re.compile(r"```json\n(.*?)```", re.S)


def _statistics_facts(root):
    """The statistics record's facts block, or None when it cannot be read."""
    try:
        with open(os.path.join(root, STATISTICS), encoding="utf-8") as fh:
            text = fh.read()
    except (OSError, UnicodeDecodeError):
        return None
    m = _FACTS_RE.search(text)
    if not m:
        return None
    try:
        return json.loads(m.group(1))
    except ValueError:
        return None


def red_main_warning():
    """What main's newest suite verdict says when it is red, or ''.

    The reading is the cut gate's own (cut_gate.suite_verdict):
    main's builds newest first, down to the first that carries a
    verdict -- a Linux suite, a Windows part or the first-minute
    shape check that failed, or a Linux suite that read green. A
    failed job is named with its commit and run as soon as it has
    failed, while the rest still run: on 2026-11-13 the shape check
    read red 36 seconds after a push, a Windows part seven minutes
    after it, and the Linux suite thirteen. The verdict is the
    job's, not the run's, and the line counts the newer builds it
    read past, so a red that a later landing may have mended reads
    as such.

    3.16.24.22 was prepared ten minutes after the Linux suite first
    read red, on a landing that left a new skip without its
    registered reason; it carried no core code, and the gate of
    that day named the legs alone. The gate reads the same record
    now: a release cut over a red main waits for the suites on its
    own commit (the owner, 2026-11-12). The order of work puts a
    red signal first; this names it where a seat preparing a
    release reads it. A record it cannot read says nothing here,
    and the gate refuses on it.
    """
    try:
        state, sha, run, red, newer = cut_gate.suite_verdict(api=api)
    except Exception:  # a warning that cannot read its record says nothing
        return ""
    if state != "red":
        return ""
    later = ("; %d newer build%s of main carr%s none" % (newer, "" if newer == 1 else "s", "ies" if newer == 1 else "y")
             if newer else "")
    return ("WARNING — main's suite is red: %s failed on %s (build run %s, the newest "
            "build of main with a suite verdict%s). The order of work puts a red signal "
            "first, and a release cut over it waits at the gate for the suites on its "
            "own commit." % (", ".join(red), sha[:8], run, later))


def latent_warning(root=ROOT):
    """The latent-code warning a cut carries, or '' when there is none.

    Reads the recorded duplicate-and-latent figure from the
    statistics record — near copies plus exact copies, as the
    dormant-code audits state them. It does NOT run the audit in
    the cut (the measure takes minutes; the record's freshness
    is the desk's discipline). At the conductor's word
    (2026-11-12) this check warns and never refuses: from 4%
    the warning rides in the cut's output and in the release
    commit's message, at or over the standing 5% limit it
    rides at its loudest, and a figure that cannot be read
    warns too — and in every case the cut proceeds.
    """
    unreadable = ("WARNING — the latent-code figure could not be read from the "
                  "statistics record (docs/infrastructure-documents/project/"
                  "statistics.md); the cut proceeds, and the figure wants "
                  "checking by hand.")
    facts = _statistics_facts(root)
    if facts is None:
        return unreadable
    near = facts.get("latent_near_percent")
    exact = facts.get("latent_exact_percent")
    if not isinstance(near, (int, float)) or not isinstance(exact, (int, float)):
        return unreadable
    total = near + exact
    if total < LATENT_WARN_PERCENT:
        return ""
    remedy = ("the remedy is a fresh dormant-code audit by hand "
              "(runner/tools/duplication_audit.py), recorded under "
              "docs/infrastructure-documents/project/, with the statistics "
              "figures corrected from it")
    audit = facts.get("audit_date") or "an unstated date"
    if total >= LATENT_LIMIT_PERCENT:
        return ("WARNING — LATENT CODE AT OR OVER THE STANDING LIMIT: the statistics "
                "record puts duplicate and latent code at %.2f%% of the tree "
                "(near copies %s%% + exact copies %s%%, audit of %s), at or over "
                "the standing 5%% limit. The cut proceeds — this warning never "
                "stops shipping — and %s." % (total, near, exact, audit, remedy))
    return ("WARNING — latent code approaching the standing limit: the statistics "
            "record puts duplicate and latent code at %.2f%% of the tree "
            "(near copies %s%% + exact copies %s%%, audit of %s), under the "
            "standing 5%% limit but at or over the 4%% warning line. The cut "
            "proceeds, and %s." % (total, near, exact, audit, remedy))


# ----------------------------------------------------------------
# mirror evidence
# ----------------------------------------------------------------

_MIRROR_PATTERNS = {
    "pypi-publish": [r"https://pypi\.org/project/[^\s]+", r"Uploading [^\s]+\.(?:whl|tar\.gz)"],
    "pypi-publish-executa": [r"https://pypi\.org/project/[^\s]+", r"Uploading [^\s]+\.(?:whl|tar\.gz)"],
    "sourceforge": [r'"name": "([^"]+)", "path": "/v[^"]+"', r"default \w+ -> \S+", r"source mirrored to SourceForge git",
                    r"\* \[new tag\]\s+\S+ -> \S+"],
    "gitlab": [r"^uploaded \S+", r"gitlab release \S+ created"],
}


def mirror_evidence(name, log_text):
    """The lines of a publish job's log that are the mirror's own word."""
    found = []
    clean = re.sub(r"^\S+Z ", "", log_text, flags=re.M)
    for pat in _MIRROR_PATTERNS.get(name, []):
        for m in re.finditer(pat, clean, re.M):
            line = m.group(0)
            if line not in found:
                found.append(line)
    return found


def image_tags(log_text):
    return sorted(set(re.findall(r"ghcr\.io/pigeon-home/homing-pigeon:[A-Za-z0-9._-]+", log_text)))


# ----------------------------------------------------------------
# the commands
# ----------------------------------------------------------------

def _say(text):
    print(text, flush=True)


def _wait(label, probe, interval, limit_minutes):
    """Poll `probe` until it returns a value; None keeps waiting."""
    deadline = time.monotonic() + limit_minutes * 60
    while True:
        out = probe()
        if out is not None:
            return out
        if time.monotonic() > deadline:
            raise RuntimeError("%s: still waiting after %d minutes" % (label, limit_minutes))
        time.sleep(interval)


def head_build_line(sha, state, detail):
    """The status line for the head's build. A push of docs alone
    skips the legs, and the gate reads a skipped leg as not green,
    which is right for a cut (there is nothing to promote) and
    wrong as a word for a seat reading the status: nothing failed.
    The line says so, and keeps 'red' for a leg that ran and
    failed."""
    names = detail.split(": ", 1)[1].split(", ") if ": " in detail else []
    if state == "red" and names and all(n.endswith("/skipped") for n in names):
        return ("build on HEAD %s: no legs on this head (%s skipped them: a push of docs alone; "
                "a release commit builds its own)" % (sha[:8], detail.split(": ", 1)[0]))
    return "build on HEAD %s: %s (%s)" % (sha[:8], state, detail)


def cmd_status(args):
    cs = carriers()
    agree = len(set(cs.values())) == 1 and None not in cs.values()
    version = cs["pyproject.toml"]
    _say("version carriers: %s (%s)" % (", ".join("%s=%s" % kv for kv in cs.items()), "agree" if agree else "DISAGREE"))
    tag = api("/git/ref/tags/v%s" % version)
    _say("tag v%s: %s" % (version, "exists" if tag and tag.get("object") else "not yet"))
    sha = _git("rev-parse", "HEAD")
    state, detail = gate_verdict(sha, version)
    _say(head_build_line(sha, state, detail))
    _say(red_main_warning() or "main's newest suite verdict: green")
    rel = api("/releases/latest") or {}
    _say("latest release: %s published %s with %d assets" % (rel.get("tag_name"), rel.get("published_at"), len(rel.get("assets", []))))
    out = local_guards()
    _say("local guards: %s" % ("green" if not out else "RED\n" + out[-1500:]))
    sg = subprocess.run([sys.executable, os.path.join(ROOT, "runner/tools/shrink_guard.py"), "--commit", "HEAD"],
                        capture_output=True, text=True, cwd=ROOT)
    _say(sg.stdout.strip())
    return 0 if agree and not out else 1


def cmd_prepare(args):
    # The latent-code warning rides in the cut's output and in the
    # release commit's message; it never refuses (see latent_warning).
    # A red suite on main rides the same two places (red_main_warning).
    warn = latent_warning()
    if warn:
        _say(warn)
    red = red_main_warning()
    if red:
        _say(red)
    # Tracked changes only: an untracked file (a scratch worktree, a
    # local note) is not a change and is never added below.
    if _git("status", "--porcelain", "--untracked-files=no"):
        raise RuntimeError("the tree has uncommitted changes; commit or stash them first")
    _git("fetch", "origin", "main")
    behind = _git("rev-list", "--count", "HEAD..origin/main")
    if behind != "0":
        _git("rebase", "origin/main")
    cs = carriers()
    if len(set(cs.values())) != 1:
        raise RuntimeError("the carriers disagree: %s" % cs)
    version = next_version(cs["pyproject.toml"])
    tag = api("/git/ref/tags/v%s" % version)
    while tag and tag.get("object"):
        version = bump(version)
        tag = api("/git/ref/tags/v%s" % version)
    today = release_day()
    _say("preparing %s" % version)
    write_carriers(version)
    write_changelog(version, args.note, today)
    record_core_measure()
    proc = subprocess.run([sys.executable, os.path.join(ROOT, "runner/tools/refresh_figures.py"), "--write"],
                          cwd=ROOT, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError("refresh_figures --write failed:\n" + proc.stdout + proc.stderr)
    out = local_guards()
    if out:
        raise RuntimeError("the local guards are red; the tree is left as prepared for a look:\n" + out[-3000:])
    subject = args.subject or (args.note[0] if args.note else "the cut")
    message = "release: %s — %s\n\n%s\n" % (version, subject, "\n".join("- " + n for n in args.note))
    if warn:
        message += "\n" + warn + "\n"
    if red:
        message += "\n" + red + "\n"
    if args.trailer:
        message += "\n" + "\n".join(args.trailer) + "\n"
    _git("add", "-u")
    _git("commit", "-q", "-m", message)
    # Another seat may land between the fetch above and this push
    # (the 3.16.24.6 prepare lost that race to a desk note and
    # stopped with the release commit unpushed): rebase the release
    # commit onto the head and push again, up to three times. The
    # carriers and the changelog rebase cleanly over anything but
    # another release commit, which fails the rebase and is reported.
    for attempt in range(3):
        try:
            _git("push", "origin", "HEAD:main")
            break
        except RuntimeError as exc:
            if "fetch first" not in str(exc) and "rejected" not in str(exc):
                raise
            if attempt == 2:
                raise
            _say("the push was rejected (another seat landed first); rebasing the release commit onto main and pushing again")
            _git("fetch", "origin", "main")
            try:
                _git("rebase", "origin/main")
            except RuntimeError:
                _git("rebase", "--abort")
                raise
    sha = _git("rev-parse", "HEAD")
    _say("pushed release commit %s for %s" % (sha[:8], version))
    return sha


def cmd_cut(args, sha=None):
    warn = latent_warning()
    if warn:
        _say(warn)
    red = red_main_warning()
    if red:
        _say(red)
    # --watch alone watches the tag build of the carriers' version;
    # with --sha it cuts that commit and then watches (a cut with
    # both on 2026-11-13 watched a tag build another seat's cut had
    # started, and placed no tag of its own).
    if getattr(args, "watch", False) and not (sha or getattr(args, "sha", None)):
        return watch_tag_build((getattr(args, "version", None) or carriers()["pyproject.toml"]).lstrip("v"), args.limit)
    sha = sha or args.sha or _git("rev-parse", "HEAD")
    sha = _git("rev-parse", sha)
    version = carriers()["pyproject.toml"]
    need, why = cut_gate.need(sha, version, api=api)
    _say("waiting for the build on %s: %s" % (sha[:8], why))

    def probe():
        state, detail = gate_verdict(sha, version)
        if state == "green":
            return detail
        if state == "red":
            raise RuntimeError("the build is red: " + detail)
        return None
    # 15 seconds, not 45 (Q205, 2026-11-19): the gate itself is
    # about 100 seconds of parallel leg work, and at a 45 second
    # poll the cut-release dispatch lagged gate green by 22 to 60
    # seconds on the measured cycles (3.17.30.7 to 3.17.30.11) --
    # dead time after the verdict, on the owner's wait. The probe
    # is a handful of API reads; polling it 3 times as often over a
    # 2 minute wait costs little and returns most of the lag.
    _say(_wait("the build", probe, 15, args.limit))
    if (api("/git/ref/tags/v%s" % version) or {}).get("object"):
        placed = tag_commit(version)
        if placed == sha:
            # A cut this train did not start placed the tag on this
            # very commit while the train waited on the build
            # (3.16.26.3, 2026-11-14: dispatched 23 seconds after
            # the suites read green, before this train's next
            # asking): the cut is made, and what is left is the tag
            # build and its mirrors. Stopping here with "prepare a
            # new version" would send a second release after one
            # that is already going out.
            _say("v%s already stands on %s: a cut this train did not start placed it; watching its tag build"
                 % (version, sha[:8]))
            return watch_tag_build(version, args.limit)
        raise RuntimeError("tag v%s already exists%s; prepare a new version"
                           % (version, " on %s" % placed[:8] if placed else ""))
    before = {r["id"] for r in (api("/actions/workflows/cut-release.yml/runs?per_page=10") or {}).get("workflow_runs", [])}
    res = api("/actions/workflows/cut-release.yml/dispatches", "POST", {"ref": "main", "inputs": {"sha": sha}})
    if res is None:
        raise RuntimeError("cut-release dispatch failed")
    _say("cut-release dispatched on %s" % sha[:8])

    def cut_probe():
        # Every cut-release run started since the dispatch is read,
        # not the newest alone: a second run on the same commit
        # (3.16.25.5, 2026-11-13: one 32 seconds after the first) is
        # refused the tag the first has placed, and the newest run's
        # failure is then not the cut's. One success is the cut;
        # failure is every run of the cycle having failed.
        runs = (api("/actions/workflows/cut-release.yml/runs?per_page=10") or {}).get("workflow_runs", [])
        new = [r for r in runs if r["id"] not in before]
        done = [r for r in new if r.get("status") == "completed"]
        won = [r for r in done if r.get("conclusion") == "success"]
        if won:
            return won[0]
        if new and len(done) == len(new):
            return done[0]
        return None
    # 10 seconds (Q205): the cut job itself runs 22 to 27 seconds
    # on the measured cycles, and this probe is one list read, so
    # a 20 second poll added up to a job's length of dead time
    # before the train turned to the tag build.
    cut = _wait("the cut", cut_probe, 10, 15)
    if cut["conclusion"] != "success" and tag_commit(version) == sha:
        # a run this train did not start placed the tag on this very
        # commit before this one's turn came: the cut is made
        _say("cut-release %s was refused a second tag; v%s already stands on %s"
             % (cut["id"], version, sha[:8]))
    elif cut["conclusion"] != "success":
        step = failed_step(cut["id"])
        remedy = ""
        if step == "tag":
            # Two cuts on 2026-11-12 read the rule: the workflow's
            # token placed v3.16.21.2 through the REST path while the
            # tree's workflows differed from the last tag's, and was
            # refused v3.16.21.1 when main's head had moved past the
            # commit with a newer workflow file. The tag goes in while
            # the commit is main's head; a workflow change landed
            # after it is what the refusal names.
            # With RELEASE_TOKEN the tag is a push, and the rule is
            # the same one in the token's own words (the 3.16.24.20
            # cut, 2026-11-13): a ref whose workflow files differ
            # from main's head asks the token for its Workflows
            # permission, beside Contents.
            head = (api("/commits/main") or {}).get("sha", "")
            remedy = ("; the token could not place the tag"
                      + (" (main's head %s has moved past the commit; a tag "
                         "there is refused when a workflow file changed "
                         "since, so cut the head or prepare again)"
                         % head[:8] if head and head != sha else "")
                      + ": give RELEASE_TOKEN Workflows: read and write beside "
                      "Contents (Q30), or push the tag by "
                      "hand: git tag -a v%s %s -m 'Version %s' && git push origin v%s"
                      % (version, sha[:12], version, version))
        raise RuntimeError("cut-release %s concluded %s at step %r: %s%s"
                           % (cut["id"], cut["conclusion"], step, cut["html_url"], remedy))
    _say("tagged v%s" % version)
    return watch_tag_build(version, args.limit)


def watch_tag_build(version, limit):
    """Wait for the tag build of v<version>; report its publish jobs
    and the mirrors' own words from their logs."""
    publish = ("release", "pypi-publish", "pypi-publish-executa", "sourceforge", "gitlab")

    def tag_probe():
        # The verdict is the publish jobs', not the whole run's: an
        # advisory suite that walls holds the run 20 minutes past
        # the mirrors (the 3.16.21.2 tag build, 2026-11-12).
        runs = (api("/actions/workflows/build.yml/runs?branch=v%s&per_page=5" % version) or {}).get("workflow_runs", [])
        # A cancelled run on the tag is not the tag build (a second
        # dispatch of the 3.16.24.11 tag was cancelled while the
        # first was publishing, and the watch read the cancelled one).
        runs = [r for r in runs if r.get("conclusion") != "cancelled"] or runs
        if not runs:
            return None
        if runs[0]["status"] == "completed":
            return runs[0], run_jobs(runs[0]["id"])
        jobs = run_jobs(runs[0]["id"])
        if all(jobs.get(n, {}).get("status") == "completed" for n in publish):
            return runs[0], jobs
        return None
    # 20 seconds, not 60 (Q205): the publish jobs end 1 to 2
    # minutes after the release is out, and a 60 second poll added
    # up to a minute more before the train could report them. The
    # probe is 2 list reads.
    tag_build, jobs = _wait("the tag build", tag_probe, 20, limit)
    state = tag_build["conclusion"] or "%s (publish jobs done)" % tag_build["status"]
    report = ["tag build %s: %s" % (tag_build["id"], state)]
    for name in publish:
        j = jobs.get(name)
        report.append("  %-14s %s" % (name, j["conclusion"] if j else "absent"))
        if j and j["conclusion"] == "success" and name != "release":
            log = api("/actions/jobs/%s/logs" % j["id"], raw=True) or b""
            for line in mirror_evidence(name, log.decode("utf-8", "replace"))[:14]:
                report.append("      " + line[:160])
    rel = api("/releases/tags/v%s" % version) or {}
    names = [a["name"] for a in rel.get("assets", [])]
    report.append("  release: %d assets%s" % (len(names), "" if any("windows-x86_64" in n for n in names) else " (NO windows-x86_64 archive)"))
    for run in (api("/actions/workflows/docker.yml/runs?branch=v%s&per_page=3" % version) or {}).get("workflow_runs", []):
        for j in run_jobs(run["id"]).values():
            log = api("/actions/jobs/%s/logs" % j["id"], raw=True) or b""
            tags = image_tags(log.decode("utf-8", "replace"))
            if tags:
                report.append("  image: %s (%s)" % (", ".join(tags), run["conclusion"]))
    _say("\n".join(report))
    return 0 if all((jobs.get(n) or {}).get("conclusion") == "success" for n in publish) else 1


def cmd_run(args):
    sha = cmd_prepare(args)
    try:
        return cmd_cut(args, sha=sha)
    except RuntimeError as exc:
        # The one refusal a second try answers: a push landed between
        # the release commit and the cut, and the workflow's token
        # tags main's head only (3.16.21.4, 2026-11-12). The version
        # moves one more step at the head, with the same notes and
        # the record of the cut that did not publish, and the cycle
        # runs again; any other refusal is reported as it stands.
        if "has moved past the commit" not in str(exc) or getattr(args, "no_retry", False):
            raise
        stale = carriers()["pyproject.toml"]
        _say("release train: %s" % exc)
        _say("main moved past %s before the cut; preparing the next version at the head and cutting again" % stale)
        args.note = list(args.note) + [
            "Re-cut of %s, which never published: main moved past its commit "
            "before the cut, and the workflow token tags the head only" % stale]
        sha = cmd_prepare(args)
        return cmd_cut(args, sha=sha)


# ----------------------------------------------------------------
# the promotion check (the tag build's own reading of the gate build)
# ----------------------------------------------------------------

# The artifacts a gate build carries, one per archive leg plus the
# wheel and sdist: what a promoted release is made of. Each archive
# artifact is named with the version; the python one is not.
PROMOTED_ARTIFACTS = ("homing-pigeon-linux-x86_64-", "homing-pigeon-linux-arm64-",
                      "homing-pigeon-macos-arm64-", "homing-pigeon-macos-x86_64-",
                      "homing-pigeon-windows-x86_64-", "homing-pigeon-windows-arm64-",
                      "homing-pigeon-pi-light-arm64-", "homing-pigeon-python")

# The leg that makes each promoted artifact. A leg parked at the
# conductor's word (cut_gate.parked_legs) makes nothing while it
# is parked, so its artifact is not a release's to promote: the
# arm64 Mac tarball has been absent on purpose since the leg was
# set aside on 2026-12-16, and demanding it refused the v4.1.51.8
# promotion even once every running leg stood green.
ARTIFACT_LEGS = {"homing-pigeon-linux-x86_64-": "build-linux",
                 "homing-pigeon-linux-arm64-": "build-linux-arm64",
                 "homing-pigeon-macos-arm64-": "build-macos",
                 "homing-pigeon-macos-x86_64-": "build-macos-x86_64",
                 "homing-pigeon-windows-x86_64-": "build-windows",
                 "homing-pigeon-windows-arm64-": "build-windows-arm64",
                 "homing-pigeon-pi-light-arm64-": "build-pi-light",
                 "homing-pigeon-python": "build-python"}


def promote_problem(run_id, sha, run=None, jobs=None, artifacts=None, version=None):
    """Why the build run `run_id` may not be promoted to the tag on
    `sha`, or None when it may.

    The run must be a build.yml run of main (a push or a dispatch:
    a pull_request run's head_sha is the PR's head but its tree is
    the head merged into the base, so its artifacts are another
    tree's) on exactly that commit; every job the cut gate names
    (gate_jobs(sha, version): the legs, and the suites when the
    release carries runner code) must have completed success in it -- the run as a
    whole may still be going, or have been cancelled after the legs
    completed, since the advisory suites outlast the legs; and the
    artifacts a release is made of must be there, none expired --
    one per leg the workflow runs, a parked leg's artifact aside
    (see ARTIFACT_LEGS). `run`, `jobs` and `artifacts` are the
    records, fetched when not given; a record that cannot be read
    is a refusal, never a pass.
    """
    if not re.fullmatch(r"[0-9]+", str(run_id)):
        return "promote_from %r is not a run id" % (run_id,)
    if run is None:
        run = api("/actions/runs/%s" % run_id)
    if not run or "head_sha" not in run:
        return "run %s cannot be read" % run_id
    if run.get("head_sha") != sha:
        return "run %s is on %s, not %s" % (run_id, str(run.get("head_sha"))[:12], sha[:12])
    path = str(run.get("path") or "")
    if not path.endswith("/build.yml"):
        return "run %s is %s, not build.yml" % (run_id, path or run.get("name"))
    if run.get("event") not in ("push", "workflow_dispatch"):
        return "run %s is a %s run, whose tree is not the commit it names" % (run_id, run.get("event"))
    if run.get("head_branch") != "main":
        return "run %s is a build of %s, not of main" % (run_id, run.get("head_branch"))
    if jobs is None:
        jobs = run_jobs(run_id)
    need = gate_jobs(sha, version, red_main=False)
    if not need:
        return "the cut gate names no jobs"
    missing, bad, pending = cut_gate.verdict(need, jobs)
    if missing:
        return "run %s has no job for: %s" % (run_id, ", ".join(missing))
    if bad or pending:
        return "run %s: %s" % (run_id, ", ".join(
            bad + ["%s=in_progress/None" % n for n in pending]))
    if artifacts is None:
        artifacts = (api("/actions/runs/%s/artifacts?per_page=100" % run_id) or {}).get("artifacts")
    if artifacts is None:
        return "run %s: its artifacts cannot be read" % run_id
    names = [a.get("name", "") for a in artifacts if not a.get("expired")]
    parked = cut_gate.parked_legs()
    absent = [p for p in PROMOTED_ARTIFACTS
              if ARTIFACT_LEGS.get(p) not in parked
              and not any(n == p or (p.endswith("-") and n.startswith(p)) for n in names)]
    if absent:
        return "run %s has no artifact for: %s" % (run_id, ", ".join(absent))
    return None


# The promotion check's wait for a gate build still in flight: how
# long it may run, and how often the gate build is re-read. The
# normal path never waits at all (cut-release gates before it places
# the tag, so the first read passes); the wait is for a tag placed by
# hand ahead of its gate build. 180 minutes sits well inside the
# release job's own limits, and the gate's suites, the long pole of
# a build, are what is being waited on.
PROMOTE_WAIT_MINUTES = 180
PROMOTE_POLL_SECONDS = 60


def promote_problem_waitable(problem):
    """Whether a promote_problem refusal is only a matter of time:
    it names gate jobs that have not concluded -- still running, or
    not yet in the run's job list, since a run creates its jobs as
    it goes. A refusal that shows a concluded failure, a wrong
    commit, an unreadable record or a missing artifact is final,
    and waiting would only delay it."""
    if not problem:
        return False
    if " has no job for: " in problem:
        return True
    _head, sep, rest = problem.partition(": ")
    if not sep or not rest:
        return False
    return all(item.endswith("=in_progress/None")
               for item in rest.split(", "))


def cmd_promote_check(args):
    version = (getattr(args, "version", None) or carriers()["pyproject.toml"] or "").lstrip("v")
    # The first placement of v4.1.44.0 (2026-12-06) was placed at
    # 23:58 while the gate build on its commit was still running:
    # this check read the pending suites, refused, and published
    # nothing -- the safe answer, but the release then waited for a
    # person to re-run the tag build by hand after the gate went
    # green. A refusal that names only unconcluded jobs is waited
    # out now, re-reading the gate build until its jobs conclude or
    # the wait runs out; every other refusal is final at once.
    # The deadline check is >=, not >: with a zero wait the
    # deadline is the starting instant, and a clock tick coarse
    # enough to leave monotonic still equal to it (the Windows
    # tick is about 15.6 milliseconds) would otherwise sleep
    # and read a second time, which run 47658682614 showed.
    deadline = time.monotonic() + PROMOTE_WAIT_MINUTES * 60
    while True:
        problem = promote_problem(args.run, args.sha, version=version)
        if problem is None or not promote_problem_waitable(problem):
            break
        if time.monotonic() >= deadline:
            break
        _say("promote-check: %s; waiting for the gate build "
             "(re-reading every %d seconds, up to %d minutes)"
             % (problem, PROMOTE_POLL_SECONDS, PROMOTE_WAIT_MINUTES))
        time.sleep(PROMOTE_POLL_SECONDS)
    if problem:
        _say("::error title=promotion::%s" % problem)
        return 1
    _say("run %s is a build of %s with every gate job green; promoting its artifacts"
         % (args.run, args.sha[:12]))
    return 0


# ----------------------------------------------------------------
# the release check (no published release stands on the tag)
# ----------------------------------------------------------------

def published_release_problem(tag):
    """Why the tag build must not publish a release on `tag`, or
    None when it may.

    The pipeline's shape is draft-first: a draft release is made
    on the tag before the tag build runs, the assets that are not
    the pipeline's own (the paper files) are placed in it, and the
    release job's publish step finalizes that draft. A published
    release already standing on the tag is another shape entirely
    -- a hand publish ahead of the pipeline -- and a published
    release is immutable: the finalize is refused with 422
    ("tag_name was used by an immutable release") not once but
    for as long as the tag stands, however the standing release
    is deleted after, and the tag stands burned with no pipeline
    release ever to stand on it. v4.1.51.9 burned that way on
    2027-01-01: hand-published at 23:52Z, its pipeline draft of
    the full set could never be published on the tag, and the
    mirrors the release job feeds never landed. The check
    refuses here, by name, before any of the publish work; the
    remedy is a new version, never a publish over the standing
    release.

    A draft on the tag is the pipeline's own shape and passes;
    no release at all passes (the publish step then makes the
    release itself, the hand-placed tag's full build). A record
    that cannot be read is a refusal, never a pass.
    """
    tag = tag if tag.startswith("v") else "v" + tag
    rel = api("/releases/tags/%s" % tag)
    if isinstance(rel, dict) and "draft" in rel:
        found = rel
    else:
        # A missing release reads two ways through the two
        # transports -- a 404's message body through curl, a
        # failed call through gh -- so the listing settles which
        # it was: the newest hundred releases, a release on this
        # tag among them when one stands, since a release placed
        # on a tag being built was placed within this cycle, at
        # the head of the list.
        rels = api("/releases?per_page=100")
        if not isinstance(rels, list):
            return ("the releases cannot be read, so whether a published "
                    "release stands on %s cannot be told" % tag)
        found = next((r for r in rels
                      if isinstance(r, dict) and r.get("tag_name") == tag), None)
    if found is None or found.get("draft"):
        return None
    return ("a published release already stands on %s (release %s, published %s): "
            "a published release is immutable, and the publish step's finalize "
            "would be refused by GitHub (422: tag_name was used by an immutable "
            "release) for as long as the tag stands -- the v4.1.51.9 burn. The "
            "pipeline publishes into a draft made first; the remedy is a new "
            "version, not a publish over this release"
            % (tag, found.get("id"), found.get("published_at")))


def cmd_release_check(args):
    tag = args.tag if args.tag.startswith("v") else "v" + args.tag
    problem = published_release_problem(tag)
    if problem:
        _say("::error title=release::%s" % problem)
        return 1
    _say("no published release stands on %s; the release job may publish" % tag)
    return 0


# ----------------------------------------------------------------
# the clock
# ----------------------------------------------------------------

def _ts(text):
    """A GitHub timestamp as an aware datetime, or None."""
    if not text:
        return None
    try:
        return datetime.datetime.fromisoformat(text.replace("Z", "+00:00"))
    except ValueError:
        return None


def cycle_clock(version, since=None):
    """The timeline of one release cycle, read from the hosted record.

    A list of (label, datetime-or-None) in the order the steps
    happen: the release commit, its build's start, the gate green
    (the last gate job done), each cut-release dispatch on the
    commit with its verdict, the tag, the tag build's start, the
    release job, each publish job, and the release's publish time.
    `since` (an ISO time) is the moment the cycle was asked for and
    heads the list when given. Rows the record does not have carry
    None, so a cycle still in flight reads as far as it has gone.
    """
    rows = []
    if since:
        rows.append(("asked for", _ts(since)))
    ref = api("/git/ref/tags/v%s" % version) or {}
    obj = ref.get("object") or {}
    tag_time = None
    sha = obj.get("sha")
    if obj.get("type") == "tag" and sha:
        tag = api("/git/tags/%s" % sha) or {}
        tag_time = _ts((tag.get("tagger") or {}).get("date"))
        sha = (tag.get("object") or {}).get("sha")
    if not sha:
        # No tag yet: the newest build whose head commit carries the
        # release prefix for this version.
        d = api("/actions/workflows/build.yml/runs?branch=main&per_page=50") or {}
        for r in d.get("workflow_runs", []):
            if (r.get("display_title") or "").startswith("release: %s" % version):
                sha = r["head_sha"]
                break
    if not sha:
        return rows + [("release commit", None)]
    commit = api("/commits/%s" % sha) or {}
    commit_time = _ts(((commit.get("commit") or {}).get("committer") or {}).get("date"))
    rows.append(("release commit %s" % sha[:8], commit_time))
    # The tag build shares the sha; the gate's build is main's.
    runs = [r for r in build_runs(sha) if r.get("head_branch") == "main"] or build_runs(sha)
    if runs:
        run = runs[0]
        rows.append(("build %s started" % run["id"], _ts(run.get("run_started_at") or run.get("created_at"))))
        jobs = run_jobs(run["id"])
        # The legs' row is the gate every cut reads; the suites' row
        # follows when the cut gate's rule names them for this
        # release (a core change since the previous release). A leg
        # parked at the conductor's word is no part of the row: its
        # skip concludes at once and would pose as a leg finishing.
        legs = sorted(set(cut_gate.LEGS) - cut_gate.parked_legs())
        done = [_ts(jobs[n].get("completed_at")) for n in legs if n in jobs and jobs[n].get("completed_at")]
        if len(done) == len(legs):
            rows.append(("gate green (%d legs)" % len(legs), max(done)))
        else:
            rows.append(("gate green", None))
        need = gate_jobs(sha, version)
        suites = [j for n in sorted(need - set(legs)) for j in cut_gate.match(n, jobs)]
        if suites:
            done = [_ts(j.get("completed_at")) for j in suites if j.get("completed_at")]
            label = "suites %s" % ", ".join("%s=%s" % (j.get("name"), j.get("conclusion") or j.get("status")) for j in suites)
            rows.append((label, max(done) if len(done) == len(suites) else None))
        if run.get("status") == "completed":
            rows.append(("build %s whole: %s" % (run["id"], run.get("conclusion")), _ts(run.get("updated_at"))))
    else:
        rows.append(("build started", None))
    # A dispatch names the sha in its inputs, which the runs API does
    # not show; the cycle's dispatches are the ones between the
    # release commit and the tag (or now, while the tag is owed).
    d = api("/actions/workflows/cut-release.yml/runs?per_page=30") or {}
    cuts = []
    for r in d.get("workflow_runs", []):
        when = _ts(r.get("created_at"))
        if when is None or (commit_time and when < commit_time):
            continue
        if tag_time and when > tag_time + datetime.timedelta(minutes=1):
            continue
        cuts.append(r)
    for r in sorted(cuts, key=lambda r: r["id"]):
        verdict = r.get("conclusion") or r.get("status")
        step = failed_step(r["id"]) if verdict == "failure" else ""
        rows.append(("cut-release %s: %s%s" % (r["id"], verdict, " at '%s'" % step if step else ""),
                     _ts(r.get("created_at"))))
    rows.append(("tag v%s%s" % (version, "" if tag_time or not obj else " (lightweight)"), tag_time))
    d = api("/actions/workflows/build.yml/runs?branch=v%s&per_page=5" % version) or {}
    tag_runs = d.get("workflow_runs", [])
    tag_runs = [r for r in tag_runs if r.get("conclusion") != "cancelled"] or tag_runs
    if tag_runs:
        tr = tag_runs[0]
        rows.append(("tag build %s started" % tr["id"], _ts(tr.get("run_started_at") or tr.get("created_at"))))
        jobs = run_jobs(tr["id"])
        for name in ("release", "pypi-publish", "pypi-publish-executa", "sourceforge", "gitlab"):
            j = jobs.get(name) or {}
            state = j.get("conclusion") or j.get("status") or (
                "pending" if tr.get("status") != "completed" else "absent")
            rows.append(("%s: %s" % (name, state), _ts(j.get("completed_at"))))
    else:
        rows.append(("tag build started", None))
    rel = api("/releases/tags/v%s" % version) or {}
    rows.append(("release published (%d assets)" % len(rel.get("assets", [])), _ts(rel.get("published_at"))))
    return rows


def clock_report(rows):
    """The timeline as text: each row's time, the minutes since the
    row before it, and the minutes since the first row."""
    out = []
    timed = sorted((r for r in rows if r[1] is not None), key=lambda r: r[1])
    first = None
    prev = None
    for label, when in timed:
        if first is None:
            first = when
        since_first = (when - first).total_seconds() / 60
        step = "" if prev is None else "%+.1f" % ((when - prev).total_seconds() / 60)
        out.append("%-52s %s  %6s  %6.1f min" % (label, when.strftime("%H:%M:%SZ"), step, since_first))
        prev = when
    for label, when in rows:
        if when is None:
            out.append("%-52s --" % label)
    return "\n".join(out)


def cmd_measure(args):
    if args.check:
        behind = core_drift()
        if not reference_deflate():
            _say("the as-assembled zip figure is not read here: this machine's "
                 "deflate is %s, not the reference zlib" % deflate_name())
        if not behind:
            _say("the core's recorded figures stand with the tree")
            return 0
        for line in behind:
            _say("behind the tree: " + line)
        raise RuntimeError("the core's recorded figures are behind the tree; "
                           "`python3 runner/tools/release_train.py measure` "
                           "re-records them, to commit with the landing")
    parts = record_core_measure()
    proc = subprocess.run([sys.executable, os.path.join(ROOT, "runner/tools/refresh_figures.py"), "--write"],
                          cwd=ROOT, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError("refresh_figures --write failed:\n" + proc.stdout + proc.stderr)
    _say("re-measured: " + ", ".join("%s %d" % (k, v) for k, v in sorted(parts.items())))
    out = local_guards()
    if out:
        raise RuntimeError("the local guards are red over the re-measure:\n" + out[-3000:])
    _say("the core measure and the figures are re-recorded in the working tree; commit them with the landing")
    return 0


def cmd_clock(args):
    version = (args.version or carriers()["pyproject.toml"]).lstrip("v")
    rows = cycle_clock(version, args.since)
    _say("the %s cycle, from the hosted record:" % version)
    _say(clock_report(rows))
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("status")
    for name in ("prepare", "run"):
        p = sub.add_parser(name)
        p.add_argument("--note", action="append", default=[], help="a changelog line (repeatable)")
        p.add_argument("--subject", default=None, help="the release commit's subject after the version")
        p.add_argument("--trailer", action="append", default=[], help="a commit trailer line (repeatable)")
        p.add_argument("--limit", type=int, default=60, help="minutes to wait for a build")
        p.add_argument("--no-retry", action="store_true",
                       help="run: do not prepare the next version and cut again when "
                            "main moved past the release commit before the cut")
    p = sub.add_parser("cut")
    p.add_argument("--sha", default=None)
    p.add_argument("--limit", type=int, default=60)
    p.add_argument("--watch", action="store_true",
                   help="the tag is already placed: skip the gate and the "
                        "dispatch, wait for the tag build and read the mirrors")
    p.add_argument("--version", default=None,
                   help="with --watch: the version to watch (default: the carriers', "
                        "which a prepared next release has already moved past)")
    p = sub.add_parser("promote-check",
                       help="the tag build's reading of the gate build it promotes")
    p.add_argument("--run", required=True, help="the build run id to promote")
    p.add_argument("--sha", required=True, help="the tag's commit (full sha)")
    p.add_argument("--version", default=None,
                   help="the version being released (default: the carriers')")
    p = sub.add_parser("release-check",
                       help="the release job's draft-first reading: refuse when a "
                            "published release already stands on the tag")
    p.add_argument("--tag", required=True, help="the tag the release job would publish on")
    p = sub.add_parser("measure", help="re-record the core measure and the figures over the tree (prepare's re-measure, alone)")
    p.add_argument("--check", action="store_true",
                   help="write nothing: say which recorded core figures the tree "
                        "has moved past, and exit 1 when any has (the pre-push "
                        "guard's core check)")
    p = sub.add_parser("clock", help="one cycle's timeline from the hosted record")
    p.add_argument("--version", default=None, help="the version (default: the carriers')")
    p.add_argument("--since", default=None, help="when the cycle was asked for (ISO time), as the first row")
    args = ap.parse_args(argv)
    try:
        if args.cmd == "status":
            return cmd_status(args)
        if args.cmd == "clock":
            return cmd_clock(args)
        if args.cmd == "measure":
            return cmd_measure(args)
        if args.cmd == "promote-check":
            return cmd_promote_check(args)
        if args.cmd == "release-check":
            return cmd_release_check(args)
        if args.cmd == "prepare":
            if not args.note:
                ap.error("prepare needs at least one --note")
            cmd_prepare(args)
            return 0
        if args.cmd == "cut":
            return cmd_cut(args)
        if args.cmd == "run":
            if not args.note:
                ap.error("run needs at least one --note")
            return cmd_run(args)
    except RuntimeError as exc:
        print("release train: %s" % exc, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
