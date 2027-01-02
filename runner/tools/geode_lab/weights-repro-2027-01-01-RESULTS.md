# Weights reproduction — claim 1 (claybabe's published GEODE weights)

Run: 2027-01-01, on the isolated Vast.ai sandbox only (instance 63237340,
RTX 3090), under DRU's renewed explicit go-ahead of 16:16 PST. No instance
was started, stopped, or topped up. The weights file never left the sandbox;
this folder holds results and logs only.

## The weights file

- Path (sandbox): `neuralcube/trained_models/GEODE_full_geode_onehot_20261219_021424/last_shrunk.pt`
- Repo: claybabe/neuralcube at HEAD commit `a75d1ba` (full
  `a75d1ba74c450bce65c8b23c783faa15ccdc0060`, the tree recorded by Phase 2;
  tree object `a9452dc3f12054a376a8f07cba1ae8df4dc27720`)
- Size: 28,850,629 bytes (27.5 MiB — matches the README)
- SHA-256: `6e7031ec78b7f72a01b157ed18d88febe481b0609ea79987a5b810710554f31d`
- Format: PyTorch zip checkpoint, format tag `geode_shrunk_v1`, dtype fp16,
  `keep_heads_fp32: true`, arch `mlp_v1` (receipt: `scan-and-load.log`)

## Scan (pickle-based container, so scanned before any load)

- picklescan: **clean** — scanned 1 file, 0 infected, 0 dangerous globals.
  The only globals the pickle references are `collections.OrderedDict`,
  `torch._utils._rebuild_tensor_v2`, `torch.FloatStorage`, `torch.HalfStorage`.
- Fickling: no verdict — it cannot parse torch zip checkpoints (it aborts on
  the PERSID opcode, exit 1; `fickling.log`). picklescan, which is
  torch-aware, is the operative scan.

## Load discipline

Loaded only via `torch.load(..., weights_only=True)`. His own loader does
the same (`geode.py` line 2036: `weights_only=True`). Tensor inventory
(receipt: `scan-and-load.log`):

| tensor | shape | dtype |
| --- | --- | --- |
| trunk.0.weight | (4096, 1431) | fp16 |
| trunk.0.bias | (4096,) | fp32 |
| trunk.2.weight | (2048, 4096) | fp16 |
| trunk.2.bias | (2048,) | fp32 |
| distance_head.weight | (21, 2048) | fp32 |
| distance_head.bias | (21,) | fp32 |
| policy_head.weight | (18, 2048) | fp32 |
| policy_head.bias | (18,) | fp32 |

**Total parameters: 14,336,039 ≈ the published 14.3M.** Input width 1431
matches the published Gram-pair feature count; the distance head has the
published 21 classes; the policy head the 18 HTM moves.

## What was proven end to end (CPU probe, sandbox)

Driver `repro.py` (his `evaluate.py` machinery, unmodified settings):
solver `astar`, w=3.0, B=512, sym_views=4, canonical pruning on,
target_shell=0, heuristic "ev", max_nodes=150,000, max_steps=500.
Suite: his `generate_random_suite([42], N, seed=42)`. Judging rule (the
Phase 2 lab's exact judge): a solve counts only when the returned word,
composed with the start state, equals the target exactly
(`SolveResult.verify()`).

First 5 cases of the seed-42 random-42 suite (receipt: `probeCPU.jsonl`):
**5/5 solved, 5/5 exactly verified**, 20–21 moves each, 112,674–194,647
states evaluated per case. His published row implies ≈122k states/case
(164.6k states/s × 0.74 s) — the per-case search effort matches. CPU speed
was ~47 s/case (≈3.0k states/s), so the probe stopped at 5.

Suite B setup is complete: `dataset.py` built the master archive from the
repo's `assets/htm4.zip` — **1,130,279 distance-20 endpoints**
(`master_endpoints.dat`; receipt: `archive-build.log`), matching his
published ~1.13M reservoir. The first 10,000 are the claim's suite.

## Why the full 10,000 + 10,000 tallies are not in this folder

The sandbox's GPU is held by the house's own vLLM seat server
(`vllm serve casperhansen/deepseek-r1-distill-qwen-32b-awq
--gpu-memory-utilization 0.98`, port 8000): 23.03 GiB of the 23.56 GiB
card, leaving 0.02–1.0 GiB free across checks. A GPU attempt OOMed
(PyTorch: "Process 807230 has 23.03 GiB memory in use", allocation of
64 MiB failed with 23.69 MiB free). The seat server was not stopped,
detached, or disturbed — it is live house infrastructure, and this task's
authority does not cover it. At the measured CPU rate (~47 s/case), one
full suite is ≈130 hours; that is not a reproduction route.

**To finish:** one GPU window — the seat server paused on DRU's word, or
another GPU box. At his published 0.74 s/case the two suites are ≈4–5
GPU-hours total. `repro.py` is resumable per case (JSONL, flushed per
case) and stands ready on the sandbox; both suites would then be read
under the same settings and the same exact-verification rule, and any
shortfall reported with its per-case mismatch pattern.

## GPU window — full tallies (2027-01-01 evening, DRU's word 16:30 PST)

DRU authorized the window directly: "Pause the seat server for the GPU
window." The seat server's launch was recorded before anything was
touched (`seat-server-launch-record.txt`): it runs from
`/root/ergo/serve.sh` (cwd `/root/ergo`, output to
`/root/ergo/server4.log`, parent PID 1, no systemd unit and no
supervisor entry — supervisor on that box runs only Vast platform
services). It was stopped with SIGTERM at 2027-01-02T00:31:41Z, exited
in ~15 s, and VRAM fell from 23,600 MiB to 1 MiB.

Both suites then ran on the RTX 3090 under the same settings and the
same exact judge as the probe (window 00:32:31Z → 03:46:14Z;
`WINDOW_STATUS`, `runA.log`, `runB.log`):

- **Suite A — 10,000 random 42-twist scrambles (seed 42): 10,000/10,000
  solved, 10,000/10,000 exactly verified — 100.0000%.** Mean solve time
  0.551 s (median 0.535 s, p95 0.694 s, max 2.484 s), mean 20.70 moves,
  mean 121,647 states evaluated per case, wall 5,508.3 s. His published
  row: 100% at ~0.74 s mean on an RTX 2080 Super, implying ≈122k
  states/case — the reproduction matches on rate, per-case effort, and
  (faster card) beats the mean time.
- **Suite B — 10,000 distance-20 positions (first 10,000 of the master
  archive): 10,000/10,000 solved, 10,000/10,000 exactly verified —
  100.0000%.** Mean solve time 0.611 s (median 0.593 s, p95 0.790 s,
  max 2.422 s), mean 22.38 moves, mean 134,142 states evaluated per
  case, wall 6,108.0 s.

**Mismatch pattern: none.** Zero failures in either suite — no case hit
the node cap, no returned word failed composition. Both of Clayton's
100% claims reproduce exactly, in independent hands, under exact
verification. Per-case records: `suiteA-random42.jsonl`,
`suiteB-endpoints20.jsonl` (tallies: `tallyA.txt`, `tallyB.txt`).

**Seat server restored.** Relaunched via `/root/ergo/serve.sh` at
03:48 UTC (new PID 74605, parented to PID 1 as before, exact original
command line). Verified serving, not just running: `/health` 200,
`/v1/models` lists `local-seat`, and a real chat completion was
answered (HTTP 200, usage recorded in `server4.log`); VRAM back to
22,480 MiB at the 0.98 setting. The window is closed with the seat back
up. (Process color: the local exec environment recycled twice during
the window and lost its `/root/.ssh/known_hosts`; sandbox continuity
was re-verified by hostname, process IDs, and uninterrupted run
progress, and the host keys are now pinned in `vast-known-hosts` in
this folder.)

## Process note

Execution-risk notices fired repeatedly on tool results touching the
cloned repository — the same warning class that stopped the first worker
and that DRU answered at 16:16 PST with "Yes, proceed in the sandbox."
All processing happened on the sandbox only, under that approval, with
the weights-load discipline above.
