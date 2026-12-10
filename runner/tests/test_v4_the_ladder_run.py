#!/usr/bin/env python3
"""Version 4 on a ladder: a fault found by the proof becomes a
technique of the proof.

docs/infrastructure-documents/proofs/v4-the-ladder.md takes the
technique from finding F14. Sizes stand on the Fibonacci series
from 0. Each step is the 2 steps before it, joined, and each
step has 3 kinds of data: what the constraints decide with
nothing run (the data before), what the 2 steps before it
forecast (the data ahead), and what the run shows from inside
(the data inside). This module holds the ladder and runs it in
6 places:

  the series      31 steps to the cap, and the ratio that reads
                  the law a quantity follows
  the operations  M joined by rule, the 14 kinds of row, and the
                  real bash with its trace of which commands ran
  the bars        the shell's 2 bars, met by rule
  the gate        every text a sender controls, timed and counted
                  at each step, and finding F14 found again by
                  the ladder with nobody pointing at it
  finding F15     3 shapes of a mail that the gate had no answer
                  for, met by the ladder in front of the
                  signature: the gate now refuses them, marked
  the fuzzers     the readers the fuzz driver holds, climbed from
                  their own seeds past the driver's ceiling of
                  16,384 bytes

The machine M, the atoms and the harnesses are the first rung's
(test_v4_at_a_bound.py) and the limit's (test_v4_at_a_limit.py).
The whole measure is on the page.
"""
import collections
import contextlib
import copy
import email
import io
import itertools
import os
import statistics
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(
    os.path.abspath(__file__))))
if ROOT not in sys.path:
    sys.path.insert(0, ROOT)

from runner import runner as RUNNER  # noqa: E402
from runner.oracle import opinion as OPINION  # noqa: E402
from runner.tests import test_v4_at_a_bound as RUNG  # noqa: E402
from runner.tests import test_v4_at_a_limit as LIMIT  # noqa: E402
from runner.tests import test_v4_before_the_mac as PRE  # noqa: E402
from runner.tests import test_v4_bindings as BIND  # noqa: E402
from runner.tests import test_proof_conformance as DOOR  # noqa: E402
from runner.tests import test_v4_models as MODELS  # noqa: E402

PAGE = os.path.join(MODELS.PROOFS, "v4-the-ladder.md")
ATOMS = RUNG.ATOMS
JOINERS = RUNG.JOINERS
AND, OR, SEMI, PIPE = JOINERS
CAP = LIMIT.CAP
JOB_DOOR = LIMIT.JOB_DOOR
GOLDEN = (1 + 5 ** 0.5) / 2
POSIX = os.name != "nt"
LINUX = sys.platform.startswith("linux")


# ---- The series

def series(top):
    """0, 1, 1, 2, 3, 5 and on, up to the first number over
    `top`."""
    steps = [0, 1]
    while steps[-1] <= top:
        steps.append(steps[-1] + steps[-2])
    return steps


def ratio_for(power):
    """Where the ratio of a step's value to the sum of the 2
    values before settles, for a quantity that grows as the
    size to the power `power`."""
    return 1 / (GOLDEN ** -power + GOLDEN ** (-2 * power))


def ratios(values):
    """Each step's value over the sum of the 2 before it."""
    return [values[at] / (values[at - 1] + values[at - 2])
            for at in range(2, len(values))
            if values[at - 1] + values[at - 2]]


def differences(values):
    """Each step's value, less the 2 values before it. For a
    quantity that is so much for each character and a fixed
    amount besides, this is the same number at every step."""
    return [values[at] - values[at - 1] - values[at - 2]
            for at in range(2, len(values))]


def ratios_apart(values, apart=3):
    """Each step's value over the value `apart` steps before
    it. Every third number of the series is even, so 3 steps
    apart the series keeps its parity, and a quantity with 1
    law for an even size and another for an odd size is read
    inside each of its 2 classes."""
    return [values[at] / values[at - apart]
            for at in range(apart, len(values)) if values[at - apart]]


# ---- M joined by rule

STATES = [(0, True), (1, True), (0, False), (1, False)]
WAYS_IN = [(status, running, joiner)
           for status, running in STATES for joiner in JOINERS]


def table_of_atom(atom, table):
    """What 1 atom does to what follows it. For each state M
    may be in and each joiner that may stand in front of the
    atom: what becomes of the output in hand ("emit" or
    "drop"), what is printed, the status, whether the pipeline
    in hand runs, the output in hand after, and the atoms that
    ran."""
    printed, status = table[atom]
    ran = collections.Counter({atom: 1})
    idle = collections.Counter()
    made = {}
    for was, running, joiner in WAYS_IN:
        if joiner == SEMI:
            made[(was, running, joiner)] = (
                "emit", "", status, True, printed, ran)
        elif joiner == PIPE:
            if running:
                # The command in front of a pipe is read by
                # nobody: its output is dropped.
                made[(was, running, joiner)] = (
                    "drop", "", status, True, printed, ran)
            else:
                made[(was, running, joiner)] = (
                    "emit", "", was, False, "", idle)
        elif (was == 0) == (joiner == AND):
            made[(was, running, joiner)] = (
                "emit", "", status, True, printed, ran)
        else:
            made[(was, running, joiner)] = (
                "emit", "", was, False, "", idle)
    return made


def join(first, joiner, second):
    """The table of `first joiner second`, from the 2 tables
    and nothing else: no walk through either row."""
    made = {}
    for way in WAYS_IN:
        _mode1, out1, status1, running1, hand1, ran1 = first[way]
        mode2, out2, status2, running2, hand2, ran2 = second[
            (status1, running1, joiner)]
        made[way] = (first[way][0],
                     out1 + (hand1 if mode2 == "emit" else "") + out2,
                     status2, running2, hand2, ran1 + ran2)
    return made


def result_of(row_table):
    """A row as a whole script: (output, status, atoms that
    ran)."""
    _mode, printed, status, _running, hand, ran = row_table[
        (0, True, SEMI)]
    return printed + hand, status, ran


def kind_of(row_table):
    """The part of a row's table that M's state sees: for each
    of the 16 ways in, the state the row leaves."""
    return tuple((row_table[way][2], row_table[way][3]) for way in WAYS_IN)


def table_of_row(atoms, joiners, table):
    made = table_of_atom(atoms[0], table)
    for joiner, atom in zip(joiners, atoms[1:]):
        made = join(made, joiner, table_of_atom(atom, table))
    return made


def walk(atoms, joiners, table):
    """M's walk through a row, with the atoms that ran:
    (output, status, ran)."""
    ran = collections.Counter({atoms[0]: 1})
    hand, status = table[atoms[0]]
    running, out = True, []
    for joiner, atom in zip(joiners, atoms[1:]):
        printed, after = table[atom]
        if joiner == SEMI:
            out.append(hand)
            hand, status, running = printed, after, True
            ran[atom] += 1
        elif joiner == PIPE:
            if running:
                hand, status = printed, after
                ran[atom] += 1
        else:
            out.append(hand)
            if (status == 0) == (joiner == AND):
                hand, status, running = printed, after, True
                ran[atom] += 1
            else:
                hand, running = "", False
    out.append(hand)
    return "".join(out), status, ran


WAYS_TO_JOIN = list(JOINERS) + ["in turn"]


def joiner_at(way, step):
    """The joiner between the 2 parts at a step: 1 joiner at
    every step, or the 4 in turn."""
    return JOINERS[step % 4] if way == "in turn" else way


def family(first, second, way, top, table):
    """A family of rows on the series. Step 1 is the atom
    `first` and step 2 is the atom `second`. Each later step
    is the step before, a joiner, and the step before that.
    Yields (step, atoms, joiners, the row's table)."""
    rows = {1: ((first,), ()), 2: ((second,), ())}
    tables = {1: table_of_atom(first, table),
              2: table_of_atom(second, table)}
    yield 1, rows[1][0], rows[1][1], tables[1]
    yield 2, rows[2][0], rows[2][1], tables[2]
    for step in range(3, top + 1):
        joiner = joiner_at(way, step)
        rows[step] = (rows[step - 1][0] + rows[step - 2][0],
                      rows[step - 1][1] + (joiner,) + rows[step - 2][1])
        tables[step] = join(tables[step - 1], joiner, tables[step - 2])
        yield step, rows[step][0], rows[step][1], tables[step]
        del rows[step - 2], tables[step - 2]


def kinds(table):
    """Every kind a row can be by what it does to M's state:
    the 22 atoms, closed under joining. {kind: a shortest row
    of that kind}."""
    found = {}
    for atom in ATOMS:
        found.setdefault(kind_of(table_of_atom(atom, table)),
                         ((atom,), ()))
    grew = True
    while grew:
        grew = False
        for left, right in itertools.product(list(found.values()),
                                             repeat=2):
            for joiner in JOINERS:
                made = kind_of(join(table_of_row(left[0], left[1], table),
                                    joiner,
                                    table_of_row(right[0], right[1], table)))
                if made not in found:
                    found[made] = (left[0] + right[0],
                                   left[1] + (joiner,) + right[1])
                    grew = True
    return found


# ---- The real shell, with its trace: the data inside

def traced(scripts, cwd):
    """Run every script in 1 bash process, each in a subshell
    of its own with the trace on: [(output, status, the
    trace's lines counted)], in the order given."""
    lines = []
    for index, script in enumerate(scripts):
        lines.append(
            "printf '\\036%%d\\037' %d; printf '\\036%%d\\037' %d >&2; "
            "( set -x; %s ); printf '\\035%%d\\034' $?\n"
            % (index, index, script))
    path = os.path.join(cwd, "..", "driver.sh")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.writelines(lines)
    done = subprocess.run(RUNG.BASH + [path], cwd=cwd, env=RUNG.ENV,
                          stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if done.returncode != 0:
        raise AssertionError(done.stderr[-300:])
    outputs, traces = {}, {}
    for part in done.stdout.decode("utf-8").split("\036")[1:]:
        index, rest = part.split("\037", 1)
        body, tail = rest.rsplit("\035", 1)
        outputs[int(index)] = (body, int(tail.rstrip("\034")))
    for part in done.stderr.decode("utf-8").split("\036")[1:]:
        index, rest = part.split("\037", 1)
        traces[int(index)] = collections.Counter(
            line for line in rest.split("\n") if line)
    return [(outputs[index][0], outputs[index][1],
             traces.get(index, collections.Counter()))
            for index in range(len(scripts))]


def trace_ahead(ran, signatures):
    """The trace forecast for a row: the trace of each atom
    that M says runs, as the shell showed it alone."""
    total = collections.Counter()
    for atom, times in ran.items():
        for line, count in signatures[atom].items():
            total[line] += times * count
    return total


# ---- The data before, for a row in the shell

PIPE_HELD, PIPE_OVER = 3330, 3333
LIST_HELD, LIST_OVER = 26000, 26210


def before_the_shell(joiners):
    """What the 2 bars of v4-at-a-limit.md decide about a row
    with nothing run, on the bash and the stack that page
    names: "M's result", "refused", "ended", or "at a bar"."""
    longest = run = 1
    for joiner in joiners:
        run = run + 1 if joiner == PIPE else 1
        longest = max(longest, run)
    entries = 1 + sum(1 for joiner in joiners if joiner != PIPE)
    if longest > PIPE_OVER:
        return "refused"
    if entries > LIST_OVER:
        return "ended"
    if longest > PIPE_HELD or entries > LIST_HELD:
        return "at a bar"
    return "M's result"


# ---- The gate on the ladder

def words(first, second, top):
    """(step, text): the empty text, the 2 units, then each
    text is the 2 texts before it, joined."""
    yield 0, ""
    yield 1, first
    yield 2, second
    older, newer = first, second
    for step in range(3, top + 1):
        older, newer = newer, newer + older
        yield step, newer


PLACES = ("script", "subject, a word in it", "subject, in front",
          "subject, behind", "sender", "note above", "note below")


def mail(place, text, payload, job_id, turned=False):
    """The mail that carries `text` in 1 place a sender
    controls. `turned` turns 1 digit of the signature, so the
    message fails there and all of its work is in front of
    it."""
    def head(subject, sender):
        return ("Subject: %s\r\nFrom: %s\r\nMIME-Version: 1.0\r\n"
                "Content-Type: text/plain; charset=utf-8\r\n"
                "Content-Transfer-Encoding: 8bit\r\n\r\n"
                % (subject, sender)).encode("utf-8", "surrogatepass")
    plain = "[HOMING-PIGEON] job %s" % job_id
    job = copy.deepcopy(payload)
    if place == "script":
        job["script"] = text
    signed = BIND._signed(job)
    body = (PRE._turned(signed) if turned else signed).encode(
        "utf-8", "surrogatepass")
    note = text.encode("utf-8", "surrogatepass")
    if place == "script":
        return head(plain, "si@example.com") + body
    if place == "subject, a word in it":
        return head("[HOMING-PIGEON] %s job %s" % (text, job_id),
                    "si@example.com") + body
    if place == "subject, in front":
        return head("%s %s" % (text, plain), "si@example.com") + body
    if place == "subject, behind":
        return head("%s %s" % (plain, text), "si@example.com") + body
    if place == "sender":
        return head(plain, text + "@example.com") + body
    if place == "note above":
        return head(plain, "si@example.com") + note + b"\n" + body
    if place == "note below":
        return head(plain, "si@example.com") + body + b"\n" + note
    raise KeyError(place)


def before_the_gate(place, text, raw):
    """What the 2 doors decide about a mail with nothing run."""
    if len(raw) > JOB_DOOR:
        return "over the job door"
    if place == "script" \
            and len(text.encode("utf-8", "surrogatepass")) > CAP:
        return "over the size door"
    return "under both doors"


def inside_the_gate(raw, repeats=3):
    """1 arrival at the real gate, with the execution a stub:
    (the wall seconds, the process CPU seconds, the gate's own
    counts, whether the job ran). Each clock keeps its own best
    of the repeats. The wall clock counts waiting as well as
    work, so its best is the repeat that waited least; the CPU
    clock counts only the time this process spent running, so
    its best is the repeat that did the least work, and the
    counts are the same at every repeat."""
    best_wall = None
    best_cpu = None
    out = None
    for _repeat in range(repeats):
        with tempfile.TemporaryDirectory() as folder:
            began = time.perf_counter()
            cpu_began = time.process_time()
            out = PRE.arrive(raw, folder)
            took = time.perf_counter() - began
            cpu = time.process_time() - cpu_began
        if best_wall is None or took < best_wall:
            best_wall = took
        if best_cpu is None or cpu < best_cpu:
            best_cpu = cpu
    counts = {"parsed": out.count.parsed, "hashed": out.count.hashed,
              "macs": out.count.macs,
              "logged": sum(len(note) for note in out.notes),
              "lines": len(out.notes)}
    return best_wall, best_cpu, counts, len(out.executed) == 1


def aggregated_cpu(run_once, floor_cpu=0.25, max_repeats=512):
    """The process CPU seconds of one run of `run_once`, read
    in a way a coarse clock cannot spoil. The runs repeat in
    batches under one pair of clock readings: a batch runs,
    and while the batch's whole CPU time stands under
    `floor_cpu` the batch doubles, up to `max_repeats` runs in
    one batch. The figure returned is the batch's CPU time
    divided by its count of runs. A clock whose readings land
    on a grid can misread the batch's total by about one tick
    of the grid, however many runs the batch holds, where the
    same clock misreads one run by about one tick of a figure
    that may itself be only a few ticks. The supposition and
    the measurement that settled this stand in
    docs/infrastructure-documents/project/ladder-cpu-quantization-supposition-2026-12-02.md."""
    repeats = 1
    while True:
        cpu_began = time.process_time()
        for _run in range(repeats):
            run_once()
        cpu = time.process_time() - cpu_began
        if cpu >= floor_cpu or repeats >= max_repeats:
            return cpu / repeats
        repeats = min(repeats * 2, max_repeats)


def one_gate_arrival(raw):
    """One arrival at the real gate, with the execution a
    stub, untimed: the run that gate_cpu_aggregated times."""
    with tempfile.TemporaryDirectory() as folder:
        return PRE.arrive(raw, folder)


def gate_cpu_aggregated(raw, floor_cpu=0.25, max_repeats=512):
    """The process CPU seconds of one arrival of `raw` at the
    gate, aggregated over repeated arrivals so a quantized
    CPU clock cannot move the figure by a tick of itself."""
    return aggregated_cpu(lambda: one_gate_arrival(raw),
                          floor_cpu=floor_cpu,
                          max_repeats=max_repeats)


def interleaved_cpu(run_onces, floor_cpu=3.0, max_repeats=2048,
                    chunk=32):
    """The process CPU seconds of one run of each of
    `run_onces` (a dict of name to run_once), measured
    interleaved: the runs proceed in round robin chunks of
    `chunk` runs per figure, each chunk timed on its own, and
    the figures run in lockstep until every figure's
    accumulated CPU reaches `floor_cpu` or its count reaches
    `max_repeats`: a figure that reaches the floor early
    keeps running beside its neighbours, so no stretch of
    the measurement window belongs to one figure alone. The
    figures returned are each figure's accumulated CPU
    divided by its count. Interleaving is the point: figures
    that will be subtracted from one another pass through the
    same machine conditions in the same minutes, so drift
    between separate monolithic batches (frequency scaling,
    scheduling, garbage collection on a hosted runner) cannot
    land on one figure and not its neighbour. That is how
    the fixed steps test failed on the macOS runner on
    2026-12-03 in run 47274630248: the small figures were read
    once each in monolithic batches, the plain net growth
    read 2.98 against the old net growth of about 2.59, and
    the shared poisoned figures failed the cross step product
    in all three rounds at once. The supposition and the
    measurement that settled this stand in
    docs/infrastructure-documents/project/build-watch-ladder-interleaved-supposition-2026-12-03.md."""
    totals = {name: 0.0 for name in run_onces}
    counts = {name: 0 for name in run_onces}
    while True:
        for name, run_once in run_onces.items():
            if counts[name] >= max_repeats:
                continue
            runs = min(chunk, max_repeats - counts[name])
            cpu_began = time.process_time()
            for _run in range(runs):
                run_once()
            totals[name] += time.process_time() - cpu_began
            counts[name] += runs
        if all(totals[name] >= floor_cpu or counts[name] >= max_repeats
               for name in run_onces):
            return {name: totals[name] / counts[name]
                    for name in run_onces}


def gate_ladder(place, first, second, top, payload, job_id,
                turned=False, budget=2.0, clock="wall"):
    """Climb 1 family through the gate. At each step: the data
    before (the doors), the data ahead (the 2 times before it,
    added), and the data inside (the time and the counts). The
    climb stops when a step takes more than `budget` seconds,
    or when the data ahead says the next one will. The seconds
    are read on `clock`: the wall clock by default, whose
    seconds count waiting as well as work, or the process CPU
    clock, whose seconds count only the work. A row's inside
    figure and its ratio are on the climb's clock; its wall
    and cpu figures are always the 2 clocks themselves."""
    rows, times, cpus = [], {}, {}
    for step, text in words(first, second, top):
        raw = mail(place, text, payload, job_id, turned)
        size = len(text.encode("utf-8", "surrogatepass"))
        ahead = times[step - 1] + times[step - 2] if step >= 3 else None
        cpu_ahead = cpus[step - 1] + cpus[step - 2] \
            if step >= 3 else None
        wall, cpu, counts, ran = inside_the_gate(
            raw, 3 if size < 60000 else (2 if size < 400000 else 1))
        took = cpu if clock == "cpu" else wall
        times[step] = took
        cpus[step] = cpu
        rows.append({"step": step, "size": size, "mail": len(raw),
                     "before": before_the_gate(place, text, raw),
                     "ahead": ahead, "inside": took, "cpu": cpu,
                     "wall": wall,
                     "ratio": took / ahead if ahead else None,
                     "cpu_ratio": cpu / cpu_ahead if cpu_ahead else None,
                     "counts": counts, "ran": ran, "stopped": ""})
        if took > budget:
            rows[-1]["stopped"] = "over the budget"
            break
        if ahead and step < top and max(took / ahead, 1.0) \
                * (took + times[step - 1]) > budget * 1.5:
            rows[-1]["stopped"] = "the next step is forecast over the budget"
            break
    return rows


def reading_rows_aggregated(place, first, second, rows, payload,
                            job_id, floor_cpu=0.25, back=10):
    """The rows of a CPU clock climb with the cpu figures
    reading_cpu will consume re-read aggregated, in place.
    reading_cpu keeps the last up to 5 cpu ratios of a climb,
    so the last `back` steps, and the 2 steps before them
    that their ratios divide by, have their cpu figures
    re-read with gate_cpu_aggregated at `floor_cpu`, and the
    cpu ratios of the last `back` steps are recomputed from
    those figures: every ratio the reading can keep is then
    a ratio of batch averaged figures, whose grid error on a
    quantized clock is about one tick per batch instead of
    one tick per few tick step. The steps before that window
    keep their single arrival figures; the reading never
    reaches them. Only a climb read on the CPU clock may be
    re-read this way, because a re-read row's inside figure
    is its cpu figure. Aggregating every step of a climb was
    measured first and rejected on cost: the current
    patterns' climb alone took 69.1 seconds aggregated end
    to end on this machine, most of it the small early steps
    running their batches up to the repeat cap, where the
    steps the reading consumes are the large last ones and
    aggregate in a few repeats each. The supposition and the
    measurement stand in
    docs/infrastructure-documents/project/build-watch-ladder-aggregated-reading-supposition-2026-12-09.md."""
    if len(rows) < 3:
        return rows
    texts = {step: text for step, text
             in words(first, second, rows[-1]["step"])}
    cpus = {row["step"]: row["cpu"] for row in rows}
    start = max(0, len(rows) - back - 2)
    for row in rows[start:]:
        raw = mail(place, texts[row["step"]], payload, job_id)
        row["cpu"] = gate_cpu_aggregated(raw, floor_cpu=floor_cpu)
        row["inside"] = row["cpu"]
        cpus[row["step"]] = row["cpu"]
    for row in rows[start + 2:]:
        step = row["step"]
        if step >= 3 and step - 1 in cpus and step - 2 in cpus:
            ahead = cpus[step - 1] + cpus[step - 2]
            row["cpu_ratio"] = row["cpu"] / ahead if ahead else None
    return rows


SHAPES = ("colons in the sender", "comments nested in the sender",
          "parts nested")


def shaped(shape, count, body, job_id):
    """A mail with 1 of the 3 shapes of finding F15, `count`
    levels deep, around a body."""
    subject = "Subject: [HOMING-PIGEON] job %s\r\n" % job_id
    text = ("Content-Type: text/plain; charset=utf-8\r\n"
            "Content-Transfer-Encoding: 8bit\r\n\r\n" + body)
    if shape == "colons in the sender":
        sender = ":" * count + "@example.com"
    elif shape == "comments nested in the sender":
        sender = "(" * count + ")" * count + " si@example.com"
    else:
        sender = "si@example.com"
        for level in range(count):
            text = ('Content-Type: multipart/mixed; boundary="b%d"\r\n'
                    "\r\n--b%d\r\n%s\r\n--b%d--\r\n"
                    % (level, level, text, level))
    return (subject + "From: %s\r\nMIME-Version: 1.0\r\n" % sender
            + text).encode("utf-8")


class Mailbox:
    """A mailbox that keeps the seen mark and counts how often
    each mail is fetched, for whole polls."""

    def __init__(self, raws):
        self.raws = list(raws)
        self.seen = set()
        self.fetched = [0] * len(self.raws)

    def search(self, *_args):
        unseen = [str(at + 1).encode() for at in range(len(self.raws))
                  if at not in self.seen]
        return "OK", [b" ".join(unseen)]

    def fetch(self, number, _what):
        self.fetched[int(number) - 1] += 1
        return "OK", [(None, self.raws[int(number) - 1])]

    def store(self, number, *_args):
        self.seen.add(int(number) - 1)
        return "OK", None

    def expunge(self):
        return "OK", None

    def logout(self):
        return "OK", None


class _Once:
    workers = 1
    once = True
    dry_run = False
    verbose = False
    no_send = True
    inspect = False
    oracle = False
    pdb = False


def polls(raws, count):
    """Whole polls over a mailbox: (the mailbox, the jobs that
    ran, the log's lines)."""
    box, ran, notes = Mailbox(raws), [], []

    def execute(_cfg, job, _base):
        ran.append(job.get("job_id"))
        return dict(DOOR._OK_RESULT)

    with tempfile.TemporaryDirectory() as folder:
        cfg = {"mailbox_user": "t@example.com", "base_dir": folder,
               "oracle_opinion_mode": "off"}
        cfg.update(BIND.KEYS)
        RUNNER._set_allow_cleartext_jobs(True)
        try:
            with mock.patch.object(RUNNER, "execute_job", execute), \
                    mock.patch.object(RUNNER, "send_mail",
                                      lambda *_a, **_k: None), \
                    mock.patch.object(
                        RUNNER, "log",
                        lambda msg, level="INFO": notes.append(msg)), \
                    contextlib.redirect_stdout(io.StringIO()):
                seen = {}
                for _poll in range(count):
                    RUNNER.poll_once(cfg, folder, seen,
                                     os.path.join(folder, "seen.json"),
                                     imap=box, smtp=DOOR._SMTP2(),
                                     opts=_Once())
        finally:
            RUNNER._set_allow_cleartext_jobs(False)
    return box, ran, notes


def reading(rows, floor=0.003):
    """The law the time follows: the middle ratio of the last
    steps whose time is above the clock's noise."""
    kept = [row["ratio"] for row in rows
            if row["ratio"] and row["inside"] >= floor
            and row["before"] == "under both doors"][-5:]
    return statistics.median(kept) if len(kept) >= 2 else None


def reading_cpu(rows, floor=0.003):
    """The same law read on the CPU clock: the middle CPU ratio
    of the last steps whose CPU time is above the clock's
    noise. Waiting does not enter a CPU ratio, so this reading
    stands where the wall reading is squeezed by the load of
    the machine the climb happens to share."""
    kept = [row["cpu_ratio"] for row in rows
            if row["cpu_ratio"] and row["cpu"] >= floor
            and row["before"] == "under both doors"][-5:]
    return statistics.median(kept) if len(kept) >= 2 else None


# ---- The readers the fuzz driver holds, on the ladder

def texts_of(value, path=()):
    """Where a seed carries a text: the path to each."""
    if isinstance(value, str):
        yield path
    elif isinstance(value, dict):
        for key, inner in value.items():
            yield from texts_of(inner, path + (key,))
    elif isinstance(value, list):
        for at, inner in enumerate(value):
            yield from texts_of(inner, path + (at,))


def grown(data, path, text):
    """A seed's data with `text` put behind the text at
    `path`."""
    if not path:
        return data + text
    made = copy.deepcopy(data)
    at = made
    for key in path[:-1]:
        at = at[key]
    at[path[-1]] = at[path[-1]] + text
    return made


def reader_ladder(dust, name, seed, path, unit, top=24, budget=2.0):
    """Climb 1 reader the fuzz driver holds, from 1 of its own
    seeds: the growing text is put behind the text at `path`.
    The reader is asked through the driver's own check, which
    clears what a try leaves behind. The data inside is the
    driver's verdict and the time. The driver makes no input
    over 16,384 bytes. Step 24 is 46,368."""
    steps = series(10 ** 9)
    rows, times = [], {}
    for step in range(top + 1):
        entry = dust.make_entry(
            seed["kind"], grown(seed["data"], path, unit * steps[step]),
            "ladder", "ladder")
        began = time.perf_counter()
        try:
            verdict = str(dust.check(name, entry))
        except dust.Crash as broken:
            verdict = "contract: %s" % broken.kind
        except Exception as raised:  # the ladder sees every outcome
            verdict = "raised: %s" % type(raised).__name__
        times[step] = time.perf_counter() - began
        ahead = times[step - 1] + times[step - 2] if step >= 2 else None
        rows.append({"step": step, "size": steps[step] * len(unit),
                     "verdict": verdict, "time": times[step],
                     "ratio": times[step] / ahead if ahead else None})
        if times[step] > budget:
            break
    return rows


class TheSeries(unittest.TestCase):
    """The ladder's sizes, and the ratio that reads a law."""

    def test_31_steps_pass_the_cap(self):
        steps = series(CAP)
        self.assertEqual([0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55], steps[:11])
        self.assertEqual((31, 832040, 1346269),
                         (len(steps) - 1, steps[30], steps[31]))
        # The owner's first rung, 50, holds the first 10 steps,
        # and his 3 rungs each lie between 2 steps.
        self.assertEqual(10, sum(1 for size in steps if size < 50))
        for rung in (50, 500, 5000):
            under = max(size for size in steps if size < rung)
            over = min(size for size in steps if size > rung)
            self.assertLess(over / under, 1.62)
        # Past 13, no step is more than 1.62 times the step
        # below it.
        self.assertTrue(all(steps[at] / steps[at - 1] < 1.62
                            for at in range(8, len(steps))))

    def test_the_ratio_reads_the_law_a_quantity_follows(self):
        steps = series(CAP)
        want = {0: 0.50, 1: 1.00, 2: 1.89, 3: 3.43}
        for power, stated in want.items():
            self.assertAlmostEqual(stated, ratio_for(power), places=2)
            values = [size ** power for size in steps]
            for got in ratios(values)[18:]:
                self.assertAlmostEqual(ratio_for(power), got, delta=0.01)
        # The sharper test, for a quantity counted exactly: so
        # much for each character and a fixed amount besides
        # gives the same difference at every step.
        fixed = [7 * size + 495 for size in steps]
        self.assertEqual({-495}, set(differences(fixed)))
        self.assertEqual({-293}, set(differences([293] * len(steps))))
        square = differences([size * size for size in steps])[10:]
        self.assertTrue(all(later > earlier
                            for earlier, later in zip(square, square[1:])))

    def test_a_law_in_2_classes_is_read_3_steps_apart(self):
        steps = series(CAP)
        self.assertEqual([0, 1, 1] * 10 + [0, 1],
                         [size % 2 for size in steps])
        # 10 for an even size and 4 for an odd size: each
        # class is in proportion, and the plain ratio does not
        # settle. It runs 2.50, 0.52, 0.64, and round again.
        # That is what the gate showed for quotes in the
        # sender's address, where the mail library makes 10
        # calls a quote for an even count and 4 for an odd.
        values = [(10 if size % 2 == 0 else 4) * size for size in steps]
        self.assertEqual([0.64, 2.5, 0.52, 0.64, 2.5, 0.52],
                         [round(got, 2) for got in ratios(values)[-6:]])
        for got in ratios_apart(values)[-9:]:
            self.assertAlmostEqual(GOLDEN ** 3, got, delta=0.01)
        # 3 steps apart, by the law a quantity follows.
        for power, stated in {0: 1.00, 1: 4.24, 2: 17.94, 3: 76.01}.items():
            settled = GOLDEN ** (3 * power)
            self.assertAlmostEqual(stated, settled, places=2)
            values = [size ** power for size in steps]
            for got in ratios_apart(values)[18:]:
                self.assertAlmostEqual(settled, got, delta=settled * 0.001)

    def test_the_series_falls_on_every_phase_of_a_reader_that_grows(self):
        # A reader that takes looks 4 times as long each time
        # is in step with a ladder of 4s, and nearly so with a
        # ladder of 10s. The series' step is 1.618, so its
        # sizes fall on every part of the reader's cycle.
        import math

        def phases(sizes):
            return sorted(math.log(size / 32, 4) % 1 for size in sizes)

        on_the_series = phases(series(CAP)[10:31])
        self.assertEqual(21, len(on_the_series))
        gaps = [later - earlier for earlier, later
                in zip(on_the_series, on_the_series[1:])]
        gaps.append(1 + on_the_series[0] - on_the_series[-1])
        self.assertLess(max(gaps), 0.15)
        on_the_rungs = phases([50, 500, 5000])
        gaps = [later - earlier for earlier, later
                in zip(on_the_rungs, on_the_rungs[1:])]
        gaps.append(1 + on_the_rungs[0] - on_the_rungs[-1])
        self.assertGreater(max(gaps), 0.3)
        # The costly phase is just past a power of 4. The 3
        # rungs have no size there, and the series has.
        self.assertFalse(any(phase < 0.1 for phase in on_the_rungs))
        self.assertTrue(any(phase < 0.1 for phase in on_the_series))
        self.assertEqual({0.0}, {round(math.log(size / 32, 4) % 1, 9)
                                 for size in (32, 128, 512, 2048)})


class MJoinedByRule(unittest.TestCase):
    """The data ahead for the operations: a row's table, and
    the table of 2 rows joined."""

    @classmethod
    def setUpClass(cls):
        cls.table = RUNG.denotation("/where/the/job/runs", "/its/home")

    def test_the_joined_table_gives_the_walk_s_result(self):
        rows = 0
        for first in ATOMS:
            for second in ATOMS:
                for way in WAYS_TO_JOIN:
                    for step, atoms, joiners, made in family(
                            first, second, way, 13, self.table):
                        if step < 3:
                            continue
                        rows += 1
                        got = walk(atoms, joiners, self.table)
                        self.assertEqual(result_of(made), got,
                                         (first, second, way, step))
                        self.assertEqual(
                            RUNG.run(atoms, joiners, self.table), got[:2])
        self.assertEqual(22 * 22 * 5 * 11, rows)
        self.assertEqual(26620, rows)

    def test_every_row_is_1_of_14_kinds(self):
        found = kinds(self.table)
        self.assertEqual(14, len(found))
        # The 2 kinds of atom, by status, and nothing else from
        # 1 atom.
        alone = {kind_of(table_of_atom(atom, self.table)) for atom in ATOMS}
        self.assertEqual(2, len(alone))
        # Closed: 2 kinds joined give a kind of the 14, in all
        # 784 cases.
        cases = 0
        for left, right in itertools.product(found.values(), repeat=2):
            for joiner in JOINERS:
                cases += 1
                made = join(table_of_row(left[0], left[1], self.table),
                            joiner,
                            table_of_row(right[0], right[1], self.table))
                self.assertIn(kind_of(made), found)
        self.assertEqual(784, cases)
        # Every row of a sample is of 1 of them.
        for row in RUNG.rows(max_chars=16):
            self.assertIn(
                kind_of(table_of_row(row[0], row[1], self.table)), found)

    def test_2_forms_of_the_join_written_apart_agree(self):
        # test_v4_the_ladder.py is another seat's L2, with its
        # own form for a row's table: what becomes of the
        # output in hand, what the row prints, and the state
        # it leaves. Neither form was written from the other.
        # They are asked the join of every 2 atoms by every
        # joiner, entered in each of the 16 ways.
        from runner.tests import test_v4_the_ladder as other
        table = RUNG.denotation("/work", "/home")
        self.assertEqual(table, other.DEN)
        asked = 0
        for first in ATOMS:
            for second in ATOMS:
                for joiner in JOINERS:
                    mine = join(table_of_atom(first, table), joiner,
                                table_of_atom(second, table))
                    theirs = other.compose(other.atom_table(first),
                                           other.atom_table(second), joiner)
                    # As a whole script: the same output and status.
                    self.assertEqual(
                        result_of(mine)[:2],
                        other.printed(other.join_end(
                            other.leaf_end(first),
                            other.atom_table(second), joiner)),
                        (first, joiner, second))
                    for status, running, front in WAYS_IN:
                        asked += 1
                        _mode, _printed, left, runs, _hand, _ran = \
                            mine[(status, running, front)]
                        cell = theirs[(status, running)][front]
                        self.assertEqual(
                            (left, runs), (cell[3], cell[4]),
                            (first, joiner, second, status, running, front))
        self.assertEqual(30976, asked)
        # And the count of kinds, each form's own way.
        found = {other.kind_of(other.atom_table(atom)) for atom in ATOMS}
        horizon = list(found)
        while horizon:
            current = horizon.pop()
            for known in list(found):
                for joiner in JOINERS:
                    for made in (other.compose_kind(current, known, joiner),
                                 other.compose_kind(known, current, joiner)):
                        if made not in found:
                            found.add(made)
                            horizon.append(made)
        self.assertEqual((14, 14), (len(found), len(kinds(table))))

    def test_a_step_s_forecast_does_not_walk_the_row(self):
        # Step 30 of a ladder of colons is a row of 832,040
        # atoms. Its table is 28 joins of tables, and says what
        # the row does: every colon runs, or only the first.
        began = time.monotonic()
        for joiner, runs in ((SEMI, 832040), (AND, 832040), (PIPE, 832040),
                             (OR, 1)):
            for step, atoms, _joiners, made in family(
                    ":", ":", joiner, 30, self.table):
                last = (step, len(atoms), result_of(made))
            self.assertEqual(
                (30, 832040, ("", 0, collections.Counter({":": runs}))),
                last, joiner)
        self.assertLess(time.monotonic() - began, 30.0)


@unittest.skipIf(not POSIX, "POSIX only")
class TheShellOnTheLadder(unittest.TestCase):
    """The data inside for the operations: the real bash's
    output, its status, and its trace of which commands ran."""

    @classmethod
    def setUpClass(cls):
        cls.folder = tempfile.TemporaryDirectory()
        cls.cwd = os.path.join(cls.folder.name, "cwd")
        os.mkdir(cls.cwd)
        cls.table = RUNG.denotation(os.path.realpath(cls.cwd),
                                    RUNG.ENV["HOME"])
        got = traced(list(ATOMS), cls.cwd)
        cls.signatures = {atom: trace
                          for atom, (_out, _status, trace)
                          in zip(ATOMS, got)}

    @classmethod
    def tearDownClass(cls):
        cls.folder.cleanup()

    def ahead(self, row_table):
        printed, status, ran = result_of(row_table)
        return printed, status, trace_ahead(ran, self.signatures)

    def leaves(self, asked):
        """The rows whose run leaves the data ahead."""
        got = traced([script for script, _ahead in asked], self.cwd)
        return [script[:80] for (script, ahead), shown in zip(asked, got)
                if shown != ahead]

    def test_each_atom_alone_has_its_own_trace(self):
        self.assertEqual({"+ :": 1}, dict(self.signatures[":"]))
        self.assertEqual({"++ :": 1, "+ echo": 1},
                         dict(self.signatures["echo $(:)"]))
        self.assertEqual({"+ true": 1, "+ echo a": 1},
                         dict(self.signatures["if true; then echo a; fi"]))
        self.assertTrue(all(self.signatures[atom] for atom in ATOMS))

    def test_the_trace_shows_what_the_output_cannot(self):
        # `false && : | :; :` prints nothing whatever runs. The
        # trace says that the pipeline did not run and the last
        # colon did.
        row = ("false", ":", ":", ":"), (AND, PIPE, SEMI)
        printed, status, trace = traced([RUNG.text(*row)], self.cwd)[0]
        self.assertEqual(("", 0), (printed, status))
        self.assertEqual({"+ false": 1, "+ :": 1}, dict(trace))
        self.assertEqual(self.ahead(table_of_row(row[0], row[1],
                                                 self.table)),
                         (printed, status, trace))

    def test_bash_shows_the_data_ahead_on_the_ladder(self):
        # Every 11th of the 2,420 families, at steps 3 to 10.
        asked, at = [], 0
        for first in ATOMS:
            for second in ATOMS:
                for way in WAYS_TO_JOIN:
                    at += 1
                    if at % 11:
                        continue
                    for step, atoms, joiners, made in family(
                            first, second, way, 10, self.table):
                        if step >= 3:
                            asked.append((RUNG.text(atoms, joiners),
                                          self.ahead(made)))
        self.assertEqual(220 * 8, len(asked))
        self.assertEqual([], self.leaves(asked))

    def test_the_join_holds_in_every_case(self):
        # The joining step, weighed whole at the level of
        # kinds: 14 kinds, 4 joiners, 14 kinds, entered in each
        # of the 16 ways, 12,544 rows. The representatives
        # print, so the output shows what ran as well as the
        # trace does.
        found = kinds(self.table)
        printers = ["echo a", "echo b", "echo c", "echo ok", "printf x",
                    "echo {a,b}", "echo $((1+2))", "pwd"]

        def speaking(row, shift):
            atoms, at = [], shift
            for atom in row[0]:
                if self.table[atom][1] == 0:
                    atoms.append(printers[at % len(printers)])
                    at += 1
                else:
                    atoms.append(atom)
            return tuple(atoms), row[1]

        asked = []
        for (left, right) in itertools.product(found.values(), repeat=2):
            left, right = speaking(left, 0), speaking(right, 3)
            for joiner in JOINERS:
                joined = join(
                    table_of_row(left[0], left[1], self.table), joiner,
                    table_of_row(right[0], right[1], self.table))
                for state in sorted(RUNG.INTO):
                    front = RUNG.INTO[state]
                    for way_in in JOINERS:
                        whole = join(
                            table_of_row(front[0], front[1], self.table),
                            way_in, joined)
                        script = RUNG.text(
                            front[0] + left[0] + right[0],
                            front[1] + (way_in,) + left[1] + (joiner,)
                            + right[1])
                        asked.append((script, self.ahead(whole)))
        self.assertEqual(14 * 4 * 14 * 16, len(asked))
        self.assertEqual([], self.leaves(asked))


@unittest.skipUnless(LINUX, "the shell's 2 bars are measured on Linux")
class TheBarsByRule(unittest.TestCase):
    """The shell's 2 bars, met on the ladder: the data before
    says which step is the first over each bar, and the run
    shows it."""

    def climb(self, joiner, top, stack_kb=None):
        table = RUNG.denotation("/where", "/home")
        shown = {}
        for step, atoms, joiners, made in family(":", ":", joiner, top,
                                                 table):
            if step < top - 2:
                continue
            out, err, status, _table = LIMIT.own_process(
                RUNG.text(atoms, joiners), stack_kb=stack_kb)
            printed, want, _ran = result_of(made)
            if (out, status) == (printed, want) and err == b"":
                shown[step] = "M's result"
            elif status == 2 and b"syntax error" in err:
                shown[step] = "refused"
            elif status < 0:
                shown[step] = "ended"
            else:
                shown[step] = "something else"
        return shown

    def test_the_pipe_ladder_meets_the_grammar_s_bar_at_step_19(self):
        if LIMIT.own_process(": | " * 19999 + ":", read_only=True)[2] == 0:
            self.skipTest("this bash reads a pipeline of 20,000 commands")
        steps = series(CAP)
        self.assertEqual((2584, 4181), (steps[18], steps[19]))
        self.assertEqual(
            ["M's result", "refused"],
            [before_the_shell((PIPE,) * (steps[step] - 1))
             for step in (18, 19)])
        if LIMIT.bash_version().startswith("5.2.21"):
            self.assertEqual({17: "M's result", 18: "M's result",
                              19: "refused"}, self.climb(PIPE, 19))

    def test_a_list_ladder_meets_the_stack_s_bar_by_a_signal(self):
        steps = series(CAP)
        self.assertEqual(
            ["M's result", "ended"],
            [before_the_shell((SEMI,) * (steps[step] - 1))
             for step in (22, 23)])
        # With 1 megabyte of stack the bar is 8 times nearer:
        # steps 15 and 16 are held, and step 20 is not.
        self.assertEqual("M's result", self.climb(SEMI, 16, 1024)[16])
        self.assertEqual("ended", self.climb(SEMI, 20, 1024)[20])


class TheGateOnTheLadder(unittest.TestCase):
    """The gate's own work, at every step from 0."""

    @classmethod
    def setUpClass(cls):
        cls.payload, cls.job_id = RUNG.honest_job()

    def climb(self, place, unit, top=24, turned=False, budget=2.0,
              clock="wall"):
        return gate_ladder(place, unit, unit, top, self.payload, self.job_id,
                           turned=turned, budget=budget, clock=clock)

    def test_the_gate_reads_a_script_in_proportion(self):
        # The climbs run on the CPU clock: the proportion is a
        # law of the work, and on the wall clock the waiting of
        # a loaded machine has been seen to break this test 2
        # ways with no change in the work (a climb stopped at
        # step 22 by the wall forecast, and a reading of 1.42
        # against the 1.35 bar, both on 2026-11-25).
        for unit in ("a", "\n", " \n", "\x01", '"', "{", "€"):
            rows = self.climb("script", unit, clock="cpu")
            self.assertEqual(24, rows[-1]["step"], repr(unit))
            self.assertTrue(all(row["ran"] for row in rows), repr(unit))
            self.assertLess(reading(rows), 1.35, repr(unit))
            # The exact counts. The MAC is so much for each byte
            # and a fixed amount besides. The log is fixed.
            past = [row["counts"] for row in rows if row["size"] > 5000]
            self.assertEqual(
                1, len(set(differences([c["hashed"] for c in past]))),
                repr(unit))
            fixed = {(c["logged"], c["lines"], c["macs"]) for c in past}
            self.assertEqual(1, len(fixed), repr(unit))
            self.assertLess(max(c["logged"] for c in past), 1000)

    def test_the_ladder_finds_f14_with_nobody_pointing_at_it(self):
        # With the reader's patterns as they stood before the
        # change, the ladder of line ends stops itself: its own
        # forecast says the next step is over the budget. With
        # the patterns that stand now it climbs to the top.
        # These 3 climbs run on the process CPU clock, so the
        # budget and the forecast judge the work of each step
        # and not the waiting a loaded machine adds to it. On
        # the wall clock the waiting moves everything this test
        # reads: it squeezes the proportion between the old
        # patterns and a plain script toward 1, and it stops
        # the good climbs short of the top on machines running
        # at many times their core count in load. The
        # supposition, stated before the measurement that
        # settled this, and its conclusions stand in
        # docs/infrastructure-documents/project/ladder-timing-supposition-2026-11-25.md.
        with mock.patch.object(OPINION, "_BASH_ONLY_RE",
                               LIMIT.WAS_BASH_ONLY), \
                mock.patch.object(OPINION, "_EXPORT_RE", LIMIT.WAS_EXPORT):
            was = self.climb("script", "\n", budget=0.5, clock="cpu")
            was = reading_rows_aggregated(
                "script", "\n", "\n", was, self.payload, self.job_id)
            plain = self.climb("script", "a", budget=0.5, clock="cpu")
        now = self.climb("script", "\n", budget=0.5, clock="cpu")
        now = reading_rows_aggregated(
            "script", "\n", "\n", now, self.payload, self.job_id)
        self.assertLess(was[-1]["step"], 24)
        self.assertLess(was[-1]["size"], 100000)
        self.assertTrue(was[-1]["stopped"])
        self.assertEqual((24, ""), (now[-1]["step"], now[-1]["stopped"]))
        self.assertEqual((24, ""), (plain[-1]["step"], plain[-1]["stopped"]))
        self.assertLess(reading(now), 1.35)
        # With a budget of half a second of work the old
        # patterns stop at 6,765 bytes, where their own work,
        # which grows with the square, is still mixed with work
        # in proportion. The reading of a mix is not a law: it
        # ran from 1.4 to 1.7 from climb to climb. So no fixed
        # bar is asked of it, only that it stands above the
        # reading of the patterns that stand now. The decision
        # is by a plain script climbed beside the ladder: the
        # old patterns have done more than 10 times the work
        # of the plain script at the same size.
        # The decision is taken at fixed steps, 19 and 20, and
        # on the CPU clock. On the wall clock it failed the
        # main build on 2026-11-25 with a ratio of 6.1 where
        # the bar is 10, on a range that touches no ladder
        # code, while the CPU ratio at the same size, measured
        # the same day on a loaded machine, stood at 104.6.
        # A fixed step holds the size the same on every
        # machine, where the stopping step of a climb can be
        # moved by the load around it. The family below,
        # TheLadderWorkOnTheCpuClock, pins the same decision
        # and the clock property it rests on.
        # The figures the decision rests on are not single
        # arrivals any more. On the Windows runner the CPU
        # clock's readings land on a grid of 1/64 of a second,
        # and the plain side at step 19 is a few ticks of that
        # grid: the gate of release 4.0.38.17 failed 3 times
        # there on ratios of single readings, among them
        # 0.40625 against a bar of 0.46875 and 0.46875 against
        # the same bar, on ranges touching no ladder code. So
        # each side is read aggregated over repeated arrivals
        # of the same mail, the per arrival figure being the
        # batch's CPU time divided by its count of arrivals,
        # which bounds the grid's error at about one tick of
        # the whole batch instead of one tick of one arrival.
        # The plain side of each fixed step is the plain
        # climb's own text there, read the same aggregated
        # way. The bar is unchanged, 10 times, and so is the
        # claim. The supposition, stated before the
        # measurement that settled this, and its conclusions
        # stand in
        # docs/infrastructure-documents/project/ladder-cpu-quantization-supposition-2026-12-02.md.
        # The second hosted failure, after aggregation landed,
        # showed what aggregation cannot remove: one arrival
        # carries a fixed cost (a temporary folder, the secrets
        # built, the mail handled up to the script) that on the
        # Windows runner stands near the plain side's whole
        # step 19 total, so the ratio of totals there read 10.0
        # in this test and about 6.7 in the family below while
        # the script work itself stands far above the bar. The
        # decision therefore rests on the work above one
        # arrival's fixed cost, the fixed cost read aggregated
        # from an arrival carrying an empty script, at fixed
        # steps 20 and 21, where the old side's excess, which
        # grows with the square, stands clear of every part of
        # the measurement. The bar is unchanged, 10 times, and
        # a total work check stands at step 21 beside it. The
        # second supposition and its conclusions stand in the
        # same supposition page as the first.
        texts = {step: text for step, text in words("\n", "\n", 24)}
        plain_texts = {step: text for step, text
                       in words("a", "a", 24)}
        with mock.patch.object(OPINION, "_BASH_ONLY_RE",
                               LIMIT.WAS_BASH_ONLY), \
                mock.patch.object(OPINION, "_EXPORT_RE", LIMIT.WAS_EXPORT):
            fixed = {step: gate_cpu_aggregated(mail(
                "script", texts[step], self.payload, self.job_id,
                False), floor_cpu=0.5) for step in (20, 21)}
        beside = {step: gate_cpu_aggregated(mail(
            "script", plain_texts[step], self.payload, self.job_id,
            False), floor_cpu=0.5) for step in (20, 21)}
        base = gate_cpu_aggregated(mail(
            "script", "", self.payload, self.job_id,
            False), floor_cpu=0.5)
        for step in (20, 21):
            self.assertGreater(beside[step], base, step)
            self.assertGreater(fixed[step] - base,
                               10 * (beside[step] - base), step)
        self.assertGreater(fixed[21], 10 * beside[21], 21)
        # The last comparison stands on the CPU reading, not
        # the wall reading. On the wall clock it failed the
        # main build twice with both readings squeezed to
        # exactly 1.0 on heavily loaded Windows shards (runs
        # 47252266338 on 2026-12-03 and 47566694937 on
        # 2026-12-05, the second on a range touching no ladder
        # code): the waiting a loaded machine adds inflates
        # both climbs toward the same proportion and erases
        # the difference this assertion exists to see. The
        # climbs above already run on the CPU clock, and
        # waiting does not enter a CPU ratio, so the CPU
        # reading keeps the difference. The bar is unchanged:
        # the old patterns' reading must stand strictly above
        # the reading of the patterns that stand now. The
        # supposition and its measurement stand in
        # docs/infrastructure-documents/project/build-watch-gate-cpu-reading-supposition-2026-12-05.md.
        # The CPU form of the same assertion then failed in
        # build 48383451274 on 2026-12-09, again at exactly
        # 1.0 against 1.0: the CPU ratios underneath both
        # forms were still ratios of best of 3 single
        # arrivals, whose few tick figures quantize on the
        # Windows grid to small whole number ratios, a large
        # family of them exactly 1.0. So the rows of the
        # was and now climbs above that this reading
        # consumes now carry aggregated per step CPU figures
        # (reading_rows_aggregated, at a floor of 0.25
        # seconds), the cure this file already proved for
        # the fixed step decision above. The median, the
        # strict greater than and every threshold are
        # unchanged. The supposition, stated before the
        # measurement, and its conclusions stand in
        # docs/infrastructure-documents/project/build-watch-ladder-aggregated-reading-supposition-2026-12-09.md.
        self.assertGreater(reading_cpu(was), reading_cpu(now))

    def test_the_reading_rows_carry_the_aggregated_cpu_figures(self):
        # The pin for the aggregated re-read the F14 test
        # above rests its final comparison on: the steps
        # inside the re-read window (the last `back` steps
        # and the 2 before them) carry the aggregated
        # figures, the cpu ratios of the last `back` steps
        # are ratios of those figures, and the steps before
        # the window keep their single arrival figures.
        module = sys.modules[__name__]
        rows = [{"step": step, "cpu": 999.0, "inside": 999.0,
                 "cpu_ratio": 999.0} for step in range(6)]
        aggregated = iter([1.0, 2.0, 4.0, 8.0])
        with mock.patch.object(
                module, "gate_cpu_aggregated",
                lambda raw, floor_cpu=0.25: next(aggregated)):
            rows = reading_rows_aggregated(
                "script", "a", "a", rows, self.payload,
                self.job_id, back=2)
        self.assertEqual([999.0, 999.0, 1.0, 2.0, 4.0, 8.0],
                         [row["cpu"] for row in rows])
        self.assertEqual(4.0 / (2.0 + 1.0), rows[4]["cpu_ratio"])
        self.assertEqual(8.0 / (4.0 + 2.0), rows[5]["cpu_ratio"])
        self.assertEqual(999.0, rows[3]["cpu_ratio"])
        self.assertEqual(8.0, rows[5]["inside"])

    def test_in_front_of_the_signature_the_work_has_a_law(self):
        # A message that fails at the signature, with a script
        # of every size on the ladder: 1 MAC, 2 lines of 139
        # characters, and a parser that is given at most 10
        # thirds of the message.
        most = 0.0
        for unit in ("a", "\x01", "{"):
            rows = self.climb("script", unit, turned=True)
            self.assertFalse(any(row["ran"] for row in rows))
            self.assertEqual(
                1, len({row["counts"]["logged"] for row in rows}))
            for row in rows:
                counts = row["counts"]
                self.assertEqual((1, 2), (counts["macs"], counts["lines"]))
                self.assertLess(counts["logged"], 400)
                self.assertLessEqual(counts["hashed"], row["mail"])
                self.assertLessEqual(counts["parsed"],
                                     row["mail"] * 10 / 3 + 1000)
                if row["size"] > 5000:
                    most = max(most, counts["parsed"] / row["mail"])
        # The looks grow by 4, so the count is not the same at
        # every phase: the ladder sees more than 3 times the
        # message, which a few sizes in step with the looks do
        # not.
        self.assertGreater(most, 3.0)


class TheLadderWorkOnTheCpuClock(unittest.TestCase):
    """The 10 times decision of the F14 ladder test, pinned at
    fixed steps on the CPU clock. A climb's stopping step is
    chosen by a forecast, so where it falls can move with the
    machine the climb runs on; a fixed step does not move, and
    the CPU clock does not count the waiting the load adds."""

    @classmethod
    def setUpClass(cls):
        cls.payload, cls.job_id = RUNG.honest_job()
        cls.texts = {step: text for step, text in words("\n", "\n", 24)}

    def gate_cpu(self, text, old=False, floor_cpu=0.5):
        # Aggregated over repeated arrivals, for the reason
        # the gate test above states: a single arrival's CPU
        # figure on a quantized clock is a few ticks of the
        # grid, and a ratio of 2 such figures is a ratio of
        # roundings. The family TheAggregatedCpuClock below
        # pins the aggregation itself. A caller whose figure
        # will be subtracted from a near neighbour of itself
        # (the baseline and the plain figures of the fixed
        # steps test below) asks for a higher floor, so the
        # batch tick is a small part of the difference the
        # subtraction leaves.
        raw = mail("script", text, self.payload, self.job_id, False)
        if old:
            with mock.patch.object(OPINION, "_BASH_ONLY_RE",
                                   LIMIT.WAS_BASH_ONLY), \
                    mock.patch.object(OPINION, "_EXPORT_RE",
                                      LIMIT.WAS_EXPORT):
                return gate_cpu_aggregated(raw, floor_cpu=floor_cpu)
        return gate_cpu_aggregated(raw, floor_cpu=floor_cpu)

    def small_figures_interleaved(self):
        # The baseline and the plain figures of the fixed
        # steps test, measured interleaved (see
        # interleaved_cpu above): a dict with the baseline
        # under "base" and the plain figures under their
        # steps. One interleaved measurement at the standing
        # 3 second floor, read once per round by the fixed
        # steps test, so each round rests on its own small
        # figures. The figures were read once and shared by
        # all 3 rounds before, and that sharing is the
        # single point of failure the cross step product
        # kept hitting: the shared form failed 0 of 3 on
        # the Windows runner in run 48427258549 on
        # 2026-12-09 (plain net growth about 3.63), and the
        # median of 3 shared reads that followed it failed
        # 0 of 3 again in run 48438753436 the same day
        # (plain net growth about 2.65, old net growth
        # about 2.14 to 2.51, the three 10 times checks
        # passing 3 of 3 both times): a window that skews
        # the plain side lands on every round at once, and
        # the per assertion vote cannot outvote a figure it
        # shares. Read per round, one poisoned window fails
        # at most one round, and the standing 2 of 3 vote
        # decides the cross step product like the other
        # checks. The total count of interleaved reads is
        # unchanged: 3 reads stood behind the shared
        # median, and 3 reads, one per round, stand behind
        # the un-shared form. The supposition and the
        # measurement that settled this stand in
        # docs/infrastructure-documents/project/build-watch-ladder-cross-step-unshared-supposition-2026-12-09.md.
        texts = {"base": "",
                 20: "a" * len(self.texts[20]),
                 21: "a" * len(self.texts[21])}
        run_onces = {}
        for name, text in texts.items():
            raw = mail("script", text, self.payload, self.job_id,
                       False)
            run_onces[name] = lambda raw=raw: one_gate_arrival(raw)
        return interleaved_cpu(run_onces, floor_cpu=3.0)

    def shape_cpu(self, text, old=False):
        def read():
            OPINION.script_shape(text)

        if old:
            with mock.patch.object(OPINION, "_BASH_ONLY_RE",
                                   LIMIT.WAS_BASH_ONLY), \
                    mock.patch.object(OPINION, "_EXPORT_RE",
                                      LIMIT.WAS_EXPORT):
                return aggregated_cpu(read, floor_cpu=0.1)
        return aggregated_cpu(read, floor_cpu=0.1)

    def test_the_old_patterns_do_more_than_ten_times_the_work_at_fixed_steps(self):
        # Steps 20 and 21 of the ladder, 6,765 and 10,946
        # bytes: at each, the old patterns do more than 10
        # times the CPU work of a plain script of the same size
        # through the whole gate, read as the work above one
        # arrival's fixed cost, and the advantage grows from
        # the one step to the next, which is the square law
        # showing at fixed points instead of at a stopping
        # step the load can move. Step 19, 4,181 bytes, left
        # the decision after the hosted failures recorded in
        # the gate test above: there the plain side's script
        # work is the size of the fixed cost itself on the
        # Windows runner, and no ratio reads the claim cleanly.
        # Read as the work above one arrival's fixed cost, at
        # steps 20 and 21, for the reason the gate test above
        # states: the family TheWorkAboveTheBaseline below pins
        # that decision on grid clocks whose true costs are a
        # fixed part plus a script part.
        # Three interleaved rounds, and every assertion is
        # evaluated inside the round that measured its
        # figures, with the round's own baseline: a round
        # passes when all the assertions below pass on that
        # round's figures, and the test passes when at least
        # two of the three rounds pass. The earlier form took
        # the minimum of each figure across the rounds, and
        # that is how this test failed on the Windows runner
        # on 2026-12-03 in run 47225180381: the minima come
        # from different rounds, so a fast figure can rest on
        # a near zero reading from one round while the
        # baseline rests on a tick caught in another, the
        # differences above the baseline collapse, and the
        # cross step product collapses with their square
        # (0.00038 against the 0.00179 the other side read).
        # Paired rounds keep each subtraction inside one
        # measurement state, and the majority keeps one
        # loaded round from deciding the test either way.
        # The thresholds, 10 times included, are unchanged.
        # The supposition and the measurement that settled
        # this stand in
        # docs/infrastructure-documents/project/build-watch-ladder-paired-rounds-supposition-2026-12-03.md.
        # The paired form still failed on the Windows runner
        # in run 47240149241, 1 round of 3: the cross step
        # product rests on the plain nets, and on that runner
        # the baseline and the plain totals stand 1 to 2 clock
        # ticks apart, so a plain net is 5 to 17 ticks of the
        # finest grid and one tick swings it by a fifth to a
        # third. Two changes follow, thresholds unchanged.
        # The small figures (the baseline and the plain side)
        # are read once, at an aggregation floor of 3 seconds,
        # so the batch tick is a small part of the net the
        # subtraction leaves. They are read once and not per
        # round because the per round form of that floor
        # measured 341 seconds for this one test on an
        # unloaded machine: the arrivals themselves, not the
        # clock, are the cost, and the small figures are the
        # stable side of the measurement. The old figures,
        # about a second per arrival, keep the standing floor
        # and are read in 3 rounds against the shared small
        # figures. And each assertion is voted on its own
        # across the rounds, at least 2 of 3 per assertion,
        # instead of the conjunction inside each round: in
        # the failed run the rounds tripped for different sub
        # reasons, and the conjunction counted both as whole
        # round failures. The failure message names the count
        # per assertion, so a future failure says which
        # assertion tripped. The supposition and the
        # measurement that settled this stand in
        # docs/infrastructure-documents/project/build-watch-ladder-cross-step-supposition-2026-12-03.md.
        # The shared small figures are read in one
        # interleaved measurement, not three monolithic
        # batches: the monolithic form failed on the macOS
        # runner in run 47274630248, cross step product 0 of
        # 3 with the plain net growth reading 2.98, because
        # drift between the separate batches landed on the
        # small differences plain minus base and one poisoned
        # shared read failed every round at once. The
        # interleaved cap of 2048 also lets the smallest
        # figure actually reach the 3 second floor, which at
        # about 0.004 seconds a run needs about 750 repeats,
        # past the monolithic cap of 512. The supposition and
        # the measurement that settled this stand in
        # docs/infrastructure-documents/project/build-watch-ladder-interleaved-supposition-2026-12-03.md.
        # The interleaved form still failed on the Windows
        # runner on 2026-12-09 in run 48427258549, cross step
        # product 0 of 3 with the plain net growth reading
        # about 3.63: the shared small figures are one
        # measurement, and the per assertion vote cannot
        # outvote a figure every round shares. The small
        # figures then became the median of 3 interleaved
        # measurements, and that form failed 0 of 3 again
        # the same day in run 48438753436, plain net growth
        # about 2.65 against old net growth of about 2.14
        # to 2.51: the median hardened the shared sample,
        # it did not remove the sharing. The small figures
        # are now read per round (see
        # small_figures_interleaved above), each round
        # computes its checks from its own baseline, plain
        # and old figures, and the standing 2 of 3 per
        # assertion vote decides the cross step product
        # like the other checks, so one poisoned window
        # fails at most one round. A round whose plain
        # figures do not stand above its own baseline reads
        # its checks as failed for that round, instead of
        # stopping the test on a shared assertion the vote
        # never gets to decide. The checks and the
        # thresholds are unchanged. The supposition and
        # the measurement that settled this stand in
        # docs/infrastructure-documents/project/build-watch-ladder-cross-step-unshared-supposition-2026-12-09.md.
        rounds = []
        for _round in range(3):
            small = self.small_figures_interleaved()
            base = small["base"]
            plain = {step: small[step] for step in (20, 21)}
            plain_20, plain_21 = plain[20], plain[21]
            old = {step: self.gate_cpu(self.texts[step], old=True)
                   for step in (20, 21)}
            old_20, old_21 = old[20], old[21]
            if plain_20 > base and plain_21 > base:
                checks = (
                    old_20 - base > 10 * (plain_20 - base),
                    old_21 - base > 10 * (plain_21 - base),
                    old_21 > 10 * plain_21,
                    (old_21 - base) * (plain_20 - base)
                    > (old_20 - base) * (plain_21 - base))
            else:
                checks = (False, False, False, False)
            rounds.append((checks, small, old))
        names = ("10 times at step 20", "10 times at step 21",
                 "total 10 times at step 21", "cross step product")
        counts = tuple(
            sum(1 for checks, _s, _o in rounds if checks[i])
            for i in range(len(names)))
        self.assertTrue(
            all(count >= 2 for count in counts),
            "per assertion counts "
            + repr(dict(zip(names, counts)))
            + " in rounds (checks, {step and base: small}, "
            + "{step: old}): "
            + repr(rounds))

    def test_the_small_figures_are_one_interleaved_read(self):
        # The small figures are one interleaved measurement
        # at the standing floor, pinned on a scripted read:
        # the helper returns that read's figures exactly and
        # calls interleaved_cpu once, so the fixed steps
        # test, which calls the helper once per round, rests
        # each round on one fresh measurement of its own and
        # no figure is shared across rounds.
        read = {"base": 0.010, 20: 0.016, 21: 0.020}
        stub = mock.Mock(return_value=read)
        with mock.patch.object(sys.modules[__name__],
                               "interleaved_cpu", stub):
            figures = self.small_figures_interleaved()
        self.assertEqual(1, stub.call_count)
        self.assertEqual(read, figures)
        self.assertEqual(3.0, stub.call_args.kwargs["floor_cpu"])

    def test_the_cross_step_product_votes_per_round_on_unshared_small_figures(self):
        # The fixed steps decision rests on per round small
        # figures, pinned on scripted figures: the middle
        # round's small figures are poisoned, their plain
        # net growth standing at 20 times where the other
        # two rounds stand near the size growth, so that
        # round's cross step product fails while its 10
        # times checks pass, exactly the failing runs'
        # signature. On shared figures that one window
        # would fail the cross step product in every round;
        # un-shared, the standing 2 of 3 vote carries it,
        # and the fixed steps test passes.
        good = {"base": 0.010, 20: 0.016, 21: 0.020}
        poisoned = {"base": 0.010, 20: 0.011, 21: 0.030}
        smalls = mock.Mock(side_effect=[good, poisoned, good])

        def old_figures(text, old=False):
            return 1.0 if text == self.texts[20] else 2.5

        with mock.patch.object(self, "small_figures_interleaved",
                               smalls), \
                mock.patch.object(self, "gate_cpu",
                                  side_effect=old_figures):
            self.test_the_old_patterns_do_more_than_ten_times_the_work_at_fixed_steps()
        self.assertEqual(3, smalls.call_count)

    def test_the_shape_read_itself_grows_faster_than_the_size(self):
        # The substrate, read directly: the old patterns on a
        # ladder of line ends. Their CPU time from step 17
        # (1,597 bytes) to step 20 (6,765 bytes) grows by more
        # than 4 times the growth of the size itself would
        # explain on a proportion law (the sizes grow 4.2
        # times; the square law expects about 18 times), and
        # at step 20 the old patterns do more than 10 times
        # the CPU work of the patterns that stand now on the
        # same text.
        old_17 = self.shape_cpu(self.texts[17], old=True)
        old_20 = self.shape_cpu(self.texts[20], old=True)
        now_20 = self.shape_cpu(self.texts[20])
        self.assertGreater(old_20, 4 * old_17)
        self.assertGreater(old_20, 10 * now_20)

    def test_waiting_counts_on_the_wall_clock_and_not_on_the_cpu_clock(self):
        # The property the decision rests on, pinned on its
        # own: a sleep is pure waiting, the shape of what a
        # loaded machine adds to a wall measurement. It fills
        # the wall clock and leaves the CPU clock near empty.
        began = time.perf_counter()
        cpu_began = time.process_time()
        time.sleep(0.25)
        wall = time.perf_counter() - began
        cpu = time.process_time() - cpu_began
        self.assertGreater(wall, 0.2)
        self.assertLess(cpu, 0.05)

    def test_reading_cpu_follows_the_cpu_ratios_when_the_wall_ratios_collapse(self):
        # Rows whose wall ratios have been squeezed to 1 by
        # waiting, with their CPU ratios intact: the wall
        # reading reports the squeeze and the CPU reading
        # reports the law, each from its own clock's ratios.
        rows = [{"step": step, "size": step * 1000, "mail": 0,
                 "before": "under both doors", "ahead": None,
                 "inside": 0.05, "ratio": 1.0,
                 "cpu": 0.05, "cpu_ratio": 1.9,
                 "counts": {}, "ran": True, "stopped": ""}
                for step in range(1, 9)]
        self.assertEqual(1.0, reading(rows))
        self.assertEqual(1.9, reading_cpu(rows))

    def test_reading_cpu_keeps_the_same_doors_and_floor_as_reading(self):
        # A row over the job door, and a row under the noise
        # floor, are kept out of the CPU reading the same way
        # they are kept out of the wall reading: with only
        # those rows there is no reading at all.
        rows = [{"step": 1, "size": 1000, "mail": 0,
                 "before": "over the job door", "ahead": None,
                 "inside": 0.05, "ratio": 9.0,
                 "cpu": 0.05, "cpu_ratio": 9.0,
                 "counts": {}, "ran": True, "stopped": ""},
                {"step": 2, "size": 2000, "mail": 0,
                 "before": "under both doors", "ahead": None,
                 "inside": 0.001, "ratio": 9.0,
                 "cpu": 0.001, "cpu_ratio": 9.0,
                 "counts": {}, "ran": True, "stopped": ""}]
        self.assertIsNone(reading(rows))
        self.assertIsNone(reading_cpu(rows))


class _GridClock:
    """A process CPU clock whose readings land on a grid of
    `quantum` seconds, over runs whose true costs cycle
    through `costs`. The shape of the Windows runner's clock
    at a grid of 1/64 of a second, made deterministic: a
    reading is the true time rounded down to the grid, so one
    run's measured cost is its true cost moved by up to one
    tick, and the move depends on where the run started on
    the grid."""

    def __init__(self, quantum, costs, phase=0.0):
        self.quantum = quantum
        self.costs = itertools.cycle(costs)
        self.true_now = phase
        self.runs = 0

    def process_time(self):
        return int(self.true_now / self.quantum) * self.quantum

    def run_once(self):
        self.true_now += next(self.costs)
        self.runs += 1

    def single(self):
        """One run read on its own pair of readings, the way
        inside_the_gate reads one arrival."""
        began = self.process_time()
        self.run_once()
        return self.process_time() - began


class TheAggregatedCpuClock(unittest.TestCase):
    """The aggregated CPU figure the 10 times decision now
    rests on, pinned on grid clocks where the true costs are
    known exactly, so the figure can be checked against the
    truth and not only against itself. The supposition these
    tests measure stands in
    docs/infrastructure-documents/project/ladder-cpu-quantization-supposition-2026-12-02.md."""

    TICK = 1 / 64

    def aggregated(self, clock, floor_cpu=0.25, max_repeats=512):
        with mock.patch.object(time, "process_time",
                               clock.process_time):
            return aggregated_cpu(clock.run_once,
                                  floor_cpu=floor_cpu,
                                  max_repeats=max_repeats)

    def test_the_rerun_failure_pair_is_a_rounding_of_a_ratio_above_the_bar(self):
        # The rerun that failed the gate of release 4.0.38.17
        # read 26 ticks against a bar of 30 ticks at step 19:
        # the old side at 0.40625 and the plain side at
        # 0.046875, 3 ticks. A grid clock reports exactly
        # those readings for an old side whose true cost is
        # 26.5 ticks starting 0.4 of a tick into the grid and
        # a plain side whose true cost is 2.5 ticks starting
        # 0.6 of a tick in: each single reading is moved by
        # up to a tick, the small side by the larger share.
        # The true ratio is 10.6, above the bar; the single
        # readings fail it; the aggregated figures, from the
        # same clocks, stand above it.
        old = _GridClock(self.TICK, [26.5 * self.TICK],
                         phase=0.4 * self.TICK)
        plain = _GridClock(self.TICK, [2.5 * self.TICK],
                           phase=0.6 * self.TICK)
        single_old = old.single()
        single_plain = plain.single()
        self.assertEqual((0.40625, 0.046875),
                         (single_old, single_plain))
        self.assertLess(single_old, 10 * single_plain)
        old = _GridClock(self.TICK, [26.5 * self.TICK],
                         phase=0.4 * self.TICK)
        plain = _GridClock(self.TICK, [2.5 * self.TICK],
                           phase=0.6 * self.TICK)
        agg_old = self.aggregated(old, floor_cpu=0.5)
        agg_plain = self.aggregated(plain, floor_cpu=0.5)
        self.assertLessEqual(abs(agg_old - 26.5 * self.TICK),
                             self.TICK)
        self.assertLessEqual(abs(agg_plain - 2.5 * self.TICK),
                             self.TICK / 4)
        self.assertGreater(agg_old, 10 * agg_plain)

    def test_the_first_failure_pair_is_a_rounding_at_the_bar_itself(self):
        # The first 4.0.38.17 failure read 0.46875 not
        # greater than 0.46875: 30 ticks against a bar of 30.
        # A grid clock reports exactly that pair for an old
        # side of 29.5 true ticks starting 0.6 of a tick in
        # and the same plain side as above. The true ratio is
        # 11.8; the single readings land exactly on the bar,
        # which a greater than decision fails, and the
        # aggregated figures stand clear of it.
        old = _GridClock(self.TICK, [29.5 * self.TICK],
                         phase=0.6 * self.TICK)
        plain = _GridClock(self.TICK, [2.5 * self.TICK],
                           phase=0.6 * self.TICK)
        self.assertEqual(0.46875, old.single())
        self.assertEqual(0.046875, plain.single())
        old = _GridClock(self.TICK, [29.5 * self.TICK],
                         phase=0.6 * self.TICK)
        plain = _GridClock(self.TICK, [2.5 * self.TICK],
                           phase=0.6 * self.TICK)
        self.assertGreater(self.aggregated(old, floor_cpu=0.5),
                           10 * self.aggregated(plain,
                                                floor_cpu=0.5))

    def test_single_readings_straddle_the_bar_across_phases(self):
        # The same true costs read at every tenth of a tick
        # of starting phase: the single reading ratio takes
        # values on both sides of the bar of 10, while every
        # aggregated ratio stays on the true side of it.
        singles, aggregateds = [], []
        for tenth in range(10):
            phase = tenth * self.TICK / 10
            old = _GridClock(self.TICK, [26.5 * self.TICK],
                             phase=phase)
            plain = _GridClock(self.TICK, [2.5 * self.TICK],
                               phase=phase)
            singles.append(old.single() / plain.single())
            old = _GridClock(self.TICK, [26.5 * self.TICK],
                             phase=phase)
            plain = _GridClock(self.TICK, [2.5 * self.TICK],
                               phase=phase)
            aggregateds.append(
                self.aggregated(old, floor_cpu=0.5)
                / self.aggregated(plain, floor_cpu=0.5))
        self.assertLess(min(singles), 10)
        self.assertGreater(max(singles), 10)
        self.assertTrue(all(ratio > 10 for ratio in aggregateds))

    def test_aggregation_recovers_the_mean_across_grids_and_shapes(self):
        # Constant costs, alternating costs, a high cost at
        # the front, at the back and in the middle of the
        # cycle, and a cycle of one repeated cost: on grids of
        # 1/32, 1/64 and 1/128 of a second, and at phases of
        # 0, 0.3 and 0.7 of a tick, the aggregated figure
        # stands within one tick of the true mean, and within
        # a tenth of it whenever the mean is at least 4 ticks.
        tick = self.TICK
        shapes = (
            [4 * tick],
            [2 * tick, 6 * tick],
            [9 * tick] + [3 * tick] * 7,
            [3 * tick] * 7 + [9 * tick],
            [3 * tick] * 4 + [9 * tick] + [3 * tick] * 3,
            [5 * tick, 5 * tick, 2 * tick, 8 * tick],
        )
        for quantum in (1 / 32, 1 / 64, 1 / 128):
            scale = quantum / tick
            for costs in shapes:
                costs = [cost * scale for cost in costs]
                mean = sum(costs) / len(costs)
                for phase in (0.0, 0.3 * quantum, 0.7 * quantum):
                    clock = _GridClock(quantum, costs, phase=phase)
                    # The floor stands above one whole cycle of
                    # the costs, so the batch that clears it
                    # holds whole cycles and its mean is the
                    # cycle's mean, not one run's cost.
                    figure = self.aggregated(
                        clock, floor_cpu=1.5 * sum(costs))
                    self.assertLessEqual(
                        abs(figure - mean), quantum,
                        (quantum, costs, phase))
                    if mean >= 4 * quantum:
                        self.assertLessEqual(
                            abs(figure - mean), 0.1 * mean,
                            (quantum, costs, phase))

    def test_tick_counts_near_the_bar_read_true_in_aggregate(self):
        # Pairs of true tick counts at and around the bar: at
        # each pair the aggregated figure for each side stands
        # within one tick of its true count, so the aggregated
        # decision and the true decision agree on every pair,
        # including the pairs a single reading gets wrong.
        for old_ticks, plain_ticks in ((26.5, 2.5), (29.5, 2.5),
                                       (30.5, 3.0), (20.5, 2.0),
                                       (21.5, 2.0), (11.5, 1.0),
                                       (19.5, 2.0), (45.5, 4.0),
                                       (90.5, 2.0)):
            for phase in (0.0, 0.4 * self.TICK, 0.6 * self.TICK):
                old = _GridClock(self.TICK, [old_ticks * self.TICK],
                                 phase=phase)
                plain = _GridClock(self.TICK,
                                   [plain_ticks * self.TICK],
                                   phase=phase)
                agg_old = self.aggregated(old, floor_cpu=0.5)
                agg_plain = self.aggregated(plain, floor_cpu=0.5)
                self.assertLessEqual(
                    abs(agg_old - old_ticks * self.TICK), self.TICK,
                    (old_ticks, plain_ticks, phase))
                self.assertEqual(old_ticks > 10 * plain_ticks,
                                   agg_old > 10 * agg_plain,
                                   (old_ticks, plain_ticks, phase))

    def test_aggregation_stops_at_the_floor_and_at_the_cap(self):
        # A run whose batch already passes the floor is read
        # once. A run that never reaches the floor is read up
        # to the cap and no further: the batches are 1, 2, 4
        # and 8 runs, 15 runs in all, and the figure is the
        # capped batch's own.
        clock = _GridClock(self.TICK, [0.4])
        self.assertAlmostEqual(0.4, self.aggregated(clock),
                               delta=self.TICK)
        self.assertEqual(1, clock.runs)
        clock = _GridClock(self.TICK, [0.001])
        figure = self.aggregated(clock, floor_cpu=0.25,
                                 max_repeats=8)
        self.assertEqual(15, clock.runs)
        self.assertEqual(0.0, figure)

    def test_a_costless_run_reads_near_zero_and_stops(self):
        calls = []

        def run_once():
            calls.append(1)

        figure = aggregated_cpu(run_once, floor_cpu=0.25,
                                max_repeats=8)
        self.assertEqual(15, len(calls))
        self.assertGreaterEqual(figure, 0.0)
        self.assertLess(figure, 0.01)

    def test_interleaved_figures_alternate_in_chunks(self):
        # The interleaved measurement runs its figures in
        # round robin chunks, never one figure's whole batch
        # before the next figure starts: with a chunk of 2
        # and a cap of 4, the call order is 2 of the first
        # figure, 2 of the second, then 2 and 2 again.
        order = []

        def make(name):
            def run_once():
                order.append(name)
            return run_once

        figures = interleaved_cpu(
            {"a": make("a"), "b": make("b")},
            floor_cpu=1000.0, max_repeats=4, chunk=2)
        self.assertEqual(["a", "a", "b", "b", "a", "a", "b", "b"],
                         order)
        self.assertEqual({"a", "b"}, set(figures))
        for figure in figures.values():
            self.assertGreaterEqual(figure, 0.0)
            self.assertLess(figure, 0.01)

    def test_interleaved_figures_run_in_lockstep_past_the_floor(self):
        # A figure that passes the floor in its first chunk
        # keeps running beside a costless neighbour until the
        # neighbour reaches its cap: no stretch of the window
        # belongs to one figure alone, so both run to 8.
        calls = {"busy": 0, "idle": 0}

        def busy():
            calls["busy"] += 1
            began = time.process_time()
            while time.process_time() - began < 0.05:
                pass

        def idle():
            calls["idle"] += 1

        figures = interleaved_cpu(
            {"busy": busy, "idle": idle},
            floor_cpu=0.04, max_repeats=8, chunk=2)
        self.assertEqual(8, calls["busy"])
        self.assertEqual(8, calls["idle"])
        self.assertGreater(figures["busy"], 0.01)
        self.assertLess(figures["idle"], 0.01)


class TheWorkAboveTheBaseline(unittest.TestCase):
    """The decision on the work above one arrival's fixed
    cost, pinned on grid clocks where a run's true cost is a
    fixed part plus a script part, so the decision can be
    checked against the truth. The second supposition these
    tests measure stands in
    docs/infrastructure-documents/project/ladder-cpu-quantization-supposition-2026-12-02.md."""

    TICK = 1 / 64

    def aggregated(self, clock, floor_cpu=0.5, max_repeats=512):
        with mock.patch.object(time, "process_time",
                               clock.process_time):
            return aggregated_cpu(clock.run_once,
                                  floor_cpu=floor_cpu,
                                  max_repeats=max_repeats)

    def clock(self, fixed, script, quantum=None, phase=0.0):
        quantum = self.TICK if quantum is None else quantum
        return _GridClock(quantum, [fixed + script], phase=phase)

    def test_the_hosted_failure_shape_is_a_fixed_cost_over_a_small_plain_side(self):
        # The hosted aggregated figures at step 19, in ticks:
        # a fixed cost of 2.4 ticks in every arrival, a plain
        # script part of 0.3 of a tick and an old script part
        # of 16 ticks. The true script ratio is over 50, the
        # ratio of totals is under 7, and no phase of the grid
        # lifts the total ratio to the bar: the totals cannot
        # carry the decision at this step, at any rounding.
        fixed = 2.4 * self.TICK
        for tenth in range(10):
            phase = tenth * self.TICK / 10
            total_old = self.aggregated(
                self.clock(fixed, 16 * self.TICK, phase=phase))
            total_plain = self.aggregated(
                self.clock(fixed, 0.3 * self.TICK, phase=phase))
            self.assertLess(total_old, 10 * total_plain)

    def test_the_excess_decision_at_steps_20_and_21_holds_across_phases(self):
        # The same fixed cost, with the script parts at their
        # step 20 and 21 sizes (the plain part grows in
        # proportion, the old part with the square): at every
        # phase the work above the fixed cost, each side less
        # the aggregated figure of a cost that is fixed cost
        # alone, decides the same way the true script parts
        # decide, and stands above the bar.
        fixed = 2.4 * self.TICK
        for script_old, script_plain in (
                (45 * self.TICK, 0.5 * self.TICK),
                (112 * self.TICK, 0.75 * self.TICK)):
            for tenth in range(10):
                phase = tenth * self.TICK / 10
                base = self.aggregated(
                    self.clock(fixed, 0.0, phase=phase))
                old = self.aggregated(
                    self.clock(fixed, script_old, phase=phase))
                plain = self.aggregated(
                    self.clock(fixed, script_plain, phase=phase))
                self.assertGreater(old - base,
                                   10 * (plain - base),
                                   (script_old, script_plain, phase))

    def test_the_excess_decision_agrees_with_the_truth_across_grids_costs_and_shapes(self):
        # Grids of 1/32, 1/64 and 1/128 of a second, fixed
        # costs of 0, 1, 2.5 and 6 ticks of the grid in use,
        # phases across the tick, constant and alternating
        # script costs, and true script ratios of 5, 20 and
        # 45: the excess decision and the true decision agree
        # on every shape, above the bar and below it alike.
        for quantum in (1 / 32, 1 / 64, 1 / 128):
            for fixed_ticks in (0.0, 1.0, 2.5, 6.0):
                fixed = fixed_ticks * quantum
                for script_old, script_plain in (
                        (5.0, 1.0), (20.0, 1.0), (45.0, 1.0),
                        (90.0, 2.0)):
                    for phase_frac in (0.0, 0.3, 0.6, 0.9):
                        phase = phase_frac * quantum
                        def figure(script_ticks, phase=phase):
                            costs = [fixed + script_ticks * quantum]
                            clock = _GridClock(quantum, costs,
                                               phase=phase)
                            return self.aggregated(clock)
                        base = figure(0.0)
                        excess_old = figure(script_old) - base
                        excess_plain = figure(script_plain) - base
                        self.assertEqual(
                            script_old > 10 * script_plain,
                            excess_old > 10 * excess_plain,
                            (quantum, fixed_ticks, script_old,
                             script_plain, phase_frac))

    def test_an_alternating_script_cost_reads_the_same_excess(self):
        # A script part that alternates between 2 costs, a
        # high cost at the front, the back and the middle of
        # the cycle: the excess over the fixed cost stands
        # within a tick of the cycle's true mean script part.
        fixed = 2.4 * self.TICK
        cycles = ([30 * self.TICK, 60 * self.TICK],
                  [90 * self.TICK] + [40 * self.TICK] * 3,
                  [40 * self.TICK] * 3 + [90 * self.TICK],
                  [40 * self.TICK, 90 * self.TICK,
                   40 * self.TICK, 40 * self.TICK])
        for costs in cycles:
            clock = _GridClock(self.TICK,
                               [fixed + cost for cost in costs],
                               phase=0.4 * self.TICK)
            figure = self.aggregated(
                clock, floor_cpu=1.5 * sum(fixed + cost
                                           for cost in costs))
            base_clock = _GridClock(self.TICK, [fixed],
                                    phase=0.4 * self.TICK)
            base = self.aggregated(
                base_clock, floor_cpu=1.5 * len(costs) * fixed)
            mean = sum(costs) / len(costs)
            self.assertLessEqual(abs((figure - base) - mean),
                                 self.TICK, costs)


class TheGateHasAnAnswerForEveryMail(unittest.TestCase):
    """Finding F15. 3 shapes of a mail made the gate raise in
    front of the signature, and a message that makes the gate
    raise is never marked: every poll read it again. The gate
    now decides each of them."""

    @classmethod
    def setUpClass(cls):
        cls.payload, cls.job_id = RUNG.honest_job()
        cls.signed = BIND._signed(cls.payload)

    def arrive(self, raw, stopped=False):
        with tempfile.TemporaryDirectory() as folder:
            if stopped:
                PRE.PANIC.arm(folder, " ".join(PRE.PANIC.WORDLIST[-6:]))
                PRE.PANIC.fire(folder)
            try:
                out = PRE.arrive(raw, folder)
            finally:
                if stopped:
                    PRE.PANIC._reset_for_tests()
            return out, PRE.kept(folder)

    def test_an_address_the_library_cannot_follow_does_not_stop_a_job(self):
        for shape, count in (("colons in the sender", 1200),
                             ("comments nested in the sender", 700)):
            out, _kept = self.arrive(
                shaped(shape, count, self.signed, self.job_id))
            self.assertEqual((1, 1), (len(out.executed), out.marks), shape)
            self.assertIn("submitted by (sender could not be read)",
                          out.notes[0])
            # The line that says so is of bounded length.
            self.assertLess(len(out.notes[0]), 400)
            # With a signature that fails, it is refused at the
            # signature like any other, with its 1 record.
            out, kept = self.arrive(shaped(
                shape, count, PRE._turned(self.signed), self.job_id))
            self.assertEqual((0, 1), (len(out.executed), out.marks), shape)
            self.assertIn("rejecting seq 3: bad signature: bad signature",
                          out.notes)
            self.assertIn(PRE.EVENTS, kept)

    def test_a_sender_the_library_returns_as_an_object_is_decided(self):
        # A header with a byte past 127 comes back from the mail
        # library as an object and not as a text. The gate makes
        # it a text before it counts its colons and comments, so
        # each of these is decided: the job runs, and the mail is
        # marked once.
        head = ("Subject: [HOMING-PIGEON] job %s\r\n"
                % self.job_id).encode("utf-8")
        text = ("MIME-Version: 1.0\r\n"
                "Content-Type: text/plain; charset=utf-8\r\n"
                "Content-Transfer-Encoding: 8bit\r\n\r\n"
                + self.signed).encode("utf-8")
        for sender, shown in (
                (b"Jos\xe9 <si@example.com>", "si@example.com"),
                (b":" * 100 + b"\xe9 <si@example.com>",
                 "(sender could not be read)"),
                (b"(" * 20 + b"\xe9" + b")" * 20 + b" <si@example.com>",
                 "(sender could not be read)"),
                (b"\xff\xfe\xfd", "")):
            raw = head + b"From: " + sender + b"\r\n" + text
            self.assertNotIsInstance(
                email.message_from_bytes(raw)["From"], str, sender)
            out, _kept = self.arrive(raw)
            self.assertEqual((1, 1), (len(out.executed), out.marks), sender)
            self.assertIn("submitted by %s" % shown, out.notes[0])
            self.assertLess(len(out.notes[0]), 400)

    def test_a_mail_nested_too_deep_to_read_is_refused_and_marked(self):
        for count in (1200, 20000):
            out, kept = self.arrive(
                shaped("parts nested", count, self.signed, self.job_id))
            self.assertEqual((0, 1), (len(out.executed), out.marks), count)
            self.assertEqual(
                ["seq 3: the mail's shape could not be read"],
                out.notes)
            self.assertEqual({}, kept)
        # Under what the library follows, the job runs.
        out, _kept = self.arrive(
            shaped("parts nested", 500, self.signed, self.job_id))
        self.assertEqual((1, 1), (len(out.executed), out.marks))

    def test_a_stopped_box_leaves_it_as_it_leaves_the_rest(self):
        out, kept = self.arrive(
            shaped("parts nested", 1200, self.signed, self.job_id),
            stopped=True)
        self.assertEqual((0, 0, []), (len(out.executed), out.marks,
                                      out.notes))

    def test_the_mailbox_is_asked_for_it_once(self):
        # 3 polls over 4 mails: a good job, a job whose sender's
        # address is 1,200 colons, a mail of parts nested 1,200
        # deep, and a good job. Each is fetched once and marked.
        jobs = []
        for at in range(4):
            job = copy.deepcopy(self.payload)
            job["job_id"] = "ladder-%d" % at
            jobs.append(BIND._signed(job))
        raws = [
            shaped("colons in the sender", 0, jobs[0], "ladder-0"),
            shaped("colons in the sender", 1200, jobs[1], "ladder-1"),
            shaped("parts nested", 1200, jobs[2], "ladder-2"),
            shaped("colons in the sender", 0, jobs[3], "ladder-3")]
        box, ran, notes = polls(raws, 3)
        self.assertEqual([1, 1, 1, 1], box.fetched)
        self.assertEqual({0, 1, 2, 3}, box.seen)
        self.assertEqual(["ladder-0", "ladder-1", "ladder-3"], sorted(ran))
        self.assertEqual([], [note for note in notes
                              if "worker raised" in note])

    def test_the_gate_returns_at_every_step_of_the_3_shapes(self):
        # The ladder that met the finding: each shape on the
        # series to step 19, 4,181 levels. The data inside is
        # that the gate returns, marks the message, and writes
        # lines of bounded length.
        steps = series(4181)
        self.assertEqual(4181, steps[19])
        for shape in SHAPES:
            ran = []
            for step in range(20):
                out, _kept = self.arrive(shaped(
                    shape, steps[step], self.signed, self.job_id))
                self.assertEqual(1, out.marks, (shape, step))
                self.assertLess(sum(len(note) for note in out.notes), 1000)
                ran.append(len(out.executed))
            if shape == "parts nested":
                # Read while the library follows the nesting,
                # refused past it.
                self.assertEqual([1] * 16, ran[:16], shape)
                self.assertEqual([0, 0], ran[18:], shape)
            else:
                self.assertEqual([1] * 20, ran, shape)


class TheFuzzersReadersOnTheLadder(unittest.TestCase):
    """The ladder's next place: the readers the fuzz driver
    holds to their contracts. The driver varies a shape at a
    size of at most 16,384 bytes. The ladder holds a shape and
    climbs its size."""

    def test_the_driver_s_ceiling_is_under_the_doors(self):
        from runner.tools import de_dust_corpus as dust
        self.assertEqual((16384, 16384), (dust.MAX_TEXT, dust.MAX_PAYLOAD))
        # The gate target joined the corpus with the v4 work, so
        # the driver now holds 31 targets. The count is pinned
        # together with the exact set in the family below, so a
        # target that arrives or leaves without moving this pin
        # fails by name instead of by a bare number.
        self.assertEqual(31, len(dust.TARGETS))
        steps = series(CAP)
        # The ceiling lies between steps 21 and 22, so the 9
        # steps from 22 to 30 are sizes under the cap that the
        # driver never makes. The cap is 64 times the ceiling
        # and the job door 256 times.
        self.assertLess(steps[21], dust.MAX_TEXT)
        self.assertGreater(steps[22], dust.MAX_TEXT)
        self.assertEqual(9, sum(1 for size in steps
                                if dust.MAX_TEXT < size <= CAP))
        self.assertEqual(64, CAP // dust.MAX_TEXT)
        self.assertEqual(256, JOB_DOOR // dust.MAX_TEXT)

    def test_the_target_set_is_exactly_the_named_31(self):
        from runner.tools import de_dust_corpus as dust
        self.assertEqual(
            {"address", "board", "board_mail", "board_ops", "channels",
             "cloud", "collect", "crypto", "dtls", "dtls_hostile",
             "dtls_session", "edge_subject", "gate", "inbox", "keydir",
             "local", "local_inbox", "mail", "manifest", "names",
             "queries", "query", "race_board", "race_stash", "race_state",
             "secret", "stage", "stash", "v2", "v2_mail", "wire"},
            set(dust.TARGETS))

    def test_every_target_carries_files_a_check_and_seeds(self):
        from runner.tools import de_dust_corpus as dust
        for name, target in dust.TARGETS.items():
            with self.subTest(target=name):
                self.assertTrue(target["files"])
                self.assertTrue(callable(target["check"]))
                self.assertTrue(callable(target["seeds"]))

    def test_the_gate_target_stands_in_the_corpus(self):
        import os
        from runner.tools import de_dust_corpus as dust
        gate = dust.TARGETS["gate"]
        self.assertEqual("check_gate", gate["check"].__name__)
        self.assertEqual("seeds_gate", gate["seeds"].__name__)
        self.assertEqual(
            ["mail.py", "mailbox.py", "runner.py"],
            sorted(os.path.basename(path) for path in gate["files"]))

    def test_4_readers_that_bar_a_long_text_decide_at_every_step(self):
        from runner.tools import de_dust_corpus as dust
        # The driver keeps 1 temp folder for the process. A test
        # that asks its readers removes the folder when it ends.
        self.addCleanup(dust._remove_own_tmp)

        def climb_all():
            climbed = []
            for name in ("names", "address", "keydir", "stage"):
                target = dust.TARGETS[name]
                seed = next(seed for seed in target["seeds"]()
                            if list(texts_of(seed["data"])))
                for path in list(texts_of(seed["data"]))[:2]:
                    for unit in ("a", "\n", '"', "{"):
                        climbed.append((name, unit, reader_ladder(
                            dust, name, seed, path, unit)))
            return climbed

        # The driver asks its readers inside its own rig.
        climbed = dust._with_rig(climb_all)
        self.assertGreaterEqual(len(climbed), 16)
        for name, unit, rows in climbed:
            self.assertEqual(24, rows[-1]["step"], (name, unit))
            self.assertEqual(46368, rows[-1]["size"])
            for row in rows:
                self.assertIn(row["verdict"], ("accepted", "refused"),
                              (name, unit))
            # A bar on the text's length stands in front of the
            # reader's work, so the time does not rise.
            self.assertLess(max(row["time"] for row in rows), 0.5,
                            (name, unit))


class ThePageRecordsTheMeasure(unittest.TestCase):
    """The figures this module holds are the page's."""

    def test_the_page_states_what_was_counted_and_run(self):
        page = MODELS._flat(PAGE)
        for stated in (
                "| is in proportion to the size | 1 | 1.00 |",
                "| grows with the square | 2 | 1.89 |",
                "| is in proportion to the size | 4.24 |",
                "| grows with the square | 17.94 |",
                "| Rows, steps 3 to 15 | 31,460 | 31,460 |",
                "| Kinds of row | 14 | 14 |",
                "26,620 rows, 0 differences",
                "30,976 cases",
                "**Every row is 1 of 14 kinds.**",
                "in all 784 cases",
                "| 2,420 families, steps 3 to 10 | 19,360 | 0 |",
                "each of the 16 ways in | 12,544 | 0 |",
                "| All | 44,588 | 0 |",
                "3,333 read, 3,334 refused",
                "signal 11 at step 23",
                "2,139 families",
                "168 families",
                "from 2.31 to 3.34 times the mail",
                "| Colons in the sender's address | 986 | 2,986 | 2,000 | 1 |",
                "| Parts nested inside parts | 981 | 2,981 | 2,000 | 1 |",
                "no input it makes is over 16,384 bytes",
                "That is 224 cases, whatever the size."):
            self.assertIn(stated, page, stated)
        self.assertEqual(31460, 22 * 22 * 5 * 13)
        self.assertEqual(30976, 22 * 22 * 4 * 16)
        self.assertEqual(26620, 22 * 22 * 5 * 11)
        self.assertEqual(19360, 2420 * 8)
        self.assertEqual(44588, 19360 + 140 + 2 * 12544)
        self.assertEqual((12544, 784, 224),
                         (14 * 4 * 14 * 16, 14 * 14 * 4, 14 * 16))
        self.assertEqual(2139, 3 * 167 + 9 * 182)
        self.assertEqual(168, 12 * 14)


if __name__ == "__main__":
    unittest.main()
