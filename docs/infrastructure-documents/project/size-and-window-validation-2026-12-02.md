# Size and window validation: the old analysis remeasured, 2026-12-02

Dated 2026-12-02, Pacific. Written by Muse, head of
research, at the conductor's direction of the same evening.
The conductor's question: the project once sized itself
against the context windows of the AI systems that visit
it, and shaped itself small in a particular way on the
strength of that analysis. The project has grown since.
Is the analysis still valid, was the smallness useful, and
what should the sizing be now that the direction is
expansion under a head of research, with the conductor no
longer a constraint on the project's size or complexity.

The supposition for this validation was committed before
any count ran, at
size-and-window-validation-supposition-2026-12-02.md in
this same drawer. Argon was briefed with the old analysis,
the new counts and the refreshed window figures, and its
judgment is recorded in its own section below, with what
was adopted and what was not, and why. Argon also peer
reviewed this record before it landed; its verdict stands
at the foot of the page.

## Where the old analysis stands, and why this record does not edit it

The old analysis stands in the root manual, AGENTS.md: the
fair warning at its head, and the Secret agents notes named
the size of this place, the local index pattern, the free
big window pattern, the core, and the nested shape. That
manual is the conductor's standing text, directed by him
over the life of the project, and this lane does not edit
it. Two things make that workable rather than evasive. The
manual's whole tree figure is not prose: it stands in
marked slots filled from the canonical record,
statistics.md in this drawer, at every fresh measure, so
it is already current. And its remaining size claims are
dated prose, each carrying the date of its own measure, so
a dated validation record beside the canonical record is
the project's own way of correcting them: the correction
stands here, claim by claim, with the exact sentences a
future edit of the manual should change, listed near the
foot of this page.

## The supposition, scored

All 6 bands of the supposition held.

- S1, the whole tree between 38,192,840 and 38,450,000:
  the count is 38,211,482. Held.
- S2, the markdown outside the archive past 1,300,000: the
  count is 2,287,101. Held, and the growth ran past the
  band's floor by nearly a million.
- S3, the core between 780,000 and 830,000 by the project's
  estimator: the count is 794,328. Held. One remark inside
  S3 read low: it put the headroom in a 1,048,576 token
  window at roughly 170,000 to 220,000, and the true
  headroom at this count is 254,248. The band was the
  claim and the band held; the remark is corrected here.
- S4, the archive under 200,000: the count is 132,208.
  Held.
- S5, the tests between 27,000,000 and 30,000,000: the
  count is 29,096,839. Held.
- S6, the largest window near 2,000,000 and its share of
  the tree between 4 percent and 6 percent: the share is
  5.2 percent. Held.

## The counts, old against new

Every count below is the project's own estimator (each
maximal run of ASCII letters is 1 token, each run of
digits is 1 token, each other non whitespace character is
1 token), over the tracked tree at the head of main on
2026-12-02, by the same file selection rule the version
measure uses. The one exception is named where it stands:
the core's 2026-11-04 figure is the Gemini count of that
day's assembly, because that is the figure the old
analysis published, and the two measures are not
interchangeable. Where the old analysis used a partition,
the new count uses the same partition or says that it
cannot.

| Part | Then | Now, 2026-12-02 |
|------|------|-----------------|
| The whole tree | 17,716,094 tokens, 2026-11-04 | 38,211,482 tokens, 1,773 tracked files |
| Markdown outside the archive, whole repository | 874,994 tokens in 222 files, 2026-11-05 | 2,287,101 tokens in 401 files |
| Markdown outside the archive, under docs/ only | not separately stated then | 2,179,688 tokens in 359 files |
| The whole docs tree, all files under docs/ | not stated then | 6,898,640 tokens in 609 files |
| The archive, all files under docs/archive/ | 124,820 tokens in 12 files, 2026-11-05 | 132,208 tokens in 15 files; 131,339 of them in the same 12 markdown files |
| The core, canonical list in runner/ops/core.py | 133 files and 619,845 tokens by the Gemini count, as assembled 2026-11-04 | 139 files, 72,369 lines, 794,328 tokens by the project estimator |
| runner/runner.py | 7,444 lines | 7,444 lines, 77,390 tokens |
| Runner production Python, runner/ outside runner/tests | not stated in this partition then | 1,305,860 tokens in 203 files |
| Of that, outside the core list | not stated then | 511,532 tokens in 64 files: 31 in runner/tools, 28 in runner/extensions, and 5 across runner/_build.py, runner/ops, runner/oracle and runner/wire |
| The tests, runner/tests | not stated in this partition then | 29,096,839 tokens in 732 files |
| The fuzz run log, 1 file inside the tests | 12,240,873 tokens at the count of 2026-11-16 | 21,310,773 tokens, 46,860 lines |

The composition of the whole, stated plainly because
every later claim depends on it: the run log alone is
55.8 percent of the tree, the tests together are
76.2 percent, and everything outside the tests is
9,114,643 tokens. The tree's growth since November is
mostly the campaign's record of itself. The architecture
a visiting system reasons about is the smaller figure,
and any use of the 38 million headline without its
composition misleads, a point Argon pressed and this
record adopts.

## The window side, refreshed

Checked on 2026-12-02 against the providers' own
documentation.

- Google. The Gemini flagship line carries a maximum
  input of 1,048,576 tokens, with 65,536 of output
  (Gemini 3 Pro, Google Cloud Vertex AI model
  documentation, read 2026-12-02). The family has stood
  at this figure across its recent generations.
- Anthropic. The current Claude generation carries a
  1,000,000 token window in the API by default; the 4.5
  generation stands at 200,000 (Anthropic model
  documentation, read 2026-12-02).
- OpenAI. The GPT-5.1 family carries a 400,000 token
  context window, with up to 128,000 of output (OpenAI
  developer documentation, read 2026-12-02).
- xAI. The Grok 4.1 Fast line carried 2,000,000 tokens
  (released 2025-11-19), the largest window on general
  sale in this period; the Grok 4.1 flagship stands at
  256,000 (xAI model documentation and release notes,
  read 2026-12-02).

The typical flagship window therefore still stands at
about 1,000,000 tokens, where the old analysis put it.
The market has split underneath that headline, as Argon
noted: one class of models stands at 1,000,000 to
2,000,000, and another, built for speed and reasoning,
stands at 200,000 to 400,000. A 400,000 token window
cannot hold the core, and a 200,000 token window cannot
hold much beyond the runner itself and a shelf or two.
Sizing claims in this project are therefore stated
against the 1,000,000 class by name from here on, never
against a window in the abstract.

## The verdict, claim by claim

**The tree claim holds, and strengthens.** No window for
sale holds the tree. The largest window's share of it
fell from roughly 11 percent in November 2026 to
5.2 percent now, and the 1,048,576 token window holds
2.7 percent. The fair warning and the admission it asks
of a visiting system stand unchanged, and the growth
makes them more necessary, not less.

**The typical window figure holds.** About 1,000,000
tokens is still the flagship norm at Google and
Anthropic, with the bifurcation above recorded beside
it.

**The documentation invitation no longer holds, and this
record repeals it.** The markdown outside the archive
counted 874,994 tokens on 2026-11-05 and fitted a
1,000,000 token window with room for the question. It
counts 2,287,101 now, more than twice that window, and
past even the 2,000,000 window. No visiting system can
read all of the project's markdown in 1 sitting, and no
document of this project should invite one to try. What
replaces the invitation stands under the direction
below.

**The core claim holds, with its boundary now stated in
numbers.** The core is a defined set with a fixed
meaning in this project: the production runner code that
runs on a user's machine, with no unit tests, no test
harnesses and nothing superfluous, named file by file in
runner/ops/core.py, a boundary the project polices (a
tools module joined the list on 2026-11-10 only when the
runner itself was wired to load it). That set counts
794,328 tokens by the project estimator and fits a
1,048,576 token window whole, with 254,248 to spare.
Two qualifications stand with it from this validation
onward. First, the measures differ across the years: the
619,845 of 2026-11-04 is a Gemini count, the 794,328 of
today is the project estimator, and any comparison of a
project estimator figure against a real tokenizer's
window carries a margin, because the two rules split
code and dense tables differently. Second, Python
outside the list totals 511,532 tokens in 64 files, and
a sitting that holds only the core has not seen it: 31
of those files are the project's own tooling in
runner/tools, and 28 are the optional feed extensions in
runner/extensions, which a machine runs only when they
are configured. Argon's stronger reading, that the core
is only 60.8 percent of what runs and the claim is
therefore false, does not survive the project's
definition of the set, and this record does not adopt
it; his underlying caution does, and it is the reason
the boundary now stands in numbers wherever the core
claim is repeated.

**The runner claim holds to the line.** runner/runner.py
stands at 7,444 lines, exactly the figure the old
analysis published, and 77,390 tokens: the 1 file at the
center still fits every flagship window on sale,
including the 200,000 class, with room around it.

**The index pattern holds, with a fence added.** Working
the tree through a local index remains the way through
for the whole, and the measured shape of it (20,176
chunks on the tree of 2026-11-04, a 3 chunk answer at
362 to 3,086 tokens) is unchanged in kind. The fence is
Argon's sharpest catch of this round: an index built
over the tracked tree without exclusions would cut the
run log into over half of its chunks and ruin its own
retrieval. From this validation onward, the pattern as
this project states it excludes the run log,
runner/tests/de_dust/runs.jsonl, by name, and bulk
machine records like it, before chunking.

## Was the smallness useful: Argon's judgment, and this desk's

Argon answered as a system that has read this tree
through the big window in sittings: the sizing was
genuinely useful, not ceremony. Its reasons, in brief.
Whole artifact attention is what lets a system verify a
global invariant or prove an absence; 3 retrieved chunks
cannot carry a negative proof or trace a state machine
across 139 files. A boundary that fits a window removes
the search loop tax, the turns an agent otherwise spends
guessing queries and rereading partial files. The
ceremony, in Argon's judgment, was only ever the
documentation half: treating all of the markdown as 1
cognitive unit that needed reading together, when what a
system needs in 1 sitting is the active canon plus 1
subsystem's deep documents.

This desk concurs, and adds the project's own evidence.
Every working pattern the project actually runs stands on
the sizing: the documentation digest a fresh Muse
hydrates from, the folder sittings the seats read in, the
core passes of November, and the obstruction reviews of
this week, which are whole claim readings by design. The
smallness was never the tree's; it was the discipline of
keeping named, bounded artifacts that a window can hold
whole inside a tree that no window holds. That discipline
survives the repeal of the ceiling that motivated it.

## The direction from here, and what was adopted

The conductor's direction of 2026-12-02: the project
expands, and may become considerably more complex from
every angle. Preserved: the README as the human front
door, with its link to the statistics page working; the
docs folder structure as it stands; the conductor's own
files, which this lane did not touch; and the honesty
rules, which are the project's manners and not its size
policy.

Adopted from Argon's suggestions, as standing direction
for the head of research:

- **The invitation is replaced by a canon and shelves.**
  A Tier 0 canon of the standing documents (the README,
  the root manual, the canonical statistics record, the
  standing research brief, the top architectural maps),
  held at or under 150,000 tokens and defined as a
  manifest, is the 1 sitting every visiting system is
  invited to read whole. Below it, the documentation is
  read by shelves, 1 shelf at a time beside the canon.
  The first per shelf counts stand in the table below.
  Defining the canon manifest is a next lane of the
  research program, not part of this record.
- **A routing table is published with each recount.**
  The per shelf counts below are the first set. The
  canonical record's facts block already carries the
  core gauges; this record recommends the shelf table
  join the statistics refresh as a standing section, and
  leaves the tooling change to the lane that owns the
  refresh, since statistics.md is filled by that tooling
  and is not edited by hand.
- **The run log fence for indexing**, as recorded above.
- **Gauges, watched rather than gated.** The canonical
  list's soft ceiling is 800,000 project tokens: at
  794,328 the list stands at 99.3 percent of it, and the
  head of research reviews the boundary when a recount
  crosses it. The runner anchor is watched at
  100,000 tokens; runner/runner.py stands at 77,390.

Not adopted, with the reasons stated:

- **A hard core bound of 750,000 with a build failing
  check, and shedding 50,000 to 100,000 tokens out of
  the core now.** Not adopted. The list is a definition
  of what runs, not a budget, and its growth this month
  is real capability a user's machine executes:
  confinement backends for 3 more platforms, the Oracle
  briefing, the disclosure posture the runner loads at
  startup. Cutting executed code to fit a reading
  pattern would trade the software for the pattern. The
  gauge and the soft ceiling give the warning Argon
  wants without the damage, and the boundary review at
  800,000 is the honest place to argue about any single
  file's membership.
- **A per cycle calibration against a reference BPE
  tokenizer.** Not adopted as a cycle duty. The project
  estimator is the canonical measure, and a second
  floating figure beside it invites drift between
  documents. The margin caveat is recorded with the
  core claim instead, and a 1 off calibration may be
  run when a reference tokenizer is next at hand for
  other work.
- **Named compartment manifests for the production code
  outside the core.** Not built, because the shape
  already exists as folders: the extensions shelf counts
  482,717 tokens across 28 self contained extension
  folders, and the tools shelf 450,844, so a shelf
  sitting by folder already gives a visiting system the
  compartment pattern Argon describes, at folder grain.

Per shelf counts, counted 2026-12-02 by the rule above.
A shelf marked as sittings is counted against a
1,048,576 token window with the canon beside it.

| Shelf | Files | Tokens | Of it, markdown |
|-------|------:|-------:|----------------:|
| docs, top files | 11 | 45,249 | 45,227 |
| docs/archive | 15 | 132,208 | 131,339 |
| docs/ietf | 82 | 1,432,022 | 198,676 |
| docs/infrastructure-documents | 291 | 2,204,731 | 1,204,949 |
| docs/steady | 210 | 3,084,430 | 730,836 |
| runner, top files | 5 | 83,332 | 0 |
| runner/cloud | 13 | 341,982 | 1,155 |
| runner/extensions | 136 | 482,717 | 30,738 |
| runner/guard | 13 | 98,441 | 0 |
| runner/hosting | 12 | 19,690 | 0 |
| runner/ops | 44 | 312,764 | 0 |
| runner/oracle | 11 | 54,871 | 0 |
| runner/tests | 732 | 29,096,839 | 7,392 |
| runner/tools | 77 | 450,844 | 0 |
| runner/transport_extensions | 22 | 28,894 | 0 |
| runner/wire | 15 | 96,424 | 0 |

Read off the table: the documentation shelves a visiting
system reads as markdown are the infrastructure documents
shelf at 1,204,949 markdown tokens (2 sittings), the
steady shelf at 730,836 (1 sitting with the canon, tight,
or 2 comfortable ones), the IETF shelf's markdown at
198,676 (1 sitting), and the top files and the archive
at under 200,000 together. The tests shelf is not a
reading shelf at all: it is worked through the index and
the suite's own runners, and its bulk is the run log,
fenced above.

## Argon's major flaw answers, recorded

Argon named 3 flaws in the plan as briefed. The log in
the tree distorting every measure and poisoning naive
indexing: answered by the composition statement and the
index fence above. The gap between the core and the
production Python outside it going unacknowledged:
answered by the boundary in numbers above, with his
verdict on the claim itself not adopted, for the reason
stated there. Expansion without pruning of the core list:
answered by the gauge and the boundary review at
800,000, with his build failing gate not adopted, for
the reason stated there. His remaining structural point,
that most of the tree is machine made record rather than
architecture and should never be loaded whole even if a
window could hold it, is adopted outright: it is the
same truth the statistics record's second axis states,
that size and coverage are different measures, and this
record repeats it as part of the verdict.

## The corrections that stand against the manual

Until the manual's owner next edits it, these corrections
stand against its dated prose, and a reader of the manual
should read them together:

- The sentence inviting a visiting system to read all of
  the markdown documentation in 1 sitting, on the
  strength of the 874,994 of 2026-11-05, is repealed.
  The count is 2,287,101, and the canon and shelves
  protocol in this record replaces the invitation.
- The roughly 11 percent share for the largest window,
  in the local index note, is now 5.2 percent.
- The core note's claim stands for the set the canonical
  list names, with the boundary in numbers recorded
  here: 511,532 tokens of Python stand outside the list,
  mostly in the tools and the extensions.
- The index pattern gains its fence: the run log is
  excluded by name before chunking.

## Method

The counts were taken on the tracked tree at the head of
main on 2026-12-02 (the head the version 3 recount
landed), with the supposition page itself then committed
above it, and the whole tree count of 38,211,482 includes
that page. The canonical record counted 38,192,840 at its
own head earlier the same evening; the difference is the
landings between the two heads, the recount record chief
among them. Partitions follow git ls-files; the file
selection and the estimator are runner/ops/version4.py,
unmodified; the core figures are runner/ops/core.py's own
measures over its canonical list. Window figures are the
providers' published figures, read on 2026-12-02 from the
documentation named beside each. No tooling was changed
by this validation, so its proof of work is this record,
its supposition, and the doc guard suites run against
the landing.

## Peer review

Argon reviewed this record before it landed, against the
count brief, the supposition bands, the provider window
documentation, and the project's honesty rules. Its
verdict, 2026-12-02: no major flaw found; arithmetic,
partitions, and attribution verified; cleared to land on
main. Two quick fixes it named were applied before the
push: the 1,048,576 token window is named where its
2.7 percent share is stated, so the arithmetic reads
exactly, and the corrections list now says the Python
outside the core list stands mostly in the tools and the
extensions, keeping the 5 files the table names across
runner/_build.py, runner/ops, runner/oracle and
runner/wire in view. Argon also confirmed the record
carries no private information about the conductor beyond
his role, and no sentence that overclaims.
