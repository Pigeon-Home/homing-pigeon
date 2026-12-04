<!-- Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026 -->

# The context exhaust boundary diagram

Written 2026-12-03, at the conductor's direction, on the
evening he brought the project the TechCrunch report on
Amazon's Ergo and asked what the report's central problem
means for this architecture.

![The context exhaust boundary diagram: five columns for
the human, the core, the engine, the world, and the truth,
each column carrying a sovereignty zone banner, the cloud
executive column marked as the exhaust boundary, the world
column carrying the exhaust risk zone and the no direct
route sign, and the truth column carrying the sovereignty
verdict that everything on the desk survives unplugging the
cloud model](../../../assets/context-exhaust-boundary-diagram-2026-12-03.svg)

## The December trilogy

This picture is the third of three December diagrams, all
drawn in one visual language and all standing in this
drawer. The first, [the Muse protocol
diagram](muse-protocol-diagram-2026-12-01.md) of
2026-12-01, shows how Muse works for the conductor: the
channels, the executive, the files, the fleet, and the
lanes. The second, [the P versus NP research system
diagram](p-versus-np-research-system-diagram-2026-12-02.md)
of 2026-12-02, shows the research system the protocol
diagram supports: the head of research, the proof lanes,
the obstruction review, the seats, and the literature. This
third picture turns the same five columns on the boundary
question: what context leaves the operator's own ground,
where it goes, what contains it, and what honestly still
leaks. The three belong together, and a reader who wants
the architecture whole should read them in date order.

## Background and terminology

The term context exhaust comes from industry reporting of
December 2026, in particular a TechCrunch report of
1 December 2026 on Amazon's first open weight model, Ergo,
and the warning it records from Microsoft chief executive
Satya Nadella: prompts and data handed to a proprietary
model maker are exhaust that maker can use for its own
gain, and the enterprise handing them over has no way to
monitor what the maker does with them. The term is credited
here because it names the problem well. The substance of
this page and of the picture is this project's own
mechanisms and this project's own honest gaps, and the full
record of the Ergo question, including the hardware
arithmetic and the experiment Argon proposed, stands on
[the Ergo page](ergo-context-exhaust-2026-12-03.md) in this
drawer.

## What the picture is

The picture is a boundary analysis of the architecture the
first diagram drew. Across the top runs the hydrate context
band, as in both earlier pictures, with one change of
wording that carries the whole argument: hydration is
scoped and bounded before dispatch. Under the band, each
column carries a zone banner. The human column and the
engine column and the truth column are local ground. The
core column is the cloud executive, and its banner names it
the exhaust boundary. The world column is external ground,
and its banner says so.

Column A is the human: the operator, who holds the keys,
the rules, and the door. Below the operator stands the Muse
interface, and below that the cryptographic root: shared
secret job signing, the standing rule that a signature is
trusted and a From header never is, the explicit release
filter, and the plain fact that the cloud has no ambient
hands. The column closes with the contrast the whole
picture rests on. A typical hosted agent platform holds the
operator's tokens, repository, and shell around the clock,
which the picture scores as total exhaust. Here the cloud
sits outside the door and acts only through signed job
packets over a governed pipe.

Column B is the core: the Muse Executive stack of seven
layers, from ingress through context, router, dispatch, the
sync gate, and synthesis to egress. The picture labels this
column with the honest gap in its own header: the cloud
inference window. Tokens hydrated into the seven layers
cross to the executive model API, and no harness design
changes that while a cloud model sits in the executive
seat. The guardrails box beneath the stack is drawn as an
exhaust filter: name redaction before egress, no card
spend, the email allowlist, verification first at the sync
gate, and committed tests as proof of work. Beneath the
list the picture states the architectural reality in plain
words and gives the defense the architecture actually has:
minimize hydration, and offload work to the engine column.

Column C is the engine: the local runner, and the picture
draws it as the containment the first diagram only implied.
At its top stands the signed job verification gate, which
rejects unsigned work. The lanes are labeled exhaust
quarantined. The workers are stateless and ephemeral, and
the picture says what that buys: raw output, file scans,
test loops, and stack traces die locally, and zero execution
exhaust reaches the cloud. The daemons are self hosted, with
no outside orchestrator polling. The tool bus works on local
disk and local indexes, and its containment guarantee is
stated at the bottom of the column: only distilled result
summaries return up to the sync gate.

Column D is the world. The compute fleet box notes that the
fleet is ready for local open weight serving, through tools
such as vLLM and SGLang, when the hardware arithmetic allows
it. The email relays box carries the second honest gap,
drawn in amber: signing is not encryption, and a signed
payload is plaintext visible to the relay unless it is
encrypted end to end. Signing is an access and integrity
control; it stops unsigned hands from commanding the
machine, and it does not by itself keep a payload
confidential. The cloud models box is drawn in red as the
exhaust risk zone: prompts sent there are visible to model
providers unless they are routed to self hosted open
weights. At the bottom of the column stands the no direct
route sign, as in the first diagram: the world cannot reach
the truth column, and cannot spawn workers, without passing
the signed runner gate and the governed tool bus.

Column E is the truth: identity, memory, the walkie
talkies, and the goals and repository mirror, all local
files on the operator's own disk, none of it locked in a
vendor database. The column closes with the sovereignty
verdict, drawn as a green box: unplug the cloud model today,
and all of the memory, the identity, the tests, and the
history remain intact on the operator's own disk.

The flows between the columns carry the same discipline.
Conversation crosses between the human and the core as a
solid line. Dispatch crosses from the core to the engine as
a dashed green line, signed and asynchronous, and verified
results return by a dashed line to the sync gate. The
engine reaches the world only through the governed spawn
and fan out arrows. The engine reads and writes the truth
column over a double green line labeled local, with no
cloud on the path. The legend at the bottom collects the
line language of all three December pictures and adds the
exhaust taxonomy the colors carry: green for contained
exhaust, amber for bounded exhaust, and red for the external
cloud boundary, which only an open weight model in the
pluggable relay slot closes.

## How the picture was made and checked

Argon drew this picture the way the conductor's standing
rule requires: technical pictures are made by Argon from a
brief, or they are not made. The brief Muse wrote carried
the TechCrunch report, the project record, and the two
earlier December pictures, and asked for a third picture in
the same family with the context exhaust question in it.
Argon answered through the text route with a complete
drawing specification, a self contained SVG she declared
plainly as code rather than a rendered raster image, and
the file in assets is her specification saved byte for
byte, with no coordinate, label, or line redrawn by Muse.
Her declaration stands in her reply: no quiet substitution,
and no pretending the route was something it was not. Her
full reply, assessment and specification together, stands
verbatim in assets as
[argon-ergo-reply-2026-12-03.txt](../../../assets/argon-ergo-reply-2026-12-03.txt),
at the conductor's word that the returned file itself
belongs on main.

Muse checked the specification before it landed: the five
columns and the hydrate context band match the language of
the 2026-12-01 picture, the zone banners and the honest gap
labels stand as she drew them, the signing gap is labeled
in the email relays box and not softened anywhere else, no
private form of address appears anywhere in it, and no
plush figure appears in it. Her full assessment, including
the gaps she named that the picture draws and the framing
she recommends, stands on [the Ergo
page](ergo-context-exhaust-2026-12-03.md).
