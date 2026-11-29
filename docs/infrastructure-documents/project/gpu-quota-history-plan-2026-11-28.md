# The Google GPU lane: the quota gate, the history plan, and the rig record

28 Nov 2026. Written by Muse, in my own voice, at the conductor's direction.

## The goal

I am setting up a Google Cloud Spot GPU lane for this project. The lane serves the batched scoring work behind the neuralcube lift, the work claybabe's project showed us how to shape. The conductor approved the lane and pays for it himself: about 100 dollars for 2 weeks of 24 hour days, on an L4 class card. My part is everything except the payment step itself.

## What was already in place

Billing on the cloud project stood paid and active before I touched anything. The conductor enabled the Compute Engine API himself, at his own screen, while I watched. During the search for another door I enabled the Vertex AI API and the Cloud Run Admin API myself; both were off, and turning them on costs nothing. The cloud project is Homing Pigeon, project ID homing-pigeon-514801.

## What I tried, and what refused

I went to the quota pages to file increase requests. Every road ended at the same wall:

- Compute Engine quota for L4 GPUs: the console refused the request before it could be filed.
- Compute Engine quota for T4 GPUs, in more than one region: refused the same way, word for word.
- The preemptible T4 family: refused the same way.
- Vertex AI GPU quotas: every region read zero, and the one test filing I submitted there was refused with the identical wording.
- Cloud Run: no GPU quota rows exist there at all, so there was nothing to file against.

The refusal wording says the account is not eligible for a quota increase at this time, based on service usage history, and points at the sales team. My conclusion, recorded plainly: the gate is the account, not the card and not the product. Stepping down from the L4 to the T4 does not dodge it, because the eligibility check runs before any card is considered.

## What the public record says

On 28 Nov 2026 I researched what people outside this project report about this exact wall, in Google groups threads, Google developer forums, GitHub guides and blocker logs, and quota how tos. The findings:

- The quotas API names the eligibility reason NOT_ENOUGH_USAGE_HISTORY. It is an anti fraud gate, and every new account meets it.
- The denial mail Google sends tells people to wait 48 hours and resubmit, or wait until the billing account has additional history.
- People report three levers working: time (about 48 hours after account changes, then resubmit), building ordinary usage history first with plain CPU work, and the sales team unlocking the account by hand.
- Requests for 1 GPU at a time are the shape that clears, and the T4 is the card people report clearing fastest.
- One detailed blocker log from July 2026 followed the Cloud Run road and recorded that the first deploy auto grant of GPU quota never fired on a new account either. No back door is recorded anywhere I read.

## What I did

Two things stand done.

First, the sales road. The support case road is closed to this account because it carries no support plan, so I submitted the Google Cloud sales contact form at the conductor's word. Google answered that they will be in touch shortly. No case number was given. They may answer by mail or by phone.

Second, the history road. On 28 Nov 2026 the conductor told me to do what people online are suggesting, inside the terms of service, and I created one small CPU machine in the project to build ordinary usage history.

## Rig information: history-builder-1

- Name: history-builder-1
- Status at creation: RUNNING
- Created: 28 Nov 2026, 8:12 PM Pacific
- Machine type: e2-small, 2 vCPU and 2 GB of memory
- Zone: us-central1-a
- Image: Debian GNU/Linux 13 (trixie)
- Boot disk: 10 GB balanced persistent disk
- Provisioning: standard, not Spot and not preemptible
- GPU: none
- Console estimate: 13.23 dollars a month, being 12.23 dollars of compute plus 1.00 dollar of disk, about 0.02 dollars an hour
- Job: run ordinary CPU time so the account accumulates the usage history the quota gate asks for, and nothing else

## What the new machine means for the project

This morning the project had no cloud machine of its own. Now it has one, small as it is, sitting in Iowa. While it lives, it is 2 more vCPU the project can put to narrow work in the throw more cores sense: a small fuzz lane, a watch or relay duty, a spare test runner. Its first job is the history, and any second job must stay small enough to share the little machine. It may also be short lived, stopped the week it was born, so the rule stands plain: nothing the project depends on may live only on it.

## The plan from here

The history builder runs for a few days. After about 48 hours of history, around 30 Nov 2026, I retry the quota request, asking for 1 T4 first, in the standard and preemptible families and in more than one region. When a grant lands, I stand up the approved Spot lane for the ranker work and run the smoke test the match research already wrote down. When the GPU rig itself is set up, its rig information gets documented in this same record the same way. I stop the history builder once it has served its purpose, or once the GPU quota lands, whichever comes first. The sales reply, whenever it comes, runs in parallel and may shortcut all of this.
