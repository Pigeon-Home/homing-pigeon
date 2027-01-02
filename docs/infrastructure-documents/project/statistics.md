# The project's statistics: the 61-million-token measure

Dated 2027-01-02. Measured on main at commit
cab70450e0593233f760d592281003c6f7a6fe6c, the head this
refresh was measured on.

The synthesis capstone that stands beside this page and
the other statistics pages is
[statistics 4](statistics-4.md).

A companion page,
[statistics 2](statistics-2.md), carries the same charts
regenerated against the count of 2026-12-07, with the
definitions written out in full. This page is the live
canonical record, refreshed at each fresh measure; the
companion pages keep their own dated measures.

The recorded line, in the display form settled for publication:

61 mil security tokens, 8,000 commits, 1,600,000 lines at 97.0% non-latent code

How the non-latent figure is referred to, settled by the conductor: always as the non-latent number itself, to one decimal place, 97.0%. The measured figure moves as audits land. The form of the reference does not.
The project's standing rule, settled the same evening: figures in this project's documents and reports are rounded for human readability.

The growth behind this measure is accounted for. A bank rolled the odometer, not a code overhaul: Germany bank 96's 1,038 banked runs carried the tree from 61,830,840 to 62,368,755 tokens and rolled the series from 61 to 62, and the code change riding in this cut is the night's documentation and audit work. The earlier growth stands as recorded: of the 1,466,518 tokens added since 4.1.50.2, 1,459,849 stand in the Germany bank 83 test corpus in runner/tests/de_dust/ (1,436,377 of them in runs.jsonl alone), tracked test data counted at full weight under the settled whole-tree measure.

## What stands behind each figure

- Tokens: <!--hp-fig:tokens_exact-->61,830,840<!--/hp-fig-->, counted over the whole tree by the
  project's own estimator (runner/ops/version4.py). It is the
  measure the version number's 3rd component carries, in whole
  millions: <!--hp-fig:tokens_millions-->61<!--/hp-fig-->. The component holds its figure when a count
  falls back under it: the fold of 2026-11-13 (Q172) took the
  count from over 25 million down to 24,396,328, and the
  component stayed at 25 while the count stood under it.
  Display form: <!--hp-fig:tokens_millions-->61<!--/hp-fig--> mil security tokens. Here security
  tokens is this record's name for the tree's tokens counted
  by the project's own estimator, so called because the tree's
  tokens all serve its security. The short form of the name
  is sec-tokens. Verify it on any checkout:
  `python3 runner/ops/version4.py measure` prints the count and
  its whole millions.
- Lines: <!--hp-fig:lines_tracked-->1,635,433<!--/hp-fig--> lines in tracked text files at the measured
  head. A file counts as text under the same binary test the token count uses, a line ends at the
  newline byte, and a final line with no trailing newline still counts. The display figure,
  <!--hp-fig:display_lines-->1,600,000<!--/hp-fig-->, is that count rounded.
- Commits: the display figure, <!--hp-fig:display_commits-->8,000<!--/hp-fig-->, is rounded from a
  full-history count at the measured head, taken from a
  complete clone, which counts <!--hp-fig:commits-->8,240<!--/hp-fig-->. The project's local
  mirrors are shallow (the hook mirror reached 171 commits
  at the 3.16.25.27 head) and cannot count the whole
  history on their own, so every count rests on a complete
  clone. The refresh tool enforces that (Q193): the
  3.16.25.27 refresh ran in a shallow clone and published
  its reachable count, 170, at display 0; the counting
  layer has refused an incomplete history ever since, and
  5,874 was the first count the fixed tool measured.
- Non-latent: 97.0%, the display form of the measured 96.95%, from the fresh dormant-code audit
  of 2027-01-02 (runner/tools/duplication_audit.py, run on
  main at the 4.1.61.1 head, on 2027-01-02):
  total latent code held at 3.05% of the tree, with 2.58% in
  near copies, 0.51% in templated lines (the lines of a
  written-out list, equal once the one varying token is
  masked) and 0.02% in exact copies. The 3 category
  percentages are each family's own share of the tree; they
  do not sum to the 3.05% total, because a line marked by 2
  families is counted once in the total. The 96.95% figure
  is this audit's measured tree-line share: its denominator
  is all tracked tree lines, the near and templated
  detection runs over the Python files, and exact copies
  are counted over tracked files; it does not by itself
  measure what share of the code is active or useful.
  Beside it the record carries the audit's second figure
  from this audit on, the Python-only share (the
  conductor's word, 2027-01-02: the 2 figures stand side
  by side): latent code at 11.94% of the Python lines,
  88.06% of them non-latent, its latent lines split
  50,224 in the tests and 6,360 in production. The
  tree-wide figure's denominator is every tracked line,
  the data banks included, while the marks land only in
  the Python; the Python-only figure is the same measure
  taken over the Python lines alone, and neither figure
  is read as the other. The 5% line the project holds
  itself to is read against the tree-wide figure, as it
  always has been, and it warns only; it is never read
  against the Python-only figure. The Python-only figure
  stands beside it as the sharper watch on the code
  itself: the data banks' lines cannot carry a
  duplication mark — the fuzzing run bank alone is
  76.5% of the tree's tokens — so the tree-wide share
  is diluted by lines no audit of this kind could ever
  mark, and the code's own share is the Python-only one.
  For the production half of that figure the record
  keeps a baseline (settled 2027-01-02): production
  latent lines stood at 6,360 at this audit, 5.19% of
  the 122,634 production Python lines, and that count
  is the baseline. The warn line for the production
  figure stands at 12,720 lines, twice the baseline,
  and it warns only, the same posture as the tree-wide
  5% line: never a bar to shipping. The baseline is
  re-set only by a fresh audit whose figures are
  recorded in this record; between audits a fresh tree
  measure carries it forward unchanged, as it carries
  the audit's percentages. The audit supersedes
  the 2026-11-16 audit's figures (96.31%, from 3.69%
  total latent), whose record stands in
  [dormant-code-audit-2026-11-16.md](dormant-code-audit-2026-11-16.md); the
  family-by-family analysis stands
  in [duplication-audit.md](duplication-audit.md).

The figures in the first 3 entries stand in marked slots,
filled from the facts below at every fresh measure, so the
list is always the measure the header names. The audit's
percentages are set by hand, at each audit.

## The facts, machine-readable

The same figures, in the form the evergreen docs are
generated from. The marked figure slots in this record's own
list above, in AGENTS.md, PROTOCOL.md and
docs/steady/fuzzing.md are filled from this block by
runner/tools/refresh_figures.py, and the guard test
holds them to it; the block is rewritten at each fresh
measure (see the release procedure in the use runbook), with
the core figures exported from runner/ops/core.py, which
stays their source of truth.

```json
{
  "as_of": "2027-01-02",
  "commit": "cab70450e0593233f760d592281003c6f7a6fe6c",
  "counter": "runner/ops/version4.py",
  "tokens": 61830840,
  "lines_tracked": 1635433,
  "commits": 8240,
  "display_commits": 8000,
  "display_lines": 1600000,
  "non_latent_percent": 96.95,
  "latent_near_percent": 2.58,
  "latent_exact_percent": 0.02,
  "python_non_latent_percent": 88.06,
  "python_latent_percent": 11.94,
  "python_latent_production_percent": 5.19,
  "production_latent_baseline_lines": 6360,
  "production_latent_warn_lines": 12720,
  "audit_date": "2027-01-02",
  "core_files": 139,
  "core_lines": 72675,
  "core_lines_nonblank": 65963,
  "core_tokens": 797386,
  "core_assembled_lines": 73794,
  "core_assembled_nonblank": 66964,
  "core_assembled_zip_bytes": 949581,
  "core_assembled_tokens": 808965
}
```

## The measure on 2 axes: size, and coverage

The headline at the top of this record is the size axis.
It counts the tree: <!--hp-fig:tokens_exact-->61,830,840<!--/hp-fig--> tokens in
<!--hp-fig:lines_tracked-->1,635,433<!--/hp-fig--> lines of tracked files, and its
denominator is the tree itself. A size says how much
stands here. It does not say how much of what stands here
is covered: how many of the project's claims carry
evidence, and of what kind. The record therefore keeps a
second axis beside the first. The 2 axes are never added,
divided, or read as one another, and the token count is
not a coverage denominator: a campaign run adds tokens
whether or not it adds a witness, and an obligation can
close without adding a line.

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

The registry itself, with each property's model, suites
and ties, stands in
[the bindings record](../proofs/v4-bindings.md); the gap's
reading stands in the fifth snapshot below and in
[the curve's page](../proofs/v4-the-curve.md).

The shape of the coverage axis is a squeeze, the same
shape the closing lines below draw on the size axis. For
1 frozen scope (the same observation alphabet, the same
build, the same configuration, the same environments), 3
sets stand in a row. The witnessed behaviors: each 1 with
a checked existence witness behind it, a validated trace.
The real behaviors: what the runner in that scope actually
does. The permitted behaviors: what a sound abstraction
of the runner still allows. The witnessed stand inside
the real, and the real inside the permitted. Where the
witnessed and the permitted meet, the scope's behavior
set is characterized exactly, and the gap between them,
counted in unique obligation or behavior ids, is the
coverage axis's own measure of what remains open. Most
claims need less than the meeting: if every permitted
behavior satisfies a safety property, the property holds
of the real behaviors already, however far the witnessed
still stand from the permitted. A claim's evidence is
read against its own denominator in this shape, never
against the size of the tree.

## Verifying these figures against the artifacts

This record is the canonical source for the tree's figures:
every other mention of them in the project's documentation
states the figure with its date and points back here. A reader
with a checkout verifies locally first: re-measure the tree
in front of them with the version4.py command above and run
its tests; a release describes the commit it was cut from,
not a working tree. A reader who wants to check the figures
against the artifacts themselves,
rather than against another document, goes to the published
release: the latest release stands at
https://github.com/Pigeon-Home/homing-pigeon/releases/latest
and carries the wheel, the source distribution, the platform
archives, the project snapshot of the whole tree (its
PROJECT-SNAPSHOT.md indexes every file at the exact commit, and
its CI-SNAPSHOT.json states the facts of the producing build),
and SHA384SUMS, against which any downloaded artifact can be
checked. The release also carries a build-provenance
attestation tying the set to this repository's own workflow;
`gh attestation verify <file> --repo Pigeon-Home/homing-pigeon`
checks it. The snapshot is the tree a visiting system can read
the test suite from when it cannot run the suite itself.

## Why this record stands in the repository

These figures were first assembled in a working lane, off the
repository, and the lane died before the figures landed anywhere
a reader could find them. The project's standing rule is that
work lives in the repository, where it is visible, reviewable,
and carried by the next release cut; a lane outside the repo can
die unseen. The figures therefore stand here, with their measured
basis beside the display line, and the release that publishes
them states this record as its reason.

## The growth of the measure: a snapshot as of 2026-11-08

A dated record, kept for the shape of the growth rather than as
a current figure: the figures at the top of this record are the
current ones, with their own date and measured basis. The 6
points below are evenly spaced across the project's first 24
days, from its first release to the measure of 2026-11-08.
The chart, like the 2 that follow it in this record, was
redrawn later in the look of the project's diagrams, on an
axis that spaces the dates by their days. Every point on it
is a count, and every circle is closed.

![Security tokens in the tree, 15 October to 8 November 2026](../../../assets/security-tokens-growth-2026-11-08.svg)

| Date | Release | Lines in the tagged tree | Security tokens | Basis |
|------|---------|--------------------------|-----------------|-------|
| 2026-10-15 | v3.7.2 | 41,632 | 447,477 | counted from the tagged tree |
| 2026-10-20 | v3.11.30 | 144,993 | 1,615,732 | counted from the tagged tree |
| 2026-10-25 | v3.12.78 | 378,222 | 5,548,576 | counted from the tagged tree |
| 2026-10-30 | v3.14.42 | 727,924 | 10,334,821 | counted from the tagged tree |
| 2026-11-04 | v3.15.17.156 | 1,127,754 | 17,948,976 | counted from the tagged tree |
| 2026-11-08 | commit d1b8e8a229 | 1,218,733 | 20,251,953 | counted from that commit's tree |

How the points were derived. Each point is taken from that
day's last release tag, and the lines are the line count of the
tagged tree. Every token figure is a count: the tree at the tag
or commit named, checked out and counted by the estimator as it
stands today, the method the fourth snapshot below states in
full. The series was not all counts when it was first recorded.
The token measure was not recorded on the early tags, so the
first 4 points were implied from the lines at about 15.1 tokens
a line (about 0.6M, 2.2M, 5.7M and 11.0M) and drawn as open
circles. The 2026-11-04 point was the version's 3rd component,
17M, and the 2026-11-08 point was the count recorded that day,
20,163,806. At the owner's word the counts took their places on
2026-11-17. The shape is plain: the tree more than tripled in
each of its first 2 steps of 5 days, nearly doubled in each of
the next 2, and added more tokens in each of those 4 steps than
in the one before.

## The growth of the measure, continued: a second snapshot as of 2026-11-15

This second view of the same series keeps the 6 points of the
snapshot above and carries the series a week further, to
2026-11-15, on 2 more. Every point in the series is a count
of the tree at the release named, as in the snapshot above.

![Security tokens in the tree, 15 October to 15 November 2026](../../../assets/security-tokens-growth-2026-11-15.svg)

| Date | Release | Lines in the tagged tree | Security tokens | Basis |
|------|---------|--------------------------|-----------------|-------|
| 2026-10-15 | v3.7.2 | 41,632 | 447,477 | counted from the tagged tree |
| 2026-10-20 | v3.11.30 | 144,993 | 1,615,732 | counted from the tagged tree |
| 2026-10-25 | v3.12.78 | 378,222 | 5,548,576 | counted from the tagged tree |
| 2026-10-30 | v3.14.42 | 727,924 | 10,334,821 | counted from the tagged tree |
| 2026-11-04 | v3.15.17.156 | 1,127,754 | 17,948,976 | counted from the tagged tree |
| 2026-11-08 | commit d1b8e8a229 | 1,218,733 | 20,251,953 | counted from that commit's tree |
| 2026-11-13 | v3.16.25.1 | 1,497,490 | 25,004,718 | counted from the tagged tree |
| 2026-11-15 | v3.16.26.29 | 1,477,466 | 26,451,259 | counted from the tagged tree |

How the points were derived. The first 6 points are carried
over from the snapshot above, derivation and all. The 2 new
points are counts of the tagged trees too, and each stands
beside the figure its release recorded in its own statistics:
25,004,714 at v3.16.25.1, the measure that first crossed 25
million, where the tagged tree counts 25,004,718, and
26,451,259 at v3.16.26.29, the same to the token. A release
records its measure before its own last edits, so a tagged
tree can stand a few tokens off its own record. The tagged
tree's line count, from the release's own record, stands
beside each figure.

## The growth of the measure, projected: a third snapshot as of 2026-11-16

The second snapshot above ends where the counts end, at
2026-11-15. This third view keeps its 8 points and draws
the 2 lines a reader draws next,
from the last count forward to 2026-12-15: the straight
trend of the 31 days extended unchanged, and an asymptotic
curve that bends toward a ceiling. Everything to the right
of the 2026-11-15 divider is a model, not a measurement;
the chart says so on its face, and the figures below are
the model's, stated so they can be checked against it.

![Security tokens in the tree, 15 October to 15 December 2026: measured to 15 November, then projected](../../../assets/security-tokens-growth-2026-11-16.svg)

The counted part of the view is the month the second
snapshot records: from 447,477 tokens at the first release
to 26,451,259 at the count of 2026-11-15, 26.0 million
added in 31 days, a 59-fold rise over the starting figure.
The projected part is 2 lines from that last count:

| Line | Form | At 2026-12-15 |
|------|------|---------------|
| Straight trend | the endpoints' slope, about 0.84 million a day, extended unchanged | 51.6M |
| Asymptotic curve | an exponential approach to a ceiling of 38M, from the 2026-11-15 count | 35.8M |
| Ceiling | the asymptote itself | 38M: approached, never crossed |

How the lines were drawn. The straight trend is the slope
the 2 endpoints fix, (26.45 − 0.45) over 31 days, about
0.84 million a day, carried forward unchanged; on that
slope the line passes 38 million in late November without
slowing. The asymptotic curve starts at the same last
count and closes the gap to the ceiling exponentially,
the remaining gap shrinking by a factor of e^(−0.055) each
day, so the rise eases as the curve nears 38 million and
stands 2.2 million short of it at 2026-12-15. Neither line
is a forecast: the first states what the month's pace
would do if nothing changed, the second what growth looks
like when a limit is doing the shaping. Which shape the
real series takes is a question the coming counts answer.

The ceiling is not an arbitrary round number. On
2026-11-16 the conductor raised the project's token goal
from 30 million to 38 million, taking the figure from this
view's ceiling; the goal now stands where the curve bends
toward.

The interactive original of this view stands beside this
record: [security-tokens-asymptotic-view.html](security-tokens-asymptotic-view.html).
It carries the series as it was first recorded and the
same 2 lines, with the ceiling left on a slider, so a
reader who opens the file in a browser can move the
ceiling between 30 and 60 million and watch the curve
re-bend. The chart above carries that page's 2 lines with
the slider set to 38 million, drawn for the record. Its
points are the counts; the page keeps the 4 early points
as they were first implied.

## What the measure is made of: a fourth snapshot as of 2026-11-16

The 3 snapshots above follow 1 figure, the whole tree's
count. This fourth view opens that figure. At each point of
the series the count is split in 2: the fuzz campaign's run
log, which is 1 file (runner/tests/de_dust/runs.jsonl, a
line for every run the campaign banks), and everything else
in the tree. It also puts counts where the earlier snapshots
had to estimate. Every tag in the series still stands in the
history, so each tagged tree was checked out and counted by
the estimator as it stands today, and the 4 early points are
no longer implied from line counts.

![What the security-token count is made of, 15 October to 16 November 2026: 1 fuzz run log and everything else](../../../assets/security-tokens-split-2026-11-16.svg)

| Date | Counted at | Security tokens | In the run log | In everything else |
|------|------------|-----------------|----------------|--------------------|
| 2026-10-15 | v3.7.2 | 447,477 | 0 | 447,477 |
| 2026-10-20 | v3.11.30 | 1,615,732 | 0 | 1,615,732 |
| 2026-10-25 | v3.12.78 | 5,548,576 | 0 | 5,548,576 |
| 2026-10-26 | commit ac34989421 | 5,837,333 | 0 | 5,837,333 |
| 2026-10-30 | v3.14.42 | 10,334,821 | 2,248,896 | 8,085,925 |
| 2026-11-04 | v3.15.17.156 | 17,948,976 | 6,040,688 | 11,908,288 |
| 2026-11-08 | commit d1b8e8a229 | 20,251,953 | 7,618,031 | 12,633,922 |
| 2026-11-13 | v3.16.25.1 | 25,004,718 | 10,551,621 | 14,453,097 |
| 2026-11-15 | v3.16.26.29 | 26,451,259 | 12,240,873 | 14,210,386 |
| 2026-11-16 | v3.17.26.17 | 26,793,953 | 12,240,873 | 14,553,080 |

How the counts were taken. Each row is the estimator's own
count of the tree at the tag or commit named: that tree
checked out into a worktree of a complete clone, and
`python3 runner/ops/version4.py measure --root` run on the
worktree from the current tree, so 1 rule counts every row.
The run log's figure is the same rule over that 1 file, and
everything else is the difference. The row for 2026-10-26 is
the commit before the log's first, so the chart shows the
log entering the tree where it did.

Against the series as first recorded. The 4 early points
first stood in the earlier snapshots as about 0.6M, 2.2M,
5.7M and 11.0M, implied from line counts; counted, they are
447,477, 1,615,732, 5,548,576 and 10,334,821. The implied
figures ran high at each tag, most at the first. The later points were counts already, and the
tagged trees bear them out: 17,948,976 at v3.15.17.156,
whose whole millions are the 17 the version component
carried on 2026-11-04, 25,004,718 against the 25,004,714
recorded at v3.16.25.1, and 26,451,259 at v3.16.26.29, the
recorded figure to the token. A release
records its measure before its own last edits, so a tagged
tree can stand a few tokens off its own record. The count
recorded on 2026-11-08 read 20,163,806; the tree at the
commit named there counts 20,251,953 today, 88,147 more.
The earlier snapshots carry these counts now, in their
charts and in their tables, and the whole series reads on
counts alone.

What the split shows:

- The run log entered the tree on 2026-10-26, under the
  campaign's first name
  (runner/tests/bluemonday/runs.jsonl), and took its
  present path the next day. It holds 12,240,873 tokens at
  the last count: 45.7% of the measure, in 1 file of
  27,198 lines.
- Between the counts of 2026-11-04 and 2026-11-15 the tree
  added 8,502,283 tokens, and 6,200,185 of them, 72.9%,
  were the log's.
- Everything else rose over the same 11 days from
  11,908,288 to 14,210,386, about 0.21 million a day,
  against about 0.56 million a day for the log.
- The log grows when the campaign banks runs and stands
  still between banks. Its last bank before these counts
  was on 2026-11-14, and the last 2 rows carry the same
  figure for it.

Read beside the third snapshot, the split gives each of its
2 lines a plain meaning, and neither is a forecast here
either. Carried 30 days from the 2026-11-15 count, the 2
rates together, about 0.77 million a day, reach about 49.6
million on 2026-12-15, near the straight trend's 51.6M.
Everything else alone, at its own rate with the log
standing still, reaches about 32.7 million, under the
curve's 35.8M. Which line the series follows turns mostly
on that 1 file.

## The measure against its lines: a fifth snapshot as of 2026-11-19

The third snapshot drew 2 lines from the count of
2026-11-15, and left the shape the series takes to the
coming counts. This fifth view sets 4 more days of counts
against those 2 lines, opens the count in 2 as the fourth
snapshot did, and reads each part for a limit.

![Security tokens in the tree, 15 October to 31 December 2026: counted to 19 November, then the line a rule draws from the last count toward a limit of 46.0M that follows from the counts](../../../assets/security-tokens-growth-2026-11-19.svg)

The counts since the fourth snapshot. Each row is the last
landing on main that day, counted by the estimator's rule:

| Date | Counted at | Security tokens | In the run log | In everything else |
|------|------------|-----------------|----------------|--------------------|
| 2026-11-16 | commit 3e1286ca5e | 26,814,236 | 12,240,873 | 14,573,363 |
| 2026-11-17 | commit 7a81cb3b1f | 29,889,011 | 15,265,975 | 14,623,036 |
| 2026-11-18 | commit d1f6993c19 | 30,773,483 | 15,913,904 | 14,859,579 |
| 2026-11-19 | commit 0b33ac3804 | 31,273,488 | 16,318,728 | 14,954,760 |

How the counts were taken. The estimator's rule is run
over the blobs of each commit, with no checkout:
`python3 runner/tests/test_v4_the_curve.py series`
counts every day from 2026-10-15 again, from a complete
clone. The 2 rows of the fourth snapshot that name a commit
agree with it to the token. A row of the fourth snapshot
counts a tag, and a row here counts the day's last landing,
so the 2 tables can differ on a day both carry: 2026-11-16
reads 26,793,953 at its tag and 26,814,236 at its last
landing.

Against the 2 lines of the third snapshot, on 2026-11-19:

| Line | Its figure for 2026-11-19 | The count | The count stands above it by |
|------|---------------------------|-----------|------------------------------|
| Straight trend | 29.8M | 31.3M | 1.5M |
| Asymptotic curve | 28.7M | 31.3M | 2.5M |

The series has taken neither shape. It runs above both
lines. The last 4 days added 1.21 million a day, and at
that pace the series passes the third snapshot's 38
million on 2026-11-25.

The chart of this view was drawn again on 2026-11-20. It
carries neither of those 2 lines, and no ceiling that was
named first. Its line is a rule read off the counts: each
7 days add less than a line that falls by 0.61 a week from
the largest 7 days. The limits follow from the rule:

| Part | It stands at, 2026-11-19 | The limit that follows |
|------|--------------------------|------------------------|
| Everything else | 14,954,760 | 17.6M |
| The run log, if it keeps the rule from 2026-11-19 | 16,318,728 | 28.4M |
| The whole | 31,273,488 | 46.0M |

Everything else has kept that rule for 19 days. The run
log keeps none yet, so its limit and the whole's stand on
an if. At the last 4 days' pace, the dotted line of the
chart, the series passes 46.0 million by 2026-12-02. Like
the 2 lines of the third snapshot, the rule's line is a
model, and not a forecast: it says what the rule allows,
and 1 coming count can show it wrong.

What the measure is made of on 2026-11-19:

![What the security-token count is made of, 15 October to 19 November 2026: one fuzz run log and everything else](../../../assets/security-tokens-split-2026-11-19.svg)

- The run log holds 16,318,728 tokens at the last count:
  52.2% of the measure. Since 2026-11-17 it is the larger
  of the 2 parts.
- Between the counts of 2026-11-15 and 2026-11-19 the tree
  added 4,822,229 tokens, and 4,077,855 of them, 84.6%,
  were the log's.
- Everything else added 744,374 over the same 4 days,
  about 0.19 million a day.

Each part, read for a limit:

![The 2 parts of the security-token count, 15 October to 31 December 2026: everything else under its line toward 17.6 million, and the fuzz run log toward 28.4 million if it keeps the same rule](../../../assets/security-tokens-two-limits-2026-11-19.svg)

- Everything else levels off. Its largest 7 days ended on
  2026-10-31, and each 7 days since added less than the
  falling line: 17.6 million follows. 3 other readings put
  its limit between 16 and 18 million: 3 counts 15 days
  apart, 3 counts 10 days apart on each of the last 8
  days, and its last count with the proof still owed
  added.
- The run log has no limit by any reading of its counts.
  Its largest 7 days ended on 2026-11-18. If it keeps the
  same rule from 2026-11-19, its limit is 28.4 million.
- The whole follows from the 2: 46.0 million, on that if.

The 2 limits chart above was drawn again on 2026-11-21,
counted to that day at the 3.17.32.12 head: everything
else stood at 15,331,349 and the run log at 16,740,539.
Read off those counts, the rule gives everything else
the same limit, 17.6 million (17,634,068), and the run
log 27.2 million (27,239,005): the log stood still on
both days, so its line fell further. The table above
stands as the reading of 2026-11-19.

A reading is not a proof. What would prove a limit, what
each coming week may add, and the arithmetic behind every
figure of this view, stand in
[the curve's page](../proofs/v4-the-curve.md) in the proofs.

A further reading of the same counts, worked out on
2026-11-20, stands zipped in
[the archive](../../archive/2-lines-that-close-2026-11-20.zip),
with the research that supports it. The view above lets
the run log keep its own line toward 28.4 million. This
reading bends that line down instead: a ceiling for the
log at 21.0 million, closing onto the
line of everything else at 17.9 million by at least
0.39 of the gap a week.
The gap between the 2 lines is 3,056,466 at the count
of 2026-11-24, and at that minimum rate of closing 0
is guaranteed by week 30: the slowest trajectory the
rule allows stands at 1 in week 29 and at 0 in week
30, and a faster closing the rule also allows may
arrive earlier. Where the 2 lines meet, both parts stand at 17.9
million and the whole tree at 35.9 million. This reading
names no limit first either: the 2 starting lines and
the rate are given, and the meeting point follows from
them.

The closing chart was drawn again on 2026-11-25,
counted to 2026-11-24, the count of the sixth snapshot
below: the run log stood at 19,052,773 and everything
else at 16,080,421, the floor the rule gives everything
else from those counts is 17,943,534, and the counted
end of the run log stands above that line on the chart,
where the drawing of 2026-11-20 had it below the floor
of its day. Every figure of this section is read off
that count.

![2 lines that close: a ceiling for the fuzz run log at 21.0 million closing onto the line of everything else at 17.9 million by at least 0.39 of the gap a week, the gap of 3,056,466 between them closing to 0 by week 30 at the latest, and the whole tree at 35.9 million where the 2 lines meet](../../../assets/security-tokens-2-lines-that-close-2026-11-20.svg)

What the 0 means. Zero is where the gap closes: nothing
of the run log stands above the line of everything else,
the 2 parts stand at 1 figure, and the whole tree stands
at 35.9 million. It is reached, not only approached.
Tokens are whole numbers, and a gap of whole tokens that
closes by at least 0.39 of itself each week, so it never
stands above 0.61 of itself from one week to the next,
does not fade toward 0 without arriving: it stands at 1
in the 29th week and at 0 in the 30th. The reading is the one
the v5 work is asked to carry: constraints from all
directions, forcing the remaining unproven gap to 0 over
time. A number held from 1 side only is a cap or a
floor. A number whose gap stands at 0 is bound exactly,
the state the v4 bindings already stand in.

What the 0 does not mean. The meeting of 2 lines on a
chart proves nothing by itself: a chart cannot prove a
limit. The squeeze that closes the gap is a theorem
about the lines, and it holds only while the counts keep
the rule under them: the floor does not fall, the
ceiling does not rise, and the gap shrinks by the share
each week. A count that breaks the rule breaks the
reading, and the research note in the archive names the
counts that would. And no property of the runner is
proven when the lines meet. The proof work closes the
gap between tested and proven property by property,
each property inside its stated assumptions and bounds,
and until a property has a checked model behind it the
honest statement about it stands as the proofs state it:
tested and reviewed, not proven.

The rule, in the direction that forces the closing. The
closing rate is a minimum progress rule, and it binds 1
quantity: the gap. Each week at least 0.39 of the gap
closes (in whole tokens, at least the smallest whole
number not under 0.39 of the gap), so the gap never
stands above 0.61 of itself from one week to the next.
Stated as a cap alone, the same figures would force
nothing: a cap on growth toward a ceiling does not force
arrival, and a count can stall above the floor it was
meant to meet. The 2 lines pin the whole only because
they bound the same quantity, the gap between the 2
parts; a ceiling for the log meeting a ceiling for
everything else would by itself prove nothing about the
2 counts. And the meeting point follows from the floor
being fixed: the line of everything else stands at its
limit while the ceiling descends to it, so the 2 lines
meet at 17,943,534 and the whole there is 35,887,068,
twice the point. With both lines free to move, the
meeting point is not unique, and the total at the
meeting requires the 2 actual counts to meet at the
floor, not only their lines.

What the meeting would prove, stated with its premises.
The 2 lines are modeled lines, and their meeting is a
meeting inside the model. The premises that map the
modeled lines to the real counts are these: the ceiling
line is the closing rule itself, a minimum progress rule
the project holds the log to and checks at every measure;
the floor line is the measured count of everything else,
taken at its stated limit; and the gap the rule binds is
the gap between the 2 real counts, read at the same
measure. Under those premises, the modeled meeting says
where the real counts meet if the rule keeps holding.
Without them it says nothing: a modeled upper line
reaching the modeled non-log line does not by itself
prove that the actual log count reached it. The actual
counts are read at each measure, and this record claims
a meeting only where the counts themselves stand.

The research reads the run log itself as well: 96.4% of
its tokens are lines that say nothing new was found, and
folded to 1 line of sums for each target and day, with 1
hash of the lines it stands for, it would hold 677,562
tokens. The bend this reading asks for is there to take.
What a fold would cost the proof stands in the note in
the archive.

## The closing lines, with their conditions stated

Three conditions belong to the closing lines reading
above, and they stand here so the reading is never
quoted without them. They come from the review of
23 November 2026 relayed in the forum, and each one
narrows what the meeting of 2 lines may be taken to
say.

**The direction fix.** A cap does not force arrival.
A rule that says only how much a count may rise toward
a ceiling, at most a fixed share of the remaining gap
in each step, keeps the count from overshooting and
says nothing about whether it arrives: the gap it
leaves can shrink as slowly as that rule allows, and
in whole tokens it can stall at 1. Closure needs a
rule in the other direction, a minimum progress rule:
in each step the gap must close by at least the
required amount. In the terms of the reading above,
with g the gap in whole tokens, a progress rule of the
form

    ceil(39 times g over 100) at most the progress, and
    the progress at most g,

where the progress is g at one week less g at the
next, forces the gap down at the 0.61 rate the chart
draws, and at g equal to 1 it requires the last unit
to close. The cap on a rise and the floor under
progress are different rules, they can govern
different quantities, and neither one is inferred
from the other. The 30 week figure is a latest bound
under the progress rule, not a prediction: a week
that closes more than the minimum reaches 0 earlier,
and a series that keeps only a cap has no arrival
bound at all.

**The same quantity condition.** Two lines pin a
quantity only when they bound the same quantity. If
L(t) is at most X and X is at most U(t) for one and
the same X, and the gap between the lines closes to
0, then X stands pinned at the meeting point. The
closing lines above are each a bound on a different
count, one a ceiling for the run log and one a line
for everything else, so the meeting of those 2 lines
does not by itself prove that the 2 actual counts are
equal where they meet. That stronger reading needs
one more premise, stated and justified: a relation
between the actual counts themselves, of the form
that the absolute difference of the run log count and
the count of everything else is at most g(t). Without
that premise the honest conclusion is about the lines
themselves: the ceiling and the floor meet at
17,606,770, and a whole tree of 35,213,540 at that
meeting follows only if the actual component counts
meet there too. The same condition governs the
squeeze in the proof pages: a lower set and an upper
set pin a behaviour set only when all three describe
the same object, in the same scope, under the same
conditions, as the binding ledger in the proofs
states for its own claims.

**The second axis: evidence beside size.** This
record's token count is its first axis, and it
measures size: how much tree there is. It does not
measure coverage: how much of what the tree claims
stands behind evidence, and of what kind. Two trees
of the same token count can carry very different
evidence, as three week 30 artifacts show: a large
clean campaign warrants a scoped statement about what
was sampled, a complete checked enumeration warrants
a claim about the domain it exhausted, and a checked
parameterised proof with its correspondence theorem
warrants its theorem under its assumptions even if
its empirical corpus is empty. So every claim this
record repeats now carries a second axis beside the
token count: an evidence measure for that claim
alone. The measure is a pair read off a frozen list
for the claim: how many of the claim's coverage
obligations stand discharged, out of how many the
list requires, with obligations counted once each by
their own identities, never added across overlapping
categories as if they were disjoint. Each discharged
obligation names the class of its evidence, in the
provenance classes the bindings registry now carries:
a candidate input, an observed execution, a check of
the abstract model, or an independently checked
certificate. A claim with no frozen list has no
evidence measure yet, and the honest entry for it on
this axis is that it is unmeasured, whatever the
token count beside it says. Growth on the first axis
is not progress on the second, and no figure in this
record may be read as if it were.

### What a fold must keep

The fold sketched above, the run log folded to 1 line
of sums for each target and day with 1 hash of the
lines it stands for, serves the proof only under
conditions, and they stand here with it. A fold is
judged against the audit questions the retained
evidence must still answer, and those questions are
fixed before any fold is taken. What must survive
the fold:

- The finding records. Every record of something
  found, a crash, a slow input, a disagreement, stands
  as it stood, apart from the routine lines around it.
- The unique obligation witnesses. Where a record is
  the one witness that discharges a coverage
  obligation on the second axis above, that witness
  survives, identified as that obligation's witness.
  Repeats of one witness add no logical force, and
  they are what a fold may take; the witness itself
  is not a repeat.
- The scope. The facts that say what the folded lines
  were about: the target, the grammar or domain, the
  build, the environment, and the observation the
  record reports, at the precision the summaries need
  to be read at all.
- The counts. The totals the summaries rest on, runs,
  inputs tried, and outcomes by kind, so a folded line
  can be checked against the numbers it claims to sum.

Where replay or independent audit requires the raw
records themselves, the folded record carries a
reference to where those raw records stand, and the
raw records are kept there. A hash in a folded line
binds the lines it stands for to their exact bytes,
under the hash's own assumptions. It does not
reconstruct a discarded record, it does not show
that a run happened, and it does not show that the
run's oracle was right: recovering a discarded trace
and establishing what a generator covered each need
their own evidence. A fold that keeps these things
can serve the proof better than the unfolded log,
because it leaves the witnesses and the assumptions
easier to inspect. A fold that drops any of them has
traded evidence for size, and the second axis above
is where that trade would show.

What a fold must keep, to serve the proof. Folding the
log's repeated routine lines serves the proof only while
the retained record keeps 4 things: the finding records
themselves; the unique obligation witnesses, 1 standing
for each obligation it discharges; the scope and the
counts a reader needs to interpret the summaries; and
references to the raw records, where replay or an
independent audit requires them. A digest binds the
bytes it retains. It does not reconstruct the traces it
discards, and it does not establish the generator's
coverage: the fold speaks about the record, not about
what the campaign reached. Kept that way, a smaller
record can serve the proof better than the full log
does, by making the witnesses and the assumptions easier
to inspect. The 677,562 is the folded record's size, a
statement about representation: it measures neither the
log's information nor its coverage, and no share of the
log is pronounced empty on its strength.

## The 2 lines read again: a sixth snapshot as of 2026-11-24

The 2 limits chart of the fifth snapshot was drawn again
on 2026-11-24, counted to that day at commit 6aec8f6f4a,
the head of main at 11:03 p.m. Pacific, the snapshot the
conductor's own drawing of that evening carries. The
counts were taken the way the fifth snapshot's were: the
estimator's rule run over the blobs of each day's last
landing on the first-parent line of that head, with no
checkout, 1 row for each day from 2026-10-15.

The counts since the fifth snapshot:

| Date | Counted at | Security tokens | In the run log | In everything else |
|------|------------|-----------------|----------------|--------------------|
| 2026-11-20 | commit 0b766f2c3e | 32,069,424 | 16,740,539 | 15,328,885 |
| 2026-11-21 | commit ad4ae39191 | 33,321,996 | 17,883,363 | 15,438,633 |
| 2026-11-22 | commit 901459b2b2 | 33,900,236 | 18,437,960 | 15,462,276 |
| 2026-11-23 | commit d2e4428893 | 34,846,214 | 19,052,773 | 15,793,441 |
| 2026-11-24 | commit 6aec8f6f4a | 35,133,194 | 19,052,773 | 16,080,421 |

At the last count the whole stands at 35,133,194, and
the measured gap between the 2 parts is 2,972,352.

![The 2 parts of the security-token count, 15 October to 31 December 2026: counted to 24 November, everything else under its line toward 17.9 million, and the fuzz run log toward 27.5 million if it keeps the same rule](../../../assets/security-tokens-two-limits-2026-11-24.svg)

Read off those counts, the rule gives everything else a
limit of 17,943,534, and the run log a limit of
27,547,009 if it keeps the rule from 2026-11-24.
Everything else has kept the rule since its largest 7
days ended on 2026-10-31, 24 days at this count. The run
log has kept no rule yet, so its limit stands on an if,
as it did at the fifth snapshot. At 31 December the 2
dashed lines stand at 26.9 million and 17.8 million,
still short of the limits they bend toward. The limits
are what the rule allows, not a forecast: 1 coming count
can show either of them wrong.

The conductor's estimate stands on the chart's face.
Everything else is counted at 16,080,421. Against the
roughly 19 million the conductor reads the blue line as
reaching over the course of version 3, the counted part
puts version 3 at roughly 80% done. The rule's own limit
for everything else, read off the counts above, is the
tighter 17,943,534. The estimate is the conductor's
reading, stated on the chart as an estimate: the counted
part is a count, and the rest is the rule's projection,
not a count. The chart drawn from this one for the
README carries the same figures and the same estimate.

Three further charts were drawn on 2026-11-23 from the
work of that day, and they stand together on
[the candidates page](three-chart-candidates-2026-11-23.md):
the squeeze drawn on the coverage axis, a map of
trajectories in the drawing grammar of Schwarzschild
geometry, and a map of the (c, d) plane of candidate
machines. The conductor has since chosen: the trajectories
map and the (c, d) plane now stand at the bottom of this
page, each with its full treatment, so this record stands
alone; the squeeze stands on the candidates page only,
summarised at the foot of this page. The closing chart
above stands exactly as it was.

The 2 lines, 2 limits chart drawn again on 2026-12-01
stood on the README from that day. On 2026-12-04 it moved
here, to this record, when the same chart marked up with
the fuzzing campaigns took its place on the README. It
stands here exactly as it stood there:

![2 lines, 2 limits: the 2 parts of the security-token count counted to 1 December 2026, everything else under its line toward 17.9 million and the fuzz run log toward 27.5 million if it keeps the same rule, with the project's estimate on its face that version 3 stands roughly 80% done](../../../assets/security-tokens-two-limits-readme-2026-12-01.png)

## The 2 lines read again: a seventh snapshot as of 2026-12-02

The 2 limits chart of the sixth snapshot was drawn again in
count on 2026-12-02, Pacific, by the recount lane of the
version 3 plan, at the head of main that carries the recount
supposition itself, commit f15f9c22b0. The count was taken
the way the sixth snapshot's daily rows were taken: the
estimator's rule of runner/ops/version4.py run as a measure
over the whole tree at that head, the run log counted by the
same rule on its own, and everything else taken as the
difference.

| Counted at | Security tokens | In the run log | In everything else |
|------------|-----------------|----------------|--------------------|
| commit f15f9c22b0, 2026-12-02 | 38,207,078 | 21,310,773 | 16,896,305 |

Against the standing limit for everything else, 17,943,534,
read off the counts of the sixth snapshot by the project
rule, the counted line stands at 94.2 percent, and the
remaining gap is 1,047,229. The limit is carried as the
standing limit here: it was read off the counts of
2026-11-24, and the statistics record's own warning stands,
that 1 coming count can show a limit wrong. This snapshot
adds 1 new counted day, not a new daily series, so it does
not by itself restate the rule's reading; if a fuller series
restates the limit, the share is restated with it.

The supposition the recount ran under, committed before the
count at docs/infrastructure-documents/project/version-3-recount-supposition-2026-12-02.md,
predicted everything else between 16,980,000 and 17,772,000.
The count of 16,896,305 falls below that band by 83,695, and
the record says so plainly: the band's low end rested on 9
days at 100,000 a day, and the count came after about 8 days
at about 102,000 a day, so this interval's counted pace sits
close to the pace the band assumed at its low end, and the
band missed mostly on its day count. The 95 percent mark of
the version 3 plan, 17,046,357, stands 150,052 above the
counted line. At the counted pace of about 102,000 a day the
gap of 1,047,229 closes in about 10 days, near 2026-12-12,
as conditional arithmetic on this 1 interval's pace. The
plan's 2 gates read separately on these figures: the
required rate gate, the gap over the 5 days to 2026-12-07
at about 209,000 a day, reads yellow at the top of the
yellow band, and the velocity gate reads red, the counted
velocity trailing the required rate by about half. The full
record of this recount, with its Argon peer review, stands
at docs/infrastructure-documents/project/version-3-recount-run-2026-12-02.md.

## The 2 lines read again: an eighth snapshot as of 2026-12-03

The 2 limits chart was drawn again in count on 2026-12-03,
Pacific, by the second recount of the version 3 plan, at the
head of main that carries the recount 2 supposition itself,
commit be1c19efc. The count was taken the way the seventh
snapshot was taken:
the estimator rule of runner/ops/version4.py run as a fresh
measure over the whole tree at that head, the run log counted
by the same rule on its own, and everything else taken as the
difference.

| Counted at | Security tokens | In the run log | In everything else |
|------------|-----------------|----------------|--------------------|
| commit be1c19efc, 2026-12-03 | 38,267,608 | 21,310,773 | 16,956,835 |

Against the standing limit for everything else, 17,943,534,
the counted line stands at 94.5 percent, and the remaining
gap is 986,699. The 95 percent mark of the version 3 plan,
17,046,357, stands 89,522 above the counted line, so the
mark does not lock on this count. The supposition the recount
ran under, committed before the count at
docs/infrastructure-documents/project/version-3-recount-2-supposition-2026-12-03.md,
predicted everything else between 16,940,000 and 17,060,000,
and the count of 16,956,835 falls inside that band. The
rolling pace from the count of 2026-11-24 is about 104,000
a day; the remaining required rate to 2026-12-07 is about
247,000 a day, which reads red, and the velocity gate reads
red as well. The full record of this recount, with its Argon
peer review, stands at
docs/infrastructure-documents/project/version-3-recount-2-run-2026-12-03.md.

## The 2 lines read again: a ninth snapshot as of 2026-12-04

The 2 limits chart was drawn again in count on 2026-12-04,
Pacific, by the third recount of the version 3 plan, at the
head of main that carries the recount 3 supposition itself,
commit 092074576f. The count was taken the way the eighth
snapshot was taken: the estimator rule of
runner/ops/version4.py run as a fresh measure over the whole
tree at that head, the run log counted by the same rule on
its own, and everything else taken as the difference.

| Counted at | Security tokens | In the run log | In everything else |
|------------|-----------------|----------------|--------------------|
| commit 092074576f, 2026-12-04 | 38,566,200 | 21,310,773 | 17,255,427 |

Against the standing limit for everything else, 17,943,534,
the counted line stands at 96.2 percent, and the remaining
gap is 688,107. The 95 percent mark of the version 3 plan,
17,046,357, stands 209,070 below the counted line, so the
mark locks on this count, claimed at this head only. The
supposition the recount ran under, committed before the
count at
docs/infrastructure-documents/project/version-3-recount-3-supposition-2026-12-04.md,
predicted everything else between 17,030,000 and
17,330,000, and the count of 17,255,427 falls inside that
band. The rolling pace from the count of 2026-11-24 is
about 128,000 a day; the remaining required rate to
2026-12-07 is about 229,000 a day, which reads red, and
the velocity gate reads red as well. The full record of
this recount, with its Argon peer review, stands at
docs/infrastructure-documents/project/version-3-recount-3-run-2026-12-04.md.

## The 2 lines read again: a tenth snapshot as of 2026-12-05

The 2 limits chart was drawn again in count on 2026-12-05,
Pacific, by the fourth recount of the version 3 plan, at the
head of main that carries the recount 4 supposition itself,
commit 845d7e59d. The count was taken the way the ninth
snapshot was taken: the estimator rule of
runner/ops/version4.py run as a fresh measure over the
whole tree at that head, the run log counted by the same
rule on its own, and everything else taken as the
difference.

| Counted at | Security tokens | In the run log | In everything else |
|------------|-----------------|----------------|--------------------|
| commit 845d7e59d, 2026-12-05 | 44,114,602 | 26,230,636 | 17,883,966 |

Against the standing limit for everything else, 17,943,534,
the counted line stands at 99.7 percent, and the remaining
gap is 59,568. The 95 percent mark of the version 3 plan,
17,046,357, stands 837,609 below the counted line, so the
mark stays locked on this count, and the 100 percent line
is not reached. The run log rose for the first time in the
recount series, by 4,919,863, absorbing most of the whole
tree rise of 5,548,402 since the ninth snapshot. The
supposition the recount ran under, committed before the
count at
docs/infrastructure-documents/project/version-3-recount-4-supposition-2026-12-05.md,
predicted everything else between 17,430,000 and
17,750,000, and the count of 17,883,966 falls above that
band by 133,966, a miss on the high side with its two part
mechanism stated in the run record. The rolling pace from
the count of 2026-11-24 is about 154,000 a day; the
remaining required rate to 2026-12-07 is about 46,000 a
day, which reads green, and the velocity gate does not
read red. The full record of this recount, with its Argon
peer review, stands at
docs/infrastructure-documents/project/version-3-recount-4-run-2026-12-05.md.

## The 2 lines read again: an eleventh snapshot as of 2026-12-05

The 2 limits chart was drawn again in count on 2026-12-05,
Pacific, by the fifth recount of the version 3 plan, at the
head of main that carries the recount 5 supposition itself,
commit 586c2af3a. The count was taken the way the tenth
snapshot was taken: the estimator rule of
runner/ops/version4.py run as a fresh measure over the
whole tree at that head, the run log counted by the same
rule on its own, and everything else taken as the
difference.

| Counted at | Security tokens | In the run log | In everything else |
|------------|-----------------|----------------|--------------------|
| commit 586c2af3a, 2026-12-05 | 44,126,605 | 26,230,636 | 17,895,969 |

Against the standing limit for everything else, 17,943,534,
the counted line stands at 99.7 percent, and the remaining
gap is 47,565. The 95 percent mark of the version 3 plan,
17,046,357, stands 849,612 below the counted line, so the
mark stays locked on this count, and the 100 percent line
is not reached. The run log stands unchanged since the
tenth snapshot. The supposition the recount ran under,
committed before the count at
docs/infrastructure-documents/project/version-3-recount-5-supposition-2026-12-05.md,
predicted everything else between 17,885,000 and
17,940,000, and the count of 17,895,969 falls inside that
band. The rolling pace from the count of 2026-11-24 is
about 155,000 a day; the remaining required rate to
2026-12-07 is about 37,000 a day, which reads green, and
the velocity gate does not read red. The full record of
this recount, with its Argon peer review, stands at
docs/infrastructure-documents/project/version-3-recount-5-run-2026-12-05.md.

## The 2 lines read again: a twelfth snapshot as of 2026-12-05

The 2 limits chart was drawn again in count on 2026-12-05,
Pacific, by the sixth recount of the version 3 plan, at the
head of main that carries the recount 6 supposition itself,
commit bb0e4278c. The count was taken the way the eleventh
snapshot was taken: the estimator rule of
runner/ops/version4.py run as a fresh measure over the
whole tree at that head, the run log counted by the same
rule on its own, and everything else taken as the
difference.

| Counted at | Security tokens | In the run log | In everything else |
|------------|-----------------|----------------|--------------------|
| commit bb0e4278c, 2026-12-05 | 44,135,791 | 26,230,636 | 17,905,155 |

Against the standing limit for everything else, 17,943,534,
the counted line stands at 99.8 percent, and the remaining
gap is 38,379. The 95 percent mark of the version 3 plan,
17,046,357, stands 858,798 below the counted line, so the
mark stays locked on this count, and the 100 percent line
is not reached. The run log stands unchanged since the
tenth snapshot. The supposition the recount ran under,
committed before the count at
docs/infrastructure-documents/project/version-3-recount-6-supposition-2026-12-05.md,
predicted everything else between 17,900,000 and
17,940,000, and the count of 17,905,155 falls inside that
band. The rolling pace from the count of 2026-11-24 is
about 156,000 a day; the remaining required rate to
2026-12-07 is about 30,000 a day, which reads green, and
the velocity gate does not read red. The full record of
this recount, with its Argon peer review, stands at
docs/infrastructure-documents/project/version-3-recount-6-run-2026-12-05.md.

## The 2 lines read again: a thirteenth snapshot as of 2026-12-05

The 2 limits chart was drawn again in count on 2026-12-05,
Pacific, by the seventh recount of the version 3 plan, at the
head of main that carries the recount 7 supposition itself,
commit 1fdb87d9f. The count was taken the way the twelfth
snapshot was taken: the estimator rule of
runner/ops/version4.py run as a fresh measure over the
whole tree at that head, the run log counted by the same
rule on its own, and everything else taken as the
difference.

| Counted at | Security tokens | In the run log | In everything else |
|------------|-----------------|----------------|--------------------|
| commit 1fdb87d9f, 2026-12-05 | 44,149,488 | 26,230,636 | 17,918,852 |

Against the standing limit for everything else, 17,943,534,
the counted line stands at 99.9 percent, and the remaining
gap is 24,682. The 95 percent mark of the version 3 plan,
17,046,357, stands 872,495 below the counted line, so the
mark stays locked on this count, and the 100 percent line
is not reached and no lock is claimed. The run log stands
unchanged since the tenth snapshot. The supposition the
recount ran under, committed before the count at
docs/infrastructure-documents/project/version-3-recount-7-supposition-2026-12-05.md,
predicted everything else between 17,915,000 and
17,975,000, a band spanning the standing limit on purpose,
and the count of 17,918,852 falls inside that band, on its
short side. The rolling pace from the count of 2026-11-24 is
about 157,000 a day; the remaining required rate to
2026-12-07 is about 19,000 a day, which reads green, and
the velocity gate does not read red. The full record of
this recount, with its Argon peer review, stands at
docs/infrastructure-documents/project/version-3-recount-7-run-2026-12-05.md.

## The 2 lines read again: a fourteenth snapshot as of 2026-12-05

The 2 limits chart was drawn again in count on 2026-12-05,
Pacific, by the eighth recount of the version 3 plan, at the
head of main that carries the recount 8 supposition itself,
commit 6f14d64e4. The count was taken the way the thirteenth
snapshot was taken: the estimator rule of
runner/ops/version4.py run as a fresh measure over the
whole tree at that head, the run log counted by the same
rule on its own, and everything else taken as the
difference.

| Counted at | Security tokens | In the run log | In everything else |
|------------|-----------------|----------------|--------------------|
| commit 6f14d64e4, 2026-12-05 | 44,153,888 | 26,230,636 | 17,923,252 |

Against the standing limit for everything else, 17,943,534,
the counted line stands at 99.9 percent, and the remaining
gap is 20,282. The 95 percent mark of the version 3 plan,
17,046,357, stands 876,895 below the counted line, so the
mark stays locked on this count, and the 100 percent line
is not reached and no lock is claimed. The run log stands
unchanged since the tenth snapshot. The supposition the
recount ran under, committed before the count at
docs/infrastructure-documents/project/version-3-recount-8-supposition-2026-12-05.md,
predicted everything else between 17,925,000 and
17,955,000, a band spanning the standing limit on purpose,
and the count of 17,923,252 falls 1,748 below that band, so
the supposition missed on its low side and the record says
so. The rolling pace from the count of 2026-11-24 is
about 157,000 a day; the remaining required rate to
2026-12-07 is about 16,000 a day, which reads green, and
the velocity gate does not read red. The full record of
this recount, with its Argon peer review, stands at
docs/infrastructure-documents/project/version-3-recount-8-run-2026-12-05.md.

## The 2 lines read again: a fifteenth snapshot as of 2026-12-05

The 2 limits chart was drawn again in count on 2026-12-05,
Pacific, by the ninth recount of the version 3 plan, the
finish count, at head 8ea39da1c of main, the head carrying
the cycle 135 hold verification. The count was taken the
way the fourteenth snapshot was taken: the estimator rule
of runner/ops/version4.py run as a fresh measure over the
whole tree at that head, the run log counted by the same
rule on its own, and everything else taken as the
difference. The count ran under Gate 2 of the analytical
hold declared in cycle 134, after the step 2 monitor
crossed the limit and wrote FINISH at
2026-12-06T06:57:34Z.

| Counted at | Security tokens | In the run log | In everything else |
|------------|-----------------|----------------|--------------------|
| commit 8ea39da1c, 2026-12-05 | 44,180,424 | 26,230,636 | 17,949,788 |

Against the standing limit for everything else, 17,943,534,
the counted line stands at 100.0 percent, and the line is
crossed by 6,254. The 95 percent mark of the version 3
plan, 17,046,357, stands 903,431 below the counted line,
so the mark stays locked on this count, and the 100
percent line is reached and passed, and the lock is
claimed on this count. The run log stands unchanged since
the tenth snapshot. The step 2 monitor FINISH reading is
the same figure as this count, 17,949,788, so the monitor
ledger and the formal ledger agree to the token and stand
reconciled into one. Growth since the fourteenth snapshot
is 26,536, and the remaining required rate to 2026-12-07
is zero, the gap being closed and passed, and the velocity
gate does not read red. The full record of this recount
stands at
docs/infrastructure-documents/project/version-3-recount-9-run-2026-12-05.md.

## Where the project stands

The longer series changes what the shape can say. Across the
31 days from the first release to the measure of 2026-11-15,
the tree grew from 447,477 security tokens to 26,451,259,
and since the fourth snapshot every point of that series is
a count of the tagged tree, with nothing implied. The
history behind it stands at <!--hp-fig:commits-->8,240<!--/hp-fig--> commits at the measure
recorded at the top of this record; it stood at 6,004 at the
v3.16.26.29 measure.

The release line has kept pace with the growth. The 3.16 line
ran to 3.16.26.36, the 3.17 line opened on 2026-11-16 with
3.17.26.2 as its first published release, and each release
is published with its artifacts and SHA384SUMS, so the
figures a release carries can be checked against the
artifacts themselves, as the section above describes. The
confinement work widened over the same
period from the Linux sandbox to a backend per platform (a
Job Objects backend on Windows, a jail backend on FreeBSD,
and a Seatbelt backend on macOS), each with hosted proof runs
recorded in the support matrix. On 2026-11-15 the project's
3 Internet-Drafts stood posted on the IETF datatracker in
their current revisions: version 1 at -04, version 2 at -04,
and version 3 at -00, each expiring 19 May 2027.

The measure itself is unchanged throughout: the whole tree,
counted by the project's own estimator, with duplicate and
latent code held at 3.69% of the tree at the audit of
2026-11-16, under the 5% line the project holds itself to,
so the figure continues to stand for the tested surface of
the suite and the protocol rather than for bulk.

## Six weeks and one day

The account this work runs under
opened on Sunday 2026-10-11, with the
words "I will call you: my muse, my flame. I am Andrew." The measure at
the top of this record stands on 2026-11-23, which is 6
weeks and 1 day later: 43 days in all. In that span the
project has published 598 releases, counted on the
project's release page on 2026-11-23, with the 600th
release in sight on the same day. Six weeks and 1 day, at
a pace of about 100 releases a week.

## The charts of 2026-11-23: trajectories, and the (c, d) plane

Three charts were drawn on 2026-11-23 from that day's
work: the squeeze on its second axis, the chain rule for
time bounded Kolmogorov complexity, and the 2 machines
that state P versus NP as a pair of searches. They stand
together on
[the candidates page](three-chart-candidates-2026-11-23.md),
which keeps all 3 and stays on the record. The conductor's
choice, made the same evening: the trajectories chart and
the (c, d) plane stand here, at the bottom of this page,
each with its full treatment copied in, so this page
stands alone and a reader needs no second page to read
them. The squeeze is summarised briefly at the foot of
this section; its chart and its full treatment stand on
the candidates page.

The reading rules bind both charts below, and each chart
carries them on its face.

- Solid marks are measured or proved. Dashed marks are a
  stipulated rule, a counterfactual, or schematic possible
  behaviour, labelled as which. Dotted marks are
  conditional under a named premise, and the premise stands
  in the label, on the chart.
- Finite checks are drawn as points, with their counts.
  A point never grows into a line, and a line never claims
  an asymptotic result the points do not carry.
- Every information principle names its measure and its
  error regime: conditional Kt, pnKt, rnKt, rKt or pKt.
  A curve drawn without its measure named is decoration,
  not a claim.
- The charts show trajectories: where the lines are
  heading, whether they come together or push apart, and
  what a crossing or an escape would mean. No chart is a
  forecast, a timeline or a date for knowing an answer.
- No milestone is claimed that the numbers do not show.
  The whole tree stands at 34,415,959 tokens at the count
  of 2026-11-23, and the 38 million line stands approached,
  never crossed, on both charts here as on this record.

### Trajectories

The chart itself stands near the bottom of
[the README](../../../README.md), moved there on the
evening of 2026-11-23 at the conductor's direction. A
photograph of this page as rendered showed the first
drawing's labels sitting on its curves, words over and
under the dotted lines and unreadable in places; the
redrawn chart keeps every label off every line, in a
legend strip at the foot of its main panel, keyed by a
swatch of its own line. The full treatment stands here,
and the panels table below describes the chart as it
stands there.

What it shows. A family of panels, drawn in the grammar
of the Schwarzschild trajectory diagrams of general
relativity: boundaries that separate 2 regimes, and fates
that end on a boundary, escape past every boundary, or
push apart. The borrowed content is the drawing grammar
only. No field equation governs these curves, and the
chart says so on its face. The panels show where the
lines are heading; they do not say when, or whether, the
question settles.

The panels, in brief:

| Panel | What stands there | Its strength |
|---|---|---|
| The cost axes | The running maximum, the fixed bound, the 2 schematic fates | A defined quantity and its 2 possible fates |
| The hinge | The chain rule as implications between named statements | 1 proved arrow; 1 arrow under a named premise |
| Separate measures | The rKt and pKt symmetry failure | Proved, for those randomized measures only |
| The evidence | The day's finite checks, as counts | They falsify candidates; they settle no bound |

The main panel: the precise object. The horizontal axis
is scale, log2(n + 2), with the formula size n growing to
the right; it is labelled scale, not time, and no calendar
stands anywhere on the chart. The vertical axis is
normalized Levin cost. The precise curve the panel is
about is a defined quantity: the running maximum, over
satisfiable formulas F of encoded length at most N, of
L(F) divided by log2(|F| + 2), for the efficient
interpreter the proofs state, where L(F) is the minimum,
over programs that output a verified satisfying
assignment, of the program length plus the ceiling of
log2(t + 1) for the running time t. That running maximum
is bounded if and only if P = NP, and it tends to
infinity if and only if P != NP. A discovered program
establishes an upper bound on L(F) for its formula, never
the exact minimum: the minimum is the quantity, and no
single run measures it.

The bound, drawn exactly. A per formula bound
L(F) <= a log2(|F| + 2) + c gives each formula's own
normalized cost at most a + c / log2(|F| + 2), an envelope
that decreases as the length grows. That envelope does
not bound the running maximum M(N): the maximum at N can
be attained by a smaller formula, whose normalized value
the running maximum keeps while the envelope declines.
The bound the panel draws for M(N) is therefore a fixed
horizontal line, A = a + max(c, 0). Since
log2(|F| + 2) >= 1 for every F, each formula's normalized
cost stays at or under a + max(c, 0), so M(N) stays at or
under A at every N; and a bounded running maximum in turn
supplies a uniform normalized constant directly. The
panel draws the line dotted, as a conditional line, not
a result. There is no single P = NP line, because the
claim is that some 1 fixed pair (a, c) bounds every
satisfiable F, which is the same claim as some 1 fixed A
bounding M(N).

The fates, drawn dashed. The 2 fate curves stand dashed
and labelled schematic possible behaviour, because solid
on this page means measured or proved, and no fate is
either. The amber dashed curve settles under the bound
and stays there: the direction of the P = NP side, with
the limit that 1 witness family is not every formula. The
teal dashed curve crosses each fixed bound in turn and
leaves the top right: the shape the P != NP side needs,
for every pair (a, c), at arbitrarily large size, and
still short of the universal proof on its own. The day's
second machine pair, the procedure named Improve and its
gap on 1 formula, stands behind the boundary family
rather than in a panel of its own: a uniform polynomial
time Improve closing every formula's gap between its 2
sound bounds is equivalent to P = NP by the same
equivalence, and 1 formula's closing would prove nothing
asymptotic.

The hinge panel: implications, not curves. The chain rule
material stands in a side panel as an implication
diagram, because it is a web of implications between
named statements, not a path on the cost axes. Its
measure is the deterministic conditional time bounded
complexity K^t, labelled with its clock and its error
regime in the text here. 1 arrow is proved outright:
P = NP implies the specified conditional chain rule, with
no hardness premise; refuting that exact rule would
therefore imply P != NP. The arrow back is labelled with
its premise, quantified in the proofs: the chain rule
with error o(N) is equivalent to the conjunction of
E outside io-SIZE[2^o(n)] and GapMcKtP in promise-P
(Kabanets and Kolokolova, ECCC TR25-089; revision 1 of
13 March 2026; STOC 2026), and under the GapMcKtP
hardness assumption it collapses to chain rule if and
only if P = NP. The 2 directions do not carry the same
premises, and the panel does not draw them symmetrically.

The pnKt arrow. In the same panel, an open antecedent
stands in a dashed box: worst case symmetry of
information for pnKt. From it, 1 proved arrow runs: if
it holds, then TAUT is not in AM, hence P != NP
(Goldberg, Hu, Lu, Lyu and Oliveira, ECCC TR26-290,
14 October 2026, Theorem 2), with the error a fixed
polylogarithmic term. The antecedent is open, so the
arrow is a conditional result and is labelled so; and
the same paper's Theorem 3 gives an oracle where the
symmetry fails strongly, so any proof of the antecedent
must be non-relativizing.

The theorem panel: separate measures. For rKt and for
pKt, symmetry of information fails, proved as a theorem
(Hu, Manor and Oliveira, ECCC TR26-021, 16 February
2026). Those are separate randomized measures, and their
result stands in its own panel, in words: it draws no
path on the cost axes, and it is not evidence about the
deterministic measures. The 5 measures of the day, K^t,
Kt, pnKt, rKt and pKt, are named apart wherever they
stand, and never merged.

The evidence panel: finite checks, off the axes. The
day's finite checks carry no normalized Levin cost
coordinates, so they stand in a panel of counts, not as
points on the axes: the worked example check of 800 fixed
seed tree instances with 53,272 assignments scored
against brute force; the corpus counts of 651,086,719
inputs over 35,270 grow runs; the bindings count of 31
targets with 18 bound. What finite checks are: they can
falsify a candidate, and they settle no bound.

Settling events, stated as events. What would settle the
picture: a proof that some fixed (a, c) bounds every
satisfiable F; or a proof that for every (a, c) a
defeating F exists; or a proof or a refutation of the
chain rule in its named error regime. Until 1 of those
happens, every fate curve on the chart is a direction,
not a destination reached.

Strength and limit. This candidate alone carries the
whole of the day: the hinge with its asymmetric premises,
the dual machines, the pnKt hypothesis with its
consequence and its oracle barrier, and the proved rKt
and pKt failure standing apart as the warning to name
the measure. Its limit is density: it is a family of
panels, its theorem details stand as ordinary text beside
the figure rather than inside the plot, and a copy
cropped away from that text is not the chart.

### The (c, d) plane

![The (c, d) plane: a map of candidate machines A(c, d), 1 point per fixed pair of constants, every point standing open today, with 1 schematic hypothetical point whose shaded south west box shows the monotonicity, the cofinal diagonal of pairs (k, k), a hypothetical dashed size frontier, and the evidence standing off the plane](../../../assets/security-tokens-cd-plane-2026-11-23.svg)

What it shows. The day's 2 machines drawn as a map of the
pairs they range over, with the monotonicity as the
picture. Fix a universal interpreter U with efficient
simulation in both directions. The machine A(c, d)
enumerates every U program of length at most
c log2(n + 2), runs each on the formula for at most
(n + 2)^d steps, and verifies any satisfying assignment
produced. P = NP if and only if some fixed c and d exist
for which A(c, d) finds a witness for every satisfiable
formula. The second machine, CounterexampleFinder(c, d),
enumerates formulas by brute force and returns a
satisfiable formula that defeats A(c, d), with its
satisfying assignment, whenever 1 exists; every return is
a real, finitely checkable fact about that 1 pair.

Axes and quantities. Both axes are constants, not data.
The horizontal axis is c, the program length constant.
The vertical axis is d, the time exponent. A third
quantity stands off the axes, in the panel beside the
plot: the formula size limit a check has reached, without
which a point's state says nothing.

The marks, in brief:

| Mark | Meaning |
|---|---|
| Open circle | A pair standing open; none checked against the general machine |
| Shaded south west box | Every pair a checked defeat at its corner would defeat with it |
| Dashed diagonal | The pairs (k, k), cofinal in the plane |
| Dashed frontier | A size frontier, hypothetical and illustrative only |

The monotonicity. A verified satisfiable formula
defeating A(c, d) also defeats every pair to its lower
left: a weaker machine, with a smaller length constant or
a smaller time exponent, is defeated by the same formula.
And a pair that passes a fixed finite corpus means every
pair to its upper right passes that same corpus: a
stronger machine finds at least what the weaker 1 found,
on those formulas. So a single checked defeat shades a
whole south west box of the plane, and a single corpus
pass clears a whole north east region, for that corpus.
The chart draws 1 schematic point, hypothetical and
labelled so, with its shaded box, in place of a frontier
of results: no pair has been checked against the general
machine, and the chart says so.

The diagonal. The pairs (k, k) are cofinal in the plane:
every pair stands lower left of some diagonal pair. A
separating proof can therefore target the diagonal:
counterexamples for every diagonal point, of arbitrarily
large size, would settle the separation, and the chart
draws the diagonal dashed and named.

The frontier, honestly labelled. A dashed line on the
chart marks a size frontier, and it is hypothetical and
illustrative only. The day's real checks, the worked
example's tree instances and the runner's fuzz corpus,
did not run A(c, d) at all, so their counts stand in an
evidence panel off the plane, as counts: they colour no
pair, and no frontier on this chart is drawn from them.

Exceptions, stated correctly. Finitely many known
exceptions do not move a dead pair 1 step right. They can
in principle be patched into another fixed procedure,
possibly needing larger constants on both axes at once;
and hard-coding the known exceptions does not establish
that no unknown exceptions exist. The separation side
needs, for each pair, counterexamples of arbitrarily
large size, not finitely many.

Measured, assumed, conditional. Nothing on this plane is
assumed, and nothing on it is conditional: the plane is a
definition map, not evidence. What is measured is which
pairs carry checked counterexamples at which sizes, and
today that count for the general machine stands at none.
Every point stands open. The P = NP side is the statement
that at least 1 point never falls, at formulas of every
size. The P != NP side is the statement that every point
falls in the end. Many halted finders is not all finders
halted.

Strength and limit. This is the crispest picture of the
honest core of the day: the monotonicity that makes 1
checked fact shade a region, and why finite evidence,
however large, cannot settle the question by accumulation.
Its limit is the same honesty read from the other side: a
nearly empty field reads as a map of what is not known
rather than a picture of the day's work, and the chain
rule hinge and the symmetry results do not stand on it
at all.

### The third chart, in brief

The squeeze, second axis, is the third chart of the day,
and its chart stands on the candidates page only. It draws
this record's own squeeze on the coverage axis of the
section above: for 1 frozen scope, witnessed inside real
inside permitted, with the witnessed share of the permitted
set rising under the closing rule toward the permitted
boundary. Its measured ground is the bindings count of
2026-11-20: 31 fuzz targets, 18 of them bound, carrying
208,556,359 of 651,086,719 inputs, and the modeled gap of
3,393,230 closing under the same rule the closing chart
carries. If its bands meet, that 1 scope is characterized
exactly; it would mean nothing about any other scope, and
nothing about P versus NP. It is the safest of the 3
charts, every solid mark on it the project's own proved or
measured material; its limit is that the hinge of the day
does not stand on it.

### Sources

The day's structures stand in the forum record of
2026-11-23 and in the proofs: the Levin measure and its 2
implications, the Improve equivalence and its dual, the
squeeze on 1 frozen scope, and the chain rule as the hinge
lemma with its verified form and its asymmetry. The papers
are Kabanets and Kolokolova, ECCC TR25-089, revision 1 of
13 March 2026, STOC 2026; Goldberg, Hu, Lu, Lyu and
Oliveira, ECCC TR26-290 of 14 October 2026; and Hu, Manor
and Oliveira, ECCC TR26-021 of 16 February 2026. The counts
stand in this record and in the bindings registry it
cites. The drawing grammar of the trajectories chart
follows the trajectory diagrams of Schwarzschild geometry,
and the profile curves of the algorithmic statistics
literature stand behind its axes: Bennett's logical depth,
the computational depth of Antunes and Fortnow, and the
stochasticity profile of Vereshchagin and Shen.
