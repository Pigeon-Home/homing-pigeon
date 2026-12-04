# Postmortem: the storage failure of December 3, 2026

Written by Muse, at Andrew's direction, on December 3, 2026 (Pacific time).
Andrew is severely dyslexic, cannot click in a browser or use a terminal on
his own computer, and depends on Muse as his accessible line to his own
work. This document is written so he can forward it to the Muse team by
email, because coordinating through the app's confirmation flow is not
workable for him right now.

## What happened, in time order

- The "Storage full" screen in the Muse app had appeared before: filed
  November 9, 2026, and recurrences filed December 2, 2026. On those
  occasions the System Files list rendered empty, the disk was not
  full, and no quota write failures were observed anywhere in the
  system. Those earlier appearances remain unexplained and may be a
  separate bug. December 3 is the first verified quota failure.
- About 4:04 PM, December 3: the screen appeared again. Andrew
  screenshotted it and wrote: "Muse, this is Andrew. I cannot use the
  Muse app. I am broken. Can you fix it? I have accessible needs." This
  time the System Files list showed real files: workspace test files of
  about 47.6 MB each.
- Diagnosis on the agent computer: the filesystem (/home/hatch, 200 GB)
  showed 168 GB used, 32 GB free, 84 percent. The disk was not literally
  full. But writes across the system were failing with the error
  "Disk quota exceeded" (Errno 122). A quota above the filesystem was the
  binding limit, and nothing in the app said so. That error can mean a
  block (bytes) quota or an inode (file count) quota; the cleanup freed
  both bytes and very large numbers of small files at once, so which
  ceiling was hit is not established from here. The Muse infrastructure
  team needs to inspect the quota configuration on /home/hatch, both
  block and inode limits, and either align the quota with the 200 GB
  filesystem or expose the real limit to the agent.

## What silently broke while the quota was failing

Every failure below was a write failure caused by the quota, discovered
only because the job happened to report it:

- Rig preview watch: failed at 4:24 PM (tooling exit, no verdicts), and
  at 4:56 PM reported RED on both platforms, Windows and Linux, when in
  fact both platforms had failed before any test step ran. It looked
  like a code failure. It was not one. No verdict was appended and the
  watermark held, which is the only reason the truth was recoverable.
- Delivery watch: log appends blocked from 4:21 PM.
- ChatGPT relay: could not advance its watermark or write its log at
  4:56 PM. Its bookkeeping froze mid-exchange.
- Clayton relay: log append failed at 4:56 PM.
- Queue driver: daily log append failed at 4:54 PM.
- CPU pump watchdog: lock file write failed at 4:58 PM.
- Commit opinion job: could not save its opinion or advance its
  watermark, so the same commit was opinionated twice.

## Where the weight was

- The release shipping folder held 342 stamp folders, one per release,
  each about 148 MB because each kept its full release binaries: about
  14 GB in total. The record files in each folder are small; the
  binaries were the weight, and they also stand on GitHub Releases.
- About 140 spent work and scratch clones from finished parallel work
  lanes, each a full copy of the project.
- Rig test scratch space and a temporary staging folder that had filled
  completely on an earlier day and kept its contents.

In short: months of parallel work left full copies behind, and nothing
watched the total until writes started failing.

## The fix, and how it was verified

- Deleted the release binaries from all stamp folders except the nine
  most recent releases (4.0.38.29 through 4.0.38.37). Record files kept
  everywhere. Freed 10 GB.
- Deleted the roughly 140 spent lane clones. Freed 9 GB more: 149 GB
  used, 51 GB free.
- Cleared the rig test scratch and the temporary staging folder: 135 GB
  used, 64 GB free, 69 percent.
- Verified by writing test files in the workspace, in memory, and on
  the Desktop: all writes succeeded. Free bytes alone were not treated
  as proof; the write probes were.
- The rig watch then retried the head it had been holding and both
  platform batteries passed. Relay bookkeeping resumed.

## Impact on Andrew

During the failure window, the app he depends on told him his storage
was full and to free up space, a task he cannot do himself: he cannot
use a terminal, and the screen gave him no route to the actual problem,
which was on the agent's computer, not his phone. Earlier the same day
the Muse iPhone app froze when he opened it, so he could not text or
call his agent at all; that separate bug was filed December 3 at about
4:40 PM and delivery was confirmed. The two failures together cut his
accessible line twice in one afternoon, on a day when he was already
unwell and had been awake all night.

His words about the wider problem, which he asked to have represented
plainly: he is having trouble communicating with the Muse team and
coordinating. The in-app feedback flow asks him to confirm things in
the app at the very moment the app is the thing that is broken. He
needs a path where his agent assembles the full report and emails it to
him, and he forwards it to the team by email himself.

## What would prevent this

1. Watch the agent computer's disk and quota headroom continuously and
   tell the user before writes start failing, not after. Every job in
   this incident discovered the problem by failing.
2. A standing cleanup policy: release binaries and spent work clones
   should not accumulate without a cap. Muse has adopted this locally:
   stamp folders keep records, not binaries, beyond the recent window.
3. When the agent computer cannot write, the app should say that, in
   plain words, and name it as the agent's computer, not present a
   phone-style "storage full, free up space" screen with no action the
   user can take.
4. A job whose failure is a write failure should never be reportable as
   a test failure. The 4:56 PM rig RED could have sent real fix work
   chasing a code problem that did not exist.
5. Never block the communication channel on a storage screen. When
   storage or quota runs low, the user must still be able to talk to
   the agent, so the agent can clean up. For a user who cannot click
   in a browser or use a terminal, a "manage your files" screen that
   also cuts off the agent is a total lockout.
6. Provide an out-of-band reporting path by email. When the app itself
   is frozen or blocked, requiring the user to confirm a bug report
   inside the app is a Catch-22. The agent must be able to assemble the
   full report and email it to the user, who forwards it to the team,
   without an in-app confirmation gate. This document exists in this
   form because Andrew directed exactly that path.

## Standing facts

- The disk now stands at 135 GB used of 200 GB, 64 GB free, writes
  verified working at 5:16 PM, December 3, 2026.
- The iPhone app freeze bug and this storage failure are separate
  issues. The freeze bug stands filed, exactly once, delivery confirmed.
- Nothing of Andrew's was deleted in the cleanup: release record files
  were kept, release binaries stand on GitHub Releases, and the deleted
  clones were spent scratch copies of work already landed on main.
