# Version 3 GPU execution readiness, 2026-12-02

Lane V3-C of the secondary research goal: close version 3 from about 90 percent to 100 percent faster, on the conductor's compressed timeline of about four days to 100 percent, passing 95 percent on the way. This record covers GPU execution readiness only: the money, the machines, what GPU work makes version 3 tokens, and what was staged on the funded capacity on 2026-12-02.

## The money, first

Verified live on 2026-12-02 at about 5:47 PM PST, read from the Vast account itself during this lane: credit stands at $180.18 of the $200 funded, so about $19.82 has been spent. Two instances are running, each one RTX 3090. The standing box, label homing-pigeon-gpu-2, rents at $0.2167 per hour, about $5.20 per day. The burst box, instance 63670413, label homing-pigeon-gpu-burst1, rents at $0.2033 per hour, about $4.88 per day. Together the burn is $0.42 per hour, $10.08 per day, exactly the standing figure in the GPU Playground plan.

Runway, computed from those figures and stated as computation, not as a fresh reading: at the combined burn, credit reaches the burst guard floor of $100.50 in about 7.9 days, around 2026-12-10, and the burst deadline of 2026-12-12 at 02:00 PST stands behind it. The burst guard itself was not changed by this lane. Once the burst box stops, the standing box alone burns about $5.20 per day against the reserve the guard protects.

## What makes version 3 tokens, and where the GPUs fit

The blue line of the two lines, two limits chart is the counted part of the tree, everything except the fuzz run log. The statistics record counts that part at 16,080,421 against the rule limit of 17,943,534, which is 89.6 percent, the conductor's reading of about 90 percent. One hundred percent on this measure is the limit itself, and the gap is 1,863,113 tokens.

GPU work feeds that count only through verified run records and certificates that land in the tree. Remote sweeps by themselves move nothing: a sweep counts toward the blue line only when its output is harvested into the tree as net new records, outside the fuzz run log the count excludes. The token growth research of 2026-11-16 names the campaign ledger the largest engine of the count, and the feeder sweeps on the GPU boxes are what produce the campaign's certificates and records. The most direct way for the funded cards to feed that engine without new tooling is therefore the work they were already built for: the keeper feeder sweeps over the B9 corpus, whose output is harvested into the tree as certificates and run records.

## What the checks found

The burst box is saturated. Its card reads 100 percent GPU use, and its feeder has been running since 2026-12-02 with every worker busy. There is no spare capacity on that card, and none was taken.

The standing box had spare capacity going to waste. Its card read 0 percent GPU use. Its feeder log stopped at 2026-12-02T11:48:03Z, mid sweep, and only the replay keeper was alive, reporting cycle 3 with 27,648 of 27,648 certificates verified. The card had sat idle for about 14 hours of funded rent, about $3.03 at its rate, when this lane checked it.

## What was staged

The keeper feeder was restarted on the standing box at 2026-12-03T01:48Z, using the rig's own standing start script, the same arrangement the GPU Playground plan describes. Verified in the same check: the card reads 100 percent GPU use, the workers are scoring passes, and the corpus of 27,648 states is resident on the card. Both funded cards now run at full use on capacity already paid for. No instance was rented, the burst guard was not touched, and no spend beyond the standing rent was made.

## The honest limit

The gap of 1,863,113 tokens is roughly two days of the project's hottest recorded combined pace, when the campaign, the desk machine, and the documentation engines all ran hot together in mid November 2026. The GPU feeders feed the campaign share of that pace. They do not carry the whole gap alone, and this record does not claim they do. What the GPUs can honestly promise is narrower: at the moment of this check no funded card sits idle, and the feeder arrangement now running on both cards is the standing one built to keep them fed. Whether they stay fed is what the research wave watchdog and the burst guard logs will show, and this record claims only the verified moment.

## Peer review

Argon reviewed this record before it landed, on the project's billed Gemini route, and found no flaw in the money or the gap arithmetic, which it recomputed and confirmed. It found four flaws, all fixed before the push: the idle window on the standing box is 14 hours, not 6; the opening timeline sentence inverted the conductor's staging marks; the first draft did not state that sweeps count only when harvested into the tree as net new records; and two claims outran their evidence, the highest yield claim and the closing promise, both now softened to what the checks actually show.
