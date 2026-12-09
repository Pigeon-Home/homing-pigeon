# Agent-Stamp: 30000f1a-3b4c-4d5e-8f6a-7b8c9d0e1f2a
"""Every skip in the suite is registered, with its reason to exist.

2026-10-21 found three kinds of skip the suite could not see: three
tests disabled with `if True: self.skipTest(...)` and left that way;
the bwrap sandbox proofs skipping on every CI run because nothing
installed bwrap; and a z3 proof that looked like coverage and was a
dev-time convenience. All three were green from the outside.

This test makes a skip a declared thing. Every literal reason passed
to skipUnless / skipIf / skipTest / SkipTest must appear below with
one line saying why that skip is legitimate and where the test DOES
run. A new skip fails here until it is written down; a registered
reason no test uses any more fails too, so the list cannot rot. The
reasons are matched exactly, so changing the wording is also a
deliberate act.

Where a reason says "runs in <job>", runner/tests/test_build_config.py or
the workflow in question is where that promise is kept.
"""
import ast
import os
import unittest

ROOT = os.path.join(os.path.dirname(__file__), "..", "..")
TESTS = os.path.dirname(os.path.abspath(__file__))

# reason -> why this skip is legitimate, and where the test runs.
REGISTERED = {
    # ---- fixtures of the switch-proof tool (test_switch_proofs) -----
    # Fake test cases built inside a function, never collected by
    # discovery: they exist so the tool's SKIPPED verdict and its
    # "one skip beside a pass is still a proof" rule are pinned.
    "not on this leg": "a fake case the switch-proof tool judges, never expected to run as a test",
    "unix only": "a fake case the switch-proof tool judges, never expected to run as a test",
    "the sandbox probe is Linux-only":
        "test_confinement's scripted bwrap: startup_problem answers "
        "off Linux before it looks for bwrap; runs in the ubuntu jobs",
    "running as root":
        "test_switch_proofs: the --root refusal cannot be shown when the "
        "process is root; runs in every non-root job",
    "the job_user root refusal needs a non-root process":
        "test_decision1_startup_gates_refuse: a root process can apply the job_user "
        "demote, so the startup refusal cannot fire for one; runs in "
        "every non-root job, and the gate's branches are pinned at "
        "the function in test_security_config",
    "git is not on PATH":
        "test_regression_guard's and test_approvalguard's "
        "temporary-repository tests; git is on "
        "every CI leg's PATH, so they run in every job",
    "sys.monitoring needs Python 3.12 or later":
        "test_linecov: the stdlib line-coverage tool rides on "
        "sys.monitoring; runs on every leg at 3.12 and later",
    "the coverage id is already held by this run":
        "test_linecov's fallback leg: when coverage.py measures the run "
        "through sys.monitoring the coverage id is taken and the tool's "
        "own run in the other tests already shows the fallback",
    "hypothesis is not installed on this box":
        "runner/tests/_compat.require_hypothesis: the property and fuzz "
        "modules on an air-gapped box or a rig with no package index; "
        "never under CI, where every leg installs the pinned hypothesis "
        "and a missing one fails at import",
    "no SIGALRM on this platform":
        "test_de_dust_survivors' timeout verdict rides on SIGALRM, "
        "which Windows does not have; the Linux and macOS legs run it",
    "IPv6 loopback is not available on this host":
        "test_dtls_ipv6's real-socket legs bind ::1; a host with no "
        "IPv6 loopback cannot run them, and every parser/refusal leg "
        "still runs there; runs on this VM and on hosts with ::1",
    # ---- platform splits: each side runs in its own CI job ----------
    "Linux-only suite: it pins POSIX modes, nofollow opens, signals, "
    "and systemd units, and runs in the Linux test job":
        "the test_linux_* modules; run in the ubuntu test job",
    "POSIX installer path": "run on ubuntu and macOS; Windows has its own",
    "POSIX only": "run on ubuntu and macOS",
    "the shell's 2 bars are measured on Linux":
        "test_v4_at_a_limit: the bars are bash's grammar stack and "
        "the stack the system gives the shell, measured on Linux; "
        "run in the ubuntu test job. The system bash of macOS is "
        "another build with its own numbers",
    "this bash reads a pipeline of 20,000 commands":
        "test_v4_at_a_limit: the grammar's bar is found by asking "
        "bash. The bash the page names refuses a pipeline of 3,334 "
        "commands, so the ubuntu test job runs these; a bash built "
        "with a deeper grammar stack has no bar under 20,000 to "
        "hold the claim against",
    "the shells and the runner's memory are read on Linux":
        "test_v4_the_bars and test_v4_the_held_output: the census "
        "is read by the syntax checks of bash and dash, and a "
        "process's memory at its highest is read in kilobytes as "
        "Linux reports it; run in the ubuntu test job. The other "
        "systems report that reading in units of their own",
    "the job's tree is counted on Linux here":
        "test_v4_the_bars, finding F20: a job that holds 70 "
        "processes is killed by the runner's watch and 1 that "
        "holds 60 is not, run through the real gate with bash; run "
        "in the ubuntu test job. The watch's count itself is held "
        "on every system by the tests beside it, with a count "
        "handed in",
    "the Windows backend's pumps are read on Windows":
        "test_v4_the_held_output: 1 test starts a real process "
        "under the Windows backend's Job Object and reads it with "
        "the backend's own pumps; run in the windows test jobs. "
        "The lines of the pumps are held on every system by the "
        "test beside it",
    "the live userenv binding exists only on a Windows backend host":
        "test_windows_appcontainer: 1 test reads the live "
        "CreateAppContainerProfile binding's declared parameter "
        "shape, which exists only where the Windows backend is "
        "real; run in the windows test jobs. The same shape is "
        "held on every system by the source pins beside it",
    "the place and the folder are the Linux sandbox's":
        "test_v4_the_place and test_v4_the_folder: the work mount "
        "and the job's folder under enforce are the Linux "
        "sandbox's; run in the ubuntu test job. macOS and Windows "
        "confine a job with backends of their own, which these "
        "pages do not measure",
    "the sandbox does not engage here":
        "test_v4_the_place: the rows are run under enforce, and "
        "the runner refuses a job under enforce where its sandbox "
        "reports a startup problem; these run on a host where the "
        "sandbox engages, and the same module's other tests hold "
        "the refusal where it does not",
    "POSIX mode bits only":
        "test_personal_docs_shelter: the shelter folder's 0o700 pin "
        "reads POSIX stat mode bits, which Windows stat does not "
        "carry; runs on ubuntu and macOS",
    "pwsh is not installed; the PowerShell half of this rung was not run":
        "the content-rung PowerShell legs; pwsh runs in the Windows "
        "job, and the bash and gate legs in the same modules run in "
        "every job",
    "the macOS sh parser is not on this machine; bash 3.2.57 was not "
    "found at HP_MACOS_SH or /tmp/macos-sh, and bash 5 is not that parser":
        "test_proof_sh_macos runs on a machine that provides the "
        "bash 3.2.57 binary at HP_MACOS_SH or /tmp/macos-sh; "
        "substituting bash 5 would prove a different parser",
    "FreeBSD sh is not on this machine. Its sources are the FreeBSD "
    "base system and do not build with the Linux toolchain here, and "
    "qemu-user runs Linux binaries, not FreeBSD ones. dash was not "
    "used in its place":
        "test_proof_sh_freebsd runs on a machine that provides the "
        "FreeBSD sh binary at HP_FREEBSD_SH or /tmp/freebsd-sh; "
        "substituting dash would prove a different shell",
    "the FreeBSD release here is not 15.2, so its sh is not the "
    "15.2 shell this harness targets":
        "test_proof_sh_freebsd_15_2 runs on a FreeBSD 15.2 machine "
        "(the bare-machine runbook in content-sh-freebsd-15-2-runbook.md); "
        "a 15.0 or 14.x shell is a different release's program and "
        "answers under test_proof_sh_freebsd instead",
    "this leg pins the non-FreeBSD finder rule and runs on the "
    "other hosts":
        "test_proof_sh_freebsd_15_2's finder leg: /bin/sh is only "
        "ever taken on a FreeBSD host; the leg runs on every "
        "non-FreeBSD host, which is where the rule can bite",
    "kill_tree's group and extra-pid legs are POSIX-only":
        "test_runner_last_edges; the legs drive POSIX process-group "
        "signalling and run on ubuntu and macOS -- the Windows "
        "kill_tree legs in the same module run in the Windows job",
    "needs a /proc to scan":
        "the service-watch live-read smoke test; runs in the Linux "
        "CI job, and the function's branches run everywhere via a "
        "scripted /proc",
    "needs bwrap on Linux":
        "test_confinement; the sandbox proofs run in the ubuntu test job, "
        "where bwrap is installed",
    "sandbox cannot engage on this machine (startup probe)":
        "test_confinement enforce classes (Q10); they run where the "
        "startup probe's trial run succeeds -- the env-axes job at "
        "restriction 0 and any host whose bwrap can start",
    "canary scripts are POSIX sh scripts":
        "test_campaign_canary; the lifted scripts are the "
        "campaign loop's verbatim sh shapes and run wherever the "
        "executor runs POSIX jobs (every non-Windows leg)",
    "sandbox engages on this machine (startup probe)":
        "test_campaign_canary's enforce-fallback arm; it runs "
        "where the startup probe cannot start bwrap -- a box "
        "with no bwrap installed and the macOS leg -- while the "
        "enforce arm beside it runs where the probe succeeds",
    "the startup probe's Linux branch":
        "test_confinement startup-problem scripts; run in the "
        "Linux test job -- the probe answers at its platform "
        "guard on every other platform",
    "uid reporting is POSIX":
        "test_secret_files_job_user; run on ubuntu and macOS",
    "git not installed": "test_make_snapshot builds throwaway repos; git is "
                         "on every CI runner, so this runs everywhere CI does",
    "POSIX quoting is the live shell here": "run on ubuntu and macOS",
    "POSIX-shaped fixture (/bin tools, LF offsets, /proc)":
        "test_doc_default_divergences hunt fixtures; run on POSIX",
    "Unix mode bits": "run on ubuntu and macOS",
    "POSIX symlink fixture": "test_job_files; an output symlinked out of the "
                             "workdir is built with os.symlink, which Windows "
                             "refuses without a privilege; runs on ubuntu and macOS",
    "entry kinds need POSIX links and fifos":
        "test_platinum_runner's workspace sweep plants symlinks and a "
        "fifo; run on ubuntu and macOS",
    "ACL home differs on Windows": "run on POSIX; Windows path tested separately",
    "AV path finding differs on Windows": "run on POSIX",
    "chmod behavior differs on Windows": "run on POSIX",
    "console behavior differs on Windows": "run on POSIX",
    "execute_job fixtures are POSIX shell": "run on POSIX",
    "exec jobs are POSIX sh scripts": "run on POSIX",
    "loop cycles are POSIX sh scripts":
        "test_campaign_loop_cycles; run on ubuntu and macOS",
    "loop variants are POSIX sh scripts":
        "test_campaign_loop_variants; run on ubuntu and macOS",
    "host tools required":
        "test_campaign_loop_variants needs uptime/hostname; runs on every "
        "POSIX CI runner, which all have them",
    "df/free required":
        "test_campaign_loop_variants needs df and free; runs in the ubuntu "
        "test job, which has both (macOS has no free)",
    "field scenarios use sh": "run on POSIX (and confined on ubuntu, with bwrap)",
    "frozen tree layout differs on Windows": "run on POSIX",
    "geteuid is POSIX": "run on POSIX",
    "cannot create a symlink here":
        "the host refuses symlink creation (a Windows "
        "privilege); run where symlinks can be created",
    "a Windows file name cannot hold this character":
        "the file-name bookend sweeps in the transport families "
        "(test_transport_queues, test_transport_shells, test_dtls): "
        "Win32 refuses < > : \" | ? * in a name and treats \\ as a "
        "separator, so the fixture file cannot be created there; "
        "the full sweep runs in the Linux and macOS jobs",
    "a Windows file name cannot hold control characters":
        "the DTLS suffixed-name legs that ride tab, CR or LF in "
        "a file name; Win32 refuses every control character in a "
        "name, so the shape cannot exist there; runs in the "
        "Linux and macOS jobs",
    "Windows strips a trailing space from a file name":
        "the DTLS non-parsing suffix shape whose name ends in a "
        "space; Windows removes it at creation, so the shape "
        "cannot exist there; runs in the Linux and macOS jobs",
    "os.mkfifo does not exist on this platform":
        "test_transport_queues' FIFO result leg; Windows has no "
        "mkfifo and no FIFOs; runs in the Linux and macOS jobs",
    "this filesystem folds case, so case-variant names are one file":
        "the case-variant legs in test_transport_queues (long-id "
        "and reoffered-id) and test_q101_files_edges (case-distinct "
        "output names), each probed on the test's own filesystem; "
        "runs where the filesystem is case-sensitive, the Linux "
        "job among them",
    "job_user audit is POSIX": "run on POSIX",
    "job_user face is POSIX syscalls": "run on POSIX",
    "job_user is Unix-only": "run on POSIX",
    "job_user refusal is POSIX": "run on POSIX",
    "launchd tests patch os.getuid, which Windows lacks": "run on POSIX",
    "mode bits are POSIX": "run on POSIX",
    "off-Windows check": "run on POSIX",
    "posix sampler": "run on POSIX",
    "proc parsing is POSIX": "run on POSIX",
    "quarantine path differs on Windows": "run on POSIX",
    "socket bind behavior differs on Windows": "run on POSIX",
    "these jobs use sh": "run on POSIX",
    "wipe unload differs on Windows": "run on POSIX",
    "clamdscan shim is a shell script": "run on POSIX",
    "the gate differential needs node":
        "test_de_dust2's edge_subject parity check drives the Worker's "
        "JavaScript over a node bridge; off node the Python side still "
        "runs, so only the cross-implementation assertion is skipped",
    "the stub exists only off win32":
        "test_windows_confine's stub tests are exercised on every "
        "host that is not Windows, where the Job Object backend "
        "is a stub; on win32 the real backend is the subject and "
        "the stub shape does not exist there",
    "the host platform is the real one here":
        "test_windows_confine's simulated-win32 startup refusal "
        "runs deterministically on hosts that are not Windows; "
        "on a real Windows host the backend's own probe answers "
        "instead",
    "the simulation is only meaningful off win32":
        "test_windows_confine's simulated-platform import tests "
        "run on hosts that are not Windows, patching "
        "sys.platform to win32 where the branch must still land "
        "on the stub; on a real Windows host there is nothing "
        "simulated to import under",
    "the real backend engages or not live":
        "test_windows_confine's off-Windows postspawn refusal "
        "runs on hosts that are not Windows; on win32 the real "
        "Job Object backend engages, or refuses, live",
    "the stub exists only off freebsd":
        "test_freebsd_confine's stub tests are exercised on every "
        "host that is not FreeBSD, where the jail backend is a "
        "stub; on FreeBSD the real backend is the subject and "
        "the stub shape does not exist there",
    "the simulated FreeBSD refusal is deterministic off FreeBSD":
        "test_freebsd_confine's simulated-FreeBSD startup refusal "
        "runs deterministically on hosts that are not FreeBSD; "
        "on a real FreeBSD host the backend's own probe answers "
        "instead",
    "run on FreeBSD as root":
        "test_freebsd_confine's live backend tests run on a "
        "FreeBSD host as root, where a real jail can engage: "
        "the freebsd-confinement workflow's 14.5 and 15.0 "
        "guests, and the fleet FreeBSD node; everywhere else "
        "the stub and the injection seams are the subject",
    "making an account is tested on a disposable FreeBSD guest":
        "test_freebsd_confine's tests of the account the installer "
        "makes for jobs add a user to the host's own database, so "
        "they run only where the host is thrown away afterwards: "
        "the freebsd-confinement workflow's guests, whose run step "
        "says so (HP_LIVE_ACCOUNTS=1); on the fleet FreeBSD node "
        "and everywhere else the account's logic is tested "
        "against a scripted user database",
    "the jail backend's host calls are POSIX":
        "test_freebsd_confine's two tests of the real host object "
        "(a POSIX shell line for the reaper, a command and a "
        "process) run on every POSIX leg; the backend never runs "
        "on Windows, and the rest of its logic is tested there "
        "against the fake host",
    "RACCT is not enabled on this host":
        "test_freebsd_confine's live rctl tests need the kernel's "
        "resource accounting, a boot tunable; the "
        "freebsd-confinement workflow enables it in both guests "
        "and fails by name when it is off, so they run there",
    "this kernel has no VIMAGE":
        "test_freebsd_confine's live private-loopback tests need "
        "a kernel with VIMAGE, which GENERIC carries; they run "
        "in the freebsd-confinement workflow's guests",
    "this host has one core: none can be held back from a job":
        "test_freebsd_confine's live tests of the cores a job's "
        "jail is pinned to need a host with two cores or more; "
        "the freebsd-confinement workflow's guests have every "
        "core of their runner, and the workflow fails by name "
        "when a guest has fewer than two, so they run there",
    "the stub exists only off darwin":
        "test_macos_confine's stub tests are exercised on every "
        "host that is not macOS, where the Seatbelt backend is "
        "a stub; on darwin the real backend is the subject and "
        "the stub shape does not exist there",
    "the simulated darwin refusal is deterministic off darwin":
        "test_macos_confine's simulated-darwin startup refusal "
        "runs deterministically on hosts that are not macOS; "
        "on a real macOS host the backend's own probe answers "
        "instead",
    "run on macOS":
        "test_macos_confine's live backend tests run on a "
        "macOS host (the CI macos-15 and macos-15-intel legs), "
        "where a real Seatbelt profile can engage; everywhere "
        "else the stub and the injection seams are the subject",
    "no bash on this host: the control needs the shell that "
    "takes functions from its environment":
        "test_macos_confine's control for the launcher shim's "
        "privileged mode shows bash calling a function from its "
        "environment in the builtin's place; it runs wherever "
        "bash is installed -- the ubuntu and macOS legs -- and "
        "a host with no bash has no shell that takes one",
    "root may raise a hard limit: run as an ordinary user":
        "test_macos_confine's tests that a job cannot raise the "
        "launcher's ceiling hold for a job that is not root; "
        "they run as the ordinary user of the ubuntu and macOS "
        "legs, and the root step's own tests record that a root "
        "job can, and that a job user under a root runner cannot",
    "a job is root only under a runner that is: run in the "
    "macos-confinement workflow's root step":
        "test_macos_confine's record that a job which is root "
        "raises its own ceiling runs in the macos-confinement "
        "workflow's root step on both hosted Macs; as an "
        "ordinary user the opposite test is the subject",
    "changing to the job user is root's: run in the "
    "macos-confinement workflow's root step":
        "test_macos_confine's live test of a job started as the "
        "job user needs a spawn that may change users; it runs "
        "in the macos-confinement workflow's root step on both "
        "hosted Macs, and the same class's refusal for an "
        "ordinary runner is exercised in the ordinary-user step",
    "root may start a job as any user: run in the "
    "macos-confinement workflow's ordinary-user step":
        "test_macos_confine's live refusal of a job user handed "
        "to a runner that is not root runs as the ordinary user "
        "the macOS legs run as; as root the change succeeds and "
        "the root step's own test is the subject",
    "no pasteboard answers this session: the control needs "
    "one":
        "test_macos_confine's live clipboard tests ask the "
        "session's pasteboard outside a job first, and one that "
        "is not answered there has nothing to compare a job's "
        "refusal with; they run in the macos-confinement "
        "workflow on both hosted Macs, whose ordinary-user step "
        "fails when any of them is skipped",
    "writes this session's clipboard: run in the "
    "macos-confinement workflow":
        "test_macos_confine's live tests that put a mark on the "
        "clipboard run only where they are asked for by "
        "HP_LIVE_CLIPBOARD=1, which the macos-confinement "
        "workflow sets on both hosted Macs; on a Mac where a "
        "person's clipboard is they are skipped, and the tests "
        "that only ask the pasteboard still run",
    "the profile names POSIX real paths; Windows realpath "
    "yields a drive path and symlinks need a privilege":
        "test_macos_confine's sandbox-argv field tests name "
        "POSIX real paths (a Windows realpath yields a drive "
        "path, and creating symlinks there needs a privilege); "
        "they run on ubuntu and macOS, and the profile writer's "
        "other field tests run in the Windows job",
    "peak RSS is read from /proc":
        "test_de_dust2's synthetic-grow memory peak reads "
        "/proc/self/status; runs on Linux, skipped where /proc is absent",
    "Windows Defender is present": "run in the Windows job",
    "Windows reads the event log": "run in the Windows job",
    "Windows reads the registry": "run in the Windows job",
    "Windows shows registry watch": "run in the Windows job",
    "no /proc/meminfo": "run on Linux",
    "no /proc/stat": "run on Linux",
    "time.tzset is unavailable here": "run on POSIX",
    "socketpair unavailable": "run on POSIX",
    "posix spawn arm":
        "the relay launch sets start_new_session on POSIX; runs on "
        "ubuntu and macOS. The Windows arm is "
        "test_nt_spawn_uses_the_process_group_value, which patches os.name",
    "ps and a POSIX shell":
        "the live ps sampler test spawns a shell tree and reads it with "
        "ps; runs on every POSIX leg (Windows has neither)",
    "needs root and pigeon-test":
        "the Q26 draft cage test drops to the pigeon-test user; runs on "
        "the root switch-proof legs",
    "needs symlink": "run where symlinks exist (every CI leg but some Windows configs)",
    "sandbox cannot engage":
        "the Q26 draft cage test needs a working confinement; runs on "
        "the ubuntu legs with bwrap",
    "symlinks unavailable": "run where symlinks exist",
    "junctions exist on Windows only":
        "test_workspace_isolation's junction leg; runs in the Windows job",
    "cannot create a junction here":
        "the Windows runner refused mklink /J; runs where it is allowed",
    "temp test file leaks into discovery on Windows":
        "run on POSIX; the Windows guard is the one remaining follow-up "
        "from the 2026-10-21 re-enable",
    "strict growth is measured on Linux; another platform reaches a "
    "different platform-conditional line set": "run on Linux",
    # ---- interpreter version floors ---------------------------------
    "sys.monitoring needs 3.12+": "run on the 3.12 CI interpreter",
    "threading.gettrace needs 3.10+": "run on the 3.12 CI interpreter",
    # ---- the local rig (test_local_rig_tools, _hypothesis_shim) -----
    "hypothesis not installed":
        "a box with no PyPI; build.yml and python-range.yml install it "
        "and forbid this skip with skip_guard.py, so it runs there",
    "the suite is being measured by stdlib_coverage":
        "the tracer's own recorder cannot start inside a measured run; "
        "runs in every plain suite run",
    "a fixture for ReportShapeTest":
        "a case stdlib_coverage drives in a child run, never expected "
        "to run as a test on its own",
    "the Linux and macOS source install; Windows installs from the release binaries": "the Windows install is the binary one, proven by build.yml's windows smoke; run on every POSIX leg",
    "the crontab stand-in is a sh script":
        "test_upgrade_proof's CrontabStandinTest (Q175) drives the "
        "proof's file-backed crontab shim through a POSIX shell; "
        "runs on every POSIX leg",
    "exec jobs run sh; the soak's own leg is Linux": "the soak drives sh exec jobs; soak.yml and every POSIX leg run it",
    "make_sbom runs on the build Python (tomllib, 3.11+)": "a release tool, never on a runner box; run on the 3.12 CI interpreter",
    "no tomllib on this interpreter":
        "test_approvalguard_extensions compares the fallback TOML reader "
        "with tomllib, which is 3.11+; runs in every job on 3.11 and later, "
        "and the fallback is pinned on its own beside it on every interpreter",
    "sys.stdlib_module_names is 3.10+; static check": "a static read of the source, so one Python proves it; run on the 3.12 CI interpreter",
    # ---- tools that must be present: forbidden to skip where installed
    "node is not installed":
        "GitHub hosted runners ship node, so these run in CI",
    "z3 is not installed":
        "deliberate dev-time proof; the ungated runner-side tests beside it "
        "run everywhere (owner decision 2026-10-21)",
    "needs root and the pigeon-test user":
        "a dedicated-user install; exercised by hand, not in CI",
    # ---- fixtures that must be absent -------------------------------
    "fixture interpreter unexpectedly present":
        "guards a fixture name that must not exist; never expected to fire",
    "jobcrypto not landed yet":
        "stale wording: jobcrypto shipped and these three run everywhere "
        "(the guard is a leftover from before it landed)",
    "setup module not importable": "guards an import; never expected to fire",
    "the documented default path exists on this box":
        "guards the falco-feed main() fallback probe, which needs "
        "Falco's default log absent; runs on every CI runner, none "
        "of which runs a live Falco file output",
    # ---- opt-in proof modules: run by their own workflow legs ------
    "runs in the .github/docker/minimal-userland image":
        "run by .github/workflows/minimal-userland.yml, which fails on any skip",
    "set HP_PLATFORM_PROOF=1 to run the portable proof":
        "run by .github/workflows/platform-matrix.yml on every leg, "
        "which fails on any skip",
    # ---- environment limits of a CI box ------------------------------
    "unconnected UDP sends are blocked in this environment; a DTLS server "
    "cannot run here (the pipe-level tests cover the same code over a "
    "connected socket)": "the pipe-level DTLS tests run everywhere",
    "the commit count refuses a shallow checkout, so the full measure "
    "cannot run on one":
        "test_refresh_figures_lines' full tree line count: the measure "
        "counts commits, and the refresh refuses a shallow checkout "
        "before it writes anything; the CI test jobs check out the "
        "full history, so it runs in every CI job, and on a shallow "
        "local clone it stands aside instead of measuring a count "
        "that would be the clone's depth",
    # ---- inside a mutant copy (Q170) --------------------------------
    "inside a mutant copy: this test measures the "
    "tracked tree, and mutmut's copy is not it":
        "runner/tests/mutant_copy.py's shared helper: tree-measuring "
        "tests stand aside in mutmut's copy, which has no git index "
        "and carries the mutated file ballooned with its mutants; "
        "they run in every ordinary suite run",
}

_SKIP_CALLS = {"skipUnless": 1, "skipIf": 1, "skipTest": 0,
               "SkipTest": 0, "skip": 0}


def literal_skip_reasons():
    """{reason: sorted file names} for every literal reason in runner/tests/."""
    found = {}
    for name in sorted(os.listdir(TESTS)):
        if not name.endswith(".py"):
            continue
        with open(os.path.join(TESTS, name), encoding="utf-8") as fh:
            try:
                tree = ast.parse(fh.read())
            except SyntaxError:
                continue
        for node in ast.walk(tree):
            if not isinstance(node, ast.Call):
                continue
            fn = node.func
            callee = getattr(fn, "attr", None) or getattr(fn, "id", None)
            if callee not in _SKIP_CALLS:
                continue
            idx = _SKIP_CALLS[callee]
            if len(node.args) > idx:
                arg = node.args[idx]
                if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                    found.setdefault(arg.value, set()).add(name)
    return {k: sorted(v) for k, v in found.items()}


class SkipRegistryTest(unittest.TestCase):
    def test_every_skip_reason_is_registered(self):
        found = literal_skip_reasons()
        missing = {r: f for r, f in found.items() if r not in REGISTERED}
        self.assertEqual(
            missing, {},
            "unregistered skip reason(s). Add each to REGISTERED in "
            "runner/tests/test_skip_registry.py with one line saying why the "
            "skip is legitimate and where the test runs:\n" +
            "\n".join("  %r  in %s" % (r, ", ".join(f))
                      for r, f in sorted(missing.items())))

    def test_registry_carries_no_dead_entries(self):
        found = literal_skip_reasons()
        dead = sorted(r for r in REGISTERED if r not in found)
        self.assertEqual(dead, [],
                         "registered reason(s) no test uses any more; "
                         "remove them: %r" % dead)

    def test_every_entry_says_where_the_test_runs(self):
        for reason, why in REGISTERED.items():
            self.assertTrue(
                any(k in why.lower() for k in
                    ("run", "forbidden", "never expected", "exercised")),
                "entry for %r does not say where it runs: %r" % (reason, why))

    def test_no_unconditional_skip(self):
        # `if True: self.skipTest(...)` is how three tests died quietly.
        for name in sorted(os.listdir(TESTS)):
            if not name.endswith(".py"):
                continue
            path = os.path.join(TESTS, name)
            with open(path, encoding="utf-8") as fh:
                tree = ast.parse(fh.read())
            for node in ast.walk(tree):
                if isinstance(node, ast.If) and isinstance(node.test, ast.Constant) \
                        and node.test.value is True:
                    body_src = ast.dump(node.body[0]) if node.body else ""
                    self.assertNotIn("skipTest", body_src,
                                     "%s:%d: unconditional skip" % (name, node.lineno))
                    self.assertNotIn("SkipTest", body_src,
                                     "%s:%d: unconditional skip" % (name, node.lineno))

    def test_the_registry_is_not_tiny(self):
        # If this number collapses, the scanner broke, not the suite.
        self.assertGreaterEqual(len(literal_skip_reasons()), 40)


if __name__ == "__main__":
    unittest.main()
