# Security gaps: what the defaults don't cover

This is the honest accounting. The project's threat model
(`docs/infrastructure-documents/security/threat-model.md`) says: the
shared secret is root, and every job should be treated as
potentially destructive. This document says what the *default*
installation actually protects against, and what it doesn't, plus
the order in which to turn things on if the answer bothers you.

## The one sentence

With default settings, jobs execute as the same OS user that owns
`config.json`, the code, the state, and the audit log; no separate
job user is named by default, so in that `job_user` sense **the job
is the runner**. That is not the whole default picture: all nine
`security.modes` features read `enforce` when unset, and
confinement engages out of the box on a Linux box with `bwrap`, on
Windows through its backend, on FreeBSD through its jail, and on
macOS through its Seatbelt profile, so on Linux, FreeBSD and
macOS the job is sandboxed away from `config.json`, the
state dir and the audit log; on Windows the backend's floor
bounds the job's token, integrity level and memory but isolates
no filesystem, and there a same-user job is separated from
those files only by the identity split and the ACLs below,
unless the AppContainer control described in
`docs/steady/security/windows.md` proves on that host, in which
case the contained job's reads are walled to its grants. Where confinement cannot engage,
or where it is set to `audit` or `off`, every file permission on
the box is theater against a same-user job itself, because the job
can read and rewrite all of it. Everything below follows from that.

## The order

Protections compose in one order. Each step is useless without the
ones before it.

**1. Split the identities.** The job must run as a different
principal from the runner. That's `security.modes.job_user`
(`enforce`) on POSIX, where the runner keeps its user and the job
drops to `job_user`. On Windows that's `install.exe --run-as` with
a limited account instead of the default SYSTEM. Until this is
done, steps 2 and 3 do nothing: an ACL that hides `config.json`
from the job also hides it from the runner when they're the same
user.

**2. ACL the secrets away from the job.** Once the principals are
split: `config.json`, the secret file, the OAuth token, `seen.json`,
`board.json`, `security-audit.jsonl`, and `retained/` should be
readable by the runner principal and not by the job principal.

| Platform | What exists | The gap |
|---|---|---|
| Linux | `job_user` (setuid), `install.py` writes owner-only `0600` | Default is still the same user. POSIX ACLs (`setfacl`) on the base dir should hide the secret from the job user when bwrap is off |
| macOS | launchd agent as the installing user | `chmod +a` ACLs exist but nothing applies them. The cage is separate from this gap: the Seatbelt backend (`sandbox-exec`) engages at `enforce`, so the unapplied ACL matters where confinement is `off` or `audit` |
| FreeBSD | cron `@reboot` as the user | `setfacl` on ZFS/UFS unapplied; the per-job jail is the confinement backend and engages at `enforce` |
| Windows | Scheduled Task (SYSTEM by default, or `--run-as`); `docs/steady/security/windows.md` documents the account as the identity boundary | On a fresh one-home install, `install.py`'s `_acl_home()` runs `icacls /inheritance:r /grant:r`, which is a real DACL set by code at install. The legacy non-one-home path remains chmod-only, which sets no real DACL. Low integrity and a restricted token are the stronger cousins, and they now ship as the floor of the Windows confinement backend at `enforce`; since 2026-11-21 the AppContainer control stands on top of that floor where its trial proves on the host, and a contained job's reads are walled to its grants |

`--posture` already warns about the Windows ACL; it should warn
about a missing POSIX ACL too.

**3. Cage the workspace.** `workspace_root` and `protected_paths`
are a snapshot today: the Oracle *notices* a write outside the
workspace after the fact, and remediation (default `deterministic`)
quarantines the job's outputs, refers and pages on that finding;
the write itself has happened. An ACL, or a confinement backend
with filesystem isolation where one exists, makes the write *fail*.
On Linux, bwrap (`security.modes.confinement`) is the better tool
and should stay the confinement backend; FreeBSD has its per-job
jail, whose only writable mount is the workdir; macOS has its
Seatbelt profile, which leaves the work directory as the job's only
writable tree. The Windows backend's
floor (Job Object, restricted token, low integrity) bounds the
job but isolates no filesystem, so at the floor on Windows the
ACL and the identity split carry this step; where the
AppContainer control proves on the host, the contained job's
reads and writes are walled to its grants instead. ACLs matter where confinement is set to
`off`, and on macOS where it is set to `audit`, since the Seatbelt
cage engages only at `enforce`. The Pi profile
already lists `/etc/shadow` as a protected path; that path should
be *denied* to the job user, not only watched.

Set the workdir ACL at the same moment the runner chowns the workdir
for `job_user` (in `_job_user_preexec`), never from anything in the
signed job: **a job field that names an ACL is the same hole as a
job field that turns the judge off.**

### What should not grow an ACL

- **The HMAC check.** An ACL doesn't decide who may send a job.
  Signatures do.
- **`key_policies.allowed_files`.** That's a string check before a
  file is staged. The kernel never sees it. Keep it, and don't
  pretend it's a DACL.
- **`reply_to`, the Oracle, or the wire format.** No new message
  field. Result routing is not a filesystem question.

## The rest of the inventory

Basic technologies a project like this is expected to have, and
where each one stands. Items marked absent are listed in docs/FUTURE.md.

- **Runner code integrity.** Nothing verifies `runner.py` hasn't
  been modified on disk. A same-user job can patch the runner and own
  every future run. No hash check at startup, no read-only install
  dir. Status: absent.
- **Network egress control.** The canonical agent attack is
  exfiltration: the job `curl`s secrets straight out, bypassing
  every redaction rule (those only cover what comes *back* in the
  result email). Bwrap in enforce mode (Linux, the default)
  blocks it, and the FreeBSD jail denies a job all network; the
  Windows backend's floor has no network control, and since
  2026-11-21 its AppContainer control, where its trial proves
  on the host, carries no network capability at all, so a
  contained job there has no network. Status: mechanism
  exists, on by default where a backend with a network control
  can engage.
- **Audit log integrity.** Neither log is append-only in the
  runner's own hands by default: past 5,000 lines
  `security-events.jsonl` is rewritten to its last 5,000 (by
  atomic replace), and `security-audit.jsonl` rolls to `.1` at
  20,000 (`security.audit_max_lines`). The watched principal can
  edit or truncate either; on the audit log the tamper-evident
  hash chain (`runner/guard/security.py`), verified through
  `runner/ops/auditreport.py`, makes an edit show. The audit log
  now also carries two opt-in mechanisms in the same code: a
  mirror copy (`security.audit_mirror_dir` names a directory
  outside the base dir and every audit line is appended there,
  fsynced, as it is written; the mirror never rolls, and
  `verify_audit_mirror` in `runner/ops/auditreport.py` detects
  an edit, a deletion and a tail truncation of the primary
  against it, including the tail truncation the chain alone
  cannot detect once the counts checkpoint is gone), and an
  append-only flag (`security.audit_append_only`: on Linux the
  writer applies `chattr +a` to the live and mirror logs after
  each append and clears it before a rollover rename; where the
  platform or privilege cannot set it, the write still succeeds
  and no flag stands). Neither mechanism is on by default, the
  mirror is a second copy only where the operator puts it (a
  different filesystem, or a directory synced off the box, is
  what makes it a remote copy), and `security-events.jsonl`
  has neither mechanism. Status: partial.
- **Supply chain.** Releases ship `SHA384SUMS`, but nothing in the
  install path verifies them; the installer itself runs `curl | sh`
  for Ollama. PyPI trusted publishing is the one solid link.
  Status: partial.
- **Secret revocation.** "The shared secret is root" is documented,
  and a written fire drill exists
  (docs/infrastructure-documents/security/safeguards.md §7 and
  docs/steady/secret-rotation.md): revoke the mailbox credential
  first (that stops mail-borne delivery at once), then generate a
  fresh shared secret, then check `runner.log` and the mailbox for
  jobs you didn't send. Status: documented.
- **Windows default privilege.** The out-of-box Scheduled Task runs
  as SYSTEM. `--run-as` exists, but the default is the
  highest-privilege account on the box and it's quiet about it.
  Status: documented in `docs/steady/security/windows.md`, default unchanged by
  owner choice.
- **`reply_to` (v3.7.0).** The runner now emails results to a
  SI-named address. The signed-body-only rule keeps it sound, but it
  is new outbound-mail surface. Status: shipped, documented in
  `PROTOCOL.md`.

## Deliberately not done

The gaps that remain are the owner's call, not an accident: this
is a personal runner, and availability beats strictness for one
user's box. The hardening controls themselves are not opt-in;
all nine `security.modes` features read `enforce` when unset.
What remains in effect until the owner names one is the identity
split: `job_user` reads `enforce` when unset, but with no job
user named there is no other user to drop to, so jobs still run
as the runner's own OS user. The exceptions: M1 is two always-on
defect fixes with default-on caps (`max_job_bytes` /
`max_script_bytes`), M3 and M4 are read-only report tools
(`--audit-report` / `--posture`), not controls, and M9/M10 are
design documents, not implemented. What *was* an oversight is
that the docs never said, in one place: here's what the defaults
don't protect you from, and here's the order to turn things on.
That's what this file is.
