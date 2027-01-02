# The project's statistics 2: the 45.86 million token record (updated 2026-12-08)

This page is the updated companion to
[the project's statistics](statistics.md), which stood
unaltered as the historic record of the project's statistics
and charts as they were recorded through 2026-12-07 when
this companion was written: nothing on that page had been
changed, moved, or archived. That page has since been
refreshed, on 2027-01-02, and stands again as the live
canonical record; this companion keeps the measure of
2026-12-07. This
companion carries the same 11 charts, regenerated on
2026-12-08 against the current count of the tree, with the
notes on each chart updated to the measure of 2026-12-07,
and with the definitions written out in full for a reader
who arrives here first. Two further charts, drawn new for
this update, stand at the bottom of the page. The
synthesis capstone that stands beside this page is
[statistics 4](statistics-4.md).

The project is considering publishing its research, and the
conductor expects a large number of public questions when it
does. This page is written so that those questions can be
answered from the page itself: what each figure means, how
each figure is counted, and how a reader can check every
figure against the artifacts.

## The recorded display line: "45 mil security tokens, 8,000 commits, 1,800,000 lines at 96.3% non-latent code"

The recorded line, in the display form settled for
publication:

45 mil security tokens, 8,000 commits, 1,800,000 lines at 96.3% non-latent code

The display line is an order of magnitude summary banner.
The exact measured integers stand directly beneath it, and
they govern wherever the 2 forms differ:

| Display figure | Exact measured value (2026-12-07) |
|---|---|
| 45 mil security tokens | **45,863,778** tokens |
| 8,000 commits | **7,773** commits |
| 1,800,000 lines | **1,810,283** tracked lines |
| 96.3% non-latent code | **96.31%** non-latent, measured |

How the non-latent figure is referred to, settled by the
conductor: always as the non-latent number itself, to one
decimal place, 96.3%. The measured figure moves as audits
land. The form of the reference does not. The project's
standing rule: figures in this project's documents and
reports are rounded for human readability, and percentages
are given to one decimal place as the number itself.

## What stands behind each figure

- Tokens: 45,863,778, counted over the whole tree by the
  project's own estimator (runner/ops/version4.py). The
  estimator's rule, in full: each maximal run of ASCII
  letters is 1 token, each maximal run of digits is 1 token,
  and each other non-whitespace character is 1 token. It is
  not a BPE tokenizer, and it is not a cryptographic token:
  security token is this record's name for the tree's tokens
  counted by the project's own estimator, so called because
  the tree's tokens all serve its security. The short form
  of the name is sec-tokens. The count is the measure the
  version number's 3rd component carries, in whole millions:
  45. The component holds its figure when a count falls back
  under it: the fold of 2026-11-13 took the count from over
  25 million down to 24,396,328, and the component stayed at
  25 while the count stood under it. Verify the count on any
  checkout: `python3 runner/ops/version4.py measure` prints
  the count and its whole millions.
- Lines: 1,810,283 lines in tracked files at the measured
  head. The display figure, 1,800,000, is that count rounded.
- Commits: 7,773, a full history count at the measured head,
  taken from a complete clone. The display figure, 8,000, is
  that count rounded. The project's local mirrors are shallow
  and cannot count the whole history on their own, so every
  count rests on a complete clone, and the counting layer
  refuses an incomplete history.
- Non-latent: 96.3%, the display form of the measured
  96.31%, from the dormant code audit of 2026-11-16
  ([dormant-code-audit-2026-11-16.md](dormant-code-audit-2026-11-16.md)).
  Total latent code held at 3.69% of the tree, with 3.11% in
  near copies, 0.63% in templated lines (the lines of a
  written out list, equal once the one varying token is
  masked) and 0.02% in exact copies. The 3 category
  percentages are each family's own share of the tree; they
  do not sum to the 3.69% total, because a line marked by 2
  families is counted once in the total. The 96.31% figure
  is the audit's measured tree line share: its denominator
  is all tracked tree lines, the near and templated
  detection runs over the Python files, and exact copies are
  counted over tracked files; it does not by itself measure
  what share of the code is active or useful. The audit
  supersedes the 2026-11-13 audit's figures (96.16%, from
  3.84% total latent); the family by family analysis stands
  in [duplication-audit.md](duplication-audit.md).

The whole tree and the core are 2 different measures, and
this page keeps them separate everywhere. The whole tree
stands at 45,863,778 tokens in 1,810,283 tracked lines. The
core research code and verification harness (794,742
tokens) stands inside it: 139 files, 72,406 lines (65,717
non-blank), 794,742 tokens. Assembled into its single
portable bundle, the core stands at 73,525 lines (66,718
non-blank) and 806,321 tokens, and the bundle as a zip holds
946,531 bytes. The assembly step adds 1,119 lines and
11,579 tokens to the raw core: the packaging that lets the
139 files stand alone as one bundle. The core is 1.7% of
the tree's tokens and 4.0% of its lines.

## The facts, machine-readable

The same figures, in the form the evergreen docs are
generated from. The block is the record of 2026-12-07,
carried here unchanged; the core figures are exported from
runner/ops/core.py, which stays their source of truth.

```json
{
  "as_of": "2026-12-07",
  "commit": "9d0b8aac978d614d9513a925c60a47f0785e1258",
  "counter": "runner/ops/version4.py",
  "tokens": 45863778,
  "lines_tracked": 1810283,
  "commits": 7773,
  "display_commits": 8000,
  "display_lines": 1800000,
  "non_latent_percent": 96.31,
  "latent_near_percent": 3.11,
  "latent_exact_percent": 0.02,
  "audit_date": "2026-11-16",
  "core_files": 139,
  "core_lines": 72406,
  "core_lines_nonblank": 65717,
  "core_tokens": 794742,
  "core_assembled_lines": 73525,
  "core_assembled_nonblank": 66718,
  "core_assembled_zip_bytes": 946531,
  "core_assembled_tokens": 806321
}
```

A fresh recount of the tree reads 45,863,780, which is 2
tokens above the recorded 45,863,778. The difference is the
self reference cost of the record itself: a release records
its measure before its own last edits, and writing the
8 digit figure into the tracked tree changes the tree's own
count by 2 tokens. The 2 token difference is documented and
deliberately left alone, rather than chased in a loop of
commits each moving the count it records.

## The measure on 2 axes: size, and coverage

The headline at the top of this record is the size axis.
It counts the tree: 45,863,778 tokens in 1,810,283 lines of
tracked files, and its denominator is the tree itself. A
size says how much stands here. It does not say how much of
what stands here is covered: how many of the project's
claims carry evidence, and of what kind. The record
therefore keeps a second axis beside the first. The 2 axes
are never added, divided, or read as one another, and the
token count is not a coverage denominator: a campaign run
adds tokens whether or not it adds a witness, and an
obligation can close without adding a line.

The coverage axis, in the bindings registry's count of
2026-11-20 and the curve's reading of 2026-11-19, each
figure under its own date and never blended with the
headline above:

| Coverage measure | Stands at | Counted |
|---|---|---|
| Stated properties in the registry | 13, P1 to P13 | 2026-11-20 |
| Of them, carrying a model in the registry | 12; P9 carries none named | 2026-11-20 |
| Conformance suites named across the properties | 15 | 2026-11-20 |
| Constraints tied to properties, code, pins and fuzz data | 31 | 2026-11-20 |
| Fuzz targets pressing on the readers' contracts | 31 | 2026-11-20 |
| Inputs tried against those contracts | 651,086,719, over 35,270 grow runs | 2026-11-20 |
| Targets bound to at least 1 constraint | 18 of the 31 | 2026-11-20 |
| Inputs tried by the bound targets | 208,556,359 | 2026-11-20 |
| The modeled gap of the closing lines below | 3,393,230 | at the count of 2026-11-19 |

The shape of the coverage axis is a squeeze. For 1 frozen
scope (the same observation alphabet, the same build, the
same configuration, the same environments), 3 sets stand in
a row. The witnessed behaviors: each 1 with a checked
existence witness behind it, a validated trace. The real
behaviors: what the runner in that scope actually does. The
permitted behaviors: what a sound abstraction of the runner
still allows. The witnessed stand inside the real, and the
real inside the permitted. Where the witnessed and the
permitted meet, the scope's behavior set is characterized
exactly, and the gap between them, counted in unique
obligation or behavior ids, is the coverage axis's own
measure of what remains open. A claim's evidence is read
against its own denominator in this shape, never against
the size of the tree.

## Verifying these figures against the artifacts

A reader with a checkout verifies locally first: re-measure
the tree in front of them with
`python3 runner/ops/version4.py measure` and run its tests;
a release describes the commit it was cut from, not a
working tree. The core figures are exported from
runner/ops/core.py, and the assembled core's zip can be
weighed directly against the 946,531 bytes recorded above.

A reader who wants to check the figures against the
artifacts themselves, rather than against another document,
goes to the published release: the latest release stands at
https://github.com/Pigeon-Home/homing-pigeon/releases/latest
and carries the wheel, the source distribution, the platform
archives, the project snapshot of the whole tree (its
PROJECT-SNAPSHOT.md indexes every file at the exact commit,
and its CI-SNAPSHOT.json states the facts of the producing
build), and SHA384SUMS, against which any downloaded
artifact can be checked. The release also carries a build
provenance attestation tying the set to this repository's
own workflow; `gh attestation verify <file> --repo Pigeon-Home/homing-pigeon`
checks it.

## Why this record stands in the repository

The historic page stands as it was written because its
snapshots are dated readings: each one records what the
measure stood at on its day, under the rules read on that
day, and rewriting a past reading would destroy the record
it is part of. The charts on that page therefore still show
the counts of their own dates. This companion exists so the
historic page never has to change: the same charts stand
here regenerated against the count of 2026-12-07, the
definitions a new reader needs stand written out in full,
and the questions a public reader is expected to ask stand
answered at the close. Work lives in the repository, where
it is visible, reviewable, and carried by the next release
cut; a lane outside the repo can die unseen.

## The growth of the measure: snapshots one through three (2026-11-08, 2026-11-15, 2026-11-16)

The first snapshot counted the tagged trees of the first 3
and a half weeks: 447,477 tokens at the first release on
2026-10-15, then 1,615,732, 5,548,576, 10,334,821,
17,948,976, and 20,251,953 at the count of 2026-11-08. The
regenerated chart keeps its window on those weeks and
indexes the current count in the margin, so the early curve
keeps its shape.

![Security tokens in the tree, 15 October to 8 November 2026, with the current count indexed at the right](../../../assets/statistics-2/token-count-4-weeks.svg)

The second snapshot added 1 week: the count of 2026-11-15
stood at 26,451,259. The regenerated chart divides the area
at 2026-11-08, so the first snapshot's band and the second
snapshot's increment read as 2 parts, and carries the
current count as a badge.

![Security tokens in the tree, 15 October to 15 November 2026](../../../assets/statistics-2/token-count-rate-of-change.svg)

The third snapshot, of 2026-11-16, drew 2 lines forward
from the count of 2026-11-15: a straight trend at about
0.84 million a day, reaching 51.6 million at 2026-12-15,
and an asymptotic curve reaching 35.8 million toward a
ceiling of 38 million. Neither line was a forecast; each
was a rule read off the counts. The regenerated chart keeps
both lines and plots the counts that actually followed,
reading by reading, against them: the tree passed both
lines and stood at 45,863,778 on 2026-12-07.

![Security tokens in the tree: measured, projected, then measured again](../../../assets/statistics-2/token-count-rule-projection.svg)

## What the measure is made of: a fourth snapshot as of 2026-11-16

The fourth snapshot split the measure into its 2 parts: 1
fuzz run log (runner/tests/de_dust/runs.jsonl, 1 file), and
everything else. At the count of 2026-11-16 the log held
12,240,873 tokens, 45.7% of the measure, and everything
else held 14,553,080. The split at the measure of
2026-12-07, counted by the same rule over the 1 file with
everything else as the difference, stands at 27,868,621
tokens in the log (60.8%) and 17,995,157 in everything else
(39.2%). The core stands inside everything else: it is not
a third part, and the regenerated chart draws it as a slice
nested at the base of everything else, never as a bar of
its own.

![What the security token count is made of, with the state of 2026-12-07 at the right](../../../assets/statistics-2/token-count-composition.svg)

## The measure against its lines: a fifth snapshot as of 2026-11-19

The fifth snapshot read a rule off the counts: in each 7
days the tree adds less than in the 7 days before, the adds
falling by 0.61 a week from the largest 7 days. The limits
that follow from the rule, read at the count of 2026-11-19:
everything else toward 17.6 million, the fuzz run log
toward 28.4 million, and the whole tree toward 46.0
million. The counts that followed ran close under the whole
tree limit: at the measure of 2026-12-07 the tree stands at
45,863,778, which is 99.7% of the 46.0 million limit and
136,222 tokens below it. Everything else, at 17,995,157,
stands above its own 17.6 million line of this reading; the
later reading of 2026-11-24, in the twelfth section below,
carries its limit at 17,943,534.

![Security tokens in the tree, against the limit of 46.0 million](../../../assets/statistics-2/token-count-limit-46m.svg)

![What the security token count is made of, at 2026-11-19, with the state of 2026-12-07 posted at the right](../../../assets/statistics-2/token-count-split-2026-11-19.svg)

![The 2 parts of the security token count, each against its limit, reading of 2026-11-19](../../../assets/statistics-2/token-count-two-limits.svg)

## The closing lines, with their conditions stated, and what a fold must keep

The closing lines are a reading of 2026-11-20, drawn again
on 2026-11-25 against the counts of 2026-11-24. A ceiling
for the fuzz run log at 21.0 million closes onto the line
of everything else at 17.9 million, the gap between them
closing by at least 0.39 of itself a week. The gap stood at
3,056,466 at the count of 2026-11-24, and on the slowest
allowed reading it stands at 1 in week 29 and at 0 in week
30. Where the 2 lines meet, both parts stand at 17,943,534
and the whole tree stands at 35,887,068, twice the meeting
point, stated on the chart in round form as 35.9 million.

The lines are managed budget envelopes under a lossless
folding policy for the run log, not a forecast of the
tree's growth, and their conditions stand stated: a cap
does not force arrival, and closure needs the minimum
progress rule, progress of at least 39 hundredths of the
gap and at most the whole gap in a week; and 2 lines pin a
quantity only when they bound the same quantity, so a whole
tree of 35.9 million at the meeting follows only if the
actual component counts meet there too. The current tree
stands unfolded at 45,863,778: the fold has not begun. A
fold, when it comes, must keep the finding records, the
unique obligation witnesses, the scope, the counts, and
references to the raw records where replay or independent
audit requires them. The log itself shows why a fold is
possible at all: read closely, most of its tokens are lines
that say nothing new was found, and folded to 1 line of
sums per target and day with 1 hash it would hold 677,562
tokens.

![2 lines that close, with the current unfolded count stated](../../../assets/statistics-2/token-count-closing-lines.svg)

## The 2 lines read again: snapshots six through fifteen (2026-11-24 to 2026-12-05), and where the project stands

The sixth snapshot, of 2026-11-24, read the rule again at
that day's counts: everything else toward a limit of
17,943,534, which stands as the standing limit through
every later snapshot, and the run log toward 27,547,009,
the 2 limits together at 45.4 million in round form. The
snapshots that followed were recounts against those lines:
38,207,078 on 2026-12-02, 38,267,608 on 2026-12-03,
38,566,200 on 2026-12-04, and 6 recounts on 2026-12-05
ending at 44,180,424, the finish count on which the lock is
claimed. The regenerated chart extends the 2 lines with the
readings that followed them: the measure of 2026-12-07,
45,863,778, stands above the combined limit of this reading
and inside the 46.0 million limit of 2026-11-19.

![The 2 parts of the security token count, each against its limit, reading of 2026-11-24, with the counts that followed](../../../assets/statistics-2/token-count-snapshots-6-to-15.svg)

The chart of 2026-12-01 carried the same 2 lines to the
README, with the conductor's estimate on its face that
version 3 stood roughly 80% done. That estimate is the
conductor's reading of 2026-12-01, an engineering milestone
estimate for the version 3 build pipeline, and it is kept
on the regenerated chart as it stood, date stamped, beside
the banner of the current count. It is a different thing
from the counter: runner/ops/version4.py is the counting
tool, and its version's 3rd component carries the whole
millions of the tree's tokens.

![The 2 parts of the security token count, each against its limit: the chart that stood on the README](../../../assets/statistics-2/token-count-two-limits-readme-2026-12-01.svg)

The same chart as a picture file, at the size the README
carries:

![The 2 parts of the security token count, each against its limit: the chart that stood on the README, picture form](../../../assets/statistics-2/token-count-two-limits-readme-2026-12-01.png)

Where the project stands: the tree grew from 447,477
tokens at the first release on 2026-10-15 to 45,863,778 at
the measure of 2026-12-07, and the commit count grew with
it to 7,773. The account the work stands under opened on
Sunday 2026-10-11; the measure of 2026-12-07 stands 57 days
later, 8 weeks and 1 day, with the count 136,222 tokens
under the 46.0 million limit the rule of 2026-11-19 drew,
and the fold of the closing lines not yet begun.

## The charts of 2026-11-23: trajectories, and the (c, d) plane

The charts of 2026-11-23 stand under 1 set of reading
rules, which this page repeats because every chart in this
section is read by them. Solid marks are measured or
proved. Dashed marks are a stipulated rule, a
counterfactual, or a schematic possible behavior, labeled
as which. Dotted marks are conditional under a named
premise stated in the label. Finite checks are drawn as
points with their counts. No chart is a forecast. The whole
tree stood at 34,415,959 tokens at the count of 2026-11-23,
and the line of 38 million, the project's token goal as the
conductor raised it on 2026-11-16, stands approached and
never crossed on both charts of that day.

### Trajectories

The trajectories chart follows the running maximum of the
witness size the search has to cover as the input size
grows, against the fixed bound the theory allows, with the
hinge where the 2 readings of the bound meet and the panel
that reads the same quantities in the theory's own terms.
Its full treatment stands in
[the historic record](statistics.md), beside the chart
itself; this companion does not redraw it, because its
subject is the theory's quantities rather than the tree's
count, and the count it was drawn against stands stated
above.

### The (c, d) plane

The machine A(c, d) enumerates every U program of length at
most c log2(n + 2), runs each on the formula for at most
(n + 2)^d steps, and verifies any satisfying assignment
produced. P = NP if and only if some fixed c and d exist
for which A(c, d) finds a witness for every satisfiable
formula. The finder CounterexampleFinder(c, d) returns a
satisfiable formula defeating A(c, d) whenever 1 exists. A
defeat at (c, d) defeats every pair to its lower left, and a
corpus pass clears every pair to its upper right, for that
corpus; the pairs (k, k) are cofinal, so the diagonal
carries the whole question.

No pair has been checked against the general machine; every
point on the plane stands open. The chart draws 1 schematic
hypothetical point, labeled so. The day's real checks stand
in an evidence panel off the plane, as counts: the worked
example's 800 fixed seed tree instances with 53,272
assignments scored against brute force, and the corpus
counts of the coverage axis above. They color no pair. The
evidence off the plane is the project's finite checking
record: witnesses found, assignments scored, inputs tried.
The token volume of the repository is an engineering and
audit workload metric; it is not part of the formal
mathematical deduction, and it appears in the panel only as
the stamp of the current count, so a reader can tie the
chart to the measure of its day.

![The (c, d) plane: one machine, and the pairs that defeat it](../../../assets/statistics-2/c-d-plane.svg)

### The third chart, in brief

The third chart of 2026-11-23 draws the squeeze of the
coverage axis: the witnessed behaviors, the real behaviors,
and the permitted behaviors of 1 frozen scope, in a row,
with the gap between the witnessed and the permitted
counted in unique obligation or behavior ids. It is the
second axis of this record drawn as a picture, and it is
governed by the same rule as the axis itself: it is never
added to, divided by, or read as the size of the tree.

### Sources

The theory the charts of this section rest on stands in:
Kabanets and Kolokolova, ECCC TR25-089, revision 1 of 13
March 2026, STOC 2026; Goldberg, Hu, Lu, Lyu and Oliveira,
ECCC TR26-290, 14 October 2026; and Hu, Manor and Oliveira,
ECCC TR26-021, 16 February 2026. What each source was
checked for, and what was not checked, stands recorded in
the historic record and in the project's research log.

## Questions from a first-time reader

**Does the project claim that 45.8 million tokens or 1.8 million lines of code constitute evidence for P versus NP?**

No. Evaluators need only inspect the 794,742-token core
(`72,406` lines across `139` files), which contains the
active research code, candidate constructions, and
verification harnesses; the remaining 45.07 million tokens
represent the empirical search logs and testing history
surrounding that core. The whole tree measure records the
empirical work accumulated while stress testing the
constructions. Repository token volume is an engineering
and audit workload metric, not a step in any deduction,
and this page claims no completed proof of P versus NP
anywhere.

**How much of the 45.8 million tokens is a single fuzz log, and how much is the rest of the tree?**

Measured on 2026-12-08 by the counter's own rule over the
1 file, the fuzz run log (runner/tests/de_dust/runs.jsonl)
holds 27,868,621 tokens, 60.8% of the tree, in 60,877
lines. Everything else holds 17,995,157 tokens, 39.2% of
the tree, in 1,749,406 lines, and the core of 794,742
tokens stands inside everything else. The split is drawn
in the fourth and fifth snapshots above and read against
its limits in the snapshots that follow them. The log's
lines are far denser than the rest of the tree: 457.8
tokens a line, against 10.3 tokens a line for everything
else and 11.0 for the core. The last chart on this page
draws that difference directly.

**Why do the non-latent and latent percentages add up to more than 100%?**

They do not, once the counting rule is stated. The audit
of 2026-11-16 measured 96.31% of the tree's lines as
non-latent, so the latent total is 3.69%. The 3 latent
families are each measured on their own: near copies at
3.11%, templated lines at 0.63%, and exact copies at
0.02%, and the 3 shares sum to 3.76%. A line marked by 2
families is counted once in the total, so the overlap
between the families is the difference, 0.07% of the
tree's lines, about 1,267 lines of 1,810,283. The 3
detectors are nearly orthogonal: they almost never fire on
the same line.

**Why does a fresh run of the counter print 45,863,780 instead of the recorded 45,863,778?**

Because the record is part of the tree it records. A
release records its measure before its own last edits, and
writing the updated figure into the tracked documentation
changes the tree's count by 2 tokens. The difference is
the self reference cost of the record, documented in the
facts section above and deliberately left alone, rather
than chased in a loop of commits each moving the count it
records.

**How can a reader reproduce these figures from a clean checkout?**

Run `python3 runner/ops/version4.py measure` at the
checkout's head: it prints the tree's token count and its
whole millions, the 45 of the recorded figure. The commit
count of 7,773 is a full history count and needs a complete
clone. The core figures are exported from
runner/ops/core.py, and the assembled core's zip weighs
946,531 bytes, which any reader can check with a file
listing. The audit percentages are the dormant code audit
of 2026-11-16, linked from the definitions section above.

## Two new charts drawn for this update

The 2 charts below were drawn new for this update, at the
reviewer's suggestion, each taking 1 of the historic charts
apart and drawing what the flat form hides. The first takes
the composition of the fourth snapshot and separates the 2
quantities a stacked area multiplies together: how many
lines each part holds, and how many tokens each line
carries. The second takes the 2 limits and the closing
lines out of time altogether and plots the parts against
each other, so every model on this page lands on 1 plane.

![Repository architecture: line share by token density](../../../assets/statistics-2/token-count-scale-and-density.svg)

**Figure 12 (a new take on the composition):** A 2
dimensional density decomposition of the 45,863,778 token
tree across 1,810,283 tracked lines, measured 2026-12-08.
Horizontal width measures share of tracked lines; vertical
height measures token density per line; rectangular area
equals total tokens, width by height. Separating density
from line count shows what the stacked area cannot: the
139 file core (10.98 tokens a line, 794,742 tokens) and
everything else outside it (10.26 tokens a line) are built
at the same density, and the tree's height lives in 1 file,
the fuzz run log, whose 60,877 lines are 3.4% of the tree's
lines and carry 27,868,621 tokens, 60.8% of its volume, at
457.8 tokens a line. The magnification at the right shows
that assembling the core adds only 1,119 lines and 11,579
tokens (1.5%) and compresses to 946,531 zip bytes, 1.17
bytes per token.

![Phase space portrait: everything else against 1 fuzz run log](../../../assets/statistics-2/token-count-phase-space-convergence.svg)

**Figure 13 (a new take on the limits and the closing
lines):** The project's growth and convergence models
plotted in 2 component phase space, X as everything else
and Y as 1 fuzz run log, with time removed as an axis. In
this plane, any whole tree ceiling (X + Y = C) forms a
diagonal isocline, and the closing lines equilibrium (Y =
X, gap 0) forms the parity diagonal. The empirical
trajectory from 2026-10-15 through snapshots six to
fifteen (2026-11-24 to 2026-12-05) shows everything else
arresting against its line at about 17.9 million while the
log climbs along that boundary, reaching 45,863,778 on
2026-12-07 (week 7 + 4 days, day 53), 136,222 tokens (0.3%)
below the 46.0 million isocline. The closing lines vector,
a gap of 3,056,466 folding to 0 by week 30 at the latest,
maps as a descent along X = 17.9 million down to the parity
intersection at 35.9 million. The fold has not begun; the
trajectory still runs upward along the wall.
