# homing-pigeon-executa

An Anna Executa (Tool) that bridges Anna to Homing Pigeon: the
runner installed on the same machine, and, since 0.2.0, the hosted
Canoe bridge that dispatches signed jobs to the user's runner
through the hosted queue.

The plugin speaks JSON-RPC 2.0 over stdio. It exposes six tools:

Local runner tools (fixed, validated subprocess arguments; never a
shell, never job content):

- `runner_status`: report whether the runner is installed, where its
  config and program are, and its version. Never reads config contents.
- `run_poll_cycle`: start the installed runner for one bounded poll
  cycle (`--once`, with optional drain limits). The runner polls its
  mailbox, verifies signatures, runs signed jobs, and sends signed
  results: its own normal behaviour.
- `runner_posture`: return the runner's read-only `--posture` report.

Dispatch tools (the Anna pipe; one HTTPS call each to the bridge):

- `dispatch_job`: send a plain job intent (`ping`, `clock`, or
  `exec` with a user-supplied script) to the Canoe bridge, which
  composes and signs the job server side and queues it. Returns a
  job id and `queued`, never a result.
- `check_jobs`: fetch a job's state and, when done, the verified
  result view the bridge computed (full for ping/clock, attested
  for exec). Finished full views also carry a `_display` block so
  the runner's own words render verbatim.
- `ask_oracle`: one declared Oracle query about a finished job,
  answered by the bridge as an HMAC-signed attestation.

The dispatch tools hold exactly one credential, the user's Canoe
key (`HOMING_PIGEON_CANOE_KEY`), injected per invoke through the
Executa credential channel and never visible to the model. The
tenant's shared secret never enters this plugin: no signing code,
no secret, no full result crosses here: the bridge verifies and
applies the result policy's view before anything returns.
