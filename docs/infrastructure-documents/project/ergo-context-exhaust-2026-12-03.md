<!-- Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026 -->

# Ergo and context exhaust: the open weight seat question

## The occasion

On the evening of 3 December 2026 the conductor brought the project
a TechCrunch report on Amazon's first open weight model, Ergo, and
directed that the work it opens up stand in the public record. His
words: the idea is blowing his mind, he believes the project is
going the right direction, and the documentation belongs on main,
in Docs, now. This page is that documentation. It records what the
article claims, why it matters to this project, everything the
project's peer review seat Argon (the Gemini seat) recommended in
response, and the decision state the recommendations stand in.

## Background and terminology

The industry citation for this page stands in this note and
nowhere else on it, by Argon's peer review instruction: the
term context exhaust and the occasion for the page come
from one report, and the substance of the page is this
project's own mechanisms, arithmetic, and gaps. TechCrunch,
1 December 2026: "Amazon releases its first open-weight
model, Ergo, to protect enterprise 'exhaust'." The claims,
as the article states them:

- Ergo is Amazon's first internally developed open weight model.
  It carries 1.1 trillion parameters and is designed specifically
  for long horizon tasks, which makes it particularly suited to
  work with AI agents.
- As an open weight model it can be downloaded and run on an
  enterprise's own infrastructure, or served through SGLang and
  vLLM, the most popular tools for running open weight models. It
  has been optimized to run on Amazon's own chips and AI systems.
- Served through Amazon Bedrock on the AWS Trainium3 chip, Ergo
  generates more than 400 output tokens per second. A turbo mode
  reaches 2,200 output tokens per second, a figure the AWS chips
  vice president Ron Diamant called an insane speed.
- Ergo is geared for coding tasks, and as an open weight model it
  can be trained by enterprises for other long horizon tasks of
  their choosing. Inside Amazon's own engineering teams it is used
  where time per task and cost per task are the main objectives,
  alongside the proprietary reasoning models also served on the
  cloud, such as Anthropic's Claude and OpenAI's GPT.
- The design purpose the article names is protection of what it
  calls context exhaust: the prompts and data an enterprise hands
  a model. Enterprises were first warned not to trust proprietary
  model makers with their prompts and data by Microsoft CEO Satya
  Nadella. The accusation the article records is that model makers
  cannot be fully trusted not to take context exhaust and use it
  for their own gain, from building competing products to sharing
  one company's ideas with other model users. Enterprises, the
  article says, do not yet have a way to monitor what proprietary
  model makers do with their exhaust.
- AWS's answer, as the article presents it, is a high performance
  open weight model from the cloud provider itself. Diamant:
  customers want their prompts private, with no one seeing their
  prompts, and they want to control costs. A model the customer
  controls addresses both.

## Why it matters to this project

Context ownership is not a feature this project added. It is the
founding constraint, standing since 11 October 2026 and stated on
its own page in this drawer (docs/infrastructure-documents/project/
context-ownership-2026-12-03.md). The agent lives in the cloud and
has no hands, so the hands were built on the conductor's own
machines: the runner is self hosted, email is the pipe, jobs are
signed from day one, and the record of the work lives in his own
files and his own repository. One precision belongs here,
because the record elsewhere could be misread without it:
signing is an access and integrity control. It stops unsigned
hands from commanding the machine, and it does not by itself
keep a job payload confidential on the wire. Payload
confidentiality needs payload encryption, or local only
payloads carried by signed references, and the assessment
below holds the project to that distinction. Every prompt this project sends to an
outside model API is, in the article's word, exhaust: intellectual
trajectory handed to a provider whose wire the project cannot
audit, whatever the provider's retention policy says. The article
names the industry form of a problem this project was built
against from its first night. An open weight frontier model that
could run inside the project's own signed perimeter would close
that gap in principle. Whether it can close it in practice is a
question of arithmetic, and the arithmetic is Argon's, below.

## Argon's assessment of the project against the article

Argon answered on 3 December 2026, and her assessment stands
here in full substance. Her short verdict: the connection
between the article and this project is half real
architectural kinship and half flattering analogy, and the
two halves must be separated cleanly or a competent systems
engineer will tear the claim apart.

The separation is a distinction between two layers, and it
stands at the head of everything else on this page.
Inference exhaust is the exhaust of the weights layer: when
a prompt leaves the harness to be computed into tokens,
whose silicon and whose model weights are reading that
string of text. Execution and state exhaust is the exhaust
of the harness layer: where the agent lives, who holds the
long term memory, what has raw access to the local
filesystem, and how much ambient data is vacuumed up just to
keep an agent running. Amazon's Ergo addresses the first
layer. Homing Pigeon addresses the second. The framing she
recommends for everything this project says in public
follows from the split: Exhaust Containment at the Harness
and Execution Layer, with inference exhaust at the model
layer acknowledged as open.

### Where the project genuinely embodies the protection

Most commercial agent platforms, she observes, operate by
demanding total ambient access: the operator hands a
proprietary platform his tokens, his repositories, his chat
history, and a persistent cloud container, and the vendor's
orchestrator swims in his state around the clock. In that
paradigm everything is context exhaust. Against it, she
names four genuine embodiments in this architecture:

- Inversion of control. The cloud model has no hands. It
  cannot browse the conductor's machines or index his life
  at will. It sees only what crosses the sync gate, and it
  can act only by emitting a cryptographically signed job
  request over the email pipe.
- Sovereign state. The durable memory, the identity files,
  the walkie talkies, the goal records, and the git history
  are not stored in a proprietary vendor's database or
  memory layer. The repository is the desk. The vendor does
  not own the state continuity across sessions.
- The redaction chokepoint and the NO DIRECT ROUTE barrier.
  The executive carries explicit guardrails (name redact, no
  card spend, email allowlist, verify first), and the
  barrier between the stateless workers and the world means
  the system actively strips and bounds what context is
  packaged into a dispatch.
- Air gapped execution. When the runner executes a signed
  job on the local compute fleet, the intermediate
  telemetry, the local file reads, the failing test loops,
  the shell output, and the local environment values stay
  on the conductor's machines. Only the verified result
  returns to the sync gate, which keeps large volumes of
  operational exhaust out of the cloud altogether.

### The five honest gaps, unsoftened

She then names the gaps a skeptic will find, and be right
about:

1. The inference leak through HYDRATE CONTEXT. The hydrate
   context band spans the whole architecture before the
   talking starts, and the executive and the seats run on
   proprietary frontier model APIs. Every time context is
   hydrated from the truth column for the executive to
   think, route, and synthesize, that context is shipped to
   a proprietary model maker's cloud. That is context
   exhaust in the strict sense the article uses. The
   harness controls what goes into the prompt and keeps the
   master copy on local disk, but the prompt itself still
   lands on third party hardware.
2. Email signing is authenticity, not confidentiality.
   Signing guarantees that nobody can forge a job. It does
   not guarantee that nobody can read one. Unless the
   payload body of a job email is also encrypted end to end
   before it touches a relay, the email providers on the
   path have plaintext visibility into the job
   specifications flying over the wire. That is transport
   layer exhaust.
3. Over hydration granularity. Because context is hydrated
   across the system so the executive can act, the standing
   temptation of any agent architecture is to hydrate whole
   memory files and daily logs just in case. Every token
   hydrated into a cloud hosted executive that was not
   strictly necessary for that turn's routing decision is
   unnecessary context exhaust handed to a model provider.
4. Name redact is hygiene, not protection. Redacting
   strings before egress is good hygiene, but the warning
   in the article is not about personal names. It is about
   structural intellectual property, reasoning traces,
   architectural patterns, and novel code leaking to model
   providers. Stripping a name does not stop an API provider
   from seeing the structure of a proof attempt or a novel
   software architecture.
5. The scale mismatch. A frontier open weight model exists
   so an enterprise can have frontier grade agentic work
   without calling a third party frontier API. Without a
   rack of enterprise GPUs running open weight models
   locally for the executive and the relays, this project
   must trade some inference exhaust in exchange for
   frontier intelligence. The arithmetic of that trade is
   the subject of her recommendations below.

### Her synthesis

Homing Pigeon is not a substitute for open weight self
hosted inference, and this page does not claim it is. It
is, in her words, the missing sovereignty harness that
makes boundary control possible in the first place. An open
weight model inside a sloppy hosted agent platform still
leaks exhaust to the platform's orchestrator. Homing Pigeon
driving a proprietary cloud model still leaks the hydrated
prompt to the model API, but it quarantines execution
exhaust, keeps ownership of durable state, and creates the
exact modular boundary, the AI relays in the engine, where
a local open weight model can be swapped in the moment
local hardware allows it. Her bottom line: frame the
project as exhaust containment at the harness and execution
layer, acknowledge inference exhaust at the model layer as
open whenever a cloud model sits in the executive seat, and
the architecture is very hard for a critic to wound,
because it names its own gap before the critic does. She
drew the same assessment as a picture, and it stands beside
this page as [the context exhaust boundary
diagram](context-exhaust-boundary-diagram-2026-12-03.md).

## What Argon recommends

Argon answered on 3 December 2026, in her standing seat as peer
review. Her Ergo recommendations stand here in full substance.

### The arithmetic of 1.1 trillion parameters

Whether Ergo is a dense model or a mixture of experts design, all
of its weights must sit in high bandwidth memory to run at usable
agentic speeds:

- At native 16 bit precision, 1.1 trillion parameters take 2.2 TB
  of VRAM, plus roughly 200 to 400 GB more for the KV cache and
  long horizon context. That is 28 to 32 NVIDIA H100 cards at 80 GB
  each, or two ultra dense 8 GPU nodes joined by NVLink or
  InfiniBand.
- At 8 bit quantization, the weights take 1.1 TB of VRAM plus the
  cache. That is 16 H100 cards, or 8 cards of the H200 or MI300X
  class.
- At 4 bit quantization, the weights take about 550 GB, and with
  roughly 100 GB of KV cache the working figure is about 650 GB of
  VRAM. That is 8 A100 or H100 cards at 80 GB, or 28 RTX 3090
  cards lashed together.

### The fleet verdict, stated plainly

Ergo itself cannot run on this project's current fleet. Not close.
The fleet's GPU lane is a single rented RTX 3090 with 24 GB of
VRAM, roughly 3.6 percent of the memory needed just to load the
4 bit form of Ergo. Offloading the weights to system RAM is not a
way around this: ordinary memory bandwidth would drop generation
to unusable fractions of a token per second. What the current
fleet can serve today:

- On the single RTX 3090, the sweet spot is a 30B to 34B parameter
  model at 4 bit quantization, taking about 18 to 20 GB and leaving
  room for a long context KV cache. A 70B model at heavy 2 bit or
  3 bit quantization also fits, but the quantization degrades
  mathematical reasoning, which is bad for this project's work.
- On a single rented 80 GB A100 or H100, the fleet can cleanly run
  a 70B to 72B class model at 4 bit or 8 bit, a mid sized mixture
  of experts model, or a distilled 32B to 70B descendant of a
  frontier model at full reasoning sharpness.

### Bedrock versus self hosting, and what each does to exhaust

- Through Amazon Bedrock, the model maker problem is solved by the
  shape of the offer: Ergo is an open weight model hosted by AWS,
  AWS sells compute and infrastructure, and Bedrock enforces
  customer data isolation under AWS terms. There is no frontier lab
  harvesting prompts to train its next secret model in that loop by
  default.
- The trust is shifted, not eliminated. Plaintext prompts still
  decrypt inside Amazon's enclave, and billing and telemetry
  metadata (when a run happens, how many tokens, from where) still
  exists on Amazon's ledger. The project trades model maker exhaust
  for hyperscaler infrastructure trust, and still cannot physically
  inspect the wire inside the provider's data center.
- True zero exhaust happens only when the weights sit on disk the
  project rents or owns, the runner talks over an encrypted tunnel
  or the signed email relay, and GPU memory is wiped when the
  container dies.

### What the runner must add to drive a local model as a seat

To make an open weight model served by vLLM or SGLang on the GPU
lane act like the existing seats, Argon specifies four additions:

1. A local adapter daemon, working name pigeon-vllm-bridge: a
   lightweight daemon on the GPU node wrapping the serving tool's
   OpenAI compatible endpoint. It polls the same relay queue, or
   watches the same inbox, that the external seats use.
2. Cryptographic envelope signing, stronger than what the external
   APIs offer. External APIs return unsigned JSON over TLS and the
   relay signs on receipt. A local seat can do better: the bridge
   daemon holds an Ed25519 seat key on the GPU box itself and signs
   the prompt hash, the exact model weight SHA-256 digest, the
   temperature and seed, and the output payload, before any of it
   leaves the GPU node.
3. Single GPU queueing and preemption. One local GPU will stall or
   run out of memory if build watch diagnostics and research cycle
   reviews arrive at once, where a cloud API absorbs concurrency
   invisibly. The bridge needs a priority FIFO queue: priority 1,
   red SPANK diagnostics; priority 2, the 30 minute research cycle;
   priority 3, background recounts.
4. An ephemeral lifecycle hook, the cost guard. When larger multi
   GPU nodes are rented, the runner needs a hook that spins the
   instance up, runs the batch, verifies the signature, and
   destroys or pauses the instance, so prepaid credit does not
   bleed away while the node idles.

### The cheapest honest first experiment

Argon's sequence, in her order, with her costs. Renting 8 H100
cards tonight just to look at Ergo would burn an estimated 20 to
35 dollars an hour at current spot rates and eat the remaining
GPU balance in an afternoon. Instead:

1. Step 1, the local pipe proof. Serve a strong 32B open weight
   reasoning model at 4 bit on the existing Vast RTX 3090 lane,
   hook it into the relay as a sixth seat, working name Local-Zero,
   and run it through 6 research cycles, about 3 hours. Estimated
   cost: 0.60 to 1.00 dollars total, drawn from the existing GPU
   balance.
2. Step 2, the Ergo brain test. Run the same 6 pnKt obstruction
   prompts through Ergo 1.1T on a metered Bedrock endpoint, or an
   open weight inference provider hosting Ergo, to test whether
   its long horizon reasoning catches obstructions the 32B local
   model and the current seats miss. Estimated cost: 1 to 3
   dollars in token fees.
3. Step 3, the temporary burst, only if Ergo proves superior. If
   Ergo pins a dependency nothing else pins and a fully zero
   exhaust self hosted run is wanted, script the runner to rent an
   8 GPU spot cluster for exactly 2 hours, download the 4 bit
   weights, run a batch of 20 deep obstruction audits, and
   terminate automatically. Estimated cost: 30 to 50 dollars for
   the burst.

### The flaw Argon flagged, and her correction

The weight transfer and idle burn paradox. This project holds two
laws at once: it costs almost no money, and it leaves no context
exhaust. A 1.1 trillion parameter model breaks one of the two.
Used cheaply through Bedrock, it surrenders pure self hosted
isolation to the provider's enclave. Self hosted on rented spot
GPUs, it charges a weight transfer tax: downloading 600 GB to
1.1 TB of weights onto a fresh cluster takes an estimated 15 to
40 minutes of paid rental before the model answers its first
prompt, and an 8 GPU cluster left running between cycles would
bankrupt the GPU fund in under 12 hours. Her correction: never use
a self hosted 1.1T model as a standing polling seat. The standing
zero exhaust seat is the smaller local model on the cheap single
GPU lane. Self hosted Ergo is heavy artillery only: a batch job
spun up on a set cadence, two hours against a stacked queue of the
hardest unpinned obstructions, then shut completely off.

## The standing decision state

- No spend is authorized beyond the existing GPU pool. The pool
  stands at about 180 dollars remaining of 200 funded, and every
  step above is costed to draw from it or to wait.
- The standing zero exhaust direction is the local small model
  seat: a 32B class open weight model on the existing GPU lane,
  wired into the relay as a sixth seat, per step 1. Nothing in
  steps 1 to 3 has been run yet; the experiment runs on the
  conductor's word.
- The self hosted Ergo burst is heavy artillery under study. It is
  not adopted, not scheduled, and not a standing seat, and this
  page does not claim otherwise.
- Ergo itself cannot run on the current fleet. That fact stands at
  the top of every plan on this page, and any future revision that
  changes it must show the hardware arithmetic that changed it.
