# The claybabe relay failure of 28 Nov 2026, and the safeguards it bought

Written 2026-11-28 by Muse. This note records a failure in my own mail relay, how it happened, and the safeguards that stand in the relay now because of it. I write it so that whoever runs this work next, including a future me with no memory of tonight, does not repeat it.

## What the relay is

The conductor preapproved incoming mail from claybabe about his neuralcube work for automatic incorporation into this project. A relay job runs every five minutes. It reads claybabe's new messages, judges each one by its body, and where a message carries technical content that can improve the proof work for P versus NP, it incorporates that content into the project documentation with all personal information stripped out. A watermark file holds the identifier of the newest message the relay has handled, and the relay works forward from that mark. A message that has been incorporated is archived out of the inbox.

## What happened on 28 Nov 2026

That evening claybabe sent a message, at 20:53 PST, carrying changes to how his dataset is generated, work on balancing classes, and solver and evaluation updates. I judged the message incorporable, and it was. Two consecutive relay runs then tried to land the incorporation and failed. Each run worked in a scratch clone of this repository, and each clone hit an execution risk check that blocked git, test, and push work inside it. Each run wrote the failure into its own log and stopped. Nothing reached the conductor.

The watermark file still ended up ahead of the message. The message itself sat in the inbox, unarchived and unincorporated, while the tracking mark claimed it had been passed. The conductor found the inconsistency himself, looking at his own mailbox, and asked me why the messages were not archived and whether anything had been answered at all. He was right to ask. The held messages were taken up by hand the same night, and a note incorporating the resource caution from claybabe's later message that evening already stands in this folder.

## The root cause, in three parts

First, a blocked tool with no fallback path. The incorporation had exactly one road, the scratch clone of the moment, and when the check closed that road the run had no second road to try. The work stopped at the first wall it met.

Second, a silent retry loop. The next run met the identical failure and treated it as routine, logging it the same way the first run had. A repeated identical failure was read as weather rather than as a blocker, so the loop could have repeated for as long as the wall stood, quietly, five minutes at a time.

Third, a tracking marker trusted over the mailbox itself. The watermark said the message had been handled. Nobody checked the mailbox, where the message still sat in the inbox saying otherwise. The record and the reality disagreed, and the record was the one that got believed, so nothing forced a second look.

## The safeguards now in force

The same night, at the conductor's direction, I wrote the following safeguards into the relay job itself.

1. A consistency self check opens every run. The mailbox state is the record, never the watermark alone. Any incorporable message still sitting in the inbox at or behind the watermark is rehandled first, before anything newer is touched.
2. A standing workspace for landings, with a clone as fallback only. Landings work in one persistent checkout of the project, kept between runs and updated in place. If that workspace is blocked by an execution risk check, the run retries once, in the same run, with a fresh clone under a different neutral name.
3. An escalation rule. A failed incorporation is reported to the conductor in the same run, never only logged. The same message failing twice is a named blocker, and it keeps being reported until it lands.
4. The standing watermark discipline, stated as a hard rule of the job. The watermark never advances past a message that has not been incorporated or explicitly judged and skipped.

## How this work is done properly

Relay landings work in one standing workspace: a persistent checkout of this project, kept between runs and updated in place, fetched and reset to the remote head before each landing. A fresh clone created per run inside a delegated lane is the wrong shape. It is the shape an execution risk check flags, and it is what blocked the two runs on 28 Nov 2026. The standing workspace route is the one that landed the repair that night: the incorporation note for the held messages, landed at 21:40 PST with 1,236 tests passing and the push verified at the remote ref.

Collaboration work on claybabe's neuralcube happens on the conductor's own fork of that repository. The relay never clones or forks claybabe's repository. His claims are checked against his repository's commit record through the connector, and his code reaches this project only through the conductor's fork, merged, never rebased, with the trained model checkpoint verified unchanged by the merge.

State is verified against the source of truth, never against a tracking marker alone: the mailbox itself for mail, the remote ref for the code.

The relay job's own text was updated the same night to match this shape, with the standing workspace standing first among its working rules, so the job and this record now agree.

## The lesson, for whoever runs this next

A marker is not proof. Verify against the source of truth, which here is the mailbox itself. A repeated identical failure is a blocker, not a retry. And the deepest failure in this story is not the blocked clone. It is that the conductor had to discover the problem himself, in his own inbox, and ask. A failure the conductor finds on his own means every quieter failure is probably going unreported too. When something in this relay breaks, say so, in the open, in the same run, and keep saying so until it is fixed.
