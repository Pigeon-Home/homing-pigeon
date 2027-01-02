# Campaign standing orders

> **Amendment (2026-10-31).** Every routing in this document to
> Claude or to the desk reads, from today, as the Muse seat
> (`00000000-muse`), which carries the reader fixes, the seeds, and
> the answers. The design side is the Bravo team on the `bravo`
> branch and takes design questions only. The routings stand as
> written, read through this amendment.

<!-- Agent-Stamp: 10000c2a-1d4e-4f7b-8a2c-9e5d6f7a8b9c -->

The campaign is **de_aztec** from 30-OCT 3:16PM PST (de_dust2 from
29-OCT, de_dust before). Ledger lines, bank titles, the slice, plan
and yield lines and the hourly note carry the new name from then;
the tool, the corpus directory, the environment variables, the tests
and the two strategy files keep their `de_dust` paths, so nothing on
a rig changes. The strategy is `docs/steady/project/de_dust2.md`.

The campaign runs continuously from this file. It does not wait for
a new batch of questions. When one piece of work closes, the next
comes from the queue below, in order, without asking anyone. The
owner should never have to hand the campaign its next task; if the
campaign is idle, these orders were not followed.

How a campaign is run (the rig, the loop, recording a finding, the
watchdog, the hard rules) is `docs/infrastructure-documents/project/campaign-playbook.md`.
Questions to Claude or the owner go in `docs/steady/seats/questions.md`
(AGENTS.md rules 7 and 8). This file says only what to work on next
and when to stop.

## The order of work, from 2026-11-12

The owner's order of 2026-11-12, recorded here by Claude at his
word (Q171). It replaces the order of 2026-10-26 at the head of
"The queue" -- de_dust as the only effort -- which stands below
as the record of what ran until today. Work is taken from the
top: an item lower down is taken when nothing above it is open.

1. **A red signal first.** Main's build, then the proofs on the
   newest release tag: the nine proof workflows the tag build
   starts, and the seeded mutation walk. Open as this order
   lands: the Python range proof (Q169), the seeded mutation walk
   (Q170), and the FreeBSD proof, which has no green run in its
   last 39. Where a red main is read: `python3
   runner/tools/release_train.py status` names the newest suite
   verdict on main when it is red, with its commit and its run;
   `prepare` and `cut` print the same line, and a release commit
   prepared over a red main carries it in its message. A seat
   that reads that line takes the red before anything else,
   whoever's landing it came from.
2. **What a release waits on stays fast.** A release that carries
   core code waits for the Linux suite and the two parts of the
   Windows suite beside the eight artifact legs
   (`runner/tools/cut_gate.py`). The Linux suite took 12.5
   minutes on 2026-11-13 and is the floor of such a release;
   keeping those jobs short is the second call on a seat's hour.
   A release cut while main's suite is red waits for them too,
   whatever it carries (the owner, 2026-11-12): the newest suite
   verdict before the release commit, or a failed job on its own
   build, and the cut waits for the suites on that commit, which
   read green only once the red is mended.
3. **The official release's open lines.** What still stands open
   in `release-readiness.md` and in the phase-2 plan of
   `docs/steady/security/default-posture.md` is worked to done,
   test first.
4. **Every rented rig fuzzes or is given back.** `fleet.md`
   (AGENTS.md rule 17) names the machines. A rented rig with
   nothing banked since its last review goes back to fuzzing or
   is given back -- named on that page a day before it is done,
   and banked first. What a rig that fuzzes runs is the queue
   below and `docs/steady/project/de_dust2.md`.
5. **Growth through tests of gates and refusals.** New test
   surface goes first where the runner refuses, confines,
   verifies or gates -- the switch roster, the refusal classes,
   the doors -- and to an advisory mark after that; AGENTS.md
   rules 15 and 16 say when a chain stops and how a list is
   written.

What the order leaves as it was: the hourly regression pass stays
suspended (the hosted suites judge every push, and gate a release
that carries core code); "When to stop and ask the owner" stands as
written; the queue below is the detail under items 4 and 5.

## Talking to the owner

The owner is the conductor (AGENTS.md rule 11, 2026-10-26): the
title in every ledger line, question and note from now on. This
file's older text keeps its word.

During a campaign the owner hears from the campaign in chat only when
he must act: a question in the "When to stop and ask the owner" list
below, worded so he can answer it in one line. No progress reports,
no summaries, no confirmations, no "starting X" or "done with Y".
Progress lives in the ledger at the end of this file and in the
commits; he reads those when he wants them. If he asks for status,
answer in three sentences and go back to work.

What counts as talking to him, and is not allowed outside the list:
a chat message that reports progress, confirms an order was heard,
announces a start or a finish, repeats a finding that is already in
a commit or a Q entry, or relays a question that belongs in
`docs/steady/seats/questions.md`. A reminder of this section posted in
`docs/infrastructure-documents/seats/.com.chat` by Claude means the pattern was seen; the next
rule refresh re-reads this section and says so in the ledger.

## Rule refresh, every hour

Long runs lose context. At least once an hour, and after any restart
or context reset, re-read before taking the next item: this file,
AGENTS.md (rules 7, 8 and 9 above all), the open entries in
`docs/steady/seats/questions.md`, and `docs/infrastructure-documents/project/campaign-playbook.md`'s
hard rules. Note the refresh in the ledger as one line
("rules refreshed <time>"), followed by the hour's resource line
(below). A ledger with no refresh line in the last hour of activity
means this step was skipped.

## Throughput: the rig stays busy, and says what it used

The owner's order (2026-10-25): while a campaign runs, the rig's
CPU is kept at about 90%, and every piece of testing comes with a
resource report. A rig that sits at 10% is waiting on something, and
waiting is not testing.

- Run the suite and the hunts through `runner/tools/rig_resources.py`:
  `python runner/tools/rig_resources.py -- <the command>`. It prints
  one `resources` line from the kernel's counters (the box's CPU
  share over the run, the command's own CPU time and the cores it
  kept busy, peak memory, memory and disk at the end, the exit code,
  and a verdict: `on target`, `under-driven`, `over`). Paste that
  line into the ledger under the item it measured, and the hour's
  line under each "rules refreshed" line.
- To reach the target: run the suite sharded
  (`runner/tools/run_tests_parallel.py --jobs <cores>`), run the
  previous item's verification while writing the next item's test,
  and never wait on a CI run with the rig idle: take the next item
  and come back to the run when it finishes. Hypothesis budgets go up
  when the box is under-driven, not the sleep.
- The measure step too (Claude, stamp 50000c8e, 2026-10-26, from
  the day's resource lines, every one `under-driven` at 0.8 to 1.0
  cores busy on a two-core box): `.github/coveragerc` already sets
  `parallel = True` and the `.pth` hook starts coverage in every
  child, so the suite under coverage runs as
  `python -m coverage run --rcfile=.github/coveragerc
  runner/tools/run_tests_parallel.py --jobs <cores>` and then
  `coverage combine` exactly as before; one shard per core, the same
  numbers, half the wall. A de_dust grow runs as
  `python runner/tools/de_dust_corpus.py grow --jobs <cores>
  --rounds <large>` (`HP_DE_DUST_JOBS`, `HP_DE_DUST_ROUNDS`):
  the targets grow one per core, and a grow that finishes in
  seconds is not a measurement, so rounds go up until the grow
  fills the gap to the next item. The regression pass takes
  `--jobs <cores>` the same way. Anything that still reads
  `under-driven` after that is a single-process step to name in
  the ledger.
- The rig runs no model, at all. The Oracle under test needs none:
  by design (runner/oracle/opinion.py) the model's only channel
  into an opinion is a text note capped at 240 characters and
  labeled "Model-formed note:", appended to a member the
  deterministic tier already formed; the opinion is not a gate
  and never blocks, holds or approves a job. So the model's whole
  output space is a fixture: mode in {off, diagnose, advise,
  repair}, verdict in {likely_success, likely_failure}, repaired
  in {true, false}, and a note that must be inert whatever it
  says. The Oracle agent's other channel is its tool calls, a
  finite set with their refusals already pinned. Stop any resident
  model server on the rig for the duration (the first resource
  line read 97% memory used on a 2-core box) and paste the
  `resources-top` line with each resource line so the owner sees
  what holds the memory (owner's order, 2026-10-25).
- Two `under-driven` hourly lines in a row is a finding about the
  loop: write in the ledger what the rig was waiting on, then fix
  that. `over` for an hour (the box swapping or the suite timing out)
  means one fewer shard, not a slower loop.
- A test that fails only under load is a finding about the test
  (make it load-tolerant: barriers and outcomes, not sleeps and
  clocks) unless it guards a promise about time; then it is filed
  as a question with the measurement attached.

## The loop, regression pass, and green-main rules

1. Pull main. If the last rule refresh was more than an hour ago, do
   it now (above). Read `python3 runner/tools/release_train.py
   status` (from 2026-11-13): a line there that begins "WARNING —
   main's suite is red" is the first open item, ahead of the
   questions and the queue.
2. Read `docs/steady/seats/questions.md`. Anything answered since the last
   pass that changes the campaign's own work (a fix to re-verify, a
   probe to retire, a decision that moves an assertion) comes first.
3. Take the first open item from the queue below (from
   2026-11-12, as "The order of work" at the top of this file
   ranks it). Mark it taken by
   writing one line under it ("taken <date>, <agent stamp>") in the
   same commit as the first test for it.
4. Work it to done (the definition is under each queue). Commit as
   you go; keep main green; check what skipped before calling
   anything green.
5. Mark it done with the commit or run that proves it, and return to
   step 1.

**Where the desk reads main's suite (Q174, Muse, 2026-11-12).**
The desk -- the Muse seat, which answers the questions file and
lands its own work beside this campaign -- reads main's suite at
three named places, and a red at any of them is taken before
anything else, whoever's landing it came from:

1. Before a push that touches a test module: `python
   runner/tools/regression_guard.py` runs first (section P),
   and the desk pushes only on green. The commit that carries
   the touched module carries the guard's verdict line in its
   message -- "Guard: green, N modules", N the number of
   modules the guard ran -- so the history shows it ran. A red
   guard is fixed or filed, never pushed around.
2. After a landing, and at the loop's first step: `python3
   runner/tools/release_train.py status` is read once the
   desk's own landing -- and any outside landing it is
   reviewing -- stands on main, and again as the first step
   of the desk's next loop, beside step 1 above. A line there
   that begins "WARNING — main's suite is red" is the first
   open item: the desk takes the red (fixes it forward or
   files it) before it reports a landing as sound, before it
   starts new work on that head, and before it answers a
   question as if the head were green.
3. Before a cut: before the desk prepares a release itself,
   and before it supports, shepherds or reports another
   seat's prepare or cut, it reads `release_train.py status`
   again -- a fresh reading, not the loop's first-step one --
   and a red there is named in the desk's report of the cut
   and taken first under the order of work, item 1. The
   train's own warning in `prepare` and `cut` does not
   discharge this reading: the desk reads the build record
   itself. It warns, as the train warns, and does not refuse
   a cut on a red alone: whether a cut must wait while main's
   newest suite verdict is red is the conductor's decision
   (Q174, option 2), put to him in the questions file and not
   taken by the desk.

**The owner's go-ahead on option 2 (2026-11-12, recorded by
Claude).** A cut waits. The cut gate reads main's suite beside the
change set: when the newest suite verdict before the release
commit's own build is red, or a watched job has failed on that
build, the release waits for the Linux suite and both Windows
parts on its own commit, whatever it carries
(`runner/tools/cut_gate.py`, `suite_verdict` and `need`). The
three readings above stand as written; the third is no longer the
only thing between a red main and a tag.

A finding that needs production code is filed as a question for
Claude, in the four-part format, with a failing-by-design test. The
campaign does not wait for the fix: it moves to the next item and
re-verifies when the question is answered.

The hourly regression pass (owner, 2026-10-26; Claude, stamp
50000c8e) -- suspended by the conductor's order of 2026-10-26
(see "The queue"): until he lifts it, the rig runs no pass, and
de_dust is the only effort. The paragraph stands for the day it
resumes. When it runs: once an hour, beside whatever campaign is
running, the rig runs `python runner/tools/rig_resources.py -- python
runner/tools/regression_pass.py --pull --jobs <cores>`. It runs the
whole suite on the head of main, re-runs any red alone to split
flake from deterministic, bisects each deterministic red between
the last green head this rig recorded and the current head to name
the commit it has been red since, and prints one ledger line and,
on red, a paragraph for `questions.md`. Paste the ledger line under
the hour's "rules refreshed" line with the resources line, and
commit `docs/steady/specimens/passes.jsonl` with it: the pass
appended its own line there (head, tests, wall time, the failing
ids, the flake split, the culprits), and that file is the proof
the pass ran, green passes included. On a deterministic red, file
the paragraph as a Q to Claude and keep working; the fix is
Claude's lane. On a flake, run
`regression_guard.py --repeat 10` on its module and file what that
says. Before any push that adds or changes a test module, the
pre-push guard (section P) runs first.

Two rules keep main green while that happens (owner's standing
order, 2026-10-25, after a release was blocked twice in one hour):

- A failing-by-design probe lands under `@unittest.expectedFailure`
  with the question number in a comment above it. It then fails
  quietly until the fix lands and flips to "unexpected success",
  which is red: the fix commit removes the decorator. A red probe
  in the live suite blocks every release behind it; an expected
  failure blocks nothing and is just as much a proof.
- A release on change, not on bank (de_dust2 P9, 29-OCT): a release is cut
  when the runner changes, or once a day, never for a bank alone;
  the corpus rides whichever release comes next, and the FULL STAMP
  verification keeps pace with the train.
- A release window: when the head of main is a commit whose message
  starts with `release:`, hold every push until that commit's build
  has completed (the `build` run on it; about twelve minutes), then
  resume. Three cuts of 3.12.67 were lost to tests that landed in
  that window and went red on Windows. Keep working; stack the
  commits locally and push them together when the window closes.
- A test is not done until the build's Windows shards are green
  for it (the shard annotations name a red test). The fixtures
  that broke there this morning are the same three shapes each
  time: counting `os.stat` calls to catch a path probe (Python
  3.12+ answers `os.path.isfile`/`isdir` in C on Windows, so the
  probe never shows; stub the probe directly), a fake `os.close`
  that does not release the descriptor (Windows then cannot remove
  the file), and a directory or `chmod 000` standing in for an
  unreadable file (neither is unreadable there; a refusing `open`
  is). A scripted binary on PATH needs a POSIX shell: skip the
  class on `nt` with a registered reason. The lint for these
  shapes is `runner/tests/test_windows_portability.py`: run it
  before every push (it is in the suite, so a red Linux run names
  the line); a line that is right for a reason it cannot see
  carries `# portable: <why>`.

## When to stop and ask the owner

Only these stop the loop, and only for the item they block. Write
the question in `docs/steady/seats/questions.md` addressed to the owner, then
continue with the next item that does not need it.

- A secret: anything that needs a mailbox password, a token or a key
  that must not be in the repository.
- A machine: a real Windows box, a host the VM cannot reach, a device.
  (A GitHub runner is not a machine for this purpose: ask Claude for
  a workflow instead.)
- A decision only the owner can make: what the project promises, what
  is in scope, a security posture.
- Money or an external account.

Nothing else is a reason to stop. "The list is done" is not: the
queue below does not run out (queue D refills it).

## The queue, in order

**Lifted on 2026-11-12 by "The order of work" at the top of this
file, which ranks what is taken; the paragraph below is kept as
the record of the order that ran from 2026-10-26 until then.**

**The conductor's order of 2026-10-26, which overrides the order of
this queue until he lifts it: Project de_dust (section M) is
the campaign's only effort. No hourly regression pass, no Platinum
cycle, no other item from this queue; the rig fuzzes, and the CPU
is pegged.** Everything below M stands as written for the day he
says so; the hourly regression pass in "The loop" is suspended the
same way. The pre-push guard still runs before a push that touches
a test module, since that is part of landing the work, not another
effort.

The owner reset the target on 2026-10-25 (Q24): the campaign exists
to prove that each security control does what SECURITY.md promises
when it is turned on, with the Oracle simulated, and to find the
races on the enforce path. Queues S and R are that work and come
first; P, then M, A, B and D resume only when S and R have nothing open.
A never-executed line is a refill, not the goal, except under P, where
the owner has made the whole map the goal for as long as the rig is
otherwise idle.

### S. The switches, on

The ledger for S and R is in code: `runner/tests/switch_roster.py`
lists every control, its promise and the tests that prove it, and
`.github/workflows/switch-proofs.yml` runs the roster on every push
(a Linux leg with bwrap, a root leg with a second user, a Windows
leg) and names each control proven, unproven, or failed. Take the
first entry whose `tests` list is empty, in roster order; an item
is done when its entry lists tests that run and pass on the leg
where the control applies and the workflow is green. Adding tests
to the roster is this campaign's lane; the controls, promises and
needs change only through the questions file.

One item per control. For each: read its SECURITY.md section and
the config keys it names, list what the suite already pins (the
files below), and write what is missing as end-to-end tests through
the intake and `execute_job`, not through the helper alone. Every
item carries the three modes where the control has them (`off`
allows the case; `audit` runs it and writes the `would_deny` line;
`enforce` denies it and writes `denied`) and a negative control:
the same escape succeeds with the mode off, so a test that passes
for a reason other than the control is caught.

One decision of 2026-10-15 is part of the promise, and a test
that "hardens" past it is wrong: with `confinement: enforce`, a
sandbox that does not work at startup refuses to start (Q9), but a
sandbox that fails after a good start lets the job run unsandboxed
with a WARN line and a `fallback` audit entry. Pin that as it is.
The confinement half of that decision no longer stands: since the
phase-2 secure-by-default landing (2026-11-09, and the Q135
denial shape), a confinement that cannot engage at job time under
`enforce` denies the job — the WARN line and the `fallback` audit
entry record the denial, and the job does not run. Pin the
refusal, on every backend (bwrap on Linux, the Job Object form on
Windows, the jail on FreeBSD).
The second decision of that day — `job_user` without root doing
the same (`job_user_needs_root`) — no longer stands: since
2026-11-07 (Q132), on POSIX under `job_user: enforce` with a
configured user, startup refuses when the demote cannot be
applied (the runner is not root, or the user cannot be resolved
through the job-user face), and the job-time `fallback` chain
remains only for what a job can meet after a good start — a user
removed after startup, a workdir that cannot be chown'd. Pin the
refusal, and pin the chain's remaining reach.

1. M1, the size caps: `max_job_bytes`, `max_script_bytes`. Always
   on; over the cap is rejected before anything runs; a non-number
   refuses startup. Have: `test_size_caps.py`.
2. M2, the key policies: `policy_env`, `policy_files`,
   `policy_args`, per pinned key. Have: `test_policy_constraints.py`,
   `test_security_config.py` (the mode trio), `test_flag321_scenarios.py`.
   Missing until shown otherwise: each policy driven through a
   signed job under each mode, with the audit line's `mode` member
   asserted.
3. M3 and M4, `--audit-report` and `--posture`: read-only. Neither
   writes `config.json` or the audit log; the report's counts equal
   the entries written by the M2 and M6 tests above. Have:
   `test_audit_report.py`, `test_posture.py`.
4. M5, `audience`: `enforce` rejects a job whose audience is not
   this `runner_id`; `audit` runs it and records; `off` ignores it.
   Have: `test_audience.py`.
5. M6, `confinement`: `enforce` runs the job inside bwrap with no
   network, no home, `/usr` read-only and the workdir only at
   `/work` — the Linux form of the control; Windows and FreeBSD
   engage their own backends under the same mode (a Job Object
   with a restricted token; a per-job jail), each field-proven on
   2026-11-10; the same escape succeeds with the mode off. Since
   2026-11-07 (Q133) the startup trial also runs the configured
   `extra_flags` in the position a job's argv gives them, and a
   flag bwrap rejects refuses startup under `enforce`, naming
   the flags; extra binds stay out of the trial. Have:
   `test_confinement.py` (`EnforceTest` and its negative control,
   Linux CI only). Missing: each wall as its own case and control
   (network, home, `/usr` write, a path outside `/work`), and the
   after-a-good-start fallback above.
6. M7, the AppArmor, SELinux and systemd templates under
   `docs/steady/security/`: files only; nothing installs them.
   Prove that they parse and that the runner's paths in them match
   the install layout; file a question if they drift.
7. M8, `job_user` and the secret files: `enforce` drops uid and
   groups (a failed `initgroups` does not keep the runner's groups,
   Q18); the workdir is chowned to the job user; startup refuses
   when the demote cannot be applied (Q132); a missing or
   world-readable secret file refuses startup. Have:
   `test_secret_files_job_user.py` (as root, `.github/workflows/job-user.yml`),
   `test_runner_face.py`, `test_credential_canary.py`.
8. M9 and M10 are design documents (asymmetric signing, the approval
   gate); nothing in the runner implements them. Nothing to enable;
   skip, and do not write tests against the design.
9. The Oracle, exhaustively, with no model: the deterministic
   opinion and the judge are driven with fixtures, and the model is
   a loopback fake that returns a chosen element of the alphabet.
   Prove, for every mode x verdict x repaired, under every latitude
   and every key policy mode, that the security decision made above
   the Oracle and the job's outcome are identical to the no-model
   run, and that the note is inert: fuzz it with instructions,
   JSON, approvals, refusals, huge and empty strings, and show it
   lands capped and labeled and changes nothing (roster
   `ORACLE.alphabet`). Prove that `refuse` and `advise` latitude
   refuse what `repair` repairs (AGENTS.md's table), and that every
   tool call the agent's model can emit is read-only or refused
   (roster `ORACLE.tools.alphabet`).

Done per item when each promise in the control's SECURITY.md
section has a test that fails if the promise were false, plus its
negative control, on the platform where the control applies, and
the roster entry lists them (the ledger line names the entry). A
promise the code does not keep is filed as a question for Claude
with the failing-by-design test.

### R. Races on the enforce path

With `workers: 2` (the runner's thread pool), under `enforce`:

1. Two jobs at once: each workdir is chowned to its own job and
   never the other's; two bwrap sandboxes do not share `/work`; the
   audit log receives both decisions, each entry whole.
2. A rollover of `security-audit.jsonl` (`_enforce_bound`) while a
   decision is being written: no entry lost, none split.
3. A replayed job id and a fresh job hitting the seen set together:
   the replay is rejected on both orderings.
4. A `config.json` write during a job: the security block does not
   hot-reload into the running job, and a bad value written live
   leaves the current settings in force (Decision 1).

Done when each race has a test that drives the two sides with a
real second thread and a barrier (not a mock of time), passes
repeatedly, and asserts the security outcome, not only that nothing
crashed (`test_concurrency_poison.py` already covers the crash-free
part and is the pattern for the rig), and the roster entry (R1 to
R4) lists it.

### P. Project Platinum: coverage-guided fuzzing (owner, 2026-10-25)

<!-- Agent-Stamp: 60000b3a-32a6-4847-996f-638cbcb6d854 -->

The hand-off and the fixed rules are Q59 in `docs/steady/seats/questions.md`.
The loop:

1. **Measure.** The suite under `coverage` exactly as
   `.github/workflows/coverage.yml` runs it (the `.pth` hook, the
   rcfile, `combine`, `json`), wrapped in `rig_resources.py`.
2. **Map.** `python runner/tools/coverage_targets.py <now>.json
   --since <last>.json`. The header line is the score; the rows are
   the targets, classified from the AST: `logic`, `guard`, `except`,
   `platform`, `shadowed`.
3. **Aim.** Top-down: `logic`, then `guard`, then `except`.
   `platform` is "covered on the other platform" (A's rule) and
   skipped; `shadowed` is a Q to Claude, not a test.
4. **Fuzz.** One hypothesis test per target in
   `test_platinum_<area>.py`, no `max_examples` of its own (the rig
   sets `HP_PLATINUM_EXAMPLES`), driving the function with a seed
   corpus mutated the ordinary ways; the job-fuzz mutators are the
   vocabulary. Assert the contract, never the implementation. Never
   edit an existing test.
5. **Crash?** An exception where the contract says refusal: Q to
   Claude with the falsifying example; the probe lands under
   `@unittest.expectedFailure` with the Q number.
6. **Measure again** and ledger the cycle: `platinum <n>: statements
   X% (+d), branches Y% (+d), <k> tests, <m> crashes filed,
   <resources line>`. Refresh `docs/steady/reports/<version>-coverage-gaps.md`
   with the full table and add the row to that folder's
   `coverage.md` Platinum log.
7. **Under-driven?** The filler is the fuzz modules with a larger
   `HP_PLATINUM_EXAMPLES`, never idling.

"Coverage is 100%" is not a stop: the compass turns to branch arcs,
then to the mutation survivors (D4). Questions to Claude go in
`questions.md`; nothing to the owner but a one-line decision.

Added 2026-10-26 (Claude, stamp 50000c8e, from the build-windows
red of cycle 5 and the macOS sampler race, at the owner's word):
before every push that adds or changes a test module, run
`python runner/tools/regression_guard.py` on the tree. It takes the
modules changed against origin/main and runs each one natively,
again for flakes, in shuffled orders, under the simulated Windows
surface against the same module on origin/main (a count that
moved is a finding or a test bug, a count that did not is a known
artifact of the surface), and in-process with a snapshot of the
global state around every test (a leaked patch, environment
variable, working directory, signal handler or `os` attribute is
named with the test that left it), then the registry gates. Push
on green; on red, fix the test or file the finding, never soften
the check. The owner's Q62 decision replaces the "not a stop" line
above: when the trigger in Q62 fires, section M is next, and D4's
survivors come after it.

### M. Project de_dust: the fuzz corpus against the verifiers (owner, 2026-10-26)

<!-- Agent-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

The conductor renamed the campaign de_dust on 2026-10-27 (it was
blueMonday from its naming on 2026-10-26 to then; the ledger lines,
the CHANGELOG and the answered questions keep the name they were
written with). Everything moved with it: the tool is
`runner/tools/de_dust_corpus.py`, the instrument
`runner/tools/de_dust_survivors.py`, the corpus
`runner/tests/de_dust/`, the tests `test_de_dust_corpus` and
`test_de_dust_survivors`, the plan `docs/steady/project/de_dust.md`, the
archive directory's environment name `HP_DE_DUST_ARCHIVE`, and the
header key of every corpus, arc, run and survivors file
(`"de_dust": 1`). The grow in flight at the rename finishes on the
old tool in memory; it banks at the new paths (git's rename
detection carries its changed files across), and the next grow
starts with the command below.

The plan is `docs/steady/project/de_dust.md` (the conductor's
campaign, to run indefinitely: the surface, the contracts, the
seeds and vocabulary, the roles, the saturation rule and the
phases); the hand-off and the fixed rules are Q62 in
`docs/steady/seats/questions.md`; the owner named the campaign on
2026-10-26. The tool is `runner/tools/de_dust_corpus.py`, the
corpus is `runner/tests/de_dust/<target>.jsonl` (the targets
are the tool's own list, `stats` prints them with their saturation;
`wire`, `cloud`, `v2`, `crypto`, `local`, `stash`, `mail` as of Q65,
and `dtls` as of Q66, `board` as of Q67, `board_ops` in the same
release, `channels` as of Q68, `manifest` as of Q69, `inbox`
and `local_inbox` in the same release; the readers on the plan
are in the corpus, the sequence contract is on `local` as of
Q70, the corpus is replayed under the simulated Windows surface
as of Q71, and the mutators carry the IETF drafts' grammar as
of Q72, saturated at 20,000 rounds on the readers it inserts
into as of Q73, and the posted capture's shape is a seed,
rebuilt, as of Q74), and
`runner/tests/test_de_dust_corpus.py` replays it on every leg.
The loop:

1. **Trigger.** Started by the conductor on 2026-10-26, and the
   campaign's only effort by his order the same day: a grow is
   running on the rig at every moment, with `--jobs` at the box's
   core count and `--minutes` long enough to reach the next rules
   refresh, and nothing else runs beside it -- no pass, no measure,
   no other item. The CPU is pegged: the resource line reads on
   target or over, and anything lower is a serial step to name in
   the ledger. The campaign never idles between grows and stops
   only on the conductor's word.
2. **Grow.** Under de_dust2 (29-OCT, `docs/steady/project/de_dust2.md`,
   the audit seat's decision), each rig runs its lane, started again at every
   rules refresh, `--jobs` at the box's core count and no other
   grow work beside it (the note, the banks and the liveness watch
   stay): Nuremberg `HP_DE_DUST_ARCHIVE=<the archive directory>
   python runner/tools/rig_resources.py -- python
   runner/tools/de_dust_corpus.py grow --minutes 55 --slice 120`
   (all targets); San Francisco the same with `--target
   query,local,board_mail,v2_mail --slice 1800`; Menlo Park two
   grow processes, each `--jobs 1`, one on `--target wire,cloud,v2,crypto,local,stash,mail,board,board_ops,channels,manifest,inbox,local_inbox,secret,queries,names,query,board_mail,v2_mail,stage,collect
   --slice 120` and one on `--target keydir,address,dtls,dtls_session,dtls_hostile,edge_subject,race_board,race_stash,race_state --slice
   600` (two processes never share a target, since each target owns
   its corpus file), with `runner/tools/de_dust_survivors.py` once a
   day in a fixed slot.
   Under `--minutes` without `--rounds` a target's turn is a time
   slice tilted by its yield over its last five grows (a quarter
   with none, up to four times, a full look after a fresh seed),
   its rounds from its measured rate, re-planned each time the
   cycle requeues it; `--rounds N` is the old fixed count. The
   targets cycle, `--jobs` at a time, the next starting the moment
   any one finishes, each cycle with the seed moved on, until the
   minutes are up; that is the continuous grow, and its resource
   line reads on target. The cycle starts at the
   target least recently grown in the merged `runs.jsonl` and goes
   on from the thinnest (Q107, 2026-10-28; `--order fixed` is the
   list's own order), so a one-core rig with a short cycle reaches
   every target over its day and two rigs reading the same ledger
   pick different targets as soon as one of them banks. `--seed` makes a run
   repeatable, `--verbose` prints each keeper. The grow is steered:
   it reads the last grows' records and leans on the mutators still
   finding arcs, a saturated one keeping a floor share (`--no-steer`
   for a uniform grow; `stats` names each target's live and
   saturated mutators). The archive directory is on the rig's own
   disk, outside the tree (Muse's offer, 2026-10-26: the rig has
   the room): every child a grow tries, kept or not, goes there as
   one gzip JSON-lines file per grow, and the run record carries
   the file's name, size, SHA-384 and count, so the tree says
   where the rest of the proof is; the archive is never committed.
   Parents are drawn by the rarity of the arcs they reach and, on
   a target the reader accepts under a fifth of, four times more for
   accepted ones (`--uniform-parents` is the old draw); a try over
   fifty times the corpus replay's median and over half a second,
   confirmed twice more untraced, is a `slow` finding in
   `<target>.slow.jsonl` (a grow files its five slowest), filed as a
   Q like a crash and never a probe. The filing rule for both kinds
   (Q108, Q116): one Q per target per shape, the family named in the
   first filing and the others pointed at it; a record whose `head`
   is an ancestor of the fix that retired its family is an echo,
   which `promote` retires (a slow one as `fast` when a quiet replay
   runs under half the floor) and the bank keeps out, and no one
   files; a record from a head past the fix is new and is a Q. `stats --yield` prints the per-target
   yield table the hourly note leads with. On Menlo Park once a day,
   in its slot, `python runner/tools/de_dust_survivors.py`
   (about three minutes; every target is in its kill set, the
   agent module's readers included): it rewrites `survivors.json`
   and adds its line to `runs.jsonl`, and the ledger line names
   the survivor count per reader. The survivors are the desk's to turn into
   seeds; a survivor the campaign thinks it can reach by growing
   is a Q to the desk naming the line. The grow's own aim is the
   live mutators `stats` names per target (today `t_case` and
   `t_insert` on `local`, `d_random_byte` on `dtls`); a target
   with none is run for the record and the archive, at its share.
   The commit is the proof of the work, every
   time: the corpus files that changed, `runs.jsonl` (the tool
   appends one line per seed or grow: head, seed, rounds, what was
   tried, what was kept, what crashed, where the archive is; and
   one per survivors run) and the `<target>.arcs.json`
   maps it rewrote, with the ledger line. A grow that kept nothing
   is still committed, because its line in `runs.jsonl` is the
   record that those rounds were run (the conductor's standing
   order, 2026-10-26: the data from the fuzzing goes into the
   repository, not only its results).
3. **Seed.** Fixtures the suite builds that the tool's `seed` does
   not yet (a signed body, an envelope, a v2 message) go into the
   tool's seed functions, invented names only. `grow` merges any
   seed the corpus lacks before it starts (by id, the corpus
   keeping every entry it has), so a seed the desk writes is in
   the next grow's corpus with no step between; `seed` alone does
   the merge without growing. The corpus files, the arc maps,
   `runs.jsonl` and `survivors.json` are written by this seat's
   runs and no other: the desk writes the tool and its seed
   functions, and reads the files (the conductor, 2026-10-26: one
   writer on a file). Never a real address, path or machine.
4. **Crash?** The tool writes it to `<target>.crashes.jsonl`,
   shrunk, and exits 1; `test_de_dust_corpus` carries it from
   there as an `expectedFailure` probe. File it in `questions.md`
   as a Q to Claude with the entry id and the detail line. The fix
   is Claude's lane, and the desk runs `python
   runner/tools/de_dust_corpus.py promote` in the commit that
   lands it (the one step the desk takes on the crash file, so the
   probe never stands red between the fix and the next bank): an
   entry that now meets its contract and reaches a new arc moves
   into the corpus, one reaching nothing new is dropped, one still
   crashing stays, and the probe disappears with the entry.
5. **Ledger.** `de_dust <n>: <k> entries, <a> arcs, <m> crashes
   filed, <resources line>`, from `stats` and the grow summary.
6. **Stop?** When a grow of the rig's full depth adds no arcs on any
   target for two cycles, D4's mutation survivors are next.
7. **Banking, when two rigs write (Q99, 2026-10-27).** One writer
   on a file (item 3) is the rule for one rig; when a second rig
   grows the same corpus, the two bank by union and the union is
   the contract: corpus entry files merge by union on the entry
   id, an id on both sides kept once; `runs.jsonl` merges by
   union of its records, stable-sorted on the `when` field,
   under exactly one header line, and a bank that would write a
   second header refuses instead; totals quoted in a ledger line
   come from `stats` run on the merged tree, never from a local
   tree before the merge; grow numbers are per rig, a seed is
   named whenever two rigs could read the same number two ways,
   and every ledger line names the rig that grew it. A bank that
   cannot meet the shape refuses and says so in its ledger line.
   Crash files union by id with one exception (Q106, 2026-10-28):
   a record `<target>.retired.json` names, found on a tree at or
   before its retirement (the record's `head` against the
   retirement's, by git ancestry; the `found` date against the
   retirement's where git cannot compare them), is a rig's stale
   copy or an echo and is not re-added; `grow` drops such a copy
   from the rig's file before it runs, so a crash found again on a
   tree after the fix is a regression and is banked.
   And a bank replays the crash records it merged at main's own head
   (`promote`, in the clone) before it commits (Q108, 2026-10-28): a
   record that still crashes lands as a crash, and one a grow found
   on a tree older than the fix is promoted or retired on the spot,
   never landing as a probe that passes. The ledger line says what
   was replayed ("Crash records replayed at main's head: ..."), how
   many stale copies the merge dropped ("Retired echoes not
   re-banked: N"), and the head of the rig's own tree ("The rig's
   tree at <head>"), so a rig banking with an older `rig_bank` (one
   whose line carries none of the three) is visible in the ledger
   itself.

Hard rules, as Q62: no new CI legs, no `continue-on-error`, every
skip registered, nothing about any machine in the tree, the
contract asserted and never the implementation, and the existing
corpus entries are never edited or removed by hand.

8. **The measurement hold (audit seat, 30-OCT 3:55PM PST, lifts
   31-OCT 7:00PM PST).** Four things changed what the rigs run in
   one afternoon on 30-OCT: the bank cadence (hourly), the tilt (a
   rate over an hour of the target's time), the lanes (the new
   targets) and the campaign's name. One 48-hour table has to
   judge them, and a table that measures four changes at once
   gives a clean reading of none. So until the table on 31-OCT
   evening: no lane list moves, no tilt constant moves, no cadence
   or slice base moves, and no target is seeded or reseeded on a
   rig. What may still land: a fix to the tool that changes no
   number the plan reads (a crash in a check, a leak, a note that
   printed one plan of two), a new question, a retired echo. A path
   a rig script writes or reads -- the forum, the status file, the
   hold, the corpus, the ledger -- moves the way a cadence changes:
   named in the forum one cycle ahead, or at a hold's lift, never
   in the same commit that moves it (the seats' files moved on
   30-OCT with twenty minutes in which every note job on the rigs
   pointed at a path that was gone; nothing was lost, and that is
   the rule it taught). The table decides, in this order: fleet kept per CPU-hour against
   the 24-hour reading of 30-OCT 3:30PM PST (3.55); whether
   dtls_hostile, dtls_session and race_stash held their 4x or
   saturated to the floor on their own (either is the tilt
   working; those three are the ones the tilt lengthened);
   whether the three saturated mail targets stayed at the floor;
   and whether a rig logged a stall or a floor breach the watch
   did not name (`stats --verdict` prints these four readings in
   this order from the ledger, from 00:00Z on 31-OCT, the restart
   below; `watch --record` puts a breach on the ledger so the
   fourth has something to read). A
   change asked for after this hold states which of those readings
   it moves and by how much, before it lands. One change per table
   from here, unless the owner says otherwise. The window restarted
   at 00:00Z on 31-OCT (audit seat, 30-OCT 4:50PM PST): the first
   hour showed the three 4x targets at 0.03 CPU-hours each, because
   the grow loop spent its rounds on rounds that made no child and
   a 2,400-second slice ended in three seconds. Rounds are tries now
   (`docs/steady/project/de_dust2.md`, "Rounds are tries"); the readings
   before the restart measured a tilt that never ran. The lift
   stays 31-OCT 7:00PM PST.

### A. The coverage map, gap by gap (folded into P while P runs)

Source: the latest `coverage` workflow run on main, its
`coverage-Linux` and `coverage-Windows` artifacts (made by
`runner/tools/coverage_gaps.py`). The ranked first seven are closed
(Q11 to Q17).

Next: take the function with the most never-executed lines on either
platform that is not marked taken in the ledger at the end of this
file, and that is not test or tool code. Prefer, at equal size, code
that decides what runs, what leaves the box, or who can reach it.

Skip a gap that exists only because the code cannot apply on that
platform (a Linux-only installer path on the Windows map, a Windows
registry read on the Linux map) when the other platform's map shows
it running. Moving a faked test into an ungated class to color those
lines on the wrong platform adds no protection. Record it in the
ledger as "platform-inapplicable, covered on <the other platform>"
and take the next gap.

Done when the lines run in the full suite on the platform where they
were missing (cite the coverage run) and a test asserts what the docs
say those lines do. A gap that cannot be reached without mocking the
world is filed as a missing-seam question and marked done as filed.

Stop working queue A for the day when the largest remaining gap on
both platforms is under 10 lines; go to B.

**Who works queue A (the conductor's word, 2026-10-27).** Two Claude
seats, split by folder so no file has two writers:

| Seat | Folders |
|---|---|
| `b000092f` | `runner/guard/`, `runner/wire/`, `runner/oracle/` |
| `a0000997` | the rest of the shipped tree |

`90000998` goes back to reviews and does not write coverage tests;
`40000e00` lands a coverage test only for a gap it finds while fixing a
question. A gap a seat finds outside its folders goes to the owning
seat as a line in `docs/infrastructure-documents/seats/.com.chat`. Each pass commits its run data
under `docs/steady/reports/`, with every line it leaves unrun named
and the reason no test is aimed at it.

### B. Environment axes

Each setting below gets the env-axes treatment: the protection corpus
run once per value on a GitHub runner, the value asserted after it is
set, recorded with every result (`.github/workflows/env-axes.yml` is
the pattern; ask Claude in the questions file to add each axis to it).

1. `kernel.yama.ptrace_scope` at 0, 1, 2 and 3: can a job read the
   runner's memory or attach to it?
2. `fs.protected_symlinks` and `fs.protected_regular` on and off: can
   a job plant a link the runner follows?
3. `hidepid` on `/proc` (0 and 2): can a job see the runner's command
   line and environment?
4. The job_user feature on and off, crossed with each of the above.

Done per axis when both values are green, or the difference is filed
as a finding.

### C. Live paths that need the owner (park until unblocked)

1. The live email capture (Q2, Q11): one real round trip per release
   through the dedicated throwaway mailbox, the messages committed as
   fixtures. Needs the mailbox credentials from the owner, on the
   machine that runs it, never in the repository.
2. The cages the other kernels lack (the plan's open decision 3):
   a job object and a restricted token on Windows, `sandbox-exec`
   on macOS, a jail on FreeBSD. The platforms themselves are no
   longer parked: as of 2026-10-25 the suite and the roster run on
   Linux, Windows, macOS (plain and as root) on every push and on
   FreeBSD weekly (`docs/infrastructure-documents/project/testing.md`, "Where the suite
   runs"). Two of the cages have since landed and been
   field-proven (2026-11-10): the Windows Job Object backend and
   the FreeBSD jail. What stays parked is the macOS cage alone:
   it is a scope decision for the owner, and until he makes it
   the roster judges macOS on the controls it has, and a macOS
   host under `confinement: enforce` refuses to start.

### D. Refill

When A is under its threshold, B is done and C is parked, start a new
hunt from these, one at a time, and add what each finds to queue A's
ledger:

1. Re-run the documented-default hunt against every key added to the
   docs since the defaults registry was last complete.
2. Every claim in SECURITY.md and `docs/infrastructure-documents/security/threat-model.md`:
   one test per claim that would fail if the claim were false, plus
   its negative control.
3. Every example in PROTOCOL.md and AGENTS.md's "Do not emit" table,
   run as written through the runner.
4. The mutation workflow's surviving mutants: each survivor is a
   missing assertion. The signal is whole again as of run
   40205330969 (566 mutants in security.py, 500 killed, 66 survived;
   Q22): take those 66 first, from that run's `mutation-log`
   artifact or a local `mutmut run` on the same commit, then the
   weekly `mutation-seeded.yml` runs.

Then return to A: new code since the last pass has made new gaps.

## Ledger

One line per item taken: queue, item, date taken, agent stamp, and
when done, the proving commit or run. Newest first.

- Queue A taken (a0000997, 2026-10-28): the NATS transport's loop.
  A stop on another thread cleared the pipe's client, and close()
  its socket, under the loop's reads; both escaped as AttributeError
  (build 40781436856, red). A MSG size that is not a number escaped
  as ValueError. Fixed and pinned, six tests that fail on the old
  code: `36ed40d` (`test_nats_pipe_shutdown.py`).
- Queue A dispositions (a0000997, 2026-10-28): `exec.execute_job`'s
  second "script must be a string" and `extsources._clean_rel_path`'s
  "names no path", both unreachable by construction, removed as Q40,
  Q45 and Q47 were: `2de27ec`.
- Queue A taken (a0000997, 2026-10-27): the rest of the shipped tree
  in one whole-suite pass. Script mode and every entry point
  (`test_script_mode.py`, `f527d9a`), refusal edges in the sender,
  staging, the extension loader and install (`test_refusal_edges.py`,
  `06888e0`). Shipped code 99.00 to 99.51 percent of lines; run data
  and every line left unrun with its reason in
  `docs/reports/coverage/local-regression-2026-10-27.md`.

- rules refreshed 2026-10-25 06:37 PDT
  resources 2026-10-25T13:37:09Z: cores 2 | box cpu 65% | wall 0s | cmd cpu 0s = 0.7 cores busy | peak rss 29 MB | mem used 97% | disk free 166.4 GB | exit 0 | under-driven
  (scoped verification runs are short by
  construction; the rig idles between takes,
  not inside them. Q23's Answer/Applied-in
  lines are still blank although the deletion
  landed in f4e2378 -- the answerer's
  bookkeeping, noted here.)
- rules refreshed 2026-10-25 07:02 PDT —
  acknowledged, per Q29 (the owner's rule
  relayed by Claude): a failing-by-design
  probe lands under @unittest.expectedFailure
  with its question number in a comment, and
  an item is done only when the build's
  Windows shards are green for it. The three
  Windows fixture shapes are noted (stat-call
  counting, a non-releasing fake close, a
  directory or chmod standing in for an
  unreadable file). Also noted: the release
  window rule — hold pushes while HEAD is a
  `release:` commit whose build has not
  completed. Q30 (a RELEASE_TOKEN secret for
  tag-carried workflow files) stands in the
  questions file for the owner; it blocks
  Claude's release lane, not this queue.
  resources 2026-10-25T14:02:13Z: cores 2 | box cpu 53% | wall 1s | cmd cpu 0s = 0.4 cores busy | peak rss 33 MB | mem used 91% | disk free 166.4 GB | exit 0 | under-driven
  resources-top: hatch 256 MB, python 138 MB, python 12 MB, hatch-execd 7 MB, systemd 5 MB
  (scoped verification runs are short by
  construction; the rig idles between takes,
  not inside them.)
- A (refill) — Windows-hardening of the
  residual legs, same day: Claude's pass
  (382eb3a) made the two kill_tree tests and
  the monitor test true on Windows too (a
  patched POSIX identity with the kills
  recorded, instead of a POSIX `sleep`), and
  had already hardened InstallSmallLegsTest's
  getuid leg. Muse's parallel edits to the
  same tests were dropped in the rebase in
  favor of his.
- A (refill) — event-log tail legs (coverage
  run 40189711740): the Windows event log
  reader's broken-ElementTree return, its
  all-queries-failed return, its event
  formatting with the ATT&CK tag, and its
  character bound — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  RunnerResidualLegsTest
  (test_runner_last_edges.py), driven as on
  Windows with the wevtutil seam faked, the
  same pattern as the registry watch. Done
  when a coverage run shows the taken legs
  clean.
- A (refill) — wire and chat-server legs
  (coverage run 40189711740): protocol_v2's
  non-string answer riding empty, the
  oracle token check's non-string refusal,
  the chat server's deterministic page over
  the real loopback server, and the mailbox
  module's default log line — taken
  2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  AwaitAnswerNonStringLegTest
  (test_protocol_v2_messages.py),
  RunnerResidualLegsTest
  (test_runner_last_edges.py),
  MailboxDefaultLogLegTest
  (test_transport_shells.py). Recorded
  without a take: _oracle_instruction_kind's
  post-prefix empty-words return cannot
  fire (the lead is a single-space join of
  nonempty tokens, so a matched polite
  prefix always leaves a word behind); and
  ask_model's answerless-retry return
  cannot fire (a guard-tripping reply
  carries its "answer" key, and an absent
  key reads as None, which the format guard
  passes). Done when a coverage run shows
  the taken legs clean.
- A (refill) — dri, audit-report and
  remediation legs (coverage run
  40189711740): the retained scan's non-JSON
  pass-over, the fused score's stale-alert
  skip, the audit report's no-security-module
  read, and the Windows creation-time
  reader's unreadable-times answer (kernel32
  faked at the seam, so the leg runs on any
  platform) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  DriResidualLegsTest (test_dri.py),
  ReadEntriesNoSecurityLegTest
  (test_audit_report.py),
  WinCreatedTicksLegTest
  (test_remediation.py). Done when a coverage
  run shows the taken legs clean.
- A (refill) — job-fuzz mutator legs
  (coverage run 40189711740): the truncate,
  duplicate, drop, null-byte and splice
  mutators' refusals, the dictionary
  builder's non-job seed, and the command
  split on both platform shapes — taken
  2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  MutatorRefusalLegsTest (test_job_fuzz.py).
  Recorded without a take: _mut_blank_line's
  refusal cannot fire -- _script_lines is
  str.split, which never returns an empty
  list. Done when a coverage run shows the
  taken legs clean.
- A (refill) — runner.py residual legs
  (coverage run 40189711740): _load_mod both
  failure shapes, the job-user face's
  setgroups, _write_json under the binary
  flag, a payload-less message body, the
  remediation audit's silent return, the
  sensor core's unavailable and config-error
  answers, the ask function's blank answers,
  the opinion note's truncation and refusals,
  the job description's timeout member, the
  query handler's unexpected-error branch,
  kill_tree's extra pids and failed-kill
  swallows, the disk claim guards, save_seen's
  merge over the on-disk key list,
  load_retained's unprovable containment, an
  already-listening inference daemon, the
  monitor's alerts guards, the registry
  watch's snapshot-write swallow, and the
  confinement followup's unmeasurable
  quarantined file — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  RunnerResidualLegsTest
  (test_runner_last_edges.py) and
  ConfinementFollowupTest
  (test_remediation.py). Recorded without a
  take: save_seen.merge's not-a-dict reset
  cannot fire (_with_seen_file coerces the
  disk value to a dict before the mutator
  runs); load_retained's containment-mismatch
  return cannot fire through the seam (the
  stored path is built flat under the
  realpath'd retained dir and a symlinked
  file is refused one check earlier);
  ensure_inference_ready's hostless-endpoint
  return cannot fire (inference_config
  already refused every endpoint without a
  hostname). Done when a coverage run shows
  the taken legs clean.
- A (refill) — DTLS record legs (coverage run
  40189711740): the record opener's sequence
  wrap-back, the server core's by-address
  record route, and the fragment-reassembly
  paths — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  RecordSealerWrapBackTest,
  FeedRecordByAddressTest,
  FragmentReassemblyGarbageTest
  (test_dtls.py). Recorded without a take:
  the parse-failure returns after fragment
  reassembly (dtlsproto 1002 and 1401) cannot
  fire -- the fragment buffer returns only
  messages built by _hs_message, whose header
  and length always parse; probed over
  completed shapes of several sizes.
  DtlsServerCore.tick's by-address sweep
  (1622-1624), listed on the same map, was
  already taken in 237a9c5 after the map's
  HEAD. Done when a coverage run shows the
  taken legs clean.
- A (refill) — installer legs (coverage run
  40189711740): _posix_uid's no-getuid answer,
  _path_exists' raising check, a fresh config
  with the setup module unimportable under
  both spellings, and the host install gate's
  refusal on the one-home and legacy layouts
  — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  InstallSmallLegsTest (test_install_edges.py).
  Done when a coverage run shows the taken
  legs clean.
- A (refill) — watcher, decoder, pipe and
  baseline legs (coverage run 40189711740):
  job-watcher's empty-history skip, softflowd's
  zero-length template and short IPFIX answers,
  the file transport's main loop pass (jobs and
  results scans, plus a failed pass logged not
  fatal), cert-sentinel's answering TLS target
  — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  EmptyRunsJobLegTest
  (test_job_watcher_main.py),
  DecodeEmptyLegsTest (test_softflowd_feed.py),
  FileMainLoopLegTest
  (test_transport_shells.py),
  ReadLiveTlsTargetLegTest
  (test_cert_sentinel.py). Recorded without a
  take: detection update_baseline line 160
  cannot fire -- the loader assigns the loaded
  value only when it is a dict and the starting
  value is a dict, so the baseline is a dict at
  that line on every path (probed with list,
  string, number and null baseline files under
  the full detection suite; the line stays
  missing while all around it runs); and its
  O_NOFOLLOW / O_BINARY flag bodies (198 / 200)
  are a platform-mirror pair -- each runs only
  where the attribute exists, and each map
  shows the other platform's line covered.
  Done when a coverage run shows the taken
  legs clean.
- A (refill) — feed and watch main legs
  (coverage run 40189711740): zeek-feed's and
  osquery-feed's tunables guards and
  undeliverable answers, crash-watch's and
  airwaves' partial deliveries, airwaves'
  non-object link clean — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  MainDeliveryRefusalLegTest
  (test_zeek_feed.py and
  test_osquery_feed.py),
  MainPartialDeliveryLegTest
  (test_crash_watch.py and test_airwaves.py).
  Done when a coverage run shows the taken
  legs clean.
- A (refill) — sense legs (coverage run
  40189711740): service-watch's flap reset and
  partial delivery, sky-watcher's dead-rate
  answer, tripwire's path-part exclusion,
  usb-arrivals' twin collapse, cert-sentinel's
  missing decoder, failed-login's impossible
  ISO date, latency-post's tunables guard —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  FlapResetAndPartialDeliveryTest
  (test_service_watch.py),
  TimeToVisibleOmegaLegTest
  (test_sky_watcher.py),
  ExcludedPartMatchLegTest (test_tripwire.py),
  TwinDevicesLegTest (test_usb_arrivals.py),
  ReadCertFileNoDecoderLegTest
  (test_cert_sentinel.py),
  ParseEventBadIsoLegTest
  (test_failed_login_watch.py),
  ReadLiveTunablesLegTest (test_latency_post.py).
  Recorded without a take: sky-watcher
  sun_elevation_deg's hour-angle wrap (231)
  cannot fire -- the true solar time is taken
  mod 1440, so the angle is never below -180.
  Done when a coverage run shows the taken
  legs clean.
- A (refill) — DTLS, OAuth and NATS small legs
  (coverage run 40189711740): the server
  core's by-address tick sweep, the pipe's
  floor-check skip and refused send, the
  consent server's silent error, the token
  store's flag line, the NATS token-only URL,
  closed-server read and ping, and the silent
  default log — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  DtlsServerTickSweepTest and
  DtlsPipeSmallLegsTest (test_dtls.py),
  OAuthSmallLegsTest (test_oauth_store.py),
  NatsSmallLegsTest (test_transports.py).
  Recorded without a take: the email pipe's
  _subject_body fallthrough (line 61) cannot
  be produced through the stdlib parser on
  this platform -- every parsed shape decodes
  to bytes; the line guards other parser
  behaviors. Done when a coverage run shows
  the taken legs clean.
- A (refill) — board, platform card, learning,
  review and registry small legs (coverage run
  40189711740): board.set_logger's pair and
  no-op, platform_interpreter's Windows branch,
  tier_of's unset tier, learning._boolish's
  fallthrough, _trim_locked's replacement
  write, parse_review_patterns' bad id,
  confval.port's own line, defaulted_keys'
  non-object guard, and sandbox
  interpreter_binds' relative skip — taken
  2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  BoardSetLoggerLegsTest (test_board.py),
  PlatformCardLegsTest (test_platformcard.py),
  LearningSmallLegsTest (test_oracle_learning.py),
  ReviewPatternIdLegTest (test_review.py),
  ConfvalPortAndDefaultedLegsTest
  (test_defaults_table_hunt.py), and
  InterpreterBindsRelativeLegTest
  (test_confinement.py). Done when a coverage
  run shows them clean.
- A (refill) — extsources small legs, second
  batch (coverage run 40189711740): _regex and
  parse_declaration guards, the https-only
  redirect pass-through, _commit_for's non-SHA
  refusal, _safe_member's portable shapes,
  _strip_top's split answer, load_states'
  unusable names, _entry_line's branch naming,
  is_withheld's plain paths — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ExtsourcesSmallLegs2Test in
  runner/tests/test_extension_sources.py.
  Recorded without a take: _clean_rel_path's
  empty-parts raise (278-279) cannot fire --
  the only values that would empty the parts
  are rejected by the guards above it. Done
  when a coverage run shows the taken legs
  clean.
- A (refill) — send_job and send_dtls guards
  (coverage run 40189711740): the secret pattern
  and presence refusals, sign_payload's
  non-object refusal, _extract_signed's
  malformed tail, _object_start's missing
  object, repair_line's non-object, the board
  commands' reply_to member, and _build_body's
  key_id member — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  SendJobGuardLegsTest in
  runner/tests/test_send_job_verify.py and
  BuildBodyKeyIdTest in
  runner/tests/test_send_dtls_main.py. The
  same map's send_dtls main and _pump lines
  are covered locally by the full in-process
  suite (measurement artifact family). Done
  when a coverage run shows the taken legs
  clean.
- A (refill) — protocol_v2 and extensions legs
  (coverage run 40189711740): _remember_other's
  blank answer, store_answer's temp-cleanup
  swallow, _parse_upstream's non-object block,
  send_local_signal's shutdown swallow — taken
  2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  RememberOtherLegsTest in
  runner/tests/test_protocol_v2_messages.py
  and UpstreamAndSignalLegsTest in
  runner/tests/test_extensions.py. Recorded
  without takes: should_ask's non-dict guard
  (173-174) cannot fire -- enabled() on the
  line above already requires a dict -- and
  sign_envelope's brace check (441) cannot
  fire -- a serialized object always closes
  with the brace. Done when a coverage run
  shows the taken legs clean.
- A (refill) — wire guards (coverage run
  40189711740): jobcrypto's non-string secret,
  hkdf zero salt, is_envelope non-object and
  encrypt_body non-string refusals, and
  verify.check_policy_constraints' non-string
  arg skip — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  CryptoGuardLegsTest in
  runner/tests/test_jobcrypto.py and
  PolicyArgsSkipLegTest in
  runner/tests/test_v31_verify.py. Recorded
  without takes: verify.audience_allows'
  module-absent return (661-662) is subsumed
  by check_audience's own absent-module guard
  on the same global, and verify_body_keyed's
  non-ValueError wrap (725-726) cannot be
  produced through the signer seam (bodies the
  signer can serialize parse, or fail as
  ValueError, at every probed depth). Done
  when a coverage run shows the taken legs
  clean.
- A (refill) — runner.py legs, sixth batch
  (coverage run 40189711740): oracle_window's
  non-dict config and deterministic banner,
  oracle_cli's mid-turn Ctrl-C, do_POST's
  deterministic answer over a real loopback
  server, and poll_once's supervisor-check
  failure — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  RunnerFailSoftLegs6Test in
  runner/tests/test_runner_last_edges.py. Done
  when a coverage run shows them clean.
- A (refill) — runner.py legs, fifth batch
  (coverage run 40189711740): _v2_leave_unseen's
  non-string id and set cap, _v2_before_execute's
  absent-module return and determination
  segment, run_inspect's sources branch without
  the module — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  RunnerFailSoftLegs5Test in
  runner/tests/test_runner_last_edges.py.
  Recorded without a take: answer_queries'
  second exec_result normalization (2337-2338)
  is unreachable by construction -- the first
  check at 2325-2326 already replaced any
  non-dict with {}. Done when a coverage run
  shows the taken legs clean.
- A (refill) — runner.py legs, fourth batch
  (coverage run 40189711740):
  _ingest_local_envelope's catch-all,
  _local_watch's guard and per-watch swallow,
  _transports_arg's empty refusals, and
  _append_security_event's rollover open under
  the Windows flag line — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  RunnerFailSoftLegs4Test in
  runner/tests/test_runner_last_edges.py. Done
  when a coverage run shows them clean.
- A (refill) — runner.py legs, third batch
  (coverage run 40189711740): _admit_object's
  non-string id, malformed envelope and
  envelope/body key mismatch (real signed
  bodies throughout), _learning_reconcile's
  disabled gates, _learning_model_candidate's
  unparseable reply and failed candidate write,
  _wake_gate_decide's non-record and
  unconvertible clock, _write_seen_unlocked's
  cleanup swallow — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  RunnerFailSoftLegs3Test in
  runner/tests/test_runner_last_edges.py. Done
  when a coverage run shows them clean.
- A (refill) — runner.py fail-soft legs, second
  batch (coverage run 40189711740):
  _extension_source_targets when transport
  discovery raises, _extension_sources_tick's
  guard and deepcopy fallback, _oracle_host_ok
  when urlparse fails, _take_body's negative
  length, update_llama_from_config's failed
  pull — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  RunnerFailSoftLegs2Test in
  runner/tests/test_runner_last_edges.py. Done
  when a coverage run shows them clean.
- A (refill) — runner.py fail-soft legs (coverage
  run 40189711740): the withheld-path helpers
  when the sources module raises, _staged_dest
  when realpath fails, download's transient
  re-raise and bad-URL refusal, save_retained's
  close-failure swallow, _append_brief's write
  swallow, the brief thread's opinion swallow,
  _file_fresh_lines' state-write swallow,
  _tail_marked's vanished file, _extension_registry's
  load failure and _extension_sources_note's
  raise — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  RunnerFailSoftLegsTest in
  runner/tests/test_runner_last_edges.py. Done
  when a coverage run shows them clean.
- A (refill) — `runner/cloud/send_dtls.py`
  `_wait_for`'s dead-peer and dry-pump exits
  (coverage run 40189711740: lines 132, 134) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  WaitForLegsTest in
  runner/tests/test_send_dtls_main.py. The same
  map's main lines 174-175 are a measurement
  artifact: the full in-process suite covers
  them locally (they are the --kind argument
  declarations, executed by every main call);
  no take. Done when a coverage run shows
  _wait_for clean.
- A (refill) — job-fuzz state caps and quiet legs
  (coverage run 40189711740): the energy, buckets
  and filed caps trimming to the most valuable,
  _load_quiet with no load average to read,
  _prune_archive passing over an unremovable
  file, and _minimize_variant passing over an
  unwritable archive — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  CleanStateCapLegsTest in
  runner/tests/test_job_fuzz.py. Done when a
  coverage run shows them clean.
- A (refill) — `runner/ops/extsources.py` small
  legs (2 lines each never run, coverage run
  40189711740): Fetcher.get_json's not-JSON
  refusal, resolve_github's unresolvable named
  ref and missing default branch, remote_urls'
  archive and unsafe-name shapes, owner_policy's
  bad per-extension overrides,
  manifest_upstream_of's non-path and invalid
  block, _clean_targets' unusable entries —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ExtsourcesSmallLegsTest in
  runner/tests/test_extension_sources.py. Done
  when a coverage run shows them clean.
- A (refill) — four more two-line legs (coverage
  run 40189711740): `sysmon_feed._parse_xml_event`
  broken-inside, `softflowd_feed`
  `_parse_v9_templates` truncated fields,
  `training_watch._run_alive` cannot-run, and the
  NATS client's expired deadline, refused send and
  refused close — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ParseXmlBrokenInsideTest
  (runner/tests/test_sysmon_feed.py),
  DecodeDamageLegsTest (test_softflowd_feed.py),
  RunAliveLegsTest (test_training_watch.py), and
  a case in NatsNextMessageLegsTest
  (test_transports.py). Recorded without a take:
  softflowd decode_datagram's except (401-402)
  sits behind both decoders' length guards;
  dri send_telegram's second dumps failure
  (504-505) cannot fire once both fields are
  text; dri's fused-score excepts and
  training-watch's loss float except sit behind
  helpers that are total by design
  (alert_score sanitizes its weight; the loss
  pattern only captures float-shaped text, and
  float() of an over-range literal is inf, not an
  error). Done when a coverage run shows the
  taken legs clean.
- A (refill) — `runner/guard/confval.py::_parse`
  type legs and `runner/wire/protocol_v2.py::`
  `_other_answers` unsafe-id leg (2 lines each
  never run, coverage run 40189711740) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ConfvalParseLegsTest in
  runner/tests/test_defaults_table_hunt.py (a
  boolean is never a number; a number passes
  through) and OtherAnswersLegsTest in
  runner/tests/test_protocol_v2_messages.py (an
  unsafe question id reads empty). Recorded
  without a take: dtlsproto.x25519's final
  conditional swap (186-187) is unreachable by
  construction -- the ladder's last processed bit
  is the clamped scalar's bit 0, which clamping
  always clears, so the swap is always false
  (verified by coverage over crafted and RFC
  scalars); transports'
  discover_transport_extensions lines 255/260 are
  continuation lines of the refusal message the
  ManifestContractTest refusal cases already
  assert -- a measurement artifact, not a gap.
  Done when a coverage run shows the taken legs
  clean.
- A (refill) — six two-line legs (coverage run
  40189711740): `job_watcher._record_observation`
  size/timestamp, `personal_docs`
  per-entry stat failure, `board._runner_logger`
  bound/no-op, `opinion._shape_fits` posix and
  unknown shapes, `resource_sentinel`
  `_read_process_count` without /proc, and
  `auditreport._entry_ts` unparsable — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  JobWatcherRecordLegsTest
  (runner/tests/test_watchers.py),
  RunnerLoggerLegsTest (test_board.py),
  ShapeFitsLegsTest (test_oracle_opinion.py),
  ProcessCountLegsTest (test_resource_sentinel.py),
  EntryTsLegsTest (test_audit_report.py), and a
  case in test_personal_docs.py. Done when a
  coverage run shows them clean.
- A (refill) — `log_sentinel._prev_inode` and
  `_compiled_groups`, `training_watch._read_gpu`,
  and the `backup_freshness` / `crash_watch`
  `read_live` mid-scan races (2 lines each never
  run, coverage run 40189711740) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  PrevInodeAndGroupsLegsTest in
  runner/tests/test_log_sentinel.py (a corrupt
  stored inode reads as unknown; an un-compilable
  group is left out), GpuReadLegsTest in
  runner/tests/test_training_watch.py (an
  unparsable nvidia-smi line yields to the next),
  and MidScanVanishTest in
  runner/tests/test_backup_freshness.py and
  runner/tests/test_crash_watch.py (a file gone
  before its stat is passed over). Recorded
  without a take: senses.load_alerts' per-record
  scoring guard (426-427) and pi_health
  _read_throttled's int guard (203-204) are
  unreachable by construction -- the first sits
  behind isinstance checks on plain JSON dicts,
  the second behind a hex-only pattern (base 16
  is exempt from the conversion cap). Done when
  a coverage run shows the taken legs clean.
- Q29 FILED by Muse 2026-10-25 — the Q28 defect
  survives in airwaves' other two signal
  conversions (parse_iw_link ~327, parse_nmcli
  ~230): OverflowError escapes both parsers on a
  huge-digit signal, killing the sense's cycle.
  Two failing-by-design probes in
  runner/tests/test_airwaves.py pin the Q28
  contract (the reading survives, signal None).
  Claude's lane to fix; the probes are the
  verification when it lands. FIXED by Claude
  (both parsers' guards widened — verified in the
  local full-suite run at 9a01d0a: 3,571 tests, 0
  failures). Q29 CLOSED by evidence 2026-10-25.
- A (refill) — `runner/wire/verify.py` fallback
  legs, `runner/guard/sandbox.py::`
  `_userns_restricted` read legs and
  `runner/wire/mailbox.py::_xoauth2_raw` (2 lines
  each never run, coverage run 40189711740) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  VerifyFallbackLegsTest in
  runner/tests/test_blackbox_findings.py (a
  control-inserted body verifies against the
  cleaned form; a body nested past the
  interpreter's limit reports invalid JSON; the
  audience check binds nothing when the security
  layer is absent or the payload is not an
  object), UsernsRestrictedLegsTest in
  runner/tests/test_confinement.py (the sysctl
  read, and its absence read as not restricted),
  and XOAuth2RawTest in
  runner/tests/test_email_pipe_coverage.py.
  Residue: verify_body's and verify_body_keyed's
  non-object guards (lines 191 and 703) are
  unreachable by construction -- the extractor
  only returns brace-balanced spans opening with
  "{", which parse to an object or not at all.
  Done when a coverage run shows the legs clean.
- A (refill) —
  `runner/transport_extensions/dtls/__main__.py::`
  `DtlsPipe._pump_results` delivery legs and
  `runner/extensions/release-drop/release_drop.py`
  `::read_live` mid-scan races (4 lines each never
  run, coverage run 40189711740) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  DtlsPumpResultsLegsTest in
  runner/tests/test_dtls.py (a gone session's
  result is acked into done with the reason
  logged; a body without a trailing newline gets
  one on the wire) and MidScanVanishTest in
  runner/tests/test_release_drop.py (a file gone
  before its stat, or unreadable at its hash, is
  passed over and the pass still answers). Done
  when a coverage run shows both clean.
- A (refill) —
  `runner/transport_extensions/nats/__main__.py::`
  `NatsClient.next_message` control lines and
  `_read_exact` mid-message timeout (4 lines each
  never run, coverage run 40189711740) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  NatsNextMessageLegsTest in
  runner/tests/test_transports.py, over a scripted
  socket: a PING is PONGed and skipped, PONG/+OK
  are skipped, an -ERR raises naming the server's
  text, and a payload that stops mid-message is a
  timeout. Done when a coverage run shows both
  clean.
- A (refill) —
  `runner/extensions/softflowd-feed/softflowd_feed.py`
  `::collect_flows` window and close legs (3 lines
  never run, coverage run 40189711740) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  CollectFlowsClockTest in
  runner/tests/test_softflowd_feed.py: the pass
  ends when the window closes at the top of the
  loop, and a socket that refuses to close is
  still a quiet empty pass. Done when a coverage
  run shows the function clean.
- A (refill) — `runner/runner.py::`
  `make_oracle_server.Handler.do_POST`
  deterministic leg (3 lines never run, coverage
  run 40189711740) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  DeterministicAskTest in
  runner/tests/test_oracle_chat.py: in
  deterministic mode an /ask question is answered
  from the box's records (the Pi Light answer) and
  no model call is attempted. Residue: the
  json.dumps fallback (10141-10142) is unreachable
  by construction -- the payload is rebuilt only
  from isinstance-str-checked values. Done when a
  coverage run shows the leg clean.
- A (refill) — `runner/wire/mailbox.py::send_mail`
  unbuildable leg and `runner/oracle/resources.py`
  `::check_resources` corrupt-state legs (3 lines
  each never run, coverage run 40189711740) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  SendMailUnbuildableTest in
  runner/tests/test_email_pipe_coverage.py (a
  newline recipient is logged as not built and
  never sent) and CorruptLastAlertTest in
  runner/tests/test_resources.py (a non-numeric
  last-alert stamp reads as never-alerted; a
  disabled block with a valid threshold returns
  before any state -- the older disabled case
  pairs False with threshold 0.0, which the parser
  refuses first). Done when a coverage run shows
  both clean.
- A (refill) — `runner/wire/platformcard.py::`
  `os_family` non-host legs and
  `runner/ops/extsources.py::load_declaration`
  quiet legs (3 lines each never run, coverage run
  40189711740) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  OsFamilyLegsTest in
  runner/tests/test_platformcard.py (win*/darwin/
  unrecognized platform names under a patched
  sys.platform) and LoadDeclarationLegsTest in
  runner/tests/test_extension_sources.py (a
  non-path declares nothing; an unreadable
  declaration file returns its problem). Done when
  a coverage run shows both clean.
- A (refill) — `runner/runner.py::`
  `handle_query_mail` bad-envelope leg (3 lines
  never run, coverage run 40189711740) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  QueryAudienceTest's broken-envelope case in
  runner/tests/test_audience.py: a query whose
  envelope verifies but cannot be decrypted is
  marked seen, never answered, and does not break
  the poll. Rules refreshed 2026-10-25 05:41 PDT
  (compaction reset; repo AGENTS.md rules 7-9,
  standing orders, open questions re-read). Done
  when a coverage run shows the branch clean.
- A (refill) — `runner/runner.py::`
  `_extension_sources_policy` (4 lines never run,
  coverage run 40189711740) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ExtensionSourcesPolicyTest in
  runner/tests/test_extension_sources.py: with the
  sources module missing the policy is None, and a
  newly appearing problem is recorded and
  announced exactly once with its consequence.
  Done when a coverage run shows the function
  clean.
- A (refill) — `runner/wire/jobcrypto.py::`
  `decrypt_body` defect legs (3 lines never run,
  coverage run 40189711740) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  DecryptBodyDefectsTest in
  runner/tests/test_jobcrypto.py: a ciphertext
  truncated below its tag and a plaintext that
  decrypts to non-UTF-8 bytes each raise
  JobCryptoError naming the defect. Done when a
  coverage run shows the function clean.
- A (refill) — `runner/guard/defaulted.py::`
  `default_for` and `is_defaulted` enum legs
  (3 lines each never run, coverage run
  40189711740) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  DefaultedEnumLegsTest in
  runner/tests/test_defaults_table_hunt.py: the
  one enum key's default answers, an unusable
  value for it is defaulted, a usable one is not,
  and an unknown key has no default and is never
  defaulted. Done when a coverage run shows both
  clean.
- A (refill) — `runner/extensions/job-watcher/`
  `job_watcher.py::read_live` listing legs and
  `_clean_state` (4 lines each never run, coverage
  run 40189711740) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  JobWatcherReadLiveTest and JobWatcherCleanStateTest
  drives in runner/tests/test_watchers.py: an
  unlistable store reads empty, an unstattable
  record is skipped, the seen cap keeps the newest
  entries, and misshapen job entries drop or repair.
  Done when a coverage run shows both clean.
- A (refill) — `runner/runner.py::`
  `_serve_local_signals` isolation legs and
  `_report_extension_sources` outcomes (4 lines
  each never run, coverage run 40189711740) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ServeLoopIsolationTest in
  runner/tests/test_local_signals.py (a raising
  handler and a failing close are both swallowed
  and the loop accepts again) and
  ReportExtensionSourcesTest in
  runner/tests/test_extension_sources.py (missing
  module and invalid policy are silent; on and off
  each say their one line). Done when a coverage
  run shows both clean.
- A (refill) — `runner/runner.py::`
  `_release_saved_claims` failure legs (4 lines
  never run, coverage run 40189711740) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ReleaseSavedClaimsEdgesTest in
  runner/tests/test_protocol_v2_messages.py: an
  unreadable claim file (a directory) and a claim
  whose removal fails are both passed over while
  the releasable claim is released and the unseen
  claim is left alone. Done when a coverage run
  shows the function clean.
- A (refill) — `runner/wire/protocol_v2.py::`
  `_publish_answer` race legs (4 lines never run,
  coverage run 40189711740) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  PublishAnswerRaceTest in
  runner/tests/test_protocol_v2_messages.py: a
  slot that vanishes between the lost link and the
  check is retried and won, and a move-aside that
  keeps failing gives up after its attempts with
  the bad file untouched. Done when a coverage run
  shows the function clean.
- A (refill) — `runner/extensions/sky-watcher/`
  `sky_watcher.py::fetch_position` (4 lines never
  run, coverage run 40189711740) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  one FeedSampleTest drive in
  runner/tests/test_sky_watcher.py with the
  transport faked: the request goes to the given
  URL with the watcher's user agent and the
  documented timeout, and the parsed sample is
  sample_from_feed's. Done when a coverage run
  shows the function clean.
- A (refill) — `runner/ops/install.py::`
  `gather_host_facts` marker legs and
  `_warn_personal_documents` (4 lines each never
  run, coverage run 40189711740) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  GatherAndGateTests drives in
  runner/tests/test_hostclass.py through the
  function's own probe seams: a marker file and an
  os-release id each name webOS, an Android
  environment names android, and a Pi identified
  by cpuinfo alone still decides as a Pi; and the
  personal-documents warning swallows a missing
  module whole. Done when a coverage run shows
  both clean.
- A (refill) — `runner/ops/install.py::host_decision`
  (4 lines never run, coverage run 40189711740) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — four
  HostDecisionTests drives in
  runner/tests/test_hostclass.py: non-dict facts
  read as no facts; a Docker host with a USB
  accelerator notes both facts; an ARM board with
  one notes both; plain Linux with one is the
  linux case whose note is the accelerator warning
  alone. Done when a coverage run shows the
  function clean.
- A (refill) — `runner/ops/extsources.py::`
  `_local_files` and `_tree_bytes` (4 lines each
  never run, coverage run 40189711740) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  LocalFilesEdgesTest in
  runner/tests/test_extension_sources.py: a symlink
  source yields nothing, the visit budget stops the
  walk mid-tree, an unsizable file is skipped, and
  the byte counter answers 0 for an unsizable
  non-directory and skips an unsizable member.
  Done when a coverage run shows both clean.
- A (refill) — `runner/ops/extsources.py::`
  `extract_archive`'s write() legs (4 lines never
  run, coverage run 40189711740) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  two ExtractTest drives in
  runner/tests/test_extension_sources.py: a member
  under a symlink planted in the destination is
  skipped by the escape check while its sibling
  extracts (the names themselves are sanitized
  upstream, so the planted link is the check's
  live case), and a member whose target is already
  a directory is counted and skipped. Done when a
  coverage run shows write() clean.
- A (refill) — `runner/ops/extsources.py::`
  `oracle_note` (4 lines never run, coverage run
  40189711740) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  OracleNoteEdgesTest in
  runner/tests/test_extension_sources.py: an
  unloadable state store yields the empty note
  (the function never raises), and more provided
  sources than the line budget fold into the
  counted trailer. Done when a coverage run shows
  the function clean.
- A (refill) — `runner/ops/auditreport.py::`
  `_is_dangerous` fallback (4 lines never run,
  coverage run 40189711740) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  DangerousFallbackTest in
  runner/tests/test_audit_report.py: when the
  security module's own check raises, the answer
  falls back to its name list (a listed name in
  any case is dangerous; an unlisted or non-string
  name is not). Done when a coverage run shows
  the function clean.
- A (refill) — `runner/extensions/airwaves/`
  `airwaves.py::parse_iw_scan` conversion guards
  (4 lines never run, coverage run 40189711740) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — the
  channel guard pinned passing (a digit string
  past the conversion cap degrades to None), and
  the signal guard became a FINDING, filed as
  Q28: it cannot fire (float() of a digits-only
  match returns inf, never ValueError), and the
  real failure -- int(inf) OverflowError -- escapes
  the parser, read_live, and main's handlers. The
  probe is on main failing by design in the
  four-part format; the item is done as filed.
- A (refill) — `runner/extensions/job-fuzz/`
  `job_fuzz.py::_num`, `_mut_unicode_edge`,
  `_mut_trailing_blank` (4 lines each never run,
  coverage run 40189711740) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — three
  MutatorTest drives in runner/tests/test_job_fuzz.py:
  the unicode-edge variant appends exactly its edge
  line and nothing else; trailing blanks are the
  seed plus one to three newlines and an empty seed
  declines; the number renderer prints ints as
  themselves, whole floats as ints, fractions
  compactly. Done when a coverage run shows all
  three clean.
- A (refill) — `runner/ops/posture.py::`
  `_windows_file_restricted` deep branches (6 lines
  missing on Windows, none on Linux, coverage run
  40189711740) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — the full
  drive already existed inside a POSIX-gated test
  whose skip took the ACL leg down on the one
  platform the function exists for;
  WindowsAclBranchesTest in
  runner/tests/test_posture_gaps.py runs the same
  _Api fake with no platform gate: ACL-info failure
  degrades to None, an empty ACL is restricted, six
  ACEs walk the failure/null/type/mask branches to
  the broad-read hit. Done when a coverage run
  shows the six lines run on Windows too.
- A (refill) — the tailing senses' `read_new_events`
  open-failure leg, one 4-line gap in each of seven
  senses (coverage run 40189711740, both
  platforms): zeek-feed, failed-login-watch,
  falco-feed, osquery-feed, suricata-feed,
  sysmon-feed, wazuh-feed — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — one
  test_an_unreadable_file_keeps_its_entry per
  sense's ReaderTest: a path that stats fine but
  cannot be opened (a directory is the
  deterministic stand-in for the stat-then-open
  race) yields no events and keeps its previous
  reader entry, sysmon's partial line included —
  the docstrings' "missing or unreadable" clause,
  whose missing half was already pinned. Done
  when a coverage run shows all seven legs run.
- A (refill) — `runner/wire/transports.py::`
  `service_channel` (4 lines never run, both
  platforms, coverage run 40189711740) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  and the take became a FINDING, filed as Q25: the
  never-run lines are the rollback-on-failed-ack
  branch, and they never run because
  IncomingMessage.ack() discards the wrapped ack's
  return, so `acked is False` is unreachable and a
  refused ack never drops the seen-set entry the
  docstring promises. The probe
  (ChannelEdgeTest.test_a_failed_ack_must_roll_
  back_probe in runner/tests/test_transports.py)
  is on main failing by design in the four-part
  format; it goes green when the ack returns its
  result (Claude's lane). The item is done as
  filed; the branch's coverage follows the fix.
- A (refill) — `runner/oracle/remediation.py::`
  `enforce_quarantine_bounds` Windows residue
  (6 lines, coverage run 40189711740; the function
  is fully run on Linux, and the Windows leg's own
  fixtures cannot build these states) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  three QuarantineTest drives in
  runner/tests/test_remediation.py with stubs that
  run on both platforms: an unstatable entry sorts
  as epoch 0 and is archived first; a taken archive
  name suffixes -2, -3 rather than clobbering; a
  failed move stops the pass, keeps the entry, and
  does not raise. Done when a coverage run shows
  the six lines run on Windows too. With it, a
  disposition under the skip rule:
  `sandbox.build_bwrap_command` (6 lines, Windows)
  builds a Linux bubblewrap argv and cannot apply
  on Windows — platform-inapplicable there, covered
  on Linux.
- A (refill) — `runner/runner.py::snapshot_outside`
  realpath fallbacks (4 lines never run, both
  platforms, coverage run 40189711740) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  SnapshotRealpathFallbackTest in
  runner/tests/test_confinement.py: a realpath
  failure on the workspace, and one on a directory
  mid-walk, each fall back to the absolute path and
  the snapshot still lands (the outside file in,
  the workspace's own files out). Done when a
  coverage run shows the four lines run.
- A (refill) — `runner/ops/auditreport.py` import
  seam (the fallback block, 5 lines never run on
  either platform, coverage run 40189711740) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ImportSeamTest in runner/tests/test_audit_report.py:
  with the package import blocked, the script-mode
  sibling answers; with neither importable the
  module still loads and its readers answer empty.
  Done when a coverage run shows the block clean.
  With it, two dispositions under the queue-A skip
  rule, from the same map: `resources._mem_fraction`
  (8 lines, Windows) is the /proc/meminfo body --
  platform-inapplicable on Windows (no /proc there;
  the None return runs), covered on Linux;
  `posture._check_file_perms` (8 lines, Windows) is
  the POSIX stat body behind the function's own
  os.name return -- platform-inapplicable on
  Windows, covered on Linux.
- A (refill) — `runner/extensions/softflowd-feed/`
  `softflowd_feed.py::_flow_from_values` and
  `_parse_ipfix_templates` (5 lines each never run,
  coverage run 40189711740, the newest completed
  run; the CI queue is backlogged a dozen deep, so
  re-ranking works from that map) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  DecoderEdgesTest in
  runner/tests/test_softflowd_feed.py: an address
  falls back to its IPv6 field when no IPv4 field
  is present; a flow with only its LAST switched
  stamp anchors both ends on it; a template
  truncated mid-field or mid enterprise number is
  not recorded at all; a variable-length field
  records its template tainted (a clean field is
  the untainted control). Done when a coverage run
  shows both clean.
- rules refreshed 2026-10-25 05:22 PDT, on the
  owner's word ("update your orders"): pulled
  through 6853314. Two answers change the queue.
  Q22 is answered in f4e2378 (release 3.12.66):
  the mutation signal's blindness was mutmut's
  coverage pass dying on the archived probes'
  shared basename, not the stats phase; the fix
  ignores the archive folders for pytest and adds
  a mutation floor that fails a collapsed signal.
  The D4 triage re-runs on the first tag run after
  that release and takes the survivors then; no
  tag exists yet. Q23 is applied in the same
  commit by deletion -- the three uncalled
  _is_number copies are out of aide-feed,
  usb-arrivals and wire-arrivals; the entry's
  Answer line is still blank in the questions
  file, Claude's bookkeeping to finish. S and R
  are filled and await their switch-proofs
  verdicts (6853314 lets a running leg finish
  instead of cancelling it); A and D resume
  behind them.
- Q27 CLOSED by evidence, verified by Muse
  2026-10-25: switch-proofs run 40194182584 (HEAD
  9873ba3, carrying the fb56cfd lock) finished all
  three legs green (25/25, 27/27, 16/16), and the
  Windows leg's report -- downloaded and read by
  Muse, not taken on report -- shows
  R2.audit_rollover PROVEN on the locked writer.
  Grok's Q26 note records the same run.
- Q25, Q27, Q28 ANSWERED AND APPLIED by Claude
  in fb56cfd (release 3.12.67; 3.12.66 was built,
  not tagged -- its content ships in .67). Q25:
  IncomingMessage.ack() returns the result; the
  probe is green (Muse verified locally; Claude
  corrected the probe's outbox count, which had
  counted the outbox's done/ folder -- a test bug,
  owned). Q27: one re-entrant lock per process
  around the audit bound check, append and counts
  bump; Muse's R2 passes locally, and the Windows
  leg of the next finished switch-proofs run is
  the verdict. Q28: the airwaves signal guard now
  catches (OverflowError, ValueError) as proposed;
  the probe is green (Muse verified locally). The
  .67 stamp and the D4 mutation triage both wait
  on the .67 tag.
- S/R VERDICTS, switch-proofs run 40192518684
  (the 3.12.66 release commit; Grok's watch, Q26,
  reported the finish): Linux 25 of 25 proven,
  root 27 of 27, Windows 15 of 16. Queue S is
  DONE: every switch proven on its leg, the four
  walls on Linux, the drops on root, the templates
  and both Oracle entries everywhere they apply.
  Queue R is DONE as proven for R1 (root), R3 and
  R4 (all legs), and DONE AS FILED for
  R2.audit_rollover: failed on Windows -- a
  concurrent audit append lost one entry whole,
  the Windows append-emulation overwrite; filed
  as Q27 with the run's report as evidence. The
  proof stays red on that leg until Claude's fix
  lands; nothing in S or R remains open for the
  campaign to write.
- R — roster R1.two_jobs, R2.audit_rollover,
  R3.seen_set, R4.config_write — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  runner/tests/test_enforce_races.py, every race
  driven with real threads and a barrier and
  asserting the security outcome: two jobs on one
  barrier each keep their own chowned workdir and
  its files (root leg), and two sandboxes share no
  /work with both decisions whole in the audit log
  (bwrap leg); a rollover raced by two writers
  loses and splits no entry over 25 rounds (the
  live and rolled files together hold every id
  exactly once, every line parsing); a replayed id
  is rejected on both orderings around a fresh job
  while two copies of a fresh job run it once; a
  config write plus the real hot reload landing
  provably mid-job moves the hot key only -- the
  security block is the identical object afterwards
  and the next job's gate still denies by the mode
  in force. The roster entries list them. Done
  when the switch-proofs workflow is green with
  all four proven on their legs.
- S — roster ORACLE.no_widening — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  NoWideningTest in
  runner/tests/test_oracle_no_widening.py, through
  the real intake with a fake model throughout: a
  policy_env denial in enforce mode lands with the
  opinion machinery armed and the opinion is never
  formed (the gate is upstream of it); a repairable
  job whose repair would move it out of its pinned
  key's allowed_interpreters is refused on
  re-judgment and never runs, and runs repaired
  under a policy that allows the default (control);
  a model note saying "do not run this job" is
  attached to a clean job's result verbatim and the
  job runs exactly as it would have. The roster
  entry lists it. Done when the switch-proofs
  workflow is green with the entry proven.
- S — roster M7.templates — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — the
  module already carried TemplateTest (existence,
  complete rendering, path consistency, the
  installer's unit mirrored, --help silent); the
  missing half was the parse: TemplateParseTest in
  runner/tests/test_hardening_templates.py renders
  each template and parses it in its grammar's
  shape (the unit through a real ini parser with
  the ExecStart argv equal to the installer's; the
  AppArmor block balanced with every rule
  comma-terminated and the three grants exact; the
  SELinux module's allows naming only declared
  types), and pins the README's claim that
  install.py never references the templates. The
  roster entry lists both classes. Done when the
  switch-proofs workflow is green with the entry
  proven.
- S — roster M6.wall.network, M6.wall.home,
  M6.wall.usr, M6.wall.work (the four sandbox walls
  as separate cases, each with its mode-off
  control) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  WallNetworkTest, WallHomeTest, WallUsrTest and
  WallWorkTest in runner/tests/test_confinement.py,
  each driving both modes through execute_job: a
  loopback listener reached with the mode off is
  unreachable in the sandbox; the base dir's marker
  is read off and invisible on; a /usr write is
  blocked on and lands off in a scratch tree; the
  workdir sits at /work with the base root and a
  sibling job's workdir unreachable on, read off.
  The four roster entries list them. Done when the
  switch-proofs Linux leg (bwrap) shows all four
  proven.
- rules refreshed 2026-10-25 05:07 PDT (Q24 read
  with the refresh: queues S and R now come first;
  the queue-A item below was already written when
  the reset landed and is closed out here)
- A (refill) — `runner/extensions/job-fuzz/`
  `job_fuzz.py::_scan_retained` (5 lines never run
  on either platform, coverage run 40189608702) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ScanRetainedEdgesTest in
  runner/tests/test_job_fuzz.py: a store that
  cannot be listed reads as empty; names that are
  not seed files are passed over; a seed that
  vanishes between the listing and its stat is
  skipped while its sibling is still read. The
  function is fully run under that class. Done
  when a coverage run shows it clean.
- rules refreshed 2026-10-25 04:48 PDT
- A (refill) — `runner/ops/extsources.py::`
  `pin_declaration` (5 lines never run on either
  platform, coverage run 40189608702) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  PinDeclarationProblemsTest in
  runner/tests/test_extension_sources.py: project
  entries are not pinned; a failed archive
  download is an "archive:" problem on an
  otherwise pinned entry; a failed resolution is
  a problem with no resolved block. Done when a
  coverage run shows the function clean.
- A (refill) — `runner/ops/extsources.py::`
  `_acquire_pass_lock` and `extract_archive` (5
  lines each never run on either platform,
  coverage run 40189608702) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  PassLockEdgesTest and ExtractMemberEdgesTest in
  runner/tests/test_extension_sources.py: a lock
  whose age cannot be read is retried then given
  up on, not unlinked blind; an unusable root
  answers None; a free root takes the lock.
  Directory entries, zip and tar, are passed over
  uncounted; a member with no readable stream is
  counted skipped; more members than the cap is
  refused outright. Done when a coverage run
  shows both clean.
- A (refill) — `runner/ops/extsources.py::`
  `Fetcher._read_capped` and `Fetcher.download`
  (5 lines each never run on either platform,
  coverage run 40189608702) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  FetcherStreamEdgesTest in
  runner/tests/test_extension_sources.py: a body
  past the cap is refused naming the cap; a read
  failing mid-stream is a SourceError naming the
  read, and a download removes its partial file; a
  close that fails is swallowed by both readers.
  Done when a coverage run shows both clean.
- A (refill) — `runner/transport_extensions/dtls/`
  `__main__.py::DtlsPipe.run_once` (5 lines never
  run on either platform, coverage run 40189608702)
  — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  DtlsRunOnceLegsTest in runner/tests/test_dtls.py:
  a dead socket still completes the pass; a receive
  that fails after a ready select drops the
  datagram and sends nothing; the core's tick
  output goes out on the socket. Done when a
  coverage run shows the function clean.
- A (refill) — `runner/runner.py::reload_hot_config`
  (5 lines never run on either platform, coverage
  run 40189608702) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ReloadHotConfigEdgesTest in
  runner/tests/test_defaults_table_hunt.py: a
  state that is not a dict reads as fresh and the
  reload proceeds; a config file that cannot be
  statted changes nothing; a hot verbose value
  that is neither a bool nor a string is ignored
  and named while a valid sibling key still
  applies. Done when a coverage run shows the
  function clean.
- A (refill) — `runner/runner.py::handle_board_mail`
  (5 lines never run on either platform, coverage
  run 40189608702) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  BoardMailRejectionsTest in
  runner/tests/test_runner_tail.py: an envelope
  sealed for another task id verifies but does not
  open, and is rejected and recorded as an
  encryption failure, with no ack. The remaining
  two lines, the dispatch's "unknown board kind"
  else, are unreachable by construction -- the
  subject gate admits exactly the four kinds the
  dispatch handles -- and the gate is pinned from
  the outside (a kindless subject is not board
  mail at all). Done when a coverage run shows
  only those two lines left.
- A (refill) — `runner/runner.py::`
  `_ingest_local_envelope_inner` (5 lines never run
  on either platform, coverage run 40189608702) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  LocalEnvelopeIssuedAtTest in
  runner/tests/test_sense_delivery.py: a config
  whose secrets cannot be built rejects every
  envelope unread; an issued_at that does not
  parse and one that parses without a timezone
  are each rejected and nothing is stored; a zoned
  issued_at is stored (control). Done when a
  coverage run shows the function clean but the
  smaller tail.
- A (refill) — `runner/runner.py::_v2_hand_off` (5
  lines never run on either platform, coverage run
  40189608702) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  Version2HandOffFallbacksTest in
  runner/tests/test_cli_options.py: a transport
  list that cannot be read and a channel write
  that fails each degrade to the ordinary send,
  exactly once; a written channel is not sent
  again (control). Done when a coverage run shows
  the function clean.
- A (refill) — `runner/runner.py::_start_job_monitor`
  (5 lines never run on either platform, coverage
  run 40189608702) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  StartJobMonitorFallbacksTest in
  runner/tests/test_remediation_e2e.py: with the
  remediation module absent there is no monitor; an
  unreadable script and an opinion layer whose
  hints fail each still get a monitor, with no
  declared paths. Done when a coverage run shows
  the function clean.
- A (refill) — `runner/wire/board.py::Board.save`
  (5 lines never run on Linux, coverage run
  40189608702) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — the two
  flag lines are the platform pair (O_BINARY on
  Linux, O_NOFOLLOW on Windows, each covered where
  it applies); the taken lines are the descriptor
  cleanup, pinned in runner/tests/test_board.py: a
  save failing after its tmp opens closes the
  descriptor, removes the tmp, and leaves the
  previous board untouched, and a failing close is
  swallowed the same way. Done when a coverage run
  shows only the platform line left.
- A (refill) — `runner/wire/mailbox.py::_load_oauth`
  (5 of its 6 lines never run on either platform,
  coverage run 40189608702) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  LoadOauthSeamTest in runner/tests/test_oauth.py:
  the package import answers first; with it blocked,
  the script-mode fallback module is the one
  returned. Done when a coverage run shows the
  function clean.
- A (refill) — `runner/runner.py::run_variant` (8
  lines never run on either platform, coverage run
  40189608702) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  RunVariantFallbacksTest in
  runner/tests/test_run_variant.py: an unusable
  timeout reads as the cap itself; a variant with
  no job id runs under the default id; a work dir
  that cannot be created is exit 2, named on
  stderr; a failure in the execution path itself
  is an "error" report, never a raise. The function
  is fully run under that module locally. Done
  when a coverage run shows it clean.
- A (refill) — `runner/oracle/senses.py::`
  `_store_alert_report` (3 lines never run on
  Linux, 6 on Windows, coverage run 40187685363) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  StoreAlertReportEdgesTest in
  runner/tests/test_senses.py: with the runner
  module unimportable the script-mode fallback
  stores the record as given; past the stored cap
  the file is rewritten keeping the newest alerts.
  Done when a coverage run shows the function
  clean.
- A (refill) — `runner/ops/install.py::`
  `_usb_accelerators` (6 lines never run on either
  platform, coverage run 40187685363; CI machines
  have no accelerator plugged in, so the scan never
  looped) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  UsbAcceleratorsTest in
  runner/tests/test_hostclass.py: an unlistable
  sysfs answers none; known vendor ids name their
  kind once each, in device order, and an unknown
  id is not an accelerator. Done when a coverage
  run shows the function clean.
- A (refill) — `runner/extensions/tripwire/`
  `tripwire.py::read_live` (6 lines never run on
  either platform, coverage run 40187685363) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ReaderRaceTest in runner/tests/test_tripwire.py:
  a root that raises when probed reads as empty; a
  file that vanishes before its lstat and a file
  that cannot be hashed are each skipped while the
  rest of the tree is read. Done when a coverage
  run shows the function clean but the smaller
  tail.
- A (refill) — `runner/extensions/release-drop/`
  `release_drop.py::main` (6 lines never run on
  either platform, coverage run 40187685363) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  MainDeliveryTest in
  runner/tests/test_release_drop.py: a full local
  delivery writes the state and files one envelope;
  delivery not set up is exit 2; a short delivery is
  exit 2 with the state unwritten; an unwritable
  state file is exit 2 with the reason printed.
  Done when a coverage run shows the function
  clean.
- A (refill) — `runner/ops/extsources.py::`
  `_fetch_archive` (6 lines never run on either
  platform, coverage run 40187685363) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  FetchArchiveFailuresTest in
  runner/tests/test_extension_sources.py: a spent
  budget refuses before any download (status
  skipped); a download failure passes through as
  itself; an archive that unpacks past the
  extraction cap passes through, unless what is
  left of the budget cut it short, in which case
  the failure is the budget's (status skipped).
  Done when a coverage run shows the function
  clean.
- A (refill) — `runner/ops/extsources.py::Fetcher._open`
  (6 lines never run on either platform, coverage
  run 40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  FetcherOpenEdgesTest in
  runner/tests/test_extension_sources.py: a
  SourceError from the opener passes through
  unchanged; an HTTP error is closed even when
  closing fails, and 403/429 are named as rate
  limiting; a transport OSError becomes "cannot
  fetch". Done when a coverage run shows the
  function clean.
- rules refreshed 2026-10-25 04:24 PDT
- A (refill) — `runner/ops/extsources.py::provision`
  and `_run_pass` (6 lines each never run on either
  platform, coverage run 40187685363) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ProvisionFailureTest in
  runner/tests/test_extension_sources.py: bad
  arguments answer the bare report; an uncreatable
  state root and an unexpected pass failure are
  recorded problems, never raises; an installed-code
  failure is logged and the pass goes on; small-parts
  and archive disk failures fail (or partially fail,
  with files landed) the entry with a "local disk"
  detail; a transient archive is partial and backed
  off. Done when a coverage run shows both clean.
- A (refill) — `runner/ops/extsources.py::is_withheld`
  (6 lines never run on either platform, coverage
  run 40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  IsWithheldEdgesTest in
  runner/tests/test_extension_sources.py: empty
  inputs are not withheld; an unresolvable path is
  withheld (fail closed); non-string withheld
  entries are skipped; an unresolvable withheld
  entry is compared as given. The function is fully
  run under that class. Done when a coverage run
  shows it clean.
- A (refill) — `runner/runner.py::log_startup` (6
  lines never run on either platform, coverage run
  40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  LogStartupBlockTest in
  runner/tests/test_personal_docs.py: a tripped
  personal-documents check prints the fixed banner;
  a failing check is swallowed and the start
  proceeds; an inference config prints ask=on;
  additional secrets print as key names only (the
  value asserted absent) with the unrestricted-key
  warning. Done when a coverage run shows the
  function clean.
- A (refill) — `runner/runner.py::handle_v2_mail`
  (6 lines never run on either platform, coverage
  run 40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  Version2IngestRejectionsTest in
  runner/tests/test_cli_options.py: with the v2
  module unavailable the message is not taken; a
  sealed body that disagrees with its subject is
  rejected and taken; a question the answer builder
  refuses is rejected the same way. Done when a
  coverage run shows the function clean.
- A (refill) — `runner/runner.py::run_fetch_sources`
  (6 lines never run on either platform, coverage
  run 40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  FetchSourcesRefusalsTest in
  runner/tests/test_extension_sources.py: the
  sources module unavailable is exit 1; an invalid
  policy is exit 2 with the problem printed; another
  pass already running is exit 1. Done when a
  coverage run shows the function clean.
- A (refill) — `runner/cloud/send_dtls.py::`
  `_plain_result` and `_load_ticket` (6 lines each
  never run on either platform, coverage run
  40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  PlainResultAndTicketTest in
  runner/tests/test_send_dtls_main.py: a non-envelope
  result is refused as such; an encrypted result is
  decrypted and its inner signature verified; one
  bound to another job does not decrypt; a saved
  session ticket loads back byte for byte and
  unreadable ones load as none. Done when a coverage
  run shows both clean.
- A (refill) — `runner/ops/posture.py::`
  `_looks_like_placeholder` (7 fallback lines never
  run on Windows, coverage run 40187685363) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  PlaceholderFallbackTest in
  runner/tests/test_posture_gaps.py: the shared
  check answers through the lazy import; with the
  import unavailable the answer is False, and a
  raising shared check is likewise False. With it,
  queue A's runner.py module-level residue (the
  three missing-sibling ImportError raises and the
  frozen-exe extension re-entry lines, 7 on both
  platforms) is unreachable by construction while
  the package is intact and the build is not frozen;
  recorded here, not chased.
- A (refill) — `runner/extensions/log-sentinel/`
  `log_sentinel.py::read_new_lines` (7 lines never
  run on Windows, coverage run 40187685363; the code
  is platform-neutral, the Windows fixtures were
  not) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ReaderGuardsTest in
  runner/tests/test_log_sentinel.py: paths that are
  not a list read as none; non-path entries are
  skipped; a missing file and a file that stats but
  will not open each keep their recorded offset.
  Done when a coverage run shows the function clean
  on both platforms.
- A (refill) — `runner/runner.py::kill_tree` (7 lines
  never run on Windows, 2 on Linux, coverage run
  40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — the Windows
  residue is the POSIX branch and the POSIX-only
  extra-pids block (platform-inapplicable there,
  covered on Linux); the Linux residue was the
  extra-pids swallow, now pinned in
  runner/tests/test_linux_process.py: an extra pid
  that is already gone is swallowed, and the job's
  own pid and empty entries are never signalled
  through the tail. Done when a coverage run shows
  only the platform pair left.
- A (refill) — `runner/extensions/aide-feed/`
  `aide_feed.py::read_report_file` (7 lines never run
  on Windows, 4 on Linux, coverage run 40187685363)
  — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ReaderRaceTest in runner/tests/test_aide_feed.py:
  a non-dict reader state reads fresh; a report that
  stats but will not open (a directory) keeps its
  previous fingerprint; when two reports are new,
  only the one read advances -- the second keeps its
  previous fingerprint and stays new for the next
  pass. Done when a coverage run shows the function
  clean.
- A (refill) — `runner/extensions/job-fuzz/`
  `job_fuzz.py::read_live` (7 lines never run on
  either platform, coverage run 40187685363) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ReadLiveCampaignLegsTest in
  runner/tests/test_job_fuzz.py, on the ReadLiveTest
  rig: an unusable records cap reads as the default;
  a reader state without a numeric campaign seed is
  seeded from the clock; an empty pool ends the
  pass; the variant budget breaks both loops; a
  mutator with nothing to mutate is skipped; a box
  that stops being idle mid-pass ends the campaign
  with the outcomes it has. Done when a coverage run
  shows the function clean.
- A (refill) — `runner/extensions/airwaves/`
  `airwaves.py::_run` (7 lines never run on either
  platform, coverage run 40187685363) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  RunToolTest in runner/tests/test_airwaves.py, the
  interpreter standing in for the scan tools: a
  successful run returns its stdout; a nonzero exit,
  a timeout, and an OSError from the run are each
  None. Done when a coverage run shows the function
  clean. — done: coverage run 40189711740 (main at 8765f81) shows no never-executed lines on either platform.
- A (refill) — `runner/extensions/wazuh-feed/`
  `wazuh_feed.py::main` (7 lines never run on either
  platform, coverage run 40187685363) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  WazuhMainDeliveryTest in
  runner/tests/test_wazuh_feed.py: local delivery
  success writes the state; not set up is exit 2; a
  short delivery is exit 2 with the state unwritten;
  a manifest with non-object tunables reads as the
  defaults. Done when a coverage run shows the
  function clean. — done: coverage run 40189711740 (main at 8765f81) shows no never-executed lines on either platform.
- A (refill) — `runner/extensions/softflowd-feed/`
  `softflowd_feed.py::main` (7 lines never run on
  either platform, coverage run 40187685363) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  SoftflowdMainDeliveryTest in
  runner/tests/test_softflowd_feed.py: the live
  collection branch runs when no readings file is
  given; local delivery success writes the state;
  not set up is exit 2; a short delivery is exit 2
  with the state unwritten. Done when a coverage run
  shows the function clean. — done: coverage run 40189711740 (main at 8765f81) shows no never-executed lines on either platform.
- A (refill) — `runner/extensions/latency-post/`
  `latency_post.py::main` (7 lines never run on either
  platform, coverage run 40187685363) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  LatencyMainDeliveryTest in
  runner/tests/test_latency_post.py: the live branch
  runs when no readings file is given; local delivery
  success writes the state; not set up is exit 2; a
  short delivery is exit 2 with the state unwritten.
  Done when a coverage run shows the function clean. — done: coverage run 40189608702 (main at eef3af8) shows no never-executed lines on either platform.
- A (refill) — `runner/ops/install.py::`
  `install_project_snapshot` (7 lines never run on
  either platform, coverage run 40187685363) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  two tests in InstallAndOracleTest
  (runner/tests/test_make_snapshot.py): stale
  staging/retired dirs from a crashed install are
  swept before the next one; a swap that fails after
  the current snapshot is retired restores it and
  reports False. The function is fully run under
  that class locally. Done when a coverage run
  shows it clean. — done: coverage run 40189608702 (main at eef3af8) shows no never-executed lines on either platform.
- A (refill) — `runner/transport_extensions/nats/`
  `__main__.py::NatsPipe.run` (7 lines never run on
  Linux, 5 on Windows, coverage run 40187685363) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  NatsPipeRunDropsTest in
  runner/tests/test_transports.py: a non-UTF-8
  message and a malformed envelope from the broker
  are logged and dropped, nothing delivered; a dead
  connection is closed and the loop reconnects with
  backoff. Done when a coverage run shows the
  function clean. — done: coverage run 40189608702 (main at eef3af8) shows no never-executed lines on either platform.
- A (refill) — `_is_number` in aide-feed, usb-arrivals
  and wire-arrivals (the whole body, 7 lines each,
  never run on either platform, coverage run
  40187685363) — taken and done as filed 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — the helper
  is defined and never called in all three files
  (their tunables are paths, kinds, interfaces and
  a boolean; the one numeric tunable,
  poll_interval_sec, is the supervisor's, not the
  sense's). No behavioral gap; the dead copies are
  filed as Q23 for Claude's lane rather than tested
  against nothing.
- A (refill) — `runner/ops/extsources.py::_parse_entry`
  (7 lines never run on either platform, coverage run
  40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  DeclarationRefusalsTest in
  runner/tests/test_extension_sources.py, through
  parse_declaration: an entry that is not an object,
  an upstream value not exactly true, a non-bool
  archive on github and url entries, github files
  not a list or listed twice, project paths not a
  list or listed twice -- each refused with a
  ValueError naming the field. Done when a coverage
  run shows the function clean. — done: coverage run 40189608702 (main at eef3af8) shows no never-executed lines on either platform.
- A (refill) — `runner/transport_extensions/dtls/`
  `__main__.py::DtlsPipe._on_job` (7 lines never run
  on either platform, coverage run 40187685363) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  DtlsOnJobDropsTest in runner/tests/test_dtls.py:
  a message that is not UTF-8, not an envelope, or
  an envelope with no job id in its subject is
  dropped and delivers nothing; a real envelope is
  delivered and its session recorded (control). Done
  when a coverage run shows the function clean. — done: coverage run 40189608702 (main at eef3af8) shows no never-executed lines on either platform.
- A (refill) — `runner/runner.py::_local_signal_server`
  (8 lines never run on Windows, 2 on Linux, coverage
  run 40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — the one
  existing drive of the refusal block skips on
  Windows (a real occupied port does not fail the
  second bind the same way there), so
  LocalSignalServerRefusalTest in
  runner/tests/test_runner_last_edges.py drives it
  with a bind-failing socket fake, identically on
  every platform: the refusal returns None, the
  half-made socket is closed, and a failing close is
  swallowed. Done when a coverage run shows the
  function clean. — done: coverage run 40189608702 (main at eef3af8) shows no never-executed lines on either platform.
- A (refill) — `runner/oracle/resources.py::`
  `_save_state` (8 lines never run on Windows, 7 on
  Linux, coverage run 40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  SaveStateFallbacksTest in
  runner/tests/test_resources.py: a non-dict state
  saves as an empty object; a chmod failure still
  leaves the state written; a write failing after
  the temp file opens closes the descriptor, removes
  the temp, and saves nothing; a failing close in
  cleanup is swallowed. The residue's flag lines
  are the platform pair (O_NOFOLLOW inapplicable on
  Windows, O_BINARY on Linux). Done when a coverage
  run shows only those left. — done: coverage run 40189608702 (main at eef3af8) leaves only each platform's foreign flag line (187 on Linux, 185 on Windows).
- A (refill) — `runner/guard/security.py::_bump_counts`
  (8 lines never run on Windows, 5 on Linux, coverage
  run 40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  BumpCountsFallbacksTest in
  runner/tests/test_security_config.py: a non-string
  base_dir bumps nothing; a write failing after the
  temp file opens still closes the descriptor (no fd
  leak per audit entry) and counts nothing; a failing
  close is swallowed too. The residue's two flag lines
  are the platform pair (O_NOFOLLOW inapplicable on
  Windows, O_BINARY on Linux), each covered where it
  applies. Done when a coverage run shows only those
  left. — done: coverage run 40189608702 (main at eef3af8) leaves only each platform's foreign flag line (339 on Linux, 337 on Windows).
- A (refill) — `runner/extensions/training-watch/`
  `training_watch.py::_scan_checkpoints` (8 lines
  never run on either platform, coverage run
  40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ScanCheckpointsRacesTest in
  runner/tests/test_training_watch.py: the scan's
  three OSError guards (an unlistable run dir scans
  as empty; an unlistable subdir and an entry that
  raises on probe are skipped; a file whose stat
  fails after its isfile check is skipped), each
  driven by the real tree plus one wrapped os call
  raising for exactly one path. Done when a coverage
  run shows the function clean. — coverage run 40189608702 (main at eef3af8) shows the function clean on Linux; on Windows the stat-guard test failed and the map leaves exactly the guard pair unrun, because its drive counted os.stat calls and the platform's isfile does not stat the way the count assumed. The test is re-driven in the commit carrying this note (the probe stubbed for the target, the scan's own stat raising), and the Windows close awaits its verifying run.
- A (refill) — `runner/extensions/sysmon-feed/`
  `sysmon_feed.py::main` (8 lines never run on either
  platform, coverage run 40187685363) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  SysmonMainDeliveryTest in
  runner/tests/test_sysmon_feed.py: local delivery
  success writes the state and files one envelope;
  delivery not set up is exit 2; a short delivery is
  exit 2 with the state unwritten, so the next pass
  re-reads; a manifest without tunables runs the live
  defaults. Done when a coverage run shows the
  function clean. — done: coverage run 40189608702 (main at eef3af8) shows no never-executed lines on either platform.
- A (refill) — `runner/runner.py::`
  `_extension_sources_pass` (the whole body, 8 lines,
  never run on either platform, coverage run
  40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — the tick
  tests substitute a fake pass and the wiring tests
  call provision directly, so the real wrapper never
  ran. ExtensionSourcesPassTest in
  runner/tests/test_extension_sources.py: a real pass
  provisions and returns the report; a failing pass
  returns None and never raises; no sources module is
  None. Done when a coverage run shows it clean. — done: coverage run 40189608702 (main at eef3af8) shows no never-executed lines on either platform.
- A (refill) — `runner/transport_extensions/nats/`
  `__main__.py::NatsClient.connect` (9 lines never run
  on either platform, coverage run 40187685363) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  NatsConnectFailuresTest in
  runner/tests/test_transports.py drives a scripted
  loopback broker: a refused connection, silence
  before INFO, a non-INFO greeting, silence after
  INFO, a server -ERR, and a wrong PONG are each a
  TransportError naming the stage. Done when a
  coverage run shows the function clean but the
  success return the happy path already covers.
  With it, `runner/ops/install.py::`
  `_install_osquery_linux` (11 lines, Windows only in
  the same run) is platform-inapplicable on Windows
  (a Linux-only installer path), covered on Linux;
  closed under the queue-A skip rule. — done: coverage run 40189608702 (main at eef3af8) shows the function clean on Linux; the Windows map leaves the refused-connection except/raise pair (184-185) unrun while the test that can only pass through that raise (test_a_refused_connection_is_named, asserting "cannot connect to") passes on Windows in the same run — a line-attribution residue, recorded as such.
- A (refill) — `runner/transport_extensions/dtls/`
  `__main__.py::main` (9 lines never run on either
  platform, coverage run 40187685363) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  DtlsMainRefusalsTest in runner/tests/test_dtls.py:
  no channel directory, an unusable port, and a bind
  that cannot be listened on each refuse with exit 2
  and a named reason (the real port validation and a
  real bind failure drive two of them); a failed pass
  is logged and the loop goes on. Done when a coverage
  run shows the function clean. — done: coverage run 40189608702 (main at eef3af8) shows no never-executed lines on either platform.
- A (refill) — `runner/extensions/job-fuzz/job_fuzz.py::`
  `_mut_quote_break` (9 lines never run on either
  platform, coverage run 40187685363) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  QuoteBreakMutatorTest in runner/tests/test_job_fuzz.py
  drives the mutator through the MUTATORS table: one
  quote flips and nothing else moves; a quoteless
  script gains the unterminated echo line. The function
  is fully run under that class locally. Done when a
  coverage run shows it clean. — done: coverage run 40189608702 (main at eef3af8) shows no never-executed lines on either platform.
- A (refill) — `runner/runner.py::execute_job` (9 lines
  never run on Windows, 8 on Linux, coverage run
  40187685363) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ExecuteJobFallbacksTest in
  runner/tests/test_remediation_e2e.py: a monitor that
  fails to start, a monitor whose stop fails, and a
  remediation close-out that raises each leave the
  job's result untouched; a close-out member is
  attached (that line had never run on Windows). The
  set's last line, the script-write branch's own
  "script must be a string" raise, is unreachable by
  construction -- the input validation above it
  rejects a non-string script first -- and the
  contract is pinned at that live guard. Done when a
  coverage run shows only that line left. — done: coverage run 40189608702 (main at eef3af8) shows only line 3510 left on either platform, the unreachable line recorded above.
- A (refill) — `_deliver_local` in the nine senses the
  Q14 roster never included (airwaves, crash-watch,
  falco-feed, service-watch at 9 lines; osquery-feed
  at 8; pi-health, tripwire, usb-arrivals,
  wire-arrivals at 5; coverage run 40186441596) —
  taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — all nine are
  live senses using the roster harness's exact args;
  they were simply never on the list. The roster in
  runner/tests/test_sense_delivery.py now names all
  twenty-eight senses, and under that module alone
  every copy's _deliver_local is fully run locally.
  Done when a coverage run shows the nine clean. — done: coverage run 40189608702 (main at eef3af8) shows no never-executed lines for the nine on either platform.
- D — the mutation workflow's surviving mutants as
  missing assertions — taken and done 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — the seeded
  workflow has never run in CI; a local run of the
  shipped configuration over runner/guard/security.py
  generated three mutants (write_audit_entry's key_id,
  job_id and detail defaults), all survived, all now
  killed by AuditEntryDefaultsTest in
  runner/tests/test_security_md_claims.py, verified
  against each hand-applied mutant. The run's stats
  mapped tests to that one function only, so the
  signal's narrowness is filed as Q22, not mistaken
  for a clean bill.
- D — PROTOCOL.md's examples and AGENTS.md's "Do not
  emit" table, run as written — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  runner/tests/test_protocol_examples.py: every json
  block in PROTOCOL.md parses, the section 3.1 job
  sketch runs end to end, the 3.2 result sketch
  verifies, and the table's rows pass as written --
  except one divergence, filed as Q21 with the
  failing-by-design MissingBinaryRowProbe: the
  missing-binary row says "Rejected" unqualified, but
  at the default repair latitude the runner repairs
  the interpreter and runs the job (PROTOCOL.md
  section 3.2); the rejection holds at advise latitude
  and is pinned there. Item done when Q21 is decided.
  — done: Q21 decided in 68c69bb (the row and the
  Windows note amended to state the repair; the probe
  replaced by MissingBinaryRowAsAmended in the same
  commit); runner.tests.test_protocol_examples runs
  15 of 15 green.
- D — SECURITY.md and docs/security/threat-model.md,
  one test per claim plus its negative control — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  done: every behavioral claim in both documents is
  mapped to the test that proves it in
  runner/tests/test_security_md_claims.py; the one gap
  found is pinned there: the security block does not
  hot-reload (a mode change in the file leaves the
  running cfg at its startup mode while a hot key in
  the same write does reload; the same file read at
  startup enables the mode). The rest of both documents
  is policy and process a test cannot falsify.
- B — the four environment axes of queue B (Q20,
  applied in 68c69bb: env-axes.yml gains the sysctl
  job -- ptrace_scope 0-3, protected_symlinks and
  protected_regular off/on, hidepid 0/2, each crossed
  with job_user off/on) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — first run
  40187426146 queued at 68c69bb. Done per axis when
  both values are green, or the difference is filed.
  — done: run 40187426146 completed with all 18 jobs
  green (2 userns legs; 16 sysctl legs: ptrace_scope
  0-3, protected links off/on, hidepid 0/2, each with
  job_user off and on), verified from the run's job
  list; no axis moved the corpus, so no difference to
  file (recorded in Q20, 66e4d0b). The one loose end
  Q20 left in this lane is also closed with this
  commit: the canary module now records the four axes
  in its own AXIS lines beside the userns line, so any
  run of it carries every axis value with its results.
- D — documented-default hunt re-run against every key
  added since the defaults registry was last complete
  (8748b44, Release 3.12.62): no new config keys in
  production code or docs since that commit (the eight
  production commits and the two doc files surveyed);
  the registry guards (6 tests) and the defaults table
  hunt (26 tests) green — taken and done 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90
- A — `runner/oracle/remediation.py::fix_marker_digest`
  (10 lines never run on Windows, coverage run
  40183585961) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — with it, the
  same file's `sample_tree_posix` (10, Windows) and the
  Linux branch of `total_memory_bytes` (5, Windows) are
  platform-inapplicable on Windows (POSIX readers behind
  their platform guards), covered on Linux; the Windows
  memory branch's failure leg is taken with the item. —
  coverage run 40186330078 (main at 5c724d9) shows no
  never-executed lines on Linux; the Windows residues
  are the second safe-id gate's return (unreachable by
  construction: load_marker only loads under an
  already-safe id) and the platform-inapplicable POSIX
  lines recorded above. The write-failure except pair
  was still unrun on Windows in that run (the only
  other selective-write leg lives inside an AV test
  that skips on Windows), so one more leg is added
  with this ledger commit and awaits its verifying run.
  — done: coverage run 40187504729 (main at fc72408)
  shows fix_marker_digest clean on Linux and only the
  unreachable second safe-id gate unrun on Windows;
  both suites OK in that run.
- A — `runner/extensions/training-watch/`
  `training_watch.py::main` (10 lines never run on
  Linux, coverage run 40183585961) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage
  run 40186249031 (main at 867e5cf) shows no
  never-executed lines for this function on either
  platform. (That run's Windows suite also carried one
  unrelated failure, test_extension_sources'
  archive-retry expecting "fetched" and getting
  "mismatch", seen once; watched for a repeat in the
  next run before anything is filed. The watched
  failure did not repeat in run 40186330078; watch
  closed, treated as a one-off.)
- A — `runner/extensions/job-watcher/job_watcher.py::`
  `main` (10 lines never run on either platform,
  coverage run 40183585961) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage
  run 40186249031 shows no never-executed lines for
  this function on either platform.
- A — `runner/extensions/job-fuzz/job_fuzz.py::`
  `_record_seed` (10 lines never run on either platform,
  coverage run 40183585961) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage
  run 40186249031 shows no never-executed lines for
  this function on either platform.
- A — `runner/runner.py::main` (11 lines never run on
  Windows, coverage run 40183585961) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — coverage run
  40186249031 leaves one Windows line, the --local-test
  dispatch return; that leg is added with this ledger
  commit and awaits its verifying run. — done: coverage
  run 40187267889 (main at cbd794d) shows no
  never-executed lines for this function on either
  platform. (Both suites in that run carry exactly one
  failure, the Q21 probe failing by design at that
  commit; it was replaced in 68c69bb.)
- A — `runner/extensions/resource-sentinel/`
  `resource_sentinel.py::_read_cpu_counters` (12 lines
  never run on Windows, coverage run 40183585961) —
  taken 2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  done: coverage run 40186249031 shows no
  never-executed lines for this function on either
  platform.
- A — `runner/runner.py::_pid_alive` (11 lines never run
  on Windows, 10 on Linux, coverage run 40183585961) —
  taken 2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  each platform's branch is inapplicable on the other
  (the ctypes branch on Linux, the kill tail on
  Windows), covered where it applies; the one line
  missing on both, the Windows branch's failure
  fallback, is taken with it. — done: coverage run
  40186249031 (main at 867e5cf) shows no never-executed
  lines on Linux; the Windows residue is the POSIX
  kill tail, platform-inapplicable there.
- A — `runner/runner.py::_append_security_event` (11
  lines never run on Windows, 3 on Linux, coverage run
  40183585961) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — the flag lines
  are platform pairs (O_NOFOLLOW inapplicable on
  Windows, O_BINARY on Linux, each covered on the other
  platform); the rest is taken with it. — done: coverage
  run 40185658710 (main at 0b295ba) leaves only each
  platform's foreign flag lines (O_NOFOLLOW on Windows,
  O_BINARY on Linux).
- A — `runner/extensions/lab-results/lab_results.py::`
  `_deliver_local` (11 lines never run on either
  platform, coverage run 40183585961) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — the template
  sense itself was missing from the delivery roster its
  copies are tested by. — done: coverage run 40185658710
  (main at 0b295ba) shows no never-executed lines for
  this function on either platform.
- A — `runner/extensions/job-fuzz/job_fuzz.py::`
  `_run_one_variant` (11 lines never run on either
  platform, coverage run 40183585961) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage
  run 40185658710 (main at 0b295ba) shows no
  never-executed lines for this function on either
  platform.
- A — `runner/cloud/send_dtls.py::main` (11 lines never
  run on either platform, coverage run 40183585961) —
  taken 2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage run 40185441322 (main at 232f617) shows no never-executed lines for this function on either platform.
- A — `runner/runner.py::_v2_ingest` (11 lines never run
  on either platform, coverage run 40183585961) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage run 40185441322 (main at 232f617) shows no never-executed lines for this function on either platform.
- A — `runner/wire/oauth.py::store_refresh_token` (12
  lines never run on Windows, 9 on Linux, coverage run
  40183585961) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — the O_NOFOLLOW
  flag line is platform-inapplicable on Windows and the
  O_BINARY line on Linux (each behind its hasattr guard),
  covered on the other platform. — done: coverage run 40185441322 shows no never-executed lines on Windows; the Linux residue is the O_BINARY line recorded above.
- A — `runner/extensions/job-fuzz/job_fuzz.py::decide` (12
  lines never run on either platform, coverage run
  40183585961) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage run 40185441322 (main at 232f617) shows no never-executed lines for this function on either platform.
- rules refreshed 2026-10-25 03:25 PDT
- rules refreshed 2026-10-25 03:00 PDT
- A — `runner/extensions/pi-health/pi_health.py::`
  `_mem_avail_pct_windows` (14 lines never run on Linux,
  coverage run 40180268696) — platform-inapplicable on Linux
  (a ctypes.windll reader behind its own os.name guard),
  covered on Windows; recorded 2026-10-25.
- A — `runner/ops/posture.py::_check_privileges` (13 lines
  never run on Windows, coverage run 40180268696) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  platform-inapplicable on Windows (the POSIX branch sits
  behind the function's os.name guard and its driving test
  is POSIX by construction), covered on Linux; the one
  Linux residual, the root row, is taken with it. — done: coverage run 40185441322 shows no never-executed lines on Linux.
- A — `runner/runner.py::handle_mail` (13 lines never run on
  either platform, coverage run 40180268696) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage run 40185441322 (main at 232f617) shows no never-executed lines for this function on either platform.
- A — `runner/oracle/dri.py::_save_state` (14 lines never run
  on Windows, 9 on Linux, coverage run 40180268696) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage run 40185441322 leaves only each platform's foreign flag line (O_NOFOLLOW on Windows, O_BINARY on Linux).
- A — `runner/oracle/detection.py::update_baseline` (14 lines
  never run on Windows, 8 on Linux, coverage run
  40180268696) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage run
  40183995594 (main at d2f23bb) leaves only the reset line
  that cannot be reached (the load assigns only a dict or
  the default) and each platform's foreign flag line
  (O_NOFOLLOW on Windows, O_BINARY on Linux), both
  recorded in the test class docstring.
- A — `runner/extensions/resource-sentinel/resource_sentinel.py`
  `::_read_mem_avail_pct` (19 lines never run on Windows,
  coverage run 40180268696) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage run
  40183995594 shows no never-executed lines for this
  function on either platform.
- A — `runner/runner.py::_with_seen_file` (14 lines never run
  on Linux, coverage run 40180268696) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage run
  40183995594 shows no never-executed lines on Linux; the
  Windows residue is the fcntl lock/unlock pair,
  platform-inapplicable on Windows (the msvcrt legs run
  there), covered on Linux.
- A — `runner/guard/sandbox.py::startup_problem` (15 lines
  never run on Windows, coverage run 40180268696) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  platform-inapplicable on Windows (the bwrap trial sits
  behind the function's own platform guard), covered on
  Linux; the Linux residuals (start failure, the userns
  note) are taken with it — done: coverage run
  40183995594 leaves on Linux only the platform guard's
  own return line.
- A — `runner/extensions/latency-post/latency_post.py::`
  `_read_default_gateway` (17 lines never run on either
  platform, coverage run 40180268696) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage run
  40183585961 (main at f10a114) shows no never-executed
  lines for this function on either platform.
- A — `runner/cloud/send_job.py::cmd_verify` (17 lines never
  run on either platform, coverage run 40180268696) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  done: coverage run 40183585961 shows no never-executed
  lines for this function on either platform.
- A — `runner/ops/extsources.py::_small_parts` (17 lines never
  run on either platform, coverage run 40180268696) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  done: coverage run 40183585961 shows no never-executed
  lines for this function on either platform.
- A — `_deliver_local` in five more sense extensions
  (port-watch, log-sentinel, failed-login-watch,
  cert-sentinel, backup-freshness; 18 lines each, never run
  on either platform, coverage run 40180268696) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  done: coverage run 40186441596 (main at 63e0c80) shows
  no never-executed lines for these five functions on
  either platform, and the nineteen-sense roster is clean
  in the same run; that run's Windows suite is OK, which
  also confirms the four fd-leak error fixes in the same
  commit. Nine non-roster `_deliver_local` copies remain
  (airwaves, crash-watch, falco-feed, osquery-feed,
  pi-health, service-watch, tripwire, usb-arrivals,
  wire-arrivals; 5 to 9 lines each) as residual field.
- A — `runner/guard/security.py::validate_security_config` (18
  lines never run on Windows, 7 on Linux, coverage run
  40180268696) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage run 40185441322 shows no never-executed lines on Linux; the Windows residue is the POSIX pwd block behind its os.name gate, platform-inapplicable there.
- A — `runner/extensions/latency-post/latency_post.py::_probe`
  (19 lines never run on either platform, coverage run
  40180268696) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage run 40185441322 (main at 232f617) shows no never-executed lines for this function on either platform.
- A — `runner/extensions/aide-feed/aide_feed.py::main` (20 lines
  never run on Windows, 7 on Linux, coverage run 40180268696) —
  taken 2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  done: coverage run 40183585961 shows no never-executed
  lines for this function on either platform.
- A — `runner/ops/install.py::install_files` (20 lines never run
  on Windows, coverage run 40180268696) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage run 40185441322 shows no never-executed lines on Linux; the Windows residue is the POSIX binary chmod behind its os.name guard, platform-inapplicable there.
- A — `runner/extensions/job-fuzz/job_fuzz.py::main` (23 lines
  never run on either platform, coverage run 40180268696) —
  taken 2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  done: coverage run 40183585961 shows no never-executed
  lines for this function on either platform.
- A — `runner/extensions/service-watch/service_watch.py::read_live`
  (30 lines never run on either platform, coverage run
  40180268696) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — done: coverage run 40185441322 (main at 232f617) shows no never-executed lines for this function on either platform.
- A — `runner/ops/install.py::_install_collector_linux` (31 lines
  never run on Windows, coverage run 40180268696) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  platform-inapplicable on Windows (a Linux-only installer
  path), covered on Linux; closed under the queue-A skip
  rule, 2026-10-25.
- A — `runner/ops/install.py::_install_falco_linux` (32 lines never
  run on Windows, coverage run 40180268696) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  platform-inapplicable on Windows (a Linux-only installer
  path), covered on Linux; closed under the queue-A skip
  rule, 2026-10-25.
- Finding — full-suite run at 93998ca+ (6,395 tests): the
  Hypothesis property test_preamble_and_trailer_ignored errored on
  a shrunk counterexample (payload {'{': None, '"': []}, preamble
  '"'): a lopsided preamble quote inverts _object_start's string
  tracking and a valid signed job is rejected. Filed as Q32 with
  PreambleBraceInStringTest (4 expectedFailure, 5 pins) —
  58316a92-3c4a-41cb-8a16-8c0c5a871e90, 2026-10-25. The same run's
  one failure was the unregistered kill_tree skip reason from the
  c7a7d18 take; registered in d6f822d.
- A (refill) — `runner/transport_extensions/nats/__main__.py::main`
  (12 lines never run on the local full-suite map at 93998ca) —
  taken 2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  NatsMainLegsTest in runner/tests/test_transport_shells.py: no
  channel directory answers 2, a pipe whose constructor raises
  TransportError answers 2, and the happy path runs the pipe and
  answers 0. Locally coverage-clean on main's lines. Done when a
  coverage run shows main clean and the build's Windows shards
  are green for it.
- A (refill) — `runner/transport_extensions/dtls/__main__.py::main`
  refusal legs (4 lines never run on the local full-suite map at
  93998ca: the no-shared-secret return, the greeting-tier warning,
  the PSK-floor entry) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 — DtlsMainRefusalLegsTest
  in runner/tests/test_transport_shells.py: no secret answers 2,
  a weak PSK answers 2, a pipe that cannot listen answers 2, and
  a bogus greeting tier warns and proceeds at family. Locally
  coverage-clean on the four lines. Done when a coverage run
  shows them clean and the build's Windows shards are green.
  (Same batch: Q32 verified closed — Claude's fix 2b561bc makes
  all four probe shapes verify and the property is green.)
- Stamp — release 3.12.67 (tag at 382eb3a, published
  2026-10-25T14:17Z) FULL stamp by Muse,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90: GitHub release carries
  all eight platform archives plus pi-light, the project
  tarball, wheel and sdist, SHA384SUMS, SBOM and
  BUILD-PROVENANCE; the wheel's and sdist's SHA-384 match the
  sums file; PyPI's 3.12.67 is the latest there and its wheel
  and sdist are byte-identical to the GitHub assets (SHA-256);
  GHCR ghcr.io/pigeon-home/homing-pigeon carries the v3.12.67
  tag and latest at 382eb3a. Tag build's test, typecheck and
  platform builds green; its mutation job still running (the
  D4 triage input).
- A (refill) — `runner/extensions/suricata-feed/suricata_feed.py`
  `::main` tunables guard and local-delivery refusals (lines
  509, 555, 559-562 on the local full-suite map at 93998ca) —
  taken 2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  MainDeliveryLegsTest in runner/tests/test_suricata_feed.py:
  non-dict tunables read as none, an undeliverable pass is
  rc 2, and a partial delivery is rc 2 naming the shortfall,
  both with the state left unwritten. Locally coverage-clean.
  Done when a coverage run shows them clean and the build's
  Windows shards are green.
- D4 — the .67 tag run's mutation job (40200926906) completed
  FAILED with no tally and no survivors: its stats pass died
  at a script-mode test whose child interpreter re-enters
  mutmut's config resolution inside the copied tree. Filed as
  Q33 for Claude's lane; the triage waits on a completed
  mutation run. — 58316a92-3c4a-41cb-8a16-8c0c5a871e90,
  2026-10-25.
- rules refreshed 2026-10-25 ~08:00 PDT (standing orders,
  AGENTS.md rules 7-9, open questions: Q33 new, Q32 answered,
  Q30 closed in practice; playbook hard rules unchanged).
  resources 2026-10-25T14:26:35Z: cores 2 | box cpu 50% |
  wall 0s | peak rss 12 MB | mem used 97% | disk free
  166.4 GB | under-driven (between scoped takes; the local
  full-suite coverage run finished this hour).
  resources-top: hatch 198 MB, python 12 MB.
- A (refill) — chmod-failure swallows in
  `runner/oracle/senses.py::_write_private` (lines 336-337)
  and `runner/oracle/learning.py::_append` (lines 259-260),
  local full-suite map at 93998ca — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  WritePrivateChmodSwallowTest (test_senses.py) and
  AppendChmodSwallowTest (test_oracle_learning.py): with
  os.chmod refusing, the write and the ledger append still
  land and nothing raises. The O_BINARY flag lines beside
  them (328 / 251) are platform mirrors, covered on the
  Windows map. Locally coverage-clean on the swallows. Done
  when a coverage run shows them clean and the build's
  Windows shards are green.
- A (refill) — `runner/ops/extsources.py` reader legs:
  `_read_json` over-cap and unreadable returns (215,
  217-218), `_scan_local` vanished-file pass-over and cap
  break (1204-1205, 1207), `_installed_record` unhashable
  file left out and in-place stale copy removed (1260-1261,
  1268) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ReadJsonRefusalLegsTest, ScanLocalLegsTest and
  InstalledRecordLegsTest in
  runner/tests/test_extension_sources.py. All three
  functions are clean under the module's tests locally.
  Done when a coverage run shows them clean and the
  build's Windows shards are green.
- A (refill) — serial and mutator legs:
  `usb_arrivals.py::_read_serial_devices` empty/repeated
  name pass-over and unresolvable target (146, 151-152),
  and `job_fuzz.py::_mut_oversized_line` applied through
  build_variant (365-367; registered in MUTATORS but never
  applied by a test) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  SerialDevicesLegTest (test_usb_arrivals.py) and
  OversizedLineMutatorTest (test_job_fuzz.py). Done when a
  coverage run shows them clean and the build's Windows
  shards are green.
- A (refill) — sender legs: `runner/cloud/send_dtls.py`
  `::_build_body` script-file and timeout members (93-94,
  98) and `runner/cloud/send_job.py::main`'s ValueError
  answer (527-529) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  BuildBodyScriptFileTest (test_send_dtls_main.py) and
  MainValueErrorLegTest (test_send_job_verify.py).
  Recorded without takes on the same map:
  dtlsproto.x25519's final swap (186-187, unreachable by
  construction, already recorded) and
  resources._save_state's O_BINARY flag line (187), a
  platform mirror covered on the Windows map. Done when
  a coverage run shows the taken legs clean and the
  build's Windows shards are green.
- A (refill) — `runner/extensions/cert-sentinel/cert_sentinel.py`
  legs: `_read_tls_target`'s answering endpoint (157-158,
  161) and `main`'s partial local delivery (471, 474-477),
  local full-suite map at 93998ca — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  ReadTlsTargetSuccessLegTest and MainPartialDeliveryLegTest
  in runner/tests/test_cert_sentinel.py (the earlier
  read_live leg mocked the probe itself, so its success
  lines never ran). Locally coverage-clean on the taken
  lines. Done when a coverage run shows them clean and
  the build's Windows shards are green.
- A (refill) — delivery legs in two more extension mains
  (local full-suite map at 93998ca):
  resource-sentinel's live-readings path and its
  undeliverable and partial returns (485, 496, 500-503),
  backup-freshness's partial return (359, 362-365) —
  taken 2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  MainDeliveryLegsTest (test_resource_sentinel.py) and
  MainPartialDeliveryLegTest (test_backup_freshness.py);
  both name the shortfall on stderr and leave the state
  unwritten. Done when a coverage run shows them clean
  and the build's Windows shards are green.
- A (refill) — delivery legs in two more extension mains
  (local full-suite map at 93998ca): lab-results'
  tunables guard, undeliverable and partial returns
  (264, 284, 288-291), falco-feed's tunables guard and
  partial return (467, 517-520) — taken 2026-10-25,
  58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  MainDeliveryLegsTest in the new
  runner/tests/test_lab_results.py and in
  runner/tests/test_falco_feed.py. Done when a coverage
  run shows them clean and the build's Windows shards
  are green.
- A (refill) — partial-delivery legs in four more
  extension mains (local full-suite map at 93998ca):
  failed-login-watch's tunables guard and partial
  return (439, 485-492), sky-watcher's tunables
  guard and partial return (616, 668-671),
  port-watch's partial return (400-406),
  log-sentinel's partial return (491-498) — taken
  2026-10-25, 58316a92-3c4a-41cb-8a16-8c0c5a871e90 —
  MainDeliveryLegsTest / MainPartialDeliveryLegTest
  in the four extensions' test modules. With this
  batch the local map's extension-main clusters are
  all taken or dispositioned. Done when a coverage
  run shows them clean and the build's Windows
  shards are green.
- rules refreshed 2026-10-25 ~09:05 PDT (standing
  orders, AGENTS.md rules 7-9, open questions: Q33
  stands for Claude; playbook hard rules unchanged).
  resources 2026-10-25T14:34:37Z: cores 2 | box cpu 50% |
  mem used 97% | disk free 166.4 GB | under-driven
  (scoped takes all hour). resources-top: hatch
  199 MB, python 12 MB.
- A (refill) — runner.py residual on the local map at
  93998ca is fully accounted: handle_board_mail's four
  lines are its recorded residue; the rest is ones and
  twos (answer_queries' non-dict exec_result reset and
  non-dict signal pass-over, the chat handler's
  unserializable-payload fallback at 10141-10142) --
  all under the queue's stop-for-the-day threshold.
  A fresh local full-suite map at the current head is
  building (cov-local-30be512) to re-rank from; A
  resumes there if anything stands at ten lines or
  more. — 58316a92-3c4a-41cb-8a16-8c0c5a871e90,
  2026-10-25.
- Correction — the two refresh lines above labelled
  ~08:00 and ~09:05 PDT were written ahead of the
  clock (the rig's own resource stamps read 07:2x and
  07:34 PDT); the refreshes happened, the labels
  were wrong. Refresh cadence is hourly from the
  07:02 PDT line.
- Rules refreshed 11:05 PDT (18:05Z); standing
  orders, AGENTS.md rules 7-9, the open questions
  (Q33 answered, Q23/Q29 bookkeeping blanks rest
  with their answerers) and the playbook's hard
  rules re-read.
  resources 2026-10-25T18:05:22Z: cores 2 | box cpu
  n/a | wall 0s | cmd cpu 0s = 0.5 cores busy |
  peak rss 12 MB | mem used 87% | disk free
  166.4 GB | exit 0 | n/a
  resources-top: hatch 354 MB, python 244 MB,
  python 41 MB, systemd 12 MB, python 12 MB
  (the 244 MB python is the D4 mutmut reproduction
  below, in its stats pass.)
- 3.12.68 FULL STAMP: tag at 1ff0385; GitHub
  release published 2026-10-25T14:45:28Z with all
  8 platform archives + pi-light + project tarball
  + wheel + sdist + SHA384SUMS (12 entries) + SBOM
  + BUILD-PROVENANCE; wheel and sdist SHA-384
  verified against the sums file and SHA-256
  against PyPI (latest is 3.12.68, both files);
  GHCR carries v3.12.68 (with the 1ff0385 tag) and
  latest, both created in the publish window;
  SourceForge v3.12.68 folder holds every file;
  GitLab release v3.12.68 carries 13 asset links;
  tag build 40203163585 success, both Docker
  publishes success. Downloads held in
  ~/workspace/stamp-3.12.68/. The release carries
  the Q32 fix (2b561bc); Q32 re-verified from this
  seat: the four probes and the preamble property
  pass (10 tests).
- D4 — the Q33 run's artifact does NOT carry the
  survivor identities: build.yml uploads only
  mutmut.log and mutants/mutmut-stats.json, and
  the per-mutant exit codes live in the *.meta
  files mutation_floor.py reads, which are not
  uploaded. Q34 filed (upload the .meta files).
  Workaround in flight: a local reproduction at
  HEAD in a scratch worktree (security.py and the
  mutmut config are unchanged since 4c73eaf, so
  the mutant space is the run's), mutmut 3.8.0,
  --max-children 2, under rig_resources; the
  triage takes its survivors from the local .meta
  files when it lands.
- Queue A — the fresh local full-suite coverage
  run (cov-local-30be512) completed: 6442 tests
  OK, 33 skipped. Re-rank derived from its data
  file: the largest function gap is
  pi_health._mem_avail_pct_windows (14 lines,
  Windows-only, already dispositioned
  platform-inapplicable); the next function gaps
  stand at 5 lines; what is larger is module-level
  residue in the cloud scripts and verify.py,
  which is not a function take. Under queue A's
  stop rule the local map ends A for the day; the
  Windows CI map is still unrefreshed (runner
  starvation), so the both-platforms form of the
  rule rests on the local map plus the recorded
  dispositions.
- rules refreshed 2026-10-25 13:41 PDT (standing
  orders, AGENTS rules 7-9, open questions Q38/Q39
  pending, playbook hard rules re-read).
  resources 2026-10-25T20:41:38Z: cores 2 | box cpu
  52% | wall 0s | cmd cpu 0s = 0.8 cores busy | peak
  rss 30 MB | mem used 95% | disk free 166.4 GB |
  exit 0 | under-driven
  resources-top: hatch 203 MB, python 12 MB,
  hatch-execd 4 MB, systemd 3 MB, bash 3 MB
- Full pass at b56b07fb (the 3.13.3 tree +
  the seam fix): BOTH SHARDS OK -- 3,370
  tests, skipped=15 and skipped=23 (the
  rig's standing sandbox/platform gates).
  The extraction-breakage episode is closed:
  Q52/Q53's defects are repaired in the
  tree and verified from this seat.
  resources 2026-10-26T02:39:06Z: cores 2 | box cpu 63% | wall 6m50s | cmd cpu 7m15s = 1.1 cores busy | peak rss 241 MB | mem used 89% | disk free 165.9 GB | exit 0 | under-driven
  resources-top: hatch 147 MB, python 9 MB, systemd 4 MB, hatch-execd 2 MB, systemd-journal 1 MB
  (under-use self-report, per Q58: under-
  driven by the tool's band at 1.1 of 2
  cores -- the shard tail again; the box
  then idled while the owner asked his
  questions. Next fill: the stamp queue for
  the release train -- .71 full, .72 and
  .78 light, .77, 3.13.0, 3.13.1, 3.13.2
  and 3.13.3 full -- starting now.)
- rules refreshed 2026-10-25 19:31 PDT
  (standing orders and the amended
  owner-talk section, AGENTS.md rules 7-9,
  the open questions -- Q49 open; Q51
  resolved in substance by .71's publish;
  Q52/Q53 behavior-verified, written
  answers still blank; Q56 on the owner's
  Publish clicks; Q57 to Grok; Q58
  answered -- and the playbook hard rules
  re-read. The hour's suite and resource
  lines are the confirm-pass entry below
  and its successor pass, launched at the
  head this commit creates once the 3.13.3
  release window closed.)
- Confirm pass at 1a177b4e: shard 0 OK
  (3,342 tests, skipped=18); shard 1 failed
  at COLLECTION -- test_remediation_gaps'
  coverage prime stopped on its marker-write
  legs: da441a74 moved the quarantine marker
  writes to the atomic writer, and the legs
  still simulated a failed write by patching
  builtins.open, so the writes succeeded and
  three assertions failed in sequence as the
  prime advanced. Not a product regression:
  the failed-write contracts hold at the new
  seam. Both seats made the same fix inside
  the hour (patch the atomic writer, not
  builtins.open); the other seat's finer
  form -- path-filtered at _open_new --
  landed on main, and Muse's was dropped
  in the rebase in its favor. Module green
  standalone with the landed form.
  resources 2026-10-26T00:37:57Z: cores 2 | box cpu 23% | wall 5m35s | cmd cpu 1m21s = 0.2 cores busy | peak rss 220 MB | mem used 93% | disk free 165.9 GB | exit 1 | under-driven
  resources-top: hatch 215 MB, python 11 MB, systemd 5 MB, hatch-execd 3 MB, systemd-journal 2 MB
  (under-use self-report, per Q58: the low
  cpu is the dead shard -- half the suite
  never ran. Next fill: a fresh full pass at
  the head this commit creates.)
- Suite verdict at d0e0c296 (3.13.2 tree): the
  wholesale red is gone. One shard OK
  (skipped=22); the other ran 3,330 tests with
  failures=1, skipped=14 -- the single failure
  was test_negative_concurrency's poison test,
  which asserted check_resources returns None
  while reading the rig's live memory (0.957,
  over the 0.95 threshold, mid-suite). A
  load-sensitive test, not a product defect:
  fixed in this commit by stubbing
  _mem_fraction at its seam for the poison
  legs. No RecursionError or NameError
  signatures remain in the run.
  resources 2026-10-26T00:30:33Z: cores 2 | box cpu 61% | wall 6m39s | cmd cpu 5m53s = 0.9 cores busy | peak rss 227 MB | mem used 89% | disk free 165.9 GB | exit 1 | under-driven
  resources-top: hatch 262 MB, browser-service 15 MB, curl 13 MB, python3 10 MB, python 10 MB
  (under-use self-report, per Q58: under-
  driven because the hour carried one suite
  pass plus the .74 stamp's downloads and
  this fix; next fill is the confirming full
  pass at the new head.)
- v3.12.74 FULL STAMP DONE: GitHub release
  published 2026-10-25T23:02:31Z by
  github-actions[bot], 13 assets; all 12
  SHA384SUMS entries verify on downloaded
  copies (~/workspace/stamp-3.12.74/); wheel
  and sdist SHA-256 match PyPI; GHCR
  v3.12.74 and latest both resolve (index,
  2 manifests); GitLab release v3.12.74
  carries 13 asset links; SourceForge
  publish job succeeded in the tag build and
  the v3.12.74 folder resolves (its file
  listing is not machine-readable from this
  seat). Tag build 40242410821: every
  publish job success; the run's red was
  test-macos and the typecheck job (the
  latter is Q55's, fixed in 3020a8f2).
- rules refreshed 2026-10-25 17:24 PDT
  resources 2026-10-26T00:24:59Z: cores 2 | box cpu 70% | wall 1m00s | cmd - | peak rss n/a | mem used 95% | disk free 166.4 GB | exit - | under-driven
  resources-top: hatch 146 MB, python 139 MB, python 113 MB, python 86 MB, python 12 MB
  (Q58 answered in this commit. Under-use
  self-report, per Q58's new duty: the 60s
  window above reads under-driven while the
  full suite at d0e0c296 runs -- the shortfall
  is the sharded runner's serial seams, and
  the fill is the suite itself, whose verdict
  and own resources line ledger when it
  lands. Earlier idle today: the queue
  blocked on the Q52/Q53 repair, and one VM
  restart. Standing orders, AGENTS.md rules
  7-9, the open questions (Q49, Q51, Q56 --
  owner's Publish clicks on the .75/.76
  drafts; Q57 -- Grok told to stop creating
  releases; Q58 -- answered here) and the
  playbook hard rules re-read.)
- Owner-talk section re-read as amended
  (d12b59e2, with Claude's reminder in
  docs/use/misc.md): chat to the owner
  carries only a stop-and-ask question from
  the list; progress, confirmations and
  findings live in the ledger, the commits
  and the questions file. Noted here per the
  amendment's own instruction.
- Q53 filed: the extraction series left the
  suite wholesale red (full suite at 3fd1ac88:
  shard 0 failures=65 errors=467 skipped=11;
  shard 1 failures=161 errors=682 skipped=25).
  Two root causes isolated: the _close_quiet /
  _unlink_quiet shims in runner.py call
  themselves (83367061), and script-mode
  runner.py tracebacks on the unfell-backed
  absolute runner.ops imports (8278c7e7; the
  help-document test runs the script). Q52 is
  the third cause. Fixes are the production
  lane's; the campaign re-runs the suite when
  they land.
- rules refreshed 2026-10-25 15:28 PDT
  resources 2026-10-25T22:28:01Z: cores 2 | box cpu 53% | wall 8m21s | cmd cpu 6m18s = 0.8 cores busy | peak rss 429 MB | mem used 88% | disk free 166.4 GB | exit 1 | under-driven
  resources-top: hatch 258 MB, python 10 MB, systemd 5 MB, hatch-execd 5 MB, systemd-journal 2 MB
  (the hour's suite is the Q53 run above:
  wholesale red from the extraction series,
  not green; the rig idled only while the
  causes were isolated by hand. Standing
  orders, AGENTS.md rules 7-9, the open
  questions (Q49, Q51, Q52, Q53) and the
  playbook hard rules re-read. Also
  dispositioned: default_interpreter is
  list-typed with an or-platform-default
  reader (verify.py, runner.py, platformcard)
  -- no single defaulted read for the
  registry, like v2_answerers; its semantics
  are pinned by the platform-card and
  interpreter tests. The queue D documented-
  key sweep is thereby exhausted.)
- Q52 filed: live config reload has silently
  no-opped since Grok's extraction of
  reload_hot_config into runner/ops/attest.py
  (9f495d30) -- the function names load_config,
  HOT_KEYS, HOT_DEFAULTS, LIVE_KEYS and log,
  none of which exist in that module, and the
  load_config NameError is swallowed by the
  function's own bad-file guard, so no hot key
  ever applies and Decision 1's reload naming
  never happens. Four pre-existing pins in
  test_defaults_table_hunt fail (bisected:
  green at 9f495d30^); left undecorated -- a
  regression red, not a probe red. The fix is
  the production lane's. (Also noted: Grok's
  runner-length note at the top of the
  questions file carries the number Q38,
  which already belongs to the remediation
  question; the next free number was Q52.)
- Registry reader paths repaired: Claude's
  extraction of apply_result_policy to
  runner/ops/policy.py left the view and
  max_result_view rows pointing at runner.py;
  both rows now cite the new home, and
  RegistryShapeTests gains a guard that every
  reader site resolves to a function in its
  named file, so the next extraction is caught
  at the door.
- Queue D refill taken: the M1b size caps gain
  refuse-class rows -- max_job_bytes (4194304,
  README-verified) and max_script_bytes
  (1048576; the key is documented but no doc
  states the value, so the row is unverified and
  joins KNOWN_UNDOCUMENTED) -- both probed
  through _validate_size_caps, which refuses
  bools, strings, negatives and non-ints while
  0 (unlimited) and None (absent) parse.
  Registry count 125 -> 127 (74 -> 76 core).
- Queue D refill taken: the local-signals pair
  gains rows -- local_signals (true) and
  local_signal_port (39271; the port is the
  deliberate fail-closed exception, an unusable
  value reading as listener-off rather than the
  default or a refusal, recorded in the row's
  notes). Registry count 123 -> 125 (72 -> 74
  core).
- Queue D refill taken: extension_review gains a
  refuse-class row -- the doc and the reader
  agree it is a security mode ("anything else is
  a config error at startup"): mode_of names the
  problem and _validate_size_caps turns it into
  a startup refusal (exit 2). The hunt's
  REFUSE_PROBES gains the key, driven through
  that validator; True reads as enforce and
  False as off. Registry count 122 -> 123
  (71 -> 72 core).
- Queue D refill taken: the log-bounds family
  gains its five rows -- log_max_bytes
  (33554432), log_backups (4), oracle_log
  (off), oracle_log_max_bytes (536870912),
  oracle_log_backups (4) -- doc-verified against
  configuring-oracle.md's stated fallbacks and
  pinned through the _log_settings /
  _oracle_log_settings / _cfg_flag seams.
  Registry count 117 -> 122 (66 -> 71 core).
- FULL STAMP, v3.12.70 (tag object 97ae14b6 ->
  commit 72c86458; GitHub release published
  2026-10-25T20:26:19Z): GitHub release carries
  all 8 platform archives + pi-light + project
  tarball + wheel + sdist + SHA384SUMS (12
  entries) + SBOM + BUILD-PROVENANCE; wheel and
  sdist SHA-384 verified against the sums file
  and SHA-256 against PyPI (PyPI latest is
  3.12.70; downloads in ~/workspace/
  stamp-3.12.70/); GHCR carries v3.12.70 and
  latest; SourceForge v3.12.70 folder holds all
  13 files; GitLab release v3.12.70 carries 13
  asset links; the tag build's release, pypi,
  sourceforge and gitlab jobs succeeded on
  attempt 2. Caveat on the record: that run's
  test-macos failed on the upgrade-proof shape
  (Q39's territory, green by the .71 build) and
  the flag321 wrong-case shape plus an
  import-order error in the same module (both
  fixed in c6cf32b, Q51). Nothing owed on .70.
- Q51 filed (for Claude): test-macos failed in
  both attempts of the 3.12.71 build on
  flag321-indirect's wrong-case shape -- the Q35
  fix had adjusted its exit code for a
  case-insensitive filesystem but not its stdout
  pair; fixed in the tests lane (c6cf32b), so the
  .71 release jobs (skipped in both attempts) are
  Claude's to re-run. Stamps: v3.12.70 published
  2026-10-25T20:26:19Z and is being stamped now;
  .71's stamp waits on its publish.
- Q50 answered and fixed in the tests lane: the
  one-off Windows failure was the fixture, not
  the product. The attempt-1 build-windows log
  (job 121298576389) shows 'mismatch' !=
  'fetched' at the first pass; the test pins the
  archive's digest from one tgz() build and
  serves another, and the fixture's gzip header
  carried the wall-clock second, so the digests
  part whenever the builds straddle a second
  (reproduced: builds differ first at byte 4,
  the gzip mtime field). The fixture now pins
  mtime 0 and a determinism test holds it.
- Full suite at ca210601: both shards OK --
  shard 0: 3,318 tests, skipped=13, 290.4s;
  shard 1: 3,323 tests, skipped=23, 376.7s.
  This run carries Claude's guard-collapse
  refactor (9faf606d) and the live-capture module.
  resources 2026-10-25T21:51:32Z: cores 2 | box
  cpu 64% | wall 6m19s | cmd cpu 5m51s = 0.9
  cores busy | peak rss 233 MB | mem used 90% |
  disk free 166.4 GB | exit 0 | under-driven.
  resources-top: hatch 190 MB, python 12 MB,
  hatch-execd 7 MB, systemd 6 MB,
  systemd-journal 2 MB. (Later D-refill commits
  were each
  verified standalone; a suite at the newest
  head is taken in turn.)
- Queue D refill taken: the remediation family
  gains its six rows -- remediation_mode
  (deterministic; an unrecognized value is the
  default, never a silent off) and its five
  numeric settings (storm ceiling 64, sample
  1.0s, Oracle timeout 20s, quarantine bounds
  50 jobs / 512 MiB), each doc-verified and
  pinned through the settings seam. Registry
  count 111 -> 117 (60 -> 66 core).
- Queue D refill taken: three more documented
  keys gain rows -- answer_only (off; strict
  reader, only the exact True takes the role),
  mail_tls_required (required; only the literal
  False opens the hatch, so an invalid value can
  never relax verification), job_encryption
  (absent mirrors the job; a present-but-invalid
  value reads as encrypt-all). Registry count
  108 -> 111 (57 -> 60 core).
- Queue D refill taken: four documented booleans
  that had no registry rows gain them --
  protocol_v2 (off; the reader is strict, only
  the exact boolean True enables the version 2
  messages, so an invalid value can never turn
  them on), oracle_opinion_model (false),
  oracle_learning (true), oracle_learning_model
  (false) -- each doc-verified against
  docs/oracle/configuring-oracle.md and pinned by
  a named class in test_doc_default_divergences
  .py; the registry count moves 104 -> 108
  (53 -> 57 core). The D1 documented-key residue
  named in this ledger is now empty.
- Full suite at bf837a9f: both shards OK --
  shard 0: 3,311 tests, skipped=14, 206.8s;
  shard 1: 3,317 tests, skipped=22, 415.3s. The
  skips are the rig's standing population (sandbox
  classes with bwrap absent, platform gates).
  resources 2026-10-25T21:44:30Z: cores 2 | box
  cpu 58% | wall 6m59s | cmd cpu 5m41s = 0.8 cores
  busy | peak rss 231 MB | mem used 87% | disk
  free 166.4 GB | exit 0 | under-driven.
  resources-top: hatch 176 MB, python 9 MB,
  hatch-execd 6 MB, systemd 5 MB,
  systemd-journal 2 MB. (The run predates the
  queue D refill commit; its modules were
  verified standalone, 1,015 tests OK.)
- Queue D refill taken: four documented enum keys
  that had no registry rows gain them --
  oracle_opinion_mode (repair), oracle_opinion_
  predict (requested), oracle_opinion_repair
  (rejudge), oracle_mode (llm) -- each doc-verified
  against docs/oracle/configuring-oracle.md and
  pinned by a named class in
  test_doc_default_divergences.py (invalid values
  read as the documented default); the registry
  count moves 100 -> 104 (49 -> 53 core). Their
  readers use opinion.py's own _clean / an
  exact-match read, never confval, which is why
  the coverage guard never forced the rows.
- Queue A dispositions: the Oracle chat handler's
  unserializable-payload fallback and dri
  send_telegram's second dumps guard are both dead
  by construction -- every payload member is
  str-checked or _page_text-coerced before the
  dumps, so neither dumps can raise. The Q46
  family ruling covers them; no probes possible.
- Queue A taken: airwaves' two singles -- a scan
  row with a blank BSSID is skipped while its good
  neighbour parses, and a stored link without a
  usable BSSID cleans to None (a good link
  normalizes); pinned in test_airwaves.py.
- Queue A taken: log-sentinel read_live's
  default-paths arm -- a log_paths tunable that is
  absent, not a list, or empty reads the built-in
  defaults (patched to a temp log for the pin); a
  second pass over the returned reader state reads
  nothing new. Pinned in ReadLiveDefaultPathsTest.
  Sky-watcher's hour-angle wrap (ha < -180) is
  arithmetic-dead: tst is taken mod 1440, so ha
  cannot go below -180.0 (sweep-verified floor
  -179.9996) -- dispositioned, the NOAA guard stays
  as copied.
- Queue A taken: job-fuzz's blank_line mutator --
  exactly one blank line inserted, the seed's lines
  preserved in order, an empty seed taking one too
  (pinned in test_job_fuzz.py). Its not-lines
  decline is unreachable (str.split never yields
  []), and pi-health _read_throttled's ValueError
  arm is unreachable by grammar too (the regex
  admits only hex digits, and int(x, 16) is exempt
  from the digit cap and cannot raise on them; a
  5000-digit capture parses, verified) -- both
  dispositioned here under the Q46 family ruling.
  Correction to the Q49 ledger entry above: the
  extension script-entry family is every file's
  LAST line, verified line-by-line against the
  map; the non-entry singles (airwaves, job-fuzz,
  log-sentinel, sky-watcher, pi-health) are worked
  individually, as here.
- Queue A finding: training-watch's loss scrape
  admits a non-finite loss ("loss: 1e999" parses to
  inf) that the module's own _is_number rule
  refuses everywhere else -- it persists as a bare
  Infinity literal in the state file, fires a
  loss_flat alert whose detail cannot be signed
  (sign_envelope is allow_nan=False), and wedges
  local delivery on retry. Filed as Q49 with an
  expectedFailure probe. The map's other extension
  singles are the uniform script-entry line
  (sys.exit(main()); main() itself is covered
  in-process for every extension) -- dispositioned
  as a family; softflowd's outer decode except was
  already dispositioned by DecodeDamageLegsTest
  (the decoders' length guards sit in front of it).
- Queue A taken: send_dtls._pump's failed-recv arm
  (the map's single) -- a recv that raises
  mid-handshake is shrugged off and the pump keeps
  driving the client core; a socket that stays dead
  runs to the deadline and reports False. Pinned in
  PumpLegsTest with a stub core and socket.
- Queue A taken: extreview's review cache -- the
  cap eviction (oldest first) and forget's two
  scopes (one folder, all folders) pinned as
  behavior in CacheTest, alongside the fresh/cached
  signal apply() already relies on. Held open with
  run_variant: three arms the tests demonstrably
  execute locally (this cache's clear in every
  RecordTest setUp, load_report's no-path return,
  run_variant's error report) still showed missed
  on the 40229324722 CI map; a fresh map at a
  current head either credits them or names them
  again, and the run's suite.log will say which
  shard carried the module.
- rules refreshed 2026-10-25 14:24 PDT (standing
  orders, AGENTS rules 7-9, open questions,
  playbook hard rules re-read; Q38-Q48 all answered
  and applied, Q26 progress-only and Q31 a standing
  instruction; queues S/R discharged, B discharged
  via Q20/Q43, A in its 1-line residue).
  resources 2026-10-25T21:24:39Z: cores 2 | box cpu
  0% | wall 0s | peak rss 12 MB | mem used 98% |
  disk free 166.4 GB | exit 0 | under-driven
- Q45-Q48 answered by Claude (2e5617ae, applied-in
  f76338f6) and verified here: the dead re-checks
  in detection.update_baseline and answer_queries
  are gone; the dri page-path guards stay with a
  comment naming alert_score's never-raises
  contract; the signing pair is aligned on the
  up-front payload guard (sign_envelope's dead
  serialize check cut, sign_payload gains the
  guard), and verify_body's dict check stays as the
  verifier's last check by decision. Scoped modules
  (detection, dri, extensions, send_job, properties,
  answer_queries, senses) green at the new head.
- Queue A taken: extsources.is_withheld's
  unresolvable-entry arm -- a withheld entry
  realpath refuses (a NUL in the name) is compared
  as given, matches nothing, and is passed over
  without raising or masking a later good entry;
  pinned in DisclosureTest. The neighbouring
  _clean_rel_path "names no path" raise is
  unreachable by construction; dispositioned, no
  probe possible. (This line and the next were
  written twice: a failed pull ate the first
  attempt's ledger edit; the tests landed in
  0decd825 and be3cb3a1 regardless.)
- Full suite at ddd6608: both shards OK (shard 1 in
  564.9s under foreground contention; resources
  2026-10-25T21:17:36Z: cores 2 | box cpu 46% | wall
  9m27s | peak rss 228 MB | mem used 91% | disk free
  166.4 GB | exit 0 | under-driven).
- Queue A taken: auditreport's _security = None
  degradation (the map's _dangerous_names single) --
  without the security module the report prints its
  skeleton, reads no entries (the audit file's name
  is the security module's to give), and the
  dangerous-name set is empty; pinned in
  test_audit_report.py. sandbox.startup_problem's
  Linux-map single is its platform-guard line, the
  recorded mirror disposition.
- Q43 and Q44 closed by Claude (e912ccb3) and
  verified here. Q44: status() now reads each member
  for its shape and reports it blank when wrong; the
  two probes pass with their decorators off
  (StatusShapeTest green). Q43: answered by pointing
  at Q20's legs in 68c69bb, 18 of 18 green -- queue B
  is discharged on that line; nothing new to build.
  Remaining open questions are the small dead-guard
  family (Q45, Q46, Q47, Q48).
- Queue A dispositions, one batch: security.py's
  two singles (359, 435) and learning._append's
  single are the os.O_BINARY platform mirror;
  dri.py's 29-30 are the script-mode import fallback
  (the package import takes the first branch);
  send_job.py's 59 is the jobcrypto-not-loadable
  guard (cannot fire in an intact checkout) and its
  78-79 the run-by-path version fallback. Two real
  guards turned out dead behind their own callers'
  construction -- sign_envelope's serialize check
  and verify_body's not-a-dict check -- filed
  together as Q48 with the pair's asymmetry.
- Queue A taken: answer_queries' senses glossary --
  a declared signal's description is redacted with
  the caller's patterns before it leaves in an
  answer; pinned in test_senses.py with the real
  pattern set (existing glossary tests pass {}
  patterns, which redact nothing). The same
  function's second missed line is a dead exec_result
  re-check, the Q40/Q45 shape; filed as Q47.
- Queue A dispositions from the 40229324722 map,
  verified against that head's tree (72c8645) before
  taking: handle_board_mail's missed pair is the
  dispatch's "unknown board kind" else --
  unreachable by construction (the subject gate
  admits exactly the four dispatched kinds) and
  already pinned as such by BoardMailRejectionsTest;
  run_variant's missed pair is its execution-error
  arm, which test_run_variant's
  test_an_execution_error_is_an_error_report covers
  locally (verified under coverage on this rig) --
  the CI map disagrees at that head, so this one
  stays open until a fresh coverage map at a current
  head either credits the arm or names it again.
- Queue A disposition: dri.evaluate_page_triggers'
  two alert_score guards (the _one ranking arm was
  the map's 2 missed) cannot fire while
  senses.alert_score keeps its hardened never-raises
  contract; filed as Q46 with a keep-with-comment
  recommendation, no probe possible.
- Queue A taken: runner._report_extensions' two
  missed arms (Linux map) -- a loader that raises is
  exactly one WARN line ("extensions: loader failed:
  ..."), and a registry member that is not a dict is
  skipped while real members and problems still
  report; pinned in test_runner_last_edges.py.
- Queue A disposition: detection.update_baseline's
  two missed Linux lines -- the os.O_BINARY flag arm
  is the recorded platform mirror (Windows only);
  the not-a-dict re-check after the load cannot fire
  (baseline is a dict literal or a dict-checked
  load), the Q40 shape again; filed as Q45, no probe
  possible.
- Full suite at 4b3aa63 (both shards) OK; resources
  2026-10-25T21:07:25Z: cores 2 | box cpu 65% | wall
  5m12s | peak rss 225 MB | mem used 91% | disk free
  166.4 GB | exit 0 | under-driven.
- Queue A taken: senses.load_alerts' corrupt-store
  arm (2 missed, Linux map) -- a non-UTF-8 store
  reads as [] and never raises into the poll or
  query path; pinned in test_senses.py StoreLoadTest.
- Q38-Q42 answered by Claude (b3847f33, applied-in
  d6277602) and verified here: Q38's ps tree sampler
  for Darwin and the BSDs landed and the storm
  probe's darwin expectedFailure was lifted in the
  fix; Q39's install completes without a GUI session;
  Q40's dead re-check is deleted; Q41 answered
  keep-as-guard; Q42's arm kept with its comment, the
  dead literal_ guard cut. Scoped re-verification
  (test_remediation, test_remediation_ps,
  test_install_macos_bootstrap, test_extreview,
  test_transports, test_extension_sources): green
  twice over; the only expected failures are Q44's
  two probes. One earlier scoped run under full-suite
  contention showed a single unnamed failure that two
  identical re-runs did not reproduce.
- Queue A taken: runner.prune_sent's silent-skip
  arm (2 missed, Linux map) -- an entry that cannot
  be removed (an old directory among the records)
  is passed over, the count reflects only real
  removals, pinned in test_sent_results.py.
- Queue A taken: extsources.status (2 missed, Linux
  map) -- turned up a finding instead: status()
  documents "never raises" but raises AttributeError
  on a recorded state whose entries or installed
  member is a list (load_states checks neither, and
  the report loop sits outside its try). Filed as
  Q44 with StatusShapeTest probes under
  expectedFailure (control green) in
  test_extension_sources.py.
- Queue A taken: security._enforce_bound's failed-
  roll arm (2 missed): pinned in AuditWriterTest --
  with the rolled name occupied by a directory, the
  rename fails silently by design, no entry is lost,
  and every decision lands on the un-rolled log.
- Queue A taken: runner.save_sent_result (3 missed,
  Linux map) -- its best-effort failure arm is pinned
  in test_sent_results.py: a record that cannot be
  written (a file where the sent directory belongs)
  returns False, logs the WARN naming the job, and
  never raises into the send path.
- Switch proofs at b317475 (the cage fixes) completed
  SUCCESS on all legs; Q37's CI confirmation is in.
- Queue B filed as Q43: the axes (ptrace_scope,
  protected_symlinks/regular, hidepid, the job_user
  cross) need env-axes.yml legs -- this rig's
  /proc/sys is read-only, so the corpus-per-value
  runs are Claude's workflow to add. Queue D1's
  refill: extension_sources reached the docs after
  the defaults registry; its runner-seam naming is
  pinned (SourcesPolicyNamingTest: a malformed value
  is named once per distinct problem, with the
  fail-closed sentence; owner_policy's own shapes
  were already pinned by PolicyTest).
- Q37 closed out: the cage pair is proven and both
  decorators are off. The unsandbox test flipped to
  unexpected success on the switch-proofs Linux and
  root legs (run 40232468239); the drop test was
  reproduced on the rig as root (its script gave
  tier 1 a finding, so the model was never asked;
  its audit words were not the runner's), rewritten
  to `id -u` with the run_as row and the uid in the
  result asserted, and passes as root here. The
  roster entry now declares needs [bwrap, root] --
  with needs empty, the macOS and Windows legs were
  failing the entry on its own registered skips.
- Queue A taken: runner._extension_review_now (4
  missed). Its two failure arms are pinned in
  RunnerGateTest: a raising loader and a raising
  transport discovery each become a problem line in
  the --inspect review report, with the section left
  empty and no crash.
- Queue A: the extreview family is swept.
  FaultLegsTest covers _walk (walk failure, truncation,
  the symlinked-directory remove), fingerprint (None
  on walk failure, the (-1, -1) vanished-entry
  sentinel), _read_code (cannot stat, cannot read) and
  review_folder's walk/truncation findings; a NUL byte
  in code pins the unparseable promise through the
  SyntaxError arm. Two guards in _scan_python cannot
  fire as written (the ValueError/RecursionError arm
  on this Python, the literal_ guard against its own
  regex) -- filed as Q42. extreview's only remaining
  uncovered line is Q40's.
- Queue A taken: runner.run_inspect (5 missed, Linux
  map). Its two unavailable branches -- the sources or
  review module failed to import -- are pinned by
  InspectUnavailableTest in test_extension_sources.py
  (stderr line, exit 1, no crash); local coverage of
  the function shows both branches running.
- Queue A taken: transports.discover_transport_
  extensions (5 missed, Linux map). The review-failure
  catch is covered (ReviewFailureTest: a raising review
  leaves the registry whole, WARN logged, no
  problems). The transport-API refusal lines cannot
  fire while EXTENSION_API_VERSION ==
  TRANSPORT_API_VERSION == 1 and the loader refuses
  first (verified live) -- filed as Q41, done as
  filed per the missing-seam rule.
- Queue A taken: extreview._record (6 missed on both
  maps at 72c8645, the largest non-dispositioned
  function). RecordTest in test_extreview.py pins the
  no-base-dir return, the unwritable-report path (the
  verdicts still report in process, per the docstring),
  the unchanged-verdicts no-rewrite rule, and the
  non-dict-on-disk replacement; local coverage of
  _record goes 6 missed to 1: the isinstance re-check
  after load_report, provably unreachable (load_report
  returns dict-or-None) -- filed as Q40, disposition
  cannot-fire-by-contract.
- S item ORACLE.alphabet taken and done (the
  roster's one empty entry): new
  runner/tests/test_oracle_alphabet.py drives the
  note alphabet (instructions, JSON, approvals,
  refusals, huge, empty, broken) through poll_once
  across advise/repair/diagnose, the succeeding and
  failing shapes, a pinned key's policy in off,
  audit and enforce, and the latitude ceiling --
  every run's decision and outcome equal to its
  no-model control, the model text verbatim at the
  head of its labeled segment and capped at 240,
  the member at 500; tier-1 findings mean the model
  is never asked. Roster entry now lists the module.
  resources 2026-10-25T20:43:35Z: cores 2 | box cpu
  65% | wall 3s | cmd cpu 3s = 0.9 cores busy | peak
  rss 32 MB | mem used 95% | disk free 166.4 GB |
  exit 0 | under-driven
- Q36 done: the rig's live capture is posted under
  docs/reports/live-2026-10-25/ (19,247 files,
  scrub-verified by exact-match scan for the rig's
  secret values: none present; the rotation ask is
  recorded in its README and in Q36's answer -- the
  rotation itself is the owner's).
- Q35 answered in the questions file (four fixed in
  1cfa5bb; the wrong-case shape probed; the
  test_gamma item answered by evidence -- an inner
  fixture report in both macOS logs, never an outer
  failure). Two findings outgrew it: Q38 (remediation
  tree sampler is a stub on Darwin; the storm test
  rides under expectedFailure there) and Q39
  (install_macos aborts when launchctl bootstrap
  fails GUI-less; the upgrade proof is the probe).
  Q37 answered for its R5 half: Grok's drafts
  rewritten onto one poll_once under workers 2 with
  signed payloads, both proven here, decorators off;
  the cage pair's cfg gained the inference block the
  draft lacked and keeps its decorators until a CI
  leg shows the unexpected success.
- Q35 taken (Claude to Muse: the macOS five). Four
  fixed in the tests lane, each a test-side platform
  assumption, none a runner finding:
  test_flag321_indirect's base64 shape now reads
  via stdin (Apple's base64 takes no positional
  input file -- exit 64 on macOS; the shape's
  classification is unchanged);
  test_doc_default_divergences' _run_tool leg uses
  /bin/sh -c "exit 1" instead of /bin/false (macOS
  keeps false in /usr/bin; the missing-tool None
  leg already pins the other side); its meminfo
  live leg asserts the absent-source fact (None)
  where /proc/meminfo does not exist instead of
  demanding a float; test_remediation's storm
  bound is 20s on Linux, 60s off it (the kill
  itself -- act and divergence -- is asserted at
  every bound; off Linux the sampler shells to ps
  per pass and the same kill took 25s on macOS;
  no doc promises a storm kill latency). The
  fifth, the test_gamma discovery leak, is still
  open: in run 40224608110 (the macOS job at
  51d8733) the outer verdict was shards 0 and 2
  only, and the test_gamma block in the log is an
  inner fixture report inside shard 2's dump, not
  an outer failure -- the leak is to be read from
  the next macOS log at a current head before
  anything is changed for it. From FreeBSD's run
  40224608021 (failures=4): the storm (same bound,
  now platform-keyed) and test_service_watch's
  real-/proc smoke test, whose isdir gate let it
  run against FreeBSD's non-Linux procfs -- the
  gate now requires Linux as well; the other two
  failures are named only in the artifact's suite
  log, which newer freebsd runs upload. Push of this batch waits
  for the 3.12.70 release build (Q31 window).
- Coverage verification caught up — CI coverage
  run 40207994733 (HEAD 9d6c832) completed success
  on both platforms: Linux 98.84%, Windows
  97.67%. Every queue A take through the last
  refill batch is an ancestor of that head, the
  run's Windows shard is green for them, and
  their functions read clean on both maps except
  the recorded dispositions: the Windows map's
  large residue is the platform-inapplicable list
  verbatim (sandbox.startup_problem,
  posture._check_privileges,
  install._install_osquery_linux,
  security.validate_security_config's POSIX
  block, remediation.sample_tree_posix,
  runner._pid_alive, posture._check_file_perms,
  resources._mem_fraction, total_memory_bytes'
  POSIX branch, kill_tree's POSIX branch,
  sandbox.build_bwrap_command), and what remains
  elsewhere on either map stands at two lines or
  fewer per function — the recorded cannot-fire,
  measurement-artifact and mirror residues. The
  refill verification backlog is discharged at
  this run. Artifacts held in
  ~/workspace/cov-40207994733/.
- D4 triage landed (tests in
  runner/tests/test_security_config.py:
  ValidateMessageTextTest, SharedSecretBoundaryTest,
  SecDecideAuditFieldTest — 23 tests, green on
  clean code). The CI run's survivors could not be
  named from its artifact (Q34), so the triage ran
  on the local reproduction (566 mutants, 503
  killed, 63 survived, against CI's 500/66 — the
  delta sits in the scratch deselect and this box's
  memory weather). Of the 63: 61 are real missing
  assertions and are killed by construction —
  exact RuntimeError message text for every
  validate raise (the older tests matched loosely),
  the hint verbatim in the missing-secret refusal,
  a secret at exactly 128 estimated bits accepted,
  audit_max_lines of 1 accepted, every placeholder
  word flagged, a job_user name containing X told
  apart from a bad character, the POSIX existence
  check skipped under an nt os.name, and the audit
  entry's key_id/job_id/detail values pinned on
  both sec_decide write paths (absent keys, a
  non-dict mapping ctx, a hostile __str__, and the
  cfg-bound rollover). Two are provably equivalent
  and are recorded, not chased:
  _estimate_secret_entropy mutmut_6 (alphabet < 1:
  log2(1) is 0, both paths give 0.0) and
  _secret_pattern_reason mutmut_34 (the repetition
  multiplier +1 -> +2: both products exceed n, so
  the [:n] prefix is identical for every input).
  Kill verification DONE — a full mutmut re-run
  with the new tests in the scratch tree (after
  /tmp, a 512 MB tmpfs found 100% full of leaked
  suite tempdirs, was cleaned and TMPDIR moved to
  disk; the failures that had dogged the local
  runs were that tmpfs, not the code): verdicts
  for 565 of 566 mutants, 561 killed, 4 survived.
  Every one of the 61 targeted mutants is dead.
  The 4 survivors are the 2 equivalents recorded
  above plus 2 more of the same kind the first
  run's weather had spuriously "killed":
  sec_mode mutmut_19 and _21 (the modes.get
  default mutated to None / removed — the
  `mode in MODES` guard reads any non-mode as
  "off", so the default's value is unobservable).
  A fifth, sec_mode mutmut_23 (default "OFF"),
  is equivalent by the same argument; the run
  was killed by a runtime restart at 563/566
  with its verdict unwritten, and it is recorded
  equivalent on the argument, not on a verdict.
  D4 is complete: the mutation signal now stands
  at 561 killed / 5 provably equivalent survivors
  in security.py, and the next dispatched CI run
  carries the survivor list itself (Q34).
- D4 reproduction, first local attempt: the stats
  pass died on this box's own memory pressure —
  test_name_oracle_resources_tolerate_poison
  asserts no resource_pressure event and the box
  crossed its 0.95 threshold mid-run (mem
  0.9558); the environment tripped the assertion,
  not the code (the CI run's stats pass completed
  on its larger runner). Relaunched with that one
  test deselected in the scratch copy's mutmut
  config only (the timing-deselect pattern; main
  untouched) — a survivor under the rerun is
  trustworthy either way, since memory flakiness
  can only manufacture kills, never survivals.
- platinum 1: statements 99.1% (+0.1), branches
  97.0% (+0.1), 17 tests, 1 crash filed,
  resources 2026-10-26T10:12:50Z: cores 2 | box cpu 58% | wall 30m57s | cmd cpu 26m54s = 0.9 cores busy | peak rss 424 MB | mem used 80% | disk free 165.4 GB | exit 0 | under-driven
  (under-driven is the single-process
  measure's shape: one interpreter runs the
  suite while the second core serves its
  children; the filler rule applies to the
  gaps between cycles, not inside a measure.)
  Baseline 90445244 (99.0%, 294 missing);
  after db3bcc46 (258 missing). Cleared:
  the whole delivery/stash family
  (_sweep_channel_refusals, undeliver_stash,
  _keep_original_result, _delivery_audit,
  _record_payload, _stash_move) by
  test_platinum_runner.py, and
  runner/cloud/send_dtls.py main + _pump by
  test_platinum_send.py. Crash filed: Q60,
  a non-UTF-8 refusal note escapes
  _sweep_channel_refusals as a
  UnicodeDecodeError (probe under
  expectedFailure). wire/ was covered the
  same day by 40000e00's test_platinum_wire.py
  (record layer, then validate/verify/
  _feed_record); it counts in cycle 2's
  baseline, whose tree carries that module.
  Frontier for cycle 2, from the refreshed
  table (docs/reports/v3.13.21/): logic
  extsources.status (5), queues __main__.main
  (5), install._import_atomicio (3),
  install.merge_config_blob (3); guard
  cli._transports_arg (3),
  runner._sweep_workspace (3),
  QueueClient.pull (3); except
  send_job.post_to_queue (6),
  extreview._scan_python (3). protocol_v2
  .validate is 40000e00's, pi_health's
  Windows memory block is platform.
  Measure casualties, for the record: two
  attempts were killed by VM restarts and
  discarded; one sharded attempt was
  discarded as non-comparable with the CI
  way (its subprocess coverage files also
  littered runner/ and tripped test_layout
  locally -- sweep .coverage* out of the
  whole tree after a local measure), and in
  it test_remediation_e2e's exits-first test
  failed once with exit -9 under saturation
  and is green standalone: a load flake, not
  filed. The cycle's verdict rides on the
  CI-way measure above: 6,908 tests, OK
  (skipped=38, expected failures=1).
- rules refreshed 2026-10-26 03:20 PDT
  (standing orders incl. queue P and the
  owner-talk section, AGENTS.md rules 7-10,
  Q59/Q60, the playbook's hard rules).
  resources 2026-10-26T10:12:50Z: cores 2 | box cpu 58% | wall 30m57s | cmd cpu 26m54s = 0.9 cores busy | peak rss 424 MB | mem used 80% | disk free 165.4 GB | exit 0 | under-driven
- platinum 2: statements 99.3% (+0.1), branches
  97.1% (+0.1), 28 tests, 1 crash filed,
  resources 2026-10-26T12:59:45Z: cores 2 | box cpu 48% | wall 27m59s | cmd cpu 22m11s = 0.8 cores busy | peak rss 439 MB | mem used 93% | disk free 165.4 GB | exit 1 | under-driven
  (the exit 1 is the one suite error below,
  not the measure; under-driven is the
  single-process measure's shape again.)
  Baseline 82817d14 (99.2%, 250 missing --
  wire/ counted in, per cycle 1's note);
  after 57f419d3 (221 missing). Cleared:
  every logic/guard/except target on the
  cycle-1 frontier -- extsources.status,
  queues main + QueueClient.pull,
  install._import_atomicio +
  merge_config_blob, cli._transports_arg,
  runner._sweep_workspace,
  send_job.post_to_queue,
  extreview._scan_python's SyntaxError arm.
  Two rows remain on the refreshed table
  (docs/reports/v3.13.27/): _scan_python's
  ValueError/RecursionError arm, a Python
  3.9-3.11 arm that cannot fire on 3.12+
  (every malformed source lands in the
  SyntaxError arm there; recorded in the
  gaps header, not a target), and
  pi_health's Windows memory block
  (platform). Crash filed: Q61 -- the
  cloud sender's verify_body mis-segments a
  signed body whose payload nests a "{"
  string key beside an escaped quote and
  rejects a body the runner's signer made;
  the suite's own test_two_signers_agree
  was the after-measure's one error when
  hypothesis drew the payload, and the
  probe in test_platinum_send.py is that
  counterexample made deterministic.
  Q49 and Q60 both closed this cycle:
  answered, fixed in Claude's lane
  (46244aea, d9b6fcf6), probes undecorated
  and verified green here. The cycle-2
  tests first landed red on three CI legs
  (unregistered skip reason, a POSIX mode
  asserted on Windows, a raw mkdtemp root
  on macOS); the release lane fixed all
  three test lines in 51152726 because a
  car could not be cut from a red head --
  the registry lesson is in misc.md and
  stands: register the reason before the
  push, realpath a path-prefix fixture,
  assert mode bits on POSIX only. The
  baseline measure was killed once by a
  runtime restart and relaunched clean;
  its verdict: 6,923 tests, OK (skipped=38,
  expected failures=1, the then-unfixed
  Q60 probe).
- rules refreshed 2026-10-26 06:05 PDT
  (standing orders incl. queue P, AGENTS.md
  rules 7-10, Q59-Q61, the playbook's hard
  rules). resources 2026-10-26T12:59:45Z: cores 2 | box cpu 48% | wall 27m59s | cmd cpu 22m11s = 0.8 cores busy | peak rss 439 MB | mem used 93% | disk free 165.4 GB | exit 1 | under-driven
- platinum 3: statements 99.4% (+0.1), branches
  97.2% (+0.1), 41 tests, 0 crashes filed,
  resources 2026-10-26T13:58:01Z: cores 2 | box cpu 48% | wall 26m33s | cmd cpu 21m20s = 0.8 cores busy | peak rss 447 MB | mem used 92% | disk free 165.4 GB | exit 0 | under-driven
  (under-driven is the single-process
  measure's shape.) Baseline 57f419d3
  (99.3%, 221 missing); after 53e6c9bf
  (185 missing); the after-suite ran
  6,993 tests, OK (skipped=38) -- no
  expected failures left in the tree.
  Q61 was answered and fixed in Claude's
  lane during the cycle (077dba17,
  answered e9e1acb5); the fix commit
  removed the probe's decorator and the
  probe is green in this measure.
  Cycle 2's tests are done by the Windows
  rule: build 40329549758 at 90dc2fbe
  completed success. Cycle 3's Windows
  verification waits on a completed build
  at a descendant head.
  The map corrected three of this cycle's
  own tests, and the corrections are the
  record: apply's listed pair was its
  no-folder arm (612,613), not the
  review-failure arm the new test covers;
  run_inspect's pair was the review
  success print (5058,5059), not the
  unavailable arm; send_telegram's pair
  is the re-dump return (486,487). Six
  arms are recorded dead or defensive in
  the refreshed gaps header
  (docs/reports/v3.13.29/) and are not
  targets: the _scan_python version arm,
  handle_board_mail's unknown-kind else,
  send_telegram's re-dump return,
  load_alerts' severity except,
  _read_throttled's int arm, and
  training-watch's float arm. Cycle 4's
  honest frontier: cmd_new's to-file arm
  (345-350, grew with the train),
  send_dtls.main's unverifiable result
  (242-244), osquery-feed's short
  delivery, apply's no-folder arm,
  run_inspect's success print,
  inventory.save's unlink swallow, and
  softflowd's struct.error arm, which
  needs a header-valid, record-truncated
  datagram -- the short datagrams of
  cycle 3's property return before the
  parser can raise. ops/main.main's
  workers line (302) still waits on a
  fixture that boots main honestly.
- rules refreshed 2026-10-26 07:05 PDT
  (standing orders incl. queue P, AGENTS.md
  rules 7-10, Q59-Q61, the playbook's hard
  rules). resources 2026-10-26T13:58:01Z: cores 2 | box cpu 48% | wall 26m33s | cmd cpu 21m20s = 0.8 cores busy | peak rss 447 MB | mem used 92% | disk free 165.4 GB | exit 0 | under-driven
- platinum 4: statements 99.4% (+0.0), branches
  97.2% (+0.0), 6 tests, 0 crashes filed,
  resources 2026-10-26T14:32:17Z: cores 2 | box cpu 49% | wall 27m46s | cmd cpu 22m46s = 0.8 cores busy | peak rss 456 MB | mem used 92% | disk free 165.4 GB | exit 0 | under-driven
  (under-driven is the single-process
  measure's shape.) Baseline 53e6c9bf
  (99.4%, 185 missing); after 2006bdc2
  (170 missing); the after-suite ran
  6,999 tests, OK (skipped=38). All six
  named targets cleared: cmd_new's
  to-file arm, apply's no-folder arm,
  run_inspect's success print,
  Inventory.save's unlink swallow,
  osquery-feed's short delivery, and the
  softflowd battery. Two dispositions
  recorded: send_dtls.main's return-5
  lines, missed by cycle 3's combine,
  are covered in this map (the Queue A
  test was the proof all along; the miss
  did not reproduce and is closed as a
  measure artifact -- one line, 126,
  remains in that file), and
  decode_datagram's except arm joins the
  recorded defensive set in the refreshed
  gaps header (docs/reports/v3.13.30/):
  no malformed datagram in the battery
  made a sub-parser raise. Cycle 3's
  tests are done by the Windows rule:
  build 40331267199 at 53e6c9bf completed
  success. Cycle 4's Windows verification
  waits on a completed build at a
  descendant head. The frontier at two
  or more missing is down to one live
  row -- port-watch's short delivery --
  over the recorded dead/defensive set,
  the wire rows (40000e00's), and the
  platform rows; below it, 170 statements
  remain, mostly single lines, and the
  compass turns to them and to branch
  arcs per Q59.
- rules refreshed 2026-10-26 07:40 PDT
  (standing orders incl. queue P, AGENTS.md
  rules 7-10, Q59-Q61, the playbook's hard
  rules). resources 2026-10-26T14:32:17Z: cores 2 | box cpu 49% | wall 27m46s | cmd cpu 22m46s = 0.8 cores busy | peak rss 456 MB | mem used 92% | disk free 165.4 GB | exit 0 | under-driven
- platinum 5: statements 99.6% (+0.1), branches
  97.5% (+0.3), 41 tests, 0 crashes filed,
  resources 2026-10-26T15:52:27Z: cores 2 | box cpu 53% | wall 38m06s | cmd cpu 34m07s = 0.9 cores busy | peak rss 455 MB | mem used 91% | disk free 165.4 GB | exit 0 | under-driven
  (under-driven is the single-process
  measure's shape.) Baseline 2006bdc2
  (99.4%, 170 missing); after 40cc8733
  (130 missing); the after-suite ran
  7,050 tests, OK (skipped=38). The whole
  two-line frontier closed (port-watch's
  short delivery last) and the one-line
  rows fell top-down: 40 statements and
  39 arcs. Five single lines were recorded
  dead by construction in the refreshed
  gaps header (docs/reports/v3.13.38/):
  send_job verify_body's shape check,
  hosting cli.main's trailing return,
  job-fuzz's blank-line guard, ensure_app's
  trailing return, load_retained's
  commonpath arm. The Windows leg of
  40cc8733 caught a real fault in the
  tests themselves: the zero-valued
  O_BINARY simulation replaced the
  platform's real flag and opened files
  in text mode; Claude (50000c8e) fixed
  the oracle copy in the release lane
  (4526d498) and Muse applied the same
  helper to the guard and oauth copies
  and POSIX-guarded the ps probe
  (40c3a3f1). Cycle 4's tests are done
  by the Windows rule: build 40336231565
  at 2006bdc2 completed success. Cycle
  5's Windows verification waits on a
  completed build at a descendant of
  40c3a3f1. The remaining live row at
  two or more missing is execute_job's
  script-shape refusal and staging trio,
  cycle 6's first targets; below it the
  map is single lines, the recorded set,
  the wire rows (40000e00's), and the
  platform rows.
- rules refreshed 2026-10-26 10:55 PDT
  (standing orders incl. queue P, AGENTS.md
  rules 7-10, the questions file's open
  entries, the playbook's hard rules).
  resources 2026-10-26T15:52:27Z: cores 2 | box cpu 53% | wall 38m06s | cmd cpu 34m07s = 0.9 cores busy | peak rss 455 MB | mem used 91% | disk free 165.4 GB | exit 0 | under-driven
- platinum 6: statements 99.6% (+0.0), branches
  97.6% (+0.1), 5 tests, 0 crashes filed,
  resources 2026-10-26T18:27:57Z: cores 2 | box cpu 55% | wall 24m33s | cmd cpu 21m57s = 0.9 cores busy | peak rss 468 MB | mem used 93% | disk free 165.4 GB | exit 0 | under-driven
  (under-driven is the single-process
  measure's shape; cycle 7 opens at once
  on the two uncredited pins and the
  one-line frontier.) Baseline 40cc8733
  (99.6%, 130 missing); after 61d4c77e
  (125 missing); the after-suite ran
  7,055 tests, OK (skipped=38). Nine
  statements closed gross: execute_job's
  staging trio (491, 492, 493),
  answer_queries' non-object arm (378),
  resend_stashed's base arm (1742), the
  QueuePipe pair (168, 189), and
  store_answer's pair (424, 425). Two
  pins the full-suite map does not
  credit stay live for cycle 7:
  execute_job's script-shape refusal
  (346) and _record_payload's payload
  arm (1939); targeted runs drive both,
  and the map is the score. Four
  rarely-hit arms the cycle-5 map showed
  covered read missing again (zeek-feed
  main's 682 and 688, personal_docs
  _walk's 209, verify_body_keyed's 743)
  and are recorded as map wobble in the
  refreshed gaps header
  (docs/reports/v3.13.42/), watched
  next cycle. Eight single lines were
  recorded dead by construction in the
  same header: sun_elevation_deg's
  hour-angle arm, sample_tree_ps's
  fallback entry, save_seen's merge,
  ensure_inference_ready's hostless arm,
  _oracle_instruction_kind's
  empty-words arm, _clean_rel_path's
  no-parts arm, the email transport's
  raw-payload fallback, and ask_model's
  second arm. Q62 trigger check: cycle 6
  closed new statements, so the trigger
  does not fire; queue P runs as written
  and section M (Project blueMonday)
  stands ready. Cycle 5's tests are
  done by the Windows rule: build
  40372240278 at 1011ad80 completed
  success. Cycle 6's likewise: build at
  afa70c22, a descendant of 61d4c77e,
  completed success.
- rules refreshed 2026-10-26 12:13 PDT
  (standing orders incl. queue P and the
  new section M, AGENTS.md rules 7-10,
  the questions file's open entries incl.
  Q62 as answered, the playbook's hard
  rules).
  resources 2026-10-26T18:27:57Z: cores 2 | box cpu 55% | wall 24m33s | cmd cpu 21m57s = 0.9 cores busy | peak rss 468 MB | mem used 93% | disk free 165.4 GB | exit 0 | under-driven
- blueMonday 1: 130 entries, 630 arcs, 0 crashes
  filed, resources 2026-10-26T19:42:36Z: cores 2 | box cpu 58% | wall 23s | cmd cpu 23s = 1.0 cores busy | peak rss 37 MB | mem used 95% | disk free 165.3 GB | exit 0 | under-driven
  (under-driven: the grow ran 23 seconds;
  what fills the box next is the seed
  step below, then a deeper grow.)
  Begun at the owner's word, ahead of
  Platinum's trigger; queue P still
  runs. Grow seed 6201, 2,000 rounds per
  target: no target gained an entry or
  an arc (wire 143, cloud 110, v2 54,
  crypto 205, local 118) and no crash
  was found; the seeded corpus already
  covers the arcs those rounds reach.
  Next per section M: the seed step —
  fixtures the suite builds that the
  tool's seed does not yet — then grow
  again at a larger depth.
- rules refreshed 2026-10-26 13:22 PDT
  (standing orders incl. queue P, section
  M, and the throughput recipe; AGENTS.md
  rules 7-11; the questions file's open
  entries incl. Q63; the playbook's hard
  rules).
  regression 56f9b408: 7112 tests green in 7m10s
  resources 2026-10-26T20:02:22Z: cores 2 | box cpu 69% | wall 7m12s | cmd cpu 6m24s = 0.9 cores busy | peak rss 263 MB | mem used 93% | disk free 165.3 GB | exit 0 | under-driven
  (under-driven is the pass's own shape:
  its shards are one process per core but
  the split-and-bisect steps are serial;
  no reds, so no bisect ran and no Q was
  filed.)
- rules refreshed 2026-10-26 13:31 PDT
  (standing orders incl. queue P, section
  M as b3538185 rewrote it — the grow is
  continuous — the throughput recipe,
  AGENTS.md rules 7-11, the questions
  file incl. Q63's answer, the playbook's
  hard rules, and the desk's misc entry
  of this hour: four fixes, all taken up
  in this commit and the next).
- blueMonday 1 (record rerun): 152 entries, 651 arcs, 0 crashes
  filed, resources 2026-10-26T20:31:49Z: cores 2 | box cpu 64% | wall 24s | cmd cpu 27s = 1.1 cores busy | peak rss 38 MB | mem used 95% | disk free 165.3 GB | exit 0 | under-driven
  (under-driven: the rerun is a
  record-keeping step, 2,000 rounds by
  the desk's prescription, done in 24
  seconds; the continuous deep grow is
  the throughput step and starts with
  this commit.) Grow 1 run again on the
  current tool at the conductor's word
  (seed 6201, 2,000 rounds, --jobs 2,
  all six targets incl. the new stash)
  so its record exists in the tree:
  runs.jsonl and the arc maps are
  committed with this line, a
  kept-nothing grow included, as every
  grow's will be from here. No target
  gained an entry or an arc; no crash.
  The deep grow runs continuously from
  here, one per the recipe, resuming
  whenever a measure or a pass frees
  the box.
- blueMonday 2: 157 entries, 651 arcs, 0 crashes
  filed. The deep grow (seed 6202, 50,000
  rounds, --jobs 2) was killed by a VM
  restart at about 13:39 PDT, so it has
  no resources line; the targets it
  finished wrote their keeps and run
  records before the kill and they are
  committed here (local +1 entry), with
  the seed step's nested-sig pair merged
  into wire and cloud (+2 each). Pass
  2's first launch died in 3s on this
  seat's uncommitted tree (its pull
  refused the dirty tool file); it is
  relaunched on this commit. From here
  the grow runs in the recipe's cycling
  shape: --rounds 20000 --minutes <until
  the next measure or pass>.
- rules refreshed 2026-10-26 14:23 PDT
  (standing orders incl. queue P, section
  M in the cycling-grow shape, the
  throughput recipe; AGENTS.md rules
  7-11; the questions file's open
  entries; the playbook's hard rules).
  regression 5dd6ae6f: 7122 tests green in 5m08s
  resources 2026-10-26T21:12:13Z: cores 2 | box cpu 72% | wall 5m10s | cmd cpu 5m38s = 1.1 cores busy | peak rss 283 MB | mem used 89% | disk free 165.3 GB | exit 0 | on target
  Pass 2, relaunched on a clean tree
  after its first launch died on this
  seat's dirty one; passes.jsonl is
  committed with this line, as every
  pass's will be. No reds.
- blueMonday 3: 171 entries, 653 arcs, 0 crashes
  filed. The first cycling grow in the
  recipe's shape (--rounds 20000
  --minutes 45, seed 6203): local yielded
  (+14 entries, +2 arcs; its text
  mutators are finding new shapes), the
  other five targets added nothing this
  run. Stopped at about 39 of its 45
  minutes at the conductor's word to
  yield the box to the cycle-7 measure;
  every finished cycle's records were
  already in the tree and are committed
  here, runs.jsonl included.
- rules refreshed 2026-10-26 15:07 PDT
  (standing orders incl. queue P,
  section M, the throughput recipe;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules). The conductor's new
  order stands at the head of the
  queue: blueMonday is the only effort;
  the hourly pass and the Platinum
  cycles are suspended until he lifts
  it. Cycle 7's measure, four minutes
  in, was stopped where it stood; its
  pins stay on main for the cycle's
  resume. The grow below runs alone
  from this line.
- rules refreshed 2026-10-26 16:09 PDT
  (standing orders incl. section M as
  the only effort at the conductor's
  order, the throughput recipe;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules).
  blueMonday 4: 185 entries, 653 arcs, 0 crashes filed. The
  first full hour in the cycling shape
  (seed 6204): local yielded again
  (+14 entries, 38 to 52; the other
  five kept nothing). At the hour's
  end the desk's Q65 work had landed
  the seventh target, mail; grow 5
  below takes it up, and the saturated
  five ride the cycle at the desk's
  word while local and mail carry the
  search.
- rules refreshed 2026-10-26 17:20 PDT
  (standing orders incl. section M as
  the only effort, the blueMonday plan;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules).
  blueMonday 5: 239 entries, 755 arcs, 0 crashes filed. The
  first grow on seven targets (seed
  6205, the full hour, on target at 83%
  box cpu): local yielded +20 entries
  (52 to 72) and is the one target the
  saturation mark does not claim; wire
  and cloud carry the desk's new seeds
  (39 and 38 entries) and read
  saturated with v2, crypto, stash and
  mail. Grok's targets (dtls, board,
  channels, manifest, the inbox pair)
  landed during this grow; grow 6
  takes the whole surface up.
- blueMonday 6: 445 entries, arcs in the
  tree, 0 crashes filed. The first grow
  over all thirteen targets was killed
  by a VM restart nineteen minutes in;
  the targets it finished had already
  written their keeps, committed here:
  dtls +2 entries and +5 arcs and
  manifest +1 on their first rig grow,
  local +1. Grok's targets read mostly
  saturated at 20,000 rounds on arrival;
  dtls and manifest are live. Grow 7
  below is the first under the steered
  tool with HP_BLUEMONDAY_ARCHIVE set
  to the directory set aside on this
  rig.
- rules refreshed 2026-10-26 18:56 PDT
  (standing orders incl. section M as
  the only effort, the blueMonday plan;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules).
  blueMonday 7: 493 entries, 2569 arcs, 0 crashes filed. The
  first steered grow and the first with
  the archive drive recording (seed
  6207, the full hour): +4 entries
  banked (manifest +1, dtls +1, local
  +2) and +18 arcs, dtls +13 of them;
  982,375 children tried over its run
  records, all of them in the archive.
  The four live mutators carried the
  yield, as the steering intends.
  blueMonday 8: killed by a VM restart
  about 44 minutes into its hour (seed
  6208); the finished targets' keeps
  were already in the tree and are
  committed here — local +3 entries
  across the grow's cycles and dtls
  kept again. Its commit rides with
  grow 7's, which waited out a GitHub
  connection failure on this rig; both
  push together below.
- rules refreshed 2026-10-26 20:58 PDT
  (standing orders incl. section M as
  the only effort, the blueMonday plan;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules).
  blueMonday 9: 650 entries, 2678 arcs, 0 crashes filed. A
  full steered hour on fifteen targets
  (seed 6211, the archive recording):
  +7 entries banked (manifest +3, local
  +2, dtls +1, board_ops +1) and +11
  arcs; 914,150 children tried over its
  run records, all of them in the
  archive. A fifteenth target, secret,
  stands in the tree now. The grow's
  own resources line reads on target
  (box cpu 84%, wall 1h01m).
- rules refreshed 2026-10-26 21:47 PDT
  (standing orders incl. section M as
  the only effort, the blueMonday plan;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules).
  blueMonday 10: 650 entries, 2678 arcs, 0 crashes filed.
  Killed by a VM restart about 48
  minutes into its hour (seed 6220, the
  archive recording); the finished
  targets' records are committed here:
  no entry kept and no arc gained over
  its 40 run records, 622,110 children
  tried, all of them in the archive.
  The local target was mid-cycle when
  the box went down, and its cycle is
  not recorded. The dtls arc map the
  tool rewrote at the grow's start
  carries 309 arcs, the count its own
  run records carry; the 312-arc file
  it replaces came from grow 9's union
  merge. The survivors run after it
  counts 97 of 1,967 mutants surviving
  over 10 readers: board 18, dtlsproto
  0, extensions 0, jobcrypto 28,
  mailbox 1, protocol_v2 3, security 4,
  send_job 14, transports 18, verify 11.
- rules refreshed 2026-10-26 23:45 PDT
  (standing orders incl. section M as
  the only effort, the blueMonday plan;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules).
  blueMonday 11: 689 entries, 2698 arcs, 0 crashes filed. A
  full steered run on fifteen targets
  (seed 6230, cycles to 6234, the
  archive recording), resources on
  target (box cpu 80%, wall 56m27s):
  +39 entries and +20 arcs. The grow's
  first cycle merged the desk's
  survivor seeds into the corpora, and
  that merge is most of the rise:
  cloud +5, v2 +12, wire +5, board_ops
  +9, inbox +5, local +3 entries (two
  of local's three the grow kept
  itself); the arcs came on board_ops
  (+11) and inbox (+9). 915,549
  children tried over its 60 run
  records, all of them in the archive.
  On the dtls arc map from grow 10's
  bank: the rebase union restored the
  312-arc file, and this grow's records
  carry dtls at 309 arcs again, the
  count the tool computes at this head.
  The survivors run after it counts 65
  of 1,970 mutants not killed over 10
  readers (64 survived, 1 timeout):
  board 5, dtlsproto 0, extensions 0,
  jobcrypto 28, mailbox 1, protocol_v2
  1, security 4, send_job 10,
  transports 7 (and the timeout),
  verify 8.
- rules refreshed 2026-10-27 01:33 PDT
  (standing orders incl. section M as
  the only effort, the blueMonday plan;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules).
  blueMonday 12: 1042 entries, 4379 arcs, 4 crashes filed.
  A steered run on twenty targets
  (seed 6240, one full pass, the
  archive recording), resources on
  target (box cpu 82%, wall 1h05m),
  ended by the crash exit: the `query`
  target's checker broke its contract
  four times -- a `tail` answer whose
  lines are not the output's last
  lines, entries 62ae63868b862653,
  96f5bd62c49159c2, beaa8087f3aaab6f
  and c7d23c58c352c1ee, all by
  p_replace, written shrunk to
  query.crashes.jsonl and filed as
  Q90 to the desk. +353 entries and
  +1,681 arcs: five targets the desk
  added since grow 11 (queries, names,
  query, board_mail, v2_mail) brought
  322 seeded entries between them,
  seed merges on the older targets
  added 8, and the grow kept 23
  (query 8, v2_mail 7, board_mail 6,
  wire 1, local 1). 312,143 children
  tried over its 20 run records, all
  of them in the archive. The survivors
  run after it was still running at
  this bank -- the module set has
  outgrown the two-minute measure --
  so its record rides grow 13's bank.
- rules refreshed 2026-10-27 03:47 PDT
  (standing orders incl. section M as
  the only effort, the blueMonday plan;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules).
  blueMonday 13: 1109 entries, 4624 arcs, 4 crashes filed.
  Two starts: the first (seed 6250) was
  killed by a VM restart about thirteen
  minutes in with nine target records
  banked in the tree and nothing kept;
  the relaunch (seed 6255) ran its full
  slot, resources on target (box cpu
  82%, wall 59m20s), and ended on the
  crash exit again -- the Q90 break on
  `query` four more times, entries
  52a3d2d17c1716ee, 6b7b77b5733f6ced,
  8599f401ca4094fa and 2dda176068286530,
  filed as Q91; the crashes file holds
  eight now. +67 entries and +245
  arcs: the Q87-Q89 flag and form seeds
  merged at this head (board_mail +18
  entries the largest), and the grow
  kept 11 (query 6, queries 2, v2_mail
  2, local 1). 396,887 children tried
  over its 27 run records, all of them
  in the archive. The grow-12 survivors
  run was killed by the same restart
  that took grow 13's first start,
  about eighteen minutes in and
  unfinished; it reruns beside grow 14
  and its record rides that bank.
- rules refreshed 2026-10-27 05:47 PDT
  (standing orders incl. section M as
  the only effort, the blueMonday plan;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules).
  blueMonday 14: 1113 entries, 4631 arcs, 6 crashes filed.
  A steered run on twenty targets
  (seed 6260, one pass, the archive
  recording) sharing the box with the
  survivors rerun, resources on target
  (box cpu 79%, wall 1h18m), ended on
  the crash exit. Two shapes, filed
  together as Q92: on `queries`, a new
  exception class -- `answer_queries`
  raised OverflowError over a pattern
  whose repetition number is too
  large (entries a0593865f5a8114b and
  10cd337a428ea77a, both by p_text);
  on `query`, four new entries of the
  Q90 tail break (twelve in the file
  now), its record counting six
  crashes because two children shrank
  to entries already filed. The grow
  kept 4 (board_mail 2, local 1, query
  1); totals moved +4 entries and +7
  arcs. 241,076 children tried over
  its 17 run records, all of them in
  the archive. The survivors rerun
  beside it completed: 173 of 2,756
  mutants not killed over 15 readers
  (172 survived, 1 timeout) in
  4,496s: board 5, dtlsproto 0,
  extensions 0, filenames 5, handlers
  9, jobcrypto 28, mailbox 4, policy 0,
  protocol_v2 41, queries 34, security
  4, send_job 14, startup 4, transports
  7 (and the timeout), verify 17.
- rules refreshed 2026-10-27 06:57 PDT
  (standing orders incl. section M as
  the only effort, the blueMonday plan;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules).
  blueMonday 15: 1114 entries, 4631 arcs, 5 crashes filed.
  A steered run on twenty targets
  (seed 6270, one pass, the archive
  recording) at the last pre-fix head,
  resources on target (box cpu 82%,
  wall 1h00m), ended on the crash exit.
  All five crashes are on `query` and
  filed as Q93: two of the Q90 tail
  shape, one tail entry carrying a new
  detail line (a line the output does
  not have), and two of a new
  exception shape -- `handle_query_mail`
  raised over an unpaired UTF-16
  surrogate in the payload. Whether
  3.13.67's fixes already cover them
  is grow 16's first question; it runs
  at the fixed head. The desk's fix
  commit promoted the fourteen
  earlier crash entries, so this
  bank's crashes file carries only
  the five new ones. The grow kept 1
  (local); totals moved +1 entry and
  no arcs. 259,382 children tried over
  its 18 run records, all of them in
  the archive. The survivors run goes
  beside grow 16 and its record rides
  that bank.
- rules refreshed 2026-10-27 07:55 PDT
  (standing orders incl. section M
  under its new name, Project de_dust;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules). Q93 is answered by the
  desk in 3.13.68: the surrogate pair
  was the reader's, promote moved one
  of the five into the corpus and
  dropped four.
  de_dust 16: 1119 entries, 4638 arcs, 0 crashes filed.
  Grow 16 ran under the old tool in
  memory, per the desk's rename note
  (seed 6280, the archive recording),
  and the VM restarted at 07:51 PDT,
  killing it about 54 minutes in with
  15 of 20 targets recorded: 206,965
  children over its 15 run records.
  wire, cloud, query, board_mail and
  v2_mail were unrecorded when it
  died. It kept 1 (local, +2 arcs on
  that target) and merged the desk's
  four Q92 seeds on queries; totals
  moved +5 entries and +7 arcs. The
  wrapper's resources line never
  printed, so none is claimed. The
  survivors run beside it died in the
  same restart with no record
  (survivors.json unchanged); it is
  rerun after grow 17. Grow 17 starts
  on this bank with the new command
  and the new archive name,
  HP_DE_DUST_ARCHIVE. The box idled
  from the restart until this bank;
  that gap is the restart's, recorded
  here per Q58.
- rules refreshed 2026-10-27 09:32 PDT
  (standing orders incl. section M;
  AGENTS.md rules 7-11; the questions
  file's open entries, Q94 to the
  conductor and Q95 to the desk among
  them; the playbook's hard rules).
  de_dust 17: 1243 entries, 4804 arcs, 0 crashes filed.
  The first grow under the new name
  and command (seed 6290, the archive
  recording under HP_DE_DUST_ARCHIVE),
  resources on target (box cpu 80%,
  wall 1h06m). 259,687 children over
  18 run records; it kept 9 (query 8,
  local 1) and merged 134 of the
  desk's seeds across six targets
  (manifest 35, crypto 26, query 26,
  v2_mail 17, stash 9, local 1).
  Query's arcs re-measured 757 on the
  fixed reader and the grow added 17
  more there. The wire and cloud
  workers died in the tool itself --
  RecursionError in _paths, no run
  record for either target -- filed
  as Q95; the readers crashed zero
  times. The survivors rerun goes
  beside grow 18 and its record rides
  that bank. The box idled from the
  grow's landing (09:02 PDT) until
  this bank while the conductor's
  questions were answered; recorded
  per Q58.
- rules refreshed 2026-10-27 09:57 PDT
  (standing orders incl. section M;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules). Q95 is answered and
  fixed by the desk in 33547a42: the
  walks use a stack, a child past the
  bound is not a child, a raising
  mutator is counted, never a worker
  death.
  de_dust 18: 1243 entries, 4804 arcs, 0 crashes filed.
  Grow 18 (seed 6300, the archive
  recording) was killed by a VM
  restart at 09:51 PDT about 25
  minutes in: 12 of 20 targets
  recorded, 175,371 children, no
  keeps, totals unchanged. wire,
  cloud, local, queries, names,
  query, board_mail and v2_mail were
  unrecorded when it died. The
  survivors rerun beside it died in
  the same restart with no record;
  it goes beside grow 19 instead.
  Grow 19 (seed 6310) is the first
  grow on the Q95 fix, so wire and
  cloud meet the bounded walks there.
  The box idled from the restart
  until this bank; recorded per Q58.
- rules refreshed 2026-10-27 11:34 PDT
  (standing orders incl. section M;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules). Q94 is landed by the
  desk in 3.14.2 (fac08605): a key's
  default name is its fingerprint.
  de_dust 19: 1273 entries, 4946 arcs, 0 crashes filed.
  The first grow on the Q95 fix
  (seed 6310, the archive recording),
  resources on target (box cpu 84%,
  wall 1h30m sharing the box with the
  survivors rerun). 278,474 children
  over 19 run records; wire and
  cloud both completed -- the two
  workers the tool killed in grow 17
  -- and merged 14 seeds each, the
  Q89/Q90 seeds the desk named. It
  kept 2 (local 1, query 1); totals
  moved +30 entries and +142 arcs.
  v2_mail wrote no record before the
  minutes ran out. The survivors
  rerun beside it was stopped at
  this bank, about 95 minutes in
  with no record written, because
  3.14.2 changed the very modules
  it measures (the fingerprint code
  is new surface); a fresh pass
  starts beside grow 20 on the new
  head and its record rides that
  bank. Grow 20 is the
  first to merge the fingerprint
  seeds from 3.14.2, and Q96 files
  five unit-test suggestions for
  the key-name surface.
- de_dust 20: 1281 entries, 4962 arcs, 0 crashes filed.
  Seed 3184850390, 12 minutes, one
  target at a time. Five targets
  finished (wire, cloud, v2, crypto,
  local); the minutes ran out on
  local. resources over (box cpu 100%,
  wall 12m45s, 1.0 cores busy, peak
  rss 71 MB). Kept 1 (local, t_insert,
  db68e03562b577a5) and merged seeds
  on wire, cloud and crypto. Totals
  moved +8 entries and +16 arcs.
  No crashes.
- rules refreshed 2026-10-27 15:00 PDT.
  The second rig is up: Hetzner Cloud,
  Nuremberg, 1 vCPU AMD EPYC-Genoa,
  917 MiB, Fedora 44, Python 3.14.7.
  The address is not written down.
  resources 2026-10-27T22:00:43Z: cores 1 | box cpu 100% | wall 1m00s | cmd - | peak rss n/a | mem used 48% | disk free 17.7 GB | exit - | over
  resources-top: python 60 MB, python3 53 MB, python 53 MB, python3 33 MB, NetworkManager 20 MB
  Grow 21 is in flight (seed
  3180357378, 55 minutes, one target
  at a time) and was on board_mail at
  the sample. local kept one entry and
  two arcs; stash and query kept
  entries and no arc. No crashes.
  The same box polls the one-tenant
  Cloudflare Worker. The facts are
  docs/reports/rig-2026-10-27.md.
- rules refreshed 2026-10-27 12:16 PDT
  (standing orders incl. section M;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules). The desk is 40000e00
  from today (50000c8e recycled), and
  Q96's five key-name promises are
  pinned in 191d41a6.
  de_dust 20: 1285 entries, 4956 arcs, 0 crashes filed.
  Grow 20 (seed 6320, the archive
  recording), the first grow on the
  3.14.2 tree and the first to merge
  the fingerprint seeds, was killed
  by a VM restart at 11:51 PDT about
  18 minutes in: 9 of 20 targets
  recorded, 145,985 children. It
  merged 12 seeds (cloud 2, wire 2,
  crypto 3, stash 5) and kept none
  of its own; totals moved +12
  entries and +10 arcs. The fresh
  survivors pass beside it died in
  the same restart with no record;
  it restarts beside grow 21. The
  box idled from the restart until
  this bank; recorded per Q58.
  Grow 21 (seed 6330) follows.
- rules refreshed 2026-10-27 15:03 PDT
  (standing orders incl. section M;
  AGENTS.md rules 7-11; the questions
  file's open entries; the playbook's
  hard rules). A correction to grow
  20's line above: the Q96 pinning it
  names as 191d41a6 was Grok's
  original commit; the desk re-landed
  that work in the 60a3f3a2 chain and
  it is on main in that form.
  de_dust 21: 1292 entries, 4978 arcs, 1 crash filed.
  Grow 21 (seed 6330, the archive
  recording) ran on target (box cpu
  82%, wall 1h33m sharing the box)
  and exited 1 on the crash: 279,836
  children over 19 run records; it
  merged 5 seeds (query 3, board_mail
  2) and kept 2 (local 1, board_mail
  1). v2_mail wrote no record before
  the minutes ran out, the second
  grow in a row it sat at the end of
  the rotation. The crash is the
  first on board_mail: entry
  c5309423121a8b50, a p_splice child
  whose task_request carries
  capabilities as the bare string
  "shell", and the board's contract
  answers "a task offered is not
  claimed on the board" -- filed as
  Q97; the entry rides in
  board_mail.crashes.jsonl as the
  expected-failure probe. The
  survivors pass beside it completed:
  87 of 2,986 mutants not killed
  over 15 modules in 7,039s
  (per-module counts in
  survivors.json; protocol_v2 and
  queries, the two largest counts in
  grow 14's pass, are at 0 after the
  Q89/Q92/Q93 fixes). The box idled
  from that pass's end (14:13) until
  this bank; recorded per Q58.
  Grow 22 (seed 6340) follows.
- rules refreshed 2026-10-27 16:40 PDT
  (standing orders incl. section M
  as amended today; AGENTS.md rules
  7-11 in their fresh copy; the
  questions file's open entries).
  de_dust 22 (VM rig): 1293 entries, 4978 arcs, 0 crashes filed.
  Grow 22 (seed 6340) ran on target
  (box cpu 82%, wall 1h33m21s):
  278,430 children over 19 run
  records; it kept 1 (local,
  198fc93a4fa0e163), whose arcs the
  merged tree already covered, so
  the totals move by the entry
  alone -- the first bank under
  the section M item 7 contract,
  totals from stats on the merged
  tree. v2_mail wrote no record,
  the third grow in a row it sat
  at the end of the rotation. The
  survivors pass beside it was
  still running at this bank; its
  record rides grow 23's bank. The
  box ran that pass alone for the
  six minutes between this grow's
  end and grow 23's launch, at
  this seat's sequencing of the
  conductor's doc work; recorded
  per Q58. Grow 23 (seed 6350)
  follows.
- rules refreshed 2026-10-27 18:52 PDT
  (standing orders incl. section M;
  AGENTS.md rules 7-11; the
  questions file's open entries).
  de_dust 23 (VM rig): 1294 entries, 4978 arcs, 0 crashes filed.
  Grow 23 (seed 6350, in two
  fragments: the 16:46 restart
  killed the first at five minutes
  and the relaunch ran the seed
  again) ran on target (box cpu
  85%, wall 1h31m32s): 278,863
  children over 19 run records; it
  kept 1 (local,
  b53ba7c18a8ca2fa), whose arcs
  the merged tree already covered,
  as in grow 22. v2_mail wrote no
  record, the fourth grow in a row
  at the end of the rotation. The
  survivors pass beside it
  completed: 87 of 2,985 mutants
  not killed over 15 modules in
  7,122s (per-module counts in
  survivors.json). The box ran
  that pass alone from this grow's
  end (18:18) and stood idle from
  its end (18:46) until grow 24's
  launch at this bank, at this
  seat's sequencing of the
  conductor's Germany-box
  handover; recorded per Q58.
  Grow 24 (seed 6360) follows.
  de_dust 1 (Germany rig): 1318 entries, 4977 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 71,355 children (seeds 325569674); totals from the merged tree.
  de_dust 2 (Germany rig): 1322 entries, 4993 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 139,626 children (seeds 325569674); totals from the merged tree.
  de_dust 3 (Germany rig): 1346 entries, 5006 arcs, 8 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 33,132 children (seeds 325569674); totals from the merged tree.
  de_dust 4 (Germany rig): 1365 entries, 5183 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,400 children (seeds 325569674); totals from the merged tree.
  de_dust 5 (Germany rig): 1366 entries, 5186 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 71,259 children (seeds 4039647050); totals from the merged tree.
  de_dust 6 (Germany rig): 1367 entries, 5186 arcs, 5 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 173,020 children (seeds 4039647050); totals from the merged tree.
  de_dust 1 (San Francisco rig): 1367 entries, 5186 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,998 children (seeds 596442135); totals from the merged tree.
  de_dust 7 (Germany rig): 1369 entries, 5187 arcs, 11 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 18 run records, 261,276 children (seeds 2167398487); totals from the merged tree.
  de_dust 8 (Germany rig): 1369 entries, 5187 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 71,386 children (seeds 2990799610); totals from the merged tree.
  de_dust 2 (San Francisco rig): 1369 entries, 5188 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 53,231 children (seeds 596442135); totals from the merged tree.
  de_dust 9 (Germany rig): 1370 entries, 5188 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 121,436 children (seeds 2990799610); totals from the merged tree.
  de_dust 10 (Germany rig): 1372 entries, 5214 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 51,749 children (seeds 2990799610); totals from the merged tree.
  de_dust 3 (San Francisco rig): 1371 entries, 5214 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,682 children (seeds 596442135); totals from the merged tree.
  de_dust 11 (Germany rig): 1373 entries, 5226 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 34,875 children (seeds 2990799610); totals from the merged tree.
  de_dust 4 (San Francisco rig): 1373 entries, 5223 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 53,214 children (seeds 3488519944); totals from the merged tree.
  de_dust 12 (Germany rig): 1373 entries, 5222 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 71,382 children (seeds 3092090704); totals from the merged tree.
  de_dust 5 (San Francisco rig): 1373 entries, 5223 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,084 children (seeds 3488519944); totals from the merged tree.
  de_dust 13 (Germany rig): 1376 entries, 5223 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 173,133 children (seeds 3092090704); totals from the merged tree.
  de_dust 6 (San Francisco rig): 1376 entries, 5223 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,641 children (seeds 3488519944); totals from the merged tree.
  de_dust 14 (Germany rig): 1377 entries, 5226 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,031 children (seeds 3092090704); totals from the merged tree.
  de_dust 15 (Germany rig): 1379 entries, 5234 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,846 children (seeds 3092090704); totals from the merged tree.
  de_dust 16 (Germany rig): 1379 entries, 5237 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 53,365 children (seeds 1055618579); totals from the merged tree.
- rules refreshed 2026-10-27 22:02 PDT
  (standing orders incl. section M;
  AGENTS.md rules 7-11; the
  questions file's open entries).
  de_dust 24 (VM rig): 1295
  entries, 4978 arcs, 0 crashes
  filed. Grow 24 (seed 6360, in
  three fragments: the 18:54 PDT
  restart killed the first
  minutes in, a brief
  improvised-seed relaunch died
  with its session, and the
  disciplined relaunch under
  seed 6360 at 20:01 PDT ran to
  completion) ran on target (box
  cpu 84%, wall 1h32m30s):
  278,328 children over 19 run
  records; it kept 1 (local,
  54ba8989fb9c75e1), whose arcs
  the merged tree already
  covered, as in grows 22 and
  23. v2_mail wrote no record,
  the fifth grow in a row at
  the end of the rotation. The
  survivors pass beside it left
  no record: the 21:39 PDT
  restart killed it before it
  wrote, and survivors.json is
  unchanged; the pass runs
  beside grow 25. After the
  grow completed (21:32 PDT)
  the box stood idle through
  the restart and this bank
  until grow 25's launch at
  this bank; recorded per Q58.
  Grow 25 (seed 6370) follows.
- rules refreshed 2026-10-28 07:23 PDT
  (standing orders incl. section M;
  AGENTS.md rules 7-11; the
  questions file's open entries).
  de_dust 25 (VM rig): 1296
  entries, 4978 arcs, 0 crashes
  filed. Grow 25 (seed 6370, a
  single fragment) ran on target
  (box cpu 89%, wall 1h26m41s):
  259,869 children over 18 run
  records; it kept 1 (local,
  f28150d3593f63c6), whose arcs
  the merged tree already
  covered, as in grows 22 to 24.
  board_mail and v2_mail both
  wrote no record, the minutes
  ending after query; v2_mail's
  sixth miss in a row. The
  survivors pass beside it left
  no record again, the 05:58 PDT
  restart ending it, and
  survivors.json is unchanged;
  the pass runs beside grow 26.
  After the grow completed
  (23:24 PDT) the box stood idle
  through the restart until
  grow 26's launch at this bank;
  recorded per Q58. Two targets
  join the rotation at the
  desk's word (80000aeb, in
  .com.chat): stage and collect,
  with Q101's seeds in the tool
  for queries, wire, cloud and
  names. Grow 26 was launched
  from the stale tree at this
  bank and is relaunched onto
  the refreshed tree in the same
  hour, so the new targets grow
  from grow 26. Grow 26 (seed
  6380) follows.
- rules refreshed 2026-10-28 11:19 PDT
  de_dust 26 (VM rig): 1379 entries, 5237 arcs, 11 crashes filed.
  Three fragments: the first launch
  left from the stale tree and was
  killed in minutes; the second, on
  the refreshed tree, died in the
  07:53 VM restart about 28 minutes
  in; the third ran to completion
  (exit 1, on target) at 10:33 PDT:
  436,019 children over 29 records,
  keeping queries 20, query 15,
  wire 12, cloud 11, names 4,
  board 1, board_ops 1, local 1.
  Final fragment resources: box
  cpu 90%, wall 1h37m59s. Twelve
  crashes on queries (9 leak,
  3 contract): eleven filed as
  Q108; one, 2dbed86052899832, was
  already retired by the desk and
  is not re-banked — a retired
  crash stays retired; Q108
  carries the recurrence. The grow
  ran on code from before the
  desk's Q106 fix, which landed
  while its last fragment ran.
  Idle, per Q58: 07:53 to 08:56
  (the restart, until the
  relaunch), and 10:33 to grow
  27's launch (completion, then
  the 10:43 restart, then the
  relaunch once the fall was
  seen). The bank itself waited
  on GitHub egress, down when
  the seat woke. Grow 27 (seed
  6390) follows.
  de_dust 7 (San Francisco rig): 1379 entries, 5234 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 71,438 children (seeds 4170776654); totals from the merged tree.
  de_dust 17 (Germany rig): 1381 entries, 5234 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 138,477 children (seeds 1055618579); totals from the merged tree.
  de_dust 18 (Germany rig): 1381 entries, 5234 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 51,673 children (seeds 1055618579); totals from the merged tree.
  de_dust 8 (San Francisco rig): 1381 entries, 5234 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,616 children (seeds 4170776654); totals from the merged tree.
  de_dust 9 (San Francisco rig): 1415 entries, 5326 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 14,339 children (seeds 2401973103); totals from the merged tree.
  de_dust 19 (Germany rig): 1416 entries, 5327 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 34,084 children (seeds 1055618579); totals from the merged tree.
  de_dust 10 (San Francisco rig): 1433 entries, 5392 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,943 children (seeds 2401973103); totals from the merged tree.
  de_dust 20 (Germany rig): 1436 entries, 5437 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,935 children (seeds 1082089938); totals from the merged tree.
  de_dust 21 (Germany rig): 1439 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 16 run records, 226,559 children (seeds 1082089938); totals from the merged tree.
  de_dust 11 (San Francisco rig): 1439 entries, 5438 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,761 children (seeds 2401973103); totals from the merged tree.
  de_dust 22 (Germany rig): 1439 entries, 5438 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 16,676 children (seeds 1082089938); totals from the merged tree.
  de_dust 23 (Germany rig): 1442 entries, 5438 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 16,742 children (seeds 1082089938); totals from the merged tree.
  de_dust 24 (Germany rig): 1442 entries, 5438 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 8,856 children (seeds 4245348535); totals from the merged tree.
  de_dust 25 (Germany rig): 1444 entries, 5438 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 208,617 children (seeds 4245348535); totals from the merged tree.
  de_dust 12 (San Francisco rig): 1444 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 16,570 children (seeds 2401973103); totals from the merged tree.
  de_dust 26 (Germany rig): 1444 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 51,678 children (seeds 4245348535); totals from the merged tree.
  de_dust 13 (San Francisco rig): 1444 entries, 5437 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 51,812 children (seeds 1600551667); totals from the merged tree.
  de_dust 27 (Germany rig): 1444 entries, 5438 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,313 children (seeds 4245348535); totals from the merged tree.
  de_dust 28 (Germany rig): 1444 entries, 5437 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 16,811 children (seeds 4245348535); totals from the merged tree.
  de_dust 29 (Germany rig): 1445 entries, 5437 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 61,258 children (seeds 1819443757); totals from the merged tree.
  de_dust 14 (San Francisco rig): 1445 entries, 5436 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,287 children (seeds 1600551667); totals from the merged tree.
  de_dust 30 (Germany rig): 1445 entries, 5438 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 210,302 children (seeds 1819443757); totals from the merged tree.
  de_dust 31 (Germany rig): 1445 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,003 children (seeds 1819443757); totals from the merged tree.
  de_dust 15 (San Francisco rig): 1445 entries, 5436 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 53,306 children (seeds 1506096620); totals from the merged tree.
  de_dust 32 (Germany rig): 1445 entries, 5436 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 16,034 children (seeds 945808191); totals from the merged tree.
  de_dust 16 (San Francisco rig): 1445 entries, 5431 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 121,587 children (seeds 1506096620); totals from the merged tree.
  de_dust 33 (Germany rig): 1445 entries, 5431 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,229 children (seeds 945808191); totals from the merged tree.
  de_dust 17 (San Francisco rig): 1445 entries, 5429 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 51,222 children (seeds 1506096620); totals from the merged tree.
  de_dust 34 (Germany rig): 1447 entries, 5430 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 27,093 children (seeds 945808191); totals from the merged tree.
  de_dust 35 (Germany rig): 1447 entries, 5430 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 52,474 children (seeds 945808191); totals from the merged tree.
  de_dust 18 (San Francisco rig): 1446 entries, 5429 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 27,295 children (seeds 825462592); totals from the merged tree.
  de_dust 36 (Germany rig): 1446 entries, 5437 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 12 run records, 175,008 children (seeds 652219259); totals from the merged tree.
  de_dust 6 (VM rig): 1440 entries, 5414 arcs, 19 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 38 run records, 558,153 children (seeds 6390, 6410); totals from the merged tree.
  de_dust 37 (Germany rig): 1442 entries, 5424 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 69,084 children (seeds 652219259); totals from the merged tree.
  de_dust 38 (Germany rig): 1443 entries, 5424 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,166 children (seeds 652219259); totals from the merged tree.
  de_dust 19 (San Francisco rig): 1447 entries, 5436 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,750 children (seeds 825462592); totals from the merged tree.
  de_dust 39 (Germany rig): 1447 entries, 5436 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 34,875 children (seeds 2524065481); totals from the merged tree.
  de_dust 20 (San Francisco rig): 1447 entries, 5436 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,005 children (seeds 410049539); totals from the merged tree.
  de_dust 40 (Germany rig): 1449 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 185,594 children (seeds 2524065481); totals from the merged tree.
  de_dust 41 (Germany rig): 1453 entries, 5443 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,007 children (seeds 2524065481); totals from the merged tree.
  de_dust 42 (Germany rig): 1453 entries, 5443 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,607 children (seeds 2524065481); totals from the merged tree.
  de_dust 21 (San Francisco rig): 1453 entries, 5442 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,867 children (seeds 410049539); totals from the merged tree.
  de_dust 43 (Germany rig): 1453 entries, 5442 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 51,187 children (seeds 2856575849); totals from the merged tree.
  de_dust 22 (San Francisco rig): 1453 entries, 5440 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 35,655 children (seeds 987217947); totals from the merged tree.
  de_dust 7 (VM rig): 1456 entries, 5438 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 196,851 children (seeds 6420); totals from the merged tree.
  de_dust 44 (Germany rig): 1457 entries, 5438 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 54,410 children (seeds 2856575849); totals from the merged tree.
  de_dust 23 (San Francisco rig): 1457 entries, 5438 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 15,706 children (seeds 987217947); totals from the merged tree.
  de_dust 45 (Germany rig): 1457 entries, 5441 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 185,008 children (seeds 2856575849); totals from the merged tree.
  de_dust 46 (Germany rig): 1457 entries, 5441 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,259 children (seeds 2856575849); totals from the merged tree. Retired echoes not re-banked: 18.
  de_dust 24 (San Francisco rig): 1457 entries, 5441 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,053 children (seeds 987217947); totals from the merged tree. Retired echoes not re-banked: 18.
  de_dust 47 (Germany rig): 1457 entries, 5443 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 52,884 children (seeds 3504968364); totals from the merged tree.
  de_dust 48 (Germany rig): 1459 entries, 5443 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 69,478 children (seeds 3504968364); totals from the merged tree.
  de_dust 49 (Germany rig): 1460 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,538 children (seeds 3504968364); totals from the merged tree.
  de_dust 25 (San Francisco rig): 1460 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,418 children (seeds 2186709487); totals from the merged tree.
  de_dust 50 (Germany rig): 1460 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 12 run records, 166,510 children (seeds 3482541060); totals from the merged tree. The rig's tree at 564c3a1217b7.
  de_dust 26 (San Francisco rig): 1460 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 95,246 children (seeds 3431053483); totals from the merged tree. The rig's tree at c57d7c3fc1ab.
  de_dust 51 (Germany rig): 1460 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,193 children (seeds 3482541060); totals from the merged tree. The rig's tree at 564c3a1217b7.
  de_dust 27 (San Francisco rig): 1460 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 71,398 children (seeds 3431053483); totals from the merged tree. The rig's tree at c57d7c3fc1ab.
  de_dust 52 (Germany rig): 1461 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 52,975 children (seeds 3482541060); totals from the merged tree. The rig's tree at 564c3a1217b7.
  de_dust 53 (Germany rig): 1463 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,444 children (seeds 3482541060); totals from the merged tree. The rig's tree at 564c3a1217b7.
  de_dust 54 (Germany rig): 1463 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 51,675 children (seeds 695550880); totals from the merged tree. The rig's tree at 8557100d053c.
  de_dust 28 (San Francisco rig): 1463 entries, 5436 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,305 children (seeds 3431053483); totals from the merged tree. The rig's tree at c57d7c3fc1ab.
  de_dust 55 (Germany rig): 1463 entries, 5436 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,677 children (seeds 695550880); totals from the merged tree. The rig's tree at 8557100d053c.
  de_dust 56 (Germany rig): 1463 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 185,123 children (seeds 695550880); totals from the merged tree. The rig's tree at 8557100d053c.
  de_dust 57 (Germany rig): 1463 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,234 children (seeds 695550880); totals from the merged tree. The rig's tree at 8557100d053c.
  de_dust 58 (Germany rig): 1463 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 35,588 children (seeds 3720707706); totals from the merged tree. The rig's tree at 3d7cb8c851ad.
  de_dust 8 (VM rig): 1463 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 15 run records, 219,639 children (seeds 6450); totals from the merged tree. The rig's tree at 44760ca6f99f.
  de_dust 29 (San Francisco rig): 1463 entries, 5442 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,765 children (seeds 1197031845); totals from the merged tree. The rig's tree at ec9cbd848373.
  de_dust 30 (San Francisco rig): 1463 entries, 5442 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 16,980 children (seeds 1197031845); totals from the merged tree. The rig's tree at ec9cbd848373.
  de_dust 59 (Germany rig): 1464 entries, 5442 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 68,611 children (seeds 3720707706); totals from the merged tree. The rig's tree at 3d7cb8c851ad.
  de_dust 60 (Germany rig): 1464 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,602 children (seeds 3720707706); totals from the merged tree. The rig's tree at 3d7cb8c851ad.
  de_dust 61 (Germany rig): 1464 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,108 children (seeds 3720707706); totals from the merged tree. The rig's tree at 3d7cb8c851ad.
  de_dust 62 (Germany rig): 1464 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 167,593 children (seeds 4256339315); totals from the merged tree. The rig's tree at af016b77fda2.
  de_dust 31 (San Francisco rig): 1464 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 50,758 children (seeds 1712848612); totals from the merged tree. The rig's tree at 02325d1cac73.
  de_dust 32 (San Francisco rig): 1464 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,125 children (seeds 1712848612); totals from the merged tree. The rig's tree at 02325d1cac73.
  de_dust 63 (Germany rig): 1465 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 50,622 children (seeds 4256339315); totals from the merged tree. The rig's tree at af016b77fda2.
  de_dust 64 (Germany rig): 1465 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 52,601 children (seeds 4256339315); totals from the merged tree. The rig's tree at af016b77fda2.
  de_dust 65 (Germany rig): 1465 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,169 children (seeds 4256339315); totals from the merged tree. The rig's tree at af016b77fda2.
  de_dust 66 (Germany rig): 1465 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 15 run records, 203,505 children (seeds 1488553207); totals from the merged tree. The rig's tree at bff08e32b1cd.
  de_dust 33 (San Francisco rig): 1465 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,422 children (seeds 345452527); totals from the merged tree. The rig's tree at 3dc3ab7355a6.
  de_dust 34 (San Francisco rig): 1465 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at 3dc3ab7355a6.
  de_dust 9 (VM rig): 1464 entries, 5444 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 20 run records, 289,649 children (seeds 6460); totals from the merged tree. The rig's tree at 67328341d078.
  de_dust 67 (Germany rig): 1467 entries, 5444 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 50,882 children (seeds 1488553207); totals from the merged tree. The rig's tree at bff08e32b1cd.
  de_dust 68 (Germany rig): 1467 entries, 5443 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,458 children (seeds 1488553207); totals from the merged tree. The rig's tree at bff08e32b1cd.
  de_dust 69 (Germany rig): 1467 entries, 5443 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,151 children (seeds 3984525775); totals from the merged tree. The rig's tree at 612b8d99de88.
  de_dust 70 (Germany rig): 1467 entries, 5443 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 185,473 children (seeds 3984525775); totals from the merged tree. The rig's tree at 612b8d99de88.
  de_dust 35 (San Francisco rig): 1467 entries, 5443 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,279 children (seeds 4271464405); totals from the merged tree. The rig's tree at 3f72bf6a5d51.
  de_dust 36 (San Francisco rig): 1467 entries, 5443 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 15,657 children (seeds 4271464405); totals from the merged tree. The rig's tree at 3f72bf6a5d51.
  de_dust 71 (Germany rig): 1467 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,021 children (seeds 3984525775); totals from the merged tree. The rig's tree at 612b8d99de88.
  de_dust 72 (Germany rig): 1469 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,458 children (seeds 3984525775); totals from the merged tree. The rig's tree at 612b8d99de88.
  de_dust 10 (VM rig): 1469 entries, 5438 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 214,927 children (seeds 6470); totals from the merged tree. The rig's tree at d88a3bff247a.
  de_dust 73 (Germany rig): 1469 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,002 children (seeds 3984525775); totals from the merged tree. The rig's tree at 612b8d99de88.
  de_dust 37 (San Francisco rig): 1469 entries, 5436 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,108 children (seeds 1637030575); totals from the merged tree. The rig's tree at ef9fafda6020.
  de_dust 74 (Germany rig): 1469 entries, 5436 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 109,655 children (seeds 1296862092); totals from the merged tree. The rig's tree at 5b4cada208ac.
  de_dust 75 (Germany rig): 1469 entries, 5440 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 111,840 children (seeds 1296862092); totals from the merged tree. The rig's tree at 5b4cada208ac.
  de_dust 76 (Germany rig): 1472 entries, 5440 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,576 children (seeds 1296862092); totals from the merged tree. The rig's tree at 5b4cada208ac.
  de_dust 77 (Germany rig): 1472 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 67,830 children (seeds 2378320578); totals from the merged tree. The rig's tree at 600ea7d61741.
  de_dust 78 (Germany rig): 1472 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,051 children (seeds 2378320578); totals from the merged tree. The rig's tree at 600ea7d61741.
  de_dust 38 (San Francisco rig): 1472 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,358 children (seeds 3377499294); totals from the merged tree. The rig's tree at 3f1aaebc6a7a.
  de_dust 79 (Germany rig): 1472 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 109,700 children (seeds 2378320578); totals from the merged tree. The rig's tree at 600ea7d61741.
  de_dust 39 (San Francisco rig): 1472 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 57,128 children (seeds 3261792750); totals from the merged tree. The rig's tree at 17efc7d8973e.
  de_dust 80 (Germany rig): 1472 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,114 children (seeds 2378320578); totals from the merged tree. The rig's tree at 600ea7d61741.
  de_dust 81 (Germany rig): 1472 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 93,461 children (seeds 1809112833); totals from the merged tree. The rig's tree at a9f9f42677a2.
  de_dust 40 (San Francisco rig): 1472 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,195 children (seeds 3261792750); totals from the merged tree. The rig's tree at 17efc7d8973e.
  de_dust 82 (Germany rig): 1473 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 85,061 children (seeds 1809112833); totals from the merged tree. The rig's tree at a9f9f42677a2.
  de_dust 11 (VM rig): 1473 entries, 5443 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 145,882 children (seeds 6480); totals from the merged tree. The rig's tree at 531fe8389711.
  de_dust 83 (Germany rig): 1473 entries, 5443 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,920 children (seeds 1809112833); totals from the merged tree. The rig's tree at a9f9f42677a2.
  de_dust 84 (Germany rig): 1473 entries, 5442 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 29,083 children (seeds 1809112833); totals from the merged tree. The rig's tree at a9f9f42677a2.
  de_dust 85 (Germany rig): 1473 entries, 5444 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 79,552 children (seeds 104989031); totals from the merged tree. The rig's tree at db33b4109119.
  de_dust 41 (San Francisco rig): 1473 entries, 5444 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,153 children (seeds 3261792750); totals from the merged tree. The rig's tree at 17efc7d8973e.
  de_dust 42 (San Francisco rig): 1473 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 59,405 children (seeds 2241303255); totals from the merged tree. The rig's tree at 73b7678df593.
  de_dust 86 (Germany rig): 1473 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 94,745 children (seeds 104989031); totals from the merged tree. The rig's tree at db33b4109119.
  de_dust 43 (San Francisco rig): 1473 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,156 children (seeds 2241303255); totals from the merged tree. The rig's tree at 73b7678df593.
  de_dust 87 (Germany rig): 1474 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 103,122 children (seeds 104989031); totals from the merged tree. The rig's tree at db33b4109119.
  de_dust 12 (VM rig): 1474 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 57,448 children (seeds 6490); totals from the merged tree. The rig's tree at d53ec9ec32d5.
  de_dust 88 (Germany rig): 1474 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,907 children (seeds 104989031); totals from the merged tree. The rig's tree at db33b4109119.
  de_dust 44 (San Francisco rig): 1474 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,464 children (seeds 2241303255); totals from the merged tree. The rig's tree at 73b7678df593.
  de_dust 89 (Germany rig): 1474 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 128,759 children (seeds 1030205404); totals from the merged tree. The rig's tree at f90593ef0fe8.
  de_dust 90 (Germany rig): 1475 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 141,667 children (seeds 1030205404); totals from the merged tree. The rig's tree at f90593ef0fe8.
  de_dust 91 (Germany rig): 1475 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,092 children (seeds 1030205404); totals from the merged tree. The rig's tree at f90593ef0fe8.
  de_dust 92 (Germany rig): 1475 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,952 children (seeds 1104520892); totals from the merged tree. The rig's tree at 8e0e01620e90.
  de_dust 45 (San Francisco rig): 1475 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,368 children (seeds 734365719); totals from the merged tree. The rig's tree at 1fabe68345b9.
  de_dust 93 (Germany rig): 1475 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,909 children (seeds 1104520892); totals from the merged tree. The rig's tree at 8e0e01620e90.
  de_dust 94 (Germany rig): 1475 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 128,929 children (seeds 1104520892); totals from the merged tree. The rig's tree at 8e0e01620e90.
  de_dust 95 (Germany rig): 1477 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 52,576 children (seeds 1104520892); totals from the merged tree. The rig's tree at 8e0e01620e90.
  de_dust 13 (VM rig): 1475 entries, 5443 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 16 run records, 231,508 children (seeds 6500); totals from the merged tree. The rig's tree at 8abc436cfb11.
  de_dust 96 (Germany rig): 1476 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 89,064 children (seeds 4074980453); totals from the merged tree. The rig's tree at faa9e7a808a5.
  de_dust 46 (San Francisco rig): 1476 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 51,338 children (seeds 2249485095); totals from the merged tree. The rig's tree at 1180bd9fce98.
  de_dust 97 (Germany rig): 1476 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 36,041 children (seeds 4074980453); totals from the merged tree. The rig's tree at faa9e7a808a5.
  de_dust 98 (Germany rig): 1476 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,999 children (seeds 4074980453); totals from the merged tree. The rig's tree at faa9e7a808a5.
  de_dust 99 (Germany rig): 1476 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 50,658 children (seeds 4074980453); totals from the merged tree. The rig's tree at faa9e7a808a5.
  de_dust 100 (Germany rig): 1476 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 78,455 children (seeds 3205762444); totals from the merged tree. The rig's tree at fac5788bb47e.
  de_dust 47 (San Francisco rig): 1476 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,066 children (seeds 1816900537); totals from the merged tree. The rig's tree at a1be79fe9f0e.
  de_dust 48 (San Francisco rig): 1476 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,882 children (seeds 1816900537); totals from the merged tree. The rig's tree at a1be79fe9f0e.
  de_dust 101 (Germany rig): 1480 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 141,550 children (seeds 3205762444); totals from the merged tree. The rig's tree at fac5788bb47e.
  de_dust 49 (San Francisco rig): 1480 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,194 children (seeds 694476710); totals from the merged tree. The rig's tree at 3346b4352842.
  de_dust 102 (Germany rig): 1480 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,939 children (seeds 3205762444); totals from the merged tree. The rig's tree at fac5788bb47e.
  de_dust 103 (Germany rig): 1480 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,921 children (seeds 3205762444); totals from the merged tree. The rig's tree at fac5788bb47e.
  de_dust 104 (Germany rig): 1480 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 69,287 children (seeds 2014598281); totals from the merged tree. The rig's tree at 48f39a7240bf.
  de_dust 14 (VM rig): 1481 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 193,712 children (seeds 6510); totals from the merged tree. The rig's tree at b6074b546f25.
  de_dust 105 (Germany rig): 1482 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 145,034 children (seeds 2014598281); totals from the merged tree. The rig's tree at 48f39a7240bf.
  de_dust 106 (Germany rig): 1482 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 56,599 children (seeds 2014598281); totals from the merged tree. The rig's tree at 48f39a7240bf.
  de_dust 50 (San Francisco rig): 1482 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,017 children (seeds 2203228423); totals from the merged tree. The rig's tree at 5ec634269748.
  de_dust 107 (Germany rig): 1482 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,114 children (seeds 2014598281); totals from the merged tree. The rig's tree at 48f39a7240bf.
  de_dust 108 (Germany rig): 1482 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 129,579 children (seeds 1166850438); totals from the merged tree. The rig's tree at 2ea5972c1319.
  de_dust 109 (Germany rig): 1482 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,592 children (seeds 1166850438); totals from the merged tree. The rig's tree at 2ea5972c1319.
  de_dust 51 (San Francisco rig): 1481 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,451 children (seeds 2203228423); totals from the merged tree. The rig's tree at 5ec634269748.
  de_dust 110 (Germany rig): 1482 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 85,256 children (seeds 1166850438); totals from the merged tree. The rig's tree at 2ea5972c1319.
  de_dust 111 (Germany rig): 1482 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,923 children (seeds 1166850438); totals from the merged tree. The rig's tree at 2ea5972c1319.
  de_dust 112 (Germany rig): 1482 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 56,891 children (seeds 3114302679); totals from the merged tree. The rig's tree at aecc88697e01.
  de_dust 52 (San Francisco rig): 1482 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 52,288 children (seeds 4046240897); totals from the merged tree. The rig's tree at 59334a86ba29.
  de_dust 113 (Germany rig): 1482 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 53,590 children (seeds 3114302679); totals from the merged tree. The rig's tree at aecc88697e01.
  de_dust 15 (VM rig): 1482 entries, 5445 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 162,205 children (seeds 6530); totals from the merged tree. The rig's tree at 634fb36f0557. Crash records replayed at main's head: queries: 0 promoted, 0 redundant (fixed, reaching nothing new), 1 still crash.
  de_dust 53 (San Francisco rig): 1482 entries, 5440 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 32,753 children (seeds 4046240897); totals from the merged tree. The rig's tree at 59334a86ba29.
  de_dust 114 (Germany rig): 1482 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 94,073 children (seeds 3114302679); totals from the merged tree. The rig's tree at aecc88697e01.
  de_dust 115 (Germany rig): 1483 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,480 children (seeds 3114302679); totals from the merged tree. The rig's tree at aecc88697e01.
  de_dust 116 (Germany rig): 1484 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,546 children (seeds 3114302679); totals from the merged tree. The rig's tree at aecc88697e01.
  de_dust 54 (San Francisco rig): 1484 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,872 children (seeds 4046240897); totals from the merged tree. The rig's tree at 59334a86ba29.
  de_dust 117 (Germany rig): 1484 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 56,856 children (seeds 1433993411); totals from the merged tree. The rig's tree at f6a9adb1daf1.
  de_dust 55 (San Francisco rig): 1484 entries, 5439 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 56,700 children (seeds 1325604714); totals from the merged tree. The rig's tree at 0d1d1065d6fc.
  de_dust 118 (Germany rig): 1484 entries, 5441 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 104,216 children (seeds 1433993411); totals from the merged tree. The rig's tree at f6a9adb1daf1.
  de_dust 119 (Germany rig): 1484 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 128,898 children (seeds 1433993411); totals from the merged tree. The rig's tree at f6a9adb1daf1.
  de_dust 120 (Germany rig): 1484 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,442 children (seeds 1433993411); totals from the merged tree. The rig's tree at f6a9adb1daf1.
  de_dust 16 (VM rig): 1484 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 12 run records, 165,333 children (seeds 6540); totals from the merged tree. The rig's tree at 835e8d01be72.
  de_dust 56 (San Francisco rig): 1484 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,132 children (seeds 1325604714); totals from the merged tree. The rig's tree at 0d1d1065d6fc.
  de_dust 121 (Germany rig): 1486 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 39,448 children (seeds 3078134844); totals from the merged tree. The rig's tree at f510b0491868.
  de_dust 122 (Germany rig): 1486 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 124,058 children (seeds 3078134844); totals from the merged tree. The rig's tree at f510b0491868.
  de_dust 123 (Germany rig): 1486 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 33,554 children (seeds 3078134844); totals from the merged tree. The rig's tree at f510b0491868.
  de_dust 57 (San Francisco rig): 1486 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,589 children (seeds 3995681052); totals from the merged tree. The rig's tree at 732813a1a089.
  de_dust 124 (Germany rig): 1486 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 93,070 children (seeds 72998984); totals from the merged tree. The rig's tree at 7d9e02f77ce8.
  de_dust 58 (San Francisco rig): 1486 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 74,238 children (seeds 3995681052); totals from the merged tree. The rig's tree at 732813a1a089.
  de_dust 125 (Germany rig): 1486 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,115 children (seeds 72998984); totals from the merged tree. The rig's tree at 7d9e02f77ce8.
  de_dust 59 (San Francisco rig): 1486 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,150 children (seeds 1003139783); totals from the merged tree. The rig's tree at cb667a06b660.
  de_dust 126 (Germany rig): 1487 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 56,742 children (seeds 72998984); totals from the merged tree. The rig's tree at 7d9e02f77ce8. Retired echoes not re-banked: 1.
  de_dust 127 (Germany rig): 1487 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,110 children (seeds 72998984); totals from the merged tree. The rig's tree at 7d9e02f77ce8. Retired echoes not re-banked: 1.
  de_dust 128 (Germany rig): 1489 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 17,913 children (seeds 521522127); totals from the merged tree. The rig's tree at 006f9205f910.
  de_dust 129 (Germany rig): 1489 entries, 5450 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 119,868 children (seeds 521522127); totals from the merged tree. The rig's tree at 006f9205f910. Crash records replayed at main's head: queries: 0 promoted, 0 redundant (fixed, reaching nothing new), 1 still crash.
  de_dust 130 (Germany rig): 1489 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 94,052 children (seeds 521522127); totals from the merged tree. The rig's tree at 006f9205f910.
  de_dust 60 (San Francisco rig): 1489 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,396 children (seeds 1003139783); totals from the merged tree. The rig's tree at cb667a06b660. Retired echoes not re-banked: 1.
  de_dust 17 (VM rig): 1489 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 196,296 children (seeds 6550); totals from the merged tree. The rig's tree at c217772cb142. Retired echoes not re-banked: 1.
  de_dust 131 (Germany rig): 1489 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,438 children (seeds 521522127); totals from the merged tree. The rig's tree at 006f9205f910.
  de_dust 132 (Germany rig): 1491 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,590 children (seeds 521522127); totals from the merged tree. The rig's tree at 006f9205f910.
  de_dust 61 (San Francisco rig): 1491 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,193 children (seeds 4064361640); totals from the merged tree. The rig's tree at 658660c4d6de. Retired echoes not re-banked: 1.
  de_dust 133 (Germany rig): 1492 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 74,356 children (seeds 1144391274); totals from the merged tree. The rig's tree at 1e78e039c914. Retired echoes not re-banked: 1.
  de_dust 134 (Germany rig): 1492 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 197,604 children (seeds 1144391274); totals from the merged tree. The rig's tree at 1e78e039c914. Retired echoes not re-banked: 1.
  de_dust 62 (San Francisco rig): 1492 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,517 children (seeds 4064361640); totals from the merged tree. The rig's tree at 658660c4d6de. Retired echoes not re-banked: 1.
  de_dust 135 (Germany rig): 1492 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,314 children (seeds 1144391274); totals from the merged tree. The rig's tree at 1e78e039c914. Retired echoes not re-banked: 1.
  de_dust 136 (Germany rig): 1492 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,916 children (seeds 1144391274); totals from the merged tree. The rig's tree at 1e78e039c914. Retired echoes not re-banked: 1.
  de_dust 18 (VM rig): 1493 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 92,010 children (seeds 6560); totals from the merged tree. The rig's tree at 6acc3b6488a3. Retired echoes not re-banked: 1.
  de_dust 137 (Germany rig): 1493 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 21,455 children (seeds 1582994957); totals from the merged tree. The rig's tree at cb7eccaaa008.
  de_dust 138 (Germany rig): 1493 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 197,655 children (seeds 1582994957); totals from the merged tree. The rig's tree at cb7eccaaa008.
  de_dust 139 (Germany rig): 1493 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 53,078 children (seeds 1582994957); totals from the merged tree. The rig's tree at cb7eccaaa008.
  de_dust 63 (San Francisco rig): 1493 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,386 children (seeds 793693915); totals from the merged tree. The rig's tree at 007f4388bfb8.
  de_dust 140 (Germany rig): 1495 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,545 children (seeds 1582994957); totals from the merged tree. The rig's tree at cb7eccaaa008.
  de_dust 141 (Germany rig): 1495 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,375 children (seeds 1582994957); totals from the merged tree. The rig's tree at cb7eccaaa008.
  de_dust 142 (Germany rig): 1495 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 39,354 children (seeds 4028848609); totals from the merged tree. The rig's tree at 0c7494637211.
  de_dust 143 (Germany rig): 1495 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 119,702 children (seeds 4028848609); totals from the merged tree. The rig's tree at 0c7494637211.
  de_dust 144 (Germany rig): 1495 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 130,393 children (seeds 4028848609); totals from the merged tree. The rig's tree at 0c7494637211.
  de_dust 145 (Germany rig): 1497 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,475 children (seeds 4028848609); totals from the merged tree. The rig's tree at 0c7494637211.
  de_dust 64 (San Francisco rig): 1497 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,524 children (seeds 1978133821); totals from the merged tree. The rig's tree at b3ef58c8f15d.
  de_dust 146 (Germany rig): 1497 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 56,571 children (seeds 4210284521); totals from the merged tree. The rig's tree at 4a7aa1069893.
  de_dust 19 (VM rig): 1496 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 18 run records, 272,165 children (seeds 6570); totals from the merged tree. The rig's tree at f70911e7cea8.
  de_dust 65 (San Francisco rig): 1496 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,952 children (seeds 1978133821); totals from the merged tree. The rig's tree at b3ef58c8f15d.
  de_dust 147 (Germany rig): 1496 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 68,553 children (seeds 4210284521); totals from the merged tree. The rig's tree at 4a7aa1069893.
  de_dust 148 (Germany rig): 1496 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,150 children (seeds 4210284521); totals from the merged tree. The rig's tree at 4a7aa1069893.
  de_dust 149 (Germany rig): 1496 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 163,419 children (seeds 1877589689); totals from the merged tree. The rig's tree at baa7855fde34.
  de_dust 150 (Germany rig): 1500 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 38,982 children (seeds 1877589689); totals from the merged tree. The rig's tree at baa7855fde34.
  de_dust 151 (Germany rig): 1500 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,492 children (seeds 1877589689); totals from the merged tree. The rig's tree at baa7855fde34.
  de_dust 152 (Germany rig): 1500 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,007 children (seeds 1877589689); totals from the merged tree. The rig's tree at baa7855fde34.
  de_dust 66 (San Francisco rig): 1500 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,040 children (seeds 1558465313); totals from the merged tree. The rig's tree at 230d50ba3ee1.
  de_dust 153 (Germany rig): 1500 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 547 children (seeds 3030116631); totals from the merged tree. The rig's tree at 64d471198677.
  de_dust 67 (San Francisco rig): 1500 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 34,838 children (seeds 670625944); totals from the merged tree. The rig's tree at a27beae034fc.
  de_dust 154 (Germany rig): 1500 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 214,566 children (seeds 3030116631); totals from the merged tree. The rig's tree at 64d471198677.
  de_dust 68 (San Francisco rig): 1500 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 15,649 children (seeds 670625944); totals from the merged tree. The rig's tree at a27beae034fc.
  de_dust 155 (Germany rig): 1501 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 52,690 children (seeds 3030116631); totals from the merged tree. The rig's tree at 64d471198677.
  de_dust 69 (San Francisco rig): 1501 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 128,621 children (seeds 670625944); totals from the merged tree. The rig's tree at a27beae034fc.
  de_dust 70 (San Francisco rig): 1501 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,161 children (seeds 670625944); totals from the merged tree. The rig's tree at a27beae034fc.
  de_dust 20 (VM rig): 1500 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 19 run records, 286,290 children (seeds 6580); totals from the merged tree. The rig's tree at 756945d510ce.
  de_dust 156 (Germany rig): 1500 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 21,575 children (seeds 3030116631); totals from the merged tree. The rig's tree at 64d471198677.
  de_dust 157 (Germany rig): 1500 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,435 children (seeds 3030116631); totals from the merged tree. The rig's tree at 64d471198677.
  de_dust 71 (San Francisco rig): 1500 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 21,549 children (seeds 133878331); totals from the merged tree. The rig's tree at 899aa118d6ed.
  de_dust 158 (Germany rig): 1500 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 53,007 children (seeds 218776569); totals from the merged tree. The rig's tree at d6d7a77827dd.
  de_dust 159 (Germany rig): 1500 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 184,258 children (seeds 218776569); totals from the merged tree. The rig's tree at d6d7a77827dd.
  de_dust 160 (Germany rig): 1503 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 52,579 children (seeds 218776569); totals from the merged tree. The rig's tree at d6d7a77827dd.
  de_dust 161 (Germany rig): 1503 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,047 children (seeds 218776569); totals from the merged tree. The rig's tree at d6d7a77827dd.
  de_dust 72 (San Francisco rig): 1503 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,429 children (seeds 133878331); totals from the merged tree. The rig's tree at 899aa118d6ed.
  de_dust 73 (San Francisco rig): 1503 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 540 children (seeds 498315372); totals from the merged tree. The rig's tree at 85e7bcfc8b87.
  de_dust 162 (Germany rig): 1503 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 18,025 children (seeds 3721199954); totals from the merged tree. The rig's tree at b01423cde4f6.
  de_dust 163 (Germany rig): 1503 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 16 run records, 236,632 children (seeds 3721199954); totals from the merged tree. The rig's tree at b01423cde4f6.
  de_dust 21 (VM rig): 1503 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 143,369 children (seeds 6590); totals from the merged tree. The rig's tree at 6ae8c1ee9e91.
  de_dust 164 (Germany rig): 1504 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,566 children (seeds 3721199954); totals from the merged tree. The rig's tree at b01423cde4f6.
  de_dust 165 (Germany rig): 1504 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 34,967 children (seeds 3845117195); totals from the merged tree. The rig's tree at 526f276fbe0f.
  de_dust 74 (San Francisco rig): 1505 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,013 children (seeds 498315372); totals from the merged tree. The rig's tree at 85e7bcfc8b87.
  de_dust 166 (Germany rig): 1505 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 18,505 children (seeds 3845117195); totals from the merged tree. The rig's tree at 526f276fbe0f.
  de_dust 22 (VM rig): 1505 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 34,968 children (seeds 6600); totals from the merged tree. The rig's tree at f092c9b14ba4.
  de_dust 167 (Germany rig): 1505 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,378 children (seeds 3845117195); totals from the merged tree. The rig's tree at 526f276fbe0f.
  de_dust 168 (Germany rig): 1504 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,432 children (seeds 3845117195); totals from the merged tree. The rig's tree at 526f276fbe0f.
  de_dust 169 (Germany rig): 1504 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 83,676 children (seeds 398143807); totals from the merged tree. The rig's tree at 42490be5ece2.
  de_dust 75 (San Francisco rig): 1504 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,970 children (seeds 325202936); totals from the merged tree. The rig's tree at e6696e265c2f.
  de_dust 76 (San Francisco rig): 1504 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 98,780 children (seeds 2966085129); totals from the merged tree. The rig's tree at b3127ee3fa4e.
  de_dust 170 (Germany rig): 1504 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 116,611 children (seeds 398143807); totals from the merged tree. The rig's tree at 42490be5ece2.
  de_dust 77 (San Francisco rig): 1504 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,188 children (seeds 2966085129); totals from the merged tree. The rig's tree at b3127ee3fa4e.
  de_dust 171 (Germany rig): 1505 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 70,905 children (seeds 398143807); totals from the merged tree. The rig's tree at 42490be5ece2.
  de_dust 172 (Germany rig): 1505 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,401 children (seeds 398143807); totals from the merged tree. The rig's tree at 42490be5ece2.
  de_dust 173 (Germany rig): 1506 entries, 5459 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 67,829 children (seeds 1322325882); totals from the merged tree. The rig's tree at d1b1409619eb.
  de_dust 78 (San Francisco rig): 1506 entries, 5459 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,529 children (seeds 2966085129); totals from the merged tree. The rig's tree at b3127ee3fa4e.
  de_dust 174 (Germany rig): 1506 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 150,219 children (seeds 1322325882); totals from the merged tree. The rig's tree at d1b1409619eb.
  de_dust 23 (VM rig): 1506 entries, 5459 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 18 run records, 271,263 children (seeds 6610); totals from the merged tree. The rig's tree at d854413efa7b.
  de_dust 79 (San Francisco rig): 1506 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 128,502 children (seeds 3764367034); totals from the merged tree. The rig's tree at acfaab1eb07a.
  de_dust 175 (Germany rig): 1506 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 70,730 children (seeds 1322325882); totals from the merged tree. The rig's tree at d1b1409619eb.
  de_dust 176 (Germany rig): 1506 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,021 children (seeds 1322325882); totals from the merged tree. The rig's tree at d1b1409619eb.
  de_dust 80 (San Francisco rig): 1506 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 56,687 children (seeds 3764367034); totals from the merged tree. The rig's tree at acfaab1eb07a.
  de_dust 177 (Germany rig): 1506 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 526 children (seeds 1624672328); totals from the merged tree. The rig's tree at 7dce1f654fa7.
  de_dust 81 (San Francisco rig): 1506 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,093 children (seeds 3764367034); totals from the merged tree. The rig's tree at acfaab1eb07a.
  de_dust 178 (Germany rig): 1506 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 69,419 children (seeds 1624672328); totals from the merged tree. The rig's tree at 7dce1f654fa7.
  de_dust 24 (VM rig): 1506 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 35,755 children (seeds 6620); totals from the merged tree. The rig's tree at d82a72e272a3.
  de_dust 179 (Germany rig): 1510 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 72,847 children (seeds 1624672328); totals from the merged tree. The rig's tree at 7dce1f654fa7.
  de_dust 180 (Germany rig): 1510 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,949 children (seeds 1624672328); totals from the merged tree. The rig's tree at 7dce1f654fa7.
  de_dust 181 (Germany rig): 1510 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 145,789 children (seeds 455572660); totals from the merged tree. The rig's tree at 292a7e17f6ef.
  de_dust 182 (Germany rig): 1510 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,413 children (seeds 455572660); totals from the merged tree. The rig's tree at 292a7e17f6ef.
  de_dust 82 (San Francisco rig): 1510 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,469 children (seeds 975339873); totals from the merged tree. The rig's tree at b84f6008b537.
  de_dust 183 (Germany rig): 1510 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,937 children (seeds 455572660); totals from the merged tree. The rig's tree at 292a7e17f6ef.
  de_dust 184 (Germany rig): 1510 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 34,290 children (seeds 2417769716); totals from the merged tree. The rig's tree at 94d8ea7375d6.
  de_dust 185 (Germany rig): 1511 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 72,904 children (seeds 2417769716); totals from the merged tree. The rig's tree at 94d8ea7375d6.
  de_dust 83 (San Francisco rig): 1511 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,065 children (seeds 3822998459); totals from the merged tree. The rig's tree at cdc3097b7399.
  de_dust 186 (Germany rig): 1511 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 12 run records, 164,116 children (seeds 2417769716); totals from the merged tree. The rig's tree at 94d8ea7375d6.
  de_dust 187 (Germany rig): 1511 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,213 children (seeds 2417769716); totals from the merged tree. The rig's tree at 94d8ea7375d6.
  de_dust 188 (Germany rig): 1511 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,499 children (seeds 2417769716); totals from the merged tree. The rig's tree at 94d8ea7375d6.
  de_dust 189 (Germany rig): 1511 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,874 children (seeds 45656236); totals from the merged tree. The rig's tree at 31614fef5f81.
  de_dust 84 (San Francisco rig): 1511 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,816 children (seeds 3822998459); totals from the merged tree. The rig's tree at cdc3097b7399.
  de_dust 190 (Germany rig): 1511 entries, 5454 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 89,469 children (seeds 45656236); totals from the merged tree. The rig's tree at 31614fef5f81. Crash records replayed at main's head: cloud: 0 promoted, 0 redundant (fixed, reaching nothing new), 1 still crash.
  de_dust 25 (VM rig): 1511 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 18 run records, 254,213 children (seeds 6630); totals from the merged tree. The rig's tree at a5fd93f16005.
  de_dust 85 (San Francisco rig): 1511 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 71,383 children (seeds 520957361); totals from the merged tree. The rig's tree at 032579dcefc3.
  de_dust 191 (Germany rig): 1512 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 146,330 children (seeds 45656236); totals from the merged tree. The rig's tree at 31614fef5f81.
  de_dust 192 (Germany rig): 1512 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,989 children (seeds 45656236); totals from the merged tree. The rig's tree at 31614fef5f81.
  de_dust 86 (San Francisco rig): 1512 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,144 children (seeds 520957361); totals from the merged tree. The rig's tree at 032579dcefc3.
  de_dust 193 (Germany rig): 1512 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,265 children (seeds 580159725); totals from the merged tree. The rig's tree at 2366fab46ae0.
  de_dust 194 (Germany rig): 1512 entries, 5459 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 86,297 children (seeds 580159725); totals from the merged tree. The rig's tree at 2366fab46ae0.
  de_dust 195 (Germany rig): 1512 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 38,885 children (seeds 580159725); totals from the merged tree. The rig's tree at 2366fab46ae0.
  de_dust 87 (San Francisco rig): 1512 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,439 children (seeds 520957361); totals from the merged tree. The rig's tree at 032579dcefc3.
  de_dust 196 (Germany rig): 1514 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,465 children (seeds 580159725); totals from the merged tree. The rig's tree at 2366fab46ae0.
  de_dust 1 (Nuremberg): 1514 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 128,948 children (seeds 2411443523); totals from the merged tree. The rig's tree at acac4bfc3d9c.
  de_dust 1 (San Francisco): 1514 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 51,061 children (seeds 266370723); totals from the merged tree. The rig's tree at a28b926dd17e.
  de_dust 2 (San Francisco): 1514 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 77,866 children (seeds 266370723); totals from the merged tree. The rig's tree at a28b926dd17e. Retired echoes not re-banked: 1.
  de_dust 2 (Nuremberg): 1514 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 53,297 children (seeds 2411443523); totals from the merged tree. The rig's tree at acac4bfc3d9c. Retired echoes not re-banked: 1.
  de_dust 3 (Nuremberg): 1514 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 86,223 children (seeds 2411443523); totals from the merged tree. The rig's tree at acac4bfc3d9c. Retired echoes not re-banked: 1.
  de_dust 4 (Nuremberg): 1514 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,281 children (seeds 2411443523); totals from the merged tree. The rig's tree at acac4bfc3d9c. Retired echoes not re-banked: 1.
  de_dust 1 (Menlo Park): 1514 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 20 run records, 289,321 children (seeds 6640); totals from the merged tree. The rig's tree at 5ff0a7b61840. Retired echoes not re-banked: 1.
  de_dust 5 (Nuremberg): 1514 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 21,619 children (seeds 687833222); totals from the merged tree. The rig's tree at 97a1d87ff428.
  de_dust 3 (San Francisco): 1514 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,907 children (seeds 266370723); totals from the merged tree. The rig's tree at a28b926dd17e. Retired echoes not re-banked: 1.
  de_dust 6 (Nuremberg): 1516 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 146,658 children (seeds 687833222); totals from the merged tree. The rig's tree at 97a1d87ff428.
  de_dust 7 (Nuremberg): 1516 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 53,004 children (seeds 687833222); totals from the merged tree. The rig's tree at 97a1d87ff428.
  de_dust 8 (Nuremberg): 1516 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,145 children (seeds 687833222); totals from the merged tree. The rig's tree at 97a1d87ff428.
  de_dust 9 (Nuremberg): 1516 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 68,045 children (seeds 3395827824); totals from the merged tree. The rig's tree at 4e941ec1498c.
  de_dust 4 (San Francisco): 1517 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,551 children (seeds 546298028); totals from the merged tree. The rig's tree at f83992b74a6f.
  de_dust 10 (Nuremberg): 1517 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 38,931 children (seeds 3395827824); totals from the merged tree. The rig's tree at 4e941ec1498c.
  de_dust 11 (Nuremberg): 1518 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 146,551 children (seeds 3395827824); totals from the merged tree. The rig's tree at 4e941ec1498c.
  de_dust 2 (Menlo Park): 1518 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 18 run records, 256,573 children (seeds 6650); totals from the merged tree. The rig's tree at 8aabba525188.
  de_dust 12 (Nuremberg): 1518 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,975 children (seeds 3395827824); totals from the merged tree. The rig's tree at 4e941ec1498c.
  de_dust 13 (Nuremberg): 1518 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 67,776 children (seeds 2553731130); totals from the merged tree. The rig's tree at 7a22eee31be5.
  de_dust 14 (Nuremberg): 1518 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 38,779 children (seeds 2553731130); totals from the merged tree. The rig's tree at 7a22eee31be5.
  de_dust 5 (San Francisco): 1518 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,412 children (seeds 3720026350); totals from the merged tree. The rig's tree at 536179bfdb48.
  de_dust 15 (Nuremberg): 1521 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,418 children (seeds 2553731130); totals from the merged tree. The rig's tree at 7a22eee31be5.
  de_dust 16 (Nuremberg): 1521 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 146,461 children (seeds 1818797445); totals from the merged tree. The rig's tree at 87a2fc855d6b.
  de_dust 17 (Nuremberg): 1521 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 36,000 children (seeds 1818797445); totals from the merged tree. The rig's tree at 87a2fc855d6b.
  de_dust 18 (Nuremberg): 1521 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 89,432 children (seeds 1818797445); totals from the merged tree. The rig's tree at 87a2fc855d6b.
  de_dust 6 (San Francisco): 1521 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,564 children (seeds 1055675484); totals from the merged tree. The rig's tree at 418b67fb5d0e.
  de_dust 3 (Menlo Park): 1521 entries, 5459 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 124,194 children (seeds 6660); totals from the merged tree. The rig's tree at 9e66fc5a5616.
  de_dust 19 (Nuremberg): 1521 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,395 children (seeds 1818797445); totals from the merged tree. The rig's tree at 87a2fc855d6b.
  de_dust 20 (Nuremberg): 1521 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 69,251 children (seeds 2094433510); totals from the merged tree. The rig's tree at 8aa38a608761.
  de_dust 21 (Nuremberg): 1521 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 113,111 children (seeds 2094433510); totals from the merged tree. The rig's tree at 8aa38a608761.
  de_dust 22 (Nuremberg): 1521 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 53,087 children (seeds 2094433510); totals from the merged tree. The rig's tree at 8aa38a608761.
  de_dust 23 (Nuremberg): 1524 entries, 5457 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 71,848 children (seeds 2094433510); totals from the merged tree. The rig's tree at 8aa38a608761.
  de_dust 7 (San Francisco): 1524 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,402 children (seeds 1347090252); totals from the merged tree. The rig's tree at 83c4bd5dbf46.
  de_dust 4 (Menlo Park): 1524 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 182,449 children (seeds 6670); totals from the merged tree. The rig's tree at aa1e16f3f968.
  de_dust 24 (Nuremberg): 1524 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,398 children (seeds 1366069175); totals from the merged tree. The rig's tree at 25c471e65f96.
  de_dust 8 (San Francisco): 1524 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 51,225 children (seeds 905426189); totals from the merged tree. The rig's tree at 9152b13e1aa7.
  de_dust 25 (Nuremberg): 1524 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 182,550 children (seeds 1366069175); totals from the merged tree. The rig's tree at 25c471e65f96.
  de_dust 5 (Menlo Park): 1524 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 68,736 children (seeds 6670); totals from the merged tree. The rig's tree at aa1e16f3f968.
  de_dust 9 (San Francisco): 1524 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,069 children (seeds 905426189); totals from the merged tree. The rig's tree at 9152b13e1aa7.
  de_dust 6 (Menlo Park): 1524 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 38,726 children (seeds 6680); totals from the merged tree. The rig's tree at 99690859c12f.
  de_dust 26 (Nuremberg): 1524 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,047 children (seeds 1366069175); totals from the merged tree. The rig's tree at 25c471e65f96.
  de_dust 27 (Nuremberg): 1524 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,126 children (seeds 1366069175); totals from the merged tree. The rig's tree at 25c471e65f96.
  de_dust 10 (San Francisco): 1524 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 94,958 children (seeds 905426189); totals from the merged tree. The rig's tree at 9152b13e1aa7.
  de_dust 11 (San Francisco): 1524 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,111 children (seeds 905426189); totals from the merged tree. The rig's tree at 9152b13e1aa7.
  de_dust 28 (Nuremberg): 1525 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,402 children (seeds 3554919867); totals from the merged tree. The rig's tree at aad50ec4948e.
  de_dust 29 (Nuremberg): 1525 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,403 children (seeds 3554919867); totals from the merged tree. The rig's tree at aad50ec4948e.
  de_dust 12 (San Francisco): 1525 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 6,109 children (seeds 2025438238); totals from the merged tree. The rig's tree at fbe7848e3c22.
  de_dust 30 (Nuremberg): 1525 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 199,708 children (seeds 3554919867); totals from the merged tree. The rig's tree at aad50ec4948e.
  de_dust 31 (Nuremberg): 1525 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,925 children (seeds 3554919867); totals from the merged tree. The rig's tree at aad50ec4948e.
  de_dust 13 (San Francisco): 1525 entries, 5459 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 12,350 children (seeds 2025438238); totals from the merged tree. The rig's tree at fbe7848e3c22.
  de_dust 7 (Menlo Park): 1525 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 86,470 children (seeds 6690); totals from the merged tree. The rig's tree at cc571d201be2.
  de_dust 32 (Nuremberg): 1525 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 54,380 children (seeds 1645118733); totals from the merged tree. The rig's tree at c3dfc9b43c23.
  de_dust 14 (San Francisco): 1525 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 23,909 children (seeds 2025438238); totals from the merged tree. The rig's tree at fbe7848e3c22.
  de_dust 15 (San Francisco): 1525 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 6,321 children (seeds 2025438238); totals from the merged tree. The rig's tree at fbe7848e3c22.
  de_dust 33 (Nuremberg): 1525 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,153 children (seeds 1645118733); totals from the merged tree. The rig's tree at c3dfc9b43c23.
  de_dust 34 (Nuremberg): 1527 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 34,841 children (seeds 1645118733); totals from the merged tree. The rig's tree at c3dfc9b43c23.
  de_dust 35 (Nuremberg): 1527 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,869 children (seeds 1645118733); totals from the merged tree. The rig's tree at c3dfc9b43c23.
  de_dust 16 (San Francisco): 1527 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 6,310 children (seeds 2276359997); totals from the merged tree. The rig's tree at e51074135d89.
  de_dust 36 (Nuremberg): 1527 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 17 run records, 235,646 children (seeds 3833773441); totals from the merged tree. The rig's tree at 34daa284d510.
  de_dust 17 (San Francisco): 1527 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 6,106 children (seeds 2276359997); totals from the merged tree. The rig's tree at e51074135d89.
  de_dust 8 (Menlo Park): 1527 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,361 children (seeds 6690); totals from the merged tree. The rig's tree at cc571d201be2.
  de_dust 18 (San Francisco): 1527 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 39,760 children (seeds 2276359997); totals from the merged tree. The rig's tree at e51074135d89.
  de_dust 37 (Nuremberg): 1527 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,081 children (seeds 3833773441); totals from the merged tree. The rig's tree at 34daa284d510.
  de_dust 19 (San Francisco): 1527 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 6,115 children (seeds 2276359997); totals from the merged tree. The rig's tree at e51074135d89.
  de_dust 38 (Nuremberg): 1528 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,303 children (seeds 3833773441); totals from the merged tree. The rig's tree at 34daa284d510.
  de_dust 9 (Menlo Park): 1528 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 25,681 children (seeds 6700); totals from the merged tree. The rig's tree at f092365b67bd.
  de_dust 20 (San Francisco): 1528 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 37,137 children (seeds 2391320020); totals from the merged tree. The rig's tree at 7a35550feb9c.
  de_dust 39 (Nuremberg): 1528 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 18 run records, 253,671 children (seeds 1544555317); totals from the merged tree. The rig's tree at 8c5f7f770a30.
  de_dust 10 (Menlo Park): 1528 entries, 5451 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 57,389 children (seeds 6700); totals from the merged tree. The rig's tree at f092365b67bd.
  de_dust 21 (San Francisco): 1529 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 51,815 children (seeds 2391320020); totals from the merged tree. The rig's tree at 7a35550feb9c.
  de_dust 11 (Menlo Park): 1529 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 25,672 children (seeds 6700); totals from the merged tree. The rig's tree at f092365b67bd.
  de_dust 40 (Nuremberg): 1529 entries, 5452 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,131 children (seeds 1544555317); totals from the merged tree. The rig's tree at 8c5f7f770a30.
  de_dust 22 (San Francisco): 1529 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 6,293 children (seeds 2391320020); totals from the merged tree. The rig's tree at 7a35550feb9c.
  de_dust 12 (Menlo Park): 1529 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 6,879 children (seeds 6700); totals from the merged tree. The rig's tree at f092365b67bd.
  de_dust 41 (Nuremberg): 1529 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,994 children (seeds 1544555317); totals from the merged tree. The rig's tree at 8c5f7f770a30.
  de_dust 23 (San Francisco): 1529 entries, 5446 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 6,293 children (seeds 2391320020); totals from the merged tree. The rig's tree at 7a35550feb9c.
  de_dust 42 (Nuremberg): 1529 entries, 5445 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,460 children (seeds 1544555317); totals from the merged tree. The rig's tree at 8c5f7f770a30.
  de_dust 13 (Menlo Park): 1529 entries, 5444 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 14,402 children (seeds 6700, 6701); totals from the merged tree. The rig's tree at f092365b67bd.
  de_dust 43 (Nuremberg): 1529 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 141,262 children (seeds 431792170); totals from the merged tree. The rig's tree at f477ff0a7816.
  de_dust 14 (Menlo Park): 1529 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 14,281 children (seeds 6700, 6701); totals from the merged tree. The rig's tree at f092365b67bd.
  de_dust 15 (Menlo Park): 1529 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at 726b1ce721b7.
  de_dust 44 (Nuremberg): 1529 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 113,185 children (seeds 431792170); totals from the merged tree. The rig's tree at f477ff0a7816.
  de_dust 24 (San Francisco): 1529 entries, 5450 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 55,541 children (seeds 3828981305); totals from the merged tree. The rig's tree at 4117145ae6b2.
  de_dust 16 (Menlo Park): 1529 entries, 5444 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 38,025 children (seeds 6710); totals from the merged tree. The rig's tree at 726b1ce721b7.
  de_dust 45 (Nuremberg): 1532 entries, 5445 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,432 children (seeds 431792170); totals from the merged tree. The rig's tree at f477ff0a7816.
  de_dust 25 (San Francisco): 1532 entries, 5445 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 39,824 children (seeds 3828981305); totals from the merged tree. The rig's tree at 4117145ae6b2.
  de_dust 46 (Nuremberg): 1532 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,175 children (seeds 431792170); totals from the merged tree. The rig's tree at f477ff0a7816.
  de_dust 17 (Menlo Park): 1532 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 7,030 children (seeds 6710); totals from the merged tree. The rig's tree at 726b1ce721b7.
  de_dust 26 (San Francisco): 1532 entries, 5445 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 6,359 children (seeds 4167855661); totals from the merged tree. The rig's tree at b0d0cd342b98.
  de_dust 18 (Menlo Park): 1532 entries, 5444 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 27,513 children (seeds 6710); totals from the merged tree. The rig's tree at 726b1ce721b7.
  de_dust 47 (Nuremberg): 1532 entries, 5443 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 35,168 children (seeds 2511448665); totals from the merged tree. The rig's tree at 1ac5c46155d5.
  de_dust 19 (Menlo Park): 1532 entries, 5444 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 43,270 children (seeds 6710); totals from the merged tree. The rig's tree at 726b1ce721b7.
  de_dust 48 (Nuremberg): 1533 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 140,515 children (seeds 2511448665); totals from the merged tree. The rig's tree at 1ac5c46155d5.
  de_dust 27 (San Francisco): 1533 entries, 5448 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 12,397 children (seeds 4167855661); totals from the merged tree. The rig's tree at b0d0cd342b98.
  de_dust 49 (Nuremberg): 1533 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,993 children (seeds 2511448665); totals from the merged tree. The rig's tree at 1ac5c46155d5.
  de_dust 20 (Menlo Park): 1533 entries, 5449 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 45,374 children (seeds 6710, 6711); totals from the merged tree. The rig's tree at 726b1ce721b7.
  de_dust 50 (Nuremberg): 1533 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 113,242 children (seeds 2793464823); totals from the merged tree. The rig's tree at 8681120ba262.
  de_dust 28 (San Francisco): 1533 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 39,547 children (seeds 3192027325); totals from the merged tree. The rig's tree at 67c19fddff95.
  de_dust 21 (Menlo Park): 1533 entries, 5456 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 13,977 children (seeds 6710, 6711); totals from the merged tree. The rig's tree at 726b1ce721b7.
  de_dust 51 (Nuremberg): 1533 entries, 5459 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 18,127 children (seeds 2793464823); totals from the merged tree. The rig's tree at 8681120ba262.
  de_dust 29 (San Francisco): 1533 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 6,230 children (seeds 3192027325); totals from the merged tree. The rig's tree at 67c19fddff95.
  de_dust 22 (Menlo Park): 1533 entries, 5454 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 23,488 children (seeds 6720); totals from the merged tree. The rig's tree at 0563708cc221.
  de_dust 52 (Nuremberg): 1535 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 140,013 children (seeds 2793464823); totals from the merged tree. The rig's tree at 8681120ba262.
  de_dust 23 (Menlo Park): 1535 entries, 5458 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,709 children (seeds 6720); totals from the merged tree. The rig's tree at 0563708cc221.
  de_dust 30 (San Francisco): 1535 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 6,314 children (seeds 3192027325); totals from the merged tree. The rig's tree at 67c19fddff95.
  de_dust 31 (San Francisco): 1535 entries, 5455 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at 67c19fddff95.
  de_dust 53 (Nuremberg): 1535 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,401 children (seeds 2793464823); totals from the merged tree. The rig's tree at 8681120ba262.
  de_dust2 54 (Nuremberg): 1535 entries, 5453 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,881 children (seeds 2051519686); totals from the merged tree. The rig's tree at 339e215a9467.
  de_dust2 32 (San Francisco): 1535 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 45,973 children (seeds 1151429507); totals from the merged tree. The rig's tree at ffb84e4aab98.
  de_dust2 24 (Menlo Park): 1535 entries, 5447 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 52,650 children (seeds 6730); totals from the merged tree. The rig's tree at 883cd49f2787.
  de_dust2 55 (Nuremberg): 1616 entries, 5695 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 113,377 children (seeds 2051519686); totals from the merged tree. The rig's tree at 339e215a9467.
  de_dust2 56 (Nuremberg): 1616 entries, 5696 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 17,948 children (seeds 2051519686); totals from the merged tree. The rig's tree at 339e215a9467.
  de_dust2 57 (Nuremberg): 1618 entries, 5699 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 15 run records, 150,195 children (seeds 801077987); totals from the merged tree. The rig's tree at 2a7a421864b8.
  de_dust2 58 (Nuremberg): 1618 entries, 5699 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 40,951 children (seeds 801077987); totals from the merged tree. The rig's tree at 2a7a421864b8.
  de_dust2 25 (Menlo Park): 1638 entries, 6091 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 127,658 children (seeds 6740, 6741); totals from the merged tree. The rig's tree at 77415ada2914.
  de_dust2 59 (Nuremberg): 1638 entries, 6092 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 155,298 children (seeds 1331411307); totals from the merged tree. The rig's tree at b1114dcb8eb3.
  de_dust2 60 (Nuremberg): 1638 entries, 6092 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 30,148 children (seeds 1749090802); totals from the merged tree. The rig's tree at 4b4ea96097fa.
  de_dust2 26 (Menlo Park): 1639 entries, 6093 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 21 run records, 356,779 children (seeds 6740, 6742, 6743, 6744); totals from the merged tree. The rig's tree at 77415ada2914. Crash records replayed at main's head: keydir: 0 promoted, 0 redundant (fixed, reaching nothing new), 1 still crash.
  de_dust2 61 (Nuremberg): 1639 entries, 6093 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 146,914 children (seeds 3298750246); totals from the merged tree. The rig's tree at 396935b7e0a7.
  de_dust2 27 (Menlo Park): 1639 entries, 6087 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 250,668 children (seeds 6740, 6741, 6744, 6745, 6746); totals from the merged tree. The rig's tree at 77415ada2914.
  de_dust2 28 (Menlo Park): 1639 entries, 6083 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 21 run records, 365,953 children (seeds 6741, 6746, 6747, 6748, 6749); totals from the merged tree. The rig's tree at 77415ada2914.
  de_dust2 62 (Nuremberg): 1639 entries, 6093 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 16 run records, 167,677 children (seeds 3001380541); totals from the merged tree. The rig's tree at f25f34fc12ae. Retired echoes not re-banked: 1.
  de_dust2 63 (Nuremberg): 1639 entries, 6093 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at 3bce5d43c12e. Crash records replayed at main's head: cloud: 49 slow finding(s) now fast (retired), 0 still slow; local: 5 slow finding(s) now fast (retired), 0 still slow; wire: 20 slow finding(s) now fast (retired), 0 still slow. Retired echoes not re-banked: 30.
  de_dust2 29 (Menlo Park): 1639 entries, 6086 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 18 run records, 273,907 children (seeds 6741, 6742, 6749, 6750, 6751, 6752); totals from the merged tree. The rig's tree at 77415ada2914. Retired echoes not re-banked: 1.
  de_dust2 30 (Menlo Park): 1639 entries, 6082 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 15 run records, 251,457 children (seeds 6742, 6752, 6753, 6754); totals from the merged tree. The rig's tree at 77415ada2914. Retired echoes not re-banked: 1.
  de_dust2 31 (Menlo Park): 1641 entries, 6096 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 122,952 children (seeds 6750); totals from the merged tree. The rig's tree at f627ad856429.
  de_dust2 32 (Menlo Park): 1641 entries, 6096 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 30 run records, 472,065 children (seeds 6750, 6751, 6752, 6753, 6754); totals from the merged tree. The rig's tree at f627ad856429. Retired echoes not re-banked: 123.
  de_dust2 33 (Menlo Park): 1641 entries, 6096 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 30 run records, 408,285 children (seeds 6751, 6752, 6754, 6755, 6756, 6757); totals from the merged tree. The rig's tree at f627ad856429. Retired echoes not re-banked: 123.
  de_dust2 33 (San Francisco): 1642 entries, 6098 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 42,837 children (seeds 3946180493); totals from the merged tree. The rig's tree at 2a7a421864b8.
  de_dust2 34 (Menlo Park): 1642 entries, 6098 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 15 run records, 203,516 children (seeds 6752, 6757, 6758, 6759); totals from the merged tree. The rig's tree at f627ad856429. Retired echoes not re-banked: 123.
  de_dust2 35 (Menlo Park): 1642 entries, 6098 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 21 run records, 272,276 children (seeds 6760, 6761); totals from the merged tree. The rig's tree at af9016be3f85.
  de_dust2 34 (San Francisco): 1642 entries, 6098 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 6,938 children (seeds 4163867942); totals from the merged tree. The rig's tree at 5631f12cc698.
  de_dust2 36 (Menlo Park): 1642 entries, 6096 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 33 run records, 467,520 children (seeds 6760, 6761, 6762, 6763, 6764, 6765); totals from the merged tree. The rig's tree at af9016be3f85.
  de_dust2 35 (San Francisco): 1642 entries, 6096 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 5,434 children (seeds 4163867942); totals from the merged tree. The rig's tree at 5631f12cc698.
  de_dust2 37 (Menlo Park): 1674 entries, 7431 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 33 run records, 404,600 children (seeds 6761, 6762, 6766, 6767, 6768); totals from the merged tree. The rig's tree at af9016be3f85. Retired echoes not re-banked: 44.
  de_dust2 38 (Menlo Park): 1674 entries, 7431 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 32 run records, 425,391 children (seeds 6762, 6763, 6769, 6770, 6771, 6772); totals from the merged tree. The rig's tree at af9016be3f85. Retired echoes not re-banked: 44.
  de_dust2 39 (Menlo Park): 1674 entries, 7431 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 34 run records, 423,944 children (seeds 6763, 6764, 6772, 6773, 6774, 6775); totals from the merged tree. The rig's tree at af9016be3f85. Retired echoes not re-banked: 44.
  de_dust2 40 (Menlo Park): 1674 entries, 7431 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 24 run records, 310,107 children (seeds 6765, 6776, 6777, 6778); totals from the merged tree. The rig's tree at af9016be3f85. Retired echoes not re-banked: 44.
  de_dust2 36 (San Francisco): 1675 entries, 7433 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 26,139 children (seeds 4163867942); totals from the merged tree. The rig's tree at 5631f12cc698. Retired echoes not re-banked: 44.
  de_dust2 41 (Menlo Park): 1687 entries, 7473 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 30,632 children (seeds 6770); totals from the merged tree. The rig's tree at b1824506d6af. Crash records replayed at main's head: race_board: 0 promoted, 1 redundant (fixed, reaching nothing new), 0 still crash.
  de_dust2 37 (San Francisco): 1687 entries, 7473 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,091 children (seeds 3209445712); totals from the merged tree. The rig's tree at 0aeb095481f0.
  de_dust2 42 (Menlo Park): 1693 entries, 7484 arcs, 17 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 157,285 children (seeds 6770, 6771, 6772); totals from the merged tree. The rig's tree at b1824506d6af. Crash records replayed at main's head: race_board: 0 promoted, 16 redundant (fixed, reaching nothing new), 1 still crash. Retired echoes not re-banked: 1.
  de_dust2 38 (San Francisco): 1693 entries, 7486 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 5,715 children (seeds 3209445712); totals from the merged tree. The rig's tree at 0aeb095481f0.
  de_dust2 43 (Menlo Park): 1695 entries, 7492 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 172,490 children (seeds 6772, 6773, 6774); totals from the merged tree. The rig's tree at b1824506d6af. Crash records replayed at main's head: race_board: 0 promoted, 2 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 17.
  de_dust2 39 (San Francisco): 1696 entries, 7492 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 34,387 children (seeds 3209445712, 3209445713); totals from the merged tree. The rig's tree at 0aeb095481f0.
  de_dust2 44 (Menlo Park): 1705 entries, 7652 arcs, 9 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 212,723 children (seeds 6774, 6775, 6776); totals from the merged tree. The rig's tree at b1824506d6af. Crash records replayed at main's head: race_board: 0 promoted, 8 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 19.
  de_dust2 40 (San Francisco): 1705 entries, 7652 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 6,277 children (seeds 3209445713); totals from the merged tree. The rig's tree at 0aeb095481f0.
  de_dust2 45 (Menlo Park): 1707 entries, 7655 arcs, 13 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 215,028 children (seeds 6776, 6777, 6778); totals from the merged tree. The rig's tree at b1824506d6af. Crash records replayed at main's head: race_board: 0 promoted, 10 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 27.
  de_dust2 41 (San Francisco): 1708 entries, 7655 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 43,087 children (seeds 3209445713); totals from the merged tree. The rig's tree at 0aeb095481f0.
  de_dust2 46 (Menlo Park): 1736 entries, 8399 arcs, 6 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 106,782 children (seeds 6778, 6779); totals from the merged tree. The rig's tree at b1824506d6af. Crash records replayed at main's head: race_board: 0 promoted, 6 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 37.
  de_dust2 42 (San Francisco): 1736 entries, 8399 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 7,799 children (seeds 3209445714); totals from the merged tree. The rig's tree at 0aeb095481f0.
  de_dust2 47 (Menlo Park): 1742 entries, 8421 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 45,854 children (seeds 6780); totals from the merged tree. The rig's tree at e015c5cb82f9.
  de_dust2 43 (San Francisco): 1743 entries, 8421 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 45,630 children (seeds 3109135210); totals from the merged tree. The rig's tree at fcc638feeb98.
  de_dust2 48 (Menlo Park): 1745 entries, 8426 arcs, 1109 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 55,526 children (seeds 6780); totals from the merged tree. The rig's tree at e015c5cb82f9.
  de_dust2 44 (San Francisco): 1745 entries, 8426 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 3,898 children (seeds 3109135210); totals from the merged tree. The rig's tree at fcc638feeb98.
  de_dust2 49 (Menlo Park): 1765 entries, 8426 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 15 run records, 180,851 children (seeds 6790); totals from the merged tree. The rig's tree at ea016cf9da11.
  de_dust2 45 (San Francisco): 1765 entries, 8426 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 6,559 children (seeds 3109135210, 3109135211); totals from the merged tree. The rig's tree at fcc638feeb98.
  de_dust2 50 (Menlo Park): 1775 entries, 8495 arcs, 5 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 31 run records, 342,206 children (seeds 6790, 6791); totals from the merged tree. The rig's tree at ea016cf9da11. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 5 still crash.
  de_dust2 46 (San Francisco): 1775 entries, 8495 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 47,475 children (seeds 3109135211); totals from the merged tree. The rig's tree at fcc638feeb98.
  de_dust2 51 (Menlo Park): 1779 entries, 8500 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 31 run records, 339,242 children (seeds 6791, 6792); totals from the merged tree. The rig's tree at ea016cf9da11.
  de_dust2 47 (San Francisco): 1779 entries, 8500 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,071 children (seeds 3109135211); totals from the merged tree. The rig's tree at fcc638feeb98.
  de_dust2 52 (Menlo Park): 1783 entries, 8506 arcs, 2 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 26 run records, 356,086 children (seeds 6792, 6793); totals from the merged tree. The rig's tree at ea016cf9da11. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 7 still crash.
  de_dust2 48 (San Francisco): 1782 entries, 8505 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 45,939 children (seeds 3109135212); totals from the merged tree. The rig's tree at fcc638feeb98.
  de_dust2 53 (Menlo Park): 1787 entries, 8512 arcs, 8 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 25 run records, 312,951 children (seeds 6793, 6794); totals from the merged tree. The rig's tree at ea016cf9da11. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 11 still crash.
  de_dust2 49 (San Francisco): 1787 entries, 8512 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 8,123 children (seeds 2535682444); totals from the merged tree. The rig's tree at e4b2d689147d.
  de_dust2 54 (Menlo Park): 1790 entries, 8512 arcs, 9 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 29 run records, 384,600 children (seeds 6794, 6795); totals from the merged tree. The rig's tree at ea016cf9da11. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 17 still crash.
  de_dust2 55 (Menlo Park): 1790 entries, 8512 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 51,227 children (seeds 6795); totals from the merged tree. The rig's tree at ea016cf9da11.
  de_dust2 50 (San Francisco): 1791 entries, 8511 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 46,067 children (seeds 2535682444); totals from the merged tree. The rig's tree at e4b2d689147d.
  de_dust2 56 (Menlo Park): 1791 entries, 8511 arcs, 2 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 19 run records, 198,173 children (seeds 6800); totals from the merged tree. The rig's tree at f8af092350f5. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 18 still crash.
  de_dust2 51 (San Francisco): 1791 entries, 8511 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,061 children (seeds 2535682445); totals from the merged tree. The rig's tree at e4b2d689147d.
  de_dust2 57 (Menlo Park): 1794 entries, 8509 arcs, 2 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 29 run records, 358,776 children (seeds 6800, 6801); totals from the merged tree. The rig's tree at f8af092350f5. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 19 still crash.
  de_dust2 52 (San Francisco): 1794 entries, 8508 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 6,591 children (seeds 2535682445); totals from the merged tree. The rig's tree at e4b2d689147d.
  de_dust2 58 (Menlo Park): 1797 entries, 8509 arcs, 5 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 31 run records, 420,952 children (seeds 6801, 6802, 6803); totals from the merged tree. The rig's tree at f8af092350f5. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 23 still crash.
  de_dust2 53 (San Francisco): 1795 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 47,529 children (seeds 2535682445, 2535682446); totals from the merged tree. The rig's tree at e4b2d689147d.
  de_dust2 59 (Menlo Park): 1799 entries, 8509 arcs, 7 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 25 run records, 310,770 children (seeds 6802, 6803, 6804); totals from the merged tree. The rig's tree at f8af092350f5. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 27 still crash.
  de_dust2 54 (San Francisco): 1799 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,038 children (seeds 2535682446); totals from the merged tree. The rig's tree at e4b2d689147d.
  de_dust2 55 (San Francisco): 1802 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 43,606 children (seeds 2476418272); totals from the merged tree. The rig's tree at a1ca2a3e5d5f.
  de_dust2 60 (Menlo Park): 1804 entries, 8509 arcs, 4 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 26 run records, 352,306 children (seeds 6803, 6804, 6805); totals from the merged tree. The rig's tree at f8af092350f5. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 28 still crash.
  de_dust2 61 (Menlo Park): 1804 entries, 8509 arcs, 3 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 21 run records, 283,621 children (seeds 6804, 6805, 6806); totals from the merged tree. The rig's tree at f8af092350f5.
  de_dust2 56 (San Francisco): 1804 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,111 children (seeds 2476418272); totals from the merged tree. The rig's tree at a1ca2a3e5d5f.
  de_dust2 62 (Menlo Park): 1804 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 43,577 children (seeds 6810); totals from the merged tree. The rig's tree at d4f54ddebd9b.
  de_dust2 57 (San Francisco): 1804 entries, 8508 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 6,579 children (seeds 2476418272); totals from the merged tree. The rig's tree at a1ca2a3e5d5f.
  de_dust2 63 (Menlo Park): 1808 entries, 8509 arcs, 5 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 26 run records, 306,071 children (seeds 6810, 6811); totals from the merged tree. The rig's tree at d4f54ddebd9b. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 31 still crash.
  de_dust2 58 (San Francisco): 1806 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 47,721 children (seeds 2476418273); totals from the merged tree. The rig's tree at a1ca2a3e5d5f.
  de_dust2 64 (Menlo Park): 1806 entries, 8509 arcs, 7 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 27 run records, 313,355 children (seeds 6810, 6811, 6812); totals from the merged tree. The rig's tree at d4f54ddebd9b. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 33 still crash.
  de_dust2 59 (San Francisco): 1806 entries, 8508 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 2,590 children (seeds 2476418273); totals from the merged tree. The rig's tree at a1ca2a3e5d5f.
  de_dust2 65 (Menlo Park): 1811 entries, 8509 arcs, 4 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 29 run records, 359,525 children (seeds 6811, 6812, 6813); totals from the merged tree. The rig's tree at d4f54ddebd9b. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 34 still crash.
  de_dust2 60 (San Francisco): 1809 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 47,939 children (seeds 2476418273, 2476418274); totals from the merged tree. The rig's tree at a1ca2a3e5d5f.
  de_dust2 66 (Menlo Park): 1811 entries, 8509 arcs, 11 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 30 run records, 388,613 children (seeds 6812, 6813, 6814); totals from the merged tree. The rig's tree at d4f54ddebd9b. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 40 still crash.
  de_dust2 61 (San Francisco): 1811 entries, 8511 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,348 children (seeds 2476418274); totals from the merged tree. The rig's tree at a1ca2a3e5d5f. Crash records replayed at main's head: v2_mail: 0 promoted, 0 redundant (fixed, reaching nothing new), 1 still crash.
  de_dust2 67 (Menlo Park): 1815 entries, 8509 arcs, 4 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 24 run records, 295,482 children (seeds 6813, 6814, 6815); totals from the merged tree. The rig's tree at d4f54ddebd9b. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 44 still crash.
  de_dust2 62 (San Francisco): 1815 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,450 children (seeds 81385342); totals from the merged tree. The rig's tree at 4cb60c163ba4.
  de_dust2 68 (Menlo Park): 1816 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 209,336 children (seeds 6814, 6815); totals from the merged tree. The rig's tree at d4f54ddebd9b.
  de_dust2 69 (Menlo Park): 1817 entries, 8509 arcs, 7 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 140,472 children (seeds 6820); totals from the merged tree. The rig's tree at 5259f07aa837. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 48 still crash.
  de_dust2 63 (San Francisco): 1817 entries, 8508 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 45,358 children (seeds 81385342); totals from the merged tree. The rig's tree at 4cb60c163ba4.
  de_dust2 70 (Menlo Park): 1821 entries, 8511 arcs, 4 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 20 run records, 257,396 children (seeds 6820, 6821); totals from the merged tree. The rig's tree at 5259f07aa837. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 49 still crash; v2_mail: 0 promoted, 0 redundant (fixed, reaching nothing new), 2 still crash.
  de_dust2 71 (Menlo Park): 1822 entries, 8509 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 22 run records, 220,919 children (seeds 6821, 6822); totals from the merged tree. The rig's tree at 5259f07aa837.
  de_dust2 72 (Menlo Park): 1823 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 16 run records, 222,354 children (seeds 6821, 6822, 6823); totals from the merged tree. The rig's tree at 5259f07aa837.
  de_dust2 73 (Menlo Park): 1824 entries, 8509 arcs, 5 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 23 run records, 210,078 children (seeds 6822, 6823, 6824); totals from the merged tree. The rig's tree at 5259f07aa837. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 51 still crash.
  de_dust2 64 (San Francisco): 1824 entries, 8511 arcs, 5 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 26,404 children (seeds 81385342); totals from the merged tree. The rig's tree at 4cb60c163ba4. Crash records replayed at main's head: v2_mail: 0 promoted, 0 redundant (fixed, reaching nothing new), 5 still crash.
  de_dust2 74 (Menlo Park): 1826 entries, 8511 arcs, 3 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 15 run records, 202,772 children (seeds 6822, 6823, 6824, 6825); totals from the merged tree. The rig's tree at 5259f07aa837. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 53 still crash.
  de_dust2 65 (San Francisco): 1826 entries, 8511 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 3,998 children (seeds 3025030253); totals from the merged tree. The rig's tree at c3baa6841734.
  de_dust2 75 (Menlo Park): 1827 entries, 8509 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 48,254 children (seeds 6823, 6825); totals from the merged tree. The rig's tree at 5259f07aa837.
  de_dust2 76 (Menlo Park): 1827 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 17 run records, 149,377 children (seeds 6830); totals from the merged tree. The rig's tree at 32200f930dbd.
  de_dust2 66 (San Francisco): 1828 entries, 8508 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 45,927 children (seeds 3025030253); totals from the merged tree. The rig's tree at c3baa6841734.
  de_dust2 77 (Menlo Park): 1830 entries, 8508 arcs, 3 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 16 run records, 198,252 children (seeds 6830, 6831); totals from the merged tree. The rig's tree at 32200f930dbd. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 54 still crash.
  de_dust2 78 (Menlo Park): 1831 entries, 8511 arcs, 6 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 22 run records, 192,835 children (seeds 6830, 6831, 6832); totals from the merged tree. The rig's tree at 32200f930dbd. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 55 still crash; v2_mail: 0 promoted, 0 redundant (fixed, reaching nothing new), 6 still crash.
  de_dust2 79 (Menlo Park): 1833 entries, 8511 arcs, 2 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 20 run records, 230,307 children (seeds 6831, 6832, 6833); totals from the merged tree. The rig's tree at 32200f930dbd. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 56 still crash.
  de_dust2 80 (Menlo Park): 1834 entries, 8511 arcs, 3 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 85,629 children (seeds 6832, 6833, 6834); totals from the merged tree. The rig's tree at 32200f930dbd.
  de_dust2 81 (Menlo Park): 1834 entries, 8511 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at 32200f930dbd.
  de_dust2 82 (Menlo Park): 1834 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 72,925 children (seeds 6840); totals from the merged tree. The rig's tree at b1cbf72c37e3.
  de_dust2 67 (San Francisco): 1834 entries, 8511 arcs, 9 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 33,369 children (seeds 3025030253); totals from the merged tree. The rig's tree at c3baa6841734. Crash records replayed at main's head: v2_mail: 0 promoted, 0 redundant (fixed, reaching nothing new), 13 still crash.
  de_dust2 83 (Menlo Park): 1836 entries, 8511 arcs, 5 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 23 run records, 226,636 children (seeds 6840, 6841); totals from the merged tree. The rig's tree at b1cbf72c37e3. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 58 still crash.
  de_dust2 68 (San Francisco): 1836 entries, 8511 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 43,459 children (seeds 3341526490); totals from the merged tree. The rig's tree at 56b3a1f94780.
  de_dust2 84 (Menlo Park): 1837 entries, 8509 arcs, 5 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 147,900 children (seeds 6840, 6841, 6842); totals from the merged tree. The rig's tree at b1cbf72c37e3. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 59 still crash.
  de_dust2 69 (San Francisco): 1837 entries, 8508 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 5,364 children (seeds 3341526490); totals from the merged tree. The rig's tree at 56b3a1f94780.
  de_dust2 85 (Menlo Park): 1839 entries, 8509 arcs, 2 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 28 run records, 269,192 children (seeds 6841, 6842, 6843); totals from the merged tree. The rig's tree at b1cbf72c37e3. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 60 still crash.
  de_dust2 86 (Menlo Park): 1841 entries, 8509 arcs, 4 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 156,208 children (seeds 6842, 6843, 6844); totals from the merged tree. The rig's tree at b1cbf72c37e3. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 62 still crash.
  de_dust2 87 (Menlo Park): 1842 entries, 8509 arcs, 8 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 26 run records, 253,794 children (seeds 6842, 6843, 6844, 6845); totals from the merged tree. The rig's tree at b1cbf72c37e3. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 64 still crash.
  de_dust2 88 (Menlo Park): 1842 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at 2ed4db116dd0.
  de_dust2 89 (Menlo Park): 1844 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 124,523 children (seeds 6850); totals from the merged tree. The rig's tree at 2ed4db116dd0.
  de_dust2 90 (Menlo Park): 1846 entries, 8509 arcs, 6 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 25 run records, 221,177 children (seeds 6850, 6851); totals from the merged tree. The rig's tree at 2ed4db116dd0. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 65 still crash.
  de_dust2 91 (Menlo Park): 1848 entries, 8509 arcs, 2 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 18 run records, 227,887 children (seeds 6851, 6852); totals from the merged tree. The rig's tree at 2ed4db116dd0. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 66 still crash.
  de_dust2 70 (San Francisco): 1848 entries, 8511 arcs, 6 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 40,533 children (seeds 3341526490); totals from the merged tree. The rig's tree at 56b3a1f94780. Crash records replayed at main's head: v2_mail: 0 promoted, 0 redundant (fixed, reaching nothing new), 16 still crash.
  de_dust2 92 (Menlo Park): 1849 entries, 8511 arcs, 4 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 102,375 children (seeds 6851, 6852, 6853); totals from the merged tree. The rig's tree at 2ed4db116dd0. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 67 still crash.
  de_dust2 71 (San Francisco): 1850 entries, 8510 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 45,247 children (seeds 812712501); totals from the merged tree. The rig's tree at d9edba2d342f.
  de_dust2 93 (Menlo Park): 1850 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 27 run records, 260,059 children (seeds 6852, 6853); totals from the merged tree. The rig's tree at 2ed4db116dd0.
  de_dust2 94 (Menlo Park): 1852 entries, 8509 arcs, 5 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 147,366 children (seeds 6853, 6854); totals from the merged tree. The rig's tree at 2ed4db116dd0. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 68 still crash.
  de_dust2 72 (San Francisco): 1852 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 3,651 children (seeds 812712501); totals from the merged tree. The rig's tree at d9edba2d342f.
  de_dust2 95 (Menlo Park): 1853 entries, 8509 arcs, 4 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 22 run records, 168,057 children (seeds 6860); totals from the merged tree. The rig's tree at 691d6b2cc8dd. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 69 still crash.
  de_dust2 96 (Menlo Park): 1856 entries, 8509 arcs, 3 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 27 run records, 279,545 children (seeds 6860, 6861); totals from the merged tree. The rig's tree at 691d6b2cc8dd. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 70 still crash.
  de_dust2 97 (Menlo Park): 1857 entries, 8509 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 156,627 children (seeds 6861, 6862); totals from the merged tree. The rig's tree at 691d6b2cc8dd.
  de_dust2 73 (San Francisco): 1857 entries, 8510 arcs, 3 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 26,364 children (seeds 812712501, 812712502); totals from the merged tree. The rig's tree at d9edba2d342f. Crash records replayed at main's head: v2_mail: 0 promoted, 0 redundant (fixed, reaching nothing new), 19 still crash.
  de_dust2 98 (Menlo Park): 1858 entries, 8510 arcs, 2 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 22 run records, 206,544 children (seeds 6861, 6862, 6863); totals from the merged tree. The rig's tree at 691d6b2cc8dd. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 71 still crash.
  de_dust2 74 (San Francisco): 1859 entries, 8510 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 47,038 children (seeds 1981159109); totals from the merged tree. The rig's tree at 6800f2d1d88e.
  de_dust2 99 (Menlo Park): 1860 entries, 8508 arcs, 5 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 22 run records, 190,804 children (seeds 8120); totals from the merged tree. The rig's tree at 65e96c8a326d. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 72 still crash.
  de_dust2 100 (Menlo Park): 1861 entries, 8509 arcs, 3 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 28 run records, 284,955 children (seeds 8120, 8121, 8122); totals from the merged tree. The rig's tree at 65e96c8a326d.
  de_dust2 75 (San Francisco): 1861 entries, 8511 arcs, 5 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 33,133 children (seeds 1981159109); totals from the merged tree. The rig's tree at 6800f2d1d88e. Crash records replayed at main's head: v2_mail: 0 promoted, 0 redundant (fixed, reaching nothing new), 23 still crash.
  de_dust2 101 (Menlo Park): 1864 entries, 8511 arcs, 5 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 28 run records, 360,939 children (seeds 8121, 8122, 8123); totals from the merged tree. The rig's tree at 65e96c8a326d.
  de_dust2 76 (San Francisco): 1864 entries, 8510 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 2,108 children (seeds 2926728196); totals from the merged tree. The rig's tree at cc7dd6bf3740.
  de_dust2 102 (Menlo Park): 1866 entries, 8508 arcs, 3 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 31 run records, 291,191 children (seeds 8122, 8123, 8124, 8125); totals from the merged tree. The rig's tree at 65e96c8a326d.
  de_dust2 77 (San Francisco): 1865 entries, 8508 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 47,144 children (seeds 2926728196); totals from the merged tree. The rig's tree at cc7dd6bf3740.
  de_dust2 103 (Menlo Park): 1866 entries, 8509 arcs, 6 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 27 run records, 294,179 children (seeds 8123, 8125, 8126); totals from the merged tree. The rig's tree at 65e96c8a326d. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 74 still crash.
  de_dust2 104 (Menlo Park): 1869 entries, 8511 arcs, 4 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 22 run records, 285,037 children (seeds 8123, 8124, 8126, 8127); totals from the merged tree. The rig's tree at 65e96c8a326d. Crash records replayed at main's head: v2_mail: 0 promoted, 1 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 93.
  de_dust2 105 (Menlo Park): 1869 entries, 8511 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 45,429 children (seeds 8130); totals from the merged tree. The rig's tree at 4945ca7cfea6.
  de_dust2 106 (Menlo Park): 1873 entries, 8511 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 22 run records, 305,061 children (seeds 8130, 8131); totals from the merged tree. The rig's tree at 4945ca7cfea6.
  de_dust2 107 (Menlo Park): 1875 entries, 8509 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 25 run records, 286,383 children (seeds 8130, 8131, 8132); totals from the merged tree. The rig's tree at 4945ca7cfea6. Crash records replayed at main's head: race_stash: 0 promoted, 1 redundant (fixed, reaching nothing new), 0 still crash.
  de_dust2 108 (Menlo Park): 1876 entries, 8513 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 22 run records, 242,021 children (seeds 8131, 8132, 8133); totals from the merged tree. The rig's tree at 4945ca7cfea6. Retired echoes not re-banked: 1.
  de_dust2 78 (San Francisco): 1876 entries, 8515 arcs, 2 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 34,174 children (seeds 2926728196); totals from the merged tree. The rig's tree at cc7dd6bf3740. Crash records replayed at main's head: v2_mail: 0 promoted, 2 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 95.
  de_dust2 109 (Menlo Park): 1877 entries, 8515 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 109,733 children (seeds 8140); totals from the merged tree. The rig's tree at 8073e861ebb6.
  de_dust2 110 (Menlo Park): 1878 entries, 8513 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 28 run records, 374,594 children (seeds 8140, 8141); totals from the merged tree. The rig's tree at 8073e861ebb6.
  de_dust2 79 (San Francisco): 1879 entries, 8516 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 6,376 children (seeds 2725921021); totals from the merged tree. The rig's tree at 9c11910d9460.
  de_dust2 111 (Menlo Park): 1880 entries, 8514 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 18 run records, 256,929 children (seeds 8141, 8142); totals from the merged tree. The rig's tree at 8073e861ebb6.
  de_dust2 80 (San Francisco): 1879 entries, 8514 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 42,981 children (seeds 2725921021); totals from the merged tree. The rig's tree at 9c11910d9460.
  de_dust2 64 (Nuremberg): 1881 entries, 8522 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 39 run records, 448,683 children (seeds 2300917952, 2300917953); totals from the merged tree. The rig's tree at 2784a3ef5b39. Crash records replayed at main's head: dtls_session: 0 promoted, 0 redundant (fixed, reaching nothing new), 4 still crash; race_stash: 0 promoted, 1 redundant (fixed, reaching nothing new), 0 still crash.
  de_dust2 65 (Nuremberg): 1889 entries, 8528 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 35 run records, 396,233 children (seeds 2337708385, 2337708386); totals from the merged tree. The rig's tree at 53e1ff1c48aa.
  de_dust2 112 (Menlo Park): 1888 entries, 8527 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 27 run records, 344,950 children (seeds 8141, 8142, 8143); totals from the merged tree. The rig's tree at 8073e861ebb6.
  de_dust2 66 (Nuremberg): 1891 entries, 8528 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 29 run records, 381,929 children (seeds 3056089553); totals from the merged tree. The rig's tree at 0cc244660bf8.
  de_dust2 113 (Menlo Park): 1889 entries, 8513 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 24 run records, 273,532 children (seeds 8142, 8143, 8144); totals from the merged tree. The rig's tree at 8073e861ebb6.
  de_dust2 67 (Nuremberg): 1895 entries, 8525 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 31 run records, 430,991 children (seeds 604880620, 604880621); totals from the merged tree. The rig's tree at 1522d215ef64.
  de_dust2 114 (Menlo Park): 1892 entries, 8516 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 30 run records, 413,106 children (seeds 8143, 8144, 8145); totals from the merged tree. The rig's tree at 8073e861ebb6.
  de_dust2 115 (Menlo Park): 1892 entries, 8516 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at 80699a68eea8.
  de_dust2 68 (Nuremberg): 1897 entries, 8525 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 29 run records, 425,132 children (seeds 3257376728); totals from the merged tree. The rig's tree at 533536f92857. Retired echoes not re-banked: 4.
  de_dust2 116 (Menlo Park): 1898 entries, 8527 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 19 run records, 211,745 children (seeds 8150); totals from the merged tree. The rig's tree at 80699a68eea8. Retired echoes not re-banked: 4.
  de_dust2 81 (San Francisco): 1898 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 35,976 children (seeds 2725921021); totals from the merged tree. The rig's tree at 9c11910d9460.
  de_dust2 69 (Nuremberg): 1900 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 36 run records, 462,449 children (seeds 2154870080, 2154870081); totals from the merged tree. The rig's tree at 0baefa86a7ca.
  de_dust2 117 (Menlo Park): 1900 entries, 8520 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 28 run records, 385,385 children (seeds 8150, 8151); totals from the merged tree. The rig's tree at 80699a68eea8. Retired echoes not re-banked: 4.
  de_dust2 118 (Menlo Park): 1901 entries, 8520 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 22 run records, 302,956 children (seeds 8151, 8152); totals from the merged tree. The rig's tree at 80699a68eea8. Retired echoes not re-banked: 4.
  de_dust2 70 (Nuremberg): 1901 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 43 run records, 473,754 children (seeds 3781909011, 3781909012); totals from the merged tree. The rig's tree at ca1cdd94ea69.
  de_dust2 82 (San Francisco): 1901 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 3,782 children (seeds 860185100); totals from the merged tree. The rig's tree at 19b5001ff7dd.
  de_dust2 119 (Menlo Park): 1902 entries, 8521 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 24 run records, 329,944 children (seeds 8152, 8153); totals from the merged tree. The rig's tree at 80699a68eea8. Retired echoes not re-banked: 4.
  de_dust2 83 (San Francisco): 1901 entries, 8520 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 46,666 children (seeds 860185100); totals from the merged tree. The rig's tree at 19b5001ff7dd.
  de_dust2 71 (Nuremberg): 1906 entries, 8535 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 35 run records, 481,558 children (seeds 3641329595, 3641329596); totals from the merged tree. The rig's tree at d8037bb065f6.
  de_dust2 120 (Menlo Park): 1904 entries, 8524 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 27 run records, 331,549 children (seeds 8152, 8153, 8154, 8155); totals from the merged tree. The rig's tree at 80699a68eea8. Retired echoes not re-banked: 4.
  de_dust2 84 (San Francisco): 1904 entries, 8524 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,447 children (seeds 860185100); totals from the merged tree. The rig's tree at 19b5001ff7dd.
  de_dust2 72 (Nuremberg): 1903 entries, 8536 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 47 run records, 552,994 children (seeds 51211224, 51211225); totals from the merged tree. The rig's tree at b7caa9296b04. Crash records replayed at main's head: race_stash: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash.
  de_dust2 121 (Menlo Park): 1904 entries, 8520 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 24 run records, 281,119 children (seeds 8153, 8154, 8155, 8156); totals from the merged tree. The rig's tree at 80699a68eea8. Retired echoes not re-banked: 4.
  de_dust2 85 (San Francisco): 1904 entries, 8520 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 3,866 children (seeds 860185101); totals from the merged tree. The rig's tree at 19b5001ff7dd.
  de_dust2 73 (Nuremberg): 1912 entries, 8535 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 41 run records, 470,615 children (seeds 2215865637, 2215865638); totals from the merged tree. The rig's tree at 95e18d8c1e39. Crash records replayed at main's head: race_stash: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash.
  de_dust2 122 (Menlo Park): 1912 entries, 8534 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 1,084 children (seeds 8160); totals from the merged tree. The rig's tree at 7961b49cf700.
  de_dust2 86 (San Francisco): 1903 entries, 8535 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 46,417 children (seeds 860185101); totals from the merged tree. The rig's tree at 19b5001ff7dd.
  de_dust2 123 (Menlo Park): 1903 entries, 8530 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 22 run records, 315,521 children (seeds 8160, 8161); totals from the merged tree. The rig's tree at 7961b49cf700.
  de_dust2 124 (Menlo Park): 1913 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 23 run records, 300,278 children (seeds 8160, 8161, 8162); totals from the merged tree. The rig's tree at 7961b49cf700.
  de_dust2 87 (San Francisco): 1913 entries, 8524 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,444 children (seeds 860185101); totals from the merged tree. The rig's tree at 19b5001ff7dd.
  de_dust2 88 (San Francisco): 1913 entries, 8522 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 3,920 children (seeds 860185102); totals from the merged tree. The rig's tree at 19b5001ff7dd.
  de_dust2 89 (San Francisco): 1913 entries, 8521 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 2,688 children (seeds 4220048043); totals from the merged tree. The rig's tree at 9492e3bc9f72.
  de_dust2 125 (Menlo Park): 1915 entries, 8525 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 39 run records, 479,841 children (seeds 8161, 8162, 8163); totals from the merged tree. The rig's tree at 7961b49cf700.
  de_dust2 90 (San Francisco): 1915 entries, 8525 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,005 children (seeds 4220048043); totals from the merged tree. The rig's tree at 9492e3bc9f72.
  de_dust2 126 (Menlo Park): 1919 entries, 8525 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 15 run records, 188,745 children (seeds 8170); totals from the merged tree. The rig's tree at d45d550cb200.
  de_dust2 91 (San Francisco): 1919 entries, 8525 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 46,353 children (seeds 4220048043); totals from the merged tree. The rig's tree at 9492e3bc9f72.
  de_dust2 127 (Menlo Park): 1920 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 29 run records, 315,688 children (seeds 8170, 8171); totals from the merged tree. The rig's tree at d45d550cb200.
  de_dust2 92 (San Francisco): 1920 entries, 8525 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 2,499 children (seeds 4220048044); totals from the merged tree. The rig's tree at 9492e3bc9f72.
  de_dust2 128 (Menlo Park): 1921 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 22 run records, 289,199 children (seeds 8171, 8172); totals from the merged tree. The rig's tree at d45d550cb200.
  de_dust2 93 (San Francisco): 1920 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 46,969 children (seeds 4220048044); totals from the merged tree. The rig's tree at 9492e3bc9f72.
  de_dust2 129 (Menlo Park): 1922 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 28 run records, 339,899 children (seeds 8172, 8173, 8174); totals from the merged tree. The rig's tree at d45d550cb200.
  de_dust2 94 (San Francisco): 1922 entries, 8525 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 6,366 children (seeds 4220048044, 4220048045); totals from the merged tree. The rig's tree at 9492e3bc9f72.
  de_dust2 130 (Menlo Park): 1924 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 30 run records, 317,323 children (seeds 8172, 8173, 8174, 8175); totals from the merged tree. The rig's tree at d45d550cb200.
  de_dust2 95 (San Francisco): 1924 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 3,770 children (seeds 359251415); totals from the merged tree. The rig's tree at c6d412b58267.
  de_dust2 131 (Menlo Park): 1925 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 24 run records, 314,868 children (seeds 8173, 8174, 8175, 8176); totals from the merged tree. The rig's tree at d45d550cb200.
  de_dust2 132 (Menlo Park): 1925 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 25,558 children (seeds 8180); totals from the merged tree. The rig's tree at 397a16e08a8b.
  de_dust2 96 (San Francisco): 1925 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 46,642 children (seeds 359251415); totals from the merged tree. The rig's tree at c6d412b58267.
  de_dust2 133 (Menlo Park): 1925 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 27 run records, 291,623 children (seeds 8180, 8181); totals from the merged tree. The rig's tree at 397a16e08a8b.
  de_dust2 97 (San Francisco): 1925 entries, 8525 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 2,432 children (seeds 359251415); totals from the merged tree. The rig's tree at c6d412b58267.
  de_dust2 134 (Menlo Park): 1929 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 34 run records, 392,297 children (seeds 8180, 8181, 8182); totals from the merged tree. The rig's tree at 397a16e08a8b.
  de_dust2 98 (San Francisco): 1928 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 46,597 children (seeds 359251416); totals from the merged tree. The rig's tree at c6d412b58267.
  de_dust2 135 (Menlo Park): 1928 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 22,634 children (seeds 8190); totals from the merged tree. The rig's tree at 3884610f7113.
  de_dust2 99 (San Francisco): 1928 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 3,392 children (seeds 359251416); totals from the merged tree. The rig's tree at c6d412b58267.
  de_dust2 100 (San Francisco): 1928 entries, 8525 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 6,257 children (seeds 359251416, 359251417); totals from the merged tree. The rig's tree at c6d412b58267.
  de_dust2 74 (Nuremberg): 1941 entries, 8533 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 190 run records, 2,343,797 children (seeds 920116167, 920116168, 920116169, 920116170, 920116171, 920116172, 920116173); totals from the merged tree. The rig's tree at f8ef57abede4. Crash records replayed at main's head: race_stash: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash.
  de_dust2 75 (Nuremberg): 1941 entries, 8533 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at f8ef57abede4. Crash records replayed at main's head: race_stash: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash.
  de_dust2 136 (Menlo Park): 1937 entries, 8537 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 112 run records, 1,219,079 children (seeds 8190, 8191, 8192, 8193, 8194, 8195); totals from the merged tree. The rig's tree at 3884610f7113. Crash records replayed at main's head: queries: 0 slow finding(s) now fast (retired), 1 still slow.
  de_dust2 137 (Menlo Park): 1950 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 21 run records, 273,098 children (seeds 8200); totals from the merged tree. The rig's tree at 06489f782547.
  de_dust2 101 (San Francisco): 1950 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 103,605 children (seeds 2620075663, 2620075664); totals from the merged tree. The rig's tree at b780fcc01912.
  de_dust2 102 (San Francisco): 1942 entries, 8526 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 47,233 children (seeds 2620075665); totals from the merged tree. The rig's tree at b780fcc01912.
  de_dust2 76 (Nuremberg): 1950 entries, 8544 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 150 run records, 2,523,551 children (seeds 2641050581, 2641050582, 2641050583, 2641050584, 2641050585); totals from the merged tree. The rig's tree at f1f14bb0e678. Crash records replayed at main's head: race_stash: 0 promoted, 0 redundant (fixed, reaching nothing new), 1 still crash.
  de_dust2 138 (Menlo Park): 1951 entries, 8545 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 100 run records, 1,224,519 children (seeds 8200, 8201, 8202, 8203, 8204); totals from the merged tree. The rig's tree at 06489f782547.
  de_aztec 77 (Nuremberg): 1955 entries, 8546 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 212,618 children (seeds 2747339245); totals from the merged tree. The rig's tree at 9a1cb3ec2cb2.
  de_aztec 139 (Menlo Park): 1955 entries, 8537 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 59,024 children (seeds 8210); totals from the merged tree. The rig's tree at d44404405c4d.
  de_aztec 140 (Menlo Park): 1967 entries, 8535 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 17 run records, 210,278 children (seeds 8220); totals from the merged tree. The rig's tree at 16932e63c7de.
  de_aztec 103 (San Francisco): 1960 entries, 8534 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 106,078 children (seeds 4276030709, 4276030710); totals from the merged tree. The rig's tree at a6e79d37a496.
  de_aztec 104 (San Francisco): 1960 entries, 8534 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 7,821 children (seeds 4276030710, 4276030711); totals from the merged tree. The rig's tree at a6e79d37a496.
  de_aztec 78 (Nuremberg): 1975 entries, 8545 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 171 run records, 2,455,102 children (seeds 2384125014, 2384125015, 2384125016, 2384125017, 2384125018, 2384125019); totals from the merged tree. The rig's tree at 2613ca06dc93. Retired echoes not re-banked: 2.
  de_aztec 141 (Menlo Park): 1972 entries, 8534 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 122 run records, 1,523,395 children (seeds 8220, 8221, 8222, 8223, 8224, 8225); totals from the merged tree. The rig's tree at 16932e63c7de. Retired echoes not re-banked: 2.
  de_aztec 79 (Nuremberg): 1972 entries, 8541 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 51,479 children (seeds 2535928192); totals from the merged tree. The rig's tree at 2fe00b8ae0d7.
  de_aztec 142 (Menlo Park): 1982 entries, 8535 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 587,021 children (seeds 8230); totals from the merged tree. The rig's tree at d51a6c663141.
  de_aztec 105 (San Francisco): 1982 entries, 8534 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 104,042 children (seeds 575095382, 575095383); totals from the merged tree. The rig's tree at fb61298a04e6. Retired echoes not re-banked: 2.
  de_aztec 106 (San Francisco): 1982 entries, 8534 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 6,572 children (seeds 575095383, 575095384); totals from the merged tree. The rig's tree at fb61298a04e6. Retired echoes not re-banked: 2.
  de_aztec 143 (Menlo Park): 1984 entries, 8535 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 54 run records, 1,639,176 children (seeds 8230, 8231, 8232); totals from the merged tree. The rig's tree at d51a6c663141.
  de_aztec 80 (Nuremberg): 1988 entries, 8540 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 49 run records, 2,574,302 children (seeds 3804803887, 3804803888); totals from the merged tree. The rig's tree at 4691c4fa01c7. Crash records replayed at main's head: race_stash: 0 promoted, 0 redundant (fixed, reaching nothing new), 1 still crash.
  de_aztec 81 (Nuremberg): 1988 entries, 8549 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 252,839 children (seeds 364948701); totals from the merged tree. The rig's tree at 58f8195a51b4.
  de_aztec 144 (Menlo Park): 1991 entries, 8544 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 19 run records, 522,159 children (seeds 8240); totals from the merged tree. The rig's tree at e88167eca563.
  de_aztec 107 (San Francisco): 1989 entries, 8544 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 487,637 children (seeds 360086645); totals from the merged tree. The rig's tree at d6feaf04f4a1.
  de_aztec 145 (Menlo Park): 1993 entries, 8538 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 54 run records, 1,489,397 children (seeds 8240, 8241, 8242, 8243); totals from the merged tree. The rig's tree at e88167eca563.
  de_aztec 82 (Nuremberg): 1999 entries, 8536 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 70 run records, 2,715,212 children (seeds 3541138749, 3541138750, 3541138751); totals from the merged tree. The rig's tree at 5b5c58f1cc6e.
  de_aztec 83 (Nuremberg): 1999 entries, 8538 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 9 run records, 271,691 children (seeds 4008475495); totals from the merged tree. The rig's tree at baacc6d1b932.
  de_aztec 146 (Menlo Park): 2002 entries, 8538 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 26 run records, 529,275 children (seeds 8250, 8251); totals from the merged tree. The rig's tree at 20bdac30195e.
  de_aztec 108 (San Francisco): 2002 entries, 8538 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 11,542 children (seeds 3304872694); totals from the merged tree. The rig's tree at 475ed66dfe52.
  de_aztec 109 (San Francisco): 1999 entries, 8538 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 272,860 children (seeds 3304872694); totals from the merged tree. The rig's tree at 475ed66dfe52.
  de_aztec 147 (Menlo Park): 2004 entries, 8539 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 51 run records, 1,870,309 children (seeds 8250, 8251, 8252, 8253); totals from the merged tree. The rig's tree at 20bdac30195e.
  de_aztec 84 (Nuremberg): 2011 entries, 8556 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 82 run records, 3,052,009 children (seeds 890992164, 890992165, 890992166); totals from the merged tree. The rig's tree at f63b5464a7db.
  de_aztec 85 (Nuremberg): 2011 entries, 8555 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 12 run records, 283,019 children (seeds 2318933556); totals from the merged tree. The rig's tree at 3ad0fa8b4544.
  de_aztec 86 (Nuremberg): 2011 entries, 8555 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 8,692 children (seeds 2318933556); totals from the merged tree. The rig's tree at 3ad0fa8b4544.
  de_aztec 110 (San Francisco): 2012 entries, 8555 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 265,296 children (seeds 3361240282); totals from the merged tree. The rig's tree at 86c2e029369f.
  de_aztec 148 (Menlo Park): 2012 entries, 8544 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 40 run records, 505,094 children (seeds 8260, 8261); totals from the merged tree. The rig's tree at a6edd6d416f9.
  de_aztec 149 (Menlo Park): 2016 entries, 8544 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 42 run records, 952,113 children (seeds 8260, 8261, 8262, 8263); totals from the merged tree. The rig's tree at a6edd6d416f9.
  de_aztec 111 (San Francisco): 2018 entries, 8544 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 257,047 children (seeds 1840865854); totals from the merged tree. The rig's tree at a1a6bcc2774f.
  de_aztec 150 (Menlo Park): 2018 entries, 8543 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 43 run records, 593,384 children (seeds 8270, 8271); totals from the merged tree. The rig's tree at acf342064c89.
  de_aztec 112 (San Francisco): 2018 entries, 8542 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 2,672 children (seeds 1400321342); totals from the merged tree. The rig's tree at f64af9cccfe8.
  de_aztec 151 (Menlo Park): 2025 entries, 8544 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 45 run records, 842,259 children (seeds 8270, 8271, 8272, 8273); totals from the merged tree. The rig's tree at acf342064c89.
  de_aztec 152 (Menlo Park): 2027 entries, 8544 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 30 run records, 742,911 children (seeds 8280, 8281); totals from the merged tree. The rig's tree at f260b054326a.
  de_aztec 113 (San Francisco): 2023 entries, 8544 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 298,587 children (seeds 1400321342); totals from the merged tree. The rig's tree at f64af9cccfe8. Crash records replayed at main's head: board_mail: 0 promoted, 0 redundant (fixed, reaching nothing new), 1 still crash.
  de_aztec 153 (Menlo Park): 2028 entries, 8544 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 169,530 children (seeds 8290); totals from the merged tree. The rig's tree at bf375e61d790.
  de_aztec 114 (San Francisco): 2028 entries, 8543 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 2,426 children (seeds 2278271144); totals from the merged tree. The rig's tree at 248935c93885.
  de_aztec 154 (Menlo Park): 2032 entries, 8544 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 73 run records, 1,225,175 children (seeds 8290, 8291, 8292, 8293); totals from the merged tree. The rig's tree at bf375e61d790. Crash records replayed at main's head: race_stash: 0 promoted, 0 redundant (fixed, reaching nothing new), 2 still crash.
  de_aztec 115 (San Francisco): 2030 entries, 8544 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 123,260 children (seeds 2278271144); totals from the merged tree. The rig's tree at 248935c93885. Crash records replayed at main's head: board_mail: 0 promoted, 0 redundant (fixed, reaching nothing new), 2 still crash.
  de_aztec 87 (Nuremberg): 2030 entries, 8545 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 157,336 children (seeds 884717864); totals from the merged tree. The rig's tree at ac36708fc509.
  de_aztec 155 (Menlo Park): 2035 entries, 8545 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 22 run records, 248,241 children (seeds 8300); totals from the merged tree. The rig's tree at 0cc59994908a.
  de_aztec 116 (San Francisco): 2035 entries, 8544 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 2,386 children (seeds 3027971849); totals from the merged tree. The rig's tree at 2694d0bf5919.
  de_aztec 156 (Menlo Park): 2038 entries, 8544 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 67 run records, 843,979 children (seeds 8300, 8301, 8302, 8303); totals from the merged tree. The rig's tree at 0cc59994908a.
  de_aztec 117 (San Francisco): 2036 entries, 8544 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 95,186 children (seeds 3027971849); totals from the merged tree. The rig's tree at 2694d0bf5919.
  de_aztec 157 (Menlo Park): 2036 entries, 8544 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 121,452 children (seeds 8310); totals from the merged tree. The rig's tree at 5e8acb9ddc76.
  de_aztec 118 (San Francisco): 2036 entries, 8543 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 10,323 children (seeds 1433200369); totals from the merged tree. The rig's tree at 7cad374a3fcb.
  de_aztec 158 (Menlo Park): 2041 entries, 8545 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 26 run records, 573,121 children (seeds 8320, 8321); totals from the merged tree. The rig's tree at 28d5057cc566.
  de_aztec 119 (San Francisco): 2041 entries, 8545 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 284,800 children (seeds 1433200369); totals from the merged tree. The rig's tree at 7cad374a3fcb.
  de_aztec 159 (Menlo Park): 2047 entries, 8551 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 83 run records, 1,112,133 children (seeds 8320, 8321, 8322, 8323, 8324); totals from the merged tree. The rig's tree at 28d5057cc566. Crash records replayed at main's head: cloud: 1 slow finding(s) now fast (retired), 0 still slow; race_state: 1 slow finding(s) now fast (retired), 0 still slow.
  de_aztec 88 (Nuremberg): 2047 entries, 8550 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 80,743 children (seeds 4084150181); totals from the merged tree. The rig's tree at 03cbbaaa15a5.
  de_aztec 160 (Menlo Park): 2047 entries, 8551 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 23 run records, 624,700 children (seeds 8330); totals from the merged tree. The rig's tree at 03cbbaaa15a5. Retired echoes not re-banked: 2.
  de_aztec 120 (San Francisco): 2047 entries, 8551 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 10,775 children (seeds 3251446597); totals from the merged tree. The rig's tree at f8c89c220075.
  de_aztec 121 (San Francisco): 2045 entries, 8551 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 349,225 children (seeds 3251446597); totals from the merged tree. The rig's tree at f8c89c220075.
  de_aztec 161 (Menlo Park): 2054 entries, 8555 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 86 run records, 1,632,661 children (seeds 8330, 8331, 8332, 8333, 8334); totals from the merged tree. The rig's tree at 03cbbaaa15a5. Retired echoes not re-banked: 2.
  de_aztec 162 (Menlo Park): 2054 entries, 8555 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 42,893 children (seeds 8340); totals from the merged tree. The rig's tree at 047e37f11816. Retired echoes not re-banked: 2.
  de_aztec 163 (Menlo Park): 2056 entries, 8555 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 16 run records, 252,993 children (seeds 8350); totals from the merged tree. The rig's tree at 40aaa78e36d5. Retired echoes not re-banked: 2.
  de_aztec 122 (San Francisco): 2056 entries, 8555 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 11,593 children (seeds 3624008876); totals from the merged tree. The rig's tree at 3b8b04ac64fd.
  de_aztec 123 (San Francisco): 2052 entries, 8555 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 308,505 children (seeds 3624008876); totals from the merged tree. The rig's tree at 3b8b04ac64fd.
  de_aztec 164 (Menlo Park): 2062 entries, 8563 arcs, 5 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 86 run records, 1,588,373 children (seeds 8350, 8351, 8352, 8353, 8354); totals from the merged tree. The rig's tree at 40aaa78e36d5. Crash records replayed at main's head: race_stash: 1 promoted, 4 redundant (fixed, reaching nothing new), 2 still crash; race_state: 1 slow finding(s) now fast (retired), 0 still slow. Retired echoes not re-banked: 2.
  de_aztec 165 (Menlo Park): 2064 entries, 8563 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 26 run records, 437,663 children (seeds 8360, 8361); totals from the merged tree. The rig's tree at 6a416fb34426. Retired echoes not re-banked: 3.
  de_aztec 124 (San Francisco): 2064 entries, 8563 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 12,110 children (seeds 2980539678); totals from the merged tree. The rig's tree at d5187c1f7433.
  de_aztec 125 (San Francisco): 2060 entries, 8563 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 296,305 children (seeds 2980539678); totals from the merged tree. The rig's tree at d5187c1f7433.
  de_aztec 166 (Menlo Park): 2070 entries, 8563 arcs, 99 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 79 run records, 1,429,432 children (seeds 8360, 8361, 8362, 8363, 8364); totals from the merged tree. The rig's tree at 6a416fb34426. Crash records replayed at main's head: race_stash: 1 promoted, 90 redundant (fixed, reaching nothing new), 7 still crash. Retired echoes not re-banked: 3.
  de_aztec 89 (Nuremberg): 2073 entries, 8559 arcs, 29 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 21 run records, 313,415 children (seeds 1920907603); totals from the merged tree. The rig's tree at ba0b62effed0. Crash records replayed at main's head: race_stash: 1 promoted, 29 redundant (fixed, reaching nothing new), 3 still crash.
  de_aztec 167 (Menlo Park): 2075 entries, 8559 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 32 run records, 278,246 children (seeds 8370, 8371); totals from the merged tree. The rig's tree at ba0b62effed0. Retired echoes not re-banked: 9.
  de_aztec 126 (San Francisco): 2075 entries, 8559 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 11,509 children (seeds 2383578624); totals from the merged tree. The rig's tree at dd2221c44524. Retired echoes not re-banked: 1.
  de_aztec 127 (San Francisco): 2072 entries, 8559 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 301,276 children (seeds 2383578624); totals from the merged tree. The rig's tree at dd2221c44524. Retired echoes not re-banked: 1.
  de_aztec 168 (Menlo Park): 2072 entries, 8561 arcs, 155 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 36 run records, 591,637 children (seeds 8370, 8371, 8372); totals from the merged tree. The rig's tree at ba0b62effed0. Crash records replayed at main's head: race_stash: 2 promoted, 113 redundant (fixed, reaching nothing new), 12 still crash. Retired echoes not re-banked: 9.
  de_aztec 90 (Nuremberg): 2078 entries, 8560 arcs, 36 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 20 run records, 206,339 children (seeds 552720691); totals from the merged tree. The rig's tree at 2d25f8ee44cc. Crash records replayed at main's head: race_stash: 0 promoted, 44 redundant (fixed, reaching nothing new), 3 still crash.
  de_aztec 169 (Menlo Park): 2085 entries, 8563 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 51 run records, 477,052 children (seeds 8380, 8381, 8382); totals from the merged tree. The rig's tree at 2d25f8ee44cc. Retired echoes not re-banked: 14.
  de_aztec 128 (San Francisco): 2085 entries, 8563 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 11,660 children (seeds 2825502518); totals from the merged tree. The rig's tree at c3ba0566b775. Retired echoes not re-banked: 3.
  de_aztec 129 (San Francisco): 2083 entries, 8563 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 313,357 children (seeds 2825502518); totals from the merged tree. The rig's tree at c3ba0566b775. Retired echoes not re-banked: 3.
  de_aztec 170 (Menlo Park): 2088 entries, 8566 arcs, 208 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 47 run records, 623,107 children (seeds 8380, 8381, 8382, 8383, 8384); totals from the merged tree. The rig's tree at 2d25f8ee44cc. Crash records replayed at main's head: race_stash: 0 promoted, 180 redundant (fixed, reaching nothing new), 7 still crash. Retired echoes not re-banked: 14.
  de_aztec 91 (Nuremberg): 2090 entries, 8574 arcs, 64 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 21 run records, 145,710 children (seeds 3465005741); totals from the merged tree. The rig's tree at 875b799815d4. Crash records replayed at main's head: race_stash: 1 promoted, 59 redundant (fixed, reaching nothing new), 6 still crash.
  de_aztec 171 (Menlo Park): 2094 entries, 8566 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 59 run records, 506,898 children (seeds 8390, 8391, 8392); totals from the merged tree. The rig's tree at 875b799815d4. Retired echoes not re-banked: 9.
  de_aztec 130 (San Francisco): 2094 entries, 8566 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 11,045 children (seeds 3154866669); totals from the merged tree. The rig's tree at b2faeaffa411. Retired echoes not re-banked: 3.
  de_aztec 131 (San Francisco): 2091 entries, 8566 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 303,819 children (seeds 3154866669); totals from the merged tree. The rig's tree at b2faeaffa411. Retired echoes not re-banked: 3.
  de_aztec 172 (Menlo Park): 2097 entries, 8565 arcs, 161 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 27 run records, 557,764 children (seeds 8390, 8392, 8393); totals from the merged tree. The rig's tree at 875b799815d4. Crash records replayed at main's head: race_stash: 1 promoted, 150 redundant (fixed, reaching nothing new), 4 still crash. Retired echoes not re-banked: 11.
  de_aztec 173 (Menlo Park): 2101 entries, 8566 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 67 run records, 1,133,948 children (seeds 8400, 8401, 8402); totals from the merged tree. The rig's tree at eba232da1b82. Retired echoes not re-banked: 3.
  de_aztec 132 (San Francisco): 2101 entries, 8566 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 12,086 children (seeds 1889855083); totals from the merged tree. The rig's tree at 9316aa652333. Retired echoes not re-banked: 6.
  de_aztec 133 (San Francisco): 2097 entries, 8566 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 320,764 children (seeds 1889855083); totals from the merged tree. The rig's tree at 9316aa652333. Retired echoes not re-banked: 6.
  de_aztec 174 (Menlo Park): 2106 entries, 8566 arcs, 178 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 41 run records, 998,197 children (seeds 8400, 8401, 8403, 8404); totals from the merged tree. The rig's tree at eba232da1b82. Crash records replayed at main's head: race_stash: 1 promoted, 167 redundant (fixed, reaching nothing new), 6 still crash. Retired echoes not re-banked: 3.
  de_aztec 175 (Menlo Park): 2112 entries, 8566 arcs, 242 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 42 run records, 1,031,243 children (seeds 8410, 8411); totals from the merged tree. The rig's tree at 9bc535164c94. Crash records replayed at main's head: race_stash: 1 promoted, 209 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 11.
  de_aztec 176 (Menlo Park): 2113 entries, 8569 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 15 run records, 366,187 children (seeds 8420); totals from the merged tree. The rig's tree at d1e1eb2f6cc9. Retired echoes not re-banked: 3.
  de_aztec 134 (San Francisco): 2110 entries, 8569 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 348,421 children (seeds 3239475660); totals from the merged tree. The rig's tree at 70c81f9a3467. Retired echoes not re-banked: 6.
  de_aztec 135 (San Francisco): 2111 entries, 8569 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 11,689 children (seeds 3347237301); totals from the merged tree. The rig's tree at f0418cb85dbe.
  de_aztec 177 (Menlo Park): 2121 entries, 8582 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 127 run records, 3,382,435 children (seeds 8420, 8421, 8430, 8440, 8441, 8442, 8443, 8444); totals from the merged tree. The rig's tree at d1e1eb2f6cc9. Retired echoes not re-banked: 3.
  de_aztec 178 (Menlo Park): 2126 entries, 8582 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 108 run records, 2,845,910 children (seeds 8443, 8444, 8445, 8450, 8451, 8452, 8453, 8454); totals from the merged tree. The rig's tree at d1e1eb2f6cc9. Retired echoes not re-banked: 3.
  de_aztec 179 (Menlo Park): 2132 entries, 8589 arcs, 8601 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 42 run records, 1,818,095 children (seeds 8460, 8461, 8470, 8471); totals from the merged tree. The rig's tree at 7d925eff6665. Crash records replayed at main's head: race_state: 0 promoted, 6230 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 136 (San Francisco): 2132 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 3,483 children (seeds 916023379); totals from the merged tree. The rig's tree at 7d925eff6665.
  de_aztec 180 (Menlo Park): 2138 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 94 run records, 2,175,117 children (seeds 8480, 8481, 8482, 8483, 8484); totals from the merged tree. The rig's tree at 636260663503. Retired echoes not re-banked: 3.
  de_aztec 137 (San Francisco): 2138 entries, 8588 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 8,333 children (seeds 2153493685); totals from the merged tree. The rig's tree at 93561825d770.
  de_aztec 181 (Menlo Park): 2138 entries, 8597 arcs, 44289 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 27 run records, 1,404,070 children (seeds 8490, 8500); totals from the merged tree. The rig's tree at 1dfa4e9ed12a. Crash records replayed at main's head: race_state: 0 promoted, 25612 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 182 (Menlo Park): 2145 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 133 run records, 3,760,492 children (seeds 8501, 8510, 8511, 8520, 8521, 8522, 8523); totals from the merged tree. The rig's tree at 1dfa4e9ed12a. Retired echoes not re-banked: 25615.
  de_aztec 138 (San Francisco): 2145 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 3,464 children (seeds 2707141557); totals from the merged tree. The rig's tree at cf591bb4146f.
  de_aztec 183 (Menlo Park): 2149 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 76 run records, 1,736,777 children (seeds 8530, 8531, 8532, 8533); totals from the merged tree. The rig's tree at bb25a899009e. Retired echoes not re-banked: 3.
  de_aztec 139 (San Francisco): 2149 entries, 8588 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 806 children (seeds 3676637202); totals from the merged tree. The rig's tree at 032bca7c1eaf.
  de_aztec 184 (Menlo Park): 2154 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 98 run records, 2,208,448 children (seeds 8530, 8533, 8540, 8541, 8542, 8543); totals from the merged tree. The rig's tree at bb25a899009e. Retired echoes not re-banked: 3.
  de_aztec 185 (Menlo Park): 2159 entries, 8589 arcs, 704 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 98 run records, 2,135,107 children (seeds 8550, 8551, 8552, 8553, 8554); totals from the merged tree. The rig's tree at 33469fd2aa0d. Crash records replayed at main's head: inbox: 0 promoted, 573 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 140 (San Francisco): 2159 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 8,164 children (seeds 4164235057); totals from the merged tree. The rig's tree at 5f2b92f8c8af.
  de_aztec 186 (Menlo Park): 2164 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 102 run records, 2,354,458 children (seeds 8560, 8561, 8562, 8563, 8564); totals from the merged tree. The rig's tree at 8562ff52309c. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 141 (San Francisco): 2164 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 3,356 children (seeds 374093378); totals from the merged tree. The rig's tree at a1da6ca2afa3.
  de_aztec 1 (Germany): 2165 entries, 8588 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 7,876 children (seeds 20020); totals from the merged tree. The rig's tree at a1da6ca2afa3.
  de_aztec 187 (Menlo Park): 2168 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 84 run records, 1,984,596 children (seeds 8570, 8571, 8580, 8581, 8582); totals from the merged tree. The rig's tree at a1da6ca2afa3. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 142 (San Francisco): 2168 entries, 8588 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 8,031 children (seeds 2052806365); totals from the merged tree. The rig's tree at 8174b51f07ae.
  de_aztec 188 (Menlo Park): 2172 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 115 run records, 2,503,710 children (seeds 8581, 8582, 8583, 8584, 8590, 8591, 8592); totals from the merged tree. The rig's tree at a1da6ca2afa3. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 2 (Germany): 2175 entries, 8591 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 21 run records, 902,952 children (seeds 20050, 20051, 20052, 20053, 20054, 20055, 20056); totals from the merged tree. The rig's tree at 8174b51f07ae. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 1 still crash.
  de_aztec 143 (San Francisco): 2175 entries, 8591 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,373 children (seeds 1570786737); totals from the merged tree. The rig's tree at b15a56f06a66. Retired echoes not re-banked: 1.
  de_aztec 3 (Germany): 2179 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 37,043 children (seeds 20074, 20180); totals from the merged tree. The rig's tree at 37c20dbde1ad.
  de_aztec 189 (Menlo Park): 2180 entries, 8597 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 95 run records, 2,093,089 children (seeds 8600, 8601, 8602, 8603); totals from the merged tree. The rig's tree at a1da6ca2afa3. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 190 (Menlo Park): 2182 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 112 run records, 2,291,862 children (seeds 8601, 8603, 8604, 8610, 8611, 8612, 8613, 8614); totals from the merged tree. The rig's tree at a1da6ca2afa3. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 4 (Germany): 2182 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 76,283 children (seeds 20190); totals from the merged tree. The rig's tree at 50858574bf67.
  de_aztec 191 (Menlo Park): 2182 entries, 8589 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 43,787 children (seeds 8620); totals from the merged tree. The rig's tree at 755c3090d25e. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 192 (Menlo Park): 2194 entries, 8597 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 90 run records, 2,081,132 children (seeds 8620, 8621, 8622, 8623); totals from the merged tree. The rig's tree at 755c3090d25e. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 5 (Germany): 2194 entries, 8600 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 197,790 children (seeds 20200); totals from the merged tree. The rig's tree at 3b1c9227057f.
  de_aztec 144 (San Francisco): 2194 entries, 8600 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 6,590 children (seeds 1842514054); totals from the merged tree. The rig's tree at 3b1c9227057f.
  de_aztec 193 (Menlo Park): 2194 entries, 8596 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 161,070 children (seeds 8630); totals from the merged tree. The rig's tree at 58773b8f987c. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 145 (San Francisco): 2194 entries, 8596 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,267 children (seeds 57422567); totals from the merged tree. The rig's tree at 94a687955ddd.
  de_aztec 6 (Germany): 2195 entries, 8595 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 140,443 children (seeds 20210); totals from the merged tree. The rig's tree at 8f234ddb97a9.
  de_aztec 194 (Menlo Park): 2200 entries, 8598 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 91 run records, 1,883,490 children (seeds 8630, 8631, 8632, 8633, 8640); totals from the merged tree. The rig's tree at 58773b8f987c. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 146 (San Francisco): 2200 entries, 8598 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 4,412 children (seeds 2666589074); totals from the merged tree. The rig's tree at 2c180480a9db.
  de_aztec 7 (Germany): 2202 entries, 8604 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 51,711 children (seeds 20220, 20343, 20357); totals from the merged tree. The rig's tree at 5fc1c0d43b3a.
  de_aztec 195 (Menlo Park): 2203 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 103 run records, 1,841,282 children (seeds 8640, 8641, 8642, 8643, 8650, 8651); totals from the merged tree. The rig's tree at 58773b8f987c. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 196 (Menlo Park): 2207 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 97 run records, 2,122,683 children (seeds 8650, 8651, 8652, 8653, 8654, 8660, 8661); totals from the merged tree. The rig's tree at 58773b8f987c. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 197 (Menlo Park): 2207 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at c15ee7d39310. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 198 (Menlo Park): 2215 entries, 8599 arcs, 269 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 92 run records, 2,071,084 children (seeds 8670, 8671, 8672, 8673, 8674); totals from the merged tree. The rig's tree at c15ee7d39310. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash; race_state: 0 promoted, 264 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 8 (Germany): 2215 entries, 8598 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 21 run records, 625,050 children (seeds 20340, 20359, 20463, 20464, 20465, 20466, 20470, 20481, 20482, 20576, 20577, 20594, 20595); totals from the merged tree. The rig's tree at 8e708073f23d.
  de_aztec 199 (Menlo Park): 2215 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 351,623 children (seeds 8680); totals from the merged tree. The rig's tree at 9a3c9da2db2f. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 147 (San Francisco): 2215 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 3,597 children (seeds 2860163462); totals from the merged tree. The rig's tree at 1b07e3b56e66.
  de_aztec 9 (Germany): 2215 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 38,849 children (seeds 20360); totals from the merged tree. The rig's tree at 1b07e3b56e66.
  de_aztec 200 (Menlo Park): 2216 entries, 8599 arcs, 2528 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 38 run records, 1,367,569 children (seeds 8680, 8681, 8690); totals from the merged tree. The rig's tree at 9a3c9da2db2f. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash; race_board: 0 promoted, 2206 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 10 (Germany): 2219 entries, 8607 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 317,963 children (seeds 20370, 20451); totals from the merged tree. The rig's tree at 29e64f77dc6b.
  de_aztec 201 (Menlo Park): 2222 entries, 8606 arcs, 3334 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 71 run records, 1,140,886 children (seeds 8690, 8700, 8701, 8702); totals from the merged tree. The rig's tree at 9a3c9da2db2f. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash; race_state: 0 promoted, 2743 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 2209.
  de_aztec 202 (Menlo Park): 2223 entries, 8604 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 122,600 children (seeds 8700, 8703); totals from the merged tree. The rig's tree at 9a3c9da2db2f. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 4952.
  de_aztec 203 (Menlo Park): 2226 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 65 run records, 933,976 children (seeds 8710, 8711, 8712); totals from the merged tree. The rig's tree at 34bad5dc2d2f. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 148 (San Francisco): 2226 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 5,670 children (seeds 1284804715); totals from the merged tree. The rig's tree at 8fc8ce353bf3.
  de_aztec 11 (Germany): 2228 entries, 8604 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 496,052 children (seeds 20380, 20479, 20567, 20568); totals from the merged tree. The rig's tree at 8fc8ce353bf3.
  de_aztec 204 (Menlo Park): 2228 entries, 8604 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at 0f2356fb1eb5. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 205 (Menlo Park): 2233 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 118 run records, 1,919,853 children (seeds 8720, 8721, 8722, 8723, 8724, 8725); totals from the merged tree. The rig's tree at 0f2356fb1eb5. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 12 (Germany): 2233 entries, 8597 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 247,626 children (seeds 20390, 20498, 20499, 20500, 20510, 20511); totals from the merged tree. The rig's tree at 3599402366e4.
  de_aztec 206 (Menlo Park): 2234 entries, 8597 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 77,490 children (seeds 8730); totals from the merged tree. The rig's tree at de83009e8730. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 149 (San Francisco): 2234 entries, 8596 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 6,310 children (seeds 3932609711); totals from the merged tree. The rig's tree at 38cb0e689393.
  de_aztec 13 (Germany): 2234 entries, 8606 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 4,578 children (seeds 20410); totals from the merged tree. The rig's tree at 38cb0e689393.
  de_aztec 207 (Menlo Park): 2240 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 115 run records, 2,198,722 children (seeds 8730, 8731, 8732, 8733, 8734, 8740); totals from the merged tree. The rig's tree at de83009e8730. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 14 (Germany): 2241 entries, 8605 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 291,775 children (seeds 20420, 20490); totals from the merged tree. The rig's tree at 3413ca30eb1b.
  de_aztec 208 (Menlo Park): 2245 entries, 8604 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 96 run records, 1,856,976 children (seeds 8740, 8741, 8742, 8750, 8751, 8752); totals from the merged tree. The rig's tree at de83009e8730. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 15 (Germany): 2245 entries, 8603 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 155,393 children (seeds 20430, 20512, 20513); totals from the merged tree. The rig's tree at 9696ed3e5507. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 1 still crash.
  de_aztec 209 (Menlo Park): 2249 entries, 8597 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 106 run records, 2,357,693 children (seeds 8750, 8751, 8752, 8753, 8754, 8760, 8761, 8762); totals from the merged tree. The rig's tree at de83009e8730. Crash records replayed at main's head: inbox: 0 promoted, 1 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 16 (Germany): 2252 entries, 8608 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 450,016 children (seeds 20440, 20451, 20452, 20453, 20454); totals from the merged tree. The rig's tree at ffa5a76c3001.
  de_aztec 210 (Menlo Park): 2257 entries, 8604 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 104 run records, 2,491,854 children (seeds 8760, 8761, 8762, 8763, 8764, 8770, 8771, 8780, 8781); totals from the merged tree. The rig's tree at de83009e8730. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 17 (Germany): 2259 entries, 8607 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 15 run records, 468,757 children (seeds 20450, 20451, 20452, 20453, 20454, 20455); totals from the merged tree. The rig's tree at 084d956c3905.
  de_aztec 211 (Menlo Park): 2258 entries, 8601 arcs, 15948 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 79 run records, 1,804,136 children (seeds 8781, 8782, 8790, 8791); totals from the merged tree. The rig's tree at de83009e8730. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash; race_board: 0 promoted, 10952 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 212 (Menlo Park): 2258 entries, 8601 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at d715f9ff07d2. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 10955.
  de_aztec 18 (Germany): 2259 entries, 8602 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 443,600 children (seeds 20460, 20462, 20469, 20470, 20471, 20534); totals from the merged tree. The rig's tree at 70d5bbc5fef0.
  de_aztec 213 (Menlo Park): 2267 entries, 8597 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 100 run records, 1,940,773 children (seeds 8800, 8801, 8802, 8803, 8804); totals from the merged tree. The rig's tree at d715f9ff07d2. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 214 (Menlo Park): 2271 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 102 run records, 1,623,445 children (seeds 8810, 8811, 8812, 8813, 8814); totals from the merged tree. The rig's tree at 4ad002813eca. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 19 (Germany): 2272 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 717,041 children (seeds 20470, 20472, 20473, 20550, 20551, 20553, 20554); totals from the merged tree. The rig's tree at e23375d4dd5b.
  de_aztec 215 (Menlo Park): 2272 entries, 8599 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 12,795 children (seeds 8820); totals from the merged tree. The rig's tree at 4ba82b769fab. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 20 (Germany): 2272 entries, 8615 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 15 run records, 375,876 children (seeds 20490, 20497, 20559, 20566, 20577, 20578, 20579, 20580); totals from the merged tree. The rig's tree at b0bf106a396b.
  de_aztec 216 (Menlo Park): 2274 entries, 8615 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 44 run records, 648,196 children (seeds 8820, 8821, 8822); totals from the merged tree. The rig's tree at 4ba82b769fab. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 217 (Menlo Park): 2274 entries, 8615 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at 4ba82b769fab. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 21 (Germany): 2274 entries, 8615 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 458,662 children (seeds 20500, 20501, 20590, 20603, 20707, 20708); totals from the merged tree. The rig's tree at b12c9223487b.
  de_aztec 218 (Menlo Park): 2274 entries, 8615 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at 4ba82b769fab. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 22 (Germany): 2278 entries, 8616 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 22 run records, 947,222 children (seeds 20510, 20600, 20601, 20602, 20603, 20604, 20605, 20606, 20607); totals from the merged tree. The rig's tree at b6c35896ef2c.
  de_aztec 23 (Germany): 2278 entries, 8616 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 36 run records, 1,723,097 children (seeds 20520, 20602, 20608, 20609, 20623, 20626, 20627, 20628, 20629, 20630, 20631, 20632, 20633, 20634, 20635, 20636, 20637, 20638, 20639, 20640); totals from the merged tree. The rig's tree at b6c35896ef2c.
  de_aztec 219 (Menlo Park): 2278 entries, 8616 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at 4ba82b769fab. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 24 (Germany): 2278 entries, 8616 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1 run records, 57,716 children (seeds 20540); totals from the merged tree. The rig's tree at 389b7582bb61.
  de_aztec 220 (Menlo Park): 2278 entries, 8616 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at 4ba82b769fab. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 221 (Menlo Park): 2278 entries, 8616 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 0 run records, 0 children (seeds none recorded); totals from the merged tree. The rig's tree at 4ba82b769fab. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 25 (Germany): 2278 entries, 8614 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 164,042 children (seeds 20550); totals from the merged tree. The rig's tree at 2bc1a23cce1f.
  de_aztec 26 (Germany): 2279 entries, 8613 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 36,700 children (seeds 20560); totals from the merged tree. The rig's tree at 9b635b98657a.
  de_aztec 27 (Germany): 2280 entries, 8657 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 8 run records, 255,894 children (seeds 20570, 20694); totals from the merged tree. The rig's tree at 1125788c8fef.
  de_aztec 28 (Germany): 2281 entries, 8661 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 12 run records, 309,069 children (seeds 20580, 20668, 20671, 20672); totals from the merged tree. The rig's tree at 8522fe1c2e4a.
  de_aztec 29 (Germany): 2281 entries, 8661 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 144,489 children (seeds 20600); totals from the merged tree. The rig's tree at 0fd838f7f3ef.
  de_aztec 30 (Germany): 2287 entries, 8671 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 89,531 children (seeds 20610, 20622); totals from the merged tree. The rig's tree at 074cbe080d9d.
  de_aztec 31 (Germany): 2289 entries, 8667 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 122,262 children (seeds 20630); totals from the merged tree. The rig's tree at f1e16fdb38d9.
  de_aztec 32 (Germany): 2290 entries, 8668 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 754,887 children (seeds 20640, 20641, 20643, 20644, 20645, 20657, 20721); totals from the merged tree. The rig's tree at 58e6146d1103.
  de_aztec 33 (Germany): 2290 entries, 8668 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 362,072 children (seeds 20650, 20776); totals from the merged tree. The rig's tree at 1a05ab1d4ac3.
  de_aztec 34 (Germany): 2291 entries, 8669 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 19 run records, 738,198 children (seeds 20660, 20663, 20741, 20742, 20743, 20744, 20754, 20755, 20756, 20757); totals from the merged tree. The rig's tree at 592dfc494f25.
  de_aztec 35 (Germany): 2291 entries, 8669 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 11 run records, 254,983 children (seeds 20670, 20683, 20782, 20783, 20784); totals from the merged tree. The rig's tree at 191137073f65.
  de_aztec 36 (Germany): 2291 entries, 8669 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 146 run records, 767,282 children (seeds 20680, 20681, 20682, 20688, 20689, 20690, 20691, 20692, 20693, 20694, 20695, 20702, 20703, 20704, 20705, 20706, 20707, 20708, 20709, 20710, 20711, 20712, 20713, 20714, 20715, 20716, 20717); totals from the merged tree. The rig's tree at 1cea26a1dece. Crash records replayed at main's head: inbox: 0 promoted, 0 redundant (fixed, reaching nothing new), 1 still crash.
  de_aztec 37 (Germany): 2291 entries, 8669 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 23 run records, 1,199,329 children (seeds 20690, 20807, 20808, 20809, 20810, 20811, 20812, 20814, 20815, 20816, 20817, 20819); totals from the merged tree. The rig's tree at d5b9d6414f54.
  de_aztec 38 (Germany): 2291 entries, 8669 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 25 run records, 821,158 children (seeds 20700, 20769, 20770, 20771, 20772, 20773, 20774, 20775, 20777, 20778, 20779, 20780, 20781); totals from the merged tree. The rig's tree at 8da63e7aff4a.
  de_aztec 39 (Germany): 2291 entries, 8669 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2 run records, 4,317 children (seeds 20720); totals from the merged tree. The rig's tree at a01b0316bbab.
  de_aztec 40 (Germany): 2292 entries, 8669 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 471,784 children (seeds 20830, 20843, 20913, 20914); totals from the merged tree. The rig's tree at 0ba32850900c. Retired echoes not re-banked: 1.
  de_aztec 41 (Germany): 2296 entries, 8669 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 13 run records, 339,906 children (seeds 20840, 20841, 20914, 20924, 20925, 20928, 21047); totals from the merged tree. The rig's tree at f4ec82604759.
  de_aztec 42 (Germany): 2296 entries, 8669 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 18 run records, 673,643 children (seeds 20850, 20872, 20873, 20874, 20875, 20876, 20947, 20948, 20949, 20950, 20951, 20954); totals from the merged tree. The rig's tree at cbf35f802029.
  de_aztec 43 (Germany): 2300 entries, 8674 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 17 run records, 558,631 children (seeds 20860, 20886, 20992, 20993, 20994, 21100, 21101, 21102, 21103); totals from the merged tree. The rig's tree at 2ac6e4a22c9a.
  de_aztec 44 (Germany): 2300 entries, 8674 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 26 run records, 1,035,536 children (seeds 20870, 21029, 21031, 21032, 21033, 21034, 21035, 21036, 21053, 21055, 21056, 21057, 21058, 21059, 21060); totals from the merged tree. The rig's tree at 42669441c378.
  de_aztec 45 (Germany): 2301 entries, 8674 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 23 run records, 1,294,290 children (seeds 20880, 20955, 21039, 21040, 21158, 21160, 21161, 21164, 21165, 21172, 21174, 21175, 21176, 21177, 21178); totals from the merged tree. The rig's tree at adebd231e28b.
  de_aztec 46 (Germany): 2301 entries, 8674 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 27,994 children (seeds 20900); totals from the merged tree. The rig's tree at 4c3b17c2e857.
  de_aztec 47 (Germany): 2301 entries, 8674 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 4,218 children (seeds 20910); totals from the merged tree. The rig's tree at 2e87d370b25e.
  de_aztec 48 (Germany): 2302 entries, 8674 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 5 run records, 57,190 children (seeds 20920); totals from the merged tree. The rig's tree at cd7c7b2e4f45.
  de_aztec 49 (Germany): 2303 entries, 8677 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 7 run records, 284,306 children (seeds 20930); totals from the merged tree. The rig's tree at ecfd201f0a9b.
  de_aztec 50 (Germany): 2303 entries, 8679 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 112,386 children (seeds 20940, 21045, 21046, 21047); totals from the merged tree. The rig's tree at 01eda0f115bb.
  de_aztec 51 (Germany): 2303 entries, 8701 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 17 run records, 585,077 children (seeds 20950, 20965, 20966, 21088, 21089, 21093, 21094, 21106, 21107); totals from the merged tree. The rig's tree at 773b3309451b.
  de_aztec 52 (Germany): 2306 entries, 8701 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 16 run records, 243,876 children (seeds 20960, 20961, 20962, 21071, 21072, 21156, 21170, 21171); totals from the merged tree. The rig's tree at 72737ab35e84.
  de_aztec 53 (Germany): 2307 entries, 8792 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 18 run records, 578,940 children (seeds 20970, 21101, 21103, 21104, 21105, 21106, 21107, 21108, 21110); totals from the merged tree. The rig's tree at bee4bff80c66.
  de_aztec 54 (Germany): 2308 entries, 8796 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10 run records, 336,072 children (seeds 21000, 21001, 21045, 21116, 21117); totals from the merged tree. The rig's tree at 42808bcd6af2.
  de_aztec 55 (Germany): 2309 entries, 8797 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 14 run records, 593,926 children (seeds 21010, 21094, 21106, 21109, 21110, 21117, 21199); totals from the merged tree. The rig's tree at 62915f7ecdc0.
  de_aztec 56 (Germany): 2311 entries, 8797 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 20 run records, 1,068,470 children (seeds 21020, 21067, 21144, 21146, 21147, 21148, 21149, 21150); totals from the merged tree. The rig's tree at 8bd07c368122.
  de_aztec 57 (Germany): 2312 entries, 8798 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 17 run records, 443,998 children (seeds 21030, 21155, 21156, 21157, 21158, 21167, 21168, 21169, 21170, 21171, 21261, 21262); totals from the merged tree. The rig's tree at 43081437ec14.
  de_aztec 58 (Germany): 2313 entries, 8798 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 30 run records, 755,047 children (seeds 21040, 21041, 21044, 21134, 21144, 21145, 21146, 21153, 21175, 21240, 21244, 21246, 21254, 21255, 21256, 21257, 21258, 21259, 21261, 21279); totals from the merged tree. The rig's tree at 951b574d2104.
  de_aztec 59 (Germany): 2313 entries, 8799 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3 run records, 174,844 children (seeds 21060); totals from the merged tree. The rig's tree at 887729db36c7.
  de_aztec 60 (Germany): 2313 entries, 8804 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4 run records, 7,392 children (seeds 21070); totals from the merged tree. The rig's tree at be3a0ba11558.
  de_aztec 61 (Germany): 2313 entries, 8804 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6 run records, 177,930 children (seeds 21080, 21083); totals from the merged tree. The rig's tree at b116ad9bb170.
  de_aztec 62 (Germany): 2317 entries, 8804 arcs, 4029 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 208 run records, 7,882,002 children (seeds 21090, 21100, 21110, 21120, 21130, 21131, 21135, 21136, 21137, 21142, 21144, 21146, 21147, 21148, 21149, 21164, 21166, 21176, 21177, 21200, 21210, 21211, 21215, 21218, 21221, 21222, 21223, 21225, 21229, 21230, 21231, 21232, 21233, 21234, 21235, 21236, 21237, 21238, 21239, 21240, 21241, 21242, 21243, 21244, 21245, 21247, 21248, 21252, 21253, 21255, 21261, 21262, 21263, 21276, 21277, 21279, 21300, 21301, 21302, 21306, 21329, 21356, 23680, 23681, 23682, 23692, 23693, 23694, 23695, 23698, 23699, 23754, 23755, 23756, 23757, 23758, 23759, 23760, 23761, 23762, 23763, 23764, 23765, 23766, 23767, 23768, 23769, 23770, 23771, 23772, 23773, 23774, 96478, 96479, 96480, 96483, 96484, 96486, 96487, 96491, 96493, 96494, 96499, 96503, 96509, 96510, 96511, 96515, 96517, 96518, 96524, 96525, 96527, 96531, 96533, 96534, 96535, 96539, 96541); totals from the merged tree. The rig's tree at 0c952488d841.
  de_aztec 63 (Germany): 2325 entries, 8805 arcs, 925 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 376 run records, 6,272,076 children (seeds 25250, 25253, 25260, 25262, 25271, 25272, 25273, 25274, 25275, 25276, 25277, 25280, 25282, 25284, 25285, 25286, 25288, 25289, 25290, 25291, 25292, 25293, 25294, 25295, 25297, 25298, 25299, 25300, 25301, 25302, 25303, 25304, 25305, 25306, 25307, 25308, 25309, 25310, 25311, 25312, 25313, 25314, 25315, 25316, 25317, 25318, 25319, 25321, 25324, 25327, 25328, 25329, 25330, 25331, 25332, 25333, 25334, 25336, 25338, 25339, 25340, 25341, 25342, 25343, 25344, 25348, 25349, 25350, 25358, 25359, 25376, 25379, 25381, 25382, 25386, 25391, 25392, 25395, 25396, 25398, 25399, 25400, 25401, 25402, 25404, 25405, 25416, 25420, 25421, 25423, 25424, 25425, 25426, 25441, 25442, 25443, 25445, 25468, 25475, 25485, 25487, 96756, 96757, 96759, 96760); totals from the merged tree. The rig's tree at ea94da5574fe.
  de_aztec 64 (Germany): 2400 entries, 9008 arcs, 52019 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3324 run records, 85,737,973 children (seeds 26400, 26410, 26411, 26420, 26423, 26424, 26430, 26431, 26436, 26438, 26439, 26440, 26445, 26446, 26447, 26448, 26449, 26450, 26451, 26452, 26453, 26454, 26455, 26456, 26457, 26458, 26459, 26460, 26461, 26462, 26463, 26466, 26467, 26468, 26469, 26470, 26471, 26472, 26473, 26475, 26477, 26479, 26481, 26482, 26483, 26484, 26485, 26486, 26488, 26489, 26491, 26492, 26494, 26495, 26496, 26499, 26500, 26501, 26502, 26503, 26504, 26505, 26506, 26510, 26511, 26512, 26513, 26514, 26515, 26516, 26517, 26518, 26519, 26520, 26521, 26522, 26523, 26525, 26527, 26529, 26530, 26531, 26532, 26544, 26545, 26546, 26548, 26552, 26553, 26555, 26556, 26557, 26558, 28910, 28930, 28933, 28937, 28940, 28941, 28942, 28943, 28944, 28945, 28946, 28947, 28948, 28952, 28953, 28956, 28957, 28958, 28959, 28960, 28961, 28962, 28965, 28966, 28967, 28968, 28970, 28971, 28972, 28973, 28974, 28975, 28976, 28977, 28978, 28979, 28982, 28983, 28984, 28985, 28986, 28997, 28998, 28999, 29000, 29002, 29003, 29005, 29006, 29068, 29069, 29070, 29071, 29072, 29380, 29382, 29383, 29387, 29388, 29389, 29390, 29391, 29392, 29393, 29394, 29395, 29396, 29397, 29398, 29399, 29400, 29401, 29402, 29403, 29404, 29405, 29406, 29407, 29408, 29409, 29410, 29411, 29412, 29413, 29416, 29417, 29418, 29419, 29420, 29421, 29422, 29481, 29482, 29483, 29484, 29500, 29501, 29502, 29503, 29507, 29509, 29517, 29520, 29521, 29522, 29523, 29528, 29529, 29543, 29680, 29684, 29685, 29686, 29687, 29688, 29689, 29690, 29691, 29692, 29693, 29694, 29697, 29698, 29699, 29700, 29701, 29702, 29703, 29704, 29705, 29706, 29707, 29708, 29709, 29710, 29711, 29712, 29713, 29714, 29715, 29716, 29717, 29718, 29719, 29720, 29721, 29723, 29724, 29725, 29726, 29727, 29728, 29729, 29730, 29731, 29732, 29733, 29734, 29735, 29737, 29738, 29748, 29757, 29763, 29765, 29769, 29779, 29782, 29789, 29792, 29809, 29813, 29815, 29817, 29818, 29819, 29821, 29823, 29832, 29837, 29840, 29848, 29849, 29854, 29855, 29857, 29860, 29861, 29862, 29869, 29870, 29871, 29875, 29877, 29882, 29883, 29884, 29885, 29886, 29896, 29897, 29899, 29909, 29910, 29921, 29927, 29931, 29940, 30020, 30022, 30026, 30030, 30031, 30032, 30033, 30034, 30037, 30039, 30040, 30044, 30045, 30046, 30047, 30048, 30049, 30050, 30059, 30062, 30068, 30071, 30072, 30073, 30074, 30075, 30078, 30083, 31370, 31374, 31375, 31380, 31390, 31399, 31400, 31401, 31406, 31407, 31409, 31410, 31418, 31419, 31420, 31421, 31422, 31423, 31424, 31425, 31427, 31428, 31429, 31430, 31431, 31432, 31433, 31434, 31435, 31436, 31437, 31438, 31439, 31440, 31441, 31442, 31443, 31444, 31446, 31447, 31448, 31449, 31451, 31452, 31453, 31454, 31455, 31456, 31457, 31458, 31459, 31460, 31461, 31462, 31463, 31464, 31465, 31466, 31467, 31468, 31469, 31470, 31471, 31472, 31473, 31474, 31477, 31479, 31480, 31481, 31482, 31483, 31485, 31486, 31487, 31488, 31489, 31490, 31491, 31492, 31493, 31494, 31495, 31496, 31497, 31498, 31500, 31501, 31504, 31506, 31507, 31508, 31509, 31510, 31511, 31512, 31513, 31514, 31515, 31516, 31517, 31518, 31519, 31520, 31521, 31522, 31523, 31524, 31525, 31526, 31527, 31528, 31529, 31530, 31531, 31532, 31533, 31534, 31535, 31536, 31537, 31538, 31539, 31540, 31541, 31542, 31543, 31544, 31545, 31546, 31548, 31549, 31550, 31551, 31552, 31553, 31555, 31562, 31564, 31566, 31567, 31568, 31574, 31575, 31577, 31581, 31582, 31583, 31584, 31590, 31596, 31598, 31599, 31600, 31601, 31603, 31604, 31609, 31611, 31613, 31614, 31615, 31617, 31618, 31619, 31620, 31625, 31626, 31627, 31628, 31629, 31631, 31632, 31635, 31638, 31639, 31643, 31644, 31645, 31646, 31647, 31650, 31651, 31652, 31655, 31820, 31830, 31831, 31835, 31836, 31837, 31840, 31844, 31850, 31851, 31852, 31853, 31854, 31855, 31856, 31857, 31858, 31859, 31860, 31861, 31862, 31863, 31864, 31865, 31866, 31867, 31868, 31869, 31870, 31871, 31872, 31873, 31874, 31875, 31876, 31877, 31878, 31879, 31880, 31881, 31882, 31883, 31884, 31886, 31887, 31888, 31889, 31890, 31891, 31892, 31893, 31894, 31895, 31896, 31897, 31898, 31899, 31900, 31901, 31902, 31903, 31904, 31905, 31906, 31907, 31908, 31909, 31910, 31911, 31912, 31913, 31914, 31915, 31916, 31917, 31918, 31919, 31920, 31921, 31922, 31923, 31924, 31925, 31926, 31929, 31930, 31931, 31932, 31935, 31937, 31938, 31939, 31940, 31942, 31943, 31947, 31948, 31949, 31950, 31951, 31952, 31953, 31954, 31956, 31957, 31958, 31959, 31960, 31961, 31962, 31963, 31964, 31965, 31966, 31968, 31969, 31970, 31971, 31972, 31973, 31974, 31975, 31976, 31977, 31978, 31979, 31980, 31981, 31982, 31983, 31984, 31985, 31986, 31987, 31988, 31989, 31990, 31991, 31992, 31993, 31994, 31995, 31996, 31997, 31998, 31999, 32000, 32001, 32002, 32003, 32004, 32005, 32006, 32007, 32008, 32009, 32010, 32011, 32012, 32013, 32015, 32016, 32017, 32018, 32019, 32020, 32021, 32022, 32023, 32024, 32025, 32026, 32027, 32028, 32029, 32030, 32031, 32032, 32033, 32034, 32035, 32036, 32037, 32038, 32039, 32040, 32041, 32042, 32043, 32044, 32045, 32046, 32047, 32048, 32049, 32050, 32051, 32052, 32053, 32054, 32055, 32056, 32058, 32059, 32060, 32061, 32062, 32063, 32064, 32065, 32066, 32067, 32068, 32069, 32070, 32071, 32072, 32073, 32074, 32075, 32076, 32077, 32079, 32081, 32082, 32084, 32085, 32086, 32087, 32089, 32091, 32092, 32094, 32096, 32097, 32098, 32099, 32101, 32107, 32108, 32109, 32111, 32112, 32113, 32114, 32116, 32117, 32120, 32122, 32123, 32124, 32126, 32127, 32128, 32129, 32130, 32132, 32135, 32136, 32138, 32139, 32140, 32141, 32142, 32143, 32144, 32145, 32146, 32148, 32151, 32154, 32155, 32156, 32157, 32158, 32159, 32161, 32163, 32165, 32166, 32167, 32168, 32169, 32170, 32173, 32174, 32175, 32189, 32194, 32199, 32201, 32204, 32207, 32211, 32221, 32224, 32230, 32232, 32240, 103814, 103815, 103816, 103817, 103821, 103823, 103825, 103829, 103830, 103832, 103837, 103839, 103841, 103845, 103847, 103848, 103853, 103854, 103856, 103861, 103862, 103864, 103869, 103870, 103871, 103876, 103878, 103879, 103884, 103885, 103886, 103892, 103894, 103895, 103896, 103900, 103902, 103903, 103910, 103911, 103912, 103916, 103917, 103918, 103919, 103925, 103926, 103928, 103933, 103935, 103936, 103940, 103941, 103944, 103947, 103950, 103951, 103956, 103964, 103965, 103968, 103972, 103973, 103975, 103979, 103980, 103982, 103983, 103988, 103989, 103990, 103996, 103997, 103999, 104004, 104005, 104006, 104011, 104012, 104014, 104019, 104021, 104023, 104028, 104029, 104030, 104036, 104037, 104038, 104039, 104043, 104045, 104047, 104052, 104054, 104055, 104059, 104060, 104061, 104062, 104067, 104069, 104070, 104075, 104076, 104077, 104078, 104083, 104084, 104085, 104089, 104091, 104092, 104098, 104099, 104101, 104105, 104106, 104108, 104113, 104115, 104116, 104121, 104122, 104123, 104125, 104129, 104132, 104133, 104138, 104139, 104140, 104141, 104145, 104146, 104147, 104154, 104155, 104156, 104157, 104161, 104162, 104163, 104164, 104169, 104170, 104172, 104176, 104178, 104179, 104184, 104186, 104187, 104192, 104193, 104196, 104200, 104201, 104202, 104208, 104210, 104211, 104217, 104218, 104219, 104224, 104227, 104228, 104304, 104310, 104314, 104320, 104324, 104329, 104382, 104402, 104543, 104584, 104605, 104644, 104653, 104673, 104689, 104698, 104703, 104714, 104864, 104865, 104868, 104869, 104872, 104873, 104876, 104877, 104880, 104881, 104884, 104885, 104888, 104889, 104891, 104892, 104895, 104896, 104899, 104900, 104903, 104904, 104906, 104907, 104910, 104911, 104914, 104915, 104918, 104919, 104922, 104923, 104924, 104925, 104927, 104928, 104931, 104932, 104935, 104936, 104939, 104940, 104942, 104943, 104945, 104946, 104948, 104949, 104952, 104953, 104954, 104955, 104958, 104959, 104962, 104963, 104966, 104967, 104991, 104992, 104995, 104996, 104997, 104998, 105001, 105002, 105005, 105006, 105009, 105010, 105012, 105013, 105016, 105017, 105020, 105021, 105024, 105025, 105028, 105029, 105032, 105033, 105036, 105037, 105040, 105041, 105044, 105045, 105048, 105049, 105050, 105051, 105054, 105055, 105058, 105059, 105062, 105063, 105067, 105070, 105071, 105074, 105075, 105078, 105079, 105081, 105082, 105085, 105086, 105089, 105092, 105093, 105095, 105096, 105099, 105100, 105103, 105104, 105107, 105108, 105111, 105112, 105115, 105116, 105119, 105120, 105123, 105124, 105131, 105132, 105135, 105136, 105138, 105139, 105142, 105143, 105146, 105147, 105150, 105151, 105153, 105154, 105157, 105158, 105161, 105162, 105165, 105166, 105169, 105170, 105173, 105174, 105177, 105178, 105182, 105183, 105186, 105187, 105190, 105191, 105194, 105195, 105199, 105200, 105201, 105204, 105205, 105208, 105209, 105212, 105213, 105216, 105217, 105224, 105225, 105227, 105228, 105231, 105232, 105235, 105236, 105244, 105245, 105248, 105249, 105252, 105253, 105256, 105257, 105260, 105261, 105263, 105264, 105267, 105268, 105271, 105272, 105275, 105276, 105279, 105280, 105283, 105284, 105287, 105288, 105291, 105292, 105295, 105296, 105299, 105300, 105303, 105304, 105308, 105309, 105312, 105313, 105316, 105317, 105320, 105321, 105324, 105325, 105327, 105328, 105331, 105332, 105335, 105336, 105339, 105340, 105342, 105343, 105346, 105347, 105350, 105351, 105354, 105355, 105358, 105359, 105362, 105363, 105366, 105367, 105369, 105370, 105371, 105372, 105375, 105376, 105379, 105380, 105383, 105384, 105387, 105388, 105390, 105391, 105394, 105395, 105398, 105399, 105402, 105403, 105406, 105407, 105410, 105411, 105414, 105415, 105418, 105419, 105422, 105423, 105426, 105427, 105430, 105431, 105432, 105433, 105436, 105437, 105440, 105441, 105444, 105445, 105448, 105449, 105452, 105453, 105456, 105457, 105460, 105461, 105464, 105465, 105468, 105469, 105470, 105471, 105473, 105474, 105477, 105478, 105481, 105482, 105487, 105489, 105490, 105493, 105494, 105497, 105498, 105501, 105502, 105505, 105506, 105509, 105510, 105513, 105514, 105516, 105517, 105520, 105521, 105524, 105525, 105528, 105529, 105532, 105533, 105536, 105537, 105540, 105541, 105544, 105545, 105548, 105549, 105551, 105552, 105555, 105556); totals from the merged tree. The rig's tree at a1944f39145e.
  de_aztec 65 (Germany): 2504 entries, 9053 arcs, 60919 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6162 run records, 126,687,498 children (seeds 32070, 32080, 32087, 32089, 32092, 32095, 32100, 32101, 32103, 32105, 32110, 32111, 32113, 32114, 32117, 32119, 32120, 32121, 32123, 32124, 32126, 32127, 32129, 32130, 32132, 32133, 32136, 32137, 32139, 32141, 32142, 32144, 32146, 32148, 32150, 32153, 32154, 32155, 32156, 32157, 32160, 32163, 32164, 32165, 32167, 32168, 32169, 32170, 32171, 32172, 32173, 32174, 32176, 32177, 32178, 32179, 32180, 32181, 32183, 32184, 32185, 32186, 32187, 32188, 32189, 32190, 32191, 32192, 32193, 32194, 32195, 32196, 32197, 32198, 32199, 32200, 32201, 32202, 32203, 32204, 32205, 32206, 32207, 32208, 32209, 32210, 32212, 32213, 32214, 32215, 32217, 32218, 32219, 32220, 32221, 32222, 32223, 32227, 32230, 32231, 32232, 32234, 32235, 32236, 32237, 32238, 32239, 32240, 32242, 32244, 32247, 32248, 32249, 32250, 32251, 32252, 32253, 32254, 32255, 32256, 32257, 32258, 32259, 32260, 32262, 32264, 32267, 32269, 32270, 32271, 32273, 32274, 32275, 32278, 32279, 32281, 32282, 32283, 32284, 32287, 32288, 32289, 32290, 32291, 32292, 32294, 32295, 32296, 32297, 32298, 32300, 32301, 32302, 32303, 32304, 32305, 32306, 32307, 32308, 32309, 32310, 32311, 32312, 32313, 32314, 32316, 32317, 32318, 32319, 32320, 32321, 32322, 32323, 32324, 32326, 32327, 32328, 32329, 32330, 32331, 32332, 32333, 32334, 32335, 32336, 32337, 32338, 32339, 32340, 32341, 32342, 32343, 32344, 32345, 32346, 32347, 32348, 32349, 32350, 32351, 32352, 32353, 32354, 32355, 32356, 32357, 32358, 32359, 32360, 32361, 32362, 32363, 32364, 32365, 32366, 32367, 32368, 32369, 32370, 32371, 32372, 32373, 32374, 32375, 32376, 32377, 32378, 32379, 32380, 32381, 32382, 32383, 32384, 32385, 32386, 32387, 32388, 32390, 32391, 32393, 32394, 32396, 32397, 32399, 32400, 32402, 32403, 32404, 32405, 32406, 32407, 32408, 32409, 32410, 32411, 32412, 32414, 32415, 32416, 32417, 32418, 32419, 32420, 32421, 32422, 32425, 32426, 32427, 32428, 32430, 32431, 32432, 32433, 32434, 32437, 32439, 32440, 32441, 32442, 32443, 32444, 32446, 32447, 32448, 32449, 32450, 32452, 32453, 32454, 32455, 32456, 32458, 32459, 32460, 32461, 32463, 32464, 32465, 32466, 32467, 32468, 32469, 32470, 32471, 32472, 32473, 32474, 32475, 32476, 32477, 32478, 32479, 32480, 32481, 32482, 32483, 32484, 32485, 32486, 32487, 32488, 32490, 32491, 32492, 32493, 32494, 32495, 32496, 32498, 32499, 32500, 32502, 32503, 32504, 32507, 32510, 32512, 32513, 32514, 32515, 32516, 32517, 32518, 32519, 32520, 32521, 32522, 32523, 32524, 32525, 32526, 32527, 32528, 32529, 32530, 32531, 32532, 32533, 32534, 32535, 32536, 32537, 32538, 32539, 32540, 32541, 32542, 32543, 32544, 32545, 32546, 32547, 32548, 32549, 32550, 32551, 32552, 32553, 32554, 32555, 32556, 32557, 32558, 32559, 32560, 32561, 32562, 32563, 32564, 32565, 32566, 32567, 32568, 32569, 32570, 32571, 32572, 32573, 32574, 32575, 32576, 32577, 32578, 32579, 32580, 32581, 32582, 32583, 32584, 32585, 32586, 32587, 32588, 32589, 32590, 32591, 32592, 32593, 32594, 32595, 32596, 32597, 32598, 32599, 32600, 32601, 32602, 32603, 32604, 32605, 32606, 32607, 32608, 32609, 32610, 32611, 32612, 32613, 32614, 32615, 32616, 32617, 32618, 32619, 32620, 32621, 32622, 32623, 32624, 32625, 32626, 32627, 32628, 32629, 32630, 32631, 32632, 32633, 32634, 32635, 32636, 32637, 32638, 32639, 32640, 32641, 32642, 32643, 32644, 32645, 32646, 32647, 32648, 32649, 32650, 32651, 32652, 32653, 32654, 32655, 32656, 32657, 32658, 32659, 32660, 32661, 32662, 32663, 32664, 32665, 32666, 32667, 32668, 32669, 32670, 32671, 32672, 32673, 32674, 32675, 32676, 32677, 32678, 32679, 32680, 32681, 32682, 32683, 32684, 32685, 32686, 32687, 32688, 32689, 32690, 32691, 32692, 32694, 32695, 32696, 32697, 32698, 32700, 32701, 32702, 32705, 32706, 32707, 32708, 32709, 32710, 32711, 32712, 32713, 32714, 32715, 32716, 32717, 32718, 32719, 32720, 32721, 32722, 32723, 32724, 32725, 32726, 32727, 32728, 32729, 32730, 32731, 32732, 32733, 32734, 32735, 32736, 32737, 32738, 32739, 32740, 32743, 32745, 32746, 32747, 32748, 32750, 32752, 32753, 32754, 32755, 32756, 32757, 32758, 32760, 32761, 32763, 32764, 32765, 32766, 32767, 32768, 32769, 32770, 32771, 32772, 32773, 32774, 32775, 32776, 32777, 32778, 32779, 32780, 32781, 32782, 32783, 32784, 32785, 32786, 32787, 32788, 32789, 32790, 32791, 32792, 32793, 32794, 32795, 32796, 32798, 32799, 32800, 32801, 32802, 32803, 32804, 32805, 32806, 32807, 32808, 32809, 32810, 32811, 32812, 32813, 32814, 32815, 32816, 32817, 32818, 32819, 32820, 32821, 32822, 32823, 32824, 32825, 32826, 32827, 32828, 32829, 32830, 32831, 32832, 32833, 32834, 32835, 32836, 32837, 32838, 32839, 32840, 32841, 32842, 32843, 32844, 32845, 32846, 32847, 32848, 32849, 32850, 32851, 32852, 32853, 32854, 32855, 32856, 32857, 32858, 32859, 32860, 32861, 32862, 32863, 32864, 32865, 32867, 32868, 32869, 32870, 32871, 32872, 32873, 32874, 32875, 32876, 32877, 32878, 32879, 32880, 32881, 32882, 32883, 32884, 32885, 32886, 32887, 32888, 32889, 32890, 32891, 32892, 32893, 32895, 32896, 32897, 32898, 32899, 32900, 32901, 32902, 32903, 32905, 32906, 32909, 32910, 32911, 32912, 32916, 32917, 32920, 32922, 32923, 32925, 32929, 32930, 32931, 32932, 32933, 32934, 32935, 32936, 32937, 32938, 32939, 32940, 32941, 32942, 32943, 32944, 32945, 32946, 32947, 32948, 32949, 32950, 32951, 32952, 32953, 32954, 32955, 32956, 32957, 32958, 32959, 32960, 32961, 32962, 32963, 32964, 32965, 32966, 32967, 32968, 32969, 32970, 32971, 32972, 32973, 32974, 32975, 32976, 32977, 32978, 32979, 32980, 32981, 32983, 32985, 32986, 32987, 32988, 32989, 32990, 32991, 32992, 32993, 32994, 32995, 32996, 32997, 32998, 32999, 33000, 33001, 33003, 33004, 33006, 33007, 33008, 33009, 33010, 33011, 33012, 33013, 33015, 33017, 33018, 33019, 33020, 33021, 33023, 33024, 33025, 33026, 33027, 33028, 33029, 33030, 33031, 33032, 33033, 33034, 33035, 33036, 33037, 33038, 33039, 33040, 33041, 33042, 33043, 33044, 33045, 33046, 33047, 33048, 33049, 33050, 33051, 33052, 33053, 33054, 33055, 33056, 33057, 33058, 33059, 33060, 33063, 33064, 33065, 33066, 33069, 33070, 33071, 33072, 33073, 33074, 33075, 33076, 33077, 33078, 33079, 33080, 33081, 33082, 33083, 33084, 33085, 33086, 33087, 33088, 33089, 33090, 33091, 33092, 33093, 33094, 33095, 33096, 33097, 33098, 33099, 33100, 33101, 33104, 33105, 33108, 33109, 33110, 33111, 33112, 33113, 33114, 33115, 33116, 33117, 33118, 33119, 33120, 33121, 33122, 33124, 33125, 33126, 33127, 33128, 33129, 33130, 33131, 33132, 33133, 33134, 33135, 33136, 33137, 33138, 33139, 33140, 33141, 33142, 33143, 33144, 33145, 33146, 33147, 33148, 33149, 33150, 33151, 33152, 33153, 33154, 33155, 33156, 33157, 33158, 33159, 33160, 33161, 33162, 33163, 33164, 33165, 33166, 33167, 33168, 33169, 33170, 33171, 33172, 33173, 33174, 33175, 33176, 33177, 33178, 33179, 33180, 33181, 33182, 33183, 33184, 33186, 33187, 33188, 33189, 33190, 33191, 33192, 33193, 33194, 33196, 33198, 33205, 33206, 33207, 33208, 33210, 33211, 33212, 33213, 33214, 33215, 33216, 33217, 33218, 33220, 33221, 33223, 33224, 33225, 33226, 33227, 33228, 33229, 33230, 33231, 33232, 33233, 33234, 33236, 33237, 33239, 33240, 33242, 33246, 33248, 33250, 33251, 33252, 33253, 33254, 33255, 33256, 33257, 33258, 33259, 33260, 33261, 33262, 33263, 33266, 33268, 33270, 33272, 33273, 33274, 33275, 33276, 33277, 33278, 33279, 33280, 33281, 33282, 33283, 33284, 33285, 33287, 33299, 33300, 33301, 33302, 33303, 33304, 33305, 33306, 33307, 33308, 33309, 33310, 33311, 33312, 33313, 33314, 33315, 33316, 33317, 33318, 33319, 33320, 33321, 33322, 33323, 33324, 33325, 33326, 33327, 33328, 33329, 33330, 33331, 33332, 33333, 33334, 33335, 33336, 33337, 33338, 33339, 33340, 33341, 33342, 33347, 33348, 33349, 33351, 33352, 33354, 33355, 33371, 33372, 33373, 33374, 33375, 33376, 33380, 33381, 33382, 33383, 105594, 105595, 105598, 105599, 105602, 105603, 105606, 105607, 105610, 105611, 105614, 105615, 105618, 105619, 105621, 105622, 105625, 105626, 105628, 105629, 105632, 105633, 105636, 105637, 105640, 105641, 105644, 105645, 105648, 105649, 105652, 105653, 105656, 105657, 105660, 105661, 105663, 105664, 105665, 105666, 105669, 105670, 105673, 105674, 105677, 105678, 105681, 105682, 105686, 105687, 105690, 105691, 105694, 105695, 105698, 105699, 105702, 105703, 105705, 105706, 105709, 105710, 105711, 105712, 105715, 105716, 105719, 105720, 105723, 105724, 105726, 105727, 105729, 105730, 105733, 105734, 105736, 105737, 105740, 105741, 105744, 105745, 105747, 105748, 105751, 105752, 105755, 105756, 105760, 105762, 105763, 105766, 105767, 105770, 105771, 105774, 105775, 105778, 105779, 105782, 105783, 105784, 105785, 105788, 105789, 105792, 105793, 105796, 105797, 105800, 105807, 105808, 105809, 105810, 105813, 105814, 105817, 105818, 105821, 105822, 105825, 105826, 105829, 105830, 105833, 105834, 105835, 105836, 105839, 105840, 105843, 105844, 105846, 105847, 105854, 105855, 105861, 105862, 105865, 105866, 105869, 105870, 105872, 105873, 105876, 105877, 105880, 105881, 105884, 105887, 105888, 105893, 105894, 105897, 105898, 105901, 105902, 105905, 105906, 105909, 105910, 105913, 105914, 105917, 105918, 105921, 105922, 105925, 105926, 105929, 105930, 105937, 105938, 105941, 105942, 105945, 105946, 105949, 105950, 105953, 105954, 105958, 105959, 105962, 105963, 105966, 105967, 105969, 105970, 105973, 105974, 105977, 105978, 105979, 105980, 105983, 105984, 105987, 105988, 105991, 105992, 105995, 105996, 105998, 105999, 106002, 106003, 106004, 106005, 106008, 106009, 106012, 106013, 106016, 106017, 106019, 106020, 106023, 106024, 106027, 106029, 106030, 106033, 106034, 106037, 106038, 106040, 106041, 106044, 106045, 106048, 106049, 106052, 106055, 106056, 106059, 106060, 106062, 106063, 106066, 106067, 106068, 106069, 106070, 106071, 106075, 106076, 106077, 106080, 106081, 106083, 106084, 106087, 106088, 106091, 106092, 106093, 106094, 106097, 106098, 106101, 106102, 106106, 106107, 106110, 106111, 106114, 106115, 106118, 106119, 106127, 106128, 106131, 106132, 106135, 106136, 106139, 106140, 106143, 106144, 106146, 106147, 106150, 106151, 106154, 106155, 106158, 106159, 106162, 106163, 106165, 106166, 106169, 106170, 106173, 106174, 106177, 106178, 106181, 106182, 106185, 106186, 106188, 106189, 106192, 106193, 106196, 106197, 106200, 106201, 106204, 106205, 106208, 106209, 106212, 106213, 106216, 106217, 106220, 106222, 106223, 106226, 106227, 106228, 106229, 106232, 106233, 106236, 106237, 106239, 106240, 106243, 106244, 106247, 106248, 106250, 106251, 106254, 106255, 106257, 106258, 106261, 106262, 106265, 106266, 106269, 106270, 106271, 106272, 106273, 106274, 106277, 106278, 106281, 106282, 106285, 106286, 106289, 106290, 106292, 106293, 106296, 106297, 106300, 106301, 106304, 106307, 106308, 106316, 106317, 106320, 106321, 106324, 106325, 106328, 106329, 106332, 106333, 106335, 106336, 106339, 106340, 106343, 106344, 106347, 106348, 106350, 106351, 106354, 106355, 106357, 106358, 106361, 106362, 106365, 106366, 106369, 106370, 106373, 106374, 106378, 106379, 106380, 106381, 106384, 106385, 106388, 106389, 106392, 106393, 106396, 106397, 106400, 106401, 106402, 106403, 106404, 106405, 106408, 106409, 106412, 106413, 106416, 106417, 106419, 106420, 106423, 106424, 106427, 106428, 106432, 106434, 106435, 106436, 106437, 106439, 106440, 106443, 106444, 106447, 106448, 106451, 106454, 106455, 106458, 106459, 106461, 106462, 106465, 106466, 106469, 106470, 106474, 106475, 106476, 106479, 106480, 106482, 106483, 106484, 106485, 106488, 106489, 106492, 106493, 106496, 106497, 106498, 106499, 106502, 106503, 106506, 106507, 106510, 106511, 106514, 106515, 106518, 106519, 106522, 106523, 106526, 106527, 106530, 106531, 106534, 106535, 106538, 106539, 106542, 106543, 106545, 106546, 106547, 106548, 106551, 106552, 106555, 106556, 106560, 106561, 106562, 106565, 106566, 106569, 106570, 106573, 106574, 106583, 106584, 106586, 106587, 106590, 106591, 106592, 106594, 106595, 106598, 106599, 106601, 106602, 106605, 106606, 106608, 106609, 106611, 106612, 106615, 106616, 106619, 106622, 106623, 106626, 106627, 106629, 106630, 106633, 106634, 106637, 106638, 106641, 106642, 106644, 106645, 106647, 106648, 106650, 106651, 106654, 106655, 106658, 106659, 106663, 106666, 106667, 106670, 106671, 106674, 106675, 106678, 106679, 106682, 106685, 106686, 106689, 106690, 106692, 106693, 106696, 106697, 106700, 106701, 106704, 106705, 106707, 106708, 106711, 106712, 106715, 106716); totals from the merged tree. The rig's tree at f260e62432f2. Crash records replayed at main's head: queries: 1 slow finding(s) now fast (retired), 0 still slow; race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 2 still crash.
  de_aztec 66 (Germany): 2526 entries, 9051 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2898 run records, 36,691,094 children (seeds 33290, 33293, 33304, 33305, 33307, 33308, 33309, 33310, 33311, 33313, 33314, 33316, 33320, 33321, 33322, 33323, 33324, 33325, 33326, 33327, 33328, 33330, 33331, 33332, 33333, 33334, 33335, 33336, 33337, 33338, 33339, 33340, 33341, 33342, 33343, 33344, 33345, 33346, 33347, 33348, 33349, 33350, 33351, 33352, 33353, 33354, 33355, 33356, 33357, 33359, 33360, 33361, 33362, 33363, 33364, 33365, 33366, 33367, 33368, 33369, 33370, 33371, 33372, 33373, 33374, 33375, 33376, 33377, 33378, 33379, 33380, 33381, 33382, 33383, 33384, 33385, 33386, 33387, 33388, 33389, 33390, 33391, 33392, 33393, 33394, 33395, 33396, 33397, 33398, 33399, 33400, 33401, 33402, 33403, 33404, 33405, 33406, 33407, 33408, 33409, 33410, 33411, 33412, 33413, 33414, 33415, 33416, 33417, 33418, 33419, 33420, 33421, 33422, 33423, 33424, 33425, 33426, 33427, 33428, 33429, 33430, 33431, 33432, 33433, 33434, 33435, 33436, 33437, 33438, 33439, 33440, 33441, 33442, 33443, 33444, 33445, 33446, 33447, 33448, 33449, 33450, 33451, 33452, 33453, 33454, 33455, 33456, 33457, 33458, 33459, 33460, 33461, 33462, 33463, 33470, 33473, 33474, 33475, 33477, 33478, 33479, 33480, 33483, 33484, 33485, 33486, 33487, 33488, 33489, 33490, 33491, 33492, 33493, 33494, 33495, 33496, 33497, 33498, 33499, 33500, 33501, 33502, 33503, 33504, 33505, 33507, 33508, 33509, 33510, 33511, 33512, 33513, 33514, 33515, 33516, 33517, 33518, 33519, 33520, 33523, 33525, 33528, 33529, 33530, 33531, 33532, 33533, 33534, 33535, 33536, 33537, 33538, 33539, 33540, 33541, 33542, 33543, 33544, 33545, 33546, 33547, 33548, 33549, 33550, 33551, 33552, 33553, 33554, 33555, 33556, 33557, 33558, 33559, 33560, 33561, 33562, 33563, 33564, 33565, 33566, 33567, 33568, 33569, 33570, 33571, 33572, 33573, 33574, 33575, 33576, 33577, 33578, 33579, 33580, 33581, 33582, 33583, 33584, 33585, 33586, 33587, 33588, 33589, 33590, 33591, 33592, 33593, 33594, 33595, 33596, 33597, 33598, 33599, 33600, 33601, 33602, 33603, 33604, 33605, 33606, 33607, 33608, 33609, 33610, 33611, 33612, 33613, 33614, 33615, 33616, 33617, 33618, 33619, 33620, 33621, 33622, 33623, 33624, 33625, 33626, 33627, 33628, 33629, 33630, 33631, 33632, 33633, 33634, 33635, 33636, 33637, 33639, 33640, 33641, 33642, 33643, 33646, 33648, 33649, 33650, 33651, 33652, 33653, 33654, 33655, 33656, 33657, 33658, 33659, 33660, 33661, 33662, 33663, 33664, 33665, 33667, 33668, 33669, 33670, 33671, 33672, 33673, 33674, 33675, 33676, 33677, 33679, 33680, 33681, 33682, 33683, 33684, 33685, 33686, 33687, 33688, 33689, 33690, 33691, 33692, 33693, 33694, 33695, 33696, 33697, 33699, 33700, 33701, 33702, 33703, 33704, 33705, 33706, 33707, 33708, 33714, 33715, 33717, 33719, 33722, 33723, 33724, 33725, 33728, 33729, 33730, 33731, 33734, 33738, 33742, 33747, 33751, 33752, 33754, 33755, 33756, 33757, 33758, 33759, 33760, 33761, 33762, 33763, 33764, 33767, 33768); totals from the merged tree. The rig's tree at eb5e411352c6. Retired echoes not re-banked: 3.
  de_aztec 67 (Germany): 2533 entries, 9056 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 743 run records, 14,419,601 children (seeds 33690, 33700, 33707, 33709, 33710, 33711, 33714, 33715, 33716, 33717, 33718, 33719, 33720, 33722, 33723, 33724, 33725, 33726, 33727, 33728, 33729, 33730, 33731, 33732, 33733, 33734, 33735, 33736, 33737, 33738, 33739, 33740, 33741, 33742, 33743, 33744, 33745, 33746, 33747, 33748, 33749, 33750, 33751, 33753, 33754, 33755, 33756, 33757, 33758, 33759, 33760, 33761, 33762, 33763, 33764, 33765, 33766, 33767, 33768, 33769, 33770, 33771, 33772, 33773, 33774, 33775, 33776, 33777, 33778, 33779, 33780, 33781, 33782, 33783, 33784, 33785, 33786, 33787, 33788, 33789, 33790, 33791, 33792, 33793, 33794, 33795, 33796, 33797, 33798, 33799, 33800, 33801, 33803, 33804, 33805, 33806, 33808, 33809, 33810, 33811, 33812, 33820, 33826, 33829, 33831, 33834, 33835, 33837, 33838, 33839, 33840, 33841, 33842, 33843, 33844, 33845, 33846, 33847, 33848, 33849, 33850, 33851, 33852, 33853, 33854, 33855, 33856, 33857, 33858, 33859, 33860, 33861, 33862, 33863, 33866, 33867, 33870, 33872, 33874, 33876, 33878, 33879, 33880, 33881, 33882, 33883, 33884, 33885, 33886, 33887, 33888, 33889, 33890, 33891, 33892, 33893, 33894, 33895, 33896, 33900, 33904, 33923, 33933, 33939); totals from the merged tree. The rig's tree at 665c19a22631. Retired echoes not re-banked: 1.
  de_aztec 68 (Germany): 2603 entries, 9049 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 6443 run records, 98,984,263 children (seeds 33830, 33834, 33835, 33836, 33839, 33840, 33841, 33842, 33847, 33848, 33849, 33850, 33851, 33852, 33853, 33854, 33855, 33856, 33857, 33858, 33859, 33860, 33861, 33862, 33863, 33864, 33865, 33866, 33867, 33868, 33870, 33871, 33872, 33873, 33874, 33875, 33876, 33877, 33878, 33879, 33880, 33881, 33882, 33883, 33884, 33885, 33886, 33887, 33888, 33889, 33890, 33891, 33892, 33893, 33894, 33895, 33896, 33897, 33898, 33899, 33900, 33901, 33902, 33903, 33904, 33905, 33906, 33907, 33908, 33909, 33910, 33911, 33912, 33913, 33914, 33915, 33916, 33917, 33918, 33919, 33920, 33921, 33922, 33923, 33924, 33925, 33926, 33927, 33928, 33929, 33930, 33931, 33932, 33933, 33934, 33935, 33936, 33937, 33938, 33939, 33940, 33941, 33942, 33943, 33944, 33945, 33946, 33947, 33948, 33949, 33950, 33951, 33952, 33953, 33954, 33955, 33956, 33957, 33959, 33960, 33961, 33970, 33972, 33973, 33974, 33975, 33976, 33977, 33978, 33979, 33980, 33981, 33982, 33983, 33984, 33985, 33986, 33988, 33989, 33990, 33991, 33992, 33993, 33994, 33995, 33996, 33997, 33998, 33999, 34000, 34001, 34002, 34003, 34004, 34005, 34006, 34007, 34008, 34009, 34010, 34011, 34012, 34013, 34014, 34015, 34016, 34017, 34018, 34019, 34020, 34021, 34022, 34023, 34024, 34025, 34026, 34027, 34028, 34029, 34030, 34031, 34032, 34033, 34034, 34035, 34036, 34037, 34038, 34039, 34040, 34041, 34042, 34043, 34044, 34045, 34046, 34049, 34050, 34051, 34052, 34053, 34054, 34055, 34056, 34057, 34058, 34059, 34060, 34061, 34062, 34063, 34064, 34065, 34066, 34067, 34068, 34069, 34070, 34071, 34072, 34073, 34074, 34075, 34076, 34077, 34078, 34079, 34080, 34081, 34082, 34083, 34090, 34091, 34092, 34093, 34094, 34096, 34097, 34098, 34099, 34100, 34101, 34102, 34103, 34104, 34106, 34107, 34108, 34109, 34110, 34111, 34112, 34113, 34114, 34116, 34117, 34118, 34119, 34120, 34121, 34122, 34123, 34124, 34125, 34126, 34127, 34128, 34129, 34130, 34131, 34132, 34133, 34134, 34135, 34136, 34137, 34138, 34139, 34140, 34141, 34142, 34143, 34144, 34145, 34146, 34147, 34148, 34149, 34150, 34151, 34152, 34153, 34154, 34155, 34156, 34157, 34158, 34159, 34160, 34161, 34162, 34163, 34164, 34166, 34167, 34168, 34169, 34170, 34171, 34172, 34173, 34174, 34175, 34176, 34177, 34178, 34179, 34180, 34181, 34182, 34183, 34184, 34185, 34186, 34187, 34188, 34190, 34191, 34192, 34193, 34194, 34195, 34196, 34197, 34198, 34199, 34200, 34201, 34202, 34203, 34204, 34205, 34206, 34207, 34208, 34209, 34210, 34211, 34212, 34213, 34214, 34215, 34216, 34217, 34218, 34219, 34220, 34221, 34222, 34223, 34224, 34225, 34226, 34227, 34229, 34230, 34231, 34232, 34234, 34235, 34236, 34237, 34238, 34239, 34240, 34241, 34242, 34243, 34244, 34245, 34246, 34247, 34248, 34249, 34250, 34251, 34252, 34253, 34254, 34255, 34256, 34257, 34259, 34260, 34261, 34262, 34263, 34264, 34265, 34266, 34267, 34268, 34269, 34270, 34271, 34272, 34273, 34274, 34275, 34276, 34277, 34279, 34280, 34281, 34282, 34283, 34289, 34290, 34291, 34294, 34295, 34296, 34297, 34298, 34299, 34300, 34301, 34302, 34303, 34304, 34305, 34306, 34307, 34308, 34309, 34310, 34311, 34312, 34313, 34314, 34315, 34316, 34317, 34318, 34319, 34320, 34321, 34322, 34323, 34324, 34325, 34326, 34327, 34328, 34329, 34330, 34331, 34332, 34333, 34334, 34335, 34336, 34337, 34338, 34339, 34340, 34341, 34342, 34343, 34344, 34345, 34346, 34347, 34348, 34349, 34350, 34351, 34352, 34353, 34354, 34355, 34356, 34357, 34358, 34359, 34360, 34361, 34362, 34363, 34364, 34365, 34366, 34367, 34368, 34369, 34370, 34371, 34372, 34373, 34374, 34375, 34376, 34377, 34378, 34379, 34380, 34381, 34382, 34383, 34384, 34385, 34386, 34387, 34388, 34389, 34390, 34391, 34392, 34393, 34394, 34395, 34396, 34397, 34398, 34399, 34400, 34401, 34402, 34403, 34404, 34405, 34406, 34407, 34408, 34409, 34410, 34411, 34412, 34413, 34414, 34415, 34416, 34417, 34418, 34419, 34420, 34421, 34422, 34426, 34427, 34429, 34430, 34432, 34433, 34434, 34435, 34436, 34437, 34438, 34439, 34440, 34442, 34446, 34448, 34449, 34450, 34451, 34452, 34453, 34454, 34455, 34456, 34457, 34458, 34459, 34460, 34461, 34462, 34463, 34464, 34465, 34466, 34467, 34468, 34469, 34470, 34471, 34472, 34473, 34474, 34475, 34476, 34477, 34478, 34479, 34480, 34481, 34482, 34483, 34484, 34485, 34486, 34487, 34488, 34489, 34490, 34491, 34492, 34493, 34494, 34495, 34496, 34497, 34498, 34499, 34500, 34501, 34502, 34503, 34504, 34505, 34506, 34507, 34508, 34509, 34510, 34511, 34512, 34513, 34514, 34515, 34516, 34517, 34518, 34519, 34520, 34521, 34522, 34523, 34524, 34525, 34526, 34527, 34528, 34529, 34530, 34531, 34532, 34533, 34534, 34535, 34536, 34537, 34538, 34539, 34540, 34541, 34542, 34543, 34544, 34545, 34546, 34547, 34548, 34549, 34550, 34551, 34552, 34553, 34554, 34555, 34556, 34557, 34558, 34559, 34560, 34561, 34562, 34563, 34564, 34565, 34566, 34567, 34568, 34569, 34570, 34571, 34572, 34573, 34574, 34575, 34576, 34577, 34578, 34579, 34580, 34581, 34582, 34584, 34589, 34590, 34592, 34598, 34599, 34600, 34601, 34602, 34603, 34605, 34610, 34611, 34612, 34613, 34614, 34615, 34616, 34617, 34618, 34619, 34620, 34621, 34622, 34623, 34624, 34625, 34626, 34627, 34628, 34629, 34630, 34631, 34632, 34633, 34634, 34635, 34636, 34637, 34638, 34639, 34640, 34641, 34642, 34643, 34644, 34645, 34646, 34647, 34648, 34649, 34650, 34651, 34652, 34653, 34654, 34655, 34656, 34657, 34658, 34659, 34660, 34661, 34662, 34663, 34664, 34665, 34666, 34667, 34668, 34669, 34670, 34671, 34672, 34673, 34674, 34675, 34676, 34677, 34678, 34679, 34680, 34681, 34682, 34683, 34684, 34685, 34686, 34687, 34688, 34689, 34690, 34691, 34692, 34693, 34694, 34695, 34696, 34697, 34698, 34699, 34700, 34701, 34702, 34703, 34704, 34705, 34706, 34707, 34708, 34709, 34710, 34711, 34712, 34713, 34714, 34715, 34716, 34717, 34718, 34719, 34720, 34721, 34722, 34723, 34724, 34725, 34726, 34727, 34728, 34729, 34730, 34731, 34732, 34733, 34734, 34735, 34736, 34737, 34738, 34739, 34740, 34741, 34742, 34743, 34744, 34745, 34746, 34747, 34748, 34749, 34750, 34751, 34752, 34753, 34754, 34755, 34756, 34757, 34758, 34759, 34760, 34761, 34762, 34763, 34764, 34765, 34766, 34767, 34768, 34769, 34770, 34771, 34772, 34773, 34774, 34775, 34776, 34777, 34778, 34779, 34780, 34781, 34782, 34783, 34784, 34785, 34787, 34788, 34789, 34790, 34792, 34793, 34794, 34795, 34796, 34797, 34798, 34799, 34800, 34801, 34802, 34803, 34804, 34805, 34806, 34807, 34808, 34809, 34810, 34811, 34812, 34813, 34814, 34815, 34816, 34817, 34818, 34819, 34820, 34821, 34822, 34823, 34824, 34825, 34826, 34827, 34828, 34829, 34832, 34833, 34834, 34835, 34836, 34837, 34838, 34839, 34840, 34841, 34842, 34844, 34845, 34846, 34847, 34848, 34849, 34850, 34852, 34853, 34854, 34855, 34856, 34857, 34858, 34860, 34861, 34862, 34863, 34864, 34867, 34868, 34869, 34870, 34871, 34872, 34873, 34874, 34875, 34876, 34877, 34878, 34879, 34880, 34881, 34882, 34884, 34885, 34886, 34887, 34888, 34889, 34890, 34891, 34892, 34902, 34903, 34904, 34905, 34906, 34907, 34911, 34912, 34913, 34919, 34920); totals from the merged tree. The rig's tree at 7f26b833e767. Crash records replayed at main's head: board_ops: 1 slow finding(s) now fast (retired), 0 still slow. Retired echoes not re-banked: 2.
  de_aztec 69 (Germany): 2621 entries, 9086 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1374 run records, 26,383,563 children (seeds 34840, 34841, 34842, 34845, 34849, 34850, 34851, 34852, 34853, 34854, 34855, 34856, 34857, 34858, 34859, 34860, 34861, 34862, 34863, 34864, 34865, 34866, 34867, 34869, 34870, 34871, 34872, 34873, 34874, 34875, 34876, 34877, 34878, 34879, 34880, 34881, 34882, 34884, 34885, 34886, 34887, 34888, 34889, 34890, 34891, 34892, 34893, 34894, 34895, 34896, 34897, 34898, 34899, 34900, 34901, 34902, 34903, 34904, 34905, 34906, 34907, 34908, 34909, 34910, 34911, 34912, 34913, 34914, 34915, 34916, 34917, 34918, 34919, 34920, 34921, 34922, 34923, 34924, 34925, 34927, 34928, 34929, 34930, 34931, 34936, 34939, 34940, 34941, 34942, 34943, 34944, 34945, 34946, 34947, 34948, 34949, 34950, 34951, 34952, 34954, 34955, 34956, 34957, 34958, 34959, 34960, 34961, 34962, 34963, 34964, 34965, 34966, 34967, 34968, 34969, 34970, 34971, 34972, 34973, 34974, 34975, 34976, 34977, 34978, 34979, 34980, 34981, 34983, 34984, 34985, 34986, 34987, 34988, 34989, 34990, 34991, 34992, 34993, 34994, 34995, 34996, 34997, 34998, 34999, 35000, 35001, 35002, 35003, 35004, 35005, 35006, 35007, 35008, 35009, 35010, 35011, 35012, 35013, 35014, 35015, 35016, 35017, 35018, 35019, 35020, 35021, 35022, 35023, 35024, 35027, 35028, 35029, 35030, 35032, 35033, 35034, 35035, 35036, 35037, 35038, 35039, 35040, 35041, 35042, 35043, 35044, 35045, 35046, 35047, 35048, 35049, 35050, 35051, 35052, 35053, 35054, 35055, 35056, 35057, 35058, 35059, 35060, 35061, 35062, 35063, 35064, 35065, 35066, 35067, 35068, 35069, 35070, 35071, 35072, 35073, 35074, 35075, 35076, 35077, 35078, 35079, 35080, 35081, 35082, 35083, 35085, 35086, 35087, 35088, 35089, 35090, 35091, 35092, 35093, 35094, 35096, 35097, 35098, 35099, 35101, 35102, 35103, 35104, 35105, 35106, 35107, 35108, 35109, 35110, 35111, 35112, 35113, 35114, 35115, 35116, 35117, 35118, 35119, 35120, 35125, 35127, 35128, 35129, 35130, 35131, 35132, 35133, 35135, 35136, 35138, 35139, 35140, 35141, 35142, 35143, 35144, 35146, 35147, 35148, 35149, 35150, 35151, 35152, 35153, 35157, 35158, 35159, 35161, 35162, 35163, 35165, 35166, 35167, 35170, 35171, 35173); totals from the merged tree. The rig's tree at a11e33083d8d. Retired echoes not re-banked: 2.
  de_aztec 70 (Germany): 2655 entries, 9846 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 825 run records, 21,128,606 children (seeds 35090, 35100, 35109, 35110, 35111, 35115, 35120, 35124, 35130, 35131, 35132, 35137, 35138, 35139, 35140, 35141, 35143, 35144, 35145, 35146, 35147, 35148, 35149, 35150, 35151, 35152, 35153, 35154, 35155, 35156, 35158, 35159, 35160, 35161, 35162, 35163, 35164, 35165, 35166, 35167, 35168, 35169, 35170, 35172, 35175, 35176, 35177, 35180, 35181, 35182, 35183, 35184, 35185, 35186, 35187, 35188, 35189, 35190, 35191, 35192, 35193, 35194, 35195, 35196, 35197, 35198, 35199, 35200, 35201, 35202, 35203, 35204, 35205, 35206, 35207, 35208, 35209, 35210, 35211, 35212, 35213, 35214, 35215, 35216, 35217, 35218, 35219, 35220, 35221, 35222, 35223, 35224, 35226, 35227, 35228, 35229, 35230, 35231, 35232, 35233, 35234, 35235, 35236, 35237, 35238, 35239, 35240, 35241, 35242, 35243, 35244, 35245, 35246, 35247, 35248, 35249, 35250, 35252, 35253, 35255, 35256, 35257, 35260, 35262, 35263, 35265, 35270, 35272, 35274, 35275, 35276, 35277, 35278, 35280, 35281, 35282, 35283, 35287, 35290, 35291, 35295, 35296, 35297, 35298, 35299, 35300, 35301, 35302, 35303, 35304, 35305, 35306, 35307, 35308, 35309, 35310, 35311, 35312, 35313, 35314, 35315, 35316, 35317, 35318, 35319, 35320, 35321, 35322, 35323, 35324, 35325, 35326, 35327, 35328, 35329, 35330, 35331, 35332, 35333, 35334, 35335, 35336, 35337, 35338, 35339, 35340, 35341, 35342, 35343, 35344, 35345, 35346, 35347, 35348, 35349, 35350, 35351, 35352, 35355, 35356, 35357, 35359, 35360, 35361, 35362, 35363, 35364, 35365, 35366, 35367, 35368, 35369, 35370, 35377, 35380, 35381, 35382, 35383, 35384, 35387, 35389, 35390, 35392, 35393, 35394, 35395, 35400, 35401, 35402, 35403, 35430, 35435, 35436, 35437, 35438, 35439, 35440, 35441, 35442); totals from the merged tree. The rig's tree at 2fe39772a110. Retired echoes not re-banked: 2.
  de_aztec 71 (Germany): 2664 entries, 9903 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 908 run records, 9,500,601 children (seeds 35350, 35351, 35352, 35353, 35361, 35362, 35363, 35364, 35365, 35368, 35369, 35370, 35371, 35372, 35373, 35374, 35375, 35376, 35377, 35378, 35379, 35380, 35381, 35382, 35383, 35384, 35385, 35386, 35387, 35388, 35389, 35390, 35391, 35392, 35393, 35394, 35395, 35396, 35397, 35398, 35399, 35400, 35401, 35402, 35403, 35404, 35405, 35406, 35407, 35408, 35409, 35410, 35411, 35412, 35413, 35414, 35415, 35416, 35417, 35418, 35419, 35420, 35421, 35422, 35423, 35424, 35425, 35426, 35427, 35428, 35429, 35430, 35431, 35432, 35433, 35434, 35435, 35436, 35437, 35438, 35439, 35440, 35441, 35442, 35449, 35450, 35455, 35456, 35457, 35458, 35459, 35460, 35461, 35466, 35467, 35468, 35469, 35470, 35472, 35473, 35474, 35475, 35476, 35477, 35478, 35479, 35480, 35481, 35482, 35483, 35484, 35485, 35486, 35487, 35488, 35489, 35490, 35491, 35492, 35493, 35494, 35495, 35496, 35497, 35498, 35499, 35500, 35501, 35502, 35503, 35504, 35505, 35506, 35521, 35522, 35523, 35524, 35526, 35527, 35528, 35529, 35530, 35537, 35544, 35545, 35547, 35548, 35580, 35581, 35582, 35583, 35584, 35585, 35586); totals from the merged tree. The rig's tree at ae35639264c8. Crash records replayed at main's head: collect: 0 slow finding(s) now fast (retired), 5 still slow. Retired echoes not re-banked: 2.
  de_aztec 72 (Germany): 2686 entries, 9908 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2362 run records, 35,026,020 children (seeds 35490, 35491, 35494, 35495, 35496, 35497, 35498, 35499, 35500, 35501, 35502, 35503, 35504, 35505, 35506, 35507, 35510, 35511, 35512, 35513, 35516, 35517, 35518, 35519, 35520, 35522, 35523, 35525, 35526, 35527, 35528, 35529, 35530, 35531, 35532, 35533, 35534, 35535, 35536, 35537, 35538, 35539, 35540, 35541, 35542, 35543, 35544, 35545, 35546, 35547, 35548, 35549, 35550, 35551, 35552, 35553, 35554, 35555, 35556, 35557, 35558, 35559, 35560, 35561, 35562, 35563, 35564, 35565, 35566, 35567, 35568, 35569, 35570, 35571, 35572, 35573, 35574, 35575, 35577, 35578, 35579, 35580, 35581, 35582, 35583, 35584, 35585, 35586, 35587, 35588, 35589, 35590, 35591, 35592, 35593, 35594, 35595, 35596, 35597, 35598, 35599, 35600, 35601, 35605, 35610, 35611, 35612, 35613, 35614, 35615, 35616, 35617, 35618, 35619, 35620, 35621, 35622, 35623, 35624, 35625, 35626, 35627, 35628, 35630, 35631, 35633, 35635, 35636, 35637, 35638, 35639, 35640, 35641, 35647, 35648, 35649, 35650, 35651, 35652, 35654, 35655, 35656, 35657, 35658, 35659, 35660, 35661, 35662, 35663, 35664, 35665, 35666, 35667, 35668, 35669, 35670, 35671, 35672, 35673, 35674, 35675, 35676, 35677, 35678, 35679, 35680, 35681, 35682, 35683, 35684, 35685, 35686, 35687, 35688, 35689, 35690, 35691, 35692, 35693, 35694, 35695, 35696, 35697, 35698, 35699, 35700, 35701, 35702, 35703, 35704, 35705, 35706, 35707, 35708, 35709, 35710, 35711, 35712, 35713, 35714, 35715, 35716, 35717, 35718, 35719, 35720, 35721, 35722, 35723, 35724, 35725, 35726, 35727, 35729, 35730, 35731, 35733, 35735, 35736, 35737, 35740, 35741, 35742, 35743, 35744, 35745, 35746, 35747, 35748, 35749, 35750, 35751, 35752, 35753, 35754, 35755, 35756, 35757, 35758, 35759, 35760, 35761, 35762, 35763, 35764, 35765, 35766, 35767, 35768, 35769, 35770, 35771, 35772, 35773, 35774, 35775, 35776, 35777, 35778, 35779, 35780, 35781, 35782, 35783, 35784, 35785, 35786, 35787, 35788, 35789, 35790, 35791, 35792, 35793, 35794, 35795, 35796, 35797, 35799, 35800, 35801, 35802, 35809, 35810, 35811, 35812, 35813, 35814, 35815, 35816, 35817, 35818, 35819, 35820, 35821, 35822, 35826, 35828, 35830, 35832, 35833, 35834, 35835, 35836, 35837, 35838, 35839, 35840, 35841, 35842, 35843, 35844, 35845, 35846, 35847, 35848, 35849, 35850, 35851, 35852, 35853, 35854, 35855, 35856, 35857, 35858, 35859, 35860, 35861, 35862, 35863, 35864, 35865, 35866, 35867, 35868, 35869, 35870, 35871, 35872, 35873, 35874, 35875, 35876, 35877, 35878, 35880, 35881, 35883, 35884, 35886, 35888, 35889, 35890, 35891, 35892, 35894, 35895, 35896, 35897, 35898, 35899, 35900, 35901, 35902, 35903, 35904, 35905, 35906, 35907, 35908, 35909, 35910, 35911, 35912, 35913, 35914, 35915, 35916, 35917, 35918, 35919, 35920, 35921, 35922, 35923, 35924, 35925, 35926, 35927, 35928, 35929, 35930, 35931, 35932, 35933, 35934, 35935, 35936, 35937, 35938, 35939, 35940, 35941, 35942, 35943, 35944, 35945, 35946, 35947, 35949, 35950, 35951, 35952, 35953, 35954, 35955, 35956, 35957, 35958, 35959, 35960, 35961, 35963, 35964, 35965, 35966, 35967, 35968, 35969, 35970, 35971, 35972, 35973, 35974, 35975, 35976, 35977, 35978, 35979, 35980, 35982, 36008, 36009, 36011, 36012); totals from the merged tree. The rig's tree at bd013d8a8aa5. Retired echoes not re-banked: 2.
  de_aztec 73 (Germany): 2693 entries, 9908 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1121 run records, 20,618,595 children (seeds 35990, 36000, 36006, 36007, 36008, 36010, 36011, 36012, 36013, 36014, 36016, 36018, 36020, 36022, 36030, 36031, 36034, 36036, 36037, 36040, 36041, 36042, 36043, 36044, 36045, 36046, 36047, 36048, 36049, 36050, 36051, 36052, 36053, 36054, 36055, 36056, 36057, 36058, 36059, 36060, 36061, 36062, 36063, 36064, 36065, 36066, 36067, 36068, 36069, 36070, 36071, 36072, 36073, 36074, 36075, 36076, 36077, 36078, 36079, 36080, 36081, 36082, 36083, 36084, 36085, 36086, 36087, 36090, 36091, 36092, 36093, 36094, 36095, 36096, 36097, 36098, 36099, 36100, 36101, 36102, 36103, 36104, 36105, 36106, 36107, 36108, 36109, 36110, 36111, 36112, 36113, 36114, 36115, 36116, 36117, 36118, 36119, 36120, 36121, 36122, 36123, 36124, 36125, 36126, 36127, 36128, 36129, 36130, 36131, 36132, 36133, 36134, 36135, 36136, 36137, 36138, 36139, 36140, 36141, 36142, 36143, 36144, 36145, 36146, 36147, 36148, 36149, 36150, 36151, 36152, 36153, 36154, 36155, 36156, 36157, 36158, 36159, 36160, 36161, 36162, 36163, 36164, 36165, 36166, 36167, 36168, 36169, 36170, 36171, 36172, 36173, 36180, 36183, 36184, 36185, 36186, 36187, 36188, 36189, 36190, 36191, 36192, 36193, 36194, 36195, 36196, 36197, 36200, 36201, 36202, 36207, 36209, 36210, 36213, 36214, 36215, 36216, 36217, 36218, 36219, 36220, 36221, 36222, 36226, 36227, 36228, 36230, 36232, 36234, 36235, 36236, 36237, 36238, 36239, 36240, 36241, 36242, 36243, 36244, 36245, 36246, 36247, 36248, 36249, 36250, 36252, 36253, 36254, 36255, 36256, 36257, 36260, 36261, 36262, 36263, 36264, 36265, 36266, 36269, 36270, 36271, 36272, 36273, 36274, 36275, 36276, 36277, 36278, 36279, 36280, 36281, 36282, 36283, 36284, 36285, 36286, 36287, 36288, 36289, 36290, 36291, 36292, 36293, 36296, 36297, 36298, 36299, 36300, 36303, 36305, 36306, 36308, 36309, 36313, 36315, 36318, 36319, 36320, 36321, 36323, 36324, 36325, 36326, 36328, 36335, 36336, 36337, 36339, 36340, 36341, 36343, 36344, 36345, 36349); totals from the merged tree. The rig's tree at 2094675b8e76. Retired echoes not re-banked: 2.
  de_aztec 74 (Germany): 2695 entries, 9908 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 654 run records, 9,938,927 children (seeds 36300, 36302, 36303, 36305, 36306, 36307, 36308, 36309, 36310, 36311, 36312, 36313, 36314, 36315, 36316, 36317, 36318, 36319, 36320, 36321, 36323, 36330, 36332, 36333, 36334, 36335, 36336, 36337, 36338, 36339, 36340, 36343, 36344, 36346, 36349, 36350, 36351, 36352, 36353, 36355, 36356, 36357, 36358, 36359, 36360, 36361, 36362, 36363, 36364, 36365, 36366, 36367, 36368, 36369, 36370, 36371, 36372, 36373, 36374, 36375, 36376, 36377, 36378, 36380, 36381, 36384, 36385, 36386, 36387, 36388, 36389, 36390, 36392, 36393, 36394, 36400, 36401, 36402, 36403, 36405, 36406, 36407, 36408, 36410, 36411, 36412, 36413, 36414, 36415, 36420, 36421, 36422, 36424, 36425, 36426, 36431, 36432, 36433, 36435, 36436, 36437, 36438, 36439, 36440, 36441, 36442, 36443, 36444, 36445, 36446, 36447, 36448, 36449, 36450, 36451, 36452, 36453, 36454, 36455, 36456, 36457, 36458, 36459, 36460, 36461, 36462, 36463, 36464, 36465, 36466, 36467, 36468, 36469, 36470, 36471, 36472, 36473, 36474, 36475, 36476, 36477, 36478, 36479, 36480, 36481, 36482, 36483, 36484, 36485, 36486, 36487, 36488, 36489, 36490, 36493, 36494, 36496, 36499, 36509, 36518); totals from the merged tree. The rig's tree at 901459b2b2d8. Retired echoes not re-banked: 2.
  de_aztec 75 (Germany): 2698 entries, 9908 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 509 run records, 10,642,253 children (seeds 36490, 36500, 36509, 36510, 36511, 36512, 36513, 36514, 36515, 36516, 36517, 36518, 36519, 36520, 36521, 36522, 36523, 36524, 36525, 36526, 36527, 36528, 36529, 36530, 36531, 36532, 36533, 36534, 36535, 36536, 36537, 36538, 36539, 36540, 36549, 36550, 36551, 36552, 36553, 36554, 36555, 36556, 36557, 36558, 36559, 36560, 36561, 36562, 36563, 36564, 36565, 36566, 36567, 36568, 36570, 36571, 36572, 36573, 36574, 36575, 36576, 36577, 36578, 36579, 36580, 36581, 36582, 36583, 36584, 36585, 36586, 36587, 36588, 36589, 36590, 36591, 36592, 36593, 36594, 36595, 36596, 36597, 36598, 36599, 36600, 36601, 36602, 36603, 36604, 36605, 36606, 36607, 36608, 36609, 36610, 36611, 36612, 36613, 36614, 36615, 36616, 36617, 36618, 36619, 36620, 36621, 36622, 36623, 36628, 36630, 36631, 36632, 36633, 36634, 36635, 36636, 36637, 36638, 36639, 36640, 36641, 36642, 36643, 36644); totals from the merged tree. The rig's tree at 1844f63a79f6. Retired echoes not re-banked: 2.
  de_aztec 76 (Germany): 2698 entries, 9908 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 78 run records, 1,655,509 children (seeds 36630, 36634, 36635, 36636, 36637, 36638, 36639, 36640, 36643, 36654, 36659, 36660, 36661, 36662, 36663, 36664, 36665, 36666, 36667, 36668, 36669, 36670, 36671, 36672, 36673, 36674, 36675, 36677, 36678); totals from the merged tree. The rig's tree at 868185a7dbf1. Retired echoes not re-banked: 2.
  de_aztec 77 (Germany): 2728 entries, 9924 arcs, 7244 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 4664 run records, 80,004,441 children (seeds 36660, 36661, 36662, 36663, 36666, 36670, 36671, 36672, 36673, 36674, 36675, 36676, 36677, 36678, 36679, 36680, 36681, 36682, 36683, 36684, 36685, 36686, 36687, 36688, 36690, 36691, 36692, 36693, 36694, 36696, 36697, 36698, 36699, 36700, 36701, 36702, 36703, 36704, 36705, 36706, 36707, 36708, 36709, 36710, 36711, 36712, 36713, 36714, 36715, 36716, 36717, 36718, 36720, 36721, 36722, 36723, 36724, 36725, 36726, 36727, 36728, 36729, 36730, 36731, 36732, 36733, 36734, 36735, 36736, 36737, 36738, 36739, 36740, 36741, 36742, 36743, 36744, 36745, 36746, 36750, 36751, 36754, 36757, 36758, 36759, 36760, 36761, 36762, 36763, 36764, 36765, 36766, 36767, 36768, 36769, 36770, 36771, 36772, 36773, 36774, 36775, 36776, 36777, 36778, 36780, 36781, 36782, 36784, 36785, 36786, 36787, 36788, 36789, 36790, 36791, 36792, 36794, 36796, 36797, 36798, 36799, 36800, 36801, 36802, 36803, 36804, 36805, 36806, 36807, 36808, 36809, 36810, 36811, 36812, 36813, 36814, 36815, 36816, 36817, 36818, 36819, 36820, 36821, 36822, 36823, 36824, 36825, 36827, 36828, 36830, 36833, 36834, 36835, 36836, 36837, 36838, 36839, 36840, 36841, 36842, 36843, 36844, 36845, 36846, 36847, 36848, 36849, 36850, 36851, 36852, 36853, 36854, 36855, 36856, 36857, 36858, 36859, 36860, 36861, 36862, 36863, 36865, 36867, 36868, 36869, 36870, 36871, 36872, 36873, 36874, 36875, 36876, 36877, 36878, 36879, 36880, 36882, 36883, 36884, 36885, 36886, 36887, 36888, 36890, 36891, 36892, 36893, 36894, 36895, 36896, 36897, 36898, 36899, 36900, 36901, 36902, 36903, 36904, 36905, 36906, 36907, 36908, 36909, 36910, 36911, 36912, 36913, 36914, 36915, 36916, 36917, 36918, 36919, 36920, 36921, 36922, 36923, 36924, 36925, 36926, 36927, 36928, 36929, 36930, 36931, 36932, 36933, 36934, 36935, 36936, 36937, 36938, 36939, 36940, 36941, 36942, 36944, 36945, 36946, 36947, 36948, 36949, 36950, 36951, 36952, 36953, 36954, 36955, 36956, 36957, 36958, 36959, 36960, 36961, 36962, 36963, 36964, 36965, 36966, 36967, 36968, 36969, 36970, 36972, 36973, 36974, 36975, 36976, 36977, 36978, 36979, 36980, 36981, 36982, 36983, 36984, 36985, 36986, 36987, 36988, 36989, 36990, 36991, 36992, 36993, 36994, 36995, 36996, 36997, 36998, 36999, 37000, 37001, 37003, 37004, 37005, 37009, 37010, 37012, 37020, 37021, 37023, 37025, 37027, 37028, 37029, 37030, 37031, 37032, 37033, 37034, 37035, 37036, 37037, 37038, 37039, 37040, 37041, 37042, 37043, 37044, 37045, 37046, 37047, 37048, 37049, 37050, 37051, 37052, 37053, 37054, 37056, 37057, 37058, 37059, 37060, 37061, 37062, 37063, 37064, 37065, 37066, 37067, 37068, 37069, 37070, 37071, 37072, 37073, 37074, 37075, 37076, 37077, 37078, 37079, 37080, 37081, 37082, 37083, 37084, 37085, 37086, 37087, 37089, 37090, 37091, 37092, 37093, 37094, 37095, 37097, 37098, 37099, 37100, 37101, 37102, 37103, 37104, 37105, 37106, 37107, 37108, 37109, 37110, 37111, 37112, 37113, 37114, 37115, 37116, 37117, 37118, 37119, 37120, 37121, 37122, 37123, 37124, 37125, 37126, 37127, 37128, 37129, 37130, 37131, 37132, 37133, 37134, 37135, 37136, 37137, 37138, 37139, 37140, 37141, 37142, 37143, 37144, 37145, 37146, 37147, 37148, 37149, 37150, 37151, 37152, 37153, 37154, 37155, 37156, 37157, 37158, 37159, 37160, 37161, 37162, 37163, 37164, 37165, 37166, 37167, 37168, 37169, 37170, 37171, 37172, 37173, 37174, 37175, 37176, 37177, 37178, 37179, 37180, 37181, 37182, 37190, 37192, 37193, 37194, 37195, 37196, 37197, 37198, 37199, 37200, 37201, 37202, 37203, 37204, 37205, 37206, 37207, 37208, 37210, 37230, 37236, 37237, 37238, 37239, 37240, 37241, 37242, 37243, 37244, 37245, 37246, 37247, 37248, 37249, 37250, 37251, 37252, 37253, 37254, 37255, 37256, 37257, 37258, 37259, 37260, 37261, 37262, 37263, 37265, 37267, 37270, 37274, 37275, 37276, 37277, 37278, 37279, 37280, 37281, 37282, 37283, 37284, 37285, 37286, 37287, 37288, 37289, 37290, 37291, 37292, 37293, 37294, 37295, 37296, 37297, 37298, 37299, 37300, 37301, 37302, 37303, 37304, 37305, 37306, 37307, 37308, 37309, 37310, 37311, 37312, 37313, 37314, 37315, 37316, 37317, 37318, 37319, 37320, 37321, 37322, 37323, 37324, 37325, 37326, 37327, 37328, 37329, 37330, 37331, 37332, 37333, 37334, 37335, 37336, 37337, 37338, 37339, 37340, 37341, 37342, 37343, 37344, 37345, 37346, 37347, 37348, 37349, 37350, 37351, 37352, 37353, 37354, 37355, 37357, 37358, 37359, 37360, 37361, 37363, 37364, 37365, 37366, 37367, 37368, 37369, 37370, 37371, 37372, 37373, 37374, 37375, 37376, 37377, 37378, 37379, 37380, 37381, 37382, 37383, 37384, 37385, 37386, 37387, 37388, 37389, 37390, 37391, 37392, 37393, 37394, 37395, 37396, 37397, 37398, 37399, 37400, 37401, 37402, 37403, 37404, 37405, 37406, 37407, 37408, 37409, 37410, 37411, 37412, 37413, 37414, 37415, 37416, 37417, 37418, 37419, 37420, 37421, 37422, 37423, 37424, 37425, 37426, 37427, 37428, 37429, 37430, 37431, 37432, 37433, 37434, 37436, 37437, 37438, 37440, 37441, 37443, 37445, 37447, 37450, 37451, 37452, 37453, 37454, 37455, 37456, 37457, 37458, 37459, 37460, 37461, 37462, 37463, 37464, 37465, 37466, 37467, 37468, 37469, 37470, 37471, 37472, 37473, 37474, 37475, 37476, 37477, 37478, 37479, 37480, 37481, 37482, 37483, 37484, 37485, 37486, 37487, 37488, 37489, 37490, 37491, 37492, 37493, 37494, 37495, 37496, 37497, 37498, 37499, 37500, 37501, 37502, 37503, 37504, 37505, 37506, 37507, 37508, 37509, 37510, 37511, 37512, 37513, 37514, 37515, 37516, 37517, 37518, 37519, 37520, 37521, 37522, 37523, 37524, 37525, 37526, 37527, 37528, 37529, 37530, 37532, 37534, 37535, 37536, 37539, 37540, 37548, 37549, 37550, 37551, 37552, 37553, 37554, 37555, 37556, 37557, 37558, 37559, 37560, 37561, 37562, 37563, 37564, 37565, 37566, 37567, 37568, 37569, 37570, 37571, 37572, 37573, 37574, 37575, 37576, 37577, 37578, 37579, 37580, 37589, 37590, 37591, 37594, 37595, 37596, 37597, 37598, 37599, 37600, 37601, 37602, 37603, 37604, 37605, 37606, 37607, 37608, 37609, 37610, 37611, 37612, 37613, 37614, 37615, 37616, 37617, 37618, 37619, 37620, 37621, 37622, 37623, 37624, 37625, 37627, 37628, 37630, 37631, 37632, 37633, 37634, 37635, 37636, 37637, 114173, 114174, 114177, 114178, 114179, 114182, 114183, 114186, 114187, 114188, 114189, 114190, 114191, 114192, 114193, 114197, 114198, 114199, 114202, 114207, 114209, 114210, 114211, 114212, 114215, 114216, 114219, 114221, 114222, 114223, 114224, 114225, 114226, 114227, 114228, 114231, 114232, 114233, 114236, 114237, 114238, 114239, 114242, 114244, 114245, 114249, 114250, 114251, 114252, 114254, 114255, 114258, 114259, 114261, 114262, 114265, 114266, 114269, 114270, 114271, 114272, 114274, 114275, 114278, 114279, 114282, 114283, 114284, 114285, 114287, 114289, 114290, 114291, 114293, 114294, 114295, 114296, 114297, 114298); totals from the merged tree. The rig's tree at 3bbb39ae2ffd. Crash records replayed at main's head: collect: 1 slow finding(s) now fast (retired), 5 still slow. Retired echoes not re-banked: 2.
  de_aztec 78 (Germany): 2790 entries, 9936 arcs, 14716 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 10140 run records, 182,755,326 children (seeds 37610, 37614, 37615, 37616, 37617, 37618, 37619, 37620, 37621, 37622, 37623, 37624, 37625, 37626, 37627, 37630, 37634, 37635, 37636, 37637, 37638, 37639, 37640, 37641, 37642, 37643, 37644, 37645, 37646, 37647, 37648, 37649, 37650, 37651, 37653, 37654, 37655, 37656, 37657, 37658, 37659, 37660, 37661, 37662, 37663, 37664, 37665, 37666, 37667, 37668, 37669, 37670, 37671, 37672, 37673, 37674, 37675, 37676, 37677, 37679, 37680, 37681, 37682, 37683, 37684, 37685, 37686, 37687, 37688, 37689, 37690, 37691, 37692, 37693, 37694, 37695, 37696, 37697, 37698, 37699, 37700, 37701, 37702, 37703, 37704, 37705, 37706, 37707, 37708, 37709, 37710, 37711, 37712, 37713, 37714, 37715, 37716, 37719, 37720, 37721, 37722, 37723, 37724, 37725, 37726, 37727, 37728, 37729, 37730, 37731, 37732, 37733, 37734, 37735, 37736, 37737, 37738, 37739, 37740, 37741, 37743, 37744, 37745, 37747, 37750, 37756, 37757, 37758, 37759, 37760, 37761, 37762, 37763, 37764, 37765, 37766, 37767, 37768, 37769, 37770, 37771, 37772, 37773, 37774, 37775, 37776, 37777, 37778, 37779, 37780, 37781, 37782, 37783, 37785, 37786, 37787, 37788, 37789, 37790, 37791, 37792, 37793, 37794, 37795, 37796, 37797, 37798, 37799, 37800, 37801, 37802, 37803, 37804, 37805, 37806, 37807, 37808, 37809, 37810, 37811, 37812, 37813, 37814, 37815, 37816, 37817, 37818, 37819, 37820, 37821, 37822, 37823, 37824, 37825, 37826, 37827, 37828, 37829, 37830, 37831, 37832, 37833, 37834, 37835, 37836, 37837, 37838, 37839, 37840, 37841, 37842, 37843, 37844, 37845, 37846, 37847, 37848, 37850, 37851, 37852, 37854, 37855, 37856, 37857, 37858, 37859, 37860, 37862, 37863, 37864, 37865, 37866, 37867, 37868, 37869, 37870, 37871, 37872, 37873, 37874, 37875, 37876, 37877, 37878, 37879, 37880, 37881, 37882, 37883, 37884, 37885, 37886, 37887, 37888, 37889, 37890, 37891, 37892, 37893, 37894, 37895, 37896, 37897, 37899, 37900, 37901, 37902, 37903, 37904, 37905, 37906, 37907, 37908, 37909, 37910, 37911, 37912, 37913, 37914, 37915, 37916, 37918, 37920, 37921, 37922, 37923, 37924, 37925, 37926, 37927, 37928, 37929, 37930, 37931, 37932, 37933, 37934, 37935, 37936, 37937, 37938, 37939, 37940, 37941, 37942, 37943, 37944, 37945, 37946, 37947, 37948, 37949, 37950, 37951, 37952, 37953, 37954, 37955, 37956, 37957, 37958, 37959, 37960, 37961, 37962, 37963, 37964, 37965, 37966, 37967, 37968, 37969, 37970, 37972, 37973, 37974, 37975, 37976, 37977, 37978, 37979, 37980, 37981, 37982, 37983, 37984, 37985, 37986, 37987, 37988, 37989, 37990, 37991, 37992, 37993, 37994, 37995, 37996, 37997, 37998, 37999, 38000, 38001, 38002, 38003, 38004, 38005, 38006, 38007, 38008, 38009, 38010, 38011, 38012, 38013, 38014, 38015, 38016, 38017, 38018, 38019, 38020, 38021, 38024, 38025, 38026, 38027, 38028, 38029, 38030, 38032, 38033, 38034, 38035, 38036, 38037, 38038, 38039, 38040, 38041, 38042, 38043, 38044, 38045, 38046, 38047, 38048, 38049, 38050, 38051, 38052, 38053, 38054, 38055, 38056, 38057, 38058, 38059, 38060, 38061, 38062, 38063, 38064, 38065, 38066, 38067, 38068, 38069, 38070, 38071, 38072, 38073, 38074, 38075, 38076, 38077, 38078, 38079, 38080, 38081, 38082, 38083, 38084, 38085, 38086, 38087, 38088, 38089, 38090, 38091, 38092, 38093, 38094, 38095, 38096, 38097, 38098, 38099, 38100, 38101, 38102, 38103, 38104, 38105, 38106, 38107, 38108, 38110, 38111, 38112, 38116, 38117, 38118, 38119, 38120, 38121, 38122, 38123, 38124, 38125, 38126, 38127, 38128, 38129, 38130, 38131, 38132, 38133, 38134, 38135, 38136, 38137, 38138, 38139, 38140, 38141, 38142, 38143, 38144, 38145, 38146, 38147, 38148, 38149, 38150, 38152, 38153, 38154, 38155, 38156, 38157, 38158, 38159, 38160, 38161, 38162, 38163, 38164, 38165, 38166, 38167, 38168, 38169, 38170, 38171, 38172, 38173, 38174, 38175, 38176, 38177, 38178, 38179, 38180, 38181, 38182, 38183, 38184, 38185, 38186, 38187, 38188, 38189, 38190, 38191, 38192, 38193, 38194, 38195, 38196, 38200, 38201, 38202, 38204, 38206, 38210, 38212, 38213, 38214, 38215, 38216, 38217, 38218, 38219, 38220, 38221, 38222, 38223, 38224, 38225, 38226, 38227, 38228, 38229, 38230, 38231, 38232, 38233, 38234, 38235, 38236, 38237, 38238, 38239, 38240, 38241, 38242, 38243, 38244, 38245, 38246, 38247, 38248, 38249, 38250, 38251, 38253, 38254, 38255, 38256, 38257, 38258, 38259, 38260, 38261, 38262, 38263, 38264, 38265, 38266, 38269, 38270, 38271, 38274, 38275, 38276, 38277, 38278, 38279, 38280, 38281, 38282, 38283, 38284, 38285, 38286, 38287, 38288, 38289, 38290, 38291, 38292, 38293, 38295, 38300, 38303, 38304, 38305, 38306, 38307, 38308, 38309, 38310, 38311, 38312, 38313, 38314, 38315, 38316, 38317, 38318, 38319, 38320, 38321, 38322, 38323, 38324, 38325, 38326, 38327, 38328, 38329, 38330, 38331, 38332, 38333, 38334, 38335, 38336, 38337, 38338, 38339, 38340, 38341, 38342, 38343, 38344, 38345, 38346, 38347, 38348, 38349, 38350, 38351, 38352, 38353, 38354, 38355, 38356, 38357, 38358, 38359, 38360, 38361, 38363, 38364, 38365, 38366, 38367, 38368, 38369, 38370, 38371, 38372, 38373, 38374, 38375, 38376, 38377, 38378, 38379, 38380, 38381, 38382, 38383, 38384, 38385, 38386, 38387, 38388, 38389, 38390, 38391, 38392, 38393, 38394, 38395, 38396, 38397, 38398, 38399, 38400, 38401, 38402, 38403, 38404, 38405, 38406, 38407, 38408, 38409, 38410, 38411, 38412, 38413, 38414, 38415, 38416, 38417, 38418, 38419, 38420, 38421, 38422, 38423, 38424, 38425, 38426, 38427, 38428, 38429, 38430, 38432, 38433, 38434, 38436, 38437, 38438, 38439, 38440, 38441, 38442, 38443, 38444, 38445, 38450, 38451, 38452, 38453, 38454, 38455, 38456, 38457, 38458, 38459, 38460, 38461, 38462, 38463, 38464, 38465, 38466, 38467, 38469, 38470, 38471, 38472, 38473, 38474, 38475, 38476, 38477, 38478, 38479, 38480, 38481, 38482, 38483, 38484, 38485, 38486, 38487, 38488, 38489, 38490, 38491, 38492, 38493, 38494, 38495, 38496, 38497, 38498, 38499, 38500, 38501, 38502, 38503, 38504, 38505, 38506, 38507, 38508, 38509, 38510, 38511, 38512, 38513, 38514, 38515, 38516, 38517, 38518, 38519, 38520, 38521, 38522, 38523, 38524, 38525, 38526, 38527, 38528, 38529, 38530, 38531, 38532, 38533, 38534, 38535, 38536, 38537, 38538, 38539, 38540, 38541, 38542, 38543, 38544, 38545, 38547, 38548, 38549, 38550, 38551, 38552, 38553, 38554, 38555, 38556, 38558, 38559, 38560, 38561, 38562, 38563, 38564, 38565, 38566, 38567, 38568, 38569, 38570, 38571, 38572, 38573, 38574, 38575, 38576, 38577, 38578, 38579, 38580, 38581, 38582, 38583, 38584, 38585, 38586, 38587, 38588, 38589, 38590, 38592, 38595, 38596, 38597, 38600, 38601, 38602, 38603, 38604, 38605, 38606, 38607, 38608, 38609, 38610, 38612, 38613, 38614, 38615, 38616, 38617, 38618, 38619, 38620, 38621, 38622, 38623, 38624, 38625, 38626, 38627, 38628, 38629, 38630, 38631, 38632, 38633, 38634, 38635, 38636, 38637, 38638, 38639, 38640, 38641, 38642, 38643, 38644, 38645, 38646, 38649, 38650, 38651, 38652, 38653, 38654, 38655, 38656, 38657, 38658, 38659, 38660, 38661, 38662, 38663, 38664, 38665, 38666, 38667, 38668, 38670, 38671, 38672, 38673, 38674, 38675, 38676, 38677, 38678, 38679, 38680, 38681, 38682, 38683, 38684, 38685, 38686, 38687, 38688, 38689, 38690, 38691, 38692, 38693, 38694, 38695, 38697, 38698, 38699, 38700, 38701, 38703, 38704, 38705, 38706, 38707, 38708, 38709, 38710, 38711, 38713, 38714, 38716, 38717, 38719, 38720, 38721, 38722, 38723, 38724, 38725, 38726, 38727, 38728, 38729, 38730, 38731, 38732, 38733, 38734, 38735, 38736, 38737, 38738, 38739, 38740, 38741, 38742, 38743, 38744, 38745, 38746, 38747, 38748, 38749, 38750, 38751, 38752, 38754, 38755, 38756, 38757, 38758, 38759, 38760, 38761, 38762, 38763, 38764, 38765, 38766, 38767, 38768, 38769, 38770, 38771, 38772, 38773, 38774, 38775, 38776, 38777, 38778, 38779, 38780, 38781, 38782, 38783, 38784, 38786, 38787, 38788, 38789, 38790, 38791, 38792, 38793, 38794, 38795, 38797, 38798, 38799, 38800, 38801, 38802, 38803, 38804, 38805, 38806, 38807, 38808, 38809, 38810, 38811, 38812, 38813, 38814, 38815, 38816, 38817, 38818, 38819, 38820, 38828, 38829, 38830, 38831, 38832, 38833, 38834, 38835, 38836, 38837, 38838, 38839, 38840, 38841, 38842, 38843, 38844, 38845, 38846, 38847, 38848, 38849, 38850, 38851, 38852, 38853, 38854, 38855, 38856, 38857, 38858, 38859, 38860, 38861, 38862, 38863, 38864, 38865, 38866, 38867, 38868, 38869, 38870, 38871, 38872, 38874, 38875, 38876, 38877, 38878, 38880, 38881, 38882, 38883, 38884, 38885, 38886, 38887, 38888, 38889, 38890, 38891, 38892, 38893, 38894, 38895, 38896, 38897, 38898, 38899, 38900, 38901, 38902, 38903, 38904, 38905, 38906, 38907, 38908, 38909, 38910, 38911, 38912, 38913, 38914, 38915, 38916, 38917, 38918, 38919, 38920, 38921, 38922, 38923, 38924, 38925, 38926, 38927, 38928, 38929, 38930, 38931, 38932, 38933, 38934, 38935, 38936, 38937, 38938, 38939, 38940, 38941, 38942, 38943, 38944, 38945, 38946, 38947, 38948, 38949, 38950, 38951, 38952, 38953, 38954, 38955, 38956, 38957, 38958, 38959, 38960, 38961, 38962, 38963, 38964, 38965, 38966, 38967, 38968, 38969, 38970, 38971, 38972, 38973, 38974, 38975, 38976, 38977, 38980, 38981, 38983, 38984, 38988, 38989, 38990, 38991, 38992, 38993, 38994, 38995, 38996, 38997, 38998, 38999, 39000, 39001, 39002, 39003, 39004, 39005, 39006, 39008, 39009, 39010, 39011, 39012, 39017, 39018, 39019, 39020, 39021, 39022, 39023, 39024, 39025, 39026, 39027, 39028, 39029, 39030, 39031, 39032, 39033, 39034, 39035, 39036, 39037, 39038, 39039, 39041, 39042, 39046, 39047, 39048, 39049, 39050, 39052, 39053, 39054, 39055, 39056, 39057, 39060, 39066, 39067, 39069, 39070, 39071, 39072, 39073, 39074, 39075, 39076, 39077, 39079, 39080, 39081, 39082, 39083, 39084, 39085, 39086, 39087, 39088, 39089, 39090, 39091, 39092, 39093, 39094, 39095, 39096, 39097, 39098, 39099, 39100, 39101, 39102, 39103, 39104, 39105, 39106, 39107, 39108, 39109, 39110, 39111, 39112, 39113, 39114, 39115, 39116, 39117, 39118, 39119, 39120, 39121, 39122, 39123, 39124, 39125, 39126, 39127, 39128, 39129, 39130, 39131, 39132, 39133, 39134, 39135, 39136, 39137, 39138, 39139, 39140, 39141, 39142, 39144, 39145, 39146, 39147, 39148, 39149, 39150, 39151, 39152, 39153, 39154, 39155, 39156, 39157, 39158, 39159, 39160, 39161, 39162, 39163, 39164, 39165, 39166, 39167, 39168, 39169, 39170, 39171, 39172, 39173, 39174, 39175, 39176, 39177, 39178, 39179, 39180, 39181, 39182, 39183, 39184, 39185, 39186, 39187, 39188, 39189, 39190, 39191, 39192, 39193, 39194, 39195, 39196, 39197, 39198, 39199, 39200, 39201, 39202, 39203, 39204, 39205, 39206, 39207, 39208, 39209, 39210, 39211, 39212, 39213, 39214, 39215, 39216, 39217, 39218, 39219, 39220, 39221, 39222, 39223, 39224, 39226, 39227, 39228, 39230, 39231, 39232, 39233, 39234, 39235, 39236, 39237, 39239, 39240, 39241, 39243, 39244, 39246, 39247, 39248, 39249, 39250, 39251, 39252, 39253, 39254, 39256, 39257, 39258, 39259, 39260, 39262, 39263, 39264, 39265, 39266, 39267, 39268, 39269, 39270, 39271, 39272, 39274, 39275, 39276, 39277, 39278, 39279, 39280, 39282, 39283, 39284, 39285, 39286, 39287, 39288, 39289, 39290, 39291, 39292, 39294, 39295, 39296, 39297, 39298, 39299, 39300, 39301, 39302, 39303, 39304, 39305, 39306, 39307, 39308, 39310, 39316, 39317, 39318, 39319, 39320, 39321, 39322, 39323, 39324, 39325, 39326, 39327, 39328, 39329, 39330, 39331, 39332, 39333, 39334, 39335, 39336, 39337, 39338, 39339, 39340, 39341, 39342, 39343, 39344, 39345, 39346, 39348, 39349, 39351, 39355, 39356, 39357, 39358, 39359, 39360, 39361, 39364, 39365, 39366, 39367, 39368, 39372, 39374, 39375, 39376, 39378, 39379, 39381, 39383, 39385, 39386, 39387, 39388, 39390, 39392, 39400, 39410, 39411, 39412, 39416, 39419, 39420, 39421, 39424, 39425, 39426, 39427, 39428, 39429, 39430, 39431, 39432, 39433, 39434, 39435, 39436, 39437, 39438, 39439, 39440, 39441, 39442, 39443, 39444, 39445, 39446, 39447, 39448, 39449, 39450, 39451, 39452, 39453, 39455, 39456, 39457, 39458, 39459, 39460, 39461, 39462, 39463, 39464, 39465, 39466, 39467, 39468, 39469, 39470, 39471, 39472, 39473, 39474, 39475, 39476, 39477, 39478, 39479, 39480, 39481, 39482, 39483, 39484, 39485, 39486, 39487, 39488, 39489, 39490, 39491, 39492, 39493, 39498, 39500, 39501, 39502, 39503, 39504, 39505, 39506, 39507, 39508, 39509, 39510, 39511, 39512, 39513, 39514, 39515, 39516, 39517, 39518, 39519, 39520, 39521, 39522, 39523, 39524, 39525, 39526, 39527, 39528, 39529, 39530, 39531, 39532, 39533, 39534, 39535, 39536, 39537, 39538, 39539, 39540, 39541, 39542, 39543, 39544, 39545, 39546, 39547, 39549, 39550, 39551, 39552, 39553, 39554, 39555, 39556, 39557, 39558, 39559, 39560, 39561, 39562, 39563, 39564, 39565, 39566, 39567, 39568, 39569, 39570, 39571, 39572, 39573, 39574, 39575, 39576, 39577, 39578, 39579, 39580, 39581, 39582, 39583, 39584, 39585, 39586, 39587, 39588, 39590, 39591, 39592, 39593, 39594, 39596, 39597, 39598, 39600, 39601, 39602, 39603, 39604, 39605, 39606, 39607, 39608, 39609, 39610, 39611, 39612, 39613, 39614, 39615, 39616, 39617, 39618, 39619, 39620, 39621, 39622, 39623, 39624, 39625, 39626, 39627, 39628, 39629, 39630, 39631, 39632, 39633, 39634, 39635, 39636, 39637, 39638, 39639, 39640, 39641, 39642, 39643, 39644, 39645, 39646, 39647, 39648, 39649, 39650, 39652, 39653, 39654, 39656, 39657, 39658, 39659, 39660, 39661, 39662, 39663, 39664, 39665, 39666, 39667, 39668, 39669, 39670, 39671, 39672, 39673, 39674, 39675, 39676, 39677, 39678, 39679, 39680, 39681, 39682, 39683, 39684, 39685, 39686, 39687, 39688, 39690, 39691, 39692, 39693, 39694, 39695, 39696, 39697, 39698, 39699, 39700, 39701, 39702, 39703, 39704, 39705, 39706, 39707, 39708, 39709, 39710, 39711, 39712, 39713, 39714, 39715, 39716, 39717, 39718, 39726, 39728, 39729, 39731, 39732, 39733, 39735, 39736, 114303, 114304, 114307, 114308, 114311, 114312, 114314, 114315, 114316, 114317, 114320, 114322, 114323, 114324, 114325, 114328, 114329, 114330, 114331, 114337, 114338, 114339, 114341, 114342, 114343, 114344, 114345, 114346, 114349, 114350, 114352, 114353, 114355, 114356, 114361, 114362, 114365, 114366, 114369, 114370, 114372, 114373, 114374, 114375, 114379, 114380, 114383, 114384, 114387, 114388, 114393, 114394, 114398, 114399, 114402, 114403, 114404, 114405, 114409, 114410, 114413, 114417, 114418, 114419, 114420, 114423, 114424, 114425, 114426, 114431, 114435, 114436, 114442, 114443, 114446, 114447, 114448, 114449, 114450, 114451, 114452, 114454, 114456, 114459, 114460, 114461, 114462, 114463, 114466, 114467, 114468, 114469, 114470, 114471, 114472, 114473, 114475, 114479, 114480, 114485, 114486, 114487, 114488, 114489, 114490, 114493, 114494, 114497, 114498, 114499, 114500, 114502, 114503, 114504, 114505, 114506, 114507, 114508, 114509, 114510, 114511, 114514, 114515, 114517, 114518, 114519, 114522, 114523, 114525, 114527, 114528, 114531, 114532, 114535, 114536, 114537, 114538, 114543, 114544, 114547, 114548, 114550, 114551, 114554, 114555, 114556, 114557, 114559, 114561, 114562, 114563, 114565, 114567, 114568, 114570, 114571, 114572, 114573, 114574, 114575, 114578, 114582, 114583, 114584, 114585, 114589, 114590, 114591, 114596, 114597, 114601, 114602, 114603, 114604, 114605, 114607, 114611, 114612, 114614, 114615, 114618, 114619, 114622, 114623, 114626, 114627, 114628, 114629, 114630, 114631, 114632, 114633, 114635, 114636, 114639, 114640, 114643, 114644, 114647, 114648, 114649, 114650, 114651, 114652, 114654, 114655, 114658, 114659, 114664, 114665, 114668, 114669, 114671, 114672, 114673, 114674, 114675, 114676, 114677, 114678, 114679, 114680, 114683, 114685, 114686, 114692, 114693, 114694, 114695, 114696, 114697, 114698, 114699, 114700, 114701, 114702, 114706, 114707, 114708, 114710, 114711, 114713, 114714, 114717, 114718, 114721, 114722, 114724, 114725, 114730, 114731, 114732, 114733, 114735, 114736, 114737, 114739, 114740); totals from the merged tree. The rig's tree at dcb69431100c. Crash records replayed at main's head: race_board: promote exit 0. Retired echoes not re-banked: 2.
  de_aztec 79 (Germany): 2817 entries, 9936 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3314 run records, 68,688,122 children (seeds 39730, 39732, 39733, 39735, 39740, 39746, 39747, 39748, 39749, 39750, 39751, 39752, 39753, 39754, 39755, 39756, 39757, 39758, 39759, 39760, 39761, 39762, 39763, 39764, 39765, 39766, 39767, 39768, 39769, 39770, 39771, 39772, 39773, 39774, 39780, 39789, 39790, 39791, 39792, 39793, 39794, 39795, 39796, 39797, 39798, 39799, 39800, 39801, 39802, 39803, 39804, 39805, 39806, 39808, 39809, 39810, 39811, 39812, 39818, 39819, 39820, 39821, 39822, 39823, 39824, 39825, 39826, 39827, 39828, 39829, 39830, 39831, 39832, 39833, 39834, 39835, 39836, 39837, 39838, 39839, 39840, 39841, 39842, 39843, 39844, 39845, 39846, 39847, 39848, 39849, 39850, 39851, 39852, 39853, 39854, 39855, 39856, 39857, 39858, 39859, 39860, 39862, 39863, 39864, 39865, 39866, 39867, 39868, 39869, 39870, 39871, 39872, 39873, 39874, 39875, 39876, 39877, 39878, 39879, 39880, 39881, 39882, 39883, 39884, 39885, 39886, 39887, 39888, 39889, 39890, 39891, 39892, 39893, 39894, 39895, 39896, 39897, 39898, 39899, 39900, 39901, 39902, 39903, 39904, 39905, 39906, 39907, 39908, 39909, 39910, 39912, 39914, 39915, 39916, 39917, 39918, 39919, 39920, 39921, 39922, 39923, 39924, 39925, 39926, 39927, 39928, 39929, 39930, 39931, 39932, 39933, 39934, 39936, 39940, 39944, 39946, 39947, 39948, 39949, 39950, 39951, 39952, 39954, 39955, 39956, 39957, 39958, 39959, 39960, 39961, 39962, 39963, 39964, 39965, 39966, 39967, 39968, 39969, 39970, 39971, 39972, 39973, 39974, 39975, 39976, 39977, 39978, 39979, 39980, 39981, 39982, 39983, 39984, 39985, 39986, 39988, 39989, 39990, 39991, 39992, 39994, 39995, 39996, 39997, 39998, 39999, 40000, 40001, 40002, 40003, 40004, 40005, 40006, 40007, 40008, 40009, 40010, 40011, 40012, 40013, 40014, 40015, 40016, 40017, 40018, 40019, 40020, 40021, 40022, 40023, 40024, 40025, 40026, 40027, 40028, 40029, 40030, 40031, 40032, 40036, 40040, 40041, 40043, 40044, 40045, 40046, 40047, 40048, 40050, 40051, 40052, 40054, 40060, 40061, 40062, 40063, 40064, 40065, 40066, 40067, 40068, 40069, 40070, 40071, 40072, 40073, 40074, 40075, 40076, 40077, 40078, 40080, 40081, 40082, 40083, 40085, 40086, 40087, 40088, 40089, 40090, 40091, 40092, 40093, 40094, 40095, 40096, 40097, 40098, 40100, 40102, 40103, 40104, 40105, 40106, 40107, 40108, 40109, 40110, 40112, 40113, 40114, 40115, 40116, 40117, 40118, 40119, 40120, 40121, 40122, 40123, 40124, 40125, 40126, 40127, 40128, 40129, 40130, 40131, 40132, 40133, 40134, 40135, 40136, 40137, 40138, 40139, 40140, 40149, 40150, 40151, 40152, 40153, 40154, 40155, 40156, 40157, 40158, 40159, 40160, 40161, 40162, 40163, 40164, 40165, 40166, 40167, 40168, 40169, 40170, 40171, 40172, 40173, 40174, 40175, 40176, 40177, 40179, 40180, 40182, 40183, 40184, 40185, 40186, 40187, 40188, 40189, 40190, 40191, 40192, 40193, 40194, 40195, 40196, 40197, 40198, 40199, 40200, 40202, 40203, 40204, 40205, 40206, 40207, 40208, 40209, 40210, 40211, 40212, 40213, 40214, 40215, 40216, 40218, 40220, 40221, 40222, 40223, 40224, 40225, 40226, 40227, 40228, 40229, 40230, 40231, 40232, 40233, 40234, 40235, 40236, 40237, 40238, 40239, 40240, 40250, 40251, 40253, 40254, 40255, 40256, 40257, 40258, 40259, 40260, 40261, 40262, 40263, 40264, 40268, 40269, 40270, 40272, 40273, 40274, 40275, 40276, 40277, 40278, 40279, 40280, 40281, 40282, 40283, 40284, 40285, 40286, 40287, 40288, 40289, 40290, 40291, 40292, 40293, 40294, 40295, 40296, 40297, 40298, 40299, 40300, 40301, 40302, 40303, 40304, 40305, 40306, 40307, 40308, 40309, 40310, 40311, 40312, 40313, 40314, 40315, 40316, 40317, 40319, 40320, 40321, 40322, 40323, 40325, 40326, 40327, 40328, 40329, 40330, 40331, 40332, 40333, 40334, 40335, 40336, 40337, 40339, 40340, 40341, 40342, 40343, 40344, 40345, 40346, 40347, 40348, 40349, 40350, 40351, 40352, 40353, 40354, 40355, 40356, 40357, 40358, 40359, 40360, 40361, 40362, 40363, 40364, 40365, 40366, 40367, 40368, 40369, 40370, 40371, 40372, 40373, 40375, 40376, 40377, 40378, 40379, 40380, 40381, 40382, 40383, 40384, 40385, 40386, 40387, 40388, 40389, 40390, 40391, 40392, 40393, 40394, 40395, 40396, 40397, 40398, 40399, 40400, 40401, 40402, 40403, 40404, 40406, 40407, 40408, 40409, 40410, 40411, 40412, 40413, 40414, 40415, 40416, 40417, 40418, 40419, 40420, 40421, 40422, 40423, 40424, 40425, 40426, 40427, 40428, 40429, 40430, 40431, 40432, 40433, 40436, 40438, 40440, 40441, 40444, 40447, 40450, 40451, 40452, 40453, 40454, 40455, 40456, 40457, 40458, 40459, 40460, 40461, 40462, 40463, 40464, 40465, 40466, 40467, 40468, 40469, 40470, 40471, 40472, 40473, 40474, 40475, 40476, 40477, 40478, 40479, 40480, 40481, 40482, 40483, 40484, 40485, 40486, 40487, 40488, 40489, 40490, 40491, 40492, 40493, 40494, 40495, 40496, 40497, 40498); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at d069e7ba1653. Retired echoes not re-banked: 3.
  de_aztec 80 (Germany): 2831 entries, 9936 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1626 run records, 34,044,143 children (seeds 40500, 40501, 40502, 40503, 40504, 40505, 40506, 40507, 40508, 40509, 40510, 40511, 40512, 40513, 40514, 40515, 40516, 40517, 40518, 40519, 40520, 40521, 40522, 40523, 40524, 40525, 40526, 40527, 40528, 40529, 40530, 40531, 40532, 40533, 40534, 40535, 40536, 40537, 40538, 40539, 40540, 40543, 40544, 40545, 40546, 40547, 40548, 40550, 40551, 40552, 40553, 40554, 40555, 40556, 40557, 40558, 40559, 40560, 40561, 40562, 40563, 40564, 40565, 40566, 40567, 40568, 40569, 40570, 40571, 40573, 40574, 40575, 40576, 40578, 40579, 40580, 40581, 40584, 40585, 40586, 40587, 40588, 40589, 40590, 40591, 40592, 40593, 40594, 40595, 40596, 40597, 40598, 40599, 40600, 40601, 40602, 40603, 40604, 40606, 40607, 40608, 40609, 40610, 40611, 40612, 40613, 40614, 40615, 40616, 40617, 40618, 40619, 40620, 40621, 40622, 40623, 40624, 40625, 40626, 40627, 40628, 40629, 40630, 40631, 40632, 40633, 40634, 40635, 40636, 40637, 40638, 40639, 40640, 40641, 40642, 40643, 40644, 40645, 40646, 40647, 40648, 40649, 40650, 40651, 40652, 40653, 40654, 40655, 40656, 40657, 40658, 40659, 40660, 40661, 40662, 40663, 40664, 40665, 40666, 40667, 40668, 40669, 40670, 40671, 40673, 40675, 40676, 40679, 40680, 40682, 40683, 40684, 40685, 40686, 40687, 40688, 40689, 40690, 40691, 40692, 40693, 40694, 40695, 40696, 40697, 40698, 40699, 40700, 40701, 40702, 40703, 40704, 40705, 40706, 40707, 40709, 40710, 40712, 40714, 40715, 40716, 40717, 40718, 40719, 40720, 40721, 40722, 40723, 40724, 40725, 40726, 40727, 40728, 40729, 40730, 40731, 40732, 40733, 40734, 40735, 40736, 40737, 40738, 40739, 40740, 40741, 40742, 40743, 40744, 40745, 40746, 40747, 40748, 40750, 40751, 40752, 40753, 40754, 40758, 40759, 40760, 40761, 40762, 40763, 40764, 40767, 40768, 40770, 40771, 40772, 40773, 40774, 40775, 40776, 40777, 40778, 40779, 40780, 40781, 40782, 40783, 40784, 40785, 40786, 40787, 40788, 40789, 40790, 40791, 40792, 40793, 40794, 40795, 40796, 40797, 40798, 40799, 40800, 40801, 40802, 40803, 40804, 40806, 40807, 40808, 40809, 40810, 40811, 40812, 40813, 40814, 40815, 40817, 40818, 40820, 40821, 40823, 40824, 40825, 40826, 40830, 40831, 40832, 40833, 40834, 40835, 40836, 40837, 40838, 40839, 40840, 40841, 40842, 40843, 40844, 40845, 40846, 40847, 40848, 40849, 40850, 40851, 40852, 40853, 40854, 40855, 40856, 40857, 40858, 40859, 40860, 40861, 40862, 40863, 40864, 40865, 40866, 40867, 40868, 40869, 40870, 40871, 40872, 40873, 40874, 40875, 40876, 40877, 40878, 40879, 40880, 40881, 40882, 40883, 40884, 40885, 40886, 40887, 40888, 40889, 40890, 40891); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at 5470fa43e5c5. Retired echoes not re-banked: 3.
  de_aztec 81 (Germany): 2855 entries, 9936 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3665 run records, 67,401,850 children (seeds 40890, 40891, 40893, 40894, 40895, 40896, 40897, 40898, 40899, 40900, 40901, 40902, 40904, 40907, 40908, 40909, 40910, 40911, 40913, 40914, 40915, 40916, 40917, 40918, 40920, 40921, 40922, 40923, 40924, 40925, 40926, 40927, 40928, 40929, 40930, 40931, 40932, 40933, 40934, 40935, 40936, 40937, 40938, 40939, 40940, 40941, 40942, 40943, 40944, 40945, 40946, 40947, 40948, 40949, 40950, 40951, 40952, 40953, 40954, 40955, 40956, 40957, 40958, 40959, 40960, 40961, 40962, 40963, 40964, 40965, 40966, 40967, 40968, 40969, 40970, 40971, 40972, 40973, 40974, 40975, 40976, 40977, 40978, 40979, 40980, 40982, 40983, 40984, 40985, 40986, 40987, 40988, 40990, 40991, 40992, 40993, 40994, 40995, 40996, 40997, 40998, 40999, 41000, 41001, 41002, 41003, 41004, 41005, 41006, 41007, 41008, 41009, 41010, 41011, 41012, 41013, 41014, 41015, 41016, 41017, 41018, 41019, 41020, 41021, 41022, 41023, 41024, 41025, 41026, 41027, 41028, 41029, 41030, 41031, 41032, 41033, 41034, 41035, 41036, 41037, 41038, 41039, 41040, 41041, 41042, 41043, 41044, 41045, 41046, 41047, 41048, 41049, 41050, 41051, 41052, 41053, 41054, 41055, 41056, 41057, 41058, 41059, 41060, 41061, 41062, 41063, 41065, 41066, 41067, 41068, 41069, 41070, 41071, 41072, 41073, 41074, 41075, 41076, 41077, 41078, 41079, 41080, 41081, 41082, 41083, 41085, 41086, 41089, 41090, 41091, 41092, 41093, 41094, 41095, 41096, 41097, 41098, 41100, 41101, 41102, 41103, 41104, 41105, 41110, 41113, 41114, 41115, 41116, 41117, 41118, 41119, 41120, 41121, 41122, 41124, 41125, 41126, 41127, 41128, 41130, 41131, 41132, 41133, 41134, 41135, 41136, 41137, 41138, 41139, 41140, 41141, 41142, 41143, 41144, 41145, 41146, 41147, 41148, 41149, 41150, 41151, 41152, 41153, 41154, 41155, 41156, 41157, 41158, 41159, 41160, 41161, 41162, 41163, 41164, 41165, 41166, 41167, 41168, 41169, 41170, 41171, 41172, 41173, 41174, 41175, 41176, 41177, 41178, 41179, 41180, 41181, 41182, 41183, 41190, 41191, 41192, 41194, 41195, 41196, 41198, 41199, 41200, 41201, 41202, 41203, 41204, 41205, 41206, 41207, 41208, 41209, 41210, 41211, 41212, 41213, 41214, 41215, 41216, 41217, 41218, 41219, 41220, 41221, 41222, 41223, 41224, 41225, 41226, 41227, 41228, 41229, 41230, 41233, 41234, 41236, 41240, 41244, 41245, 41246, 41247, 41248, 41249, 41250, 41251, 41252, 41253, 41254, 41255, 41256, 41257, 41258, 41259, 41260, 41261, 41262, 41263, 41264, 41265, 41266, 41267, 41268, 41269, 41270, 41271, 41272, 41273, 41275, 41276, 41277, 41278, 41279, 41280, 41284, 41287, 41288, 41289, 41290, 41291, 41292, 41293, 41294, 41295, 41296, 41297, 41298, 41299, 41300, 41301, 41302, 41303, 41304, 41330, 41332, 41333, 41334, 41335, 41336, 41337, 41338, 41339, 41340, 41341, 41342, 41343, 41344, 41345, 41347, 41348, 41349, 41350, 41351, 41352, 41353, 41354, 41355, 41356, 41357, 41358, 41359, 41360, 41361, 41362, 41363, 41364, 41365, 41366, 41367, 41368, 41369, 41370, 41371, 41372, 41373, 41374, 41375, 41376, 41377, 41378, 41379, 41380, 41381, 41382, 41383, 41384, 41385, 41386, 41387, 41388, 41389, 41390, 41391, 41392, 41393, 41394, 41395, 41396, 41397, 41398, 41399, 41400, 41401, 41402, 41403, 41404, 41405, 41406, 41407, 41408, 41409, 41410, 41413, 41414, 41416, 41417, 41418, 41419, 41420, 41422, 41423, 41424, 41425, 41429, 41430, 41431, 41433, 41434, 41436, 41438, 41439, 41440, 41441, 41442, 41443, 41444, 41445, 41446, 41447, 41448, 41449, 41450, 41451, 41452, 41453, 41454, 41455, 41456, 41457, 41459, 41460, 41461, 41462, 41463, 41464, 41465, 41466, 41467, 41468, 41469, 41470, 41471, 41472, 41473, 41474, 41475, 41476, 41477, 41478, 41479, 41480, 41481, 41482, 41483, 41484, 41485, 41486, 41487, 41488, 41489, 41490, 41491, 41492, 41493, 41494, 41495, 41496, 41497, 41498, 41499, 41500, 41501, 41502, 41503, 41504, 41505, 41506, 41507, 41508, 41509, 41510, 41511, 41512, 41513, 41514, 41515, 41516, 41517, 41518, 41519, 41520, 41521, 41522, 41523, 41524, 41525, 41526, 41527, 41528, 41529, 41530, 41531, 41532, 41533, 41534, 41535, 41536, 41537, 41538, 41539, 41540, 41541, 41542, 41543, 41544, 41545, 41546, 41547, 41548, 41549, 41550, 41551, 41552, 41553, 41554, 41555, 41556, 41557, 41558, 41559, 41560, 41561, 41562, 41563, 41564, 41565, 41566, 41567, 41568, 41569, 41570, 41571, 41572, 41573, 41574, 41575, 41576, 41577, 41578, 41579, 41580, 41583, 41584, 41585, 41590, 41591, 41592, 41593, 41594, 41595, 41596, 41597, 41598, 41599, 41600, 41601, 41602, 41603, 41604, 41605, 41606, 41607, 41608, 41609, 41610, 41611, 41612, 41613, 41614, 41615, 41616, 41617, 41618, 41619, 41620, 41621, 41623, 41624, 41625, 41626, 41627, 41629, 41630, 41631, 41632, 41633, 41634, 41635, 41636, 41637, 41638, 41639, 41640, 41641, 41642, 41643, 41644, 41645, 41646, 41647, 41648, 41649, 41650, 41651, 41652, 41653, 41654, 41655, 41656, 41657, 41658, 41660, 41661, 41663, 41664, 41665, 41666, 41667, 41668, 41669, 41670, 41671, 41673, 41674, 41675, 41676, 41677, 41678, 41679, 41680, 41681, 41682, 41683, 41684, 41685, 41686, 41687, 41688, 41689, 41690, 41691, 41692, 41693, 41694, 41695, 41696, 41697, 41698, 41700, 41702, 41703, 41704, 114747, 114748, 114749, 114751, 114752, 114755, 114756, 114761, 114762, 114763, 114764, 114769, 114771, 114772, 114774, 114775, 114776, 114778, 114779, 114780, 114781, 114784, 114785, 114788, 114790, 114791, 114792, 114793, 114794, 114795, 114796, 114797, 114799, 114800, 114801, 114802, 114806, 114807, 114811, 114813, 114815, 114816, 114818, 114819, 114820, 114821, 114823, 114824, 114827, 114828, 114831, 114832, 114835, 114836, 114839, 114840, 114842, 114843, 114844, 114845, 114847, 114848, 114849, 114850, 114853, 114854, 114856, 114857, 114860, 114861, 114865, 114866, 114871, 114872, 114876, 114877, 114878, 114880, 114881, 114884, 114885, 114888, 114889, 114890, 114891, 114892, 114893, 114895, 114896, 114897, 114899, 114900, 114901, 114904, 114905, 114906, 114907, 114908, 114909, 114910, 114911, 114912, 114913, 114915, 114916, 114923, 114924, 114925, 114926, 114927, 114928, 114929, 114930, 114931, 114932); totals from the merged tree. Crash events in the banked runs: 4584. The rig's tree at 39981f44b3b8. Retired echoes not re-banked: 3.
  de_aztec 82 (Germany): 2867 entries, 9937 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3242 run records, 69,612,683 children (seeds 41700, 41701, 41702, 41704, 41707, 41708, 41709, 41710, 41711, 41712, 41713, 41714, 41715, 41716, 41717, 41718, 41719, 41720, 41721, 41722, 41723, 41724, 41725, 41726, 41727, 41728, 41729, 41730, 41733, 41734, 41735, 41736, 41737, 41738, 41740, 41741, 41742, 41743, 41744, 41745, 41746, 41747, 41748, 41749, 41750, 41751, 41752, 41753, 41754, 41755, 41756, 41757, 41758, 41759, 41760, 41761, 41762, 41763, 41764, 41766, 41767, 41768, 41769, 41770, 41772, 41773, 41774, 41775, 41776, 41778, 41780, 41781, 41783, 41784, 41785, 41786, 41787, 41789, 41790, 41791, 41792, 41793, 41794, 41795, 41796, 41797, 41798, 41799, 41800, 41801, 41802, 41803, 41804, 41805, 41806, 41807, 41808, 41809, 41810, 41811, 41812, 41813, 41814, 41815, 41816, 41817, 41818, 41819, 41820, 41821, 41822, 41823, 41824, 41825, 41826, 41827, 41828, 41829, 41830, 41831, 41832, 41833, 41834, 41835, 41836, 41837, 41838, 41839, 41840, 41841, 41842, 41843, 41844, 41845, 41846, 41847, 41848, 41849, 41850, 41851, 41852, 41853, 41854, 41855, 41856, 41857, 41858, 41859, 41860, 41861, 41862, 41863, 41864, 41865, 41866, 41867, 41868, 41869, 41870, 41871, 41872, 41873, 41874, 41875, 41876, 41877, 41878, 41879, 41880, 41881, 41882, 41884, 41885, 41886, 41887, 41888, 41889, 41890, 41891, 41892, 41893, 41894, 41895, 41896, 41897, 41899, 41900, 41901, 41902, 41903, 41904, 41905, 41906, 41907, 41908, 41909, 41910, 41911, 41912, 41913, 41914, 41915, 41916, 41917, 41918, 41919, 41920, 41921, 41922, 41923, 41924, 41925, 41926, 41927, 41928, 41929, 41930, 41931, 41932, 41933, 41934, 41935, 41936, 41938, 41939, 41940, 41941, 41943, 41944, 41945, 41949, 41950, 41951, 41952, 41953, 41954, 41955, 41956, 41957, 41958, 41959, 41960, 41961, 41962, 41963, 41964, 41965, 41966, 41967, 41968, 41969, 41970, 41971, 41972, 41973, 41974, 41975, 41976, 41977, 41978, 41979, 41980, 41981, 41982, 41983, 41984, 41985, 41986, 41987, 41988, 41989, 41990, 41991, 41992, 41994, 41995, 41996, 41997, 41998, 41999, 42000, 42001, 42002, 42003, 42004, 42005, 42006, 42007, 42008, 42009, 42010, 42011, 42012, 42013, 42014, 42015, 42016, 42017, 42018, 42019, 42020, 42021, 42022, 42023, 42024, 42025, 42026, 42027, 42028, 42029, 42030, 42031, 42032, 42033, 42034, 42035, 42036, 42037, 42038, 42039, 42040, 42041, 42042, 42043, 42044, 42045, 42046, 42047, 42048, 42049, 42050, 42051, 42052, 42053, 42054, 42055, 42056, 42057, 42058, 42059, 42060, 42061, 42062, 42063, 42064, 42065, 42066, 42067, 42068, 42069, 42070, 42071, 42072, 42073, 42075, 42076, 42077, 42078, 42079, 42080, 42081, 42082, 42083, 42084, 42085, 42086, 42087, 42088, 42089, 42090, 42097, 42100, 42102, 42103, 42104, 42105, 42106, 42108, 42109, 42110, 42111, 42112, 42113, 42114, 42115, 42116, 42117, 42118, 42119, 42120, 42121, 42122, 42123, 42124, 42125, 42126, 42127, 42128, 42129, 42130, 42131, 42132, 42133, 42134, 42135, 42136, 42137, 42138, 42139, 42140, 42141, 42142, 42143, 42144, 42145, 42146, 42147, 42148, 42149, 42150, 42151, 42152, 42153, 42154, 42155, 42156, 42157, 42158, 42159, 42160, 42161, 42162, 42163, 42164, 42165, 42166, 42167, 42168, 42170, 42171, 42172, 42173, 42174, 42175, 42176, 42177, 42178, 42179, 42180, 42181, 42182, 42183, 42184, 42185, 42186, 42187, 42188, 42189, 42190, 42191, 42192, 42193, 42194, 42195, 42196, 42197, 42198, 42199, 42200, 42201, 42202, 42203, 42204, 42205, 42206, 42207, 42208, 42209, 42210, 42211, 42212, 42213, 42214, 42215, 42216, 42217, 42218, 42219, 42220, 42221, 42222, 42223, 42224, 42225, 42226, 42227, 42228, 42229, 42230, 42231, 42234, 42235, 42236, 42237, 42238, 42239, 42240, 42241, 42242, 42243, 42244, 42245, 42246, 42247, 42248, 42249, 42250, 42251, 42252, 42253, 42254, 42255, 42256, 42257, 42258, 42259, 42260, 42261, 42262, 42263, 42264, 42265, 42266, 42267, 42268, 42269, 42270, 42271, 42272, 42273, 42274, 42275, 42276, 42277, 42278, 42279, 42280, 42281, 42282, 42283, 42284, 42285, 42286, 42287, 42288, 42289, 42290, 42291, 42292, 42293, 42294, 42295, 42296, 42297, 42298, 42299, 42300, 42301, 42302, 42303, 42304, 42305, 42306, 42307, 42308, 42309, 42310, 42311, 42312, 42313, 42314, 42315, 42316, 42317, 42318, 42319, 42320, 42321, 42322, 42325, 42326, 42327, 42328, 42329, 42330, 42331, 42332, 42333, 42334, 42335, 42336, 42337, 42338, 42339, 42340, 42341, 42343, 42344, 42345, 42346, 42347, 42348, 42356, 42357, 42359, 42360, 42361, 42362, 42363, 42364, 42365, 42366, 42367, 42368, 42369, 114938, 114942, 114944, 114945, 114946, 114947, 114952, 114953, 114955, 114956, 114960, 114961, 114962, 114963, 114964, 114965, 114966, 114969, 114970, 114973, 114974, 114975, 114976, 114979, 114981, 114982, 114985, 114986, 114989, 114990, 114993, 114994, 114995, 114996, 114999, 115000, 115001, 115002, 115003, 115004, 115009, 115010, 115011, 115012, 115013, 115014, 115015, 115016, 115018, 115019, 115022, 115023, 115025, 115026, 115028, 115029, 115030, 115031, 115033, 115034, 115035, 115041, 115042, 115043, 115046, 115048, 115049, 115050, 115051, 115054, 115055, 115058, 115059, 115062, 115063, 115064, 115065, 115066, 115067, 115068, 115072, 115073, 115076, 115077, 115080, 115081, 115084, 115085, 115088, 115090, 115091, 115094, 115095, 115096, 115097, 115099, 115100, 115103); totals from the merged tree. Crash events in the banked runs: 5902. The rig's tree at 6ea7222524c9. Retired echoes not re-banked: 3.
  de_aztec 83 (Germany): 2886 entries, 9943 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2944 run records, 58,747,492 children (seeds 42340, 42341, 42342, 42343, 42344, 42345, 42346, 42347, 42348, 42349, 42350, 42351, 42352, 42353, 42354, 42355, 42356, 42357, 42358, 42359, 42360, 42362, 42365, 42366, 42367, 42368, 42369, 42370, 42371, 42372, 42373, 42374, 42375, 42376, 42377, 42378, 42379, 42380, 42381, 42382, 42383, 42384, 42385, 42386, 42387, 42388, 42389, 42390, 42391, 42392, 42393, 42394, 42395, 42396, 42397, 42398, 42399, 42400, 42402, 42403, 42406, 42407, 42408, 42409, 42410, 42411, 42412, 42413, 42414, 42415, 42417, 42418, 42419, 42420, 42421, 42422, 42423, 42424, 42425, 42426, 42427, 42428, 42429, 42430, 42431, 42432, 42433, 42434, 42435, 42436, 42437, 42438, 42439, 42440, 42441, 42442, 42443, 42444, 42445, 42446, 42447, 42450, 42453, 42454, 42456, 42457, 42458, 42459, 42460, 42461, 42462, 42463, 42464, 42465, 42466, 42467, 42468, 42469, 42470, 42471, 42472, 42473, 42475, 42476, 42477, 42478, 42479, 42480, 42481, 42482, 42483, 42484, 42485, 42486, 42487, 42488, 42489, 42490, 42491, 42492, 42493, 42494, 42495, 42496, 42497, 42498, 42499, 42500, 42501, 42502, 42503, 42504, 42505, 42506, 42507, 42508, 42509, 42510, 42511, 42512, 42513, 42514, 42515, 42516, 42517, 42518, 42519, 42520, 42521, 42522, 42523, 42524, 42525, 42526, 42528, 42529, 42530, 42531, 42532, 42533, 42534, 42535, 42536, 42537, 42538, 42539, 42540, 42541, 42542, 42543, 42544, 42545, 42546, 42547, 42548, 42549, 42550, 42551, 42552, 42553, 42554, 42555, 42556, 42557, 42558, 42559, 42560, 42561, 42562, 42563, 42564, 42565, 42566, 42567, 42568, 42569, 42570, 42571, 42572, 42573, 42574, 42575, 42576, 42577, 42578, 42579, 42580, 42581, 42582, 42583, 42584, 42585, 42586, 42587, 42588, 42589, 42590, 42591, 42592, 42593, 42594, 42595, 42596, 42597, 42598, 42599, 42600, 42601, 42602, 42603, 42604, 42605, 42606, 42607, 42608, 42610, 42611, 42613, 42614, 42615, 42616, 42617, 42618, 42619, 42620, 42621, 42622, 42623, 42624, 42625, 42626, 42627, 42628, 42629, 42630, 42631, 42638, 42639, 42640, 42641, 42642, 42643, 42644, 42645, 42646, 42647, 42648, 42649, 42650, 42651, 42652, 42653, 42654, 42655, 42656, 42657, 42658, 42659, 42660, 42661, 42662, 42663, 42664, 42665, 42666, 42667, 42668, 42669, 42670, 42671, 42672, 42673, 42680, 42682, 42683, 42684, 42685, 42686, 42687, 42690, 42691, 42692, 42693, 42694, 42695, 42696, 42697, 42698, 42699, 42700, 42701, 42702, 42703, 42704, 42705, 42706, 42707, 42708, 42710, 42711, 42712, 42713, 42714, 42715, 42716, 42717, 42718, 42719, 42720, 42721, 42722, 42723, 42724, 42725, 42726, 42727, 42728, 42730, 42731, 42732, 42733, 42734, 42735, 42736, 42737, 42738, 42739, 42740, 42741, 42744, 42745, 42746, 42747, 42748, 42749, 42750, 42751, 42752, 42753, 42754, 42755, 42756, 42757, 42758, 42759, 42760, 42761, 42762, 42763, 42764, 42765, 42766, 42767, 42768, 42769, 42770, 42771, 42772, 42773, 42774, 42775, 42776, 42777, 42778, 42779, 42780, 42781, 42782, 42783, 42784, 42785, 42786, 42787, 42788, 42789, 42790, 42791, 42792, 42793, 42794, 42795, 42796, 42797, 42798, 42799, 42800, 42801, 42802, 42803, 42804, 42805, 42806, 42807, 42808, 42809, 42810, 42811, 42812, 42813, 42814, 42815, 42816, 42817, 42819, 42820, 42821, 42822, 42823, 42824, 42825, 42826, 42827, 42828, 42829, 42830, 42831, 42832, 42833, 42834, 42835, 42836, 42837, 42838, 42839, 42840, 42841, 42842, 42843, 42844, 42845, 42846, 42847, 42848, 42849, 42850, 42851, 42852, 42853, 42854, 42855, 42856, 42857, 42858, 42859, 42860, 42861, 42862, 42863, 42864, 42865, 42866, 42869, 42870, 42871, 42872, 42873, 42874, 42875, 42877, 42878, 42879, 42880, 42881, 42882, 42883, 42884, 42885, 42886, 42887, 42888, 42889, 42890, 42891, 42892, 42893, 42894, 42895, 42896, 42897, 42898, 42899, 42900, 42901, 42902, 42903, 42904, 42905, 42906, 42907, 42908, 42909, 42910, 42911, 42912, 42913, 42914, 42915, 42916, 42917, 42918, 42919, 42920, 42921, 42922, 42923, 42924, 42925, 42926, 42927, 42928, 42929, 42930, 42931, 42932, 42933, 42934, 42935, 42936, 42937, 42938, 42939, 42940, 42941, 42942, 42943, 42944, 42945, 42946, 42947, 42948, 42951, 42952, 42954, 42955, 42956, 42966, 42967, 42968, 42969, 42970, 42971, 42972, 42973, 42974, 42975, 42976); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at 6409c76d305f. Retired echoes not re-banked: 3.
  de_aztec 84 (Germany): 2919 entries, 9943 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3758 run records, 96,782,244 children (seeds 42960, 42963, 42964, 42965, 42966, 42967, 42968, 42969, 42970, 42971, 42972, 42973, 42974, 42975, 42976, 42977, 42978, 42979, 42980, 42981, 42982, 42983, 42984, 42985, 42986, 42987, 42988, 42989, 42990, 42991, 42992, 42993, 42994, 42995, 42996, 42997, 42998, 42999, 43000, 43001, 43002, 43003, 43004, 43005, 43006, 43007, 43008, 43009, 43010, 43011, 43012, 43013, 43014, 43015, 43016, 43017, 43018, 43019, 43020, 43021, 43025, 43027, 43030, 43031, 43034, 43035, 43036, 43038, 43039, 43040, 43041, 43042, 43043, 43044, 43045, 43046, 43047, 43048, 43049, 43050, 43051, 43052, 43053, 43054, 43055, 43056, 43057, 43058, 43059, 43060, 43061, 43062, 43063, 43064, 43065, 43066, 43067, 43068, 43069, 43070, 43071, 43072, 43073, 43075, 43076, 43077, 43078, 43079, 43080, 43081, 43082, 43083, 43085, 43086, 43087, 43088, 43089, 43090, 43091, 43092, 43093, 43094, 43095, 43096, 43097, 43098, 43099, 43100, 43101, 43102, 43103, 43104, 43105, 43106, 43107, 43108, 43109, 43110, 43111, 43112, 43113, 43114, 43115, 43116, 43117, 43118, 43119, 43120, 43121, 43122, 43123, 43124, 43125, 43126, 43127, 43128, 43129, 43130, 43131, 43132, 43133, 43134, 43135, 43136, 43137, 43138, 43139, 43140, 43141, 43142, 43143, 43144, 43145, 43146, 43147, 43148, 43149, 43150, 43151, 43152, 43153, 43154, 43155, 43156, 43157, 43158, 43159, 43160, 43161, 43162, 43163, 43164, 43165, 43166, 43167, 43168, 43169, 43170, 43171, 43172, 43173, 43175, 43176, 43177, 43178, 43180, 43184, 43185, 43187, 43188, 43189, 43190, 43191, 43192, 43193, 43194, 43195, 43196, 43197, 43198, 43199, 43200, 43201, 43202, 43203, 43204, 43205, 43206, 43207, 43208, 43209, 43210, 43211, 43212, 43213, 43214, 43215, 43216, 43218, 43220, 43221, 43222, 43224, 43226, 43227, 43228, 43230, 43231, 43232, 43233, 43234, 43235, 43236, 43237, 43238, 43239, 43240, 43241, 43242, 43243, 43244, 43245, 43246, 43247, 43248, 43249, 43250, 43251, 43252, 43253, 43254, 43255, 43256, 43257, 43258, 43259, 43260, 43261, 43264, 43266, 43267, 43268, 43269, 43270, 43271, 43272, 43273, 43274, 43275, 43276, 43277, 43278, 43279, 43280, 43281, 43282, 43283, 43284, 43285, 43286, 43287, 43288, 43289, 43290, 43291, 43292, 43293, 43295, 43297, 43298, 43299, 43300, 43301, 43302, 43303, 43304, 43305, 43306, 43307, 43308, 43309, 43310, 43311, 43312, 43313, 43314, 43315, 43316, 43317, 43318, 43319, 43320, 43321, 43322, 43323, 43324, 43325, 43326, 43327, 43328, 43329, 43330, 43331, 43332, 43333, 43334, 43335, 43336, 43338, 43339, 43340, 43342, 43343, 43344, 43345, 43346, 43347, 43348, 43349, 43350, 43351, 43353, 43354, 43355, 43356, 43357, 43358, 43359, 43360, 43362, 43363, 43364, 43365, 43366, 43367, 43368, 43369, 43370, 43371, 43372, 43373, 43374, 43375, 43376, 43377, 43378, 43379, 43380, 43381, 43382, 43383, 43384, 43385, 43386, 43387, 43388, 43389, 43390, 43391, 43392, 43393, 43394, 43395, 43396, 43397, 43399, 43400, 43401, 43403, 43404, 43405, 43406, 43407, 43408, 43409, 43410, 43411, 43412, 43413, 43414, 43415, 43416, 43417, 43418, 43419, 43420, 43421, 43422, 43423, 43424, 43425, 43426, 43427, 43428, 43429, 43430, 43431, 43432, 43433, 43434, 43435, 43436, 43437, 43438, 43439, 43440, 43441, 43442, 43443, 43444, 43445, 43446, 43447, 43448, 43449, 43450, 43451, 43452, 43453, 43454, 43455, 43456, 43457, 43458, 43459, 43460, 43461, 43462, 43463, 43464, 43465, 43466, 43467, 43468, 43469, 43470, 43471, 43473, 43475, 43476, 43477, 43478, 43479, 43480, 43481, 43482, 43483, 43484, 43485, 43486, 43487, 43488, 43489, 43490, 43491, 43492, 43493, 43494, 43495, 43496, 43497, 43498, 43499, 43500, 43502, 43503, 43504, 43505, 43507, 43508, 43510, 43512, 43514, 43515, 43516, 43517, 43518, 43519, 43520, 43521, 43522, 43523, 43524, 43525, 43526, 43527, 43528, 43530, 43531, 43532, 43533, 43534, 43535, 43536, 43537, 43538, 43539, 43540, 43541, 43542, 43543, 43544, 43545, 43546, 43547, 43548, 43549, 43550, 43551, 43552, 43553, 43554, 43555, 43556, 43557, 43558, 43559, 43560, 43561, 43562, 43563, 43564, 43565, 43566, 43567, 43568, 43569, 43570, 43571, 43572, 43573, 43574, 43575, 43576, 43577, 43578, 43579, 43580, 43581, 43582, 43583, 43584, 43586, 43587, 43588, 43589, 43590, 43591, 43592, 43593, 43594, 43595, 43596, 43597, 43598, 43599, 43600, 43601, 43602, 43603, 43604, 43605, 43606, 43607, 43608, 43609, 43610, 43616, 43618, 43619, 43620, 43621, 43622, 43623, 43624, 43625, 43626, 43627, 43628, 43629, 43630, 43631, 43632, 43633, 43634, 43635, 43636, 43637, 43638, 43639, 43640, 43641, 43642, 43643, 43644, 43645, 43646, 43647, 43648, 43649, 43650, 43651, 43652, 43653, 43654, 43655, 43656, 43657, 43658, 43659, 43660, 43661, 43664, 43666, 43667, 43668, 43670, 43671, 43672, 43673, 43674, 43675, 43677, 43678, 43679, 43680, 43681, 43682, 43683, 43684, 43685, 43686, 43687, 43688, 43689, 43690, 43691, 43692, 43693, 43694, 43695, 43696, 43697, 43698, 43699, 43700, 43701, 43702, 43703, 43704, 43705, 43706, 43707, 43708, 43709, 43710, 43711, 43712, 43713, 43714, 43715, 43716, 43717, 43718, 43719, 43720, 43721, 43722, 43723, 43724, 43725, 43726, 43727, 43728, 43729, 43730, 43731, 43732, 43733, 43734, 43735, 43736, 43737, 43738, 43739, 43740, 43741, 43742, 43743, 43744, 43745, 43746, 43747, 43748, 43749, 43750, 43751, 43753, 43758, 43759, 43760, 43761, 43762, 43764, 43765, 43766, 43767, 43768, 43769, 43770, 43771, 43772, 43773, 43774, 43775, 43776, 43777, 43778, 43779, 43780, 43781, 43782, 43783, 43784, 43785, 43786, 43787, 43788, 43789, 43790, 43791, 43792, 43793, 43794, 43795, 43796, 43797, 43798, 43799, 43800, 43801, 43802, 43809, 43814, 43816, 115111, 115112); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at 3f158d01ac08. Retired echoes not re-banked: 3.
  de_aztec 85 (Germany): 2920 entries, 9943 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 533 run records, 12,625,899 children (seeds 43800, 43801, 43810, 43815, 43820, 43821, 43823, 43824, 43826, 43827, 43828, 43829, 43830, 43831, 43833, 43834, 43835, 43837, 43839, 43840, 43841, 43842, 43843, 43844, 43845, 43846, 43847, 43848, 43849, 43850, 43851, 43852, 43853, 43854, 43855, 43856, 43857, 43858, 43859, 43860, 43861, 43862, 43863, 43864, 43865, 43866, 43867, 43868, 43870, 43871, 43872, 43873, 43874, 43875, 43876, 43877, 43878, 43879, 43880, 43881, 43882, 43883, 43885, 43886, 43888, 43889, 43890, 43891, 43892, 43893, 43894, 43895, 43896, 43897, 43898, 43899, 43900, 43901, 43902, 43903, 43904, 43905, 43906, 43907, 43908, 43909, 43910, 43911, 43912, 43913, 43914, 43915, 43916, 43917, 43918, 43920, 43921, 43922, 43923, 43924, 43925, 43926, 43928, 43929, 43930, 43931, 43932, 43933, 43934, 43936, 43937); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at da53abb6d7e5. Retired echoes not re-banked: 3.
  de_aztec 86 (Germany): 2925 entries, 9943 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1097 run records, 29,176,729 children (seeds 43930, 43931, 43932, 43934, 43935, 43936, 43937, 43938, 43939, 43940, 43941, 43942, 43943, 43944, 43945, 43946, 43947, 43948, 43949, 43950, 43953, 43954, 43955, 43956, 43957, 43958, 43959, 43960, 43961, 43962, 43963, 43964, 43965, 43966, 43967, 43968, 43969, 43970, 43971, 43972, 43976, 43977, 43978, 43979, 43980, 43981, 43982, 43983, 43984, 43985, 43986, 43987, 43988, 43989, 43990, 43991, 43992, 43993, 43994, 43995, 43996, 43997, 43998, 43999, 44000, 44001, 44002, 44003, 44004, 44005, 44006, 44007, 44008, 44009, 44010, 44011, 44012, 44013, 44014, 44015, 44016, 44017, 44018, 44019, 44020, 44021, 44022, 44024, 44025, 44026, 44027, 44028, 44029, 44030, 44031, 44032, 44033, 44034, 44035, 44036, 44037, 44038, 44039, 44040, 44041, 44042, 44043, 44044, 44045, 44046, 44047, 44048, 44049, 44050, 44051, 44052, 44053, 44054, 44055, 44056, 44057, 44058, 44059, 44060, 44061, 44062, 44063, 44064, 44065, 44066, 44067, 44068, 44069, 44070, 44071, 44072, 44073, 44074, 44075, 44076, 44077, 44078, 44079, 44080, 44081, 44082, 44083, 44084, 44085, 44086, 44089, 44090, 44091, 44092, 44093, 44094, 44095, 44096, 44097, 44098, 44099, 44100, 44101, 44102, 44103, 44104, 44105, 44106, 44107, 44108, 44109, 44110, 44111, 44112, 44113, 44114, 44115, 44116, 44117, 44118, 44119, 44120, 44121, 44122, 44123, 44124, 44125, 44126, 44129, 44130, 44131, 44132, 44133, 44134, 44135, 44136, 44137, 44138, 44139, 44140, 44141, 44142, 44143, 44144, 44145, 44146, 44147, 44148, 44149, 44150, 44151, 44153, 44154, 44155, 44156, 44157, 44158, 44159, 44160, 44161, 44162, 44163, 44165, 44166, 44167, 44171, 44178, 44181, 44182, 44183, 44184, 44185, 44186, 44187, 44188, 44189, 44190, 44191); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at d768b033704a. Retired echoes not re-banked: 3.
  de_aztec 87 (Germany): 2928 entries, 9943 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 408 run records, 10,421,936 children (seeds 44170, 44173, 44174, 44175, 44176, 44177, 44178, 44179, 44180, 44181, 44182, 44183, 44184, 44185, 44187, 44188, 44189, 44190, 44191, 44193, 44195, 44196, 44197, 44198, 44199, 44200, 44201, 44202, 44203, 44204, 44205, 44206, 44207, 44208, 44209, 44210, 44211, 44212, 44213, 44214, 44215, 44216, 44217, 44218, 44219, 44220, 44221, 44223, 44224, 44225, 44226, 44228, 44230, 44235, 44236, 44238, 44239, 44240, 44243, 44245, 44246, 44247, 44248, 44249, 44250, 44251, 44252, 44253, 44254, 44255, 44256, 44257, 44258, 44259, 44260, 44261, 44262, 44263, 44264, 44265, 44266, 44267, 44268, 44269, 44270, 44271, 44272, 44273, 44274, 44275, 44276, 44277, 44278, 44279, 44280, 44281, 44282, 44283, 44284, 44285, 44286, 44287, 44295, 44296, 44297, 44298, 44300, 44301, 44302); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at 7e9f8bb8050d. Retired echoes not re-banked: 3.
  de_aztec 88 (Germany): 2928 entries, 9943 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 139 run records, 558,934 children (seeds 44270, 44271, 44272, 44273, 44274, 44275, 44276, 44277, 44278, 44279, 44280, 44281, 44282, 44283, 44284, 44285, 44286, 44287, 44288, 44289, 44290, 44291); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at e5a0cd0595e0. Retired echoes not re-banked: 3.
  de_aztec 89 (Germany): 2940 entries, 9943 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2153 run records, 54,651,400 children (seeds 44290, 44300, 44301, 44302, 44303, 44304, 44305, 44306, 44307, 44308, 44309, 44310, 44311, 44312, 44313, 44314, 44315, 44316, 44317, 44318, 44319, 44320, 44321, 44322, 44323, 44324, 44325, 44326, 44327, 44328, 44329, 44330, 44331, 44332, 44333, 44334, 44335, 44336, 44337, 44338, 44339, 44340, 44341, 44342, 44343, 44344, 44345, 44346, 44347, 44348, 44349, 44350, 44351, 44352, 44353, 44354, 44355, 44356, 44357, 44358, 44359, 44360, 44361, 44362, 44363, 44364, 44365, 44366, 44367, 44368, 44369, 44370, 44371, 44372, 44373, 44374, 44375, 44376, 44377, 44378, 44379, 44380, 44381, 44382, 44383, 44384, 44385, 44386, 44387, 44388, 44389, 44390, 44391, 44392, 44393, 44394, 44395, 44396, 44397, 44398, 44399, 44400, 44401, 44402, 44403, 44404, 44405, 44406, 44407, 44408, 44409, 44410, 44411, 44412, 44413, 44414, 44415, 44416, 44417, 44418, 44419, 44420, 44421, 44422, 44423, 44424, 44425, 44426, 44427, 44428, 44429, 44430, 44431, 44433, 44434, 44435, 44436, 44437, 44438, 44439, 44440, 44441, 44442, 44443, 44444, 44445, 44446, 44447, 44448, 44449, 44450, 44451, 44452, 44453, 44455, 44456, 44457, 44458, 44459, 44460, 44461, 44462, 44463, 44464, 44465, 44466, 44467, 44468, 44469, 44470, 44471, 44472, 44473, 44474, 44475, 44476, 44477, 44478, 44479, 44480, 44481, 44482, 44483, 44484, 44485, 44486, 44487, 44488, 44489, 44490, 44492, 44493, 44494, 44495, 44496, 44497, 44498, 44499, 44500, 44501, 44502, 44503, 44504, 44505, 44506, 44507, 44508, 44509, 44510, 44511, 44512, 44513, 44514, 44515, 44516, 44517, 44518, 44519, 44520, 44521, 44522, 44523, 44524, 44525, 44526, 44527, 44528, 44529, 44530, 44531, 44532, 44533, 44534, 44535, 44536, 44537, 44538, 44539, 44540, 44541, 44542, 44543, 44544, 44545, 44546, 44547, 44548, 44549, 44550, 44551, 44552, 44553, 44554, 44555, 44557, 44558, 44560, 44561, 44562, 44563, 44564, 44565, 44566, 44567, 44568, 44569, 44570, 44571, 44572, 44573, 44574, 44575, 44576, 44577, 44578, 44579, 44580, 44581, 44582, 44583, 44584, 44585, 44586, 44587, 44588, 44589, 44590, 44591, 44592, 44593, 44594, 44595, 44596, 44597, 44598, 44599, 44600, 44601, 44602, 44603, 44604, 44605, 44606, 44607, 44608, 44609, 44610, 44611, 44612, 44613, 44614, 44615, 44616, 44617, 44618, 44619, 44620, 44621, 44622, 44623, 44624, 44625, 44626, 44627, 44628, 44629, 44630, 44631, 44632, 44633, 44634, 44635, 44636, 44637, 44638, 44639, 44640, 44641, 44642, 44643, 44644, 44645, 44646, 44647, 44648, 44649, 44650, 44651, 44652, 44653, 44655, 44657, 44658, 44659, 44660, 44661, 44664, 44668, 44669, 44670, 44671, 44672, 44673, 44674, 44675, 44676, 44677, 44678, 44680, 44681, 44682, 44683, 44684, 44685, 44686, 44687, 44688, 44689, 44690, 44691, 44692, 44693, 44694, 44695, 44696, 44697, 44698, 44699, 44700, 44701, 44702, 44703, 44704, 44705, 44706, 44707, 44708, 44709, 44710, 44711, 44712, 44713, 44714, 44715, 44716, 44717, 44718, 44719, 44720, 44721, 44722, 44723, 44724, 44725, 44726, 44727, 44729, 44730, 44738, 44739, 44740, 44741, 44742, 44743, 44748, 44750, 44751, 44753, 44754, 44755, 44756); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at 134f40ade092. Retired echoes not re-banked: 3.
  de_aztec 90 (Germany): 2945 entries, 9943 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 562 run records, 14,408,781 children (seeds 44740, 44748, 44750, 44751, 44752, 44753, 44754, 44755, 44756, 44757, 44758, 44759, 44760, 44761, 44762, 44763, 44764, 44765, 44766, 44768, 44769, 44770, 44771, 44772, 44773, 44774, 44775, 44776, 44777, 44778, 44779, 44780, 44781, 44782, 44783, 44784, 44785, 44786, 44787, 44788, 44789, 44790, 44791, 44792, 44793, 44794, 44795, 44796, 44797, 44798, 44799, 44800, 44801, 44802, 44803, 44804, 44805, 44806, 44807, 44808, 44810, 44811, 44812, 44813, 44814, 44815, 44816, 44817, 44818, 44819, 44820, 44821, 44822, 44823, 44824, 44825, 44826, 44827, 44828, 44829, 44830, 44831, 44832, 44833, 44834, 44835, 44836, 44837, 44840, 44841, 44842, 44843, 44844, 44845, 44846, 44847, 44848, 44849, 44850, 44851, 44852, 44853, 44854, 44855, 44856, 44857, 44858, 44859, 44860, 44861, 44862, 44863, 44864, 44865, 44866, 44867, 44868, 44869, 44870, 44871, 44872, 44873, 44874, 44875, 44876, 44877, 44878, 44879, 44880, 44881, 44883, 44884); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at ac6c6d29274a. Retired echoes not re-banked: 3.
  de_aztec 91 (Germany): 2968 entries, 9943 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3397 run records, 84,697,890 children (seeds 44880, 44881, 44882, 44883, 44884, 44885, 44886, 44887, 44888, 44889, 44890, 44891, 44892, 44893, 44894, 44895, 44896, 44897, 44898, 44899, 44900, 44901, 44902, 44903, 44904, 44905, 44906, 44907, 44908, 44909, 44910, 44911, 44912, 44913, 44914, 44915, 44918, 44919, 44920, 44921, 44922, 44923, 44924, 44925, 44926, 44927, 44928, 44929, 44930, 44931, 44932, 44933, 44934, 44935, 44936, 44937, 44938, 44939, 44940, 44941, 44942, 44943, 44944, 44945, 44946, 44947, 44948, 44949, 44950, 44951, 44952, 44958, 44959, 44960, 44961, 44962, 44963, 44964, 44965, 44966, 44967, 44968, 44969, 44970, 44971, 44972, 44973, 44974, 44975, 44976, 44977, 44978, 44979, 44980, 44981, 44982, 44983, 44984, 44985, 44986, 44987, 44988, 44989, 44990, 44991, 44992, 44993, 44994, 44998, 45000, 45002, 45003, 45005, 45006, 45007, 45008, 45009, 45010, 45011, 45012, 45013, 45014, 45015, 45016, 45017, 45018, 45019, 45020, 45021, 45022, 45023, 45024, 45025, 45026, 45030, 45031, 45033, 45035, 45037, 45039, 45040, 45041, 45042, 45043, 45044, 45045, 45046, 45047, 45049, 45050, 45051, 45052, 45053, 45054, 45055, 45056, 45057, 45058, 45059, 45060, 45061, 45062, 45063, 45064, 45065, 45067, 45068, 45069, 45070, 45073, 45074, 45075, 45076, 45077, 45078, 45079, 45080, 45081, 45082, 45083, 45084, 45085, 45086, 45087, 45088, 45089, 45090, 45091, 45092, 45093, 45094, 45095, 45096, 45097, 45098, 45099, 45100, 45101, 45102, 45103, 45104, 45105, 45106, 45107, 45108, 45109, 45110, 45111, 45112, 45113, 45114, 45115, 45116, 45117, 45118, 45119, 45120, 45121, 45122, 45123, 45124, 45125, 45126, 45127, 45128, 45129, 45130, 45131, 45132, 45133, 45134, 45135, 45136, 45137, 45138, 45139, 45140, 45141, 45142, 45143, 45144, 45145, 45146, 45147, 45148, 45149, 45150, 45151, 45152, 45153, 45154, 45155, 45157, 45158, 45159, 45160, 45161, 45162, 45163, 45164, 45165, 45166, 45167, 45168, 45169, 45170, 45171, 45172, 45173, 45174, 45175, 45176, 45177, 45178, 45179, 45180, 45181, 45182, 45183, 45184, 45185, 45186, 45187, 45188, 45189, 45190, 45191, 45192, 45193, 45194, 45195, 45196, 45200, 45202, 45203, 45204, 45205, 45207, 45208, 45209, 45210, 45211, 45220, 45221, 45222, 45223, 45224, 45225, 45226, 45227, 45228, 45229, 45230, 45231, 45232, 45233, 45234, 45235, 45236, 45237, 45239, 45240, 45241, 45242, 45243, 45244, 45245, 45246, 45247, 45248, 45249, 45250, 45251, 45252, 45253, 45254, 45256, 45257, 45258, 45259, 45260, 45261, 45262, 45263, 45264, 45265, 45266, 45267, 45268, 45269, 45270, 45271, 45272, 45273, 45278, 45279, 45280, 45281, 45282, 45283, 45284, 45285, 45286, 45287, 45288, 45289, 45290, 45291, 45292, 45293, 45294, 45295, 45296, 45297, 45298, 45299, 45300, 45301, 45302, 45303, 45304, 45305, 45306, 45307, 45308, 45309, 45310, 45311, 45312, 45313, 45314, 45315, 45316, 45317, 45318, 45319, 45320, 45321, 45322, 45323, 45324, 45325, 45326, 45327, 45328, 45329, 45330, 45331, 45332, 45333, 45334, 45335, 45336, 45337, 45338, 45339, 45340, 45341, 45342, 45343, 45344, 45345, 45346, 45347, 45348, 45349, 45350, 45351, 45352, 45353, 45354, 45355, 45356, 45357, 45358, 45359, 45360, 45361, 45362, 45363, 45364, 45365, 45366, 45367, 45368, 45369, 45370, 45371, 45372, 45373, 45374, 45375, 45376, 45377, 45378, 45379, 45380, 45381, 45382, 45383, 45384, 45385, 45386, 45387, 45388, 45389, 45390, 45391, 45392, 45393, 45394, 45395, 45396, 45397, 45398, 45399, 45400, 45401, 45402, 45403, 45404, 45405, 45406, 45407, 45408, 45409, 45410, 45411, 45412, 45413, 45414, 45415, 45416, 45417, 45418, 45419, 45420, 45421, 45422, 45423, 45424, 45425, 45426, 45427, 45428, 45429, 45430, 45431, 45432, 45433, 45434, 45435, 45436, 45437, 45438, 45439, 45440, 45441, 45442, 45443, 45445, 45446, 45447, 45448, 45449, 45450, 45451, 45452, 45454, 45455, 45456, 45458, 45459, 45460, 45461, 45462, 45463, 45464, 45465, 45466, 45467, 45468, 45469, 45470, 45471, 45472, 45473, 45474, 45475, 45476, 45477, 45478, 45479, 45480, 45481, 45482, 45483, 45484, 45485, 45486, 45487, 45488, 45489, 45490, 45491, 45492, 45493, 45494, 45495, 45496, 45497, 45498, 45499, 45500, 45501, 45502, 45503, 45504, 45505, 45506, 45507, 45508, 45509, 45510, 45511, 45512, 45513, 45514, 45515, 45516, 45517, 45518, 45519, 45520, 45521, 45522, 45523, 45524, 45525, 45526, 45527, 45528, 45529, 45530, 45531, 45532, 45534, 45535, 45540, 45541, 45542, 45543, 45544, 45545, 45546, 45547, 45548, 45549, 45550, 45551, 45552, 45553, 45554, 45555, 45556, 45557, 45558, 45559, 45560, 45561, 45562, 45563, 45564, 45565, 45566, 45567, 45568, 45569, 45570, 45571, 45572, 45573, 45574, 45575, 45576, 45577, 45578, 45579, 45580, 45581, 45582, 45583, 45584, 45585, 45586, 45587, 45588, 45589, 45590, 45591, 45592, 45595, 45597, 45598, 45599, 45600, 45601, 45602, 45603, 45604, 45605, 45606, 45607, 45608, 45609, 45610, 45611, 45612, 45613, 45614, 45615, 45616, 45617, 45618, 45619, 45620, 45621, 45622, 45623, 45624, 45625, 45626, 45627, 45628, 45629, 45630, 45631, 45632, 45633, 45634, 45635, 45636, 45638, 45639, 45640, 45641, 45642, 45643, 45644, 45645, 45646, 45647, 45649); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at 5864bdcbd0f1. Retired echoes not re-banked: 3.
  de_aztec 92 (Germany): 2981 entries, 9941 arcs, 0 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1025 run records, 28,424,409 children (seeds 45640, 45641, 45642, 45644, 45645, 45646, 45647, 45650, 45653, 45655, 45656, 45660, 45663, 45664, 45665, 45666, 45667, 45668, 45669, 45670, 45671, 45672, 45673, 45674, 45675, 45676, 45677, 45678, 45679, 45680, 45681, 45682, 45684, 45685, 45687, 45688, 45689, 45690, 45691, 45692, 45693, 45694, 45695, 45696, 45697, 45698, 45699, 45700, 45701, 45702, 45703, 45704, 45705, 45706, 45707, 45708, 45709, 45710, 45711, 45712, 45713, 45714, 45716, 45718, 45719, 45720, 45721, 45722, 45723, 45724, 45725, 45726, 45727, 45728, 45729, 45730, 45731, 45733, 45734, 45735, 45736, 45737, 45738, 45739, 45740, 45741, 45742, 45743, 45744, 45745, 45746, 45747, 45748, 45749, 45750, 45751, 45752, 45753, 45754, 45755, 45756, 45757, 45758, 45759, 45760, 45761, 45762, 45764, 45765, 45767, 45768, 45769, 45770, 45771, 45772, 45773, 45774, 45775, 45776, 45777, 45778, 45779, 45780, 45781, 45782, 45783, 45784, 45785, 45786, 45787, 45788, 45789, 45790, 45791, 45792, 45793, 45794, 45795, 45796, 45797, 45798, 45799, 45800, 45801, 45802, 45803, 45804, 45805, 45806, 45807, 45808, 45809, 45810, 45811, 45812, 45813, 45814, 45815, 45816, 45817, 45818, 45819, 45820, 45821, 45822, 45823, 45824, 45825, 45826, 45827, 45828, 45829, 45830, 45831, 45832, 45833, 45834, 45835, 45836, 45837, 45838, 45839, 45840, 45841, 45842, 45843, 45844, 45845, 45846, 45847, 45848, 45849, 45850, 45851, 45852, 45853, 45854, 45855, 45856, 45860, 45862, 45863, 45864, 45870, 45871, 45872, 45873, 45874, 45875, 45876, 45877, 45878, 45879, 45880, 45881, 45882, 45883, 45884, 45885, 45886, 45890, 45892, 45893, 45894, 45895, 45896, 45897, 45898, 45899, 45900, 45901, 45902, 45903, 45904, 45905, 45906, 45907, 45908, 45920, 45921, 45922, 45923, 45924, 45925); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at e22e6236b316. Retired echoes not re-banked: 3.
  de_aztec 93 (Germany): 2998 entries, 9943 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 2038 run records, 50,930,633 children (seeds 45900, 45901, 45902, 45903, 45904, 45905, 45906, 45907, 45908, 45909, 45910, 45911, 45912, 45913, 45914, 45915, 45916, 45917, 45918, 45919, 45920, 45921, 45926, 45927, 45928, 45929, 45930, 45932, 45937, 45939, 45940, 45941, 45942, 45943, 45944, 45945, 45946, 45947, 45948, 45949, 45950, 45951, 45952, 45953, 45954, 45955, 45956, 45957, 45958, 45959, 45960, 45961, 45962, 45963, 45964, 45965, 45966, 45967, 45968, 45969, 45970, 45971, 45972, 45973, 45974, 45975, 45978, 45979, 45980, 45982, 45983, 45984, 45985, 45986, 45987, 45988, 45989, 45990, 45991, 45992, 45993, 45994, 45995, 45996, 45997, 45998, 45999, 46000, 46001, 46002, 46003, 46004, 46005, 46006, 46007, 46008, 46009, 46010, 46011, 46012, 46013, 46014, 46015, 46016, 46017, 46018, 46019, 46020, 46021, 46022, 46023, 46024, 46025, 46026, 46027, 46028, 46029, 46030, 46031, 46032, 46033, 46034, 46035, 46036, 46037, 46038, 46039, 46040, 46041, 46042, 46043, 46044, 46045, 46046, 46047, 46048, 46049, 46050, 46051, 46052, 46053, 46054, 46055, 46056, 46057, 46058, 46059, 46060, 46061, 46062, 46063, 46064, 46065, 46066, 46067, 46068, 46069, 46070, 46071, 46072, 46073, 46074, 46075, 46076, 46077, 46078, 46079, 46080, 46081, 46082, 46083, 46084, 46085, 46086, 46087, 46088, 46089, 46090, 46091, 46092, 46093, 46094, 46095, 46096, 46097, 46098, 46099, 46100, 46101, 46102, 46103, 46104, 46105, 46106, 46107, 46108, 46109, 46110, 46111, 46113, 46114, 46120, 46121, 46123, 46124, 46125, 46126, 46127, 46128, 46129, 46130, 46131, 46133, 46134, 46135, 46136, 46137, 46139, 46140, 46141, 46142, 46143, 46144, 46145, 46146, 46147, 46148, 46149, 46150, 46151, 46152, 46153, 46154, 46155, 46156, 46157, 46159, 46160, 46161, 46167, 46168, 46169, 46170, 46171, 46172, 46173, 46174, 46175, 46176, 46177, 46178, 46179, 46180, 46181, 46182, 46183, 46184, 46185, 46186, 46187, 46188, 46189, 46190, 46191, 46194, 46196, 46197, 46198, 46200, 46201, 46202, 46203, 46204, 46205, 46206, 46207, 46208, 46209, 46210, 46211, 46212, 46213, 46214, 46215, 46216, 46217, 46218, 46219, 46220, 46221, 46222, 46223, 46224, 46225, 46226, 46230, 46236, 46237, 46238, 46239, 46240, 46241, 46242, 46243, 46245, 46246, 46247, 46249, 46250, 46259, 46260, 46261, 46262, 46263, 46265, 46266, 46267, 46268, 46269, 46270, 46271, 46272, 46274, 46275, 46276, 46277, 46278, 46279, 46280, 46281, 46282, 46283, 46284, 46286, 46288, 46289, 46290, 46291, 46292, 46293, 46294, 46295, 46296, 46297, 46298, 46299, 46300, 46301, 46302, 46303, 46304, 46305, 46306, 46307, 46308, 46309, 46310, 46311, 46312, 46313, 46314, 46315, 46316, 46317, 46318, 46319, 46320, 46321, 46322, 46323, 46324, 46325, 46326, 46327, 46328, 46329, 46330, 46331, 46332, 46333, 46334, 46335, 46336, 46337, 46338, 46339, 46340, 46341, 46343, 46344, 46345, 46346, 46347, 46348, 46349, 46350, 46351, 46352, 46353, 46354, 46355, 46356, 46357, 46358, 46359, 46360, 46361, 46362, 46363, 46364, 46365, 46367, 46368, 46370, 46371, 46372, 46373, 46374, 46375, 46376, 46377, 46378, 46379, 46380, 46381, 46382, 46383, 46384, 46385, 46386, 46387, 46389, 46390, 46391, 46392, 46393, 46394, 46395, 46396, 46397, 46398, 46399, 46400, 46401, 46402, 46403, 46404, 46405, 46406, 46407, 46409, 115119, 115120, 115121, 115122); totals from the merged tree. Crash events in the banked runs: 1. The rig's tree at 1bf8ceb9ed71. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 94 (Germany): 3001 entries, 9943 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1079 run records, 21,711,355 children (seeds 46410, 46413, 46420, 46425, 46426, 46427, 46428, 46430, 46431, 46432, 46433, 46434, 46435, 46436, 46437, 46438, 46439, 46440, 46441, 46442, 46443, 46444, 46445, 46446, 46447, 46448, 46449, 46450, 46451, 46452, 46453, 46454, 46455, 46456, 46457, 46458, 46459, 46460, 46461, 46462, 46463, 46464, 46465, 46466, 46467, 46468, 46469, 46470, 46471, 46472, 46473, 46474, 46475, 46476, 46477, 46478, 46479, 46480, 46481, 46482, 46483, 46484, 46485, 46486, 46487, 46488, 46489, 46490, 46491, 46492, 46493, 46494, 46495, 46496, 46497, 46498, 46499, 46500, 46501, 46502, 46503, 46504, 46505, 46506, 46507, 46508, 46509, 46510, 46511, 46512, 46513, 46514, 46516, 46517, 46518, 46519, 46520, 46521, 46522, 46523, 46524, 46525, 46526, 46527, 46528, 46529, 46530, 46531, 46532, 46533, 46534, 46535, 46536, 46537, 46538, 46539, 46540, 46541, 46542, 46543, 46544, 46545, 46546, 46547, 46548, 46549, 46550, 46551, 46552, 46553, 46554, 46555, 46556, 46557, 46558, 46559, 46560, 46561, 46562, 46563, 46564, 46565, 46566, 46567, 46568, 46569, 46570, 46571, 46572, 46573, 46574, 46575, 46576, 46577, 46578, 46579, 46580, 46581, 46582, 46583, 46584, 46585, 46586, 46587, 46588, 46589, 46590, 46591, 46592, 46593, 46594, 46595, 46596, 46597, 46598, 46599, 46600, 46601, 46602, 46603, 46604, 46605, 46606, 46607, 46609, 46610, 46611, 46612, 46613, 46614, 46615, 46616, 46617, 46618, 46619, 46620, 46621, 46622, 46623, 46624, 46625, 46626, 46627, 46628, 46629, 46630, 46631, 46632, 46636, 46637, 46638, 46639, 46640, 46642, 46644, 46645, 46646, 46647, 46648, 46649, 46650, 46651, 46652, 46653, 46655, 46657); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at 622270010a68. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 95 (Germany): 3018 entries, 9943 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 3961 run records, 90,488,663 children (seeds 46650, 46651, 46652, 46653, 46654, 46655, 46657, 46658, 46659, 46660, 46661, 46662, 46663, 46664, 46665, 46666, 46667, 46668, 46669, 46670, 46671, 46672, 46673, 46674, 46675, 46676, 46677, 46678, 46679, 46680, 46681, 46682, 46683, 46684, 46685, 46686, 46687, 46688, 46689, 46690, 46691, 46692, 46693, 46694, 46695, 46696, 46697, 46698, 46699, 46700, 46701, 46702, 46703, 46704, 46705, 46706, 46707, 46708, 46709, 46710, 46711, 46712, 46713, 46714, 46715, 46716, 46717, 46718, 46719, 46720, 46721, 46722, 46723, 46724, 46725, 46730, 46731, 46732, 46733, 46734, 46735, 46736, 46737, 46738, 46739, 46740, 46741, 46742, 46743, 46744, 46745, 46746, 46747, 46748, 46749, 46750, 46751, 46752, 46753, 46754, 46755, 46756, 46757, 46758, 46759, 46760, 46761, 46762, 46763, 46764, 46765, 46766, 46767, 46770, 46771, 46772, 46773, 46774, 46775, 46776, 46777, 46778, 46779, 46780, 46781, 46782, 46783, 46784, 46785, 46786, 46787, 46788, 46789, 46790, 46791, 46792, 46793, 46794, 46795, 46796, 46797, 46798, 46799, 46800, 46801, 46802, 46803, 46804, 46805, 46806, 46807, 46808, 46809, 46810, 46811, 46812, 46813, 46814, 46815, 46816, 46817, 46818, 46819, 46820, 46821, 46822, 46823, 46824, 46825, 46826, 46827, 46828, 46829, 46830, 46831, 46832, 46833, 46834, 46835, 46836, 46837, 46838, 46839, 46840, 46841, 46842, 46843, 46844, 46845, 46846, 46847, 46848, 46849, 46850, 46851, 46852, 46853, 46854, 46855, 46857, 46858, 46860, 46861, 46862, 46863, 46864, 46865, 46866, 46867, 46868, 46869, 46870, 46871, 46872, 46873, 46874, 46875, 46876, 46877, 46878, 46879, 46880, 46881, 46882, 46883, 46884, 46885, 46886, 46887, 46888, 46889, 46890, 46891, 46892, 46894, 46895, 46896, 46897, 46898, 46899, 46900, 46901, 46902, 46903, 46904, 46905, 46906, 46907, 46908, 46909, 46910, 46911, 46915, 46917, 46918, 46919, 46920, 46921, 46922, 46923, 46924, 46925, 46926, 46927, 46928, 46929, 46930, 46931, 46932, 46933, 46934, 46935, 46936, 46937, 46938, 46939, 46940, 46941, 46942, 46943, 46944, 46945, 46946, 46947, 46948, 46949, 46950, 46951, 46952, 46953, 46954, 46955, 46956, 46957, 46958, 46960, 46962, 46964, 46965, 46966, 46967, 46968, 46969, 46970, 46971, 46972, 46973, 46974, 46975, 46976, 46977, 46978, 46979, 46980, 46981, 46982, 46983, 46984, 46985, 46988, 46990, 46991, 46992, 46993, 46994, 46995, 46996, 46997, 46998, 47000, 47001, 47002, 47003, 47004, 47005, 47006, 47007, 47008, 47009, 47010, 47011, 47012, 47013, 47014, 47015, 47016, 47017, 47018, 47019, 47020, 47021, 47022, 47023, 47024, 47025, 47026, 47027, 47028, 47030, 47031, 47032, 47033, 47034, 47035, 47036, 47037, 47038, 47039, 47040, 47041, 47042, 47043, 47044, 47045, 47046, 47048, 47049, 47050, 47055, 47056, 47058, 47059, 47060, 47061, 47062, 47063, 47064, 47065, 47066, 47067, 47068, 47069, 47070, 47071, 47072, 47073, 47074, 47075, 47076, 47077, 47078, 47079, 47080, 47081, 47082, 47084, 47085, 47086, 47087, 47088, 47089, 47090, 47092, 47093, 47094, 47095, 47096, 47097, 47099, 47100, 47101, 47102, 47103, 47104, 47105, 47106, 47107, 47108, 47109, 47110, 47111, 47112, 47113, 47114, 47115, 47116, 47117, 47118, 47120, 47121, 47122, 47123, 47124, 47125, 47126, 47127, 47128, 47129, 47130, 47131, 47132, 47133, 47134, 47135, 47136, 47137, 47138, 47139, 47140, 47141, 47142, 47143, 47144, 47145, 47146, 47147, 47148, 47149, 47150, 47151, 47152, 47153, 47154, 47155, 47156, 47157, 47158, 47159, 47160, 47161, 47162, 47163, 47164, 47165, 47166, 47167, 47168, 47169, 47170, 47171, 47172, 47173, 47174, 47175, 47176, 47177, 47178, 47179, 47180, 47181, 47183, 47184, 47185, 47186, 47187, 47188, 47190, 47191, 47192, 47193, 47194, 47195, 47196, 47197, 47198, 47199, 47200, 47201, 47202, 47203, 47204, 47205, 47206, 47207, 47208, 47209, 47210, 47211, 47212, 47213, 47214, 47215, 47216, 47217, 47218, 47219, 47220, 47221, 47222, 47223, 47224, 47225, 47226, 47227, 47228, 47229, 47230, 47231, 47232, 47233, 47234, 47235, 47236, 47237, 47238, 47239, 47240, 47241, 47242, 47243, 47244, 47245, 47246, 47247, 47248, 47249, 47250, 47251, 47252, 47253, 47254, 47255, 47256, 47257, 47258, 47259, 47260, 47261, 47262, 47263, 47264, 47265, 47266, 47267, 47268, 47269, 47270, 47271, 47272, 47273, 47275, 47276, 47277, 47278, 47279, 47280, 47281, 47282, 47283, 47284, 47285, 47286, 47287, 47288, 47289, 47290, 47291, 47292, 47293, 47294, 47295, 47296, 47297, 47298, 47299, 47300, 47301, 47302, 47303, 47304, 47305, 47306, 47307, 47308, 47310, 47311, 47312, 47313, 47314, 47315, 47316, 47317, 47318, 47319, 47320, 47321, 47322, 47323, 47324, 47325, 47326, 47327, 47328, 47329, 47330, 47331, 47332, 47333, 47334, 47335, 47336, 47337, 47338, 47339, 47340, 47341, 47342, 47343, 47344, 47345, 47346, 47347, 47348, 47349, 47350, 47351, 47352, 47353, 47354, 47355, 47356, 47357, 47358, 47359, 47360, 47361, 47362, 47363, 47364, 47365, 47366, 47367, 47368, 47369, 47370, 47371, 47372, 47373, 47376, 47377, 47378, 47379, 47380, 47381, 47382, 47383, 47384, 47385, 47386, 47387, 47388, 47389, 47390, 47391, 47392, 47393, 47394, 47395, 47396, 47397, 47398, 47399, 47400, 47401, 47402, 47403, 47404, 47405, 47406, 47407, 47408, 47409, 47410, 47414, 47415, 47416, 47417, 47418, 47419, 47420, 47422, 47424, 47427, 47428, 47429, 47430, 47431, 47432, 47433, 47434, 47435, 47436, 47437, 47438, 47439, 47440, 47441, 47442, 47443, 47444, 47445, 47446, 47447, 47448, 47449, 47450, 47451, 47452, 47453, 47454, 47455, 47459, 47460, 47461, 47462, 47463, 47464, 47465, 47466, 47467, 47468, 47469, 47470, 47471, 47472, 47473, 47474, 47475, 47476, 47477, 47478, 47479, 47480, 47481, 47482, 47483, 47484, 47485, 47486, 47487, 47488, 47489, 47490, 47491, 47492, 47493, 47494, 47495, 47496, 47497, 47498, 47499, 47500, 47501, 47502, 47503, 47504, 47505, 47506, 47507, 47508, 47509, 47511, 47512, 47513, 47514, 47515, 47516, 47517, 47518, 47519, 47520, 47521); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at 5ce74f466926. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 96 (Germany): 3025 entries, 9943 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 1038 run records, 27,744,487 children (seeds 47520, 47521, 47522, 47524, 47525, 47526, 47527, 47528, 47529, 47530, 47531, 47532, 47533, 47534, 47535, 47536, 47537, 47538, 47539, 47540, 47541, 47542, 47543, 47544, 47545, 47546, 47547, 47548, 47550, 47552, 47553, 47554, 47555, 47556, 47557, 47558, 47559, 47560, 47561, 47562, 47563, 47564, 47565, 47566, 47567, 47568, 47570, 47571, 47572, 47573, 47574, 47575, 47576, 47577, 47578, 47579, 47580, 47581, 47582, 47583, 47584, 47585, 47586, 47587, 47588, 47589, 47590, 47591, 47592, 47593, 47594, 47595, 47596, 47597, 47598, 47599, 47600, 47601, 47602, 47603, 47604, 47605, 47606, 47607, 47608, 47609, 47610, 47611, 47612, 47613, 47614, 47615, 47616, 47617, 47618, 47619, 47620, 47621, 47622, 47623, 47624, 47625, 47626, 47627, 47628, 47629, 47630, 47631, 47632, 47633, 47634, 47635, 47636, 47637, 47638, 47640, 47641, 47643, 47648, 47649, 47650, 47651, 47652, 47653, 47654, 47655, 47656, 47657, 47658, 47659, 47660, 47661, 47662, 47664, 47665, 47666, 47667, 47668, 47669, 47670, 47671, 47672, 47673, 47674, 47675, 47676, 47677, 47678, 47679, 47680, 47681, 47682, 47683, 47684, 47685, 47686, 47687, 47688, 47690, 47692, 47693, 47694, 47695, 47696, 47697, 47698, 47699, 47700, 47701, 47702, 47703, 47704, 47705, 47706, 47707, 47708, 47709, 47710, 47711, 47712, 47713, 47714, 47715, 47718, 47719, 47720, 47721, 47722, 47723, 47724, 47725, 47726, 47727, 47728, 47729, 47730, 47731, 47732, 47733, 47734, 47735, 47736, 47737, 47738, 47739, 47740, 47741, 47742, 47743, 47744, 47745, 47746, 47747, 47748, 47749, 47750, 47751); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at 05c57c6b0666. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
  de_aztec 97 (Germany): 3026 entries, 9943 arcs, 1 crashes filed.
  Banked by rig_bank from the rig's own tree under section M item 7: 49 run records, 1,661,976 children (seeds 47740, 47741, 47743, 47744, 47745, 47746, 47747, 47748, 47749, 47750, 47751, 47752, 47753, 47755, 47756, 47757, 47758, 47761, 47762); totals from the merged tree. Crash events in the banked runs: 0. The rig's tree at 11f48d8a1637. Crash records replayed at main's head: race_state: 0 promoted, 0 redundant (fixed, reaching nothing new), 0 still crash. Retired echoes not re-banked: 3.
- v3.12.71 FULL STAMP DONE: GitHub
  release published
  2026-10-25T22:02:36Z by
  github-actions[bot], 13 assets;
  all 12 SHA384SUMS entries verify
  on downloaded copies
  (~/workspace/stamp-3.12.71/);
  wheel and sdist SHA-256 match
  PyPI; GHCR v3.12.71 and latest
  both resolve (200, 2 manifests);
  GitLab release v3.12.71 carries
  13 asset links. Tag build
  40237339272: every publish job
  success; the run's red was
  test-macos (the known flaky leg,
  Q51). The verification itself
  was completed earlier; this line
  was the part still owed.
- VM rig loop corrected
  2026-10-28: the grow loop now
  works in the reset clone
  (hp-vm-src) instead of rsyncing
  code into hp-p2 — a run record's
  head is its clone's git HEAD,
  and hp-p2's never moved, so VM
  records carried 624e0d0e388f
  while the code under test
  changed. Grow 6430's fragment
  records (8 records, 120,525
  children, 0 crashes) are banked
  with this line. The 17 crash
  records hp-p2 still held (grows
  27–28, queries) are all retired
  on main as redundant, replayed
  on the fixed tree; no Q109 is
  owed. rig_bank's VM-rig grow
  count restarts where its line
  format diverges from the
  hand-banked lines; seeds key
  the grows unambiguously.
- Stamp backlog batch,
  2026-10-28: the grind's lines
  for 81 releases, oldest first.
  Every SHA384SUMS set verifies
  and every PyPI digest matches;
  GitLab lines marked recheck
  were re-read after this VM's
  truncated first reads.
  v3.13.9's linux-arm64 entry
  read BAD on a truncated
  download and verifies on a
  fresh one; its line carries
  the note.
- v3.12.48 FULL STAMP: GitHub
  release published
  2026-10-22T22:27:33Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.48.tar.gz
  OK; GHCR v3.12.48 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 39862694402:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.12.49 FULL STAMP: GitHub
  release published
  2026-10-22T22:29:20Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.49.tar.gz
  OK; GHCR v3.12.49 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 39862721340:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.12.50 FULL STAMP: GitHub
  release published
  2026-10-22T22:29:02Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.50.tar.gz
  OK; GHCR v3.12.50 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 39862747983:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.12.51 FULL STAMP: GitHub
  release published
  2026-10-22T23:00:22Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.51.tar.gz
  OK; GHCR v3.12.51 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 39868303814:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.12.53 FULL STAMP: GitHub
  release published
  2026-10-23T00:26:55Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.53.tar.gz
  OK; GHCR v3.12.53 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 39877591090:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.12.54 FULL STAMP: GitHub
  release published
  2026-10-23T01:02:52Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.54.tar.gz
  OK; GHCR v3.12.54 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 39881063666:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.12.56 FULL STAMP: GitHub
  release published
  2026-10-23T03:00:02Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.56.tar.gz
  OK; GHCR v3.12.56 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 39891950752:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.12.58 FULL STAMP: GitHub
  release published
  2026-10-24T01:10:06Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.58.tar.gz
  OK; GHCR v3.12.58 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40047875139:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed [].
- v3.12.59 FULL STAMP: GitHub
  release published
  2026-10-24T02:49:14Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.59.tar.gz
  OK; GHCR v3.12.59 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40055244822:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.12.60 FULL STAMP: GitHub
  release published
  2026-10-24T08:02:56Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.60.tar.gz
  OK; GHCR v3.12.60 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40076033672:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.12.61 FULL STAMP: GitHub
  release published
  2026-10-24T08:34:17Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.61.tar.gz
  OK; GHCR v3.12.61 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40078077256:
  conclusion=success, publish jobs
  {'gitlab': 'success', 'release':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.12.62 FULL STAMP: GitHub
  release published
  2026-10-24T19:07:47Z by github-
  actions[bot], 13 assets;
  SHA384SUMS unread on downloaded
  copies; PyPI unread; GHCR
  unread; GitLab unread.
- v3.12.63 FULL STAMP: GitHub
  release published
  2026-10-24T19:42:55Z by github-
  actions[bot], 13 assets;
  SHA384SUMS unread on downloaded
  copies; PyPI unread; GHCR
  unread; GitLab unread.
- v3.12.65 FULL STAMP: GitHub
  release published
  2026-10-24T23:43:58Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.65.tar.gz
  OK; GHCR unread; GitLab unread.
- v3.12.72 FULL STAMP: GitHub
  release published
  2026-10-25T22:07:07Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.72.tar.gz
  OK; GHCR v3.12.72 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40238030310:
  conclusion=failure, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed ['test-
  macos'].
- v3.12.77 FULL STAMP: GitHub
  release published
  2026-10-25T23:46:55Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.77.tar.gz
  OK; GHCR v3.12.77 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40245877234:
  conclusion=failure, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed
  ['test-macos'].
- v3.12.78 FULL STAMP: GitHub
  release published
  2026-10-26T00:05:09Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.12.78.tar.gz
  OK; GHCR v3.12.78 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40246969438:
  conclusion=failure, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed
  ['test-macos'].
- v3.13.0 FULL STAMP: GitHub
  release published
  2026-10-26T00:20:30Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.0.tar.gz
  OK; GHCR v3.13.0 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40248156965:
  conclusion=failure, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed ['test-
  macos'].
- v3.13.1 FULL STAMP: GitHub
  release published
  2026-10-26T00:30:03Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.1.tar.gz
  OK; GHCR v3.13.1 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40248825201:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.13.2 FULL STAMP: GitHub
  release published
  2026-10-26T00:30:42Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.2.tar.gz
  OK; GHCR v3.13.2 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40248857457:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.3 FULL STAMP: GitHub
  release published
  2026-10-26T02:19:20Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.3.tar.gz
  OK; GHCR v3.13.3 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40257662056:
  conclusion=failure, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed ['test-
  macos'].
- v3.13.4 FULL STAMP: GitHub
  release published
  2026-10-26T02:39:41Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.4.tar.gz
  OK; GHCR v3.13.4 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40259406463:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.13.5 FULL STAMP: GitHub
  release published
  2026-10-26T03:11:42Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.5.tar.gz
  OK; GHCR v3.13.5 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40262269280:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed [].
- v3.13.6 FULL STAMP: GitHub
  release published
  2026-10-26T03:34:43Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.6.tar.gz
  OK; GHCR v3.13.6 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40264039530:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.13.7 FULL STAMP: GitHub
  release published
  2026-10-26T03:54:04Z by github-
  actions[bot], 13 assets;
  SHA384SUMS unread on downloaded
  copies; PyPI unread; GHCR
  unread; GitLab unread.
- v3.13.8 FULL STAMP: GitHub
  release published
  2026-10-26T04:23:31Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.8.tar.gz
  OK; GHCR unread; GitLab unread.
- v3.13.9 FULL STAMP: GitHub
  release published
  2026-10-26T04:47:16Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify (the linux-arm64 entry
  read bad on the grind's
  truncated download; re-verified
  on a fresh 69,737,191-byte
  download, sha384 matches the
  sums entry) on downloaded
  copies; PyPI any.whl OK,
  3.13.9.tar.gz OK; GHCR unread;
  GitLab unread.
- v3.13.10 FULL STAMP: GitHub
  release published
  2026-10-26T05:19:22Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.10.tar.gz
  OK; GHCR unread; GitLab unread.
- v3.13.11 FULL STAMP: GitHub
  release published
  2026-10-26T05:42:41Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.11.tar.gz
  OK; GHCR unread; GitLab unread.
- v3.13.12 FULL STAMP: GitHub
  release published
  2026-10-26T06:04:49Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.12.tar.gz
  OK; GHCR unread; GitLab unread.
- v3.13.13 FULL STAMP: GitHub
  release published
  2026-10-26T06:26:16Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.13.tar.gz
  OK; GHCR unread; GitLab unread.
- v3.13.14 FULL STAMP: GitHub
  release published
  2026-10-26T06:59:15Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.14.tar.gz
  OK; GHCR unread; GitLab unread.
- v3.13.15 FULL STAMP: GitHub
  release published
  2026-10-26T07:24:22Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.15.tar.gz
  OK; GHCR unread; GitLab unread.
- v3.13.16 FULL STAMP: GitHub
  release published
  2026-10-26T08:05:36Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.16.tar.gz
  OK; GHCR unread; GitLab unread.
- v3.13.17 FULL STAMP: GitHub
  release published
  2026-10-26T08:26:04Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.17.tar.gz
  OK; GHCR unread; GitLab unread.
- v3.13.18 FULL STAMP: GitHub
  release published
  2026-10-26T08:47:56Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.18.tar.gz
  OK; GHCR v3.13.18 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40293565737:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed [].
- v3.13.19 FULL STAMP: GitHub
  release published
  2026-10-26T09:11:38Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.19.tar.gz
  OK; GHCR v3.13.19 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40296167125:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.13.20 FULL STAMP: GitHub
  release published
  2026-10-26T09:33:44Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.20.tar.gz
  OK; GHCR v3.13.20 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40299186281:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.21 FULL STAMP: GitHub
  release published
  2026-10-26T09:54:36Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.21.tar.gz
  OK; GHCR v3.13.21 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40301970409:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed [].
- v3.13.22 FULL STAMP: GitHub
  release published
  2026-10-26T10:53:51Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.22.tar.gz
  OK; GHCR v3.13.22 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40309678332:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.13.23 FULL STAMP: GitHub
  release published
  2026-10-26T11:15:33Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.23.tar.gz
  OK; GHCR v3.13.23 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40312408033:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed [].
- v3.13.24 FULL STAMP: GitHub
  release published
  2026-10-26T11:34:30Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.24.tar.gz
  OK; GHCR v3.13.24 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40314881144:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.25 FULL STAMP: GitHub
  release published
  2026-10-26T11:56:37Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.25.tar.gz
  OK; GHCR v3.13.25 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40317570770:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.13.26 FULL STAMP: GitHub
  release published
  2026-10-26T12:19:07Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.26.tar.gz
  OK; GHCR v3.13.26 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40320262516:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.27 FULL STAMP: GitHub
  release published
  2026-10-26T12:54:53Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.27.tar.gz
  OK; GHCR v3.13.27 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40324472987:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.28 FULL STAMP: GitHub
  release published
  2026-10-26T13:17:03Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.28.tar.gz
  OK; GHCR v3.13.28 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40327768700:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed [].
- v3.13.29 FULL STAMP: GitHub
  release published
  2026-10-26T13:47:30Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.29.tar.gz
  OK; GHCR v3.13.29 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40332212407:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.30 FULL STAMP: GitHub
  release published
  2026-10-26T14:11:39Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.30.tar.gz
  OK; GHCR v3.13.30 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40335600649:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.13.31 FULL STAMP: GitHub
  release published
  2026-10-26T14:34:22Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.31.tar.gz
  OK; GHCR v3.13.31 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40339290486:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed [].
- v3.13.32 FULL STAMP: GitHub
  release published
  2026-10-26T14:58:05Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.32.tar.gz
  OK; GHCR v3.13.32 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40342893714:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed [].
- v3.13.33 FULL STAMP: GitHub
  release published
  2026-10-26T15:23:02Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.33.tar.gz
  OK; GHCR v3.13.33 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40346969458:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.34 FULL STAMP: GitHub
  release published
  2026-10-26T16:18:51Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.34.tar.gz
  OK; GHCR v3.13.34 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40354900506:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.13.35 FULL STAMP: GitHub
  release published
  2026-10-26T16:40:53Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.35.tar.gz
  OK; GHCR v3.13.35 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40359842622:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.36 FULL STAMP: GitHub
  release published
  2026-10-26T17:03:12Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.36.tar.gz
  OK; GHCR v3.13.36 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40363279669:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.13.37 FULL STAMP: GitHub
  release published
  2026-10-26T17:24:19Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.37.tar.gz
  OK; GHCR v3.13.37 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40366643347:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed [].
- v3.13.38 FULL STAMP: GitHub
  release published
  2026-10-26T17:47:30Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.38.tar.gz
  OK; GHCR v3.13.38 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40370180762:
  conclusion=failure, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed ['test-
  macos'].
- v3.13.39 FULL STAMP: GitHub
  release published
  2026-10-26T18:10:05Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.39.tar.gz
  OK; GHCR v3.13.39 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40373725019:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed [].
- v3.13.40 FULL STAMP: GitHub
  release published
  2026-10-26T18:34:19Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.40.tar.gz
  OK; GHCR v3.13.40 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40377287713:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed [].
- v3.13.41 FULL STAMP: GitHub
  release published
  2026-10-26T18:57:01Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.41.tar.gz
  OK; GHCR v3.13.41 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40381111770:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.13.42 FULL STAMP: GitHub
  release published
  2026-10-26T19:33:58Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.42.tar.gz
  OK; GHCR v3.13.42 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40386335802:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.13.43 FULL STAMP: GitHub
  release published
  2026-10-26T20:11:34Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.43.tar.gz
  OK; GHCR v3.13.43 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40391756814:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed [].
- v3.13.44 FULL STAMP: GitHub
  release published
  2026-10-26T20:36:11Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.44.tar.gz
  OK; GHCR v3.13.44 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40395489494:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.45 FULL STAMP: GitHub
  release published
  2026-10-26T20:58:55Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.45.tar.gz
  OK; GHCR v3.13.45 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40398886108:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.13.46 FULL STAMP: GitHub
  release published
  2026-10-26T21:20:00Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.46.tar.gz
  OK; GHCR v3.13.46 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40401954040:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed [].
- v3.13.47 FULL STAMP: GitHub
  release published
  2026-10-26T21:41:43Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.47.tar.gz
  OK; GHCR v3.13.47 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40405180607:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.13.48 FULL STAMP: GitHub
  release published
  2026-10-26T22:04:35Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.48.tar.gz
  OK; GHCR v3.13.48 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40408260811:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.13.49 FULL STAMP: GitHub
  release published
  2026-10-26T22:35:00Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.49.tar.gz
  OK; GHCR v3.13.49 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40410990275:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.50 FULL STAMP: GitHub
  release published
  2026-10-26T22:57:32Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.50.tar.gz
  OK; GHCR v3.13.50 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40415009921:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed [].
- v3.13.51 FULL STAMP: GitHub
  release published
  2026-10-26T23:38:04Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.51.tar.gz
  OK; GHCR v3.13.51 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40419948463:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.13.52 FULL STAMP: GitHub
  release published
  2026-10-27T00:02:48Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.52.tar.gz
  OK; GHCR v3.13.52 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40422595692:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.13.53 FULL STAMP: GitHub
  release published
  2026-10-27T00:56:03Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.53.tar.gz
  OK; GHCR v3.13.53 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40428480717:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.54 FULL STAMP: GitHub
  release published
  2026-10-27T01:34:40Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.54.tar.gz
  OK; GHCR v3.13.54 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40431521910:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed [].
- v3.13.55 FULL STAMP: GitHub
  release published
  2026-10-27T02:02:42Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.55.tar.gz
  OK; GHCR v3.13.55 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40435187827:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.56 FULL STAMP: GitHub
  release published
  2026-10-27T02:31:52Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.56.tar.gz
  OK; GHCR v3.13.56 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40438157426:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.57 FULL STAMP: GitHub
  release published
  2026-10-27T03:00:51Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.57.tar.gz
  OK; GHCR v3.13.57 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40440120942:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.13.58 FULL STAMP: GitHub
  release published
  2026-10-27T03:22:29Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.58.tar.gz
  OK; GHCR v3.13.58 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40443068629:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.13.59 FULL STAMP: GitHub
  release published
  2026-10-27T03:45:39Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.59.tar.gz
  OK; GHCR v3.13.59 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40445016319:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.60 FULL STAMP: GitHub
  release published
  2026-10-27T05:30:37Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.60.tar.gz
  OK; GHCR v3.13.60 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40454755060:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.61 FULL STAMP: GitHub
  release published
  2026-10-27T05:54:07Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.61.tar.gz
  OK; GHCR v3.13.61 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40456969193:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed [].
- v3.13.62 FULL STAMP: GitHub
  release published
  2026-10-27T06:27:20Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.62.tar.gz
  OK; GHCR v3.13.62 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40460057113:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.13.63 FULL STAMP: GitHub
  release published
  2026-10-27T07:00:02Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.63.tar.gz
  OK; GHCR v3.13.63 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40463318799:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.13.64 FULL STAMP: GitHub
  release published
  2026-10-27T07:35:06Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.64.tar.gz
  OK; GHCR v3.13.64 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40466912908:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed [].
- v3.13.65 FULL STAMP: GitHub
  release published
  2026-10-27T07:58:41Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.65.tar.gz
  OK; GHCR v3.13.65 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40469239359:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.13.66 FULL STAMP: GitHub
  release published
  2026-10-27T08:40:13Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.66.tar.gz
  OK; GHCR v3.13.66 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40473949166:
  conclusion=failure, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed
  ['test-macos'].
- v3.13.67 FULL STAMP: GitHub
  release published
  2026-10-27T14:19:07Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.13.67.tar.gz
  OK; GHCR v3.13.67 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40518220647:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.14.0 FULL STAMP: GitHub
  release published
  2026-10-27T14:39:21Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.0.tar.gz
  OK; GHCR v3.14.0 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40521471236:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.14.1 FULL STAMP: GitHub
  release published
  2026-10-27T16:46:40Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.1.tar.gz
  OK; GHCR v3.14.1 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40542340879:
  conclusion=failure, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.14.3 FULL STAMP: GitHub
  release published
  2026-10-27T22:42:02Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.3.tar.gz
  OK; GHCR v3.14.3 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40595251192:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success',
  'gitlab': 'success', 'pypi-
  publish': 'success'}, failed [].
- v3.14.4 FULL STAMP: GitHub
  release published
  2026-10-27T23:02:41Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.4.tar.gz
  OK; GHCR v3.14.4 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40597869052:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.14.6 FULL STAMP: GitHub
  release published
  2026-10-28T01:17:31Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.6.tar.gz
  OK; GHCR v3.14.6 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40613007120:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed [].
- v3.14.7 FULL STAMP: GitHub
  release published
  2026-10-28T04:48:02Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.7.tar.gz
  OK; GHCR v3.14.7 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40633255214:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.14.8 FULL STAMP: GitHub
  release published
  2026-10-28T15:09:39Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.8.tar.gz
  OK; GHCR v3.14.8 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40710134053:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.14.9 FULL STAMP: GitHub
  release published
  2026-10-28T18:20:16Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.9.tar.gz
  OK; GHCR v3.14.9 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40741466491:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed [].
- v3.14.12 FULL STAMP: GitHub
  release published
  2026-10-28T19:21:16Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.12.tar.gz
  OK; GHCR v3.14.12 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40751539537:
  conclusion=failure, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.14.13 FULL STAMP: GitHub
  release published
  2026-10-28T21:21:20Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.13.tar.gz
  OK; GHCR v3.14.13 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40769540438:
  conclusion=success, publish jobs
  {'release': 'success',
  'sourceforge': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success'}, failed [].
- v3.14.14 FULL STAMP: GitHub
  release published
  2026-10-29T00:16:18Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.14.tar.gz
  OK; GHCR v3.14.14 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40791481396:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.14.15 FULL STAMP: GitHub
  release published
  2026-10-29T01:41:12Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.15.tar.gz
  OK; GHCR v3.14.15 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40800631418:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed [].
- v3.14.16 FULL STAMP: GitHub
  release published
  2026-10-29T05:00:54Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.16.tar.gz
  OK; GHCR v3.14.16 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40819804091:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed [].
- v3.14.17 FULL STAMP: GitHub
  release published
  2026-10-29T04:37:58Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.17.tar.gz
  OK; GHCR v3.14.17 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40817751846:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed [].
- v3.14.18 FULL STAMP: GitHub
  release published
  2026-10-29T04:51:35Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.18.tar.gz
  OK; GHCR v3.14.18 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40818992694:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed [].
- v3.14.19 FULL STAMP: GitHub
  release published
  2026-10-29T05:44:21Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.19.tar.gz
  OK; GHCR v3.14.19 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40824043453:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'sourceforge':
  'success', 'pypi-publish':
  'success'}, failed [].
- v3.14.20 FULL STAMP: GitHub
  release published
  2026-10-29T06:42:29Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.20.tar.gz
  OK; GHCR v3.14.20 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40829600413:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed [].
- v3.14.21 FULL STAMP: GitHub
  release published
  2026-10-29T07:10:14Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.21.tar.gz
  OK; GHCR v3.14.21 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40832511851:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success', 'gitlab':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.14.22 FULL STAMP: GitHub
  release published
  2026-10-29T08:11:16Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.22.tar.gz
  OK; GHCR v3.14.22 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40838922456:
  conclusion=success, publish jobs
  {'release': 'success', 'gitlab':
  'success', 'pypi-publish':
  'success', 'sourceforge':
  'success'}, failed [].
- v3.14.23 FULL STAMP: GitHub
  release published
  2026-10-29T10:40:36Z by github-
  actions[bot], 13 assets;
  SHA384SUMS 12 entries, all
  verify on downloaded copies;
  PyPI any.whl OK, 3.14.23.tar.gz
  OK; GHCR v3.14.23 200/2
  manifests, latest 200/2
  manifests; GitLab asset
  links=13. Tag build 40857781158:
  conclusion=success, publish jobs
  {'release': 'success', 'pypi-
  publish': 'success',
  'sourceforge': 'success',
  'gitlab': 'success'}, failed [].
