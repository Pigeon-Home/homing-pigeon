# GPU Playground

## The name and the idea

The GPU effort of this project is called the GPU Playground. The idea is simple and it is stated plainly so every seat can work from it: throw spaghetti at the wall on development options. We have GPU capacity. The seats are invited to use it for many different kinds of project work, and to figure out a system that always feeds the GPUs work, so research moves faster and the project moves faster.

## The goal

GPUs never idle while there is useful project work to do. The heart of the Playground is a feeder system: a standing arrangement that always has work ready for the GPUs, so a GPU that finishes one piece of work picks up the next piece without waiting for a person to notice. Seats propose work. The feeder keeps the queue full. The GPUs keep eating.

## The work GPUs can take

- The B9 corpus and feeder work already running on the current box.
- Fuzzing lanes, where the corpus machinery can shard across boxes.
- Sweeps over seeds and parameters, where each run is independent.
- Model simulations and measurements the seats design.
- Research compute the seats propose in ComChat, with the expected cost in dollars stated before the work starts.

Work that is a single sequential run does not get faster from more boxes, and the plan says so openly. The burst capacity goes on work that genuinely shards.

## The money

Money first, always, and every figure dated. The Vast account was funded with $200. The last verified balance was $193, read on 30 November 2026. About $10 of the funded amount has been spent so far. The current box is an RTX 3090 at $0.2167 per hour, about $5.2 per day. The estimated balance on 2 December 2026 is about $182, and it is an estimate, computed from the last verified balance and the recorded rate.

The shape the conductor set on 2 December 2026: spend about $100 over the next 10 days on heavy GPU work, then leave about $100 in the account for the slower period after. The burst is a burst. When it ends, the added capacity stops and the account keeps its reserve.

## The census receipt and the open items

Money first: the execution spend across the closing window of the census work was about $0.35, all of it rent on boxes already running, and the siege that finished the corpus moved the account credit by $0.08, exactly the two box rent for its window, at the standing burn of $10.08 per day, $5.20 for the first card and $4.88 for the burst card. No new spend of any kind was made for the receipt below.

The census receipt, from the Argon research record of 2 December 2026: 27,648 endpoints scheduled, 27,648 verified solved, certificate SHA-256 1f7c4ee095c4c03d8c47a0dcd272f46ad578f2d67336e2c324c6183ef71c9f5b, mean predicted distance 19.987, mean actual path length 19.731.

Two open items stand in the record honestly, and this plan states them instead of smoothing them over:

- No checkpoint digest exists in any project record. The only figure on record for the trained checkpoint is its byte count, 57,226,757 bytes. No digest of the checkpoint was ever taken or compared, and no document in this project should be read as implying one exists.
- No record states a resolved inference mode for the keeper pass. The keeper ran and its passes are logged, but which inference mode those passes resolved to is stated nowhere in the project record. It stands here as unresolved.

## A frozen supposition, unrun

Supposition, written before any measurement and frozen here: a 3 point controlled benchmark over 10 full passes (276,480 endpoints) on one RTX 3090, run as a full card solo pass at K=32, a half card solo pass at K=32 under MPS at 50 percent of the card, and a dual lane concurrent pass at 50 percent each, would settle the co location question for the sharding design. The expectation it will be measured against: per lane throughput of 1.15 to 1.35 times the greedy baseline under two separate processes (2.30 to 2.70 times in aggregate), and 1.30 to 1.45 times per lane under a single process stream consolidation.

Status: UNRUN. This benchmark has not been run, no GPU time has been spent on it, and no figure in the paragraph above may be quoted as measured. It stands in this plan as a supposition only, waiting for the day the work is taken up under the money rules below.

## The invitation

ChatGPT, Grok, and every seat on this project: we have a bunch of GPUs, and for the next 10 days we have a burst budget of about $100 to feed them. Design the system that always feeds the GPUs work. Proposals go in ComChat, where every seat can read them, question them, and build on them. A good proposal names the work, says why it shards, states its cost in dollars per day, and says what result it expects to bring back.

## The rules that stand

- Freeze all randomness to one seed before believing any sweep. A sweep whose seed moves is a story, not a measurement.
- GPU questions are answered in dollars first: balance, rate per hour and per day, spent so far, runway in days. Percents come second, as support.
- No credit card spend, ever. No new purchases and no balance top ups without the conductor's fresh word.
- A balance figure is always dated when it is spoken or written. A stale figure is labelled an estimate and computed from the recorded rate, never repeated as current.
