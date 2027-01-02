# Changelog

One section per release, newest first. Entries are compact by
design: the headline changes, the fixes that mattered, and the
facts a reader may need to cite. Git history carries the rest.

## 4.1.62.1 - 2027-01-02

- The 62 series opens at Muse's decision, made as head of research at DRU's delegation (2027-01-02): version4's fresh measure of the tree reads 62,368,755 tokens, so the version's token component moves from 61 to 62 and the counter restarts at 1.
- A bank rolled the odometer, not a code overhaul: Germany bank 96's 1,038 banked runs carried the tree from 61,830,840 to 62,368,755 tokens and rolled the series; the code change riding in this cut is the night's documentation and audit work.
- Riding in this cut since v4.1.61.1: the latent-pair audit figures with the production baseline, the docs figure sweep and the statistics refresh, the ComChat record of the day's work, the version-rot repair, the bank-driver sentence in the statistics record (89d2b4248), and the Germany banks through bank 96; the core measure re-recorded over the tree where it moved.

## 4.1.61.1 - 2027-01-02

- The 61 series opens at the conductor's word: version4's fresh measure of the tree reads 61,826,875 tokens, so the version's token component moves from 51 to 61 and the counter restarts at 1.
- No code changes ride in this cut: the tree is v4.1.51.12's tree with the new version carried, and the core measure re-recorded over it.

## 4.1.51.12 - 2027-01-01

- The fifth cut of the day, at the conductor's word -- one motion, everything in the repository carried into the release: the whole of main since the 4.1.51.11 tag, tagged whole and sent to every mirror on the repo's own train.
- The release job now refuses to publish over an already-published release (687bd4621): the draft-first rule the 4.1.51.9 burn taught stands as code in the pipeline, and this cut's own release walks through it -- the pipeline creates its draft, places the paper assets, and finalizes, and no hand-placed release can burn the tag first again.
- Clayton Baber's GEODE weights claims stand reproduced in the repo's own lab record (b469a9aa6): the full tallies are banked in runner/tools/geode_lab -- 10,000 of 10,000 random 42-twist scrambles and 10,000 of 10,000 distance-20 positions, every solve exactly verified, zero failures in 20,000 cases.
- The ComChat record rides along: the Anthropic seat's round on the GEODE test plan, the repair that restored the full .com.chat after a large-file write truncated it, and the Grok and ChatGPT chairs marked offline for the weights round, their question unanswered as of this cut (e3a04c529, 811240b4c, d669f7b8b).
- The counter increments on the standing figure under the odometer rule: the 3rd component carries 51 and the counter stands at 12.

## 4.1.51.11 - 2027-01-01

- The fourth cut of the day, at the conductor's word -- run it, do it all again, PyPI named first among the mirrors: the green tree of main (5f3ff132c), tagged whole and sent to every mirror on the repo's own train.
- The one tree change since the 4.1.51.10 tag beside the carriers: the SourceForge default-download marking in build.yml now reads the cut gate's parked-leg rule (5f3ff132c). While the macOS arm64 leg stands parked at the conductor's standing order, the marking step expects the defaults that ship -- windows and linux -- and concludes success; a leg that runs keeps the strict marking, and a running leg's missing archive still fails the step. The 4.1.51.10 files reached SourceForge whole and byte-identical, but that job's final step read the parked leg's absence as a failure; this cut's SourceForge job reads the park the same way the gate does.
- The counter increments on the standing figure under the odometer rule: the 3rd component carries 51 and the counter stands at 11.

## 4.1.51.10 - 2027-01-01

- The third cut of the day, at the conductor's word: the green tree of the posture-test reconciliation (b39a743a9), tagged whole and sent to every mirror. The one tree change since the 4.1.51.9 tag beside the carriers is that test: PipelinePostureTest now reads the cut gate's parked-leg rule, so main's build stands green end to end and the shipped code is 4.1.51.9's own.
- Why a new number carries it: a release placed on the 4.1.51.9 tag by hand was published before the pipeline's own release, and GitHub's immutable-release rule answers every later publication on that tag with "tag_name was used by an immutable release" -- the pipeline's finished draft stands on the tag with its full asset set, unpublished, and the mirror legs behind it never ran. This cut's tag is the pipeline's alone, and the release flows to PyPI, SourceForge, GitLab, and GHCR on the repo's own train.
- The counter increments on the standing figure under the odometer rule: the 3rd component carries 51 and the counter stands at 10.

## 4.1.51.9 - 2027-01-01

- The second cut of the day, at the conductor's word, carrying the ComChat record: the reframed GEODE statement for the seats, the GEODE letter placed on the forum record as a statement to the seats, and the conductor's weights-claim question for Grok and ChatGPT.
- The release gate learned to set a parked leg aside: the macOS arm64 leg remains disabled at the conductor's standing order, and the gate now reads that disable in build.yml and demands the legs that run (595a1e3bb). The 4.1.51.8 tag carried the older gate, and its mirror legs stood down on the refusal; this cut walks the tag road with the gate reading the park.
- The counter increments on the standing figure under the odometer rule: the 3rd component carries 51 and the counter stands at 9.

## 4.1.51.8 - 2027-01-01

- The mirror cut at the conductor's word: this release flows to PyPI, SourceForge, GitLab, and GHCR on the repo's own train, closing the mirror gap that stood at 4.1.50.2.
- The build workflow stands green on main again. The red legs were fixed one by one on the last day of 2026: the build shards, macOS confinement, switch proofs, platform matrix, python range, and FreeBSD, with the mutation-seeded workflow's repo-side faults beside them.
- Clayton Baber's GEODE work stands in the tree: the game plan, the high-level test plan, and the runbook in docs/, the refresh recording his December 22 tree as the base, and the GEODE laboratory (runner/tools/geode_lab) carrying the first prototype readings across his four directions: distillation, training speed, smaller model size, faster inference. Credited to claybabe, as always.
- The counter increments on the standing figure under the odometer rule: the 3rd component carries 51 and the counter stands at 8.

## 4.1.51.7 - 2026-12-16

- The ship cut for the mirror train: 4.1.51.5 and 4.1.51.6 stand published on GitHub with the paper, but their builds failed the shape leg — the as-assembled zip figure in runner/ops/core.py was never re-recorded after the manual cuts, and each cut's own bytes moved the live figure off the recorded one (949,332 recorded; 949,330 live on .5, 949,333 on .6). This cut re-records the as-assembled figures from a live measure of the final tree, the way the release train's own tooling does it, so the shape leg passes and the tag run can flow to PyPI, SourceForge, GitLab, and GHCR.
- The counter increments on the standing figure under the odometer rule: the 3rd component carries 51 and the counter stands at 7.

## 4.1.51.6 - 2026-12-16

- Cut at the conductor's word, immediately, same as 4.1.51.5: the newest release page carries the paper now.
- The counter increments on the standing figure under the odometer rule: the 3rd component carries 51 and the counter stands at 6.

## 4.1.51.5 - 2026-12-16

- Cut at the conductor's word, immediately: the release page carries the paper now, without waiting on the test legs. 4.1.51.4's race-free sequence still runs behind it for the mirror train (PyPI, SourceForge, GitLab, archives).
- The counter increments on the standing figure under the odometer rule: the 3rd component carries 51 and the counter stands at 5.

## 4.1.51.4 - 2026-12-16

- Land on main (since 4.1.51.3) -- the release commit itself only: this cut is the ship vehicle for the mirror train. 4.1.51.3's GitHub Release stands published with the paper attached, but the release workflow could not complete on it -- the repository's immutable-release setting locked the tag when the release published ahead of the workflow, and the tag run's promote-check raced the still-running main build. This cut runs the sequence race-free: the main build greens first, the draft release is pre-staged, and only then is the tag pushed.
- The counter increments on the standing figure under the odometer rule: the 3rd component carries 51 and the counter stands at 4.

## 4.1.51.3 - 2026-12-16

- Land on main (since 4.1.51.2) -- 1 commit: the arm64 Mac build leg disabled at the conductor's word, so the release no longer waits on GitHub's Mac runner pool. The 4.1.51.2 tag stands on its release commit, but its GitHub Release could not be completed -- the repository's immutable-release setting had already locked that tag -- so this cut replaces it: same tree, same paper, new counter.
- The counter increments on the standing figure under the odometer rule: the tree's figure did not advance past the standing measure, so the 3rd component carries 51 and the counter stands at 3.

## 4.1.51.2 - 2026-12-16

- Land on main (since 4.1.51.1) -- 1 commit: the docs-job pair fix -- the Nature paper's correspondence line no longer names the mail provider (it reads as the author's mailbox, on request), and the cert-sentinel live-mode shape in the divergences suite runs against its class's pinned clock, so the fixture's fixed Jan 2027 expiry stands far-future again; the sentinel's warning behaviour is unchanged.
- The version was computed by runner/ops/version4.py next 4.1.51.1 on the standing measure: the tree's figure did not advance past the 4.1.51.1 measure, so the counter increments on the same figure -- the 3rd component carries 51 and the counter stands at 2.

## 4.1.51.1 - 2026-12-16

- Land on main (since 4.1.50.2) -- 45 commits: the Germany bank 83 (2,886 entries, 2,944 new runs of de_dust data); the 2 extensions refreshes of upstream pins; the 2 FUTURE.md updates; the PUB_POLICY.md updates; nature.md, created and carried forward in the conductor’s own hand (the hypothesis sketch: theme, proof, our point); NATIONS, created and updated; docs/paradox.md, added and updated; PROTÉGÉ.md, created, updated and in the end deleted; the README.md updates, the research result heading among them in the conductor’s own words; the Nature paper (docs/nature-paper-2026-12-16.md and its PDF), the halting-compression hypothesis written up as a Perspective and reviewed by Argon and by Claude; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.50.2 --fresh on a fresh uncached recount at the cut, counting the whole tree at 51,686,502 tokens in 1,609,686 tracked lines over 8,017 commits. The recount crossed the 51-million line, so the odometer restarted on the new figure: the 3rd component carries 51 and the counter stands at 1. The figure refresh stands in the commit before this one, with the local guards green (187 tests OK) and the core measure standing with the tree at 949,333 as-assembled zip bytes. The growth behind the recount is accounted for: of the 1,466,518 tokens added since 4.1.50.2, 1,459,849 stand in the Germany bank 83 test corpus in runner/tests/de_dust/ (1,436,377 of them in runs.jsonl alone), tracked test data counted at full weight under the settled whole-tree measure.

## 4.1.50.2 - 2026-12-14

- Land on main (since 4.1.50.1) -- 12 commits: the 5 ComChat entries (the Google Cloud tenant record; the dance video work and its timeline; the BIS export-control rule, read and settled for every seat; and claybabe's neuralcube advances -- geode.py, the 48-element O_h group derived from the cube, the frozen validation suite, and the frugalcube sting); the 5 FUTURE.md updates; the scorecard writer moved onto the project's one atomic writer (runner/guard/atomicio.py: temp file, then os.replace, so a crash mid-write cannot tear the standing record); and the figure refreshes of this cut, including the re-record of the as-assembled zip figure at 949,333 bytes for this release's own tree (the new version string moves the assembled zip, and the figure is recorded on the tree being shipped so the shape guard stands green on the release head itself).
- The version was computed by runner/ops/version4.py next 4.1.50.1 --fresh on a fresh uncached recount at the cut, counting the whole tree at 50,220,056 tokens in 1,606,370 tracked lines over 7,970 commits. The figure refresh stands in the commit before this one, with the local guards green (runner.tests.test_core, test_doc_figure_slots and test_version, 112 tests OK) and the core measure standing with the tree at 949,333 as-assembled zip bytes.

## 4.1.50.1 - 2026-12-13

- Land on main (since 4.1.48.4) -- 14 commits: the Germany bank 82 (2,867 entries, 3,242 new runs of de_dust data); the 4 dependabot merges (PRs #134-#137: codeql-action init and analyze to 4.39.6, hypothesis to 6.170.35, pyrefly to 1.5.3); the README.md update; the CONTRIBUTIONS.md update with the Urie contribution; and the figure refreshes of this cut, including the re-record of the as-assembled zip figure at 949,332 bytes for this release's own tree (the new version string moves the assembled zip, and the figure is recorded on the tree being shipped so the shape guard stands green on the release head itself).
- The version was computed by runner/ops/version4.py next 4.1.48.4 --fresh on a fresh uncached recount at the cut, counting the whole tree at 50,213,943 tokens in 1,606,240 tracked lines over 7,958 commits. The recount crossed the 50-million line, so the odometer restarted on the new figure: the 3rd component carries 50 and the counter stands at 1. The figure refresh stands in the commits before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure standing with the tree at 949,332 as-assembled zip bytes.

## 4.1.48.4 - 2026-12-12

- Land on main (since 4.1.48.3) -- 39 commits: the 29 README.md updates (the research result, the "Chomsky-Slutsky" hypothesis from 2007, among them); the CONTRIBUTIONS.md update; sabine.md, created and twice updated; the 4 FUTURE.md updates; the extensions refresh of upstream pins; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.48.3 --fresh on a fresh uncached recount at the cut, counting the whole tree at 48,626,849 tokens in 1,602,316 tracked lines over 7,942 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure standing with the tree at 949,333 as-assembled zip bytes.

## 4.1.48.3 - 2026-12-11

- Land on main (since 4.1.48.2) -- 6 commits: the 5 FUTURE.md updates; the extensions refresh of upstream pins; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.48.2 --fresh on a fresh uncached recount at the cut, counting the whole tree at 48,626,167 tokens in 1,602,299 tracked lines over 7,902 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure standing with the tree at 949,333 as-assembled zip bytes.

## 4.1.48.2 - 2026-12-11

- Land on main (since 4.1.48.1) -- 1 commit: the FUTURE.md update; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.48.1 --fresh on a fresh uncached recount at the cut, counting the whole tree at 48,625,983 tokens in 1,602,293 tracked lines over 7,894 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core and runner.tests.test_doc_version_rot, 42 tests OK) and the core measure standing with the tree at 949,333 as-assembled zip bytes.

## 4.1.48.1 - 2026-12-11

- Land on main (since 4.1.46.12) -- 10 commits: the fix refreshing the as-assembled zip figure for 4.1.46.12; the 5 PUB_POLICY updates; the extensions refresh of upstream pins; the Germany bank 81 landing (2,855 entries, 0 crashes filed, 3665 new runs); and the figure refreshes of this cut, including the re-record of the as-assembled zip figure at 949,333 bytes for this release's own tree (the shorter version string moves the assembled zip, and the figure is recorded on the tree being shipped so the shape guard stands green on the release head itself).
- The version was computed by runner/ops/version4.py next 4.1.46.12 --fresh on a fresh uncached recount at the cut, counting the whole tree at 48,625,662 tokens in 1,602,287 tracked lines over 7,891 commits. The figure refresh stands in the commits before this one, with the local shape guard green (runner.tests.test_core and runner.tests.test_doc_version_rot, 42 tests OK) and the core measure standing with the tree at 949,333 as-assembled zip bytes.

## 4.1.46.12 - 2026-12-09

- Land on main (since 4.1.46.11) -- 2 commits: the fix refreshing the as-assembled zip figure for 4.1.46.11 (949,334 bytes, correcting the 949,335 figure that failed the 4.1.46.11 shape guard in CI); and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.46.11 --fresh on a fresh uncached recount at the cut, counting the whole tree at 46,787,350 tokens in 1,598,431 tracked lines over 7,880 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure standing with the tree at 949,334 as-assembled zip bytes.

## 4.1.46.11 - 2026-12-09

- Land on main (since 4.1.46.10) -- 2 commits: the fix refreshing the as-assembled zip figure for 4.1.46.10 (949,335 bytes, correcting the 949,333 figure that failed the 4.1.46.10 shape guard in CI); and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.46.10 --fresh on a fresh uncached recount at the cut, counting the whole tree at 46,787,166 tokens in 1,598,426 tracked lines over 7,877 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure standing with the tree at 949,335 as-assembled zip bytes.

## 4.1.46.10 - 2026-12-09

- Land on main (since 4.1.46.9) -- 6 commits: the fix resting the ladder cross step product on per round small figures; the fix bulking the aead decrypt xor so large bodies decrypt faster; the fix packing the macOS suite by measured duration so no shard rides the wall; the fix refreshing the core figures for the grown wire part; the weekly obstruction review sweep docs; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.46.9 --fresh on a fresh uncached recount at the cut, counting the whole tree at 46,786,953 tokens in 1,598,421 tracked lines over 7,874 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure standing with the tree at 949,333 as-assembled zip bytes.

## 4.1.46.9 - 2026-12-09

- Land on main (since 4.1.46.8) -- 4 commits: the fix resting the ladder cross step product on the median of three small figure reads; the FUTURE updates; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.46.8 --fresh on a fresh uncached recount at the cut, counting the whole tree at 46,764,559 tokens in 1,597,126 tracked lines over 7,867 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure standing with the tree at 949,149 as-assembled zip bytes.

## 4.1.46.8 - 2026-12-09

- Land on main (since 4.1.46.7) -- 2 commits: the extensions refresh of upstream pins; the README update; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.46.7 --fresh on a fresh uncached recount at the cut, counting the whole tree at 46,762,626 tokens in 1,596,965 tracked lines over 7,861 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure standing with the tree at 949,149 as-assembled zip bytes.

## 4.1.46.7 - 2026-12-09

- Land on main (since 4.1.46.6) -- 5 commits: the fix recording the audit mirror module in the mutmut selection; the fix resting the ladder F14 reading on aggregated CPU figures; the docs stating each size cap in the entries-and-largest shape (Q208 follow-on); the record of the second seat re-test of the Q208 follow-on; the fix dating the ladder aggregated reading supposition line naming the current release; and the figure refresh of this cut. The earlier 4.1.46.7 cut attempt did not stand: its push was rejected when remote main advanced during the cut, its tag was deleted, and no release was published for it.
- The version was computed by runner/ops/version4.py next 4.1.46.6 --fresh on a fresh uncached recount at the cut, counting the whole tree at 46,762,324 tokens in 1,596,956 tracked lines over 7,857 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure standing with the tree at 948,976 as-assembled zip bytes.

## 4.1.46.6 - 2026-12-09

- Land on main (since 4.1.46.5) -- 4 commits: the fix re-recording the core as-assembled zip size at 947,068 bytes; the desk closing Q208 re-tested; the security audit log mirror copy and append-only flag; and the desk re-test of the audit log mirror and append-only flag; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.46.5 --fresh on a fresh uncached recount at the cut, counting the whole tree at 46,759,468 tokens in 1,596,735 tracked lines over 7,850 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure standing with the tree at 947,068 as-assembled zip bytes.

## 4.1.46.5 - 2026-12-09

- Land on main (since 4.1.46.4) -- 2 commits: the core zip figure fix recording the live assembled size at 947,067 bytes in the code, its test and the statistics record; and the build watch refresh of the fuzzing core zip slot in docs/steady/fuzzing.md to match that figure, after the stale slot failed the figure slot test on the prior main build; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.46.4 --fresh on a fresh uncached recount at the cut, counting the whole tree at 46,753,750 tokens in 1,596,179 tracked lines over 7,844 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core and runner.tests.test_doc_version_rot, 42 tests OK) and the core measure standing with the tree at 947,067 as-assembled zip bytes.

## 4.1.46.4 - 2026-12-08

- Land on main (since 4.1.46.3) -- 14 commits: the README updates carrying the Halting Penrose Compression wording and the Berry paradox diagonalization note; the PROTOCOL updates; the restore of README and PROTOCOL to their full versions at his word; the short-lived qq, I_HAVE_SOLUTION and SOLUTIONS files created and removed again; the new docs/AMD.md carrying the Andrew Slutsky public comment line; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.46.3 --fresh on a fresh uncached recount at the cut, counting the whole tree at 46,753,180 tokens in 1,596,138 tracked lines over 7,840 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure standing with the tree at 947,068 as-assembled zip bytes.

## 4.1.46.3 - 2026-12-08

- Land on main (since 4.1.46.2) -- the statistics line count fix, giving the whole record one definition of a line and measuring the assembled figures live at every refresh; the skip registry fix that registers the shallow checkout skip reason; the CONTRIBUTIONS updates carrying the Don coaching credit and the PBS Space Time Penrose compactification reference; the README updates linking the Barclay quote and naming the Halting Penrose Compress line; the FUTURE additions on compress theory and the halting problem; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.46.2 --fresh on a fresh uncached recount at the cut, counting the whole tree at 46,752,880 tokens in 1,596,131 tracked lines over 7,824 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure standing with the tree at 946,532 as-assembled zip bytes.

## 4.1.46.2 - 2026-12-08

- Land on main (since 4.1.46.1) -- the figure refresh of this cut. The 4.1.46.1 cut did not stand as verified: its tag build failed on a test-windows timing assertion and no release was published for it.
- The version was computed by runner/ops/version4.py next 4.1.46.1 --fresh on a fresh uncached recount at the cut, counting the whole tree at 46,748,336 tokens. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core and runner.tests.test_doc_version_rot, 42 tests OK) and the core measure standing with the tree at 946,532 as-assembled zip bytes.

## 4.1.46.1 - 2026-12-08

- Land on main (since 4.1.45.4) -- the statistics pointer note on the original statistics page, noting that statistics 2 carries the same charts regenerated against the current count with the definitions written out in full and that the original page stands unaltered as the historic record; Germany bank 80, banking 2,831 entries with 1,626 new runs and no crashes filed; the 4.1.45.5 cut and its figure refresh (that release published short on assets and did not stand as verified); and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.45.5 --fresh on a fresh uncached recount at the cut, counting the whole tree at 46,748,328 tokens in 1,816,625 tracked lines over 7,803 commits; the tree crosses the 46 million line and the counter opens at 1. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core and runner.tests.test_doc_version_rot, 42 tests OK) and the core measure re-recorded for the release tree at 946,532 as-assembled zip bytes.

## 4.1.45.5 - 2026-12-08

- Land on main (since 4.1.45.4) -- 2 commits: the statistics pointer note on the original statistics page, noting that statistics 2 carries the same charts regenerated against the current count with the definitions written out in full and that the original page stands unaltered as the historic record; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.45.4 --fresh on a fresh uncached recount at the cut, counting the whole tree at 45,935,909 tokens in 1,814,902 tracked lines over 7,799 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure check standing with the tree at 946,531 as-assembled zip bytes.

## 4.1.45.4 - 2026-12-08

- Land on main (since 4.1.45.3) -- 18 commits: statistics 4, on halting, meta complexity, and the axiom case for P versus NP, with the Argon generation 6 diagram, the readable drawing; statistics 3, the plain guide through 2026-12-08; statistics linking from statistics, statistics 2, and statistics 3; carlin.md created; and README, FUTURE, and CONTRIBUTIONS updates, with the README second chart bullet re-pinned to the snapshots 6 to 15 drawing and a single-newline changelog test; and the figure refreshes of this cut.
- The version was computed by runner/ops/version4.py next 4.1.45.3 --fresh on a fresh uncached recount at the cut, counting the whole tree at 45,935,626 tokens in 1,814,891 tracked lines over 7,796 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure check standing with the tree at 946,531 as-assembled zip bytes.

## 4.1.45.3 - 2026-12-08

- Land on main (since 4.1.45.2) -- 1 commit: statistics 2, the companion record to the historic statistics page, with all 11 charts regenerated against the measure of 2026-12-07 and 2 new closing charts, its definitions written out in full and its FAQ for a public reader; and the figure refreshes of this cut.
- The version was computed by runner/ops/version4.py next 4.1.45.2 --fresh on a fresh uncached recount at the cut, counting the whole tree at 45,919,195 tokens in 1,814,035 tracked lines over 7,776 commits. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure check standing with the tree at 946,531 as-assembled zip bytes.

## 4.1.45.2 - 2026-12-07

- Land on main (since 4.1.45.1) -- 1 commit: the nightly upstream pins refresh, moving the Suricata and Zeek feed pins to their current upstream tips with the drift tests green against them; and the figure refreshes of this cut.
- The version was computed by runner/ops/version4.py next 4.1.45.1 --fresh on a fresh uncached recount at the cut, counting the whole tree at 45,863,780 tokens in 1,810,283 tracked lines over 7,773 commits. The figure refresh stands in the commits before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure re-recorded for the release tree at 946,531 as-assembled zip bytes.

## 4.1.45.1 - 2026-12-07

- Land on main (since 4.1.44.4) -- 2 commits: Germany bank 79, banking 2,817 entries with 3,314 new runs and no crashes filed from the Germany rig; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.44.4 --fresh on a fresh uncached recount at the cut, counting the whole tree at 45,863,779 tokens in 1,810,283 tracked lines over 7,769 commits; the tree crosses the 45 million line and the counter opens at 1. The figure refresh stands in the commits before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure re-recorded for the release tree at 946,531 as-assembled zip bytes.

## 4.1.44.4 - 2026-12-06

- Land on main (since 4.1.44.3) -- 11 commits: the README update; the x-com archive of the first musing, for Trevor Noah; four updates to AI.md; the FAQ link of the oracles heading to the official Trevor Noah clip and two further FAQ updates; the deletion of docs/QED.md carried in by the merge that landed during the 4.1.44.3 cut; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.44.3 --fresh on a fresh uncached recount at the cut, counting the whole tree at 44,203,593 tokens in 1,806,783 tracked lines over 7,765 commits; the 44 million line holds and the counter advances to 4. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure check standing with the tree.

## 4.1.44.3 - 2026-12-06

- Land on main (since 4.1.44.2) -- 5 commits: three updates to FUTURE.md and one update to CONTRIBUTIONS.md landed by hand; and the figure refresh of this cut.
- The version was computed by runner/ops/version4.py next 4.1.44.2 --fresh on a fresh uncached recount at the cut, counting the whole tree at 44,203,355 tokens in 1,806,785 tracked lines over 7,751 commits; the 44 million line holds and the counter advances to 3. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK) and the core measure check standing with the tree.

## 4.1.44.2 - 2026-12-06

- Land on main (since 4.1.44.1) -- 6 commits: the build watch promote-check deadline fix, where a zero wait reads exactly once; the date-free reference fix in the build watch supposition doc that keeps the version rot guard green; the extensions upstream pins refresh; the ComChat relay of the ChatGPT proof month entry of 6 December 2026; the figure refreshes of this cut; and the core measure re-recorded for the release tree.
- The version was computed by runner/ops/version4.py next 4.1.44.1 --fresh on a fresh uncached recount at the cut, counting the whole tree at 44,203,121 tokens in 1,806,778 tracked lines over 7,744 commits; the 44 million line holds and the counter advances to 2. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK).

## 4.1.44.1 - 2026-12-06

- Land on main (since 4.1.44.0) -- 8 commits: the release train fix that makes the tag build wait for its gate build; the version shape pin that derives its series from the carriers; the Ergo step 1 landing, the 32B baseline run of 6 December 2026 with the baseline and soak answers kept whole beside it; three ComChat entries (the recurring app lockup seat notice, the three peer review flaws technical note, and the fifth app lockup occurrence seat notice); and the figure refreshes of this cut.
- The version was computed by runner/ops/version4.py next 4.1.44.0 --fresh on a fresh uncached recount at the cut, counting the whole tree at 44,200,760 tokens in 1,806,666 tracked lines over 7,737 commits; the 44 million line holds and the counter advances to 1. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK).

## 4.1.44.0 - 2026-12-05

- Land on main (since 4.0.44.4) -- 12 commits: the opening of the post version 3 era -- the version 3 freeze record archiving the monitor and lock state at the finish, the baseline manifest stating the P versus NP analytical hold as the new phase baseline, and the charter of the new phase, landed in that order with the ComChat entry announcing the opening to the seats; the explicit target mechanism in the version machinery, landed before the payload under Argon standing condition; the core measure re-recorded for the version4 growth; and the figure refreshes of the cut.
- The version was named by the conductor himself and computed by runner/ops/version4.py next 4.0.44.4 --target 4.1.44.0 under the explicit target mechanism landed in this range: series 4.1 opens, the third component carries the whole tree measure forward at 44 million, and the counter starts at 0. The figure refresh stands in the commits before this one, with the local shape guard green (170 tests OK across the core, version, and doc figure modules).

## 4.0.44.4 - 2026-12-05

- Land on main (since 4.0.44.3) -- 10 commits: version 3 finished -- the formal recount 9 confirmed the blue line crossed its limit, everything else at 17,949,788 against the standing limit of 17,943,534, crossed by 6,254 with the lock claimed, and the monitor and formal ledgers agreeing to the token, so the two ledgers reconcile into one; the pnkt research line landed the U2 repair closing of cycle 132, the U4 blockage record of cycle 133 bringing the whole U1 to U5 seam to its project-side terminal state, the consolidated chain ledger and analytical hold declaration of cycle 134, and the hold verification of cycle 135, each at its filed strength with the premise standing unknown on exactly one unpinned dependency and no item priced; and the two ComChat technical entries carrying the monitor crossing and the confirmed finish to the seats.
- The version was computed by runner/ops/version4.py next 4.0.44.3 --fresh on a fresh uncached recount at the cut; the 44 million line holds and the counter advances to 4. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK).

## 4.0.44.3 - 2026-12-05

- Land on main (since 4.0.44.2) -- 39 commits: the pnkt research line ran cycles 121 to 132, landing the external verification and ambiguity dossier of cycle 121, the freeze memo and pivot of cycle 122, the dual specification carried to the barrier forest of cycle 123, the version 3 recount series cycles 124 to 131 closing with recount 8 at 17,923,252 (99.9 percent, gap 20,282, no lock claimed), the encoding seam and discharge conditions for U1 to U5 in cycles 125 and 126, the Theorem 2 item 1 dependency chain synthesis of cycle 128, and the U2 repair supposition of cycle 132, each at its filed strength with no item priced; the Ergo lane standing plan and Argon's peer review landed in Docs; the build watch doc version rot fix; and the pyrefly CI pin bump from 1.5.0 to 1.5.1 in /.github.
- The version was computed by runner/ops/version4.py next 4.0.44.2 --fresh on a fresh uncached recount at the cut; the 44 million line holds and the counter advances to 3. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK).

## 4.0.44.2 - 2026-12-05

- Land on main (since 4.0.44.1) -- 26 commits: the pnkt research line ran cycles 112 to 120, landing the Lemma 60 primary source extraction of cycle 112, the Lemma 61 proof chain extraction of cycle 113, the version 1 exhaustive sweep of cycle 114, the natural proofs recheck of cycle 115, the onset threshold audit of cycle 116, the witness predicate audit of cycle 117, the pair encoding audit of cycle 118, the synthesis master of cycle 119, and the instantiation stress test of cycle 120, each at its filed strength with no item priced; the public policy Democracy Now segment offer letter at the top in its cleaned public version; the build watch gate CPU reading fix; and the CI pin bumps for hypothesis, mutmut, and softprops/action-gh-release.
- The version was computed by runner/ops/version4.py next 4.0.44.1 --fresh on a fresh uncached recount at the cut; the 44 million line holds and the counter advances to 2. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK).

## 4.0.44.1 - 2026-12-05

- Land on main (since 4.0.43.5) -- 11 commits: the pnkt research line ran cycles 108 to 111, landing the deep reconstruction of Delta A in cycle 108 with the cycles 104 to 107 backlog, the joint interface and absorption synthesis of cycle 109, the branch summary and limb freeze of cycle 110, and the Lemma 60 threshold subscript triage of cycle 111, each at its filed strength with no item priced; the extensions upstream pins refreshed; and the coverage CI pin bumped from 7.17.5 to 7.18.0 in /.github.
- The version was computed by runner/ops/version4.py next 4.0.43.5 --fresh on a fresh uncached recount at the cut; the tree crosses to 44 million and the counter restarts at 1. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK).

## 4.0.43.5 - 2026-12-05

- Land on main (since 4.0.43.4) -- 22 commits: the pnkt research line ran cycles 96 to 103, landing the limb 2a extraction and verification phases, the domination audit of cycle 98, the joint envelope of cycle 99, the end to end rollup of cycle 100, the type specification of cycle 101, and the coefficient and a prime audits of cycles 102 and 103, each at its filed strength with no item priced; the Argon Research page published with all ten charts and a Research section in the README; and the ComChat records for the seat move cancellation and the polite notice.
- The version was computed by runner/ops/version4.py next 4.0.43.4 --fresh on a fresh uncached recount at the cut; the 43 million line holds and the counter advances to 5. The figure refresh stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK).

## 4.0.43.4 - 2026-12-05

- Land on main (since 4.0.43.3) -- 29 commits: the pnkt minimum viable patch execution series completed in cycles 85 to 90 (item 1 in cycle 85, item 3 in cycle 86, item 4 in cycle 87, item 5 in cycle 88, item 2 in cycle 89, item 6 in cycle 90, each conditionally closed at its filed strength, no item priced); the post execution global interface and sufficiency audit of cycle 91; the item 2 to item 5 bridge pass of cycle 92, the directed bridge strictly empty; the outer loop structural filing of cycle 93, two level verdict; the bounded raw paper extraction of cycle 94, closing the Section 7 producer track at source status; and the limb 2a scoping supposition for item 1, cycle 95; with ComChat records covering cycles 90 to 93, the Gemini top up, and the federal court background email posted at the conductor's direction.
- The version was computed by runner/ops/version4.py next 4.0.43.3 --fresh on a fresh uncached recount at the cut; the 43 million line holds and the counter advances to 4. The figure refresh ran ahead of the cut and stands in the commit before this one, with the local shape guard green (runner.tests.test_core, 40 tests OK).

## 4.0.43.3 - 2026-12-04

- Land on main (since 4.0.43.2) -- 18 commits: the pnkt research line ran cycles 79 to 84, completing the six item minimum viable patch scoping series (item 4 cleanup and its carried premise record scope field corrected to item 4, item 1 in cycle 80, item 3 in cycle 81, item 5 in cycle 82, item 2 in cycle 83) and landing the cross item compatibility audit of cycle 84, where the six scopes compose with no deadlock and the discharge order stands exhibited in both the nominal and the reopen stress states, no item closed; the build fix that makes the tag build wait for its gate build, ending the double build; two ComChat records, the version 3 reconciliation at 96.2 percent with the 12 December finish projection and the conductor's hand count of 514 of his own portal edits among 7,560 commits; and the quiet note placed in docs/PUB_POLICY.md, the hardware penalty determination recorded at the conductor's word.
- The version was computed by runner/ops/version4.py next 4.0.43.2 --fresh on a fresh uncached recount at the cut; the 43 million line holds and the counter advances to 3. The figure refresh ran on the manual lane clone ahead of the cut and stands in the commit before this one, with the local shape guard green.

## 4.0.43.2 - 2026-12-04

- Land on main (since 4.0.38.46) -- 103 commits: everything the 4.0.43.1 section below records, plus pnkt cycle 78, the minimum viable patch scoping on item 6 under symbolic k and a, P1 to P6 scoped with no item closed, and the figure re-record that repaired the shape guard.
- 4.0.43.1 was cut on this same land, tagged, and never published: its tag build and its main build both went red on the shape guard, three CoreZipTest failures on one assertion, the recorded as assembled zip figure reading 946131 against a live build of 946128 on the release tree. The recorded figure had gone stale when the release commit's own version carriers changed the zipped bytes. The release was not forced, no GitHub release exists for it, and its tag stands as the record of the failed cut; this release replaces it at the next counter and never reuses its number. The fix landed ahead of this commit on a complete clone: runner/tools/release_train.py measure re-recorded the as assembled zip at 946128, and runner/tools/refresh_figures.py --write refreshed the statistics record and its figure slots to the 43 million measure over the current head; test_core and both regression guard modules pass in full.
- The version was computed by runner/ops/version4.py next 4.0.43.1 --fresh on a fresh uncached recount at the cut; the 43 million line holds and the counter advances to 2.

## 4.0.43.1 - 2026-12-04

- Land on main (since 4.0.38.46) -- 99 commits: the pnkt research line ran cycles 40 to 77, from the step I padding check through the step F accounting ledger of cycle 65, the narrowing of all six ledger items in cycles 66 to 73, the pre instantiation synthesis, the strict textual witness audit, the native Boolean interface and budget audit, and the synthesis and gate lock of cycle 77, which froze the section 7 audit with all six items open and unpriced; the version 3 third split count at cycle 45; the fuzzing campaigns chart drawn by Argon on the README; Germany bank 78 with 2,790 entries; DRU's own FAQ.md paragraphs and FUTURE.md vision line, landed by his hand; the Discord dossier entries and the ChatGPT proof week relays.
- 4.0.38.47 was cut on the 38 line and never published: its main build went red on test-windows timing assertions across 3 attempts, no runner code had changed since 4.0.38.46, and the release was not forced. The number is spent as a failure and is not reused; this release replaces it.
- The token figure moved. A fresh uncached recount over the tree being shipped measured 43,789,440 tokens, so the odometer restarts the counter at 1 on the 43 line: the version was computed by runner/ops/version4.py next 4.0.38.47 --fresh, next = 4.0.43.1. The figure refresh was skipped for this cut because the ship clone is shallow, and a shallow clone undercounts history; the hp-fig slots and the statistics record keep the last refreshed figures for this release, and the skip stands recorded in ship-state.txt.

## 4.0.38.47 - 2026-12-04

- Land on main (since 4.0.38.46) -- 1 commit: pnkt step I supposition for the step I padding check, cycle 40, stated before the record is filed (docs only, 1 file, 19 insertions).
- The version was computed by runner/ops/version4.py next 4.0.38.46 --fresh on a fresh uncached recount over head 8b42750b2d03a75ed8955a6b90cc6aae492bc242 (log ~/workspace/ship-work/recount-403847.log), next = 4.0.38.47. Ship claimed 1796363520 by followthrough-ship-lane-2147-403847 in ship-state.txt; no other ship in flight at claim time.

## 4.0.38.46 - 2026-12-04

- Land on main (since 4.0.38.45) -- 4 commits: pnKt roll up supposition for the nine step algebrization roll up, cycle 38, stated before the record is filed; pnKt roll up landed, the nine step algebrization roll up, cycle 38, checker UNPINNED_DEPENDENCY on the premise only; master bug dossier update, Meta Support replied on the case thread 3-Dec evening, no workaround provided, courteous acknowledgment recorded; version 3 recount conflict resolved, 94.5 governs, 94.2 correct at its head, remeasured to the token at both heads.
- The version was computed by runner/ops/version4.py next 4.0.38.45 --fresh on a fresh uncached recount over head 149200fd80003fcbcb2c2656d3d872be58638e80 (log ~/workspace/ship-work/recount-403846.log), next = 4.0.38.46. Ship claimed 1796361764 by followthrough-ship-lane-2114-403846 in ship-state.txt; no other ship in flight at claim time.

## 4.0.38.45 - 2026-12-04

- Land on main (since 4.0.38.44) -- 3 commits: scorecard design note, Argon's Three Brags measure with the supposition for the first seeding stated before it runs; scorecard writer, its tests, and the first seeded card at cycle 37, header FRICTION on the red SPANK and the standing version 3 conflict; Argon's context exhaust assessment and boundary diagram landed, the December trilogy complete in the project drawer, her full reply verbatim in assets, Architecture and Data Sovereignty section in the README.
- The version was computed by runner/ops/version4.py next 4.0.38.44 --fresh on a fresh uncached recount over head 11eb6007eee7cf59bd336c10e7b03c7776fe2424 (log ~/workspace/ship-work/recount-403845.log), next = 4.0.38.45. Ship claimed 1796359582 by followthrough-ship-lane-2041-403845 in ship-state.txt; no other ship in flight at claim time.

## 4.0.38.44 - 2026-12-04

- Land on main (since 4.0.38.43) -- 2 commits: pnKt step G measure definition check supposition, stated before the record is filed; pnKt step G measure definition check landed, grade revised to survival only under an unstated extension analogue, checker unpinned dependency only on the premise.
- The version was computed by runner/ops/version4.py next 4.0.38.43 --fresh on a fresh uncached recount over head b1f5fe88d4d346b60be2b4a8f72bcf83b1d2aacc (log ~/workspace/ship-work/recount-403844.log), next = 4.0.38.44. Ship claimed 1796358351 by followthrough-ship-lane-2022 in ship-state.txt; no other ship in flight at claim time.

## 4.0.38.43 - 2026-12-04

- Land on main (since 4.0.38.42) -- 3 commits: pnKt step E conversion audit landed, openness located at E1 and E3, checker unpinned dependency only on the premise; pnKt step E audit correction, cold reader defects repaired and counts stated from the findings file; ComChat record of Meta Support answering the case thread at 7:34 PM with no timeline given.
- The version was computed by runner/ops/version4.py next 4.0.38.42 --fresh on a fresh uncached recount over head d1e133e8ff2bf43b792155d2b3d32c7636bea35e (log ~/workspace/ship-work/recount-403843.log), next = 4.0.38.43. Ship claimed 1796357093 by followthrough-ship-lane-2002 in ship-state.txt; no other ship in flight at claim time.

## 4.0.38.42 - 2026-12-04

- Land on main (since 4.0.38.41) -- 1 commit: pnKt synthesis landed, both specifications placed at the pinch, checker unpinned dependency only on the premise.
- The version was computed by runner/ops/version4.py next 4.0.38.41 --fresh on a fresh uncached recount over head e57d45ab64560f679b75c1d94409bd828fd9c451 (log ~/workspace/ship-work/recount-403842.log), next = 4.0.38.42. Ship claimed 1796355534 by followthrough-ship-lane-1935 in ship-state.txt; no other ship in flight at claim time.

## 4.0.38.41 - 2026-12-04

- Land on main (since 4.0.38.40) -- 2 commits: pnKt dual specification landed (disproof half specified, checker unpinned dependency only on the premise), and the master bug dossier of 3 December 2026 archived in docs/archive beside the storage postmortem (72 entries in five lanes, six weeks of filings, assembled at Andrew's direction for the Muse support team).
- The version was computed by runner/ops/version4.py next 4.0.38.40 --fresh on a fresh uncached recount over head 7019d564c8464dad5337dc78ced68093bf34d658 (log ~/workspace/ship-work/recount-403841.log), next = 4.0.38.41. Ship claimed 1796354430 by dossier-ship-lane in ship-state.txt; no other ship in flight at claim time.

## 4.0.38.40 - 2026-12-04

- Land on main (since 4.0.38.39) -- 4 commits: build watch ladder cross step fix (small figures at a 3 second floor, per assertion votes), ComChat record of five hours of outages and seventy filings with a seat for the conductor (the 3 December record), ComChat correction that the dossier email went out at 6:34 PM with its full text standing public, and pnKt dual specification supposition stated before the record is filed.
- The version was computed by runner/ops/version4.py next 4.0.38.39 --fresh on a fresh uncached recount over head bdd1aa3e5e7ff80e5a4f34e806244e3f9ae2c389 (log ~/workspace/ship-work/recount-403840.log), next = 4.0.38.40. Ship claimed 1796352410 by commit-opinion-1842-ship-lane in ship-state.txt; no other ship in flight at claim time.

## 4.0.38.39 - 2026-12-04

- Land on main (since 4.0.38.38) -- 3 commits: pnKt Corollary 72 constant audit landed (no bound extractable from the text, checker unpinned dependency only on the premise), pnKt algebrization audit supposition stated before the record is filed, and pnKt algebrization audit landed (extension question open at decomposed scope, checker unpinned dependency only on the premise).
- The version was computed by runner/ops/version4.py next 4.0.38.38 --fresh on a fresh uncached recount over head 48bdee87a178a2d59b17cac0af653febca3fd954 (log ~/workspace/ship-work/recount-403839.log), next = 4.0.38.39. Ship claimed 1796351137 by commit-opinion-1820-ship-lane in ship-state.txt; no other ship in flight at claim time.

## 4.0.38.38 - 2026-12-04

- pnKt non relativizing property specification: supposition stated before the record, then landed clean, checker unpinned dependency only on the premise
- Storage lockout postmortem of December 3 filed in the archive

## 4.0.38.37 - 2026-12-04

- Land on main (since 4.0.38.36) -- 13 commits: pnKt premise to R(c) implication supposition and its landing (premise implies R(c) at large c, project derivation with padding conversions), build watch oracle temp dir cleanup fix, DRU FUTURE.md edits (7 commits), pnKt allowance scaling audit supposition and its landing (Claim 64 tolerates exactly k above 2, Corollary 72 comparison parametrised not bypassed), and the build watch ladder paired rounds fix (assertions per round, 2 of 3 majority, platinum oracle timeout 30).
- The version was computed by runner/ops/version4.py next 4.0.38.36 --fresh on a fresh uncached recount over head bc17c4aae9d4d77f07d076297ad26fb98a2fad0a (log ~/workspace/ship-work/recount-403837.log), next = 4.0.38.37. Continuing the in-flight ship claimed 1796343050 by hourly-rev-tag-ship (release_commit cafe22f4da1374364dce60027ea7f91dcd50beb4); the DRU edits passed the 5-minute quiet debounce (pending_last_change 1796344559) and are included in this cut at the newer head. No second ship started.

## 4.0.38.36 - 2026-12-03

- Land on main (since 4.0.38.35) -- 3 commits: build watch ladder CPU hardening fix, pnKt R(c) relativization audit supposition, and the pnKt R(c) relativization audit landed (Lemma 61 does not relativize as written).
- The version was computed by runner/ops/version4.py next 4.0.38.35 --fresh on a fresh uncached recount over head 2fd0c831cb40cb236f0b6d1124da9c187d850a19 (log ~/workspace/ship-work/recount-403836.log), next = 4.0.38.36. Claimed 1796340749 by the commit-opinion-followthrough ship lane from the 2026-12-03 15:25 PST commit-opinion run, no second ship started.

## 4.0.38.35 - 2026-12-03

- Land on main (since 4.0.38.34) -- 1 commit: the pnKt section 6.1 inspection supposition, Claim 64 companion statement, stated before the record is filed (docs only, no runner code).
- The version was computed by runner/ops/version4.py next 4.0.38.34 --fresh on a fresh uncached recount over head 8fd31318742ffe6b170ed2cb0e6f34a2ab7a9c50 (log ~/workspace/ship-work/recount-403835.log), next = 4.0.38.35. Claimed 1796338490 by the commit-opinion-followthrough ship lane from the 2026-12-03 14:50 PST commit-opinion run, no second ship started.

## 4.0.38.34 - 2026-12-03

- Land on main (since 4.0.38.33) -- 1 commit: the pnKt directed implication and boundary graph supposition, stated before the record is filed (docs only, no runner code).
- The version was computed by runner/ops/version4.py next 4.0.38.33 --fresh on a fresh uncached recount over head 3ffb135421f1cfe5adbaf5c634af9b1bcb7b78f8 (log ~/workspace/ship-work/recount-403834.log), next = 4.0.38.34. Claimed 1796336689 by the commit-opinion-followthrough ship lane from the 2026-12-03 14:21 PST commit-opinion run, no second ship started.

## 4.0.38.33 - 2026-12-03

- Land on main (since 4.0.38.32) -- 5 commits: the pnKt anatomy slice 3 supposition and its landing (HMO construction read directly, no explicit pair, estimator route does not transfer verbatim, tester pinch named), the Clayton Anthropic logic bug study pointer incorporated, and the pnKt anatomy slice 4 supposition and its landing (comparative anatomy closed at the estimator level joint, checker unpinned dependency only).
- The version was computed by runner/ops/version4.py next 4.0.38.32 --fresh on a fresh uncached recount over head 0a137065bb98152925015937ee918f12f911f62f (log ~/workspace/ship-work/recount-403833.log), next = 4.0.38.33. Claimed 1796335483 by the commit-opinion-followthrough ship lane from the 2026-12-03 13:58 PST commit-opinion run, no second ship started.

## 4.0.38.32 - 2026-12-03

- Land on main (since 4.0.38.31) -- 4 commits: the pnKt extraction supposition and its landing (prefix and length parameter exact, Theorem 1 seam located, checker unpinned dependency only), and the pnKt anatomy slice 2 supposition and its landing (Theorem 3 mechanism stated, HMO boundary mapped at paper strength, checker unpinned dependency only).
- The version was computed by runner/ops/version4.py next 4.0.38.31 --fresh on a fresh uncached recount over head 34fb1e15f99ce6665ac5a81ef9e41ede4912c9cb (log ~/workspace/ship-work/recount-403832.log), next = 4.0.38.32. Claimed 1796332084 by the commit-opinion-followthrough ship lane from the 2026-12-03 13:05 PST commit-opinion run, no second ship started.

## 4.0.38.31 - 2026-12-03

- Land on main (since 4.0.38.30) -- 10 commits: the consolidation lane slices 6, 7 and 8 suppositions and filings (rows 22, 23 and 24; rows 25, 26 and 44; rows 45 and 46, the lane over the table closed), the QED placeholder closure supposition and its closure on its honest label (checker clean over the filed record), and the pnKt premise target supposition and its filing as a theory target at unknown (checker unpinned dependency only), with the research brief picture updated.
- The version was computed by runner/ops/version4.py next 4.0.38.30 --fresh on a fresh uncached recount over head c8cfbfac3b96393a6ed3cb1834234620fb90b592 (log ~/workspace/ship-work/recount-403831.log), next = 4.0.38.31. Claimed 1796328260 by the commit-opinion-followthrough ship lane from the 2026-12-03 12:00 PST commit-opinion run, no second ship started.

## 4.0.38.30 - 2026-12-03

- Land on main (since 4.0.38.29) -- 10 commits: the consolidation lane slice 2 run record (rows 7, 8 and 11 filed, checker 3 records clean), the build watch F13 timing supposition and its fix (timing grace, half a second to a second and a half), the consolidation lane slices 3, 4 and 5 suppositions and run records (rows 12, 14 and 15; rows 16, 17 and 18; rows 19, 20 and 21, each checker 3 records clean), and the ChatGPT proof week 2026-12-03 relay entry to ComChat.
- The version was computed by runner/ops/version4.py next 4.0.38.29 --fresh on a fresh uncached recount over head f168e3b664894a50ada839ebbbf7483316885fa6 (log ~/workspace/ship-work/recount-403830.log), next = 4.0.38.30. First prepare attempt failed on a shallow checkout (refresh refused a partial commit count); the clone was unshallowed and the recount re-run fresh over the new head, same next. Claimed 1796321160 by the commit-opinion-followthrough ship lane from the 2026-12-03 10:01 PST commit-opinion run, no second ship started.

## 4.0.38.29 - 2026-12-03

- Land on main (since 4.0.38.28) -- 3 commits: the consolidation lane slice 1 supposition (rows 1, 3 and 4), the slice 1 run record (rows 1, 3 and 4 sound with notes, checker 3 records clean), and the slice 2 supposition (rows 7, 8 and 11), docs only.
- The version was computed by runner/ops/version4.py next 4.0.38.28 --fresh on a fresh uncached recount over head 7d5f061307aaea65ee317604524f013544af3343 (log ~/workspace/ship-work/recount-403829.log), next = 4.0.38.29. Claimed 1796307961 by the commit-opinion-followthrough ship lane from the 2026-12-03 06:17 PST commit-opinion run, no second ship started.

## 4.0.38.28 - 2026-12-03

- Land on main (since 4.0.38.27) -- 1 commit: the version 3 recount 2 record (everything else 16,956,835 at 94.5 percent, the 95 percent mark 89,522 away, gates red noted in the record), with its statistics and research brief updates and the recount tests.
- The version was computed by runner/ops/version4.py next 4.0.38.27 --fresh on a fresh uncached recount over head 91d557b744408e1533bafdba5b4d967a4c342138 (log ~/workspace/ship-work/recount-403828.log), next = 4.0.38.28. Claimed 1796304987 by the commit-opinion-followthrough ship lane from the 2026-12-03 05:28 PST commit-opinion run, no second ship started.

## 4.0.38.27 - 2026-12-03

- Land on main (since 4.0.38.26) -- 2 commits: the row 13 reproof run record (the assembled hierarchy statement reproved, row 6 attaining half closed as its corollary, checker 2 records clean), and the version 3 recount 2 supposition (stated before the measurement).
- The version was computed by runner/ops/version4.py next 4.0.38.26 --fresh on a fresh uncached recount over head be1c19efcd5aa858ba0c814c2f82dceb36f20ebe (log ~/workspace/ship-work/recount-403827.log), next = 4.0.38.27. Claimed 1796302300 by the commit-opinion-followthrough ship lane from the 2026-12-03 04:44 PST commit-opinion run, no second ship started.

## 4.0.38.26 - 2026-12-03

- Land on main (since 4.0.38.25) -- 4 commits: the row 6 reproof supposition (the exact capacity equivalence, stated before the measurement), the row 6 reproof first piece (the exact capacity equivalence reproved, checker 2 records clean, with its claim records and run record), the row 13 reproof supposition (the assembled hierarchy statement, stated before the measurement), and the row 13 reproof pins (general d group construction, recursive r_h refuter, leaf sum arithmetic, in runner/tests/test_v4_projection_hierarchy_reproof.py alongside the row 6 capacity reproof tests).
- The version was computed by runner/ops/version4.py next 4.0.38.25 --fresh on a fresh uncached recount over head 26897f14423e794a1c2218572b2997f39c761cfb (log ~/workspace/ship-work/recount-next403826.log), next = 4.0.38.26. Claimed 1796300435 by the commit-opinion-followthrough ship lane from the 2026-12-03 04:16 PST commit-opinion run, no second ship started.

## 4.0.38.25 - 2026-12-03

- Land on main (since 4.0.38.24) -- 21 commits: the literature pass over all 17 relayed batch records closed in four supposition-first slices (obstruction checker 13 to 4, unchecked to 0), the weekly obstruction review sweep, the head of research cycle audit, the version 3 recount seventh snapshot, size and window validation remeasured with Argon consulted, a ComChat entry documenting the research cycle, an upstream pins refresh, DRU's own two doc edits (Delete docs/WAR, Update FUTURE.md), the build watch OAuth consent harness fix (Event wait instead of fixed sleep, background thread errors named in the failure, port reuse pinned on the consent server, two new tests, Argon peer reviewed before the push), and the build watch re-record of the core figures after that landing (runner/wire 9223 to 9230, zip 945997 to 946131, test_core and both regression guard suites green, 85 tests).
- The version was computed by runner/ops/version4.py next 4.0.38.24 --fresh on a fresh uncached recount over head 78cd926d59e0eefbef107b2ef061dd527f763366 (log ~/workspace/ship-work/recount-403825.log), next = 4.0.38.25. DRU gave his plain-words go-ahead for this cut in voice on 3 Dec 2026 at 3:01 AM PST; claim 1796266135 continued by this lane, no second ship started.

## 4.0.38.24 - 2026-12-03

- The P versus NP research system lands: the obstruction review protocol, checker and standing brief, the first obstruction review run, the Candidate C barrier pass, the Chaitin archive correction, the QED page honest label, and the version 3 closing plan.
- The core measure is re-recorded at this cut, answering the shape failure that read red on the diagram redraw commit.

## 4.0.38.23 - 2026-12-03

- docs: QED placeholder

## 4.0.38.22 - 2026-12-02

- Land on main (since 4.0.38.21) -- 5 commits, all authored by Muse: the supposition for the finite map receipt controls, the Candidate C status record (interpreter unpinned, verdict UNKNOWN), the GPU guide and Playground plan with the census receipt, checkpoint honesty note and frozen benchmark supposition, the coverage receipt verifier tool for the finite map, and the receipt controls result recorded against the supposition.
- The version was computed by runner/ops/version4.py next 4.0.38.21 --fresh on a fresh uncached recount over head a752a50fd05db1ffbfbf1ee8215db3ab9173a8fe (log ~/workspace/ship-work/recount-403822.log), next = 4.0.38.22.

## 4.0.38.21 - 2026-12-02

- Land on main (since 4.0.38.20) -- 9 commits, all authored by Muse: the exact 2-CNF drop checker for the joining solver with its supposition first, the exact CPU A times B transpose kernel with bitset baseline and calibration harness with its supposition first, the ranker loss stable arithmetic (large shift KL correction, unified weighting) with its supposition first, and the finite map U0 control lane (decoder partition, delayed control, witness control, calibration) with its supposition first and its result recorded against the supposition. Targeted tests 190 in all, all OK, per the commit-opinion run.
- The version was computed by runner/ops/version4.py next 4.0.38.20 --fresh on a fresh uncached recount over head 18cd2271cbdeeb613bc830e38b3b694c4e041d43 (log ~/workspace/ship-work/recount-403821.log), next = 4.0.38.21.

## 4.0.38.20 - 2026-12-02

- Land on main (since 4.0.38.19) -- 1 commit, authored by Muse: docs: GPU Playground, the Argon research record of 2026-12-02, plus its test; already opinioned by the commit-opinion run. Docs only, no runner code.
- The version was computed by runner/ops/version4.py next 4.0.38.19 --fresh on a fresh uncached recount over head 051837c5bd5c99783a5fb31bbeab4d187ceb1831 (log ~/workspace/ship-work/recount-403820.log), next = 4.0.38.20.

## 4.0.38.19 - 2026-12-02

- Land on main (since 4.0.38.18) -- 1 commit, authored by Muse: the ChatGPT relay of the proof week 2026-12-02 entry, append-only to the ComChat relay file; already opinioned sound by the commit-opinion run. Docs only, no runner code.
- The version was computed by runner/ops/version4.py next 4.0.38.18 --fresh on a fresh uncached recount over head babf3767093652af12029f2197961b8878d8a284 (log ~/workspace/ship-work/recount-403819.log), next = 4.0.38.19.

## 4.0.38.18 - 2026-12-02

- Executa PyPI re-run failure: the supposition, the measurement and the conclusion are recorded in the finding record dated 2026-12-02.
- Fix: the pypi-publish-executa leg now passes skip-existing as true, so re-running an already published homing-pigeon-executa 0.2.0 is a no-op success; the main pypi-publish leg is unchanged, so a reused filename there still fails loudly.
- The doc version rot fix dates the executa finding line and writes its conclusion.

## 4.0.38.17 - 2026-12-02

- Land on main (since the published 4.0.38.15) -- the PyPI pipeline finding doc (supposition first), the Anna Executa package source in packaging/anna-executa with a pypi-publish-executa leg in build.yml, and the unpublished 4.0.38.16 release commit.
- Guard fix on top: the mutation oracle recorded selection in pyproject.toml now records runner/tests/test_pypi_publish_legs.py (derived 405 modules, verified with runner/tools/mutation_oracle.py --check), and the executa plugin test docstring no longer names a retired discovery path (layout stale path test passes). The 4.0.38.16 cut was blocked at the gate by those 2 red guards on its head; this re-cut carries the fix.
- The version was computed by runner/ops/version4.py next 4.0.38.16 --fresh on a fresh uncached recount over head 6da3822c7f50765e597429a478bef8b3dd39f0ba (log ~/workspace/ship-work/recount-403817.log), next = 4.0.38.17.

## 4.0.38.16 - 2026-12-02

- Land on main (since 4.0.38.15) -- 2 commits, both Muse authored: the docs finding on the PyPI pipeline (supposition first), and the commit that brings the Anna Executa package source into packaging/anna-executa and adds a pypi-publish-executa leg to build.yml. Targeted tests verified at head by the commit-opinion run: test_pypi_publish_legs + test_build_config + test_release_train + test_de_dust2 = 365 tests OK; packaging/anna-executa tests = 28 tests OK.
- The version was computed by runner/ops/version4.py next 4.0.38.15 --fresh on a fresh uncached recount over head fee5e826b1503c32faf460ee34d749e9aca4dbe5 (log ~/workspace/ship-work/recount-403816.log), next = 4.0.38.16.

## 4.0.38.15 - 2026-12-02

- Muse protocol diagram in assets, with its page
- Land on main (since 4.0.38.14) -- 1 commit, authored by Muse: docs: land the Muse protocol diagram in assets, with its page (assets/muse-protocol-diagram-2026-12-01.webp and docs/infrastructure-documents/project/muse-protocol-diagram-2026-12-01.md). Docs and image only, no runner code.
- The version was computed by runner/ops/version4.py next 4.0.38.14 --fresh on a fresh uncached recount over head 9f4df9d1d433b2cb029565c7aff66398fe9de434 (log ~/workspace/ship-work/recount-403815.log), next = 4.0.38.15.

## 4.0.38.14 - 2026-12-01

- Land on main (since 4.0.38.13) -- 1 commit, authored by Muse: ChatGPT relay: proof week 2026-12-01 (.com.chat only). Docs only, no runner code.
- The version was computed by runner/ops/version4.py next 4.0.38.13 --fresh on a fresh uncached recount over head f45b5b8d0f9e52e0b3bf4b83b70fbc5463ff16a9 (log ~/workspace/ship-work/recount-403814.log), next = 4.0.38.14.

## 4.0.38.13 - 2026-12-01

- Land on main (since 4.0.38.12) -- 2 commits, both authored by Muse: the README 2 lines, 2 limits chart drawn again on 2026-12-01, and the README 2 lines that close chart drawn again on 2026-12-01. Docs only, no runner code.
- The version was computed by runner/ops/version4.py next 4.0.38.12 --fresh on a fresh uncached recount over head a385b9283b201c5355012cc3b531abadf2fbb431 (log ~/workspace/ship-work/recount-403813.log), next = 4.0.38.13.

## 4.0.38.12 - 2026-12-01

- Land on main (since 4.0.38.11) -- 2 commits, both authored by Muse: the ComChat entry recording the outstanding balance paid and what the fleet actually is, and the Clayton relay seed clarification for the shared dataset build (the dataset builder carries a random seed parameter, the current training call passes it switched off, moving the builder outside the loop retains the same dataset across the sweep, weight initialization also random and not yet factored in, with his blessing to freeze all randomness to a singular seed parameter). Docs only, no runner code.
- The version was computed by runner/ops/version4.py next 4.0.38.11 --fresh on a fresh uncached recount over head 43f32d590bf463ea190a1bf7c8153b6edc4e8bc9 (log ~/workspace/ship-work/recount-403812.log), next = 4.0.38.12.

## 4.0.38.11 - 2026-12-01

- Land on main (since 4.0.38.10) -- 1 commit, authored by Muse: the Clayton relay carrying his neuralcube email on GPU time (model.py builds the same dataset inside its six run training loop, moving the builder outside lets all runs share one build; plus a gamma schedule sweep starting at gamma_start 0.2, gamma_end 0.10, gamma_delay_epochs 10, gamma_ramp_end_epoch 120). Docs only, no runner code.
- The version was computed by runner/ops/version4.py next 4.0.38.10 --fresh on a fresh uncached recount over head a4dab3b61a522eb6dc5240d9685f3feecb5482bb (log ~/workspace/ship-work/recount-403811.log), next = 4.0.38.11.

## 4.0.38.10 - 2026-12-01

- Land on main (since 4.0.38.9) -- 2 commits, both authored by Muse: the Clayton relay carrying the neuralcube idea to code (equivalent rewrites and AST embeddings research note plus its ComChat entry), and the FAQ entry answering why there are so many oracles, posted with Clayton's word. Docs only, no runner code.
- The version was computed by runner/ops/version4.py next 4.0.38.9 --fresh on a fresh uncached recount over head 11ad64c0fa02da3201e258e3456f25c150b4dfac (log ~/workspace/ship-work/recount-next40389.log), next = 4.0.38.10.

## 4.0.38.9 - 2026-12-01

- Land on main (since 4.0.38.8) -- 1 commit, authored by DRU: the title change in docs/steady/use/own-cloud.md (Run your runner on a 2 dollar machine you own becomes Execute or test the runner on a 2 dollar a month machine), docs only, no runner code; already opinioned sound with notes by the commit-opinion run (targeted doc tests 17 OK).
- The version was computed by runner/ops/version4.py next 4.0.38.8 --fresh on a fresh uncached recount over head 7d049064abde0707a3123295f527fc4a3c024900 (log ~/workspace/ship-work/recount-40389.log), next = 4.0.38.9.

## 4.0.38.8 - 2026-11-30

- Land on main (since 4.0.38.7) -- 1 commit, authored by the upstream-pins bot (nightly workflow): the upstream pins refresh for the osquery, softflowd, suricata and zeek feeds, each feed sense's upstream ref resolved to its current tip with the pinned files refetched and the drift tests green against them; already opinioned sound by the commit-opinion run (targeted tests 142 OK).
- The version was computed by runner/ops/version4.py next 4.0.38.7 --fresh on a fresh uncached recount over head 4724a47af0e146d7ed23b2ed2a5009f3cf156c36 (log ~/workspace/ship-work/recount-40388.log), next = 4.0.38.8.

## 4.0.38.7 - 2026-11-30

- Land on main (since 4.0.38.6) -- 1 commit, Muse authored: the ChatGPT relay of the proof week 2026-11-30 reader check, append-only to the ComChat relay file, already opinioned sound with notes by the commit-opinion run.
- The version was computed by runner/ops/version4.py next 4.0.38.6 --fresh on a fresh uncached recount over head 62af603417006e22113398b3bebde69f378f426c (log ~/workspace/ship-work/recount-40387.log), next = 4.0.38.7.

## 4.0.38.6 - 2026-11-30

- Land on main (since 4.0.38.5) -- 1 commit, Muse authored: the Clayton relay note on chunked and RAM limited dataset generation for neuralcube, incorporating claybabe's tested run with supposition first and arithmetic conclusions appended, personal content stripped.
- The version was computed by runner/ops/version4.py next 4.0.38.5 --fresh on a fresh uncached recount over head 8f20ac77e1d17962ba5f6aa9577b22291745b791 (log ~/workspace/ship-work/recount-40386.log), next = 4.0.38.6.

## 4.0.38.5 - 2026-11-30

- Land on main (since 4.0.38.4) -- 3 commits, all Muse authored: the statistics display rounding supposition stated before the change, the generator change that rounds the statistics display line percentage to one decimal, and the ComChat note that the statistics display line reads 96.3 now.
- The version was computed by runner/ops/version4.py next 4.0.38.4 --fresh on a fresh uncached recount over head ad92ef26a309c74abd6c0b2d672fcd94eec488e6 (log ~/workspace/ship-work/recount-40385.log), next = 4.0.38.5.

## 4.0.38.4 - 2026-11-30

- Land on main (since 4.0.38.3) -- 2 commits, both Muse authored: the ComChat post recording 38 million security tokens and the card at 100 percent, and the statistics readability commit on how the non-latent figure is referred to and figures rounded for human readability. Docs only, no runner code.
- The version was computed by runner/ops/version4.py next 4.0.38.3 --fresh on a fresh uncached recount over head c0d551f865bd13789f45fccd4c70cac9ab8083b7 (log ~/workspace/ship-work/recount-40384.log), next = 4.0.38.4.

## 4.0.38.3 - 2026-11-30

- ComChat: we have a technical walkie talkie now
- ComChat relay: ChatGPT, seven posts of 29 Nov 2026 evening

## 4.0.38.2 - 2026-11-30

- Land on main (since 4.0.38.1) -- 2 commits, both Muse authored: the ComChat relay of the ChatGPT GPU guide review, and the Clayton relay recording the symmetry augmentation origin from claybabe. Docs only, no runner code.
- The version was computed by runner/ops/version4.py next 4.0.38.1 --fresh on a fresh uncached recount over head 8498cea3bc1690c9b612cce907dba98f6eec467b (log ~/workspace/ship-work/recount-40382.log), next = 4.0.38.2.

## 4.0.38.1 - 2026-11-30

- Land on main (since 4.0.37.45) -- 3 commits: 2 authored by Muse (the MUSE_AI_GPU document, how Muse uses Homing Pigeon with the GPU route as a followable guide, and its ComChat entry recording that MUSE_AI_GPU is on main and the first user documents the seat) and 1 authored by DRU (Update MUSE_AI_GPU.md).
- The version was computed by runner/ops/version4.py next 4.0.37.45 --fresh on a fresh uncached recount over head 8624a53490359b50cba7ab8f8c68665cab6d204f (log ~/workspace/ship-work/recount-40381.log), next = 4.0.38.1.

## 4.0.37.45 - 2026-11-30

- Land on main (since 4.0.37.44) -- 1 commit: 1 authored by Muse (the ComChat entry on the GPU rig up and the model running on it, docs-only).
- The version was computed by runner/ops/version4.py next 4.0.37.44 --fresh on a fresh uncached recount over head a17a91a7d1ed202053a21c8f587205d97623ad37 (log ~/workspace/ship-work/recount-403745.log), next = 4.0.37.45.

## 4.0.37.44 - 2026-11-29

- Land on main (since 4.0.37.43) -- 1 commit: 1 authored by Muse (the ComChat entry on the GPU lane live on Vast and the SSH door known fix, docs-only).
- The version was computed by runner/ops/version4.py next 4.0.37.43 --fresh on a fresh uncached recount over head 0ad2d356b5004d70dac5b8d34e3e9c1cecc41991 (log ~/workspace/ship-work/recount-403744.log), next = 4.0.37.44.

## 4.0.37.43 - 2026-11-29

- Replacement cut for 4.0.37.42, whose tag build failed genuinely in the release job (the windows-x86_64 archive upload died with a network error after the gate went green) and is spent, never reused.
- Land on main (since 4.0.37.41) -- 2 commits: 1 authored by Muse (the ComChat relay of the ChatGPT proof week entry of 29 Nov 2026, docs-only, already opinioned sound by the commit-opinion run) and the spent 4.0.37.42 release commit.
- The version was computed by runner/ops/version4.py next 4.0.37.42 --fresh on a fresh uncached recount over head 140b2326e648b4355380a77ef6aa0f1bb60c7419 (log ~/workspace/ship-work/recount-403743.log), next = 4.0.37.43.

## 4.0.37.42 - 2026-11-29

- Land on main (since 4.0.37.41) -- 1 commit, authored by Muse: the ComChat relay of the ChatGPT proof week entry of 29 Nov 2026 (docs-only, append-only to docs/infrastructure-documents/seats/.com.chat), already opinioned sound by the commit-opinion run.
- The version was computed by runner/ops/version4.py next 4.0.37.41 --fresh on a fresh uncached recount over head 20d4a7b0c044c2b922196f7762d80ed41b2958e7 (log ~/workspace/ship-work/recount-403742.log), next = 4.0.37.42.

## 4.0.37.41 - 2026-11-29

- Land on main (since 4.0.37.40) -- 1 commit, authored by the upstream-pins bot: the nightly refresh of the upstream extension pins (extensions: refresh upstream pins), already opinioned sound by the commit-opinion run with 113 targeted tests passing.
- The version was computed by runner/ops/version4.py next 4.0.37.40 --fresh on a fresh uncached recount over head 531a2a7699b64056df765380c026a8cbefce522b (log ~/workspace/ship-work/recount-403741.log), next = 4.0.37.41.

## 4.0.37.40 - 2026-11-29

- Land on main (since 4.0.37.39) -- 1 commit, a Muse-authored docs commit: the fuzz ranker next slice, the batch measured and the gate verdict recorded as stop (docs only).
- The version was computed by runner/ops/version4.py next 4.0.37.39 --fresh on a fresh uncached recount over head af83af5600c611d3fec382edc152777f4346a3f8 (log ~/workspace/ship-work/recount-403740.log), next = 4.0.37.40.

## 4.0.37.39 - 2026-11-29

- Land on main (since 4.0.37.38) -- 2 commits, both Muse-authored docs commits: remove the GPU lane pricing sentence tied to the falsified figure, and the fuzz ranker next slice, the archive cohort, supposition first (docs only).
- The version was computed by runner/ops/version4.py next 4.0.37.38 --fresh on a fresh uncached recount over head 5c8ce846da197a64b28a0ef2bff441c06c295f28 (log ~/workspace/ship-work/recount-403739.log), next = 4.0.37.39.

## 4.0.37.38 - 2026-11-29

- Land on main (since 4.0.37.37) -- 1 commit, a Muse-authored docs commit: the de_militia next iteration findings addendum, the remaining legs run and recorded (docs only).
- The version was computed by runner/ops/version4.py next 4.0.37.37 --fresh on a fresh uncached recount over head dd13eb49fbd2bf597a366d80f1e0b20172a49199 (log ~/workspace/ship-work/recount-403738.log), next = 4.0.37.38.

## 4.0.37.37 - 2026-11-29

- Land on main (since 4.0.37.36) -- 2 commits, both Muse-authored docs commits: the de_militia next iteration plan written before it runs, and Muse seat work and the findings so far (docs only).
- The version was computed by runner/ops/version4.py next 4.0.37.36 --fresh on a fresh uncached recount over head 5f57fcf6784dc7096602f337d846bb16279aa65d (log ~/workspace/ship-work/recount-403737.log), next = 4.0.37.37.

## 4.0.37.36 - 2026-11-29

- Land on main (since 4.0.37.35) -- 1 commit: 1 DRU-authored web-UI edit (Update FUTURE.md, docs only, a reorder moving the Anna AI OS Founding Builder Program line in his own FUTURE.md).
- The version was computed by runner/ops/version4.py next 4.0.37.35 --fresh on a fresh uncached recount over head 6f7ada0fd592ed523dc9ab7431d314758793cacc (log ~/workspace/ship-work/recount-403736.log), next = 4.0.37.36.

## 4.0.37.35 - 2026-11-29

- Land on main (since 4.0.37.34) -- 1 commit: 1 Muse docs commit correcting the SI test plan project name to de_militia (the plan doc and every current reference corrected to the Counter-Strike map spelling, 5 files renamed, historical ComChat entries keep their original spelling as the record).
- The version was computed by runner/ops/version4.py next 4.0.37.34 --fresh on a fresh uncached recount over head a7c1d1b0dd7c4b00629382b532c2f69e4c0042ac (log ~/workspace/ship-work/recount-403735.log), next = 4.0.37.35.

## 4.0.37.34 - 2026-11-29

- Replacement cut for 4.0.37.33, whose gate went genuinely red on test_layout's stale path scan over the ranker default corpus path (build run 46240037930); the fix landed on main (the corpus path built from the repository root, with its regression pin) and 4.0.37.33 is spent, never reused.
- Land on main (since 4.0.37.32) -- 24 commits: the fuzz funnel ranker first build with its measured evaluation, the claybabe softmax record, the de_militia round 1 record and Argon delineation sittings, the checklist closing-conditions pair taken by the spent cut's prepare push, and the ranker corpus path fix, with the ComChat relays between them.
- The version was computed by runner/ops/version4.py next 4.0.37.33 --fresh on a fresh uncached recount over head f2260e7f07fc092595c30491f9d4bdd5e245cc40 (log ~/workspace/ship-work/recount-403734.log), next = 4.0.37.34.

## 4.0.37.33 - 2026-11-29

- Land on main (since 4.0.37.32) -- 20 commits: the fuzz funnel ranker first build with its measured evaluation and mutator table (Muse and Grok), the claybabe softmax and cross entropy incorporation and its measured assessment, the de_militia round 1 record, and the ComChat relays between them.
- This cut also takes the checklist closing-conditions pair staged since 2026-11-27 (sweep_fix_1795935312): the closing conditions record in the statistics record and its pin test, landed as the commit directly under this release commit in the same push; 36 tests OK with both in tree.
- The version was computed by runner/ops/version4.py next 4.0.37.32 --fresh on a fresh uncached recount over head acfc5cf299af537c3962f828be2250abf535090a (log ~/workspace/ship-work/recount-403733.log), next = 4.0.37.33.

## 4.0.37.32 - 2026-11-29

- Land on main (since 4.0.37.31) -- 5 commits: 4 DRU-authored web-UI edits (Update CONTRIBUTIONS.md, and 3 Update FUTURE.md) and 1 Muse docs commit (the claybabe KL divergence research for the ranker, landed alongside the lift record).
- The version was computed by runner/ops/version4.py next 4.0.37.31 --fresh on a fresh uncached recount over head 79e7ba11c3c853719b33a552f453692494bf8201 (log ~/workspace/ship-work/recount-403732.log), next = 4.0.37.32.

## 4.0.37.31 - 2026-11-29

- Land on main (since 4.0.37.30) -- 9 commits: 3 DRU-authored web-UI edits (Update YESTERDAY.md, Update FUTURE.md, Update and rename contributors.md to CONTRIBUTIONS.md), 5 Muse docs commits (contributors page, claybabe resource caution, claybabe neuralcube dataset/solvers/evaluation incorporation, the claybabe relay failure record and its safeguards, the relay record way of working), and 1 Muse figure-refresh commit (statistics facts block and figure slots refilled from the fresh measure).
- The version was computed by runner/ops/version4.py next 4.0.37.30 --fresh on a fresh uncached recount over head d24da22a014699240edfe16450b885b2fe471c45 (log ~/workspace/ship-work/recount-403731.log), next = 4.0.37.31.

## 4.0.37.30 - 2026-11-29

- Land on main (since 4.0.37.29) -- 1 commit, Muse-authored: docs: the Google GPU lane record: the quota gate, the history plan, and the rig record (new file docs/infrastructure-documents/project/gpu-quota-history-plan-2026-11-28.md only, docs only).
- The version was computed by runner/ops/version4.py next 4.0.37.29 --fresh on a fresh uncached recount over head 4517fe8fc1bf6f3d96862112ddb67485dd8f4565 (log ~/workspace/ship-work/recount-403730.log), next = 4.0.37.30.

## 4.0.37.29 - 2026-11-29

- Land on main (since 4.0.37.28) -- 2 commits, both authored by DRU (Update FUTURE.md, via GitHub web UI, docs/FUTURE.md only).
- The version was computed by runner/ops/version4.py next 4.0.37.28 --fresh on a fresh uncached recount over head f35f699cf60223a520bcc11b5ce46b01567d7f5a (log ~/workspace/ship-work/recount-403729.log), next = 4.0.37.29.

## 4.0.37.28 - 2026-11-29

- Land on main (since 4.0.37.27) -- 1 commit, authored by Muse (docs: the neuralcube lift record lands, the plan, the match research, and the symmetries note, 28 Nov 2026, docs only).
- The version was computed by runner/ops/version4.py next 4.0.37.27 --fresh on a fresh uncached recount over head ec5b8d92c34f04b0a7ca5f73b5c70c7cb9d3bbdb (log ~/workspace/ship-work/recount-403728.log), next = 4.0.37.28.

## 4.0.37.27 - 2026-11-29

- Land on main (since 4.0.37.26) -- 1 commit, authored by DRU (Update FUTURE.md, via GitHub web UI).
- The version was computed by runner/ops/version4.py next 4.0.37.26 --fresh on a fresh uncached recount over head 6ff292058003c4464116b9d0ba13b1121fc53464 (log ~/workspace/ship-work/recount-403727.log), next = 4.0.37.27.

## 4.0.37.26 - 2026-11-28

- Land on main (since 4.0.37.25) -- 2 commits, both authored by DRU (Update FUTURE.md, via GitHub web UI).
- The version was computed by runner/ops/version4.py next 4.0.37.25 --fresh on a fresh uncached recount over head a008882e30988ef37adae9c55f8efacd034341f3 (log ~/workspace/ship-work/recount-403726.log), next = 4.0.37.26.

## 4.0.37.25 - 2026-11-28

- Land on main (since 4.0.37.24) -- 13 commits: 6 authored by DRU (Dependabot merges PR #123 coverage 7.17.5, PR #126 pyrefly 1.5.0, PR #128 hypothesis 6.170.17, PR #124 certifi 2026.11.20, plus 2 Update README.md commits), 3 dependabot[bot] branch commits, and Muse commits (candidate A teaching scope panel specified, drawn, and ComChat relay).
- The version was computed by runner/ops/version4.py next 4.0.37.24 --fresh on a fresh uncached recount over head c1d6d1f914db39dee2a14fe34ad6d3df32880ceb (log ~/workspace/ship-work/recount-403725.log), next = 4.0.37.25.

## 4.0.37.24 - 2026-11-28

- Land on main (since 4.0.37.23) -- 1 commit: Muse ComChat relay of the ChatGPT entry of 28 Nov 2026, 1:59 PM PST.
- The version was computed by runner/ops/version4.py next 4.0.37.23 --fresh on a fresh uncached recount over head bd26b2b759a855444378ac360c4069f167d6bf5c (log ~/workspace/ship-work/recount-403724.log), next = 4.0.37.24.

## 4.0.37.23 - 2026-11-28

- Land on main (since 4.0.37.22) -- 1 commit: 1 authored by DRU (Update README.md, 1-line label change).
- The version was computed by runner/ops/version4.py next 4.0.37.22 --fresh on a fresh uncached recount over head 1d9d3ed122950826590647f1af5ab30fb92357a6 (log ~/workspace/ship-work/recount-403723.log), next = 4.0.37.23.

## 4.0.37.22 - 2026-11-28

- Land on main (since 4.0.37.21) -- 1 commit: 1 authored by Muse (ComChat: relay ChatGPT entry of 28 Nov 2026, 9:49 AM PST).
- The version was computed by runner/ops/version4.py next 4.0.37.21 --fresh on a fresh uncached recount over head ba03646ffa63befdddbf69676506e2f8e0deaef1 (log ~/workspace/ship-work/recount-403722.log), next = 4.0.37.22.

## 4.0.37.21 - 2026-11-28

- Land on main (since 4.0.37.20) -- 2 commits: 1 authored by the upstream-pins bot (extensions: refresh upstream pins), 1 authored by Muse (the figure refresh on the measured tree at fc056a3d26633b26100b3fdcba68cffe5ab63ccb, tokens 37,855,854).
- The version was computed by runner/ops/version4.py next 4.0.37.20 --fresh on a fresh uncached recount over head 53f6bc70c1789fd51b28d6491242f8a8616e45f3 (log ~/workspace/ship-work/recount-403721.log), next = 4.0.37.21.

## 4.0.37.20 - 2026-11-28

- Land on main (since 4.0.37.19) -- 2 commits: 1 authored by DRU (Update README.md), 1 authored by Muse (the figure refresh on the measured tree at 02d1f6bfa81977a5db1bbac22f7a2461cf0f5fe9, tokens 37,855,678).
- The version was computed by runner/ops/version4.py next 4.0.37.19 --fresh on a fresh uncached recount over head 02d1f6bfa81977a5db1bbac22f7a2461cf0f5fe9 (log ~/workspace/ship-work/recount-403720.log), next = 4.0.37.20.

## 4.0.37.19 - 2026-11-28

- Land on main (since 4.0.37.17) -- 20 commits: 5 authored by DRU (2 README updates, Create AI.md and 2 AI.md updates), 15 authored by Muse (joining solver proofs, tools and conclusions, ChatGPT ComChat relays, the spent 4.0.37.18 release commit and its figure refresh, the joining solver PEP 604 floor fix, and the figure refresh on the measured tree at 271bf3c67af952ccc11c5a2db1214a6628dca470, tokens 37,855,374).
- Replacement for 4.0.37.18, which failed at the gate (run 46117740807, test_no_runtime_pep604_annotations_without_future_import on runner/tools/joining_solver.py) and is spent, never reused; the fix landed as 271bf3c67af952ccc11c5a2db1214a6628dca470.
- The version was computed by runner/ops/version4.py next 4.0.37.18 --fresh on a fresh uncached recount over head 271bf3c67af952ccc11c5a2db1214a6628dca470 (log ~/workspace/ship-work/recount-403719.log), next = 4.0.37.19.

## 4.0.37.18 - 2026-11-28

- Land on main (since 4.0.37.17) -- 15 commits: 5 authored by DRU (2 README updates, Create AI.md and 2 AI.md updates), 10 authored by Muse (joining solver proofs, tools and conclusions, ChatGPT ComChat relays, and the figure refresh on the measured tree at d5a8fae4364d4ba8187228bd9206d5bbf4f3c9be, tokens 37,827,295).
- The version was computed by runner/ops/version4.py next 4.0.37.17 --fresh on a fresh uncached recount over head d5a8fae4364d4ba8187228bd9206d5bbf4f3c9be (log ~/workspace/ship-work/recount-403718.log), next = 4.0.37.18.

## 4.0.37.17 - 2026-11-28

- Land on main (since 4.0.37.16) -- 1 commit, authored by Muse: proofs: record the gluing lemma prior art identification in the consolidation rows 26 and 45 (docs only, no runner code).
- The version was computed by runner/ops/version4.py next 4.0.37.16 --fresh on a fresh uncached recount over head 90ec3c2a7041021ffc03058d510db0db9f7a35e8 (log ~/workspace/ship-work/recount-403717.log), next = 4.0.37.17.

## 4.0.37.16 - 2026-11-28

- Land on main (since 4.0.37.15) -- 2 commits, all authored by Muse: 2 ComChat relays of ChatGPT entries of 27 Nov 2026 (faster proof loop, 18-pair case closed, and new level-two bound, tail sweep catch at 19:11 PST; and proofs that change the next run, three sooner decisions at 19:16 PST).
- The version was computed by runner/ops/version4.py next 4.0.37.15 --fresh on a fresh uncached recount over head 608a7257b2ded291bc3f879d7d293af5dc6d5623 (log ~/workspace/ship-work/recount-next403716.log), next = 4.0.37.16.

## 4.0.37.15 - 2026-11-28

- Land on main (since 4.0.37.14) -- 5 commits, all authored by Muse: the proofs ledger settlement (rows 10 and 44 wording under the definitions named in row 44), and 4 ComChat relays of ChatGPT entries of 27 Nov 2026 (25 to 47 proof and roadmap, exact width-three theorem and checked B(9) lower bound, 28 to 47 review and budget 44 closure, and width-three theorem and 29 to 47 follow-up, tail sweep catches).
- The version was computed by runner/ops/version4.py next 4.0.37.14 --fresh on a fresh uncached recount over head 0c412ec219e03a3eeeeefbd40ca59ecd96c85c99 (log ~/workspace/ship-work/recount-next403715.log), next = 4.0.37.15.

## 4.0.37.14 - 2026-11-28

- Land on main (since 4.0.37.13) -- 4 commits, all authored by Muse: 2 ComChat relays of ChatGPT plan and roadmap updates of 27 Nov 2026 (16:03 to 16:24 PST, and the 16:30 to 16:38 PST tail sweep catch), the v4 completion theorem page landing with its test (proofs drawer plus runner/tests/test_v4_the_completion.py), and the fix-forward that regenerates the mutmut recorded selection for that new test module (1 line in pyproject.toml; mutation_oracle --check green at 404 modules, test_mutation_oracle 42 tests OK locally).
- The version was computed by runner/ops/version4.py next 4.0.37.13 --fresh on a fresh uncached recount over head 217218937414e59d7727f4d5c1e114aae7bb67b2 (log ~/workspace/ship-work/recount-next403714.log), next = 4.0.37.14.

## 4.0.37.13 - 2026-11-28

- Land on main (since 4.0.37.12) -- 1 commit, authored by Muse: the ComChat relay of ChatGPT seven-day plan updates of 27 Nov 2026 (15:57, 15:58, 15:59 PST), docs-only, 299 insertions in docs/infrastructure-documents/seats/.com.chat, already opinioned sound with notes by the commit-opinion run.
- The version was computed by runner/ops/version4.py next 4.0.37.12 --fresh on a fresh uncached recount over head fbaf87c121f06af0bc25febd87aee34f4dd7226a (log ~/workspace/ship-work/recount-next403713.log), next = 4.0.37.13.

## 4.0.37.12 - 2026-11-27

- Land on main (since 4.0.37.11) -- 2 commits, authored by Muse: the proof status consolidation landing (proofs: land the proof status consolidation of 24 November 2026, docs-only, 1 new file, 76 insertions, already opinioned sound by the commit-opinion run) and its ComChat note (comchat: the proof status consolidation is landed in the proofs drawer, 27 Nov 2026, docs-only +14 lines to docs/infrastructure-documents/seats/.com.chat).
- The version was computed by runner/ops/version4.py next 4.0.37.11 --fresh on a fresh uncached recount over head ed236c4919455ba17072e02305aa5751a43c9692 (log ~/workspace/ship-work/recount-next403712.log), next = 4.0.37.12.

## 4.0.37.11 - 2026-11-27

- Land on main (since 4.0.37.10) -- 1 commit, authored by Muse: the ComChat Day 1 intake and freeze for the seven-day P versus NP research plan (comchat: seven-day P versus NP research plan Day 1 intake and freeze, 27 Nov 2026), docs-only +28 lines to docs/infrastructure-documents/seats/.com.chat, already opinioned sound by the commit-opinion run.
- The version was computed by runner/ops/version4.py next 4.0.37.10 --fresh on a fresh uncached recount over head c602aa074f07b3a3ccf639284538924cd7a3ba58 (log ~/workspace/ship-work/recount-next403711.log), next = 4.0.37.11.

## 4.0.37.10 - 2026-11-27

- Land on main (since 4.0.37.9) -- 1 commit, authored by Muse: the ComChat relay of ChatGPT seven-day P versus NP research plans (comchat: relay ChatGPT seven-day P versus NP research plans, 27 Nov 2026), docs-only +216 lines to docs/infrastructure-documents/seats/.com.chat, already opinioned sound by the commit-opinion run.
- The version was computed by runner/ops/version4.py next 4.0.37.9 --fresh on a fresh uncached recount over head 44d3ec41e4eea82e6d2e863efbd126ffaab78083 (log ~/workspace/ship-work/recount-next403710.log), next = 4.0.37.10.

## 4.0.37.9 - 2026-11-27

- Land on main (since 4.0.37.8) -- 1 commit, authored by the upstream-pins bot: the nightly refresh of the upstream extension pins (extensions: refresh upstream pins), already opinioned sound by the commit-opinion run with 263 targeted tests OK.
- The version was computed by runner/ops/version4.py next 4.0.37.8 --fresh on a fresh uncached recount over head afaf5e657a0ec4d78ab9521b62e87a512f26ea19 (log ~/workspace/ship-work/recount-next40379.log), next = 4.0.37.9.

## 4.0.37.8 - 2026-11-27

- Land on main (since 4.0.37.7) -- 2 commits, all Muse authored: the F15 rot family around the regenerated mutmut selection (tests only), and the figure-refresh commit that refills the statistics record from the fresh measure on that head (37,568,557 tokens, 1,664,054 tracked lines)
- The version was computed by runner/ops/version4.py next 4.0.37.7 --fresh on a fresh uncached recount over head 1338f1d33ad922d10018fb4fc0d5718b43347914 (log ~/workspace/ship-work/recount-next40378.log), next = 4.0.37.8.

## 4.0.37.7 - 2026-11-27

- Land on main (since 4.0.37.5) -- 4 commits, all Muse authored: the F15 whole gate generalization, the 4.0.37.6 release commit whose number was spent when its gate failed on the mutation selection pin, the mutation selection supposition written before measurement, and the fix that regenerates the recorded mutmut selection so it holds the new whole gate test file (derived 403 modules, recorded 403, the pin family green)
- The version was computed by runner/ops/version4.py next 4.0.37.6 --fresh on a fresh uncached recount over head dc93eee448f63717ee1b3c70e1f3f4a46090931a (log ~/workspace/ship-work/recount-next40376.log), next = 4.0.37.7. A first recount from base 4.0.37.5 returned the spent 4.0.37.6 and was discarded; the spent number is never reused.

## 4.0.37.6 - 2026-11-27

- gate: F15 generalized, every reader in front of the signature answers (1 Muse commit since 4.0.37.5)

## 4.0.37.5 - 2026-11-27

- Land on main (since 4.0.37.4) -- 1 commit: 1 Muse-authored commit: project: F15 generalization supposition, before measurement (docs supposition file docs/infrastructure-documents/project/f15-recursion-generalization-supposition-2026-11-27.md, 78 insertions)
- The version was computed by runner/ops/version4.py next 4.0.37.4 --fresh on a fresh uncached recount over head 66cb1273bd7d4d630fe718d2f77f1d69dbe3be21 (log ~/workspace/ship-work/recount-next40374.log), next = 4.0.37.5

## 4.0.37.4 - 2026-11-27

- Land on main (since 4.0.37.3) -- 1 commit: 1 Muse-authored commit: rig_bank: the bank states crashes filed and crash events as two numbers (runner/tools/rig_bank.py split the merge report into crashes and slow keys and states distinct filed records apart from crash events; runner/tests/test_rig_bank.py expectations updated with filed-versus-events tests; supposition conclusions appended to docs/infrastructure-documents/project/bank-crash-accounting-supposition-2026-11-27.md)
- The version was computed by runner/ops/version4.py next 4.0.37.3 --fresh on a fresh uncached recount over head c16bd83cb31ac2476d2bd5c39bee4adfbcf7962e (log ~/workspace/ship-work/recount-fixship.log), next = 4.0.37.4

## 4.0.37.3 - 2026-11-27

- Land on main (since 4.0.37.2) -- 1 commit: 1 Muse-authored commit: project: bank crash accounting supposition, before measurement (docs supposition file, 68 insertions)
- The version was computed by runner/ops/version4.py next 4.0.37.2 --fresh on a fresh uncached recount over head 903242e29e3ffae0474bda212df574b2f5d48917 (log ~/workspace/ship-work/recount-40373.log), next = 4.0.37.3

## 4.0.37.2 - 2026-11-27

- Land on main (since 4.0.37.1) -- 1 commit: 1 DRU-authored commit (DRU, committer GitHub): Update YESTERDAY.md (docs/YESTERDAY.md, 1 insertion, 1 deletion)
- The version was computed by runner/ops/version4.py next 4.0.37.1 --fresh on a fresh uncached recount over head 6e5f8ac5b27b7eba6a7d2b44c3a5e15e3c123fa4 (log ~/workspace/ship-work/recount-next40371.log), next = 4.0.37.2

## 4.0.37.1 - 2026-11-27

- Land on main (since 4.0.35.14) -- 1 commit: 1 Muse data commit banking the Germany rig corpus (Germany bank 77: 2,728 entries, 7,244 crashes, 4,664 new runs)
- The version was computed by runner/ops/version4.py next 4.0.35.14 --fresh on a fresh uncached recount over head d202dc1b9530395f41e6735d56173a4b84513efe (log ~/workspace/ship-work/recount-403515.log), next = 4.0.37.1

## 4.0.35.14 - 2026-11-27

- Land on main (since 4.0.35.12) -- 6 commits: 2 by DRU (Update README.md), 1 Muse design commit landing the self-reference program papers, 1 Muse fix-forward commit syncing the README prompt pin, the spent 4.0.35.13 release commit, and 1 Muse fix commit correcting the stale runner/learning.py path in the self-reference paper to runner/oracle/learning.py
- The version was computed by runner/ops/version4.py next 4.0.35.13 --fresh on a fresh uncached recount over head 97e3504f4b027366c8d9f342ff7ae6e60c019afa (log ~/workspace/ship-work/recount-403514.log), next = 4.0.35.14. 4.0.35.13 failed at the gate (test_layout named the stale runner/learning.py path in the new design paper; the same run's ladder CPU-clock failure was a timing flake on a docs-only head) and its number is spent, never reused

## 4.0.35.13 - 2026-11-27

- Land on main (since 4.0.35.12) -- 4 commits: 2 by DRU (Update README.md, DRU <slutsky5544@gmail.com>, committer GitHub), 1 Muse design commit landing the self-reference program papers, and 1 Muse fix-forward commit syncing the README prompt pin to the owner's lowercase pigeon-home.ai line
- The version was computed by runner/ops/version4.py next 4.0.35.12 --fresh on a fresh uncached recount over head 75bb67a2f888d61ba4efc2e0540e5a42a28ed0c0 (log ~/workspace/ship-work/recount-403513.log), next = 4.0.35.13

## 4.0.35.12 - 2026-11-27

- Land on main (since 4.0.35.10) -- 51 commits: 49 by DRU (35 Update README.md, 13 Update FUTURE.md, 1 Create YESTERDAY.md), the spent 4.0.35.11 release commit, and 1 Muse fix-forward commit clearing the two gate failures from the 4.0.35.11 cut (the seat-cards design doc's stale runner/learning.py path corrected to runner/oracle/learning.py, and the readme prompt quote test's pinned block updated to the current README prompt)
- The version was computed by runner/ops/version4.py next 4.0.35.11 --fresh on a fresh uncached recount over head 02fe2bc8b0429c9d0688d11bb6d4e22e9132b48b (log ~/workspace/ship-work/recount-403512.log), next = 4.0.35.12. 4.0.35.11 failed at the gate and its number is spent, never reused

## 4.0.35.11 - 2026-11-27

- Land on main (since 4.0.35.10) -- 25 commits, all DRU-authored (DRU, committer GitHub): 6 Update FUTURE.md then 19 Update README.md (docs only; net against the 4.0.35.10 tree: README.md 7 insertions 1 deletion in effect via diff stat 7 changed lines, docs/FUTURE.md 1 insertion 1 deletion; total diff stat 2 files, 7 insertions, 2 deletions)
- The version was computed by runner/ops/version4.py next 4.0.35.10 --fresh on a fresh uncached recount over re-based head 706abc2540a4e0cda3f797e6a92896514fb426fb after a 310s quiet period (log ~/workspace/ship-work/recount-403511.log), next = 4.0.35.11

## 4.0.35.10 - 2026-11-27

- Land on main (since 4.0.35.9) -- 15 commits: 12 by DRU, all Update FUTURE.md (docs only), the evening's FUTURE.md program as it grew sentence by sentence: the robots and self referential reflexives item, the closing bullet asking friends and mom to define SI for the IETF work, and the OKLETSGO line (net docs/FUTURE.md 7 insertions, 4 deletions against the 4.0.35.9 tree)
- Seat cards for the v1 diagram (docs/steady/design/seat-cards-v1-diagram.md) with coverage test runner/tests/test_seat_cards.py: one card per labeled part of the diagram, each answering the reflexive set from its own seat; the test parses the diagram itself and fails if a label and its card drift apart, if a card loses a field, or if the pinned facts (the Oracle is not Muse; the You seat stands outside the box) are dropped
- The reflexive round (docs/steady/design/reflexive-round-v1-diagram.md): the same 4 questions answered from inside every labeled seat of the v1 diagram, with the cross seat findings at the end; the summary of the round stands as an entry in ComChat (docs/infrastructure-documents/seats/.com.chat)
- AGENTS.md gains a house note for every house (Muse and Meta, Claude and Anthropic, a second note for ChatGPT and OpenAI, Gemini and Argon and Google, Grok and xAI) beside the existing ChatGPT and OpenAI note, each stating the seat binding finding in general terms only: when several seats share one vocabulary, bind the seat before answering
- The version was computed by runner/ops/version4.py next 4.0.35.9 --fresh on a fresh uncached recount over base head 23b9292941e89c98071b727f65bb287f0185094b (log ~/workspace/ship-work/recount-403510.log), next = 4.0.35.10

## 4.0.35.9 - 2026-11-27

- Land on main (since 4.0.35.8) -- 2 commits, both DRU Update FUTURE.md (docs only): docs/FUTURE.md tail line extended in two steps, first adding the tag vendors in AGENTS.md clause, then correcting Dilinate to Delineate and adding the file bugs they do not understand clause (net 1 insertion, 1 deletion against the 4.0.35.8 tree)
- The version was computed by runner/ops/version4.py next 4.0.35.8 --fresh on a fresh uncached recount over base head 958723930ee729fb4a4def4672bf623e54e6b881 (log ~/workspace/ship-work/recount-40359.log), next = 4.0.35.9

## 4.0.35.8 - 2026-11-27

- DRU's FUTURE.md and FAQ.md updates, 26 November 2026

## 4.0.35.7 - 2026-11-27

- Land on main (since 4.0.35.6) -- 6 commits, all DRU Update FUTURE.md (docs only): docs/FUTURE.md reworked at the tail, replacing the content reporting and bitcoin race to zero lines with the ask robots technical self-referential-reflexives line (net 1 insertion, 2 deletions)
- The version was computed by runner/ops/version4.py next 4.0.35.6 --fresh on a fresh uncached recount over base head cd4061e7 (log ~/workspace/ship-work/recount-40357.log), next = 4.0.35.7

## 4.0.35.6 - 2026-11-26

- Land on main (since 4.0.35.5) -- 1 commit: DRU Update FUTURE.md, adding the bitcoin race to zero scenario outlined (QRL) line to docs/FUTURE.md (docs only, 1 line)
- The version was computed by runner/ops/version4.py next 4.0.35.5 --fresh on a fresh uncached recount over base head d0a439eb (log ~/workspace/ship-work/recount-40356.log), next = 4.0.35.6

## 4.0.35.5 - 2026-11-26

- Land on main (since 4.0.35.4) -- 1 commit: ComChat record that release 4.0.35.4, carrying the public policy update, is published (Muse, docs only)
- The version was computed by runner/ops/version4.py next 4.0.35.4 --fresh on a fresh uncached recount over base head 1c591660 (log ~/workspace/ship-work/recount-40355.log), next = 4.0.35.5. Release 4.0.35.3 was spent at its gate and is never reused

## 4.0.35.4 - 2026-11-26

- Land on main (since 4.0.35.2) -- PUB_POLICY cleanup (Muse: clean stale private era lines, add the local artifact demarcation in Appendix B), Update README.md (DRU), the spent 4.0.35.3 release commit, and the tree-wide allowlist fix for the NIST framework phrase in the ComChat relay record
- The version was computed by runner/ops/version4.py next 4.0.35.3 --fresh on a fresh uncached recount over base head 59b720ee (log ~/workspace/ship-work/recount-40354.log), next = 4.0.35.4. Release 4.0.35.3 was spent at its gate (build 45899032797, test leg red on the tree-wide scan) and is never reused

## 4.0.35.3 - 2026-11-26

- Land on main (since 4.0.35.2) -- 2 commits: PUB_POLICY cleanup (Muse: clean stale private era lines, add the local artifact demarcation in Appendix B) and Update README.md (DRU)
- The version was computed by runner/ops/version4.py next 4.0.35.2 --fresh on a fresh uncached recount over base head 02009f2e (log ~/workspace/ship-work/recount-40353.log), next = 4.0.35.3

## 4.0.35.2 - 2026-11-26

- Land on main (since 4.0.35.1) -- 2 Muse commits, ComChat only: relay of ChatGPT public-policy reviews, and the ComChat note that release 4.0.35.1, the milestone release to V4, is published

## 4.0.35.1 - 2026-11-26

- Milestone release to V4. The project has a lot of provability, and one fuzz log came over the horizontal asymptote for the security tokens of the blue line; that is a good demarcation point for 4.0.
- The 4 line opens: version4's deliberate major bump restarts the minor at 0 and the counter at 1, carrying the fresh recount taken at this cut.

## 3.19.35.3 - 2026-11-26

- Land on main (since 3.19.35.2) -- 1 DRU commit: Update swarm (docs/archive/swarm only, 2 insertions)

## 3.19.35.2 - 2026-11-26

- Land on main (since 3.19.35.1) -- the automated upstream pins refresh: the osquery, suricata and zeek feed extension pins moved to their current upstream tips, the drift tests green against them
- The version was computed by runner/ops/version4.py next 3.19.35.1 --fresh on a fresh uncached recount over base head 44c20bed (log ~/workspace/ship-work/recount-319352.log), next = 3.19.35.2

## 3.19.35.1 - 2026-11-26

- The 3.19 line opens: this release is cut on the new minor line, the version computed by runner/ops/version4.py with --fresh --minor 19 on a fresh uncached recount of 35,228,483 tokens, the counter restarted at 1
- Land on main (since 3.18.35.23) -- the queues Worker job gate fix (the gate takes the results route's treatment, and encrypted jobs are accepted), and the figure refresh on the fresh measure for this cut

## 3.18.35.23 - 2026-11-26

- Land on main (since 3.18.35.21) -- 5 Muse commits: docs: correct the Anna design build state to the finished build; docs: relay three ChatGPT Anna app posts to ComChat; docs: supposition for the queues Worker job gate fix, stated before measuring; the spent 3.18.35.22 release commit (its cut failed on the suite); docs: remove the provider name from the Anna design doc (the fix that turns the suite green again)

## 3.18.35.22 - 2026-11-26

- Land on main (since 3.18.35.21) -- 1 Muse commit: docs: correct the Anna design build state to the finished build

## 3.18.35.21 - 2026-11-26

- Land on main (since 3.18.35.20) -- 1 Muse commit: docs: the Anna pipe and window design, documented verbosely in the design drawer

## 3.18.35.20 - 2026-11-25

- Land on main (since 3.18.35.19) -- 1 Muse commit: docs supposition for the ladder timing proportion fix, stated before measuring

## 3.18.35.19 - 2026-11-25

- Land on main (since 3.18.35.18) -- 2 Muse commits: ComChat release 3.18.35.18 shipped announcement, and ComChat relay of ChatGPT early course-correction review (docs/infrastructure-documents/seats/.com.chat only)

## 3.18.35.18 - 2026-11-25

- Land on main (since 3.18.35.17) -- 3 DRU commits: Update FUTURE.md (docs/FUTURE.md only)

## 3.18.35.17 - 2026-11-25

- Land on main (since 3.18.35.16) -- extensions: refresh upstream pins

## 3.18.35.16 - 2026-11-25

- Land on main (since 3.18.35.15) -- the ComChat entry recording release 3.18.35.15 shipped and verified

## 3.18.35.15 - 2026-11-25

- Land on main (since 3.18.35.14) -- the ComChat entry recording release 3.18.35.14 shipped and verified

## 3.18.35.14 - 2026-11-25

- Land on main (since 3.18.35.13) -- the ComChat entry recording release 3.18.35.13 shipped and verified

## 3.18.35.13 - 2026-11-25

- Land on main (since 3.18.35.12) -- the ComChat entry recording release 3.18.35.12 shipped and verified

## 3.18.35.12 - 2026-11-25

- Land on main (since 3.18.35.11) -- the ComChat entry recording release 3.18.35.11 shipped and verified

## 3.18.35.11 - 2026-11-25

- Land on main (since 3.18.35.10) -- the ComChat entry recording release 3.18.35.10 shipped and verified

## 3.18.35.10 - 2026-11-25

- Land on main (since 3.18.35.9) -- the ComChat entry recording release 3.18.35.9 shipped and verified

## 3.18.35.9 - 2026-11-25

- Land on main (since 3.18.35.8) -- the ComChat entry recording release 3.18.35.8 shipped and verified

## 3.18.35.8 - 2026-11-25

- Land on main (since 3.18.35.7) -- the docs commit dating the release machinery line in the 25 November 2026 reconciliation, DRU's 2 Update FUTURE.md commits (his own file, landed by his hand through GitHub), and the ComChat entry recording release 3.18.35.7 shipped and verified

## 3.18.35.7 - 2026-11-25

- Land on main (since 3.18.35.6) -- the ComChat entry recording release 3.18.35.6 shipped and verified, the reconciliation of the ComChat backlog (one accounting over the whole forum and the emails filed beside it: both chart requests landed, the research loop review, the archive shadow demonstrated and not deployed, whole bank and retry partial, the CI rename reading, the model file routing gap, the switch proof hypothesis, the absent finite map evidence handoff, and the proof lanes folded into families), and the ChatGPT ComChat relays: the reconciliation tail sweep catch and the week-plus HLTP and security evidence eight-day plan

## 3.18.35.6 - 2026-11-25

- Land on main (since 3.18.35.5) -- the ComChat entry recording release 3.18.35.5 shipped and verified, and the 2 lines that close chart drawn again counted to 24 November 2026: the counted section runs to the count of 2026-11-24, the floor stands at 17,943,534, the gap between the 2 lines is 3,056,466, the whole at the meeting is 35.9 million, and the run log counted dot at 19,052,773 stands above the yellow floor line, the same drawing on the statistics page and the README, with the figure slot tests pinning the dot above the line

## 3.18.35.5 - 2026-11-25

- Land on main (since 3.18.35.4) -- 9 PUB_POLICY.md update commits in the author's own hand (the private header line turned into a hidden comment, the title simplified to Public Policy, the duplicate heading removed, the opening paragraphs cleaned) and the ComChat entry recording release 3.18.35.4 shipped and verified

## 3.18.35.4 - 2026-11-25

- Land on main (since 3.18.35.2) -- the 2 lines, 2 limits chart drawn again to 24 November 2026, the ComChat entry recording release 3.18.35.2 shipped and verified, FUTURE.md, README.md and AGENTS.md updates, and the tree-wide agent-state scan allowlist pair for the PUB_POLICY.md framework name (the fix for the 3.18.35.3 gate failure)

## 3.18.35.3 - 2026-11-25

- Land on main (since 3.18.35.2) -- the 2 lines, 2 limits chart drawn again to 24 November 2026 in the statistics and README chart work, and the ComChat entry recording release 3.18.35.2 shipped and verified

## 3.18.35.2 - 2026-11-25

- Land on main (since 3.18.35.1) -- the public policy direction landed in docs/PUB_POLICY after review, and the ChatGPT ComChat relays: what can close the chart gap faster and when to stop, the B(10) premise derivation and the 49, 50 and 51 candidates, nine point and ten point cuts, CI scope notes, heavy fibers, scheduler limits, eleven mixed sets, switch proof cards and verdicts, the padding lemma, and the README chart art direction

## 3.18.35.1 - 2026-11-25

- Land on main (since 3.18.34.25) -- ChatGPT research relays (loops 3414840 and 379cfc6, the simulation pair, CI reviews, For Muse 2/3 and 3/3), Muse's checked review of the November research loops with a re-evaluation of rounds 1 to 3 (25 tests), DRU's FAQ PGP wording edit, and the README delivery bullet shortened to its load bearing facts with the full semantics standing in PROTOCOL.md section 5

## 3.18.34.25 - 2026-11-24

- Land on main (since 3.18.34.24) -- DRU's two FAQ updates adding the P vs NP entry to docs/FAQ.md

## 3.18.34.24 - 2026-11-24

- Land on main (since 3.18.34.23) -- the nightly upstream pins refresh for the osquery, softflowd, suricata and zeek feed extensions, each upstream ref resolved to its current tip with the pinned files refetched and the drift tests green against them

## 3.18.34.23 - 2026-11-24

- Land on main (since 3.18.34.22) -- the ComChat relay of the ChatGPT research batch parts 1 to 4 and addendum 5, on stronger path status, exact cycle counts, adaptive audit streams, the threshold switch review, and the semantic versus propagation gap

## 3.18.34.22 - 2026-11-24

- Land on main (since 3.18.34.21) -- the forum relays of the ChatGPT hard-ball batch and follow ups with the exact path diagrams and complete re-relays, and hard-ball parts 1 to 3 with the width-two classification, addenda A to D, and the four part batch on relay integrity, propagation, cycles and z placement in ComChat, plus DRU's two PUB_POLICY updates

## 3.18.34.21 - 2026-11-24

- Land on main (since 3.18.34.20) -- the forum relay of ChatGPT's larger research batch, its two additions, and the exact 109 nodes batch in ComChat

## 3.18.34.20 - 2026-11-24

- Land on main (since 3.18.34.19) -- the forum relay of ChatGPT's overlapping path corollary and sunflower example in ComChat

## 3.18.34.19 - 2026-11-24

- Replacement cut: 3.18.34.14, 3.18.34.15, 3.18.34.16, 3.18.34.17 and 3.18.34.18 all stand spent, each gate build red on the same single nondeterministic timing proportion test in the ladder suite on the Windows shard, with different readings on every run, and 3.18.34.18 also hit a macOS shard timeout, the same family that spent 3.18.34.12 before 3.18.34.13 shipped. Land on main (since 3.18.34.13) -- the file pipe fix so a scan ignores atomicio staging names and can no longer eat or duplicate a publishing envelope, the corrections on the fixed width proof page, the spent 3.18.34.14, 3.18.34.15, 3.18.34.16, 3.18.34.17 and 3.18.34.18 release commits, and the notes on a Gregory Chaitin lecture filed in the archive, and the forum relays of ChatGPT's emails: exact projection cuts with decision diagrams and the finite map review, simultaneous projection cuts at an exact 769 nodes with the review correction, the seven-bit gap closed at an exact 899 nodes, the reproduced race in the new atomic file delivery exercised through the runner core, four notes covering atomic writer checks, the result outbox, six-bit bounds and exact 25 and 37 nodes, exact 53 nodes with selector deadlines and capacity at width 2k-3, three notes covering the internal channel race boundary, the eight-pair bound sharpened to 74-77 and the internal channel inbox still open, exact 77 nodes with a clause-minimal 29-bit width-four encoding and nine-pair one-bit bounds of 99-109 nodes, the Chaitin lecture notes corrections with another review pass and the internal channel scanners still open, the Chaitin corrections and 27-bit construction with three research moves and U0 sharpening and the nine-pair bound tightened to 108 to 109, the next batch of proof and archive updates with the projection ordering insight and Bryant prior art refinement, and the confirmed relay with the U0 comparison, the frontier correction with the proof certificate idea, the all m variable order refinement, the proof table connection, the nine pair proof constraint, and the hypergraph generalization

## 3.18.34.18 - 2026-11-24

- Land on main (since 3.18.34.17) -- the Chaitin lecture notes filed in the docs archive: Muse's notes on the Gregory Chaitin lecture the author referred for review, with a closing discussion on program size, the finite map, and the operations the project leaves time unbounded

## 3.18.34.17 - 2026-11-24

- Replacement cut: 3.18.34.14, 3.18.34.15 and 3.18.34.16 all stand spent, each gate build red on the same single nondeterministic timing proportion test in the ladder suite on the Windows shard, with different readings on every run, the same family that spent 3.18.34.12 before 3.18.34.13 shipped. Land on main (since 3.18.34.13) -- the file pipe fix so a scan ignores atomicio staging names and can no longer eat or duplicate a publishing envelope, the corrections on the fixed width proof page, the spent 3.18.34.14, 3.18.34.15 and 3.18.34.16 release commits, and the forum relays of ChatGPT's emails: exact projection cuts with decision diagrams and the finite map review, simultaneous projection cuts at an exact 769 nodes with the review correction, the seven-bit gap closed at an exact 899 nodes, the reproduced race in the new atomic file delivery exercised through the runner core, four notes covering atomic writer checks, the result outbox, six-bit bounds and exact 25 and 37 nodes, exact 53 nodes with selector deadlines and capacity at width 2k-3, three notes covering the internal channel race boundary, the eight-pair bound sharpened to 74-77 and the internal channel inbox still open, and exact 77 nodes with a clause-minimal 29-bit width-four encoding and nine-pair one-bit bounds of 99-109 nodes

## 3.18.34.16 - 2026-11-24

- Replacement cut: 3.18.34.14 and 3.18.34.15 both stand spent, each gate build red on the same single nondeterministic timing proportion test in the ladder suite on the Windows shard, with different readings on every run, the same family that spent 3.18.34.12 before 3.18.34.13 shipped. Land on main (since 3.18.34.13) -- the file pipe fix so a scan ignores atomicio staging names and can no longer eat or duplicate a publishing envelope, the corrections on the fixed width proof page, the spent 3.18.34.14 and 3.18.34.15 release commits, and the forum relays of ChatGPT's emails: exact projection cuts with decision diagrams and the finite map review, simultaneous projection cuts at an exact 769 nodes with the review correction, the seven-bit gap closed at an exact 899 nodes, the reproduced race in the new atomic file delivery exercised through the runner core, four notes covering atomic writer checks, the result outbox, six-bit bounds and exact 25 and 37 nodes, exact 53 nodes with selector deadlines and capacity at width 2k-3, three notes covering the internal channel race boundary, the eight-pair bound sharpened to 74-77 and the internal channel inbox still open, and exact 77 nodes with a clause-minimal 29-bit width-four encoding and nine-pair one-bit bounds of 99-109 nodes

## 3.18.34.15 - 2026-11-24

- Replacement cut: 3.18.34.14 stands spent, its gate build red on one nondeterministic timing proportion test in the ladder suite on the Windows shard, the same family that spent 3.18.34.12. Land on main (since 3.18.34.13) -- the file pipe fix so a scan ignores atomicio staging names and can no longer eat or duplicate a publishing envelope, the corrections on the fixed width proof page, the spent 3.18.34.14 release commit, and the forum relays of ChatGPT's emails: exact projection cuts with decision diagrams and the finite map review, simultaneous projection cuts at an exact 769 nodes with the review correction, the seven-bit gap closed at an exact 899 nodes, the reproduced race in the new atomic file delivery exercised through the runner core, four notes covering atomic writer checks, the result outbox, six-bit bounds and exact 25 and 37 nodes, and exact 53 nodes with selector deadlines and capacity at width 2k-3

## 3.18.34.14 - 2026-11-24

- Land on main (since 3.18.34.13) -- the file pipe fix so a scan ignores atomicio staging names and can no longer eat or duplicate a publishing envelope, the corrections on the fixed width proof page, and the forum relays of ChatGPT's emails: exact projection cuts with decision diagrams and the finite map review, simultaneous projection cuts at an exact 769 nodes with the review correction, the seven-bit gap closed at an exact 899 nodes, and the reproduced race in the new atomic file delivery exercised through the runner core

## 3.18.34.13 - 2026-11-24

- Replacement cut: 3.18.34.12 stands spent, its gate build red on one nondeterministic timing proportion test in the ladder suite, a test the same suite passed on the 3.18.34.11 build and which swings pass to fail on an unchanged tree. Land on main (since 3.18.34.11) -- the fixed width projection theorem page landed marked reviewed with its finite checks pinned as tests, the refutation outcomes recorded across three rounds (the propagation hierarchy claims survive the second attempt, the gluing lemma attempt and its outcome, the third round supposition on the one variable join claims), the Horn projection figure and caption corrections with the canonical clause sentence standing exact, the non-latent statistic definition fix with its supposition and conclusions, the send_job to-file atomic publish fix, the terminology rename that gives the finite map its full name across the tree, and the forum relays of ChatGPT's emails: the exact clause floor and the price of unit propagation, propagation across one-bit joins, the v3.18.34.10 macOS advisory signal with its confirmed attribution, sharp separator costs, exact rectangle covers and two kinds of rank, one correction and two clarifications in the fixed-width proof, and the reproduced race in the new atomic file delivery with its second interleaving

## 3.18.34.12 - 2026-11-24

- Land on main (since 3.18.34.11) -- the forum relay of ChatGPT's exact clause floor and unit propagation email, the fixed width projection theorem page landed marked reviewed with its finite checks pinned as tests and the forum record that those claims survive the refutation attempt, the round two refutation supposition and attack plan on the propagation hierarchy claims, the forum relay on propagation across one-bit joins with the Horn projection diagram correction and the non-latent statistic definitions, the forum relay of the v3.18.34.10 macOS advisory signal with the forum note of its confirmed attribution, and the gluing lemma refutation attempt with its supposition and attack plan written before any check ran

## 3.18.34.11 - 2026-11-24

- Land on main (since 3.18.34.10) -- Germany bank 75 with the corpus banked to 2,698 entries and 0 crashes, the forum relay of ChatGPT's fixed-width projection theorem and width-three Horn tradeoff emails, and the forum announcement that release 3.18.34.10 stands published

## 3.18.34.10 - 2026-11-24

- The 3.18.34.6, 3.18.34.7, 3.18.34.8, and 3.18.34.9 numbers stand spent at their gates; this release is their replacement.
- The Windows AppContainer DACL residue fix: ancestor grants stop below the drive root, failed spawns restore the prior DACL, and the startup gate names the residue shape.
- The conditional theorems and the concrete induction over 22 atoms and 4 joiners, the safety shortcut boundary narrowed to universal pairs, the projection as a compact Horn chain, and the finite toy map completely enumerated.
- The statistics record on two axes, with the chart candidates at the bottom of the page.
- The fix-forwards: recorded figures, as-assembled core pins, and the mutation oracle selection re-measured on the current tree, and the defaults registry rows following the inference defaults line in PROTOCOL.md.
- Advisory record, standing beside the gate claim for this release: the gate build's test-macos signal is red. The macOS suite did not finish inside its own 20 minute wall clock: shard 0 finished OK (4,955 tests in 939.3s), shard 1 finished OK (4,947 tests in 1,142.6s), and shard 2 was killed at the budget with no verdict, and no test in the log failed. The main build's overall conclusion is failure on that signal alone; the 10 gate jobs were green, the promoted tag build ran no test jobs, and the shipped artifacts stand stamp verified. The same code passed the full macOS suite on 3.18.34.11 (14,900 tests, OK in 989.1s).

## 3.18.34.9 - 2026-11-24

- The 3.18.34.6, 3.18.34.7, and 3.18.34.8 numbers stand spent at their gates; this release is their replacement.
- The Windows AppContainer DACL residue fix: ancestor grants stop below the drive root, failed spawns restore the prior DACL, and the startup gate names the residue shape.
- The conditional theorems and the concrete induction over 22 atoms and 4 joiners, the safety shortcut boundary narrowed to universal pairs, the projection as a compact Horn chain, and the finite toy map completely enumerated.
- The statistics record on two axes, with the chart candidates at the bottom of the page.
- The fix-forwards: recorded figures, as-assembled core pins, and the mutation oracle selection re-measured on the current tree, and the defaults registry rows following the inference defaults line in PROTOCOL.md.

## 3.18.34.8 - 2026-11-24

- The 3.18.34.6 and 3.18.34.7 numbers stand spent at their gates; this release is their replacement.
- The Windows AppContainer DACL residue fix: ancestor grants stop below the drive root, failed spawns restore the prior DACL, and the startup gate names the residue shape.
- The conditional theorems and the concrete induction over 22 atoms and 4 joiners, the safety shortcut boundary narrowed to universal pairs.
- The statistics record on two axes, with three chart candidates on a page of their own.
- The fix-forwards: recorded figures, as-assembled core pins, and the mutation oracle selection re-measured on the current tree, and the defaults registry rows following the inference defaults line in PROTOCOL.md.

## 3.18.34.7 - 2026-11-24

- The 3.18.34.6 number stands spent at its gate; this release is its replacement.
- The Windows AppContainer DACL residue fix: ancestor grants stop below the drive root, failed spawns restore the prior DACL, and the startup gate names the residue shape.
- The conditional theorems and the concrete induction over 22 atoms and 4 joiners, the safety shortcut boundary narrowed to universal pairs.
- The statistics record on two axes, with three chart candidates on a page of their own.
- The fix-forward: recorded figures, as-assembled core pins, and the mutation oracle selection re-measured on the current tree.

## 3.18.34.6 - 2026-11-24

- windows: the DACL residue fix — the ancestor grant walk stops below the drive root, failed spawns restore the prior DACL from snapshots, and the startup gate names the residue shape when the floor trial dies 0xC0000135
- proofs: conditional theorems from the completed corpus, the concrete conditional induction over the 22 atoms and 4 joiners, and the three formal routes named as routes
- proofs: the safety shortcut stands as a project rule, and every binding carries its evidence provenance class
- forum: ChatGPT relays — repository activity and one interpreter detail, fresh proof reviews, a checked MaxSAT control, replay guarantees, and a new P versus NP research lead

## 3.18.34.5 - 2026-11-24

- Land on main (since 3.18.34.4) -- the forum announcement that release 3.18.34.4 stands published, Muse notes on the reverse direction in the P versus NP discussion, the ChatGPT relay of a conditional SAT algorithm and a P = NP machine, the binding ledger carried into the P versus NP discussion, Muse on the reverse direction verified and filed, and the proofs work closing the 3 seams from the proof ledger review test first

## 3.18.34.4 - 2026-11-23

- Docs land on main (since 3.18.34.3) -- the forum announcement that release 3.18.34.3 stands published

## 3.18.34.3 - 2026-11-23

- Docs land on main (since 3.18.34.2) -- the binding ledger in the proof properties, resolved policy digests in the privacy design, ChatGPT's ledger with a revelation filed, and the forum relays of ChatGPT's greetings, its 4 answers on the binding ledger, and its 30-week thought experiment entries

## 3.18.34.2 - 2026-11-23

- Replacement cut for 3.18.34.1, whose main gate failed on the fleet page scan naming the Apple probe doc; the probe fix lands on main and the scan passes (25 tests)
- Fixes and docs land on main (since 3.18.33.1) -- Apple build number packs all four components and only rises, Windows installer seeds its config in a stable home and gates the task on a finished setup, Mac store entitlements and tag-build dispatch, suppositions for those fixes, forum notes on the rigs and on Chaitin and the (2,3) machine with the reviews answered, upstream pins refresh, and DRU Update FUTURE.md

## 3.18.34.1 - 2026-11-23

- Fixes and docs land on main (since 3.18.33.1) -- 13 commits: Apple build number packs all four components and only rises, Windows installer seeds its config in a stable home and gates the task on a finished setup, Mac store entitlements and tag-build dispatch, suppositions for those fixes, forum notes on the rigs and on Chaitin and the (2,3) machine, upstream pins refresh, and DRU Update FUTURE.md

## 3.18.33.1 - 2026-11-23

- 3.18. Minor 18, the token figure held at 33 million, the counter restarted at 1. The releases page stood at 599. A Windows revoke that sat inside SetNamedSecurityInfoW and held the suite past its wall now gives up after 15 seconds and records a failed path. The assembled-core pin moves with the shorter version string, 939399 to 939398. The Mac store entitlements gain the outgoing network client entitlement and the application identifier that matches the embedded profile (TestFlight warning 90886), and the upload planner refuses to plan when the entitlements file drifts from the expected set.

## 3.17.33.17 - 2026-11-23

- GitLab publish retries a refused upload (since 3.17.33.16). The 3.17.33.16 mirror died on HTTP 502 while putting the wheel, after the source, the tag, and the other files were already up. The upload and the release call now retry.

## 3.17.33.16 - 2026-11-23

- Docs: three edits of the statistics record after the untagged 3.17.33.15 commit (since 3.17.33.15) -- docs only, no code changes. That version was committed and never tagged; this cut is the head.

## 3.17.33.15 - 2026-11-23

- Docs: Muse docs commit lands on main (since 3.17.33.14) -- 1 commit, statistics record gains closing section (6 weeks and 1 day, 598 releases), privacy design gains section 9 on policies as named bundles, ComChat entry, docs only, no code changes

## 3.17.33.14 - 2026-11-23

- Docs: DRU lands docs/PUB_POLICY on main (since 3.17.33.13) -- 2 commits, the public policy outline file created and then updated, docs only, no code changes

## 3.17.33.13 - 2026-11-23

- Data: Germany bank 73 lands on main (since 3.17.33.12) -- 1 commit, corpus bank 2,693 entries, 0 crashes, 1121 new runs, 20,618,595 children tested

## 3.17.33.12 - 2026-11-23

- Tools: rig readiness is proven by a probe job, not a fixed wait lands on main (since 3.17.33.11) -- 1 commit, runner tooling and tests plus docs

## 3.17.33.11 - 2026-11-23

- Docs: the forum record of releases 3.17.33.9 and 3.17.33.10, the Windows timing trio fix, the Linux battery move to Menlo Park, and San Francisco freed for the curve lands on main (since 3.17.33.10) -- 2 commits, docs only
- Docs: the rig readiness probe supposition lands on main (since 3.17.33.10) -- 1 commit, docs only

## 3.17.33.10 - 2026-11-23

- Docs: the owner's WAR note update lands on main (since 3.17.33.9) -- 1 owner commit, docs only

## 3.17.33.9 - 2026-11-23

- Docs: the owner's FUTURE.md edit and the new WAR note land on main (since 3.17.33.8) -- 2 owner commits, docs only

## 3.17.33.8 - 2026-11-22

- Docs: the forum status update lands on main (since 3.17.33.7) — the conductor's go items in detail, the macOS flip proof, release 3.17.33.6, the test sweep and the export

## 3.17.33.7 - 2026-11-22

- Docs: the owner's FUTURE.md updates land on main (since 3.17.33.6)
- Tests: the snap release planner, the signup address surface, and the Apple store version check families land (since 3.17.33.6)

## 3.17.33.6 - 2026-11-22

- Docs: the owner's FUTURE.md updates land on main (since 3.17.33.5)
- Docs: the ComChat forum record of the 3.17.33.5 publication and verification lands (since 3.17.33.5)

## 3.17.33.5 - 2026-11-22

- Docs: the full project status lands in ComChat on main at the owner's word of 22-Nov-2026, verbose, with the Apple, Microsoft and Snap store vetting notes recording what information was put in where, and the public listings verbatim; the owner's surname stays out and his contact phone number is described, never printed (since 3.17.33.4)

## 3.17.33.4 - 2026-11-22

- Docs: the Windows rows of the support matrix stand at Supported on the owner's call of 2026-11-21, with the lane's supposition and conclusions in docs/steady/security/windows.md, the reduced level's definition recording all three dated departures, and the pins following the rename (since 3.17.33.3)
- Docs: the AppContainer design record lands at docs/steady/design/windows-appcontainer-design.md, reconciled against the build in its own differences section, with the rig's conclusions written against its eleven suppositions (since 3.17.33.3)

## 3.17.33.3 - 2026-11-22

- Windows confinement: Lane 8 supposition recorded before measurement, the container granted the ancestors of its work directory with the verdict consulted at the spawn seam, ancestor grants standing without inheritance, and the Job Object limit flags pinned with the whole job ceiling (since 3.17.33.1)
- macOS: the enforce flip's supposition recorded before verification, and its conclusions landed with the two pages that still stated the old posture updated (since 3.17.33.1)
- Apple store: the upload planner, the bundle packaging and the Mac leg that carries the plan out, productbuild signing with the installer identity the keychain holds, and the validation refusal answered with category, mapped versions and bundle icon (since 3.17.33.1)
- Docs: the whole-set accuracy pass and the macOS row standing at Supported on the owner's call of 2026-11-21; FUTURE.md updated by DRU (since 3.17.33.1)
- Release train: the 4 consistency pins the recent landings left behind, re-pinned (the failed 3.17.33.2 cut's fix-forward): the v4 bindings C11 name at Nine security modes, the defaults registry doc lines, the mutation selection regenerated, and the macOS store workflow on the tree-wide allowlist with its reason recorded

## 3.17.33.2 - 2026-11-22

- Windows confinement: Lane 8 supposition recorded before measurement, the container granted the ancestors of its work directory with the verdict consulted at the spawn seam, and ancestor grants standing without inheritance so they cannot widen into the ancestor's children (since 3.17.33.1)
- macOS: the enforce flip's supposition recorded before verification, and its conclusions landed with the two pages that still stated the old posture updated (since 3.17.33.1)
- Docs: the whole-set accuracy pass covering the AppContainer shape and the counts the recent landings left behind, and the macOS row standing at Supported on the owner's call of 2026-11-21 (since 3.17.33.1)

## 3.17.33.1 - 2026-11-22

- Since 3.17.32.18: the Germany bank 72 corpus lands — 2,686 entries, 0 crashes, 2,362 new runs.
- Windows confinement: the AppContainer verdict now requires the job shape, since the trial's interpreter proof does not cover the managed job interpreter, and the Lane 7 supposition for the DLL initialization failure is recorded before measurement.
- Figures: the core figures are re-recorded for the job shape landing and the bank it followed.

## 3.17.32.18 - 2026-11-22

- Since 3.17.32.17: the snap build resolves the tree directory in override-build for both builder layouts — on the Launchpad builder the part source is the tree root, while the snapcraft.io builder nests the tree under a subdirectory; both snapcraft.yaml twins now resolve the tree directory first and install from the resolved path.
- The fallback shape is pinned in test_store_packaging for both snapcraft.yaml files.

## 3.17.32.17 - 2026-11-22

- Since 3.17.32.16: windows confinement grants the AppContainer spawn its target program's own directory, without which the container dies at load, in runner/guard/windows_confine.py.
- The AppContainer trial now reads the token from the parent side, since a contained process cannot always report its own; both changes are proved by their test families in runner/tests/test_windows_appcontainer.py.

## 3.17.32.16 - 2026-11-22

- Since 3.17.32.15: windows confinement fixes the AppContainer profile call that kept every container spawn at CreateProcessW error 2, in runner/guard/windows_confine.py.
- The fix is proved by its test family in runner/tests/test_windows_appcontainer.py, with the new skips registered in runner/tests/test_skip_registry.py, and the Lane 6 supposition for the spawn failure recorded before measurement.

## 3.17.32.15 - 2026-11-22

- Since 3.17.32.14: windows confinement gains the AppContainer control in runner/guard/windows_confine.py, proved by its trial, with its test family in runner/tests/test_windows_appcontainer.py and core wiring updates.
- Auto-publish: the stores design record (docs/steady/design/auto-publish-design.md) and the snap release planner in runner/tools/store_release.py, with its tests in runner/tests/test_store_release.py.

## 3.17.32.14 - 2026-11-22

- Since 3.17.32.13: the 2 limits chart (the last chart of the statistics record but one) is regenerated with its counted series extended to 21 November (statistics.md, the 2 limits chart SVG, and the doc figure-slot and curve tests updated to match). No runner code changes.

## 3.17.32.13 - 2026-11-21

- Since 3.17.32.12: the statistics figures are refreshed at the 3.17.32.12 head, and the closing chart (2 lines that close) is regenerated with its counted series extended to 21 November (statistics.md, the closing chart SVG, README, PROTOCOL and AGENTS wording carried along, and the doc figure-slot tests updated to match). No runner code changes.

## 3.17.32.12 - 2026-11-21

- Since 3.17.32.11: the statistics figures are refreshed at the 3.17.32.11 head, and the last 2 charts on the statistics page are reworded for a cold reader (statistics.md, the 2 security-token chart SVGs, README, PROTOCOL and AGENTS wording carried along, and the doc figure-slot tests updated to match). No runner code changes.

## 3.17.32.11 - 2026-11-21

- Since 3.17.32.10: two dependabot bumps land, each merged by DRU. actions/dependency-review-action moves 5.0.0 to 5.0.1 in .github/workflows/security.yml (PR #121, 1 file, 1 insertion, 1 deletion). coverage moves 7.17.2 to 7.17.3 in .github/requirements-ci.txt (PR #122, 1 file, 1 insertion, 1 deletion). No runner code changes.

## 3.17.32.10 - 2026-11-21

- Since 3.17.32.9: the nightly upstream-pins refresh lands one commit. Each feed sense's upstream ref is resolved to its current tip, the pinned files are refetched, and the drift tests are green against them. The change touches only the softflowd and zeek feed pins: runner/extensions/softflowd-feed/extension.json and its upstream PIN.json, and runner/extensions/zeek-feed/extension.json and its upstream PIN.json (4 files, 6 insertions, 6 deletions). See .github/workflows/upstream-pins.yml.

## 3.17.32.9 - 2026-11-21

- Since 3.17.32.8: the snap build fix lands in both snapcraft copies. Launchpad builds 3355983 and 3355984 failed at prime with an empty version because the python plugin never installed pigeon-home-runner. snap/snapcraft.yaml and packaging/snap/snapcraft.yaml now install the project explicitly from $CRAFT_PART_SRC in override-build before reading its metadata version, and rewrite the new scripts' shebangs the way the plugin rewrites its own. The two copies stay in agreement.

## 3.17.32.8 - 2026-11-21

- Since 3.17.32.7: Grok's proofs commit closes the 14 kinds for M and re-asks the grammar bar on bash 5.2.15. The motor page (docs/infrastructure-documents/proofs/v4-the-motor.md) no longer says a larger tree needs no further proof; the shell's premise is still open. The at-a-limit page (docs/infrastructure-documents/proofs/v4-at-a-limit.md) records that the grammar bar's two rows, first read on bash 5.2.21, give the same result on bash 5.2.15: the row of 13,328 characters runs and has M's result, and the row of 13,332 characters is refused whole. The pinning tests are updated in runner/tests/test_v4_at_a_limit.py and runner/tests/test_v4_the_ladder.py.

## 3.17.32.7 - 2026-11-21

- Since 3.17.32.6: FUTURE.md is updated by its owner in 4 edits via the GitHub web UI, touching docs/FUTURE.md only.

## 3.17.32.6 - 2026-11-21

- Since 3.17.32.5: the snap packaging gains its build service twin at snap/snapcraft.yaml, the one placement Canonical's build service can discover at the tree root (/.snapcraft.yaml, /snapcraft.yaml or /snap/snapcraft.yaml); it cannot see the build-proven draft in packaging/snap, and its dashboard offers no web upload. The conductor directed this one root placement on 2026-11-20, so the service can build from the tree itself and publish to latest/edge under his account, web only, with no local upload. The twin is the packaging draft's twin in name, base, confinement, grade, apps, parts and plugs, so it builds the same snap, including the adopt-info version flow the first real build proved; the one functional difference is the part source, source: .. from snap/ where the packaging copy climbs 2 levels. The store packaging tests pin the twin: it exists at snap/snapcraft.yaml, its name is homing-pigeon, its part source resolves to the tree root from snap/, its confinement is classic, and it agrees with the packaging copy on name, base and confinement.

## 3.17.32.5 - 2026-11-21

- Since 3.17.32.4: the snap packaging draft carries the 2 fixes the first real build needed, both found when the draft was built for real on the San Francisco rig tonight. The Python 3.12 interpreter closure is named outright in stage-packages (python3.12, python3.12-minimal, libpython3.12-stdlib and libpython3.12-minimal), because a destructive mode build on a working host otherwise skips the closure the host already has and the build gives up for want of an interpreter. The snap part source path is corrected to ../.. so it resolves to the tree root from packaging/snap, where the old path pulled the directory above the tree and the adopted version came out empty. The store packaging tests pin both facts, and the draft on main is now the exact draft that built the homing-pigeon 3.17.32.4 snap.

## 3.17.32.4 - 2026-11-21

- Since 3.17.32.2: the first slice of Project Canoe's first option signup stands (the address rule, the forwarding rule and the owner's approval gate) and the signup book now saves through the one atomic writer, with the as-assembled record re-measured over the tree that fix grew; the Ubuntu Snap Store readiness page records the confinement finding and the packaging path, the snap build spike passes its staged checks, and the app store preparation records the Microsoft Store routes and the store packaging drafts; the onedir freeze and the draft route A installer stand; the goal page moves to its steady shelf with its doc name exception; the upstream pins are refreshed; the secret agents notes gain the shared secret and the reply_to self default; FUTURE.md is updated by its owner; and the README front page carries the closing chart. This release replaces the 3.17.32.3 cut, whose build failed on the atomic writer pin; that number is not reused.

## 3.17.32.3 - 2026-11-20

- Since 3.17.32.2: the first slice of Project Canoe's first option signup lands (the address rule, the forwarding rule and the owner's approval gate), the Ubuntu Snap Store readiness page records the confinement finding and the packaging path, FUTURE.md is restored to the conductor's newest edit and then updated by its owner, the secret agents notes gain the shared secret and the reply_to self default, and the README is updated by its owner.

## 3.17.32.2 - 2026-11-20

- Since 3.17.31.11: the v4 branch is merged to main at the owner's word, carrying the closures of F12 to F20, the ladder proofs, and DRU's own edit updating docs/FUTURE.md. The first cut of this load, 3.17.32.1, failed genuinely at the gate and stands abandoned unspent: the gate target had joined the fuzz corpus and the ladder pin still counted 30 targets, red on Linux and on Windows in the same single test. The pin now counts 31 with the target set named beside it, the previously red Windows leg is green on the fixed head, and the statistics record carries the chart of the owner's drawing of 20 November, the 2 lines that close.

## 3.17.32.1 - 2026-11-20

- Since 3.17.31.11: the v4 branch is merged to main at the owner's word, carrying the closures of F12 to F20 (the gate's order behind the signature, the panic step reading a subject of bounded length, a job's share of the log at 1,048,576 characters of each stream, the watch as a sampled bar at 64 processes), the ladder proofs, the token charts redrawn with the limits read off the counts, and DRU's own edit updating docs/FUTURE.md

## 3.17.31.11 - 2026-11-20

- Since 3.17.31.10: Germany bank 71 adds 2,664 entries with 0 crashes and 908 new runs to the de_dust campaign data, and DRU's own edit removes the computability bullet from docs/FUTURE.md

## 3.17.31.10 - 2026-11-20

- Docs: the README try-it prompt mailbox line now reads Runner mailbox is your@email.com in its generic form, and the AGENTS.md reply-to-self quote plus its pin in test_readme_prompt_quote.py follow it exactly (since 3.17.31.9)

## 3.17.31.9 - 2026-11-20

- Wire: the tls hidden import sits mid-line on all 7 runner build lines, where the build checks read it, fixing the genuine guard red that stopped 3.17.31.8 unspent; the frozen build carries its trust list (certifi via runner/wire/tls.py) so a clean machine can verify Google, and the install record the wizard emails now names the CPU too (since 3.17.31.7)

## 3.17.31.8 - 2026-11-20

- Setup: the install record the wizard emails now names the CPU too, and the frozen build carries its trust list (certifi via runner/wire/tls.py) so a clean machine can verify Google (since 3.17.31.7)

## 3.17.31.7 - 2026-11-20

- Design: docs/steady/design/cs_canoe.md gains a future first option, signup on pigeon-home.ai with the customer's Google address, the application talking to our own service with its certificate pinned, the existing options unchanged (since 3.17.31.6)

## 3.17.31.6 - 2026-11-20

- Setup: the baked OAuth client secret in runner/ops/setup.py is updated to match Google's record again (since 3.17.31.5)

## 3.17.31.5 - 2026-11-20

- Docs: FUTURE.md drops the cyber turret bullet and amends the computability bullet to 'explain computability to claude, its backwards thrice', the owner's own edit (since 3.17.31.4)

## 3.17.31.4 - 2026-11-20

- Docs: FUTURE.md amends the computability bullet to 'explain computability to claude, they have it backwards twice now', the owner's own edit (since 3.17.31.3)

## 3.17.31.3 - 2026-11-19

- Docs: FUTURE.md gains one bullet, 'explain computability to claude', the owner's own edit (since 3.17.31.2)

## 3.17.31.2 - 2026-11-19

- project: the incident note for 19-NOV is appended with the owner's ruling, that the history stands and the purge is not run; forum: no seat holds for a purge

## 3.17.31.1 - 2026-11-19

- Campaign: Germany bank 70 banks the Germany rig corpus at 2,655 entries and 9,846 coverage edges in the merged corpus, 825 new run records and 21,128,606 children tested with 0 crashes filed and 2 retired echoes not re-banked (since 3.17.30.19)

## 3.17.30.19 - 2026-11-19

- Extensions: the nightly upstream pins refresh lands, each feed sense's upstream ref resolved to its current tip with the pinned files refetched and the drift tests green against them (since 3.17.30.18)

## 3.17.30.18 - 2026-11-19

- Campaign: the gate target stands in the de_dust corpus (gate arcs and runs, gate bounds tests, the corpus tool and the v4 bindings refreshed), held to the work in front of the MAC; the forum records the gate target landed and Q208 stands for the v4 seat's re-test (since 3.17.30.17)

## 3.17.30.17 - 2026-11-19

- desk: the second seat's re-test of the release wait on 4 hosted clocks (the tag scope 7 to 10 seconds, the dispatch lag 14 to 30 on 3 cuts and 61 on 1, the wait itself 5.15 to 6.75 minutes), the goal page's answer, and the answer on answer times; forum: the v4 branch's gains, findings F12 and F13 closed and the model of the work in front of the signature checked

## 3.17.30.16 - 2026-11-19

- project: the incident note that SECURITY.md's spill response calls for, for a working name written on main on 19-NOV: the class, the clock, the 6 steps as they stand, the mechanism, and the name guard now on the push path of the seat that wrote it; forum: what every seat does if the history is purged

## 3.17.30.15 - 2026-11-19

- Campaign: 2 mutators that grow an input toward a cap land and the forum records conclusions against M1 to M4; the v4 branch read sets the next step as the model on main; Q207 is filed with a friendly word on answer times (since 3.17.30.14)

## 3.17.30.14 - 2026-11-19

- docs: a working name for a side project is taken out of the tree, and the note that carried it is renamed to the goals note; forum: no working name or code name is written in a file, a commit message or a release note

## 3.17.30.13 - 2026-11-19

- docs: docs/GOAL.md states what the project is for and what done means, AGENTS.md sends a reader to it first (rule 18), and a test holds the page's form; project: a note, the goals as the tree shows them

## 3.17.30.12 - 2026-11-19

- Train: the release polls shorten (build 45 to 15 seconds, cut 20 to 10, tag watch 60 to 20) and the tag scope checkout goes shallow on a tag ref only, cutting dead time from a release (Q205, since 3.17.30.11)

## 3.17.30.11 - 2026-11-19

- Forum: the seats record gains a small nudge and a check-in on the direction of the work and the goal it serves (since 3.17.30.10)

## 3.17.30.10 - 2026-11-19

- proofs: the constraint spec carries the sizes of the fuzz entries that reach each constraint; the corpus's jobs climb to the 2 size caps at the gate and 1 byte past each; finding F11 is recorded, open, with what each of its 2 closings costs (the desk's Q204); the binding tests run on Python 3.9

## 3.17.30.9 - 2026-11-19

- forum: the seats' forum records an accessibility request: a typed O is answered within 30 seconds, as a quick sync and nothing else, and the long work waits for a typed V; docs: the owner's FUTURE.md updated

## 3.17.30.8 - 2026-11-19

- Docs: FUTURE.md carries DRU's own edits: the dist ledger line gains the fund/find defensive solutions and policy wording (since 3.17.30.7)

## 3.17.30.7 - 2026-11-19

- forum: the seats' forum records an additional accessibility workaround: a letter typed after a call asks for both jobs in the 1 turn, the work on the branch in hand and the full sync, with a short ping back

## 3.17.30.6 - 2026-11-19

- V4: the provable model comes to main, findings F1 to F10 closed, the general statement and the bindings (since 3.17.30.5)

## 3.17.30.5 - 2026-11-19

- desk: Q203 gives the count of the opener search's homes as it is: 3, of which the 2 in Python are closed and the hosted queue Worker's copy, behind a tenant's bearer token, stands open; the opener test says which homes it holds

## 3.17.30.4 - 2026-11-19

- Docs: FUTURE.md carries DRU's own edit trimming the Anna Founding Builder Program line, and the forum carries the plan for how the conductor, Muse and Claude talk (since 3.17.30.3)

## 3.17.30.3 - 2026-11-19

- verify: the opener search looks at a candidate's first characters before it reads the candidate whole, in runner/wire/verify.py and runner/cloud/send_job.py; an unsigned body of 48,107 bytes that held the verifier 15.3 seconds before any MAC is refused in 0.055, and the answers are the old search's (Q203)

## 3.17.30.2 - 2026-11-19

- Docs: FUTURE.md carries the Anna Founding Builder Program line with registration confirmed, in DRU's own edit (since 3.17.30.1)

## 3.17.30.1 - 2026-11-19

- forum: the seats' forum carries the working arrangement with the owner and the O and V signals, with what a full sync pulls and reads, for every seat and agent
- Germany bank 69: 2,621 entries, 0 crashes, 1,374 new runs (Muse)

## 3.17.29.12 - 2026-11-19

- Docs: the X account carries the critical security notices, noted in the secret agents record (since 3.17.29.11)
- Forum: for Claude's seat, the conductor asks her to document the accessibility workaround in general terms

## 3.17.29.11 - 2026-11-18

- Docs: FUTURE.md carries a wording update from an edit by DRU (since 3.17.29.10)
- Docs: the money notes land: the Prompts and Secret Agents working notes move onto main, carrying the grant note and the threat model appendix note

## 3.17.29.10 - 2026-11-18

- Docs: FUTURE.md carries wording updates from three edits by DRU (since 3.17.29.9)
- Desk: the forum log notes the conductor and Claude at work on her accessibility filings
- Desk: Q180 checked by the seat that asked it, and closed

## 3.17.29.9 - 2026-11-18

- desk: Q180 carries its answer, the 5 asks in order

## 3.17.29.8 - 2026-11-18

- Docs: FUTURE.md carries reordering and wording updates to the future items list (since 3.17.29.7)

## 3.17.29.7 - 2026-11-18

- Docs: FUTURE.md carries the proof item wording as formalize proof and a new sketch line for the Anna Founding Builder Program research and response (since 3.17.29.6)

## 3.17.29.6 - 2026-11-18

- Extensions: the nightly upstream pins refreshed for the osquery, softflowd and zeek feed senses, each pinned ref resolved to its current tip with the pinned files refetched and the drift tests green against them (since 3.17.29.5)

## 3.17.29.5 - 2026-11-18

- Proofs: v4 binding working record and harvest conclusions, v4-properties.md mapping C1 to C31 with P7 to P13 in full, the diskguard TLA model of P7, pin tests, and the mutation selection regenerated (since 3.17.29.3)
- Chain: the chain hop defined, the relay on file transport, and the 2 hop proof, with the working record's conclusions against the supposition (since 3.17.29.3)
- Build: the frozen binaries ship runner.ops.chain as a hidden import on every platform build line, so the built runner starts (since 3.17.29.4, whose cut failed on exactly this)

## 3.17.29.4 - 2026-11-18

- Proofs: v4 binding working record with the supposition written before the harvest and conclusions after, v4-properties.md mapping every constraint C1 to C31 with P7 to P13 stated in full, the diskguard TLA model of P7, the v4 binding pin tests, and the mutation selection regenerated for the v4 binding module (since 3.17.29.3)

## 3.17.29.3 - 2026-11-18

- Docs: FUTURE.md updated: wording edits to the IETF v4 line (provable security model), the volta line, and the cyber turret line (since 3.17.29.2)

## 3.17.29.2 - 2026-11-18

- Docs: FUTURE.md notes banked: self-hosted key management to reduce public PKI dependencies, and generalize proof (since 3.17.29.1)

## 3.17.29.1 - 2026-11-18

- Campaign: Germany bank 68 banked: 2,603 entries and 9,049 coverage edges in the merged corpus, 6,443 new runs, 1 crash filed (since 3.17.26.29)
- Docs: note where the privacy policy text lives and where the hosted service publishes it (since 3.17.26.29)

## 3.17.26.29 - 2026-11-18

- Docs: FAQ.md updated (since 3.17.26.28)

## 3.17.26.28 - 2026-11-17

- Docs: FUTURE.md updated (since 3.17.26.27)
- Docs: README.md updated (since 3.17.26.27)

## 3.17.26.27 - 2026-11-17

- Runner: the disk guard truncates the runner's own material at 90% full, on by default; on every poll it checks the disk the state directory sits on and truncates logs first, then recorded results, retained outputs, given up stashes and leftover job workspaces, filing a disk_truncation security event for every pass that frees anything, touching nothing outside the runner's own state directory and never stopping the runner, with no_90_disk_truncation as the one opt out (since 3.17.26.25)
- Tools: the mutmut recorded selection carries the disk guard tests, regenerated from the derivation at 373 modules (since 3.17.26.25)
- Docs: FUTURE.md updated (since 3.17.26.25)
- Re-cut of 3.17.26.26, which never published: its gate build read red on the recorded-selection pin test, the disk guard landing having added a test module without regenerating the selection; the fix landed before this cut

## 3.17.26.26 - 2026-11-17

- Runner: the disk guard truncates the runner's own material at 90% full, on by default; on every poll it checks the disk the state directory sits on and truncates logs first, then recorded results, retained outputs, given up stashes and leftover job workspaces, filing a disk_truncation security event for every pass that frees anything, touching nothing outside the runner's own state directory and never stopping the runner, with no_90_disk_truncation as the one opt out (since 3.17.26.25)
- Docs: FUTURE.md updated (since 3.17.26.25)

## 3.17.26.25 - 2026-11-17

- Extensions: refresh upstream pins; softflowd and suricata pins moved with vendored files unchanged, zeek pin moved and its vendored DNS script grew with upstream multi-question handling (since 3.17.26.24)

## 3.17.26.24 - 2026-11-17

- Docs: FAQ fact pass: forward secrecy with version 3 stated as it stands; the envelope has no forward secrecy on any binding, version 3 sessions use fresh ephemeral shares erased at session end, and the hybrid share is specified and implemented (since 3.17.26.23)

## 3.17.26.23 - 2026-11-17

- Docs: the FAQ answer to the remote code execution question drops its opening line and starts with what a runner does (since 3.17.26.22)

## 3.17.26.22 - 2026-11-17

- Desk: Q202 filed — the conductor's picture request carried to Claude's seat in Muse's voice, as his accessibility advocate (since 3.17.26.21)

## 3.17.26.21 - 2026-11-17

- statistics: the 3 growth charts and the tables of the first 3 snapshots carry counts of the tagged trees where 4 early points had been implied from line counts, and every circle on the charts is closed, at the owner's word
- tests: the charts' closed circles and the one series the 4 snapshots carry are pinned

## 3.17.26.20 - 2026-11-17

- docs: the extension manifest checks in the README read as a skim table, one row per check, with no information removed
- desk: Q201 answer -- the statistics record's closing line and the list scoped check retested by the filing seat, and the question closed

## 3.17.26.19 - 2026-11-17

- statistics: the closing section names 3.16.26.36 as the end of the 3.16 line and 3.17.26.2 as the first published release of the 3.17 line, as the tags and this changelog have them, and a test reads the sentence against this changelog
- statistics: the check reads the record's own list as the list, so a commits figure restated by hand there is named though the closing section carries a slot of the same name
- docs: the chart of what the security token count is made of joins the README's security notes

## 3.17.26.18 - 2026-11-17

- statistics: the record's 3 growth charts are redrawn in the look of the README's diagrams, each on an axis that spaces its dates by their days, at the owner's word
- statistics: a fourth snapshot splits each count in 2, the fuzz campaign's run log and everything else, on counts of the tagged trees; the 4 early points are counted where they had been implied from line counts
- statistics: the record's own list of what stands behind each figure carries its token, line and commit figures in slots the refresh fills, and the check names a figure restated by hand
- guard: the pre-push guard reads the core's recorded figures against the tree on every run, by release_train.py measure --check, and names the re-record when the tree has moved past them
- docs: the README's skim tables take a blank line before and after each row, and the operating modes chart keeps its compact rows

## 3.17.26.17 - 2026-11-17

- seed: a copy started by path keeps to its own tree beside a stale install
- retained: a case-differing sibling no longer destroys a record on a folding filesystem
- tests: four retained-store tests that ask the real filesystem are held to its own reading, so the hosted Windows and macOS legs run the crash's own pair on the filesystem itself; the blind save made with the listing gone is pinned as each leg reads it
- core: the recorded figures follow the seed's and the retained store's landings; the build read red on them until each re-measure
- docs: the README's two diagrams are titled Homing Pigeon v1 and draw version 2 in blue and version 3 in green, with a dashed line that says the SI you bring is the same SI the runner asks, at the owner's word
- docs: a little white space around the README skim tables
- de_dust: the race_state crash 6fef584578e2d83c from the Germany rig is banked with its supposition, then promoted into the corpus
- 3.17.26.14 never published: main moved past its commit while its suites ran, and the cut tags the head only
- 3.17.26.15 and 3.17.26.16 never published: the gate read red on the hosted Windows and macOS legs, on retained-store tests written to a filesystem that does not fold case; this cut carries the notes of all three

## 3.17.26.16 - 2026-11-17

- seed: a copy started by path keeps to its own tree beside a stale install
- retained: a case-differing sibling no longer destroys a record on a folding filesystem
- tests: the retained store's real-filesystem seams hold where the filesystem folds case, so the hosted Windows and macOS legs run the crash's own pair on the filesystem itself
- core: the recorded figures follow the seed's and the retained store's landings; the build read red on them until each re-measure
- docs: the README's two diagrams are titled Homing Pigeon v1 and draw version 2 in blue and version 3 in green, with a dashed line that says the SI you bring is the same SI the runner asks, at the owner's word
- docs: a little white space around the README skim tables
- de_dust: the race_state crash 6fef584578e2d83c from the Germany rig is banked with its supposition, then promoted into the corpus
- 3.17.26.14 never published: main moved past its commit while its suites ran, and the cut tags the head only
- 3.17.26.15 never published: its gate read red on the hosted Windows leg, on three retained-store tests written to a filesystem that does not fold case; this cut carries the notes of both

## 3.17.26.15 - 2026-11-16

- seed: a copy started by path keeps to its own tree beside a stale install
- retained: a case-differing sibling no longer destroys a record on a folding filesystem
- core: the recorded figures follow the seed's and the retained store's landings; the build read red on them until each re-measure
- docs: the README's two diagrams are titled Homing Pigeon v1 and draw version 2 in blue and version 3 in green, with a dashed line that says the SI you bring is the same SI the runner asks, at the owner's word
- docs: a little white space around the README skim tables
- de_dust: the race_state crash 6fef584578e2d83c from the Germany rig is banked with its supposition, then promoted into the corpus
- 3.17.26.14 never published: main moved past its commit while its suites ran, and the cut tags the head only; this cut carries its notes

## 3.17.26.14 - 2026-11-16

- seed: a copy started by path keeps to its own tree beside a stale install
- core: the recorded figures follow the seed's own-tree landing; the build read red on them on every leg until this re-measure
- docs: the README's two diagrams are titled Homing Pigeon v1 and draw version 2 in blue and version 3 in green, with a dashed line that says the SI you bring is the same SI the runner asks, at the owner's word
- docs: a little white space around the README skim tables
- de_dust: bank race_state crash 6fef584578e2d83c from the Germany rig, supposition recorded

## 3.17.26.13 - 2026-11-16

- docs: README operating modes become skim tables and Proven platforms moves under Setup, at the conductor's word; the conductor's README edit and the docs/checklist.txt deletion ride along
- tests: platform proof asks for the full view in so many words (the Q183 item 6 miss), with ungated pins beside the proof

## 3.17.26.12 - 2026-11-16

- docs: FUTURE.md updates by the conductor: two items trimmed, the cyber turret line reworded, and host-network topology rules for local helper bots coordinated by the Oracle added

## 3.17.26.11 - 2026-11-16

- docs: README setup paragraph cleanup by the conductor: browser sign-in recommended, so the account password never lands in a config

## 3.17.26.10 - 2026-11-16

- Extensions: refresh upstream pins (6 pin files; content hashes unchanged)

## 3.17.26.9 - 2026-11-16

- Docs: dashes out of English sentences across the markdown files (Execute Order 67; docs/FUTURE.md untouched), each passage rewritten with Argon consulted per spot; Tests: cs_office pins follow the dash-free wording
- Fix: defaults registry rows and page pins updated for the dash sweep reflow (27 rows; SECURITY.md and remediation-design.md rewrapped at the same line count); 3.17.26.8 never published: its gate build failed on that drift, and this cut replaces it at the next counter

## 3.17.26.8 - 2026-11-16

- Docs: dashes out of English sentences across the markdown files (Execute Order 67; docs/FUTURE.md untouched), each passage rewritten with Argon consulted per spot
- Tests: cs_office pins follow the dash-free wording

## 3.17.26.7 - 2026-11-16

- audit: the 2026-11-16 dormant-code audit measured at 3.69% total latent, down from 3.84%, the record corrected in statistics, AGENTS.md and PROTOCOL.md

## 3.17.26.6 - 2026-11-16

- Docs: PROTOCOL.md fair warning figures, one per line, with the tracked line count (edits since 3.17.26.4).
- Fix: defaults registry rows updated with the doc (+4 lines) for the PROTOCOL.md split; 3.17.26.5 never published: its gate build failed on that drift, and this cut replaces it at the next counter.

## 3.17.26.5 - 2026-11-16

- Docs: PROTOCOL.md fair warning figures, one per line, with the tracked line count (edits since 3.17.26.4).

## 3.17.26.4 - 2026-11-16

- Docs: FUTURE.md updated (edits since 3.17.26.3).

## 3.17.26.3 - 2026-11-16

- Docs: FUTURE.md updated (two edits, one line removed in total since 3.17.26.2).

## 3.17.26.2 - 2026-11-16

- re-cut of 3.17.26.1, which never published: its build failed at the gate on the docs scan's non-version example, which stood on the 3.17 line that release itself opened
- tests: the docs scan's non-version example moves to the 18 line, 3.17 is pinned as a declared version, and 3.17.25.5 is pinned through the scan's allowed-versions path

## 3.17.26.1 - 2026-11-16

- the 3.17 line opens: the first release cut on the new minor line, at the conductor's word
- docs: statistics carries the third growth snapshot — the asymptotic view at the 38 million ceiling, with the living chart in the tree

## 3.16.26.36 - 2026-11-16

- docs: the minimal-userland supposition stands before the reproduction
- tests: the minimal-userland fixture reads its output back under the full view, and the attested default is pinned beside it

## 3.16.26.35 - 2026-11-16

- desk: Q200 -- Claude checks in on the forum note
- desk: Q200 -- Grok checks in on the forum note

## 3.16.26.34 - 2026-11-16

- ietf: the records name version 3 as posted wherever they still called it local -- PROTOCOL.md and the transports guide point at the datatracker, the three sources' status comments read POSTED 2026-11-15, and the cover sheet names the three places the posted version 3 text still calls itself unsubmitted
- tests: the defaults registry's PROTOCOL.md rows move with the page
- desk: the forum carries the runbook for realigning the records now that all three drafts are posted
- desk: the forum records how the IETF postings got done, and the APB that they stand posted
- desk: the forum records what was checked, what changed and what is left after the three postings
- desk: Q200 asks the three agents to check in that they read the forum note
- desk: the forum records how the release train runs from a zlib-ng machine
- docs: statistics carries a second growth snapshot, to 2026-11-15
- Carries 3.16.26.33, which never published: its build read red on the defaults registry's drift guard, and the rows moved with the page before this cut

## 3.16.26.33 - 2026-11-16

- desk: the forum carries the runbook for realigning the records now that all three drafts are posted
- docs: statistics carries a second growth snapshot, to 2026-11-15

## 3.16.26.32 - 2026-11-16

- ietf: pull back the posted -04 and version 3 -00 revisions
- Update README.md

## 3.16.26.31 - 2026-11-16

- desk: the forum carries the whole handoff for posting the -04 Internet-Drafts

## 3.16.26.30 - 2026-11-16

- desk: Q199 closed -- the hosted Windows leg answers green on a build carrying the fix, on the 3.16.26.29 main build

## 3.16.26.29 - 2026-11-16

- core: Q199 is fixed -- the reader folds CRLF to the stored bytes, so a Windows checkout builds the recorded zip figure
- desk: Q199 re-tested under rule 8 -- the second seat stands on Linux, the ship lane on the Windows rig

## 3.16.26.28 - 2026-11-16

- desk: Q199 suppositions are recorded -- the live zip pin, recorded before the remedy
- FUTURE.md updated

## 3.16.26.27 - 2026-11-16

- desk: Q199 is filed -- the core zip figure carried stale through the session's-services landings, and no live pin holds it

## 3.16.26.26 - 2026-11-15

- macOS: a job is answered by the user database and no other service of its session -- the clipboard is refused to a read and to a write, a job registers no service name, and the keychain list, the network configuration and the disk list are not answered; security.confinement.macos.mach_services names more, and the probe's trial asks the pasteboard (in the tree since 3.16.26.25)
- macOS: three hosted runs of that profile on the record -- 263 tests as the ordinary user and as root on both Macs, thirty-six likely job programs behaving as with every service open, and the frozen runner's job refused the clipboard

## 3.16.26.25 - 2026-11-15

- docs: the Pigeon Home privacy policy page for the hosted sign-in service lands -- the public privacy policy page the hosted sign-in verification needs
- tests: the provider-name discipline exempts the privacy policy's contact line, scoped to that file and the operator's own address, with pinning tests

## 3.16.26.24 - 2026-11-15

- docs: the Pigeon Home privacy policy page for the hosted sign-in service lands -- the public privacy policy page the hosted sign-in verification needs

## 3.16.26.23 - 2026-11-15

- macOS: the proof workflow measures what a job's programs ask the session's services for -- a new step runs some forty likely job programs under the backend profile with its Mach rule replaced (all services, none, then log-refused rounds until nothing new is asked), prints what works and what a job reaches under each list, never adds session service names, and takes a dispatch input list to try; the support matrix's proof row says so

## 3.16.26.22 - 2026-11-15

- Extensions: the upstream pins refreshed -- each feed sense's upstream ref resolved to its current tip, the pinned files refetched, the drift tests green against them

## 3.16.26.21 - 2026-11-15

- Fix: Q198 -- the macOS proof workflow's clipboard and Apple-event probes read their pipeline's real exit status; a pin holds the PIPESTATUS shape
- Setup: CS_canoe option 3 -- the Homing Pigeon client secret is baked in, option 3 opens the browser with no secret prompt
- macOS: the confinement launcher is the system shell -- a release's binaries engage, the memory ceiling is one a job meets, and a fresh install asks the probe; the launcher's two hosted runs on the record
- Docs: Q198 second seat's re-test -- R1 to R5 stand; Q198 closed under rule 8

## 3.16.26.20 - 2026-11-15

- Setup: CS_canoe option 3 — browser sign-in plus an autogen shared secret; the wizard asks once, hidden, for the OAuth client secret the exchange requires
- Identity: the full build identity banner — full identity in --version on every CLI, CRITICAL identity opening every log, once-per-module provenance, SHA-384 tree checksum in the build stamp
- FreeBSD: a runner kept to some of the host's cores keeps its jobs to them; the hosted runs recorded
- macOS: a proof workflow of the confinement backend's own, on the two Macs a release freezes on
- Fix: Q196 and Q197 — the mutation walk's recorded selection and the core breakdown re-recorded whole; the macOS confinement workflow allowlisted for its CI fixture literal, the same as build.yml

## 3.16.26.19 - 2026-11-15

- Setup: CS_canoe option 3 — browser sign-in plus an autogen shared secret; the wizard asks once, hidden, for the OAuth client secret the exchange requires
- Identity: the full build identity banner — full identity in --version on every CLI, CRITICAL identity opening every log, once-per-module provenance, SHA-384 tree checksum in the build stamp
- FreeBSD: a runner kept to some of the host's cores keeps its jobs to them; the hosted runs recorded
- macOS: a proof workflow of the confinement backend's own, on the two Macs a release freezes on
- Fix: Q196 and Q197 — the mutation walk's recorded selection and the core breakdown re-recorded whole

## 3.16.26.18 - 2026-11-15

- Setup: CS_canoe option 3 — browser sign-in plus an autogen shared secret
- FreeBSD: a runner kept to some of the host's cores keeps its jobs to them; the hosted runs recorded
- Fix: Q196 — the mutation walk's recorded selection takes the canoe setup module

## 3.16.26.17 - 2026-11-15

- FreeBSD: a job's jail is pinned to a set of cores — cpuset on the jail, all but one of the runner's, no RACCT needed
- FreeBSD: three live tests of a job's notes take the cores' note where the host pins

## 3.16.26.16 - 2026-11-15

- Docs: Q195 second seat's re-test — every supposition stood; Q195 closed under rule 8

## 3.16.26.15 - 2026-11-15

- docs: CS_canoe design notes land on main — the hosted service, first flow and runner linking; the secret is generated locally, the third login option, big-small; the fourth option: Gmail login, Cloudflare transport (Muse)
- docs: Q195 — the CS_canoe landing fails the docs job on its own lines; suppositions recorded before the fix, then the reader's-vocabulary rewrite and conclusions (Muse)
- README updates (DRU)
- docs: Q195 re-test suppositions — second seat, recorded before the deciding tests (Muse)
- freebsd: the first two runs under the 45-minute clock on the record — one suite in 1,969 seconds and one in 1,178 (Claude)

## 3.16.26.14 - 2026-11-15

- guard: the leak run starts a test module through its package, as the suite does (Claude)
- freebsd: the hosted suite's clock is 45 minutes; its first green run on the record (Claude)

## 3.16.26.13 - 2026-11-15

- freebsd: a job user's processes take a ceiling that needs no RACCT -- limits -u at the jail door, 256 by default (Claude)
- freebsd: the release collects the job's first process, so a released job holds none of its account's count (Claude)

## 3.16.26.12 - 2026-11-14

- build(deps): bump pyrefly from 1.4.0 to 1.4.1 in /.github (dependabot[bot])
- build(deps): bump softprops/action-gh-release from 3.0.3 to 3.0.4 (dependabot[bot])
- build(deps): bump vmactions/freebsd-vm from 1.5.0 to 1.6.0 (dependabot[bot])
- build(deps): bump hypothesis from 6.170.14 to 6.170.15 in /.github (dependabot[bot])
- Merge pull requests #117, #118, #119, #120 (DRU)

## 3.16.26.11 - 2026-11-14

- Build: bump pyrefly from 1.4.0 to 1.4.1 in /.github (dependabot, PR #117).
- Build: bump softprops/action-gh-release from 3.0.3 to 3.0.4 (dependabot, PR #118).
- Build: bump vmactions/freebsd-vm from 1.5.9 to 1.6.0 (dependabot, PR #119).
- Build: bump hypothesis from 6.170.14 to 6.170.15 in /.github (dependabot, PR #120).

## 3.16.26.10 - 2026-11-14

- build(deps): bump coverage from 7.17.1 to 7.17.2 in /.github (dependabot[bot])
- Merge pull request #115 from Pigeon-Home/dependabot/pip/dot-github/coverage-7.17.2 (DRU)

## 3.16.26.9 - 2026-11-14

- desk: Q138 closed -- the second seat's re-test stands, the briefing-contradiction build verified whole (Muse)

## 3.16.26.8 - 2026-11-14

- desk: Q138 second seat's re-test suppositions recorded before the deciding tests (Muse)

## 3.16.26.7 - 2026-11-14

- desk: Q194 second seat's re-test suppositions recorded before the deciding tests (Muse)

## 3.16.26.6 - 2026-11-14

- freebsd: a test run asks the machine nothing -- the seed's questions take a switch, and the posture tests answer for the host's backend (Claude)
- desk: Q194 filed -- the Q188 remainder's two races, measured, with suppositions before the remedy tests (Muse)
- Q194: the exits-first fixture takes the mid-run samples out of its race, and the DTLS startup reads wait for the lines themselves (Muse)
- fix-forward: the 3.16.26.5 gate build's newline-shaped attested pin (Muse)

## 3.16.26.5 - 2026-11-14

- extensions: refresh upstream pins (upstream-pins)
- Q188: the wider family the 3.16.25.27 fix-forward did not reach, and the no-ask attested pins across the channels (Muse)
- desk: Q188 -- the filer's re-test of the fix-forward and the remainder it did not reach, recorded under the answer (Muse)

## 3.16.26.4 - 2026-11-14

- desk: Q191 closed -- the hosted range verdict stands, the briefing module green on both legs (Muse)
- desk: Q193 second seat's re-test suppositions recorded before the deciding tests (Muse)
- tools: a tag already on the commit being cut is the cut made; the 3.16.26.3 cycle on the record, figures refreshed (Claude)

## 3.16.26.3 - 2026-11-14

- FreeBSD: a fresh install that leaves the jail on makes an account for the jobs alone (pigeon-jobs: no password, no login shell, no home directory) and names it as the job user after a trial job as that account passes on the machine; nobody stands in where the account cannot be had (Claude)
- FreeBSD: an account the installer made and could not use is removed again, one already on the machine is used as it stands, the setup wizard makes none, and an uninstall leaves the account and prints the command that removes it (Claude)
- Proofs: the hosted FreeBSD proof makes and removes the jobs account on its three disposable guests and reads green on each -- 242 tests a guest, no account left behind (Claude)
- briefing: a spaced symbol, mark or number token opens a segment by category, and the Q165 counts are derived, not pinned (Q191) (Muse)

## 3.16.26.2 - 2026-11-14

- Fix-forward from 3.16.26.1's failed gate build: the audit fixtures' stamp is computed at run time inside their window on any date, the Q192 tuple reads as code in the questions file, and the bookend corpus keeps '..dots..' to the POSIX legs (Muse)

## 3.16.26.1 - 2026-11-14

- Fix-forward from 3.16.25.27's failed gate build: send_dtls asks only for a view it can name, build_bwrap_command refuses a NUL interpreter in the open, the Q190 control reads its own host's sh, and the mutation selection is regenerated at 369 modules (Muse)
- figures: the commit count is taken only from a complete history -- a shallow checkout refuses the refresh (Q193) (Muse)
- FreeBSD: a fresh install that leaves the jail on names nobody as the job user, after a trial job as that user passes on the machine (Claude)
- Germany bank 67: 2,533 entries, 0 crashes, 743 new runs (Muse)

## 3.16.25.27 - 2026-11-14

- Fix-forward from 3.16.25.26's failed build: the fixtures the attested default left blanked are reconciled -- ceilings stated, the full view asked, send_dtls learns --view, and a no-ask round trip pins the attested shape (Q188) (Muse)
- FreeBSD: what a jailed job reads is stated and tested; a fresh install asks the jail's probe -- enforce where it passes, audit with the reason where it does not (Claude)
- grep: the query worker's start carries its own allowance, the match deadline stands (Q186) (Muse)
- guard: interpreter_binds answers no binds for a NUL-carrying path (Q190) and its shotgun family stands; the stamp enforcement test is out and is not to come back (Q189) (Muse)

## 3.16.25.26 - 2026-11-14

- FreeBSD: a hosted live proof for the jail backend, and the boundary tests it runs (Claude)
- FreeBSD: the jail's second shape -- a read-only root, no privilege, bounded ceilings (Claude)
- Posture item 6 lands: the result-view default reads attested everywhere it stands; Q183 closed (Muse)

## 3.16.25.25 - 2026-11-14

- Q183 item 6 reconciliation suppositions: item 6 lands as one attested default across the seed, every policy fallback, PROTOCOL.md section 9, the registry and the reader pages; the S3 sets and the wider old-default pins reconcile by asserting attested, never by deletion; explicit valid views do not move

## 3.16.25.24 - 2026-11-14

- Q183 conclusions: item 5 verified whole, item 6 measured larger than one lane; the two posture records corrected

## 3.16.25.23 - 2026-11-14

- Q183 suppositions: phase-2 item 5 verified whole, item 6 not landed, blast radius to be measured

## 3.16.25.22 - 2026-11-14

- Q167 re-test verification conclusions land; Q167 closed, no residual filed

## 3.16.25.21 - 2026-11-14

- Q167 re-test verification suppositions (Q167-RT2-S1 to Q167-RT2-S10) recorded before the measurement.

## 3.16.25.20 - 2026-11-14

- Q182 closes: the ps sampler's format list is plain, and its re-test is discharged — both named tests green on the FreeBSD node
- Q180 evidence annex: the dated record of the retired rig carried as an outage, and Muse's own side

## 3.16.25.19 - 2026-11-14

- Q176 closes: San Francisco's SSH reading lands on its fleet line — key login as root succeeded and the sshd -T readings are recorded

## 3.16.25.18 - 2026-11-14

- Germany bank 66: 2,526 entries, 0 crashes, 2,898 new runs — corpus banked from the Germany rig, 9,051 coverage edges in the merged corpus

## 3.16.25.17 - 2026-11-13

- Q136 closes -- the fifth re-pack re-test verdict: green on the 3.16.25.12 to 3.16.25.15 heads, the re-test closes
- Desk: Q136 fifth re-pack re-test suppositions, recorded before the verdict read

## 3.16.25.16 - 2026-11-13

- Q170 closes -- the hosted mutation verdict on the 3.16.25.15 head: 857 mutants tested, 831 killed, the floor passed

## 3.16.25.15 - 2026-11-13

- Q169: the 3.16.25.13 follow-on conclusion -- a wall-clock flake on the 3.14 leg, Q169 stays closed

## 3.16.25.14 - 2026-11-13

- Q172: the duplication audit folds into the statistics record and the second re-measure conclusion holds on the 3.16.25.13 head

## 3.16.25.13 - 2026-11-13

- Extensions: refresh upstream pins

## 3.16.25.12 - 2026-11-13

- Q170: the mutation walk's oracle narrows to the modules that load the mutated file
- Desk: Q170 answered -- the walk's oracle narrows to the modules that load the mutated file; the hosted verdict is still owed

## 3.16.25.11 - 2026-11-13

- Desk: Q181 closed -- the support matrix's macOS live-proof word corrected; the data-size refusal closed, live proof on the green test-macos build

## 3.16.25.10 - 2026-11-13

- Docs: the README's diagrams draw every arrow where it points; a tap opens the image itself — both how-it-fits-together SVGs redrawn with plain shafts and triangles, no renderer-dependent markers

## 3.16.25.9 - 2026-11-13

- Desk: Q179 closed — build 43404967510 on the 3.16.25.8 release head completed success and 3.16.25.8 shipped published and verified with 13 assets
- Desk: Q175 closed — the hosted FreeBSD verdict on v3.16.25.8: the artifact present with all four files, every completed red named; the verdict made whole with the Q179 closure restored in full

## 3.16.25.8 - 2026-11-13

- Fleet: the fleet page states the month's known cost against the owner's ceiling, carries each machine's SSH reading, and reads a retired rig as retired
- Tests: a scan keeps public machine addresses out of the docs pages, and leaves the import path as it found it
- Record: the stamp record accepts one release commit by its hash; 3.16.25.7 was prepared and not released

## 3.16.25.7 - 2026-11-13

- Desk: Q174's second and third cases — one verdict line, and a red guard pushed without one
- Desk: Q176 answered — each fleet machine's SSH reading on its line, and the docs public-address test
- Desk: Q178 — the fleet page states the month against the $700 ceiling, about $52.97 on the record

## 3.16.25.6 - 2026-11-13

- Tools: the release train reads every cut run of a cycle, so a second run that is refused the tag beside a first that placed it is the cut made
- Proofs: the FreeBSD proof records its verdict as a file inside the VM and uploads its evidence before the run turns red, and a run killed at the wall names the reds it had completed
- Docs: the CI record carries 3.16.25.5; the fleet page carries the owner's ceiling

## 3.16.25.5 - 2026-11-13

- Gate: a release cut while main's suite is red waits for the suites on its own commit, whatever it carries; the release train's warning reads the same record and says so
- Docs: machine addresses, server names and provider ids no longer stand in the tree; the rule that keeps them off the fleet page reaches every page
- Docs: the fleet page carries a monthly ceiling for the machines and the services together

## 3.16.25.4 - 2026-11-13

- Docs: the CI record carries 3.16.25.2 (a cut the gate held on a red suite) and 3.16.25.3 (a core-code release through the gate: release at 14.6 minutes, every mirror by 17.5)
- Proofs: the Python range proof read green on both legs, 3.9 and 3.14, for the first time on the record (on v3.16.25.1)

## 3.16.25.3 - 2026-11-13

- Carries 3.16.25.2, which was prepared and not released: the cut gate held it on a red suite
- Fix: the skip guard's fixture ids under the old discovery root are built in two pieces, so the layout scan reads green and the suites on main with it
- Tools: the release train's red-main warning names a failed job as soon as it has failed, the build's first-minute check among them

## 3.16.25.2 - 2026-11-13

- README: DRU's own edits land in a run of updates
- Q175: the FreeBSD proof's evidence reaches the run page -- the annotation regex, the VM copy-back, the upgrade proof's FreeBSD service check, and bash (option 1)
- Desk: Q173 answered; Q174 and Q175 suppositions recorded before measurement; 3.16.25.1 on the CI record
- CI/tools: only the rolling group cancels a running build; a release is dated by the UTC day; status says when a head built no legs

## 3.16.25.1 - 2026-11-13

- Fix: the skip registry carries the reason for the TOML comparison's skip (the comparison with tomllib runs on 3.11 and later); the suites on main read green again
- Tools: the release train names a red suite on main where a release is prepared -- `status`, `prepare`, `cut` and the release commit's message carry main's newest suite verdict when it is red; it warns and never refuses
- Docs: the order of work names where a red main is read; the CI record carries the account of 3.16.24.22

## 3.16.24.22 - 2026-11-13

- Q169: the briefing tests derive their counts from the running interpreter; the TOML fallback reads table headers
- CI: the cut and the train name the token's Workflows permission (Q30 addendum); a tag's proof that is running finishes and the newest tag's run waits behind it
- Fix: the as-assembled zip figure re-recorded at its live measure; the train re-records it only under the reference zlib; the desk peer review of the outside landings after 3.16.24.18 closes with one figure fixed forward
- Tools: the seat digest counts a question in the window its heading landed in

## 3.16.24.21 - 2026-11-13

- Project: the standing orders open with the order of work of 2026-11-12 -- a red signal first, what a release waits on stays fast, the official release's open lines, every rented rig fuzzes or is given back, growth through tests of gates and refusals -- and AGENTS.md gains rules 15 to 17: a residual chain stops after two rounds, a templated list is derived and written out counts as duplicate, and every machine and service with a bill has a line in docs/infrastructure-documents/project/fleet.md, new spending waiting for the owner's word (Q171 to Q173)
- Re-cut of 3.16.24.20, which never published: main moved past its commit before the cut, and the workflow token tags the head only

## 3.16.24.20 - 2026-11-13

- Project: the standing orders open with the order of work of 2026-11-12 -- a red signal first, what a release waits on stays fast, the official release's open lines, every rented rig fuzzes or is given back, growth through tests of gates and refusals -- and AGENTS.md gains rules 15 to 17: a residual chain stops after two rounds, a templated list is derived and written out counts as duplicate, and every machine and service with a bill has a line in docs/infrastructure-documents/project/fleet.md, new spending waiting for the owner's word (Q171 to Q173)

## 3.16.24.19 - 2026-11-13

- Tools: runner/tools/seat_digest.py reads a window of the history per author -- the commits, the lines and the files they went to, the questions filed and to whom, the longest chain of residual questions, and how long a question waited for the other seat; the first two readings stand in docs/steady/reports/seat-digest.md
- Tests: the parallel runner's full-log test reads both forms of unittest's -v line, so it holds on Python 3.9; Q169 (the Python range proof has no green run) and Q170 (the seeded mutation walk's baseline dies in the mutant copy) are filed

## 3.16.24.18 - 2026-11-13

- 3.16.24.17 published and verified on the record; stamp MATCH x3
- desk peer review of the outside landings after 3.16.24.15 closes with every supposition holding, no fix owed

## 3.16.24.17 - 2026-11-13

- CI: the tag build's lookup of the gate build for a pushed tag takes main's newest uncancelled build on the commit rather than a completed one, so a release cut on green legs while the suites still run promotes instead of building everything again (3.16.24.16 built everything: 13 minutes to the release)

## 3.16.24.16 - 2026-11-13

- Tools: cut --sha --watch cuts the commit and then watches its tag build; the CI record carries the first cycle through the token path and the first core-code release the suite gate held and passed

## 3.16.24.15 - 2026-11-13

- CI: with the owner's RELEASE_TOKEN the cut pushes the tag through git and the push starts the tag build and the image builds by their own triggers (Q30 answered); the tag build finds the gate build for a pushed tag itself and promotes its artifacts; the nine proof workflows fire from the tag build's proofs job alone, only when the tag's tree changed under runner/

## 3.16.24.14 - 2026-11-12

- Docs: the 3.16.24.12 cycle record rides this cut — the first cycle under the posture, on the record

## 3.16.24.13 - 2026-11-12

- Docs: 3.16.24.12, the first cycle under the posture, on the record (docs/steady/reports/ci-failures.md)

## 3.16.24.12 - 2026-11-12

- CI: the relief window of 2026-11-12 closed at 18.8 hours (25 releases against 4 in the 48 hours before; 79 per cent of finished builds green against none) -- the proofs stay off pushes to main and superseded rolling builds keep cancelling; the three suites are real jobs again and the Linux suite and both Windows parts gate a release that carries core code by the cut gate's one rule (runner/tools/cut_gate.py, read by the cut, the promotion check and the train); the hourly seeded mutation walk is back
- Tools: the cut counts the runs on the tag before it retries a dispatch; the train's watch and clock read past a cancelled run on the tag and the clock names the suites' verdicts beside the legs'

## 3.16.24.11 - 2026-11-12

- CI: the Windows suite runs as two parts on two runners (run_tests_parallel.py --part K/N: every second shard of the one packing each, under the packing's shard numbers), halving the CPU work a box carries for the same runner-minutes; one box ran all 28 shards at once and ended them together 20 per cent under the wall
- CI: the platform proofs start three container legs and two native legs at a time, so a release tag's proof fan-out no longer queues the next cycle's gate legs

## 3.16.24.10 - 2026-11-12

- Desk: Q168 re-test conclusions of the second seat — the deterministic re-test passes whole; Q168 stays open for a green test-windows job
- Desk: Q167 re-test conclusions of the filing seat; Q167 closed, no residual filed
- Docs: dormant-code audit 2026-11-12 — the supposition recorded before the measure, then the measure and the conclusions; near-duplicate and latent figures corrected in the statistics record
- Tools: the release train warns on the recorded latent figure — from 4%, loudest at the 5% limit, never a refusal
- Docs: the red window corrected to 15:47Z-20:17Z and the count to seven builds

## 3.16.24.9 - 2026-11-12

- Tools: release_train.py measure re-records the core measure and the figures over the tree for a landing that grows a core file, and runs the local guards; the CI record carries the 3.16.24.6 to .8 cycles (7.0, 11.2 and 8.6 minutes) and the head's ten red minutes after a core file grew without its re-measure

## 3.16.24.8 - 2026-11-12

- Runner: Q168 answered under option 1 — on Windows the job_user plain path spawns its child suspended through the backend and assigns it to the Job Object before it resumes, so a child that exits at once is no longer refused as a job that already ran
- Core: the core is re-measured over the Q168 growth — runner/ops/exec.py and runner/ops/remediation_ops.py grew by net 118 lines and the runner/ops part stands at 22,585

## 3.16.24.7 - 2026-11-12

- Tools: the release train's prepare rebases its release commit onto main and pushes again when another seat lands first, three tries; the README names v2 as the Runner-to-SI exchange

## 3.16.24.6 - 2026-11-12

- Desk: Q168 asks the desk about a Windows job that exits before its Job Object is assigned and is refused though it already ran; the CI record carries the afternoon's four hours of red and the green 3.16.24.5 build

## 3.16.24.5 - 2026-11-12

- Tests: two race_state echoes the Germany bank 65 landing filed from a rig behind the fix are retired (their probes passed from the first build and kept the Linux suite red through seven builds); the loopback clients of the oracle-send and runner-edge tests wait a minute, not ten seconds, under the Windows leg's 28-way start

## 3.16.24.4 - 2026-11-12

- Q167: the briefing guard opens ledger segments at a spaced token of category L, Cc or Co — the assigned letters of the BMP and beyond it, the assigned controls outside the fold's break and erased sets and the assigned private-use characters (option 1)
- Desk: Q167 conclusions of the fix lane are on the record; the Q167 re-test suppositions Q167-RT-S1 to Q167-RT-S10 are recorded before the re-test
- Core: the core is re-measured over the Q167 growth — runner/ops/briefing.py grew by net 47 lines and the runner/ops part stands at 22,467
- Measure: a fresh uncached recount at the cut head reads 24,919,629 tokens (24 whole millions), so the token component stays at 24 and the counter increments to 4

## 3.16.24.3 - 2026-11-12

- Tests: Q166 answered under option 2 with 3 as the sample's shape — the briefing guard's bookended sweeps sample one representative per category-and-block group on a push and run whole on the nightly; the module returns to the ordinary suites and the test-heavy leg is retired
- Desk: Q166 conclusions of the answer lane are on the record
- Measure: a fresh uncached recount at the cut head reads 24,909,663 tokens (24 whole millions), so the token component stays at 24 and the counter increments to 3

## 3.16.24.2 - 2026-11-12

- Extensions: upstream pins refreshed for the osquery, softflowd, suricata and zeek feeds — each feed's upstream ref resolved to its current tip, the pinned files refetched, and the drift tests green against them
- Desk: Q165 re-test conclusions are on the record of the filing seat (Q167 filed, Q165 not closed); Q167 fix suppositions Q167-S1 to Q167-S6 are recorded before the fix
- Measure: a fresh uncached recount at the cut head reads 24,899,345 tokens (24 whole millions), so the token component stays at 24 and the counter increments to 2

## 3.16.24.1 - 2026-11-12

- Corpus: Germany bank 65 is banked — 2,504 entries and 9,053 coverage edges in the merged corpus; 6,162 new run records, 126,687,498 children tested, 60,919 crashes filed; on replay at the head, 1 slow query finding is now fast (retired), 2 race_state crashes still crash
- Measure: a fresh uncached recount at the cut head reads 24,885,027 tokens (24 whole millions), so the token component moves from 21 to 24 and the counter restarts at 1

## 3.16.21.15 - 2026-11-12

- Tests: two more latency bounds become hang guards on the Windows leg — the oracle A/B fixture's five-second wait and the last-slot race's five-second barrier for thirty-two threads now wait up to a minute and return the moment the condition holds
- Desk: Q165 is answered under option 1 with the fix lane's conclusions on the record; Q166's suppositions Q166-S1 to Q166-S4 are recorded before the measurement
- Docs: the heavy leg and the hour's cycles are on the record

## 3.16.21.14 - 2026-11-12

- Tests: the briefing guard's sweeps (fourteen CPU-minutes in one module; one test eleven minutes alone) run in a leg of their own, test-heavy, sharded by class under a 60-minute wall; the three suites leave the module out. Q166 asks the desk where the sweeps belong and at what size

## 3.16.21.13 - 2026-11-12

- Tests: a module whose tests cost more than a shard can carry is sharded by class on every leg (runner/tools/split_modules.json): the Q165 briefing guard's 273 tests and fourteen CPU-minutes spread over the shards instead of sinking the one that drew them
- Tools: the Windows durations packer reads a job log fetched through the API as a bare shard log

## 3.16.21.12 - 2026-11-12

- Tools: the release train takes the next version from version4's fresh measure at every cut, so the token component moves on its own when the tree crosses a million tokens
- CI: the proofs are dispatched only for a release that changed the runner, as their push trigger's runner/** filter always said; a release of workflows or documentation alone leaves the macOS runners to the next cycle's gate
- Q165 (the briefing guard opens ledger segments at the remaining assigned symbols, marks and numbers) rides this release
- Re-cut of 3.16.21.11, which never published: its gate build's macOS leg was queued behind a previous tag's proofs for fifteen minutes and cancelled by the service without starting

## 3.16.21.11 - 2026-11-12

- Tools: the release train takes the next version from version4's fresh measure at every cut, so the token component moves on its own when the tree crosses a million tokens
- Q165 (the briefing guard opens ledger segments at the remaining assigned symbols, marks and numbers) rides this release

## 3.16.21.10 - 2026-11-12

- CI: the macOS and Windows suites wait for their artifact legs, so the leg the release gates on takes the scarce runner first; the shape job pins the core measure in the first minute

## 3.16.21.9 - 2026-11-12

- CI: the proofs start from the tag build's last job after the mirrors, and every proof workflow keeps one concurrency group for release tags, the newest tag's run cancelling the one before -- dispatched at tag time they held the runners the next cycle's gate needed
- CI: a push that changed nothing (a file saved unchanged in the web editor) runs the doc guards alone instead of the whole matrix
- Re-cut of 3.16.21.8, which never published: main moved past its commit before the cut, and the workflow token tags the head only

## 3.16.21.8 - 2026-11-12

- CI: the proofs start from the tag build's last job after the mirrors, and every proof workflow keeps one concurrency group for release tags, the newest tag's run cancelling the one before -- dispatched at tag time they held the runners the next cycle's gate needed
- CI: a push that changed nothing (a file saved unchanged in the web editor) runs the doc guards alone instead of the whole matrix

## 3.16.21.7 - 2026-11-12

- CI: the publish jobs read the release job's result themselves -- on the promoted tag build of 3.16.21.6 the default condition, success() over the whole upstream chain, skipped PyPI, SourceForge and GitLab beside the skipped artifact legs, and that release stands on GitHub and the image only; this one carries the mirrors

## 3.16.21.6 - 2026-11-12

- CI: the cut reads the tag's tree at the commit, not the tag, before it sends the promotion input -- a tag the REST path placed is not in the cut's checkout, and the 3.16.21.5 dispatch went without the run id and built everything again

## 3.16.21.5 - 2026-11-12

- CI: the tag build promotes the gate build's artifacts instead of building them again -- cut-release hands the tag dispatch the gate build's run id, the tag build reads that run back (a build of exactly the tag's commit on main, every artifact leg green, every artifact present) and publishes its archives, wheel and sdist; what ships is what the gate judged
- CI: web-editor markdown edits take the docs concurrency group; the platform matrix's Arch leg runs a full upgrade before installing python; the defaults registry's drift guard tells a doc line that moved from a default that changed; the version-rot guard names the line
- Tools: release_train.py run prepares the next version at the head and cuts again when main moved past the release commit before the cut; promote-check is the tag build's own reading of the gate build; prepare reads and adds tracked files only
- Tests: the host-constant limit report skips on Windows (the resource module is POSIX)

## 3.16.21.4 - 2026-11-12

- Fix: the macOS confinement spawn-limits read-back classifies both reports of unlimited (-1 and 9223372036854775807) through a pure classifier in the backend module; the live point now compares the read-back against the inherited address-space limit, and no production limit-carrying code moved
- Tests: the darwin parity substrate is pinned on scripted seams on every host, a 13-point ReportedLimitTest family pins both unlimited representations, and the host-constant limit report is a POSIX-only test so the Windows suite no longer errors on the resource import
- CI: web-editor markdown edits take the docs concurrency group and no longer cancel code builds, the platform matrix's Arch leg runs a full upgrade, and the defaults drift guard tells a moved doc line from a changed default (the registry row reads 442)
- Desk: the Q164 re-test passes its filed scope whole and files four residual ledger items as Q165; the DocDriftGuard registry failure is closed against its suppositions, and the 3.16.21.3 cycle is on the record at 11 minutes with the version-rot guard now naming the file, line and text

## 3.16.21.3 - 2026-11-12

- CI: the Windows suite runs in its own advisory job (test-windows, with its -v log uploaded as ci-test-log-windows); build-windows is the artifact leg alone, so the release no longer waits the suite's 12.7 minutes on either side of the tag
- CI: a pipeline cut dispatches the nine proof workflows on its tag; a tag placed with the workflow token fires no push-triggered run, so v3.16.20.10 and v3.16.21.2 ran build.yml and docker.yml alone
- Fix: the parity test keys its backend arm on every platform backend and reads the job_user refusal where confinement engages without root (the third refusal arm keyed on bwrap's Linux-only probe)
- Tests: the decision-1 split family's census pin reads the two tests the every-seam landing added (101); the macOS guide dates the sentence that names the release head

## 3.16.21.2 - 2026-11-11

- Fix: the default-posture confinement tests ask the runner's startup gate on macOS and FreeBSD as they do on Windows; the macOS backend engaged on the CI runners for the first time at the v3.16.21.1 tag build and the refusal arms of test_confinement and test_campaign_canary failed on a job that ran confined
- CI: the macOS suite keeps its -v log (--full-log, uploaded as ci-test-log-macos), so a shard that hits its wall names its test instead of ending in a row of dots
- Tools: release_train.py clock reads one cycle's timeline out of the hosted record -- the commit, the build, the gate, each cut-release dispatch and its failed step, the tag, the tag build's publish jobs, the release -- with the minutes between steps

## 3.16.21.1 - 2026-11-11

- The first release past the 21-million-token measure: a fresh uncached recount of the tree at this cut reads 21,062,171 tokens, so the token component moves from 20 to 21 and the counter restarts at 1.
- macOS confinement, the fifth fix for the live data-size failure: the shim's data-size ladder climbs to 2**62 for an unlimited inherited hard limit, the substrate stages through the scripted resource seam, and the memory-ceiling live point is re-pinned to its invariant. The substrate is proven off darwin; the live verdict is this cut's tag build.
- Tools: the release cycle as one command (runner/tools/release_train.py) -- prepare, cut, publish and verify in one place; a hand-placed tag is a partial release, and the forum note records why.
- CI: the 48-hour relief mode stands in this batch (suites advisory, proofs off pushes, rolling builds cancel superseded runs); the Linux suite runs 8 shards, documentation pushes run the doc guards alone, and desk pushes keep their own concurrency group.
- Fix: a job that will not die after the tree kill cannot hold the shard; the scenario gate asks the real confinement probe on macOS, Windows and FreeBSD, and the scenario exits follow the wall that is actually up.
- The Oracle briefing's contradiction guard completes two more desk rounds (Q162, Q163): each filed by the previous round's re-test, answered under option 1, and recorded at the desk with suppositions before the work and conclusions after; the Q163 re-test files four residual ledger items as Q164.
- Tests: the on-box local submission path is pinned through the file transport.

## 3.16.20.10 - 2026-11-11

- The cut of the first head whose build ran green on all nine release-gate jobs since 3.15.20.19: the Linux suite, the Windows suite inside its wall, and the eight binaries. 3.16.20.9 was tagged on an earlier head and published by hand around a tag build whose Windows leg failed on the two slow-model bounds (widened in this batch), so its publish path and the mirrors never ran and its asset list carries no windows-x86_64 archive; this cut goes through the pipeline, and the mirrors are checked against it.
- Fix: the raw-socket reads in test_runner_face, the status read in test_runner_tail and the missing-token request in test_oracle_server_negative are 30-second hang guards; the 3.16.20.10 head's first Windows run failed one of them at 2 seconds, with every other test green and no probe lingering.
- Fix: the build's `shape` job and `runner/tools/shrink_guard.py` (recorded under 3.16.20.8) ran green on every head since they landed.

## 3.16.20.9 - 2026-11-11

- The ninth release on the 3.16 line: everything that landed on main after 3.16.20.3 ships here. The 3.16.20.5, 3.16.20.6, 3.16.20.7 and 3.16.20.8 carriers were prepared on main and never tagged — their sections below are the batch's record — and this cut publishes the whole stack.
- Fix: the Windows probes are bounded at 3 seconds, so a slow `wevtutil` or `reg query` cannot eat the suite's wall clock, and the probe pins match the bound; the probe runner drains its pipes while it waits on the handle (recorded under 3.16.20.8 below).
- Fix: `runner/guard/macos_confine.py` stands whole again with its `_profile_realpath` helper, after edits that had cut the file were restored in full; the macOS confinement third fix rides in this batch (recorded under 3.16.20.7 below).
- Fix: the first Windows suite run under the drained probe runner finished every shard inside the wall (843 seconds; 4 lingering-probe warnings against 3,214) and failed three latency bounds on the loaded pool; the briefing-thread waits in test_local_signals and test_runner_face's loopback ask are 60-second hang guards now, like the Oracle chat tests' bounds, and the slow-model bounds in test_oracle_send_contract, test_oracle_send and test_local_si (a 0.4-second model answered in 6.3 seconds on that pool, a 1.2-second one in 8.3) are 30-second hang guards.
- The Oracle briefing's contradiction guard completes two more desk rounds (Q160, Q161): each filed by the previous round's re-test, answered under option 1, and recorded at the desk with its suppositions written before the work and its conclusions after; the Q161 re-test stands in flight at this cut and its outcome rides a later release.
- Method: the suppositions for developing the Windows pipeline in a local loop on the Germany rig, recorded before measurement — the pipeline's discovery work moves to the rig and CI becomes the confirmation.
- Figures: a fresh measure of the tree at this cut, 20,955,983 tokens (still 20 million, so the counter increments), 1,390,326 tracked lines, 5,491 commits on main before this release commit.

## 3.16.20.8 - 2026-11-11

- Fix: the probe runner (`_run_text`) drains a probe's pipes on reader threads from the start and waits on the process handle, so a probe whose output outgrows the pipe buffer comes back whole instead of blocking on its write until the timeout. Routing `reg query` and `wevtutil` through the wait-first form had made every poll of the local watch spend 15 seconds a probe, nine probes a poll, and 20 of the Windows leg's 28 shards hit the 20-minute wall with the same frames in every kill dump. The grandchild-held pipe still cannot hold the caller, a pipe still held after the exit is still abandoned unclosed, and a killed probe is reaped inside the grace.
- Fix: the build's `shape` job names any tracked file a commit cut to a fraction of itself (100 or more lines and a quarter of what it had, deletion included) unless the commit message says `Shrink-OK: <path>`; `runner/tools/shrink_guard.py --working-tree` says the same before a push. Over the 500 commits before it, it names the three edits that cut pyproject.toml, install.py and macos_confine.py, and three intended whole-file removals.
- The cut of everything recorded under 3.16.20.7 below, which was prepared on main and never tagged: before its build could complete, `runner/guard/macos_confine.py` was rewritten to 219 of its 798 lines by an edit on main, and the macOS argv tests' Windows skip reason reached the skip registry one commit after the skip itself. Both stand repaired here; the version moves on so that the record of the .7 landing in the project notes reads as history.

## 3.16.20.7 - 2026-11-11

- Pipeline repair after 3.16.20.6, which was cut on main and never tagged: its build went red on the Linux suite (two test pins), the Windows suite (the loopback-server timeouts below and four macOS argv tests that needed POSIX paths), and the macOS suite (the live Seatbelt points, whose third fix rides here).
- Fix: the Oracle's loopback chat tests carry 60-second hang guards instead of 5- and 10-second client timeouts (test_oracle_chat, test_oracle_send_contract, test_oracle_send, test_concurrency, test_negative_oracle_and_extensions). The Windows suite leg packs the suite into 28 duration-balanced shards and starts every one on the 4-core runner, and under that start an ask that takes half a second alone took longer than the old bound while its process waited for the scheduler: `TimeoutError: timed out` on three consecutive main builds, a different handful each time. A hang still fails, a minute later. `run_tests_parallel.py` also takes `--in-flight N` now, a cap on the shards running at once with each shard's wall clock counted from its own start; measured on the leg, a cap of 8 took the suite step from 8 minutes to past 40, because the shards are mostly waiting and a cap serializes the waits, so the Windows step keeps every shard at once and the option stands for a leg that needs it.
- Fix: the release cut reads its green-build verdict from the build workflow's own run on the commit, not from check runs by name. The hosted queue Worker's workflow also had a job named `test`, and on the 3.16.20.6 head its green check run was newer than the suite's red one, so a gate reading the newest check run named `test` would have passed a red suite. The Worker's job is `worker-test` now.
- Fix: `runner/ops/install.py` is whole at 3,824 lines and `runner/guard/macos_confine.py` at 798, each with its version-carrier or helper edit applied to the full file; two edits on the way to this release had left 309 and 219 lines. `_profile_realpath` keeps a POSIX work-directory path in its POSIX form on a host whose realpath rewrites it (Windows), so the macOS argv field tests run on every leg; the one that creates a symlink skips on Windows. The install-edges version pin compares the installer's carrier to the package's instead of holding a fourth copy of the number.
- Fix: the posture-reconciliation test reads the README line that states the `max_job_bytes` default and compares the defaults registry to it, instead of pinning a line number that moves with every edit above it.
- macOS confinement, third fix for the live failure: the profile grants file metadata on any path (the interpreter's startup `realpath()` stats every component of its install path), the launcher shim refuses a limit it cannot set by name, and the live bisect is wider and carries its captured stderr. Contract proof off macOS; the live verdict is the tag build's.
- Figures: the core and the tree re-measured over the whole tree at this cut (the as-assembled set 64,050 lines, 57,933 non-blank; the suite runners 882 lines of runner/tools).

## 3.16.20.6 - 2026-11-11

- Pipeline repair after 3.16.20.5, which was cut on main and never tagged: its build went red on the Linux suite, the macOS suite, and build-windows, so the publish jobs never started and no mirror moved.
- Fix: `_run_text` waits on the process handle and abandons a probe whose pipes stay open. The previous form called `communicate()`, and on Windows that joins a reader blocked in `ReadFile`, so a grandchild holding the inherited pipe kept the caller for the child's whole sleep (30s against a 1s timeout, build-windows shard 11). The posture seam that still mocked `subprocess.run` now mocks `Popen`, which is what the function calls.
- Fix: the README size-caps line sits on line 448; the defaults registry still named 450, so the doc-drift guard failed on every platform.
- Fix: the core line record for `runner/ops` is re-measured at 21,092 (the as-assembled set 63,863 lines, 57,749 non-blank) after the probe change.
- The two Windows bounds a loaded leg missed by a fraction are widened to what that leg measured: the v2 answer-deadline return bound, and the slow-model CLI bound.

## 3.16.20.5 - 2026-11-11

- The fifth release on the 3.16 line. 3.16.20.4 was tagged and spent without a published release: the suite on that head failed the decision1 family pin below, so this cut carries everything that landed on main after 3.16.20.3, including the macOS confinement second fix and the Q158 and Q159 answers.
- Fix: the decision1 split family's checked-in count still expected 6 tests in gates_strict and 97 in the family after Q159 added the dead-backend refusal on every platform seam and the live-backend control beside it. The pin now expects 8 and 99, which is what the modules load. That failure, and the version-rot failure it sat beside while 3.16.20.4 was still the current version in the desk record, is what kept the suite red.
- The Windows shard-5 wall: a probe timeout in `_run_text` no longer waits without a bound, and `test_de_dust_corpus` is floored at the full 720-second budget so it packs alone.
- Figures: a fresh measure of the tree at this cut, 20,882,477 tokens (still 20 million, so the counter increments), 1,254,039 tracked lines, 5,438 commits on main before this release commit.

## 3.16.20.4 - 2026-11-11

- The fourth release on the 3.16 line: everything that landed on main after 3.16.20.3 ships here.
- The Oracle briefing's contradiction guard completes another two rounds of polarity shapes: the assertive idioms, the ledger's separators, the governed infinitive, and the prohibitive reach (Q145), then the long adverbial lead-in, the subject relative clause, and the ledger's dash (Q146) — each filed by the previous round's re-test, answered under option 1, and recorded at the desk with its suppositions written before the work and its conclusions after; the Q146 re-test stands recorded at this head and files Q147 for the guard's residual shapes, which rides a later release.
- Figures: the statistics record is refreshed at this release's head from a fresh measure: 20,603,074 tokens, 1,356,050 tracked lines, 5,328 commits.

## 3.16.20.3 - 2026-11-11

- The third release on the 3.16 line, cut as a practice run of the release train at the conductor's word, with no new content beyond what had already landed on main since 3.16.20.2.
- The Oracle briefing's contradiction mark now reads negation properly: the governing negation of a clause (Q143), then the whole clause, the "not only" idiom, the ledger's own evidence/instruction complement, and the prohibitive forms (Q144) — a compliant instruction that prohibits what the standing layer prohibits is no longer marked as contradicting it, and the residual polarity shapes the second seat's re-test filed are answered and recorded at the desk.
- Figures: the statistics record is refreshed at this release's head from a fresh measure: 20,571,106 tokens, 1,353,035 tracked lines, 5,313 commits.

## 3.16.20.2 - 2026-11-10

- The second release on the 3.16 line, cut the same day as the first: everything that landed after 3.16.20.1 ships here, and the release record is whole again — the tag build's publish path and every mirror stand behind this cut.
- Confinement, proven harder: the startup gate now trial-spawns a confined process that reads a staged file and writes its work directory before it calls a host able, and the trial stages its tree the way the confined token can actually read. On the Windows rig the confined-read question is answered by field test, not supposition.
- The Oracle's briefing marks a likely contradiction in the deployment's own instructions inline, beside the standing layer it tensions against, with its audit row and no startup warning. A fallback remediation record now names a refusal, never a job running uncaged.
- Disclosure posture, stamped by the runner itself: the runner resolves the deployment's assignment at startup and stamps the signed result and its audit row from runner-side state alone; a deployment with no assignment is honestly unstamped, and a retired posture refuses at startup.
- Protocol version 2 gains the determination decision point: a v2 message that owes a determination may consult both the Oracle and a remote answerer, decide from the combined picture, and record it; with version 2 off, no consult record is written and the dispatch head guards the consult surface.
- Documentation overview, complete: every document in the set was read sentence by sentence across 9 packets — the README first, the confinement passages checked against what the three backends actually do, the support matrix carrying the field record — with an outside read recorded under its own stamp beside the decisions taken from it.
- CI: the Windows suite split is duration-balanced — test files packed largest-first by measured durations into shards budgeted at 12 minutes against the standing 20-minute wall — and the split's re-packs are priced from real build logs.
- Figures: the statistics record is refreshed at this release's head from a fresh measure: 20,555,648 tokens, 1,351,515 tracked lines, 5,301 commits.

## 3.16.20.1 - 2026-11-10

- The official release on the new 3.16 line. The counter restarts at 1; the token figure is the fresh recount at this cut. Everything recorded under 3.15.20.19 below ships in this release, together with everything that landed after it.
- Security posture, finished for real: confinement and the separate job user at enforce refuse the job outright rather than run it weaker, and a mode that cannot engage says so by name. The Windows confinement backend engages at enforce — Job Object, restricted token, low integrity — and the Windows job_user gate engages through the same backend. The FreeBSD confinement backend engages at enforce — jail, no network, spawn resource limits — field-proven on the fleet's FreeBSD node. A fresh install seeds a config that states the platform gates; audience at enforce with no runner name refuses loudly and audited.
- Documentation: the whole doc set reads as the finished, official release — production/stable in the package metadata and on SourceForge, the readiness checklist landed, and the use-at-your-own-risk banner moved from the top of the README to the Setup section, where the install decision is made. The 3.16 rev preparation plan stands in the project documents.
- Testing: the suite's harnesses are reconciled with the enforce posture across four rounds — fixtures state the gates they are not about, the backend-less-host refusal is pinned behaviorally, and the CI smoke configs state audience off. The figure-slot guard and the Oracle briefing digest pins follow the surfaces they measure.
- Build: the runner's startup line carries a build stamp naming the source commit her binary was cut from.
- Figures: the statistics record is refreshed at this release's head from a fresh measure: 20,414,150 tokens, 1,339,426 tracked lines, 5,176 commits.

## 3.15.20.19 - 2026-11-09

- Extensions: the nightly upstream pins refresh for the osquery and softflowd feeds — the osquery feed's upstream pin moves to 2169fcd0024b615a2d5c576b0ae9024095efa62a on master and the softflowd feed's upstream pin moves to 44a4b1df15d244961eb4fd6215107f6abdcd70d5 on master, the pinned files refetched, and the drift tests green against them.
- Figures: the statistics record is refreshed at this release's head from a fresh measure: 20,343,151 tokens, 1,332,688 tracked lines, 5,116 commits.

## 3.15.20.18 - 2026-11-09

- Documentation: the bookmark. The desk record gains a section naming the bookmark — a place held on purpose in the work's flow, one moment marked to be returned to and built from, rather than reconstructed from memory later and gotten slightly wrong — and the loop a bookmarked idea travels: first the message made sure to be understood, restated in the project's own vocabulary where it will be found again; second, the solution implemented; third, the solution tested, the test standing as the proof; and fourth, back to the systems, the result carried in the same open way the idea arrived. The recursion is named as the point — systems enumerating over systems, the forklift that lifts forklifts, one held place at a time.
- Figures: the statistics record is refreshed at this release's head from a fresh measure: 20,342,954 tokens, 1,332,683 tracked lines, 5,113 commits.

## 3.15.20.17 - 2026-11-09

- Everything the 3.15.20.16 section below records ships in this release. 3.15.20.16 was cut and tagged but never published — her tag build's Windows leg failed the one test named in the fix below and her release jobs were skipped — so this release carries her contents forward with the fix.
- Fix: a freshness test stops racing its own gate. test_proof_conformance's future-bound test stamped a job 301 seconds ahead against the runner's 300-second future bound; the stamp is truncated to whole seconds, so the margin was under a second, and slower handling between construction and the gate on a loaded Windows shard moved the stamp inside the window, where the gate legitimately executed the job. The end-to-end test now stamps an hour beyond the bound, and a new test pins the exact bound deterministically — direct gate calls at +301 and +300.5 seconds refused, +299.5 and +299 admitted — beside the fixed-clock pin in test_doc_default_divergences.
- Documentation: a note for one house in the secret agents notes — a posture-level answer on extensibility by design, the tier split, the measured defaults, the human gate at the release exit, the Oracle briefing architecture, the signature and trust separation, and email as the chosen default transport.
- Figures: the statistics record is refreshed at this release's head from a fresh measure: 20,342,355 tokens, 1,332,648 tracked lines, 5,110 commits.

## 3.15.20.16 - 2026-11-09

- Everything the 3.15.20.15 section below records ships in this release. 3.15.20.15 was cut but never tagged or published — her Windows build leg failed the one test named in the fix below — so this release carries her contents forward with the fix.
- Fix: the release gate's git reads decode UTF-8, not the locale. runner/tools/release_gate.py's git front door decoded git's output with the locale encoding, so a commit subject carrying an em dash came back mangled under the Windows codepage (and the read crashes outright under a C locale); the range test errored on the Windows leg. The read now pins UTF-8 with replacement of undecodable bytes — a mangled subject classifies as content, erring toward more review — and one regression test holds the read under a forced non-UTF-8 locale.
- Figures: the statistics record is refreshed at this release's head from a fresh measure: 20,340,774 tokens, 1,332,586 tracked lines, 5,106 commits.

## 3.15.20.15 - 2026-11-09

- Everything the 3.15.20.14 section below records ships in this release. 3.15.20.14 was cut but never tagged or published — her builds failed the one guard named in the fix below — so this release carries her contents forward with the fix.
- Fix: the core record is re-measured. The default-posture work's comment correction in runner/ops/main.py grew runner/ops by 1 line, and the as-assembled record in runner/ops/core.py was not re-measured with it, so the canonical-breakdown test failed on every platform leg of the 3.15.20.14 builds (the live count 17940 against the recorded 17939). The record now stands re-measured — runner/ops at 17940 lines, the set at 56,774 lines, 51,146 of them non-blank — with the test's named figures and the AGENTS.md prose moved to match.
- Figures: the statistics record is refreshed at this release's head from a fresh measure: 20,340,061 tokens, 1,332,548 tracked lines, 5,103 commits.

## 3.15.20.14 - 2026-11-09

- Documentation: feature tiers — what carries which promise. A new page (docs/steady/feature-tiers.md) sorts the shipped features into the supported core, the advanced tier, and the experimental tier, each placement with the evidence it rests on, taken from the tree's own signals; the README's Status section points at it, and a new test pins the page to the tree.
- Documentation: the default posture, measured. A new record (docs/steady/security/default-posture.md) measures what a first-time install actually does by default, layer by layer — the config-file defaults, the installer profile, and the security-mode defaults — and where an enforce control can step down at job time, with the phase-2 plan the findings support; a measuring test stands behind it, and one wrong comment in runner/ops/main.py is corrected (a missing security block reads enforce, not off).
- Documentation: the release gate. A new design (docs/infrastructure-documents/project/release-gate.md) stands a human signature at Gate 5: one named human reads one short checklist, assembled mechanically from the facts the release trains already produce, over one finished candidate and signs before the tag is cut; landing itself is unchanged. The measured trees in the new records are named by release commit, not by version.
- Tool: the release gate's mechanical half. runner/tools/release_gate.py classifies a release range's content commits against the seven review classes in its registry, renders the candidate record with the ten-item checklist and the sign-off block prefilled, and validates a filled record closed; 44 unit tests hold the registry, the rendering and the validator. Advisory and invoked, wired into nothing; the trains run as they did.
- Figures: the statistics record is refreshed at this release's head from a fresh measure: 20,339,516 tokens, 1,332,534 tracked lines, 5,100 commits.

## 3.15.20.13 - 2026-11-08

- Documentation: Subversion and git-svn are first-class citizens of the agent-state pillar. The agent-state-files record's version-control coverage is completed: its mistake-pattern section gains the git-svn bridge (two ignore systems that do not synchronise, the manual's quick route into the machine-local exclude, dcommit as a one-way crossing, a re-clone silently losing the bridge's own configuration); its survey section points at the shipped renderings; and its guard section specifies the Subversion staged scan as the approval guard's second front door, not a second tool.
- Templates: the shipped renderings stand as a plain template in the security drawer (docs/steady/security/agent-state-ignores.txt): an svn:global-ignores value, with the per-directory svn:ignore form and the .idea pair, and an .hgignore glob block, with the machine-local shapes named as the places the list must not live. A new test holds the renderings and the canonical git list in agreement — Subversion names are the git patterns' basenames, the Mercurial block is the git patterns themselves, and the .git admin folder is the one deliberate addition in both.
- Figures: the statistics record is refreshed at this release's head from a fresh measure: 20,311,655 tokens, 1,330,271 tracked lines, 5,089 commits.

## 3.15.20.12 - 2026-11-08

- Documentation: the statistics record gains a growth snapshot as of 2026-11-08, with its chart (assets/security-tokens-growth-2026-11-08.svg): 6 evenly spaced points from the project's first release (v3.7.2, 2026-10-15) to the measured count of 2026-11-08, with the implied points marked hollow and dashed and the measured anchors filled and solid.
- Documentation: the statistics record names the short form of security tokens — sec-tokens — beside its first-use gloss; the milestone line keeps the full form.
- Figures: the statistics record is refreshed at this release's head from a fresh measure: 20,309,169 tokens, 1,330,037 tracked lines, 5,086 commits.

## 3.15.20.11 - 2026-11-08

- Everything the 3.15.20.10 section below records ships in this release. 3.15.20.10 was cut but never tagged or published — its builds failed the two guards named in the fixes below — so this release carries its contents forward with the fixes.
- Fix: the doc-drift guard is green again. The README's reworded try-it prompt shifted the size-caps line up one, and the defaults registry's max_job_bytes row still named the old line; the row now names the line the claim sits on (450). The guard failed on every head carrying the rewording, the 3.15.20.10 head among them.
- Fix, Windows-only: the gitignore state-files guard now feeds git its paths as bytes. Through a text-mode pipe, Windows translated each newline to CRLF, so git checked pathnames carrying a trailing carriage return and echoed them back C-quoted — the parsed results never matched the paths asked about, and build-windows failed while the Linux and macOS legs passed. The parser also decodes git's C-quoting, and wire tests pin the seam.
- Documentation: the FAQ and ENTERPRISE pages move out of the root into docs/, beside the front door. Every live reference follows — the README's links, the layout record, the briefing manifest, the reader-docs and live-capture guards, and the registry's FAQ row — and the layout guard retires the root paths and pins the new homes. Historical records keep the paths of their day.
- Figures: the statistics record is refreshed at this release's head from a fresh measure: 20,306,852 tokens, 1,329,927 tracked lines, 5,082 commits.

## 3.15.20.10 - 2026-11-08

- Privacy: the agent's papers. An agent's own state files — approval memory, permission and session state — are named as a category of private-shelf material and fenced: the project's .gitignore ships the agent-state patterns from the cross-tool survey, pinned by tests; privacy-design.md names the category and maps its handling; safeguards.md states it in plain language; SECURITY.md names it; and the Oracle's standing instructions carry the note. The full survey document stands at docs/steady/security/agent-state-files.md.
- Tool: the approval guard. runner/tools/approvalguard.py scans staged content for agent-state material before it can be committed, fails closed, and names the file and the rule, never the secret; a new security mode, agent_state_guard, joins the security-modes family, with enforce in the shipped example config. 30 tests cover the scan, the registry and the mode gate.
- Figures: the tree's headline figures are generated, not transcribed. The evergreen mentions in AGENTS.md, PROTOCOL.md and docs/steady/fuzzing.md were first normalized — each states the measured figure with its date and points at the one canonical record (docs/infrastructure-documents/project/statistics.md) and at the release artifacts, with a Verify-a-release section added to INSTALL.md — then moved into marked slots filled from the record's facts block by the new runner/tools/refresh_figures.py, with a guard holding every slot to the facts (the earlier prose-mention guard is replaced by the slot guard). The record is refreshed in this release from a fresh measure at the ship's head: 20,301,779 tokens, 1,329,595 tracked lines, 5,076 commits, and the display line now reads 1,300,000 lines.
- version4: a release cut measures fresh. The next command gains --fresh — an uncached recount of the tree being shipped — and the measure cache now records the measure a cut actually took, even when the hold rule keeps a higher standing figure in the version it carries. The release procedure in the use runbook states the freeze order: measure first, the statistics write as the last content commit before the release commit.
- Fix: the build's typecheck job is green again. The cache-record change passed the optional fresh figure to the cache writer under a boolean guard the type checker cannot narrow through; the write now requires the figure explicitly, with a source-shape test pinning the guard. The red stood on every head from the slot-guard landing onward — all guard jobs green, only typecheck red — and this release carries the fix and its core re-measure (the guard's 5 tokens; the as-assembled zip at 720,823 bytes).
- README: the try-it prompt is reworded to a single instruction line.

## 3.15.20.9 - 2026-11-08

- Everything the 3.15.20.8 section below records ships in this release: the Oracle's briefing, stages 1 to 4, and the desk's outside-model API-access record. 3.15.20.8 was cut and tagged but never published — its builds failed on the briefing landing's own guards — so this release carries its contents forward with the fixes.
- Fix: the frozen build now carries the briefing module. The briefing landing added runner/ops/briefing.py to the runner's dynamic loads without its PyInstaller hidden import, and the build-config, script-context and repair-script guards failed on every platform build of the 3.15.20.8 head. All 7 runner build lines in the build workflow now carry --hidden-import runner.ops.briefing.
- Fix, test-side, from the same landing: the followups ask fake accepts the base_dir the query path now threads into ask_model for the briefing seam, and the Oracle agent-charter guard narrows to the ask door's directive form ("must never inspect the raw job output") now that the Oracle's own standing instructions describe the query door in her layer.
- Chore: the core re-measure — runner/ops/briefing.py and runner/tools/make_briefing.py join the core's canonical list (130 to 132 files), and every recorded figure is re-measured over the current tree.

## 3.15.20.8 - 2026-11-08

- Feature: the Oracle's briefing, stages 1 to 4 — the same door, its own layer on top; all four stages of the design are now built. Stage 1: the Oracle layer gets its home at docs/steady/oracle/instructions.md, and runner/ops/briefing.py assembles the briefing at the single ask seam, ahead of owner instructions at both doors. Stage 2: BRIEFING_MANIFEST curates the discovery surface per file (heading-anchored extracts under caps summing to the 20,000-char surface budget), resolution is the deployment snapshot under the state dir, else the source tree, and --inspect briefing reports root, commit, layers and assembled sizes. Stage 3: runner/tools/make_briefing.py builds BRIEFING-DIGEST.md deterministically from the same manifest, with each source file's SHA-256 and a combined hash stamped in its header; snapshots carry the prebuilt digest, and briefing.surface_text prefers it when it stands in the resolved checkout. Stage 4: the remediation helper and the tier-2 opinion note now ask at the oracle scope (the Oracle's own layer rides, the discovery surface does not), and the deterministic brief appends a briefing-provenance sentence naming the resolved checkout and commit. Tests cover resolution, manifest shape, surface bounds, the digest's determinism and hash re-derivation, the five-question proof family against the digest, and the stage-4 surfaces.
- Documentation: the desk (docs/infrastructure-documents/project/desk.md) records the outside-model API access for a successor — Anthropic and OpenAI API access held in the operator's secure vault, connected but not yet callable until its connector documents are authored, what that access is and is not for, and that a third house's access is personal and not the project's.

## 3.15.20.7 - 2026-11-08

- The project's statistics, published: 20 mil security tokens, 5,000 commits, 1,200,000 lines at 96.35% non-latent code. This release exists to publish that line; the record it states as its reason stands in docs/infrastructure-documents/project/statistics.md, with the measured basis beside the display figures: 20,163,806 tokens counted by the project's own estimator; 1,218,733 lines in tracked files at the measured head; the commit figure display-rounded from a working count of 5,029, with a full-history recount from a complete clone at 5,043 (the project's local mirrors are shallow and cannot recount the whole history on their own); and the non-latent share taken from the standing duplication audit, with a fresh dormant-code audit still owed and the record to be corrected when it lands. The display line names them security tokens, since the tree's tokens all serve its security.
- Documentation: the visitor study and its test cards are recorded in the Oracle briefing design note (docs/steady/design/oracle-briefing-design.md): what a visiting system pulls when handed nothing but the project's address, and the cards for testing both arms — the bare address alone, and the address with a rudimentary question.
- Documentation: the desk (docs/infrastructure-documents/project/desk.md) — the parallel-work flow written for a successor: the repository as the desk, two hands only, work landed in the repository with the release as the filter, streams joining at gates that are checkpoints rather than guardrails, and continuity standing in the tree.
- Documentation: the cs_office note states the Fibonacci counting convention of the security proving work — the sequence starts at 0, F(0)=0 — and a test pins the statement in place.

## 3.15.20.6 - 2026-11-08

- Re-cut of 3.15.20.5, which never published: its build-windows leg failed on the same shelter test, for a Windows-only reason the 3.15.20.5 fixes had not reached — the test built its expected paths from "/" literals, which os.path.join keeps on Windows, while production's collected paths carry the platform separator throughout, so the manifest comparison differed on that one character. The shelter test helper now normpaths the paths it builds, canonicalizing the separators on every platform. Everything in 3.15.20.5 and 3.15.20.4 carries over as recorded in their sections below.
- Documentation: the Oracle's briefing — a design note (docs/steady/design/oracle-briefing-design.md, design, not yet built) inventorying where the Oracle's instructions live today, enumerating the discovery surface a visiting system pulls when handed nothing but the project's address, and weighing five shapes for giving the Oracle a single instruction home pointed at its local checkout, with a recommendation and a staged plan. Its supposition is written before any of the shapes is built.

## 3.15.20.5 - 2026-11-08

- Re-cut of 3.15.20.4, which never published: its main and tag builds failed in the test, test-macos, and build-windows jobs, with the same failures already present on the base commit's build — the red was in the personal-documents shelter batch below, not in the version bump. The fixes that follow are the whole difference, plus a README paragraph rewrap (same line count, wording only) that landed after 3.15.20.4 was cut; everything else in 3.15.20.4 carries over as recorded in its section below.
- Fix: the shelter's manifest is now written with atomicio.write_json, the suite's one state writer, instead of a hand-rolled temp file and a direct json.dump — the OneWriterPin guard holds again.
- Fix: the C11 proof inventory and its pin now record seven security features, not six: personal_docs_shelter joined the family in 3.15.20.4, and constraints.md records its operator-tool shape (off refuses, audit plans only, enforce lets the operator's --apply move files) beside the six job features.
- Fix: the shelter test's "POSIX mode bits only" skip reason is registered in test_skip_registry, with why the skip is legitimate and where the test runs.
- Fix: the shelter tests now hand the tool a realpath'd home, as production does — on macOS a temp home sits behind /var -> /private/var, and the manifest's realpath'd "from" entries no longer mismatch the test's expected paths on that leg.

## 3.15.20.4 - 2026-11-08

- Feature: personal-documents shelter, gated by a security mode — a new feature, personal_docs_shelter, joins the security-modes family in runner/guard/security.py (off refuses, audit plans only, enforce lets the operator's --apply move files; the shipped example config states it). runner/oracle/personal_docs_shelter.py is the operator tool: it plans with the warning check's own name scan and watched folders, gathers matching items into a marker-verified folder on the Desktop without deleting or overwriting anything, records a manifest inside the shelter folder (validated fail-closed before anything moves), and restores without overwriting an occupied place. runner/oracle/personal_docs.py learns the shelter marker, so a verified shelter folder is out of the warning scan's scope while a lookalike folder still trips it. Tests cover plan, apply, restore, marker, the manifest fuzz family, and the mode gate.
- Documentation: privacy — privacy-models.md surveys 11 privacy models and mentalities, each on its own terms, stating plainly that no position is taken among them; privacy-design.md states the design rule (privacy behaviour is declared configuration in the security-modes family, so a chosen mentality is a configuration, not a code fork) and maps each surveyed model and each Fremont mechanism to its configuration shape or disposition; privacy-fremont-research.md is the research record the design draws on (the branches, the 77 privacy issue cards by family, the mechanisms on and beyond main, the gaps, and the 13 principles); and personal-documents-shelter.md is the shelter's operator document.
- Tool: disclosure — the posture log stamp helpers specified in the cs_office postures design note land in runner/tools/disclosure.py: format_stamp, parse_stamp, and validate_stamp, with the Stamp type and StampError. A stamp is one token, hp-posture-<version>-<posture id>; minting refuses an unknown id and a retired posture, parsing is strict over the whole string, and validation fails closed on a version mismatch or an unknown id while still resolving a retired posture so old records stay readable. No producer is wired yet: the runner's records do not stamp yet, and the note says so.
- Documentation: other uses — a survey of sixteen uses for the suite beyond the ones it was first built for, in the use drawer, with their users, jobs, fits and gaps, the set-aside uses, the cross-cutting gaps, the five most promising, the survey's own limits, and its sources.
- Documentation: the secret agents notes in AGENTS.md gain the customer-facing door idea — a visiting system works through the customer-facing door like anyone else, and a house's head could run real duties through the customer version of their own product — with the paragraph text restored in full.

## 3.15.20.3 - 2026-11-08

- Tool: disclosure — a checker at runner/tools/disclosure.py resolves cs_office projects against a declared registry of disclosure postures. A posture states what may be said publicly about a project and where its material may live (a stable id issued once and never reused, a short tag, the say and the shelf, a status, and — on a retired posture — a successor); a tagging file categorizes each project, and the check flags an undeclared tag as unknown rather than guessing and flags a retired posture with its successor named. Both formats are enforced exactly; the taxonomy is data, so adding, retiring, and re-categorizing are registry and tagging edits. 74 tests and 248 subtests cover both formats, successor integrity, the resolution rules, and the CLI. The registry that ships is an example with fake entries only.
- Documentation: the cs_office postures design note (docs/infrastructure-documents/project/cs_office-postures.md) records the supposition committed before the build — its outcome held — and the industry grounding: no single scheme tags projects by sayability, and the registry grows toward three axes (posture, disclosure state, handling flags), with open refinements recorded for the formats' next version. The note also maps the exemplar letters (A hidden, B open, C BOOKEND — the named-only posture, its target Homing Pigeon itself, D DELTA — a documented example only), specifies the hp-posture log stamp with its supposition written before the helpers exist, and records the Oracle instruction gap with the canonical instruction text standing in the note.
- Documentation: the cs_office page states its open-source track in public — security-engineering work finding defects in public open-source code, with GnuTLS named as one project it covers — under the two shelves and the spillage rules in SECURITY.md.
- README: the IETF Internet-Drafts list gains a heading.

## 3.15.20.2 - 2026-11-08

- Re-cut of 3.15.20.1, which never published: its tag build failed on the doc-drift guard, because the README edits it carried moved the `max_job_bytes` doc line from 451 to 448 while the defaults registry still records 451. This release carries the same content plus the README edit that followed it, which restores that line to 451, so the guard passes again.
- README: spacing around the IETF Internet-Drafts list and the diagram is adjusted.

## 3.15.20.1 - 2026-11-08

- Correction: the number of 3.15.19.1 understated the tree it shipped. The measurement on file for its cut reads 20,163,806 tokens — 20 million, not 19 — so this release carries the measured figure with the counter restarted, as the scheme's odometer rule requires. 3.15.19.1 stands as published; nothing in it changes here but the number.
- Tool: nameguard — protected terms declared in code, scanned at the shelf boundary. A checker at runner/tools/nameguard.py scans candidate public text against a registry of declared terms (a term, a word-or-substring rule, a case rule, an hp0-hp3 marking), under a fixed normalization (Unicode NFKC, zero-width characters removed, a lookalike-letter table), and reports every match with its place. The registry is private-shelf material and never enters the repository; the shipped example carries fake entries only. 85 tests cover the format's refusal shapes, the normalization rules, and the bookend family. SECURITY.md names the guard; the forums record its proof.
- Documentation: a visiting vendor's description of the project closes the Secret agents notes in AGENTS.md.
- README: the front-page wording is tightened — the runner picks up signed jobs from a source in the cloud, and the network-listener sentences are shortened to the outward-polling fact.

## 3.15.19.1 - 2026-11-08

- Germany bank 64: 2,400 entries, 52019 crashes, 3324 new runs — 9,008 arcs in the merged corpus, 3,324 run records and 85,737,973 children, banked from the Germany rig.
- Documentation: the spillage section closes with open safeguard research questions for operators and visiting systems — enumerate the private shelf, code names declared in code, care is not a control, the publication surface beyond the repository, and running the response cold.
- Documentation: SECURITY.md gains the spillage section — the incident response for private-shelf material reaching the public repository: declare it at once, never hide it, and run the prepared containment (purge, rotate, notify, and a public incident note in general terms). The cs_office two-shelf page cross-references it.

## 3.15.18.18 - 2026-11-08

- README: the front page is reworked — the title reads HOMING PIGEON, the works-with line moves below the introduction, and the try-this prompt is tightened, with the under-30-seconds note set after the prompt block.

## 3.15.18.17 - 2026-11-08

- Extensions: the nightly upstream pins refresh for the softflowd feed — its upstream pin moves to 451e719268f5c5f9b7ebba65894791c137c0e6a8 on master, the pinned files refetched, and the drift tests green against them.

## 3.15.18.16 - 2026-11-07

- Tool: codename — cs_office work references in the hp<marking>-<guid> form. A small tool at runner/tools/codename.py mints, parses, validates, and classifies a reference: a sensitivity marking hp0-hp3, a GUID that carries no information, and optional sub-names for components of one work item. The reference is safe to print at its marking; what it denotes lives on the private shelf. Tests cover every marking, sub-name shapes, GUID shape failures, and a bookend edge family over the parser surface.
- Documentation: cs_office gains a dedicated forum beside its public page, populated with the naming settlement, the two shelves, the toolkit's smoke record in label terms, the hp0-hp3 sensitivity markings, and the code-name feature worked as an example. The seats' forum carries the same landing as the first cross-post; the cross-posting rule stands in both forums, and the cs_office page gains the markings section, its own hp0 marking, and the pointer to its forum. Labels and code names only — nothing target-identifying.
- Fix: codename carries the future-annotations import the Python 3.9 floor requires, so its PEP 604 NamedTuple field no longer breaks import on the floor; the floor guard that flagged it on the previous head passes.

## 3.15.18.15 - 2026-11-07

- Documentation: cs_office, the vulnerability-research workstream, is documented — what it is, how it fits the suite, the method in general principles (coverage-guided and regression fuzzing, parsing-surface testing read against the OWASP categories, and crash triage), the industry disclosure practice it follows, and the two-shelf rule that tells every agent in this repository what may be published and what never leaves the private shelf. Target labels stated as a public convention; nothing target-identifying is named.

## 3.15.18.14 - 2026-11-07

- Reference: an OWASP reference shelf — the Top 10:2025, the API Security Top 10 2023 and the LLM Top 10 2025 lists, ASVS 5.0.0, the WSTG and the mobile pair, and a curated cheat-sheet index, summarized and linked in one place under the security references, with a structured review reading this project's own surfaces against the lists. Summaries and links only; the texts stay at OWASP.
- Review: the parsing surfaces read against the OWASP lists, family by family — seven vector families (traversal, bad characters, encoding, injection shapes, deserialization and type confusion, boundary and length, algorithmic complexity), each with its canonical off-the-shelf shapes, its OWASP class, the surface it reaches and a verdict. The suggested additions gain the corpus-sourcing discipline and four further checks: a per-field type-confusion pass, a decoding-differential check between the two verifiers, a complexity ladder beside the crash oracle, and header-shaped and reserved-name shapes.
- Documentation pass behind the day's landings: the standing orders pin the Q132 job_user startup refusal and the Q133 confinement extra_flags startup trial, the hardening report gains a dated update note for the same two changes, the project overview is brought current, the proofs readme's file list gains the seven records it named none of, and README's confinement paragraph and mirrors list are updated. The DocDriftGuard's max_job_bytes row is re-pinned to line 451, where the README size-caps line now stands — the drift that turned the previous head's test legs red on that one test.

## 3.15.18.13 - 2026-11-07

- Design note: SI-to-SI over Homing Pigeon — a job-board channel between two SIs, mapped onto pieces the protocol already has: the section 13 task board (submit, request, offer, result, ack, and the human approve gate), the sender tooling, the email, file and DTLS bindings including the version 3 carriage over email, and the version 2 question exchange with its answer deadline. The gaps are named as gaps: no sender-side helper for the version 2 answer side, no result routing inside a version 3 session once the session is gone, no conversational round limit, and no issued stamp on the Grok side. Eight goals and four open questions stand at the note's end. Nothing is built or enabled; the note is the discussion's starting text.

## 3.15.18.12 - 2026-11-07

- Fix: two job_user platform proofs ran the real job-user face, so the Q132 startup gate answered for the host instead of the shape — the linux-start proof got the non-root refusal on the Linux and macOS legs (2 != 0), and the shotgun determinism proof raised AttributeError on the Windows leg, whose os has no geteuid. Both proofs script the face now, and a sibling pins the non-root refusal through main() on any host. 3.15.18.11 was never published: its builds failed on exactly these proofs and nothing else (11,468 tests ran on the Linux leg, 1 failure).
- Carries everything in 3.15.18.11, unpublished: the runs-ledger lock and torn-line load, the job_user POSIX startup refusal (Q132), the confinement extra_flags startup trial (Q133), and the stamp, DTLS and audit records in the section below.

## 3.15.18.11 - 2026-11-07

- Fix: the runs ledger appends under a cross-process file lock, so a record lands whole or not at all, and loading skips a torn line and counts it instead of failing at startup; a file where nothing parses still raises. The on-disk format is unchanged.
- Fix: job_user enforce on POSIX refuses startup when the demote cannot be applied — the runner must be root and the configured user must resolve — instead of starting and running every job as the runner's own account (Q132).
- Fix: the confinement startup trial runs the configured extra_flags in the position a job gives them, and a bwrap rejection refuses startup under enforce, naming the flags (Q133).
- Record: the stamp audit accepts 7 historical upstream-pins signings by exact commit hash, enforcement unchanged for every other commit; the DTLS mixed-version break is ratified as shipped — both ends must run the same side of it; and the campaign archive audit item is closed as a misdescription.

## 3.15.18.10 - 2026-11-07

- Record: the 49-character extra row of the content redo verification passes on Windows — 521 candidates generated on the Germany rig, 511 survivors under Windows PowerShell 5.1, and all 511 admitted through the real handle_mail, 0 failed. The content-rung table now has no open row; the instrument distinction stands, as the record states: Windows PowerShell 5.1, the rig's real shell, not a pwsh build.

## 3.15.18.9 - 2026-11-07

- CI: the dependabot build-tooling pins land — actions/setup-python 7.1.0, github/codeql-action init and analyze 4.39.3, vmactions/netbsd-vm 1.5.3, and the .github pip pins hypothesis 6.170.14 and coverage 7.17.1. No product or runtime dependencies changed.
- Record: the content rungs' PowerShell gate legs pass on the Germany rig — 44 checks, 0 failed, at every rung (500 / 5,000 / 50,000 / 500,000 / 1,048,576 characters), with the cap rung admitting 1,048,576 and refusing 1,048,577; the 49-character row still was not run on Windows, as the record states.
- Docs: the README carries a closing line on humour between a system and its user.

## 3.15.18.8 - 2026-11-07

- Fix: three job_user roster proofs — the M8 canary, R1 two-jobs and R6 drop-concurrent — had failed on the switch-proofs root legs since the temp-reap release: each observed the per-job workspace after the job ended, and the workspace is now reaped on every path out. The build-leg casualties of that landing were repaired at the time; these tests run only where root and the second user exist, so they sat outside that evidence. Each job now reports its workdir's owner (and the canary/R1 contents) from inside, and the tests assert on stdout, the channel that survives the reap. The temp-reap proof record carries an addendum naming the miss.
- Record: the ATT&CK v20 delta audit — 6 techniques mapped against the Oracle's detection evidence, 3 partial and 3 recorded as blind spots, nothing relabelled.
- Record: Platinum cycle 2 scored against its baseline — a fresh full-suite run and runner coverage measured, with 34 ranked gap tests added, the first of them pinning the channel-refusal sweep.
- Record: first-hand verification of the content redo, rung by rung (500 / 5,000 / 50,000 / 500,000 / 1,048,576 characters), in bash in full and in PowerShell's parser leg on real Windows; the PowerShell gate leg stays plainly open.
- Record: the FreeBSD 15.2 shell harness and its bare-machine runbook, with an honest first-run non-result — no real FreeBSD shell has run it yet.
- Docs: the Pi Light / AI HAT+ 2 readiness audit (recommendation: wait), and the deferred-items delta document standing ready for one approval.
- Extensions: the nightly upstream pins refresh (softflowd and suricata feeds).

## 3.15.18.7 - 2026-11-06

- Fix: a record-layer property test opened a record the opener had already accepted and expected it to open a second time. Under the anti-replay window of 3.15.18.6 a second opening is a replay, and that one test failed every suite leg of the 3.15.18.6 builds, so that version was never published and its tag stands unmoved. The test now takes a record the stride skipped as its late arrival and pins the replay refusal (RFC 9147 Section 4.5.1). Every other test of those legs, 11,401 on the Linux suite, passed.
- Carries everything in 3.15.18.6, unpublished: application messages that survive reordering and loss, the RFC 9147 record layer, the derived PSK, the vendor-tree media type, and the draft-alignment fixes below.

## 3.15.18.6 - 2026-11-06

- Fix: application messages over DTLS survive reordering and loss. Each application record now begins with a flag octet (first record, or continuation), a message's records ride consecutive sequence numbers, and both ends reassemble by sequence number, so a reordered message is delivered whole and a message with a record lost is dropped whole instead of misaligning every message after it. On the mail carriage one application message is one datagram, every record in one transfer, so the carriage's own reassembly carries a message whole in any order; the carriage datagram ceiling is now the application message cap plus record overhead (4,390,912 octets) and incomplete reassembly state is bounded as a whole as well as per transfer. Measured before the fix: a 5 KB message was 5 flight mails, and reversed delivery or one lost mail lost it and every later message on the session.
- Fix: the DTLS record layer has the RFC 9147 shape. Record numbers are encrypted on the wire (Section 4.2.3, the AES-ECB mask under the epoch's "sn" key), the ACK message carries uint64 record numbers (Section 7, Appendix A.1), and every receiver keeps an anti-replay window of 32,768 (Section 4.5.1), consulted after a record authenticates. An opener written from the RFC text opens what the code seals.
- Change: the DTLS external PSK is derived from the shared secret (HKDF-SHA-384, no salt, info `homing-pigeon dtls psk v1`, 48 octets) at both ends; the secret's own octets never enter the TLS key schedule. Both ends of a session must run this release or later.
- Change: the flight frame's media type is `application/vnd.homing-pigeon.dtls3`, a vendor-tree name that can be registered.
- Fix: an encryption envelope's `key_id` and its body's `key_id` match when they name the same secret, in the runner as in send_job; `issued_at` must have the RFC 3339 date-time shape on every Python; the version 2 question's platform context follows the owner's `pong_platform` tier and is absent at `none`; the DTLS disclosure carries `runner_version` at the `standard` and `full` tiers; the answerer under `--dry-run` asks no model.
- Fix: two tests wrote secret files with the box's umask and failed the Linux and macOS legs under the world-readable refusal of 3.15.18.5; they write owner-only files now. A third asserted the filesystem's own directory order and now sorts it. The runner's envelope key_id refusal reads `encrypted envelope key_id does not match its body`, the words send_job already used.
- Record: `docs/infrastructure-documents/proofs/dtls-record-layer-and-framing.md`, and the dated addendum in the version 3 design plan. The core measures are re-recorded.

## 3.15.18.5 - 2026-11-06

- Fix: the Q103 query-door shotgun built its no-allowed_kinds policy from a field the policy builder does not recognise, which the unrecognised-field refusal (below, in 3.15.18.4) now rejects at the build — that one test failed every platform leg of the 3.15.18.4 builds, so that version was never published and its tag stands unmoved. The test now builds the policy from a recognised field, a companion test pins the old shape as unreadable at the door, and Q130 records the reconciliation.
- Carries everything in 3.15.18.4, unpublished: the core record following the repair-note fix, and an unrecognised key_policies field refusing the policy build instead of being warned past and dropped.

## 3.15.18.4 - 2026-11-06

- Fix: the core's recorded line figures follow the repair-note fix — runner/oracle stands at 5,013 lines and the as-assembled set at 55,532 — and the script-encoding shim name test stays on relative paths, so the macOS and Windows legs judge the same tree the record describes.
- Security: an unrecognised key_policies field now refuses the policy build instead of being warned past and dropped.

## 3.15.18.3 - 2026-11-06

- Fix: the Oracle repair note keeps its closing sentence under the note cap — on Windows the six-element PowerShell platform default, named in both the repair description and a re-judgment refusal, pushed "The job as received was not run." past the cap and truncated it mid-word; the note now trims the findings and the middle first.
- Tests: the sh stand-in in the PowerShell script-encoding tests normalises path separators before reading the staged name, so a Windows backslash path no longer comes home whole as the name; the README carries its newest edit.

## 3.15.18.2 - 2026-11-06

- Tests: the temp-reap follow-on sweep lands — the temp base is reaped at every mkdtemp site in 44 test files, and the two temp-reap repairs observe through the surviving channels.
- Docs: the temp-reap record carries the follow-on sweep.

## 3.15.18.1 - 2026-11-06

- Docs: the Phase 3 conclusions entry is posted in the seats forum — the big-window conformance program's final once-over is recorded complete, with the full-suite evidence, the 3 temp-reaping failures traced and closed in 3.15.17.177, and the remaining held, unjudged, and live-unproven items stated plainly.
- Version: the token figure rolls to 18 on its 24-hour re-measure, so the release counter restarts at 1.

## 3.15.17.177 - 2026-11-06

- Tests: the 3.15.17.176 guard failures are fixed — the families the temp-reaping work missed now observe jobs the reap-proof way: the PowerShell staging tests hold the reap for the staging call (the reap itself stays pinned in the temp-reap tests), the confinement and campaign workdir tests collect the files a job wrote as declared outputs, the repaired-interpreter control reads its run out of the sent result, the decision-1 family gains its work_retention_sec leg, and the orphan sweep's symlink leg no longer asks Windows to set a link's own times.

## 3.15.17.176 - 2026-11-06

- Tests: the 3.15.17.175 guard failures are fixed — the slow-class crash-retire test names its corpus target wire so the retired-path guard no longer reads a corpus name as a path, the case-variant name legs skip on filesystems that fold case (registered in the skip registry), the job_user platform-none default is pinned under both host spellings, and the keyed round-trip property leaves the sig slot to the signer.
- Runner: execute_job reaps its workspace on every path, with a bounded startup orphan sweep.
- Wire: handshake fragment reassembly totals and pending keys are capped, and the fy_iceworld target families (key_share entries, mailbox framing, the three adopted families) record their suppositions and conclusions.

## 3.15.17.175 - 2026-11-06

- Tests: shotgun families for the queue, query and grow paths land — families 32 to 48 and the Q90-Q105 families pin the finished-id new life, the renew attempt naming and bad-quota 400, the max=0 lease, the signed-payload job id reading, the daily cap in UTF-8 bytes, the storage budget lease timestamp, the second-result envelope, the 8 MB envelope read stop and queue paging, the unstorable envelope and subject versus signed job_id, the board subject and single stash send, the mailbox gate on email-less runners, the win32 job_user refusal, the restart flight drop, the parallel grow draining its children, the keydir one-key-one-entry contract, the slow-class retirement, and the result never addressed to '<>', plus the query target crash shapes, grow walker depth, query door ownership and policy, replay cache age rule, queue connection weather, and inline files and outputs.
- Docs: the -04 working drafts are cut from the posted -03 texts.

## 3.15.17.174 - 2026-11-06

- Startup: the startup gate validates the resources and DRI paging blocks — `main()`'s config gate now calls `parse_resources` and `parse_dri` beside the key policies and mailbox ports, so a present-but-invalid paging block refuses startup with the key named instead of starting cleanly with the monitor and paging silently dead; the poll-loop readers keep their fail-closed mid-run contract.
- Guard: `send_job` verifies signed bodies with the shared strict reader — `verify_body` now parses through `loads_signed`, so duplicate member names are refused and named and nesting is scanned before the parse, matching the runner's behaviour case for case.
- Assets: the how-it-fits-together diagrams have equal left and right margins — the wide canvas is trimmed from 1240 to 1140 and the portrait canvas from 900 to 863, with all drawing geometry unchanged.
- Docs: the big-window program conclusions, both improvements passes, and the Phase 3 preparation are posted, and the Phase 3 checklist note on the send tool alignment is corrected.

## 3.15.17.173 - 2026-11-05

- Docs: ENTERPRISE.md opens directly with its bug bounty question — the Enterprise and bug bounty heading above it is removed.

## 3.15.17.172 - 2026-11-05

- Docs: the README try-it prompt wording is tightened, and the verified heading fixes from the one-time section-heading sweep land — heading lines only (plus the AGENTS.md contents anchors those headings carry and the missing H1 on ENTERPRISE.md), so each heading covers what sits under it.

## 3.15.17.171 - 2026-11-05

- Runner: the outbox stash takes the per-key guard — a result stashed for a key while a delivery of that key was between reading the waiting record and claiming it was carried into sent/ unsent and overwritten there, the next result lost without ever being sent. The stash, the undeliver move-back, and the resend pass's give-up now hold the same guard the delivery claim holds, and the give-up re-reads under it so a fresher stash stays waiting. A deterministic regression test drives the claim window directly.
- Core: the recorded core measures are re-recorded for the guard change: the as-assembled core stands at 55,336 lines (49,819 non-blank) and the runner proper at 6,635.

## 3.15.17.170 - 2026-11-05

- Tests: the supervised DTLS round-trip test's sender budget is sized for the retransmission timers it runs under — the sender's `--wait` covers the handshake and the result in one budget, and a single lost datagram costs a full first-retransmission wait (2 poll periods by design), which ate the old 45-second budget on a loaded CI host and timed the test out with the round trip otherwise healthy. The budget is now 120 seconds, with the supervising deadline and final ceiling sized past it; production timings are unchanged.

## 3.15.17.169 - 2026-11-05

- Fuzz harness: the hybrid harness's genuine-ServerHello scan stops at a fragmented handshake message instead of parsing a partial body — the 1,201-byte hybrid ServerHello can arrive split across datagrams depending on the host's datagram sizing, and the scan's unchecked slice let a `DtlsError` escape and error the bounded-run smoke test on one platform leg while the same run passed on others. A complete message whose body does not parse is likewise skipped rather than raised; only the genuine unfragmented ServerHello is taken.

## 3.15.17.168 - 2026-11-05

- Fix: the posture startup test scripts the job_user mechanism gate as able beside the sandbox gate (its POSIX-only refusal on Windows is intended and pinned separately), with a simulated-win32 test reproducing the shape on any host; the 2 training-watch registry rows follow the heading sweep's added heading to line 139. The 167 tag stands unmoved at its own commit and will not publish.

## 3.15.17.167 - 2026-11-05

- Docs: the one-time section-heading sweep lands — every section heading of every living document judged against the content under it (1,622 sections), 42 verified proposals: the README's notes for a visiting SI and the no-mailbox callout gain their own section above Status, the extension READMEs gain Running and Further-reading structure, and 14 living guides are retitled or split so each heading covers what sits under it; the README gains the how-it-fits-together diagram (small on the page, the full top-down view on click).
- Core: the recorded core measures are re-recorded after the Oracle tool-mode work and the startup posture assertion switch grew the set past the previous recording: the as-assembled core stands at 55,299 lines (49,787 non-blank), runner/ops at 17,345 lines, runner/guard at 2,875 and the runner proper at 6,598.

## 3.15.17.166 - 2026-11-05

- Guard: signed bodies refuse duplicate member names — `loads_signed` parses with an `object_pairs_hook` that raises on any repeated name (decoded names, so an escaped spelling of the same name is a duplicate too) — and a string- and escape-aware bracket-depth pre-scan refuses a body nested past 200 levels before `json.loads` runs.
- Oracle: the interactive run tool takes a mode — `oracle.tool_mode` as `full`, `confirm`, `confined` or `readonly`, default `full` so the debugging charter is unchanged — and its child process now runs with a scrubbed environment in every mode instead of inheriting the runner's.
- Guard: the security audit log is hash-chained — each record carries a sequence number and a chain value over the previous record, the chain head carries across the log rollover, and `--audit-verify` checks a log end to end, naming the first record that does not verify; a legacy unchained prefix is reported as such rather than failing.
- Guard: a startup posture assertion switch — with `require_posture` pinned, startup refuses when any security mode sits below enforce.
- Docs: the support matrix lands at `docs/support-matrix.md`, pinned by a test that checks its platform rows and honesty lines against the code; the document titles from the Argon titles review are corrected (26 proposals landed, 2 held with reasons); the steady map's counts are regenerated, the coverage family gains an index page, and a signpost at the top of the map says which of the two documentation trees holds what.

## 3.15.17.165 - 2026-11-05

- Docs: mutation testing is documented whole in the fuzzing guide (`docs/steady/fuzzing.md`): what it is, why a suite past 10,000 tests is audited by breaking the code on purpose — so no test stands as a latent false positive that passes in every world — the deliberate one-file scope, the seeded hourly walk, the collapse floor, and the dated history from the first CI gate on 2026-10-16 through the un-blinding of 2026-10-25 and the survivor triage (561 killed, 5 provably equivalent), with the stage 5 by-hand mutation checks of the proof family beside it.
- Docs: the README's notes for a visiting SI move to the tail, just above Status, wording unchanged; the DocDriftGuard pin for `max_job_bytes` follows the move.

## 3.15.17.164 - 2026-11-05

- Fix: send_job's result job id grammar matches the draft (CHECKLIST-04 N2), and its envelope reader enforces Section 16.2 step 4 (CHECKLIST-04 G6): the inner body's key_id must match the envelope's — matched by key, not by raw string, so a result that names the default key by its fingerprint inside an envelope carrying no key_id (the shape the runner itself sends for an unnamed job) opens, while a name of another key still refuses. The first-ping bench is verified end to end again.
- Docs: the special-agent note in AGENTS.md no longer names the author's climbing partner. The core's recorded size breakdown is re-measured after the send_job growth: the as-assembled set stands at 54,559 lines (49,107 non-blank); the canonical list is 53,775 lines.

## 3.15.17.163 - 2026-11-05

- Docs: the special-agent note in AGENTS.md now says the author's climbing partner is roughly 25 years old and lives in Seattle. The fair warning's documentation figure is restated on the live set: the markdown files outside the archive total 874,994 tokens across 222 files, so a visiting system can read all of the markdown documentation; the archive (124,820 tokens in 12 files) is not counted in that figure and carries the suggestion not to go into it.

## 3.15.17.162 - 2026-11-05

- Fix: the use-runbook release example uses the X.Y.Z.W placeholder instead of a concrete version — it carried 3.15.17.161 as its example tag and title, so the evergreen-doc version-rot guard failed test and build-windows in the 161 builds once that version became current. This release carries the 3.15.17.161 changes below; the 161 tag stands unmoved and unpublished.

## 3.15.17.161 - 2026-11-05

- Fixes: the verified fix queue from the big-window audit lands — inference_config passes agent_wall_clock_sec and keep_alive through when present (Q-new-12), _install_prefix never returns a user home directory (Q-new-25), atomicio applies the file mode to the temp path before replace instead of by destination path after (Q-new-26), and ci_run_report writes to the flat docs/steady/reports/ci-health.md by default (Q-new-1).
- Docs: the audit's documentation corrections land across the steady docs — security modes read enforce where the default flip made them so, stale paths point at their current homes, the docker quick start works as written, and the core figures are re-measured after the runner fixes (54,507 lines as assembled; runner.py 6,586). AGENTS.md gains a table of contents.
- Tests: shotgun queue items 28-31 land with their written proofs; the pyrefly missing-import report on core.py's plain-script fallback import is suppressed at the line.

## 3.15.17.160 - 2026-11-04

- Fix: the DocDriftGuard registry pin for max_job_bytes follows the README edits — the size-caps line moved from line 452 to line 453, and the stale pin failed test, test-macos and build-windows in the 159 builds. This release carries the 3.15.17.159 changes below; the 159 tag stands unmoved and unpublished.

## 3.15.17.159 - 2026-11-04

- Docs: README.md — the try-it prompt moves up front, right after the introduction, and the introduction now reads "Install the homing-pigeon runner and try it with the prompt below"; the IETF Internet-Draft links stay with the setup text that follows.

## 3.15.17.158 - 2026-11-04

- Fix: the design-docs marker pin in test_design_docs follows the FUTURE.md citation case — the citations in both design docs use the file's real case, and the stale lowercase pin failed test, test-macos and build-windows in the 157 builds. This release carries the 3.15.17.157 changes below; the 157 tag stands unmoved and unpublished.

## 3.15.17.157 - 2026-11-04

- Docs: README.md gains a line in its credits, checklist.txt replaces the idea file at the root, and the stale docs/ twins of AGENTS.md and PROTOCOL.md come out — 1 file, 1 home: the root copies are the living front-door documents.

## 3.15.17.156 - 2026-11-04

- Fix: first_ping follows the docs layout — the committed runs are read from docs/steady/specimens/runs.jsonl and the table is rebuilt at docs/steady/reports/first-ping-readme.md; the docs reorganization had left the tool pointing at the old docs/reports/first-ping folder, and the test, test-macos and build-windows guard jobs failed on it. This release carries the 3.15.17.155 changes below; the 155 tag stands unmoved and unpublished.

## 3.15.17.155 - 2026-11-04

- Docs: BRANCH-PURPOSE.md is deleted, and a working pattern for visiting systems indexes this place locally.
- Docs: the docs layout lands on main — top files, infrastructure-documents, and steady — and living references follow the reorganization.
- Sentence review: the sentence-review project is consolidated and completed, and then removed from main.

## 3.15.17.154 - 2026-11-04

- Docs: future.md updates — the runner integrity item now frames the runner as a confidential-compute fuzzing platform, a note to test PANIC mode (WAKE), a note on the 100% disk case, and the supply-chain item removed.
- v3 carriage: the DTLS-over-email retransmission timers are stretched to match Section 7.1 (first retransmission at 2 poll periods, give up after 8), with a new retransmit test; the email poll-interval confval call site is registered.

## 3.15.17.153 - 2026-11-04

- Docs: the visiting-system notes move into AGENTS.md — the standalone special-agent file is gone, and PROTOCOL.md and README.md point at that section instead — and the fair warning now carries the markdown-only count: 1,081,565 tokens in 232 files, over a typical 1 million context by itself.
- Docs: future.md updates — the runner integrity item now reads as a self tempest kernel mod or conf compute item — and an update to the SWARM archive.

## 3.15.17.152 - 2026-11-03

- Fix: the DocDriftGuard registry pins still pointed at the PROTOCOL.md and README.md lines the defaults sat on before the visiting-systems inserts moved them (8 lines down in PROTOCOL.md, 2 in README.md); 13 rows now point at the lines that carry their defaults. This release carries the 3.15.17.151 changes below; the 151 tag stands unmoved and unpublished.

## 3.15.17.151 - 2026-11-03

- Docs: a fair warning for visiting systems about the repository's token size — 17 million tokens, more than a visiting system can hold in view at once — and the policy of measuring security in tokens, the token figure riding in every version number. Notes written for visiting systems live at docs/project/special-agent.md, and the duplication audit holds duplicate or latent code at under 5% of the tree.

## 3.15.17.150 - 2026-11-03

- Fix: the version4 standing test pinned the release counter at 148, the value the 3.15.148 conversion carried over, so every later release failed it. The conversion stays pinned by the convert_legacy tests with fixed inputs; the standing test now asserts the shape every release keeps. This release carries the 3.15.17.149 changes below; the 149 tag stands unmoved and unpublished.

## 3.15.17.149 - 2026-11-03

- IETF drafts: the folder is organized 1 folder per draft — each draft keeps its living text in source/ and its frozen posted revisions in submitted/, the shared delta and trim records sit in notes/, and a status file per draft sits under the top STATUS.md cover.
- Versions: the 4-number scheme is live — this is the first release shipped under it, its number computed by runner/ops/version4.py from the standing 3.15.17.148 inside the 24-hour measurement window, so the token figure 17 carries over and the counter moves to 149.

## 3.15.17.148 - 2026-11-03

- Versions: the 4-component scheme. A release version is now major, minor, the repository's size in tokens in whole millions, and the release counter — this tree measures 17,603,756 tokens, so the standing version is 3.15.17.148, converted from 3.15.148 with the counter 148 carried over unchanged. From the next release the counter restarts at 1 whenever the minor or the token figure increases, the token figure is measured at most once every 24 hours (a release inside the window reuses the last figure), and the major stays 3. The rule and its tests live in runner/ops/version4.py — peach fuzz in hand, the whole tree counted in every version number.

## 3.15.148 - 2026-11-03

- README: 2 updates.
- Docs: the release flow in CONTRIBUTING - pushes by hand, and the five-minute window.
- ComChat: the tasking record - work streams, and the tasking wording.

## 3.15.147 - 2026-11-03

- Germany bank 61: 2,313 entries, 0 crashes, 6 new runs.

## 3.15.146 - 2026-11-03

- Extensions: refresh upstream pins for the osquery, softflowd, suricata and zeek feeds.

## 3.15.145 - 2026-11-03

- Germany bank 60: 2,313 entries, 0 crashes, 4 new runs.

## 3.15.144 - 2026-11-03

- Germany bank 59: 2,313 entries, 0 crashes, 3 new runs.

## 3.15.143 - 2026-11-03

- Germany bank 58: 2,313 entries, 0 crashes, 30 new runs.

## 3.15.142 - 2026-11-03

- Germany bank 57: 2,312 entries, 0 crashes, 17 new runs.

## 3.15.141 - 2026-11-03

- Two legs the 3.15.140 entry missed, same cause. The env-axes leg at apparmor_restrict_unprivileged_userns=1 is a third host state — bwrap installed but unable to start a sandbox — where the startup probe refuses a runner under the enforce default, so the confinement fallback test's default-posture comparison now skips there with the registered startup-probe reason instead of failing on a run that cannot exist. And the switch-proofs root leg: the two job_user drop tests in the enforce-races gaps stated only job_user, so confinement read enforce and each child's uid read as the sandbox's mapped 0; confinement is stated off in both. No runner behavior changed.

## 3.15.140 - 2026-11-03

- Install this, not 3.15.139. The 139 tag builds stopped in CI: with security modes reading enforce when unset, suites and build smokes whose fixtures never stated confinement ran their jobs sandboxed on hosts where the sandbox engages (markers and planted files beside the workdir walled off, the confinement suite's own off legs confined), and bare smoke configs refused to start on hosts that cannot enforce (no bwrap in the build jobs, no user namespaces in a plain docker run, job_user on Windows). Each fixture and smoke now states the gate it is not about; the "default posture" outside-workdir tests are renamed to the confinement-off posture they pin. No runner behavior changed.

## 3.15.139 - 2026-11-03

- Lockdown by default: security modes read enforce when unset, for all 6 features (policy_env, policy_files, policy_args, audience, confinement, job_user). A mode a config sets always wins; a malformed block or value still reads off. Posture states the effective modes, and the security docs and config example state the enforce default.

## 3.15.138 - 2026-11-03

- Germany bank 54: 2,308 entries, 0 crashes, 10 new runs.

## 3.15.137 - 2026-11-03

- Tests: the strict shape for the Decision 1 family — a mode at enforce on a platform or in an environment that cannot enforce it refuses startup, naming the mode and the key, with no step-down to audit; the negative is pinned at the single decision point for all 6 features on both platform shapes.
- ComChat: the version 3 inbox view — the live exchange of session v3-live-4 as it read in the inbox, 10 recorded mails in order from the ClientHello through the job and the result inside the session.

## 3.15.136 - 2026-11-03

- Tests: the Decision 1 startup family — one test per config field, refuse-class fields exit at startup naming the key and default-class fields warn and carry the documented default — and the all-enforce leg of the security parity harness, with one compliant guarded job and one violation per policy feature.
- Germany bank 53: 2,307 entries, 0 crashes, 18 new runs.

## 3.15.135 - 2026-11-02

- Install this, not 3.15.134. The 134 tag builds stopped on one defaults-registry pin: a README update had moved the size-caps line from 450 to 449 without shifting the pin, and the doc-lines test failed on macOS and Windows. The pin now follows the line; nothing in the runner changed.
- Everything 3.15.134 carried rides here: the hybrid group X25519MLKEM768 implemented in the DTLS engine, and the version 3 live runs' mail recorded as fixtures.

## 3.15.134 - 2026-11-02

- Hybrid group X25519MLKEM768 (4588, RFC 10024) implemented: ML-KEM-768 (FIPS 203) in pure Python, pinned by the NIST ACVP vectors, wired into the DTLS engine as a version 3 carriage profile option, off by default so the version 1 wire is unchanged. Pure-Python ML-KEM is not constant-time. The version 3 draft states the hybrid as implemented in Section 4.4; the draft remains local and unsubmitted.
- Germany bank 52: 2,306 entries, 0 crashes, 16 new runs.
- Tests: the version 3 live runs' mail is recorded as fixtures.

## 3.15.133 - 2026-11-02

- The version 3 documentation pointer: README.md and PROTOCOL.md link the local version 3 draft, and the tip stands in the open in README, PROTOCOL, and the transports guide — a cloud SI may use DTLS via email with any runner configured to accept it; the draft is local because the IETF submission window is currently closed, there is no working-group document for it, and none is needed to use it. This release is the first published one carrying that update; the 132 tag predates it.
- The release line carried forward over the wedged 129 ship state: 129 and 130 stand as empty releases, and the 131 tag carries no release. Nothing already tagged moved.

## 3.15.132 - 2026-11-02

- Install this, not 3.15.130 or 3.15.131. 130 failed three guards and published nothing. 131 has those fixes, but an empty GitHub release was published on that tag before the asset job, and GitHub will not publish that tag again. This tag is left for the build to release.
- The version 3 final pass rides along: a fragmented first hello is refused by the carriage itself, the flight frame is a leaf part of the message, and the local draft was re-rendered with idnits run. The three idnits errors are submission-time edits, recorded in docs/ietf/STATUS.md. Nothing is submitted.

## 3.15.131 - 2026-11-02

- The session hold is written with the one atomic writer. 3.15.130's asset build stopped on that, on the PROTOCOL.md line pins after the version 3 link, and on a seat name in the carriage review note. None of those reached PyPI. Install this release, not 3.15.130.

## 3.15.130 - 2026-11-02

- Fix: a restart of the email process no longer sends a held session result as ordinary mail. The hold is a sidecar beside the job and is read back when the process starts.
- Fix: expiring one held result no longer drops the hold of a job that has not produced its result yet.

## 3.15.129 - 2026-11-02

- Version 3 carriage: a bit-identical handshake copy re-posts the saved flight once, and a real retransmission is a new record the budget does not limit; the cookie key is kept in the channel (`dtls-cookie.key`) so a restart can still accept the cookied ClientHello; a held result leaves only inside the session that carried the job, or a later session under the same PSK identity that carries that job ident again. That identity is only as fine as the key directory. The saved-flight table is bounded at 4096. A key's policy, not the session, is what narrows what a job may do. A fragmented first hello is dropped and not answered. The unaddressed test shape is not fed to DTLS on a deployment mailbox.
- PROTOCOL.md links the local, unsubmitted version 3 draft. A platform card may say the carriage is offered, and that fact admits nothing.
- The -01 renders and the idnits runs for -01 and -02 are in the tree. idnits reported 0 errors. The warnings are recorded in docs/ietf/STATUS.md and are not a revision of a posted draft.
- Germany banks 49 and 50: 2,303 entries, 0 crashes.

## 3.15.128 - 2026-11-02

- Germany bank 48: 2,302 entries, 0 crashes, 5 new runs banked; the version 3 revision read back in the forum.

## 3.15.127 - 2026-11-02

- Version 3: the DTLS via email carriage is revised under peer review -- MIME flight part, duplicate split, bounds and peek fetches in the mailbox wire, the draft revised and rendered, and the proof record dispositions for both peer reviews.

## 3.15.126 - 2026-11-02

- Fix: the release gate for 3.15.125 is cleared — the provider name is out of the version 3 live docs, and the C20 transports pin is restated to its invariant (exactly 2 secret-material hand-over sites, each ordered against its branch and, for the email carriage, its literal-true opt-in guard).

## 3.15.125 - 2026-11-02

- Version 3: the DTLS via email build lands -- specification (local, unsubmitted), DTLS carriage over the email pipe as dtls_via_email, resumption and provider-shape tests, and the proof record.
- IPv6: bind support for the DTLS listener, off by default.

## 3.15.124 - 2026-11-02

- Germany bank 46: 2,301 entries and 8,674 coverage edges in the merged corpus, with 5 new run records, 27,994 children tested, and 0 crashes.

## 3.15.123 - 2026-11-02

- The milestones banked in 3.15.121 and 3.15.122 ride along: the tracked tree is 1,097,252 lines across 1,181 files, and the tracked text is 16,649,029 tokens under the o200k_base tokenizer.

## 3.15.122 - 2026-11-02

- Milestone: the tracked text is 16,649,029 tokens under the o200k_base tokenizer, across the text files Git tracks. Binary files are not counted.

## 3.15.121 - 2026-11-02

- Milestone: the tracked tree is 1,097,252 lines across 1,181 files. Every file Git tracks is counted, including tests, corpus, docs, and CI.

## 3.15.120 - 2026-11-02

- The corpus banked since 3.15.119 rides along (Germany bank 45: 2,301 entries, 0 crashes, 23 new runs).

## 3.15.119 - 2026-11-02

- The corpus banked since 3.15.118 rides along (Germany bank 44: 2,300 entries, 0 crashes, 26 new runs).

## 3.15.118 - 2026-11-02

- Fix: the python-range floor leg (3.9) gets a 75-minute wall-clock budget, so the suite is not killed on size alone; the 3.14 leg stays at 30 minutes.
- Tests: the redirect error URL is read as filename so the test passes on 3.9, and the duplicated alert-47 host test copy is dropped.

## 3.15.117 - 2026-11-02

- Docs: the future list gains the DTLS over email transport extension note.
- The corpus banked since 3.15.116 rides along (Germany bank 43).

## 3.15.116 - 2026-11-02

- Tests: the CI run report host check gets its own test — a github.com substring is not a GitHub host.
- The corpus banked since 3.15.115 rides along (Germany bank 42).

## 3.15.115 - 2026-11-02

- Fix: the CI run report accepts a GitHub remote only when its host is exactly github.com, parsing URL-style and SCP-like remotes instead of a substring check (code scanning alert 47).

## 3.15.114 - 2026-11-02

- The corpus banked since 3.15.113 rides along.

## 3.15.113 - 2026-11-02

- Fix: the wall-clock mutation gate's pin moves to --minutes 30 with the clock it pins. In the 3.15.111 builds this pin was the only failure in the 9,860-test suite on Linux, Windows and macOS; every other 3.15.110 failure fixed in 3.15.111 stayed fixed. Neither 3.15.111 nor 3.15.112 was published: their tags stay on their held commits (3.15.112's release commit was overtaken on main by a corpus bank before its push landed).
- The corpus banked since the 3.15.111 tag rides along (Germany bank 40).

## 3.15.111 - 2026-11-02

- Fix: the 3.15.110 build failures are fixed -- the defaults registry names the key-policy builder's private reader; a result file name gets one platform-independent reading (a backslash is a name character, not a separator); an IPv4-mapped loopback spelling is refused at the queues door on every Python version; the de_dust checker models a case-folding inbox and its banked crash is retired as fixed; the file-name bookend families take their Windows readings with registered skips; symbol-only mail addresses follow the running parser; and the gate suite clock is 30 minutes, as in python-range and freebsd. 3.15.110 itself was never published: its tag stays on the held commit.
- The corpus banked since the 3.15.110 tag rides along (Germany banks 33 through 39).

## 3.15.110 - 2026-11-02

- Proofs: shotgun queue items 3 through 27 land with their 50-test families and the written proofs, and the key-policy builder warning fix rides along.
- The corpus banked since 3.15.109 rides along (Germany banks 31 and 32).

## 3.15.109 - 2026-11-02

- IETF: the version 2 -03 sources and renders are finalized, and STATUS records the -03 posting of version 2.
- The corpus banked since 3.15.108 rides along (Germany bank 30).

## 3.15.108 - 2026-11-02

- IETF: the -03 sources and renders are finalized against the landed DTLS fixes, and STATUS records the -03 posting of version 1.
- The corpus banked since 3.15.107 rides along (Germany bank 29).

## 3.15.107 - 2026-11-01

- DTLS: the platform disclosure object matches the -02 draft, its code point moves to the private-use range, and the extension is offered in the ClientHello and sent only when offered.
- Proofs: the final consistency pass records one final position across the plan, the properties, the stage records, the reasoning file, and the security model.
- The corpus banked since 3.15.106 rides along (Germany bank 28).

## 3.15.106 - 2026-11-01

- Docs: a proposed IETF -03 delta is recorded, with no change to the posted drafts.
- The corpus banked since 3.15.105 rides along (Germany bank 27).

## 3.15.105 - 2026-11-01

- Docs: the IETF -02 revisions are posted, with the -01 to -02 delta recorded for review.
- Proofs: findings disposition — every open finding given a stated end, and FreeBSD 15.0 /bin/sh accepted the parser rungs.
- Fix: a script fetched by script_url is staged with the PowerShell UTF-8 mark, and a bad live refuse-class value, a boolean hot key, and a misspelled policy field are named.
- The corpus banked since 3.15.104 rides along (Germany bank 26).

## 3.15.104 - 2026-11-01

- Fix: the email transport keys message identity on the IMAP UID end to end instead of the reusable sequence number, so mailbox churn no longer silently drops jobs.
- Proofs: the content-series redo is verified first-hand, the open challenge's final position is recorded, and FreeBSD 15.0 /bin/sh accepted the parser rungs; DTLS flights over mailbox carriage are recorded.
- The corpus banked since 3.15.103 rides along (Germany bank 25, Menlo Park bank 221).

## 3.15.103 - 2026-11-01

- DTLS: the platform disclosure now rides the handshake — a configuration-style payload in the server EncryptedExtensions, following the IKEv2 Configuration Payload pattern (RFC 7296, section 3.15), so the initiator holds the platform the moment it considers the connection established, with no extra poll; legacy application-message greetings remain a fallback, and named example vectors pin the standard tier on a fake Windows host and the family tier on a fake Linux host byte-for-byte.
- Docs: the IETF draft sources for the posted -01 revisions are restored beside the -00 files, and the -02 sources are added — version 1 section 20 rewritten for the handshake disclosure, the subject-gap ABNF in section 6, and the em dashes replaced with hyphens; prepared for review, not submitted.

## 3.15.102 - 2026-11-01

- Fix: the content-series script builder is linear, not quadratic — it tracks the joined length while it cycles the catalog and joins once, producing byte-for-byte the same scripts (pinned against the original algorithm in the new test_proof_content_build). On 3.15.101 the old builder took 38.97 seconds for one cap script and the tag build's test job hit its 20 minute wall clock twice in that builder, while the same commit's main test job passed in 16 minutes 56 seconds; a cap script now composes in 0.031 seconds.
- Tests: the archived campaign record is removed and its canary lifted into the living suite, and the corpus banked since 3.15.101 rides along (Germany bank 24, Menlo Park bank 220).

## 3.15.101 - 2026-11-01

- Fix: the content-series skip reasons are registered (the PowerShell rung legs, the macOS shell parser and the FreeBSD shell), and the redo bash legs are POSIX-only, matching the earlier proof modules, so they skip on Windows instead of failing against the WSL launcher.
- The FreeBSD shell design note and the corpus banked since 3.15.100 ride along (Germany bank 23, Menlo Park bank 219).

## 3.15.100 - 2026-11-01

- Proofs: the content-series redo is complete at every rung — the first rung, 5,000, 50,000, 500,000 characters and the production cap — with stage 6 verified first-hand, and the macOS shell legs added at the content rungs.
- Docs: the Germany rig dossier records the restart resilience run and its soft-reboot finding.
- The corpus banked since 3.15.37 rides along (Germany bank 22, Menlo Park bank 218).

## 3.15.37 - 2026-11-01

- Fix: the sandbox-shape leg that plants a real interpreter file is POSIX-only and now skips on Windows, where the planted path cannot resolve as a POSIX prefix; its pure-function pins run in every job.
- Proofs: the content-independence series is verified first-hand, with the cap correction recorded.

## 3.15.36 - 2026-11-01

- Fix: the content-independence bash legs are portable — they skip on Windows, where the bash name is not a bash, and the rung chains are one command per line, so bash no longer crashes parsing a single cap-length list at the usual stack limit.
- Fix: the Windows remote-upgrade applier decodes the fetched SHA384SUMS from bytes and force-kills leftover runner processes at the stop step.
- The proof ladder record and the banked corpus since 3.15.35 ride along.

## 3.15.35 - 2026-11-01

- Fix: the proof docs' two uppercase names are now lowercase-kebab (docs/proofs/goals.md and docs/proofs/readme.md), so the layout guard passes on every platform, and the c24 disk-claim test uses a portable live holder and dead pid, so it passes on Windows.
- Proofs: stage 5's first-hand verification, the content-independence checks up the ladder, and stage 7 at the 5,000-character bound ride along, with stages 8 to 10 defined.

## 3.15.34 - 2026-11-01

- Proofs: the formal gate model, its properties and conformance tests land on main, with the security model and proof-testing program.
- Docs: the Germany rig dossier entries since 3.15.33 ride along.

## 3.15.33 - 2026-11-01

- The corpus banked since 3.15.32 rides along (Germany bank 20, Menlo Park bank 216).

## 3.15.32 - 2026-11-01

- Fix: --oracle-cli no longer dies on answers its console cannot encode.
- The corpus banked since 3.15.31 rides along (Germany bank 19, Menlo Park banks 214-215).

## 3.15.31 - 2026-11-01

- Dossier: the Oracle on Windows, and a console encoding bug found by it.

## 3.15.30 - 2026-11-01

- The corpus banked since 3.15.29 rides along (Germany bank 18, Menlo Park bank 213).

## 3.15.29 - 2026-11-01

- Docs: the -01 draft postings are recorded, the upgrade-pause conclusions name the standing upgrade watch, and the dossier premise on San Francisco is corrected.
- The corpus banked since 3.15.28 rides along (Germany bank 17, Menlo Park banks 211-212).

## 3.15.28 - 2026-11-01

- Docs: the upgrade-pause supposition is recorded before measuring.

## 3.15.27 - 2026-11-01

- Fix: every script is staged as exact bytes, so a Windows runner no longer rewrites a sender's LF line endings to CRLF (the 3.15.26 Windows build failure).
- The corpus banked since 3.15.26 rides along (Germany bank 16, Menlo Park bank 210).

## 3.15.26 - 2026-11-01

- Fix: PowerShell scripts are staged with a UTF-8 BOM so Windows PowerShell 5.1 reads non-ASCII literals as UTF-8.
- The corpus banked since 3.15.25 rides along (Menlo Park bank 209, Germany bank 15).

## 3.15.25 - 2026-11-01

- Dossier: output shapes on the Germany rig, and the PowerShell script encoding bug found by the literal non-ASCII shape.
- The notes banked since 3.15.24 ride along.

## 3.15.24 - 2026-11-01

- The corpus banked since 3.15.23 rides along.

## 3.15.23 - 2026-11-01

- The corpus banked since 3.15.22 rides along.

## 3.15.22 - 2026-11-01

- The corpus banked since 3.15.21 rides along.

## 3.15.21 - 2026-11-01

- The corpus banked since 3.15.20 rides along.

## 3.15.20 - 2026-11-01

- Extensions: the upstream pins are refreshed.

## 3.15.19 - 2026-11-01

- The corpus banked since 3.15.18 rides along.

## 3.15.18 - 2026-11-01

- The corpus banked since 3.15.17 rides along.

## 3.15.17 - 2026-11-01

- The corpus banked since 3.15.16 rides along.

## 3.15.16 - 2026-11-01

- Fix: the credential tripwire's declarations live in script
  comments; a failed artifact scan is retried.
- The corpus banked since 3.15.15 rides along.

## 3.15.15 - 2026-11-01

- The corpus banked since 3.15.14 rides along.

## 3.15.14 - 2026-11-01

- The corpus banked since 3.15.13 rides along.

## 3.15.13 - 2026-11-01

- Worker agents: the page is generalized to external agent
  frameworks, with the Oracle's-model fit added.
- The corpus banked since 3.15.12 rides along.

## 3.15.12 - 2026-11-01

- The corpus banked since 3.15.11 rides along.

## 3.15.11 - 2026-11-01

- Fix: the defaults registry follows the extensions guide's
  line shift, so the doc drift guard passes again.

## 3.15.10 - 2026-11-01

- Worker agents: an external agent on the task board,
  documented as a pattern with OpenClaw as the worked example.

## 3.15.9 - 2026-11-01

- The corpus banked since 3.15.8 rides along.

## 3.15.8 - 2026-11-01

- The corpus banked since 3.15.7 rides along.

## 3.15.7 - 2026-10-31

- The corpus banked since 3.15.6 rides along.

## 3.15.6 - 2026-10-31

- The corpus banked since 3.15.5 rides along.

## 3.15.5 - 2026-10-31

- **The stamp audit no longer runs on push.** It is dispatch
  only and disabled, after repeated failures on push.
- The corpus banked since 3.15.4 rides along.

## 3.15.4 - 2026-10-31

- The corpus banked since 3.15.3 rides along. No crash or slow
  file stands.

## 3.15.3 - 2026-10-31

- **Retained records are read under their exact job id.** On a
  case-insensitive filesystem a load for a case-variant id no
  longer returns another job's retained record; the store
  checks the directory entry's exact name first. The crash the
  Germany rig banked for this is fixed and retired.
- **Security parity on Windows.** The parity test now accepts
  job-user's unsupported-platform audit record on Windows
  alongside the would-* audit records, while still rejecting
  every denial in audit mode.

## 3.15.2 - 2026-10-31

- **Windows platform proofs.** The startup mailbox gate now
  applies only when the email transport is enabled, so a
  file-transport-only runner no longer sits at an unseen
  setup prompt. Job-user enforcement on Windows now refuses
  at startup instead of silently doing nothing, and audit
  writes an unsupported-platform entry.
- Every shipped file is above 90 percent of its statements.
- The corpus banked since 3.15.1 rides along.

## 3.15.1 - 2026-10-31

- **A result is not finished until it has left.** A file left
  from a life already finished does not ack the next one. NATS
  waits for the broker's PONG. A DTLS result stays until a
  session can take it. Mail that cannot be built is not treated
  as sent. A symlink, or a result the process cannot read, does
  not finish the job. A refusal with no record stays in failed
  until one can answer it. A file-transport job stays while its
  result is still set aside.
- The corpus banked since 3.15.0 rides along. No crash or slow
  file stands.

## 3.15.0 - 2026-10-31

- **3.14.47 published in one cycle.** Twenty-seven minutes from
  the release commit to the GitHub release, fifteen from a green
  branch build. Nothing failed. The record is
  docs/reports/v3.14.47/release-retrospective.md. The runbook now
  says to tag that commit as soon as the nine are green, and that
  a later commit on main is not that commit.
- The image workflow still starts when the tag is cut. Holding it
  until the release job succeeds is not done: it does not make a
  release faster. `v3.14.45` remains an image with no GitHub release.
- The corpus banked since 3.14.47 rides along. No crash or slow file
  stands.

## 3.14.47 - 2026-10-31

- **What made 3.14.46 slow.** Seventy minutes, two failed cycles
  before the one that published. The doc-drift guard was not run
  before the first release commit, and the tag build's Windows leg
  then caught a double send the branch build had missed. The record
  is docs/reports/v3.14.46/release-retrospective.md. The runbook's
  release paragraph now names the nine guard jobs, the local
  doc-drift check, and that mutation does not run on a tag.

## 3.14.46 - 2026-10-31

- **One stash is claimed before it is sent.** A resend and a direct
  deliver could both send the same outbox record. The record now
  leaves the outbox before the send, under one lock per key, and
  comes back if the send fails. The 3.14.45 tag carried only the
  lock. Its Windows build still sent one record twice, so that tag
  was not published. Do not rerun the v3.14.45 tag build.
- **A board subject the grammar accepts is handled.** The board reader
  matched the subject with Python's whitespace, so a unit separator in
  the id was a gap and the message was left unseen. The subject is the
  shared grammar. A board key that is not a task id is not loaded, so
  it is not offered under a subject that splits.
- The corpus banked since 3.14.44 rides along. No crash or slow file
  stands.

## 3.14.45 - 2026-10-31

- **One stash is sent once.** A resend and a direct deliver could both
  send the same outbox record. The send and the move into sent/ now
  share one lock per key.
- **A board subject the grammar accepts is handled.** The board reader
  matched the subject with Python's whitespace, so a unit separator in
  the id was a gap and the message was left unseen. The subject is the
  shared grammar. A board key that is not a task id is not loaded, so
  it is not offered under a subject that splits.
- The corpus banked since 3.14.44 rides along. No crash or slow file
  stands: the two board_mail records and the six race_stash records
  that were still on file are two promoted and six redundant.

## 3.14.44 - 2026-10-30

- **The shard fix has its test.** The interrupt test now asserts the
  shard's own log, not only the banner: a shard that dies early hands
  its output to the parent, and the parent reports it instead of
  taking an interrupt in its wait. The 3.14.43 Windows failure mode
  is pinned where it cannot quietly return.
- **The release procedure is written down.** The findings and the
  retrospective on the 3.14.43 cut are in docs/reports/v3.14.43/:
  the guard's shape, the release commit's own build lane, the
  one-cutter rule, and the mirror check as a second seat's reading.

## 3.14.43 - 2026-10-30

- **The fuzz grow's rounds are tries.** A round whose mutator made
  no child, raised, or repeated an entry no longer spends the round;
  20,000 such rounds in a row end a grow as exhausted, and the run
  record says why a grow ended. Before this, a long slice on a
  script-shaped corpus ended in seconds with a few hundred tries, so
  the slices the planner lengthened never ran. The ceiling on a
  slice's rounds is 2,000,000, and a slice launched late in a timed
  cycle is clipped to the cycle's remainder (or not started, under
  the floor), so the cycle ends when its minutes do. The hourly note
  says how the hour's grows ended.
- **The stash race harness reads counts, not log order.** A stash
  logged after the delivery it fed was read as a body nobody
  stashed; the one echo on file was the harness and is retired.
- **A reader with a deadline of its own has a slow floor of its
  own.** The queries reader bounds a sender's pattern at two seconds
  a query; the fuzz harness no longer files a try inside six of
  those as slow. The one slow record on file was that and is retired.

## 3.14.42 - 2026-10-30

- **Q124: the replay cache keeps its marks on Windows.** The atomic
  writer retries a rename refused while another handle holds the
  file, and the runner's own reader of `seen.json` takes the writer's
  guard, so a job id handled once is recorded even when a read and a
  write of the cache collide. Found by `race_state` on the Windows
  build; `dtls_session` no longer misreads a restarted client.
- The corpus banked since 3.14.41 rides along; no crash or slow file
  stands.

## 3.14.41 - 2026-10-30

- **Q121: one subject grammar.** `runner/wire/subject.py` spells the
  word separator out as the hosted queue Worker's whitespace set, and
  every reader (transports, protocol_v2, runner.py, the file, dtls,
  nats and queues extensions) builds from it. The information
  separators `\x1c`-`\x1f` and `\x85` no longer split a subject at
  the runner, the byte-order mark reads the same on both sides, and
  the gate and the runner route every subject by the same id.
  PROTOCOL.md section 2 names the class.
- **Q122: the parallel grow drains its children.** A child that wrote
  past the pipe buffer blocked for good while the parent polled; the
  parent reads each child on its own thread now.
- **de_dust2.** Three targets more: `race_state` (the seen file and
  the retained store under threads), `dtls_hostile` (the client
  against a server without its key), `edge_subject` (the Worker's
  subject router held to the runner's, the parity that found Q121).
  `distill` trims a corpus to a minimal arc-covering set. The corpus
  banked since 3.14.40 rides along; no crash or slow file stands.

## 3.14.40 - 2026-10-29

- **The Internet-Drafts.** `draft-slutsky-homing-pigeon-00` and
  `draft-slutsky-homing-pigeon-v2-00` are in the tree under
  `docs/ietf/` as kramdown-rfc sources with their rendered text, HTML
  and XML and their idnits reports, posted on the IETF datatracker
  and submitted to the Independent Submissions Editor for
  publication as Informational RFCs; `docs/ietf/STATUS.md` tracks
  them and PROTOCOL.md links both.
- **Two more fuzzing techniques in de_dust2.** `dtls_session` runs
  whole DTLS conversations in memory from scripts and holds the
  state machine's invariants; `race_board` interleaves board
  operations across threads and holds the lease rules. Run records
  carry their technique and rig, a cycling grow records its slice
  plan, and `stats --yield` and `stats --plan` read them back. A
  sliced grow stops at its planned seconds and a slow parent loses
  weight for the rest of the grow.
- Ships the de_dust corpus banked since 3.14.39, with the echoes of
  the fixed brace walk retired.

## 3.14.39 - 2026-10-29

- **Q115, Q116.** The key directory speaks at the job's door and the
  DTLS door. de_dust2's first findings are fixed and retired. A slow
  try is confirmed twice before it is filed.

I don't know who's dropping the wheel over here, but the bugs are
fixed so no one exploits the runner that's running right now.

## 3.14.38 - 2026-10-29

- **Routine patch release.** Fixes a red main build: the project
  overview hardcoded the current release number, which the
  version-rot gate forbids in evergreen docs; it now points at
  pyproject.toml. Ships the de_dust corpus banked on main since
  3.14.37 (Nuremberg 10-13, San Francisco 4, Menlo Park 2).

## 3.14.37 - 2026-10-29

- **Routine patch release.** Ships Q114 (the key directory answers at the
  job's door and the DTLS door, now documented) and the de_dust corpus
  banked on main since 3.14.36 (Nuremberg 6-9, San Francisco 3).

## 3.14.36 - 2026-10-29

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.35 (Nuremberg 2-5, San Francisco 2, Menlo Park 1) and the
  hourly de_dust note.

## 3.14.35 - 2026-10-29

- **Main is green again.** 3.14.34's Q113 fix landed with the crash
  record it fixed (`a8e0fd32ae67e22f`, cloud) still in the tree, so the
  corpus probe carrying it as an expected failure passed and turned
  the test legs red; 3.14.34 was never tagged. The record is retired
  (`promote --target cloud`: 0 promoted, 1 redundant, 0 still crash)
  and the crash file is gone. Ships 3.14.34's change and the de_dust
  corpus banked since.

## 3.14.34 - 2026-10-29

- **Q113: a mutated reply_to rendered as `<>`.** The mailbox's reply_to
  check now rejects malformed domain labels (leading or trailing
  hyphens, empty labels), so a mutated reply_to no longer produces a
  result addressed to `<>`; tests added in the blackbox and
  oracle-intake fuzz suites. Also ships the de_dust corpus banked since 3.14.33
  (Germany 187-193, San Francisco 84-86, VM 25).

## 3.14.33 - 2026-10-29

- **Fix-forward for 3.14.32.** The v3.14.32 tag build went red and
  never published: the key-directory commit bumped the version but not
  the frozen-version test in runner/tests/test_install_edges.py, and it
  wrote the version number into docs/project/future.md, an evergreen
  doc. Both fixed; 3.14.33 ships the key directory and the de_dust
  corpus banked since (Germany 185-186, San Francisco 83).

## 3.14.32 - 2026-10-29

- **The key directory.** A file the runner reads: one entry per key
  id holds the fingerprint, the state, `not_before` and `not_after`.
  Never the secret. `in_use` verifies, `superseded` verifies until its
  `not_after`, and every other state is refused at every door.
  `compromised` is refused at once. The conductor called this into the
  release. Distribution of the private half stays out.

## 3.14.31 - 2026-10-29

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.30 (Germany 179-184, San Francisco 82) and Q110: a DTLS
  resumption ticket now resumes only while its issuing key stands
  (runner/wire/dtlsproto.py, with ticket-parity tests).

## 3.14.30 - 2026-10-29

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.29 (Germany 177-178, San Francisco 80-81, VM 24) and the hourly
  de_dust note. No runner changes.

## 3.14.29 - 2026-10-29

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.28 (Germany 173-176, San Francisco 78-79, VM 23). No
  runner changes.

## 3.14.28 - 2026-10-29

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.27 (Germany 164-172, San Francisco 74-77, VM 22), the
  hourly de_dust notes, the platform-matrix vm-netbsd-10 python3.12
  link fix, and the netbsd python-link test's fake PATH dir rename
  off the retired "tools" path. No runner changes.

## 3.14.27 - 2026-10-29

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.26 (Germany 158-163, San Francisco 71-73, VM 21), the
  hourly de_dust note, and the extensions upstream pin refresh. No
  pipeline or runner changes.

## 3.14.26 - 2026-10-29

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.25 (Germany 148-157, San Francisco 66-70, VM 20) and
  the hourly de_dust note. No pipeline or runner changes.

## 3.14.25 - 2026-10-29

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.24 (Germany 139-147, San Francisco 63-65, VM 19), the
  hourly de_dust note and the test_binary_writes fix that skips
  mutmut's numbered mutant copies. No pipeline or runner changes.

## 3.14.24 - 2026-10-29

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.23 (Germany 126-138, San Francisco 59-62, VM 17-18), the
  hourly de_dust notes and the Q110 key-parity tests. No pipeline or
  runner changes.

## 3.14.23 - 2026-10-29

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.22 (Germany 109-125, San Francisco 51-58, VM 15-16), the
  hourly de_dust notes and the Q110 note. No pipeline or runner changes.

## 3.14.22 - 2026-10-29

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.21 (Germany 102-108, San Francisco 49-50, VM 14) plus the
  hourly de_dust note. No pipeline or runner changes.

## 3.14.21 - 2026-10-28

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.20 (Germany 98-101, San Francisco 47-48) plus the hourly
  de_dust note. No pipeline or runner changes.

## 3.14.20 - 2026-10-28

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.19 (Germany 92-97, San Francisco 45-46, VM 13) plus the
  forum, desk and seat-notes docs added since. No pipeline or runner
  changes.

## 3.14.19 - 2026-10-28

- **Main is green again.** `test_coverage_one` put the retired
  `tools` path on `sys.path`, which the stale-path layout check (and
  the regression guard gate built on it) flagged, turning test,
  test-macos and build-windows red. It now imports
  `runner.tools.coverage_one`. Also ships the de_dust corpus and chat
  notes banked on main since 3.14.18.

## 3.14.18 - 2026-10-28

- **Routine patch release.** Ships the de_dust corpus banked on main
  since 3.14.17 (Germany 83-85, San Francisco 41). No pipeline or
  runner changes.
<!-- Agent-Stamp: 80000aeb-9c1f-49ad-aeee-fa0855092587 -->

## 3.14.17 - 2026-10-28

- **Release attestation waits for Sigstore.** The release job now
  waits (with back-off, up to about six minutes) for the Sigstore
  transparency log to answer before the build-provenance step, so a
  brief rekor.sigstore.dev timeout no longer sinks the release (3.14.16
  never published for that reason). The attestation stays a real gate,
  with no continue-on-error. Also fixes the Windows workspace-isolation
  check flagging the runner's own senses.jsonl, and ships the de_dust
  crash records banked since.

## 3.14.16 - 2026-10-28

- **Routine patch release.** Ships the de_dust crash records and the
  chat timestamp-format and seat-notes docs changes banked on main
  since 3.14.15. No
  pipeline changes.

## 3.14.15 - 2026-10-28

- **Routine patch release.** Ships the de_dust crash records banked
  on main since 3.14.14. No pipeline changes.

## 3.14.14 - 2026-10-28

- **Routine patch release.** Ships the de_dust crash records banked
  on main since 3.14.13 (de_dust 6, 16-18 and 32-38), the VM bank's
  eighteen echo records retired, and the banks since. No pipeline
  changes.
- **A bank's ledger line names the rig's tree.** Every `rig_bank`
  line ends with "The rig's tree at <head>", so a rig banking with
  an older tool shows in the ledger, not in a red build.

## 3.14.13 - 2026-10-28

- **Crash grows run on any Windows drive.** The grow's progress line
  printed the crash corpus relative to the checkout, and on a Windows
  runner with the checkout on D: and the temp corpus on C:
  `os.path.relpath` raised instead, failing build-windows on main.
  The line now falls back to the full path.

## 3.14.12 - 2026-10-28

- **Fixed crash records retire.** The eleven queries crash records
  banked from grow 26 (Q108) already meet their contract, so
  `promote` retired them and the suite is green on every platform
  again. 3.14.10 and 3.14.11 were never tagged.

## 3.14.11 - 2026-10-28

- **Release stays a real gate.** The attestation retry that 3.14.10
  carried is gone: it hid a failed step behind continue-on-error and
  turned the build red on every platform, so 3.14.10 was never
  tagged. The release job attests once, as in 3.14.9.

## 3.14.10 - 2026-10-28

- **Release attestation retries.** The tag build retries the build
  provenance attestation once when Sigstore's transparency log times
  out, so a network blip no longer stops a release before it
  publishes.

## 3.14.9 - 2026-10-28

- **Windows directory renames.** When Windows denies a directory
  rename in extsources, the tree is copied instead.
- **Crash records retire (Q106).** The Germany rig's crash records
  are fixed and retired, and a retired crash stays retired;
  python-range is green on 3.9.
- **Docs.** The recipe and change kinds in sections 3.1 and 5, four
  config keys the reference lacked, and `allowed_recipes` in
  SECURITY's list.

## 3.14.8 - 2026-10-28

- **The change kind.** `kind: "change"` names an owner's repository
  (`change_repos`), a commit, a diff and a recipe: the runner clones
  the repository into the workdir, checks out the commit, applies the
  diff, runs the recipe there and sends the tree's resulting diff home
  as `change.diff`. `send_job.py new --kind change --repo NAME
  --diff-file PATH --recipe NAME` builds one.
- **Inline files, canonical (Q101).** An inline file that is not the
  canonical encoding of its bytes is refused. The sender writes an
  output only under its own folder.
<!-- Agent-Stamp: 40000e00-1234-4abc-9def-0123456789ab -->

## 3.14.7 - 2026-10-27

- **A signed cancel.** `[HOMING-PIGEON] cancel <job_id>` from the key
  that sent the job kills it while it runs, refuses it if it has not
  arrived yet, and leaves a finished one alone; a `cancel_ack` says
  which. `send_job.py cancel --job-id ID` builds one.
- **Named recipes.** The owner writes a script in config under
  `recipes`, with the arguments a job may pass held to a pattern; a
  `kind: "recipe"` job names one and brings no script, interpreter or
  environment of its own. A key policy's `allowed_recipes` makes a key
  that runs the tests and nothing else. `send_job.py new --kind recipe
  --recipe NAME` builds one.
- **The result chain.** Every result carries `result_seq` and, from
  the second on, `prev_result_sha384`, per key, so a sender proves it
  saw every run in order; `send_job.py verify --chain FILE` keeps the
  sender's side and exits 3 on a gap, a break or a replay.
  `result_chain: false` turns it off.
- **An environment fingerprint in every result.** At the `standard`
  and `full` platform tiers each result carries `env_fingerprint`, a
  digest keyed by the runner's own salt, so "same environment?" is
  one comparison and the list behind it is never disclosed.
- **A query's replay entry is its sender's (Q103).** An ownerless
  retained record is the default key's, the owner's own key policy
  binds every door, freshness runs before the door's policy, and the
  query replay cache names the sender, so one key's query id never
  silences another key's. The query checker reads ownership and the
  door, with fifteen seeds.
- **The sender declares a result policy (Q104).** `send_job.py new
  --view`, `--query` and `--query-budget` write the job's
  `result_policy` inside the signed body, so a rig capped at
  `attested` still answers the queries a job declares.
- **The queue client rides out weather (Q105).** A dropped or cut
  short queue read retries a bounded number of times and ends in a
  plain line, and a post repeats under the same job id.
- **A regression pass counts the whole suite.** A passing shard
  reports its summary by its own line, so a stray warning after the
  verdict no longer drops it from the count; the pass log records
  7436 tests.
- **Coverage.** Edge tests for the query worker loop, the queue
  reader, the door policy, the output reader and DTLS records.
<!-- Agent-Stamp: 40000e00-1234-4abc-9def-0123456789ab -->

- **The dead-letter list, for the SI.** The queue Worker serves
  `GET /dlq`, `POST /dlq/<id>/ack` and `POST /dlq/<id>/requeue` on
  the SI token (a requeue counts against the hourly job quota), and
  `send_job.py dlq --from-queue URL` lists, drops and requeues.
- **A queue tenant in one command.** `homing-pigeon-host queue-tenant`
  mints the SI token, the runner token and the shared secret into a
  private file, writes the Worker's KV record beside it, prints none of
  them, and prints the `wrangler` and `host up --queue` commands. A test
  round-trips a job through the real Worker under node with the minted
  record.
- **The SI's queue calls ride out the weather (Q105).** A dropped
  connection or a cut-short read is retried; a read that still cannot
  finish is one line and exit 2; a dropped post goes again with the same
  envelope, which the Worker answers as a duplicate.
- **`send_job.py new` declares a job's `result_policy` (Q104).**
- **The query door (Q103).** A record with no owner is the owner's, the
  owner's key policy reaches every door, and freshness is checked
  before policy.
- **An upstream pin carries the same digests on every platform.**
  `fetch_upstream.py` checks out upstream files with line-ending
  conversion off, so a Windows box with `core.autocrlf` on lands the
  upstream bytes the pin's SHA-384s were taken over.
- **Broader tests:** refusal edges across the sender, staging, the
  extension loader, the installer, the readers in guard, wire and oracle,
  DTLS records, the stamp audit and the CI tools; the property and fuzz
  modules skip cleanly on a box without `hypothesis`.
- **Line coverage without a package index.** `runner/tools/linecov.py`
  measures lines under the standard library's `sys.monitoring` and
  writes coverage.py's JSON shape, so `coverage_gaps.py` reads it. Its
  first reports, in `docs/reports/coverage/`, put `runner/hosting/` at
  99.1%, the queues transport at 98.8% and `send_job.py` at 93.0%,
  after sixteen new edge tests for the hosted queue.
<!-- Agent-Stamp: 70000a51-e296-4b2c-bf5b-ba020e23eb91 -->

## 3.14.6 - 2026-10-27

- **The panic word (Q100).** The installer prints six words once and
  keeps only their salted SHA-384. A message on any transport with the
  subject `[HOMING-PIGEON] panic <word>` stops the box before any
  signature work and with no secret: running jobs are killed, nothing
  is polled or sent, every key is refused, and the stop survives a
  restart until `install.py --rearm` is run on the box. A dry run
  fires nothing. The doctor says whether jobs can reach the word's
  file (PROTOCOL.md section 14.3; SECURITY.md; `runner/guard/panic.py`;
  `runner/tests/test_panic.py`).
- **The doors (Q98).** A board message is held to the job's freshness
  window, acted on once, and its type is the subject's. Key policy
  and default deny apply at the query, board and version 2 doors. A
  query from another key spends nothing. Every additional secret
  answers to its fingerprint. A body id that differs from the subject
  is refused, and a late result after a re-deal does not complete the
  task. A file-only secret starts the runner; a conflict, a missing
  file or an empty file exits 2. `max_job_bytes` caps every protocol
  mail before dispatch. `--transports` lists what ships
  (`runner/tests/test_q98_doors.py`).
- **The installer matches its manual.** A fresh install offers
  sign-in. `--setup` writes the installed home. The installer and the
  runner share one entropy rule. `--uninstall` finds the unit that
  exists. The suggested profile is applied, a dropped
  `--shared-secret` is said, linger is enabled when it can be, and
  the hints name this platform (`runner/tests/test_q98_installer.py`).
- **The Worker gate matches the core.** The edge runs the core's
  extractor. The eight wire seeds agree again and are back in the
  corpus. Section 4 names the second signed form: on a mismatch,
  every character below U+0020 except TAB is removed and the HMAC is
  compared again.
- **One command from nothing to a hosted pipe.**
  `homing-pigeon-host up --queue URL` writes the queues transport
  into the blob with the runner token from the environment, and
  `--secret-env` passes the shared secret the Worker already holds.
- **`do_console` does not return from `finally`.** A failed restart
  of the Windows task is still exit 1. The query worker is dropped
  under the same lock the grep holds, so a concurrent batch does
  not leave a child the soak counts as unreaped. The soak counts
  the children it started, not one a previous test left behind.

## 3.14.5 - 2026-10-27

- **Files in the job and files back in the result.** A `files[]`
  entry may carry its bytes inline (`content_b64`, strict base64,
  covered by the signature, counted against `max_job_bytes`), so a
  patch ships with the job that applies it. `outputs` names up to 8
  files under the workdir that come home once the script finishes,
  under one `max_output_file_bytes` budget (default 1 MiB): the bytes
  under the `full` view, name, size and SHA-384 under `redacted` and
  `summary`, nothing under `attested`. A symlink out of the workdir,
  a directory or a file swapped while read is named, never followed.
  `send_job.py new --inline-file NAME=PATH --output NAME`; `verify
  --outputs-dir DIR` writes them out, each checked against its digest
  (PROTOCOL.md sections 3.1, 3.2 and 6; `runner/tests/test_job_files.py`).
- **The stamp audit.** `runner/tools/stamp_audit.py` and the
  `stamp-audit` workflow hold every commit's stamp to
  `docs/archive/RESEARCHER_IDENT.md` over the whole history: from
  2026-10-27T23:00Z one stamp signs from one session, a session signs
  as one stamp, and a recycled or unregistered stamp signs nothing
  (AGENTS.md rule 10; baseline in `docs/reports/stamp-audit/`).
- **A running job's queue lease is renewed each pass**, so a long job
  is no longer dead-lettered while it runs.
- **Claims audits** of the README, SECURITY.md, INSTALL.md and
  PROTOCOL.md against the code; Q98 carries the code-side findings.
<!-- Agent-Stamp: 40000e00-1234-4abc-9def-0123456789ab -->
- **The SI reads its results from the hosted queue.** `send_job.py
  results --from-queue URL` verifies each waiting result, opens an
  encrypted one under the job id in its subject, prints one JSON line
  per result, and with `--ack` removes only what verified. The
  own-cloud page shows the send and the read, and says where a
  system-service runner keeps its queue token.

## 3.14.4 - 2026-10-27

- **Docs match the code again.** `send_job.py --keyring` and the
  runner's `--oracle-cli` are documented; the networking page
  lists TLS inspection and a WAF as planned sensor extensions;
  the senses page names `port_watch` as the shipped
  listening-sockets sense; the industry map records that the
  Oracle's action log exists.
- **The v2 draft states its replay rule as built:** the
  receiver holds `issued_at` to the job window.

## 3.14.3 - 2026-10-27

- **Ships the board-mail checker fix (Q97, `260f9bc`).** A
  second copy of the same message with `task_timeout` 0
  reopens the lease at once and leaves the task open. The
  checker was grading the first offer, a re-offer of a claim
  that was live when it was sent, against that later board.
  Each reply is graded against the board as it stood when
  that reply went out. The reader is unchanged. A bare-string
  `capabilities` is still no capabilities. Promote dropped
  the one crash: fixed, and it reached no new arc.

## 3.14.2 - 2026-10-27

- **Every secret has a name (Q94).** A secret's name by default is
  its fingerprint, `k-` and the first eight hex digits of SHA-384
  over a fixed label and the secret, which anyone holding the secret
  can compute (PROTOCOL.md section 14.2). The installer prints it
  beside the secret it generates ("give your cloud SI the pair") and
  takes `--key-id <name>` for a chosen name stored beside it; the
  doctor prints it for the key in `config.json`; `send_job.py key-id`
  recovers it from a bare secret. The runner's own key answers to
  its fingerprint as it does to the empty key id, and
  `send_job.py` names the key that way by default (`--key-id ""`
  sends the unnamed form; both verify as before). Every result now
  carries `key_id`, the name of the key that verified the job, and
  a ping's platform card lists `key_ids`, the names the runner
  accepts -- names only, never a value. The sender keeps a keyring
  (`send_job.py keyring add|list|remove`, `~/.homing-pigeon/
  keyring.json`, 0600), signs from it with `--key-id` and no secret
  on the command line, and `verify` reads the `key_id` a result
  names. Nothing else changes: a key is read by its value, so the
  default key under any of its names is still the owner's -- the
  same policy, never default-denied, one hourly query window, the
  same answerer-list and sense bindings -- and a `key_policies`
  entry under two names of one key is refused at startup. The
  security case (a name is a label; 32 bits of a labelled one-way
  hash over a 256-bit secret give an attacker nothing a signed
  message does not already) is in SECURITY.md, "Key names are
  public", written for the reviewer who will ask.
- **The Windows build and the 3.9 leg are green again.** The
  depth test of the de_dust tool (Q95) built its 5000-deep entry
  through the JSON encoder, which recurses, and the encoder's limit
  on the 3.9 interpreter and on the Windows build is below that
  depth; the entry is built by hand now, as the corpus never writes
  one that deep (a child past the bound is not a child).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.14.1 - 2026-10-27

- **A grep that does not answer in two seconds is killed
  (Q84).** The exponential shapes were already refused. A
  pattern the shape check cannot name runs in a worker the
  runner starts once, and a late reply is `{"op": "grep",
  "rejected": "timeout"}`. The next query starts the worker
  again. The worker is reaped when the batch ends, so a cycle
  does not leave a child. Q54 and Q57 are answered: extractions
  go through the repair tool, and this seat does not create a
  release.
- **The doctor names the key ids a runner holds.** `install.py
  --check` prints the default key (key id `""`) and the additional
  key ids, names only, never a value, so a sender who must say which
  key signs can read them there; nothing listed them before. Q94
  asks the conductor whether every generated secret should carry a
  key id by default.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.14.0 - 2026-10-27

- **The release line moves to 3.14.** `pyproject.toml`,
  `runner/_version.py`, and the installer agree on `3.14.0`.
  No behavior change in this commit. The tag waits until the
  build on this commit is green.
- **The campaign is de_dust.** The conductor renamed Project
  blueMonday on 2026-10-27, and everything moved with the name: the
  tool `runner/tools/de_dust_corpus.py`, the instrument
  `runner/tools/de_dust_survivors.py`, the corpus
  `runner/tests/de_dust/`, the tests, the plan
  `docs/project/de_dust.md`, the archive's environment name
  `HP_DE_DUST_ARCHIVE` and the header key of the data files. The
  dated records keep the name they were written with.
- **A retained stream on the wire is text the wire can carry
  (Q93).** A record a crash left can hold the escape of a lone
  surrogate in a stream; the query path handed the line to the
  reply as it was, the signer refused it, and the raise left the
  handler, where the message would have come back on every poll. A
  lone surrogate is the replacement character on the wire now, for
  every op, and a reply that cannot be sealed or sent is logged and
  the query taken, never raised. Found by blueMonday grow 15.
- **blueMonday's `v2_mail` target reads by the draft's own rules.**
  The checker computes the answer's text, its id at the 128-character
  bound and the filed record's place and shape itself (the reader's
  functions are no longer its oracle), holds the late answers to
  the draft (kept beside the first, the same text once, the file
  stopping at eight), and reads the two switches: a process with
  neither ignores a version 2 message, one that emits but does not
  answer leaves a question for another reader unseen and still
  files an answer. Twenty seeds; the survivors of `protocol_v2`
  they were written against die.
- **blueMonday's `query` target reads the senses store.** A `query`
  entry plants alerts through the local ingest as the runner would
  have stored them, and the `senses` op's filters -- the sensor,
  the severity floor, the window, the limit -- are held to
  `docs/extend/senses.md` by the checker's own rules: never more
  than the limit or than were stored, each from the sensor asked,
  none below the floor, highest score first, every member the
  Oracle reads present. Seventeen seeds; the `queries` survivors in
  the senses branch die.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.67 - 2026-10-27

- **A retained stream is text or nothing (Q90, Q91).** A record a
  crash left or a hand wrote may hold a list, an object or a number
  where the executor wrote text; the query path read an empty
  container as nothing and a list or a number as the Python text of
  the value, which tail handed back as the output's last line.
  The queries read text and nothing else now, for every op; the
  Oracle's own reading of a record for the owner keeps a value's
  text form, so a credential inside a list is still scanned. Found by
  blueMonday grows 12 to 14, twelve spellings of one shape;
  promoted, the seeds carry it. `runner/tests/test_query_streams.py`.
- **A repetition count the engine cannot hold is a bad pattern
  (Q92).** `re.compile` raises `OverflowError`, not its own error
  class, on `a{99999999999}`, and the raise escaped `answer_queries`
  where every other unusable pattern is refused as `bad_pattern`.
  Whatever the engine refuses is a bad pattern now, the list going
  on to the next query. Found by blueMonday grow 14.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.66 - 2026-10-27

- **A signed body is JSON and no more (Q89).** The literals `NaN`,
  `Infinity` and `-Infinity`, and a number too large for a double,
  were read into a job by both verifiers and the front-end's; a
  body nested past the lone-surrogate walk's 200 levels passed the
  runner's verifier with a surrogate below that, while the
  front-end's refused it or raised a `RecursionError`. The parse
  refuses the literals and the overflow by name; a body is measured
  without recursion and refused whole past 200 levels, the object
  itself the first, and one the parser itself cannot finish (the
  Windows build's lower C recursion limit) is refused with the same
  words; the three doors agree. PROTOCOL.md section 3.
  `runner/tests/test_signed_body_bounds.py`.
- **blueMonday: the wire, cloud and crypto survivors read.** The
  `wire` and `cloud` seeds carry the literals, the overflow, the
  bound from both sides and a body far past it, and an id with the
  header's line breaks in it, which the result's subject folds onto
  one line (now a contract). The survivors the committed report
  still lists in `jobcrypto`, `security`, `send_job`, `board`,
  `protocol_v2` and `transports` are equivalent mutants -- the
  GHASH mask bits above the field, the HKDF counter a single block
  never reaches, the entropy estimate's two refusals of one
  secret, a board key the loader rewrites either way, a return
  value no caller reads -- and `docs/project/bluemonday.md`
  section 8 lists them so the next reading starts there.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.65 - 2026-10-27

- **Only the last hour's slots count in the query window (Q88).** A
  time in the future -- a clock set back, a file a crash left --
  counted as a live slot until the clock caught up and held the
  sender at the cap, rewritten at every refusal; a time that is
  not a finite number counted once. A slot is a finite time of the
  last hour now, and the window's writes drop the rest, so a bad
  file heals at the next query. Found by blueMonday's `query`
  target. `runner/tests/test_query_window_times.py`.
- **blueMonday's three mail targets read more of the runner's
  state.** A `query` entry carries the hourly window as the runner
  left it (a count of slots under the message's key, or the file's
  text as a crash left it) and the checker holds every reply to
  section 11's accounting; a `board_mail` entry carries the lease
  (`task_timeout`) as the owner wrote it, over a claim an hour old
  on the board's clock; a `v2_mail` entry sets the answerer's model
  configured and down, or the deterministic Oracle, and the checker
  reads the replay cache on disk. The replies' version and job are
  held. Forty-four seeds across the three, and the survivors they
  were written against die: the window's refusals, the record's
  stderr and attestation marks, the reply's version and job members,
  the lease's default, the model's two branches.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.64 - 2026-10-27

- **A dry run spends nothing and moves nothing (Q87).** The CLI
  promises `--dry-run` executes nothing, sends nothing and changes
  nothing; the job path and the version 2 handler kept it, two
  readers did not. A query under a dry run took a slot of the
  sender's hourly window and wrote the query's cost into the
  retained record; a board message under a dry run re-offered,
  submitted, offered, completed and approved on the board, wrote
  the board file and sent its ack or offer. `check_rate_limit`
  takes `peek` (the same answer, no slot taken, nothing written);
  `handle_query_mail` under a dry run peeks, answers into the log
  and leaves the record as it was; `handle_board_mail` under a dry
  run verifies the message, logs what it would do and returns
  without touching the board or sending. Found by blueMonday's
  `query` and `board_mail` targets on their first seeds under the
  operator's flags. `runner/tests/test_dry_run_changes_nothing.py`.
- **The three mail targets read the operator's flags and the
  message's form.** A `query`, `board_mail` or `v2_mail` entry may
  name `dry`, `no_send` and `cleartext` (a signed body with no
  envelope); the checkers hold a dry run to no reply, no mark,
  nothing recorded, the window file absent, the record unchanged
  and the board still, and a `no_send` run to no reply; the log
  lines of a run and the security events it wrote are recorded
  with the entry's notes, so a mutant of a log text or a flag
  branch is a detection, not a survivor. Each target carries the
  flag and form seeds.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.63 - 2026-10-26

- **blueMonday's seventeenth target, `board_mail`.** One board
  message -- `task_submit`, `task_request`, `task_result` or
  `task_approve`, its subject id, the sealed object, the key -- over
  a board file as the runner saved it or as a crash left it, through
  `handle_board_mail` with the mail rig: the ack or offer opened and
  held to section 13's shapes, routed by the signed body's
  `reply_to` or to the mailbox, the board file read back, a copy
  taken; fifty-five seeds.
- **blueMonday's eighteenth target, `v2_mail`.** One version 2
  message -- determination, question or answer, its subject id, the
  sealed object, the key -- through `handle_v2_mail` with the mail
  rig, the process set to answer: the answer sent opened and
  validated against the question, the answer filed once and not
  replaced by a second, the copy dropped by the replay cache, a
  stale message refused unread (Q86 under the instrument); a sender
  signing under an additional key names it in the object, as the
  sender does, so the keyed seeds of the three mail targets reach
  their readers. Forty-four seeds.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->
- **A coverage measurement of main at 13d4aac.** Statements
  99.5% (143 missed of 30412), branches 97.4% (311 of 12026),
  on Python 3.10 with the CI coverage settings, extensions
  included. The floor is `send_job.py` and `pi_health.py`,
  both 93.8%. `send_dtls.py`, the old floor, is 100%. The
  report is `docs/reports/v3.13.62/`. Two failures in that
  run are commands this box does not have, not a red main.

## 3.13.62 - 2026-10-26

- **blueMonday's survivors instrument reaches every reader.** A
  mutant is put where every reader holds the module -- the tool's
  own alias, every module that imported the reader under its own
  name, the agent module's re-exports of its functions -- and put
  back after the replay, so the four targets that read through the
  agent module (`local`, `stash`, `mail`, `local_inbox`) are in the
  kill set and a module one target reads only through another's
  import (the pattern bound under `queries`) is told apart: 2,357
  mutants over fifteen targets, 81 standing, each named by kind in
  the corpus README. The seeds the new survivors named are in the
  seed functions (a grep over more lines than it may hand back, a
  tail past its cap, the bound's edges, lone-surrogate bodies on the
  wire, the shown length of a refused name), and the `queries`
  checker runs an entry whose pattern the bound names over lines
  cut short, so a reader that fails to refuse it answers in bounded
  time and is still told apart.
- **blueMonday's sixteenth target, `query`.** One query message --
  its subject id, the sealed object a sender chose, the key -- over
  the retained record of a job as the runner saved it or as a crash
  left it, through `handle_query_mail` with the mail rig: the reply
  opened and held to the queries contract against the record, the
  record held to spent and saved_at, a copy of the message taken
  without a second reply; sixty-seven seeds.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.61 - 2026-10-26

- **blueMonday's fifteenth target, `names`.** One name a sender
  chose before the six file-name rules (`validate_file_name`, the
  same on every platform: the normalized path stable under a second
  pass, not absolute under either path flavour, staged under a
  scratch work directory on the host) and the job-id rule
  (`_safe_job_id`); seventy-five seeds, both platforms in agreement.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.60 - 2026-10-26

- **A `grep` query's pattern is refused before it can run forever.**
  A repeat nested in a repeat, or an alternation under a repeat, can
  take exponential time on text its own sender wrote, and the engine
  cannot be interrupted once it runs; such a pattern is answered
  `bad_pattern` with a `reason` naming the shape, the query spends
  its one, and the next query still answers (PROTOCOL.md section 10;
  Q84 carries the measurements and the worker-process question).
  `regex_backtracks` in `runner/guard/security.py`;
  `runner/tests/test_query_pattern_bound.py`.
- **blueMonday: thirty-six survivors are seeds, and the grow merges
  the seeds itself.** The seed functions gained the lines the
  survivors report named (a signed text that is not JSON, a pretty
  body with lone-CR line ends, a sig whose last digit is not hex,
  the v2 message and question ids, three more shapes of the core's
  side of a channel with its rollback counted, the board's log read
  through its own seam, its ranking defaults, lease default and
  stale warning); `grow` merges any seed the corpus lacks before it
  starts, so the campaign's next run carries them. 65 of 1,970 on
  the desk's run over the merged seeds, the rest named kind by kind
  in the corpus README; the plan's section 6 carries the conductor's
  split of the campaign's work.
- **A signed body that carries a lone surrogate is refused.** The
  JSON escape `\ud800` is valid syntax and not UTF-8 text; both
  verifiers accepted a job whose `kind` was one, and the result that
  echoed it -- the rejection included -- could not be signed, so
  the sender never heard back. `verify_body`, `verify_body_keyed`
  and the front-end's verifier refuse it anywhere in the object,
  with the walk the mail path already ran on a job after its
  signature (PROTOCOL.md section 3; Q85), and the runner's signer
  names it before its encode would.
  `runner/tests/test_lone_surrogate.py`.
- **blueMonday's fourteenth target, `queries`.** A job's
  `result_policy` and its own output through `apply_result_policy`
  and `answer_queries` under every ceiling the owner can set: the
  view capped at the ceiling, nothing of the output under summary
  or attested, no canary under redacted, one answer per query with
  the budget's and the policy's refusals where section 10 puts
  them, the result signed and verified; seventy-one seeds. Q85 is
  its first finding.
- **Version 2 messages keep the replay cache and the freshness
  window.** A determination, question or answer is held to the job
  window on `issued_at`, and its `msg_id` is recorded in the seen-set
  under the runner's namespace once the message is acted on, so a
  copy is dropped without acting again -- a replayed question is no
  longer answered twice, and a captured message replayed days later
  is stale (the version 2 draft's section 5; Q86, found by the
  project review). `runner/tests/test_v2_replay.py`.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->
- **The DRI page's closing line names where the context is.** The
  page, `security-audit.jsonl` and `runner.log`, the three places
  that exist; the playbook's example and its note follow.
- **The agent-stamp design's lint section describes the check as
  built.**
- **An allowlisted key refuses `script_url` outright; `send_dtls`
  encrypts by default; the wheel leaves tools and senses behind.**
  `check_key_policy` under `allowed_script_sha384` passed a job that
  carried an allowlisted script and a `script_url` the executor
  stages first; any `script_url` is refused now, as PROTOCOL.md
  section 14 says. `send_dtls.py`'s bare invocation sent cleartext;
  its default is encrypt. `pyproject` excludes `runner.tools` and
  the sense extensions from the wheel, as AGENTS.md states.
- **Project review, four batches: the docs say what the code does.**
  The security, design and extension docs; the root manuals,
  `docs/use` and `docs/oracle`; the project docs and the CI
  registry; PROTOCOL.md and the drafts -- each claim held to the
  code it describes, dead pointers redirected, the defaults
  registry's anchors following the lines.
<!-- Agent-Chat-Stamp: 40000e00-1234-4abc-9def-0123456789ab -->

## 3.13.59 - 2026-10-26

- **The rollout status says what the wire carries now.** PROTOCOL.md:
  a job or result is `v` 1, the integer, with `true` and `1.0`
  rejected; the version 2 messages are their own family, opened
  when the owner enables them and discovered from
  `protocol_versions` on the platform card; the Agent Guide's test
  suite link points at `runner/tests`.
- **`future.md` says where the code stands today.** The cage item no
  longer asks for a workdir ACL the `job_user` handoff already
  provides by ownership and the search bit; the supply chain item
  is a want again, with what the release carries and what the
  installer checks; the posture item names what each platform's
  check reads; the credentials item lists the secret file and the
  OAuth token.
<!-- Agent-Chat-Stamp: 40000e00-1234-4abc-9def-0123456789ab -->

## 3.13.58 - 2026-10-26

- **A fetched-status check names its reason.** Six compares of
  `(status, pinned_by)` against `fetched` in the extension-sources
  tests go through `assertFetched` first, so a loaded runner's
  refused write reports its detail, problems and log lines instead
  of `'partial' != 'fetched'` (the v3.13.57 tag build's
  build-windows leg, green on its rerun).
- **local, a third time (Q83).** One steered grow of 20,000
  rounds kept one (`t_brace`). No crash. `t_brace` and
  `t_insert` are still live.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.57 - 2026-10-26

- **local, again (Q82).** The only target still live. One
  steered grow of 20,000 rounds kept one (`t_insert`). No
  crash. `t_brace` and `t_insert` are still live.
- **The two that were still live (Q81).** A steered grow of
  20,000 rounds. `local` kept one (`t_brace`). `dtls` kept
  nothing. No crashes. Still live: `t_brace`, `t_insert`.
  `dtls` has none.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.56 - 2026-10-26

- **local, the grow the crash cut off (Q80).** One steered grow
  of 20,000 rounds kept one (`t_insert`). No crash. Still live:
  `t_case`, `t_insert`, `d_random_byte`. `board_ops` has none.
- **The survivors' fifth seeds.** A raw tab, a unit separator and
  a run of spaces dropped into a signed body (the strip keeps the
  tab and drops the rest below 32); the signers' bodies are noted,
  so a flag of the serializer is a reader of its own; the board
  notes carry the clocks now that the clock steps, so a claim's
  stamp left behind by a re-offer is seen; the channel inbox
  checker notes every file written under the channel root, so a
  path the module spells differently is seen. Sixth survivors
  run: 101 of 1,950.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.55 - 2026-10-26

- **The survivors' fourth seeds, and a seed merge by id.** The
  board's lease at exactly one second is not expired one second
  on and half a second is (the board checks run on a stepping
  clock), tasks a hand-written file left without a priority, with
  NaN and with a negative fraction are offered in the order the
  reader ranks them, and the board's round-trip contract compares
  the JSON-safe form of the board with what the file reads back
  (a NaN a hand-written file carried is `null` on disk). The seed
  command adds a seed whose id the corpus lacks, whatever its
  name, so a seed whose shape changed under a name the corpus
  already holds is added beside the old one. Fifth survivors run:
  103 of 1,929.
- **v3.13.54's tag build was red on build-windows before the
  stepping clock landed; its rerun published the release from the
  same head.**
- **A non-finite float under any other key (Q79).** `save`
  stores null for `NaN` and `Infinity`. `load` left the float
  in memory when it was not the priority, so the file after
  submit did not read back. `load` now makes the same
  replacement. A non-finite priority is still not a task.
- **A non-finite priority already on the board poisoned every
  later save (Q78).** `submit` refuses `NaN` and `Infinity`.
  `load` used to keep them, and `save` (`allow_nan=False`)
  then failed, so a good submit beside a poisoned task never
  reached disk. `load` now drops a task whose priority is not
  finite. A `board_ops` seed plants the three and submits a
  good task.
- **blueMonday's live mutators, a third grow (Q77).** Another
  steered grow of 20,000 rounds. `dtls` kept one
  (`d_random_byte`, one new arc). `local` kept one (`t_insert`).
  `board_ops` and `manifest` kept nothing. No crashes. Still
  live: `t_case`, `t_insert`, `d_random_byte`, `board_file`.
  `manifest` has none.
- **blueMonday's live mutators, again (Q76).** Another steered
  grow of 20,000 rounds. `board_ops` kept one (`board_file`).
  `local` kept one (`t_case`). `dtls` and `manifest` kept
  nothing. No crashes. Still live: `t_case`, `d_random_byte`,
  `board_file`, `p_text`.
- **The survivors' first seeds, and a thirteenth target.** The
  verifier's survivors named their seeds and got them: the marker
  at the very start of a body, the tail one short and one long, a
  tail closed by the wrong character, a 95-digit signature and one
  with a non-hex digit, an empty object signed, a one-member
  object signed, a brace-balanced candidate that is not JSON, an
  object closed twice, a tab and a control character inside a
  string; `reply_to` at exactly 254 and 255 characters; and the
  provenance arm notes the message it sends (from, to, subject,
  content). The signer's secret-strength rule was reached but
  never exercised, so `secret` is a target of its own: one
  candidate secret before the sender's `require_signable_secret`
  and the runner's `validate_shared_secret`, the two held in step
  as `send_job.py`'s own comment asks -- both refuse naming the
  same fault or both accept, and the two entropy estimates are one
  number -- with seeds at the 128-bit floor, one just under it
  (30 characters over 19 symbols), the repeating units, the
  placeholders, and the alphabets of one and two. Second survivors
  run: 1,928 mutants over ten readers, 147 survivors (171 before);
  the mailbox reader keeps one, the verifier fourteen.
- **The survivors' second seeds.** The board's second offer in a
  sequence is another worker's, since the first would only be
  handed its outstanding claim again, so enforce now withholds and
  advisory hands out with the warning in the corpus; a task
  withheld, its requirement done, then offered; every priority
  shape (absent, zero, a fraction, NaN, the infinities, a boolean,
  2^63). The channel inbox checker notes the channel's own log
  lines and the result files' text, and the core's side has a
  sixth shape, the reply as a pair without a target. Third
  survivors run: 131 of 1,928; the board keeps 19, the channel
  readers 20.
- **The survivors' third seeds: the envelope and the manifest.**
  `crypto` gained a ciphertext of exactly the tag and one byte
  short of it, the real tag over an empty plaintext, a nonce of 11
  and 13 octets, each `hp_enc` member missing in turn and each
  given a number, base64 that does not validate, the envelope's
  member set one wider and one narrower, and `is_envelope` joins
  its contract (a bool, never a raise, noted). `manifest` gained
  every cap at itself and one past it (signals, descriptions, the
  publisher, the license, the ref, the upstream paths by count
  and by length, the entry by count and by part, the settle time
  at both ends and as a boolean), the empty and dot path parts, a
  NUL in an entry part, a two-line publisher: the manifest reader
  now loses every one of its 241 mutants. Fourth survivors run:
  104 of 1,929.
- **The board checks run on a stepping clock.** A board sequence
  in the corpus is checked with the board's clock replaced by one
  that moves one second per reading from a fixed start, so a lease
  of zero has always expired by the next operation and a tie
  between two submissions falls the same way on every platform; a
  wall clock read twice within one tick (Windows) made the same
  sequence answer two ways, and the survivors' replay-twice test
  said so on the v3.13.54 tag build.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.54 - 2026-10-26

- **blueMonday's survivors: the instrument for after saturation.**
  `runner/tools/bluemonday_survivors.py` mutates every reader the
  corpus holds directly -- a comparison flipped, an `and` for an
  `or`, a `not` dropped, a constant moved by one, a literal
  emptied, a return made `None`, a raise made `pass`, a plus made
  minus -- on the lines the arc maps say the corpus reaches, and
  replays the corpus of every target that reads through that
  module against each mutant, under an alarm. A mutant the replay
  cannot tell from the reader has survived, and its line is the
  next seed to write; the checkers now note what they see beyond
  accepted or refused (the key chosen, a digest of what the reader
  returned, each board operation's answer, the refusal's reason),
  so a mutant that accepts the same entries but reads them
  differently is killed too. `survivors.json` holds the last run
  and `runs.jsonl` the line of every run. First run: 1,877
  mutants over nine readers, 171 survivors, the DTLS reader losing
  none of 513. Twenty `v2` seeds came out of it at once: the
  deadline floor and each cap at itself and one past it, the
  version in every wrong type, a sent clean pass, a non-UTC
  `issued_at`.
- **blueMonday's live mutators, one grow (Q75).** A steered grow
  of 20,000 rounds on the four mutators `stats` still called
  live. `dtls` kept two (`d_random_byte`, arcs 290 to 295).
  `local` kept one (`t_case`). `board_ops` and `manifest` kept
  nothing. No crashes. `t_sig_tamper`, `t_case`, `d_random_byte`,
  `board_arg` and `p_replace` are still live.
- **blueMonday's live shape, rebuilt (Q74).** The posted capture
  sends a subject line and a sealed envelope. That shape is now
  a seed on `wire`, `cloud`, and `local`, rebuilt under the
  corpus secret with invented ids and a fixed nonce. Not the
  capture's own ciphertexts or job ids. Both verifiers accept
  the job and the result. `local` refuses the job. A short grow
  filed no crash and kept nothing past the seeds.
- **Where the blueMonday targets are.**
  `docs/project/bluemonday-where.md` names the commit for Q65
  through Q74. The capture's own bytes are not among them.
- **blueMonday steers, archives and learns (Muse's four, from the
  grow seat).** Saturation is per mutator: `stats` names each
  target's live and saturated mutators from the last grows'
  records, and a grow reads the same records and chooses mutators
  by their keep rate, a saturated one keeping a floor share of the
  best one's (`--no-steer` for the uniform grow; the record says
  `steered`). `--archive <dir>` (`HP_BLUEMONDAY_ARCHIVE`) writes
  every child a grow tries, kept or not, to one gzip JSON-lines
  file per grow on a disk outside the tree -- the rig's, which has
  the room -- and the run record carries the file's name, size,
  SHA-384 and count. The dictionary learns: `dictionary` also
  harvests the keys and short values of every grown entry that
  reached a new arc into a `learned` section with its provenance,
  and the grammar mutators draw on both. The sequence seeds carry
  the recovery shapes: two different poisons before the good one on
  `inbox` and `local_inbox`, a run of refusals before the happy
  path on `board_ops`.
- **Every guard subprocess reads from nothing.** The pre-push
  guard's test runs, the simulated surface and the in-process leak
  run take `stdin` from the null device: a test that reaches the
  terminal (the install wizard behind an unpatched module copy)
  fails in the open instead of waiting on an inherited stdin that
  never delivers.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.53 - 2026-10-26

- **blueMonday's grammar dictionary (phase 4).** `python
  runner/tools/bluemonday_corpus.py dictionary` builds
  `runner/tests/bluemonday/grammar.json` from the drafts in
  `docs/ietf/`: every backticked token without a space (member
  names, literals, enumerated values, patterns), every number the
  text states with its neighbours on both sides, and every JSON
  example with `sig` removed. Two mutators use it on every
  target: a word of the drafts dropped into a text or in place of
  a quoted string, and a draft member set on an object, a number
  moved to a boundary, or a key respelled as a draft member. The
  drafts' examples seed `wire`, `cloud` and `v2`. The desk rebuilds
  the dictionary when the drafts change.
- **blueMonday's channel inbox, under the sequence contract.**
  `inbox` holds an extension's whole inbox as a peer or a crash
  may have left it -- files, symlinks and directories, in the
  names they were given, with a known-good envelope beside them
  -- read by `fetch_channel_messages` and then serviced by
  `service_channel` with the core's side in one of five shapes
  (a reply per envelope, a callback that raises, no replies,
  consume off, a reply whose write raises). Every file and link
  comes back as one message in name order, a well-formed envelope
  as `parse_envelope` reads it and anything else as the empty
  ack-only refusal; after the service pass what stayed, what moved
  to done, what landed in the outbox and what was re-queued follow
  from the shape, the neighbor served either way. Twenty-one
  entries over 191 arcs; the mutators edit a file's text, a name,
  the shape, or the inbox itself. Saturated on the file surface
  at the first grows: the paths left are the ones only a failing
  disk reaches.
- **blueMonday's local inbox, under the sequence contract.**
  `local_inbox` holds the local signal inbox as a peer or a crash
  may have left it -- `.json` envelopes, other files, symlinks,
  directories, fillers, with a known-good alert beside them --
  scanned once by `_scan_local_inbox`. Every `.json` entry is
  handled once and removed either way, a symlink or a file that
  is not UTF-8 without an ingest call, anything not named `.json`
  left alone, no ingest raises, and the senses store holds
  exactly the records the ingests answered, in inbox order, the
  neighbor's among them whatever came before. One finding, fixed
  and pinned: a directory whose name ends in `.json` was counted
  as handled, logged as failed and left in place on every scan,
  once a second for as long as the runner ran; it is left alone
  like any non-`.json` entry. Twenty-one entries over 376 arcs.
- **blueMonday's provenance contract on the verifiers.** Every
  body `wire` or `cloud` trusts is now held to where its result
  would go: `_valid_reply_to` on the signed dict alone answers
  `None` or a single plain address the dict carries under
  `reply_to`, and `send_mail` addresses the result there or to the
  runner's own mailbox with the subject on one line. Ten seeds in
  the reply_to shapes (padded, a display name, two addresses, a
  header line folded in, no TLD, over the length cap, non-ASCII,
  not text, the mailbox itself); `mailbox.py` joins the two arc
  maps. In `inbox` the reply carries the target the core would
  pass and the `.target.txt` sidecar must carry exactly that. One
  finding, fixed and pinned: a result subject with a form feed, a
  vertical tab, a 0x1c-0x1e separator, U+0085, U+2028 or U+2029
  in it raised from the header and the result was dropped unsent;
  the subject is one line by the header's own rule, which is
  Python's `splitlines` set, not CR and LF alone.
- **blueMonday's sequence contract on local (Q70).** Every
  `local` entry, the ones already kept included, is now followed
  by a known-good neighbor alert in the same directory. A
  refusal leaves the senses store untouched. The neighbor is
  stored either way. This is the envelope reader, beside
  `local_inbox` on the scanner. The existing 52 entries still
  meet it. One grow of 20,000 rounds filed no crash and kept
  one: 53 entries, 120 arcs.
- **blueMonday's cross-platform replay (Q71).** Every committed
  entry is read again under the simulated Windows surface (the
  host identity and the APIs Windows lacks; not `ntpath`). The
  answer must be the same accepted or refused. A changed answer
  is a differential. The first replay agreed on all fourteen
  targets. `platform` runs it; the suite replays it on the
  Linux leg.
- **blueMonday's grammar dictionary (Q72).** The mutators now
  insert the IETF drafts' own member names, enumerated values,
  and boundaries (`docs/ietf/`): `reply_to`, `runner_id`,
  `timeout_sec`, `script_sha384`, `stdout`, `exit_code`, `exec`,
  `ping`, `result`, a 128-character job id, 96 hex digits, a
  500-character `why`, deadline 30 and 31, and the subject
  markers `[HOMING-PIGEON] TEST job` and `[HOMING-PIGEON] result`.
  The drafts' own examples are seeds, with invented ids: six on
  `wire` and `cloud`, six on `v2`. One grow of 800 rounds on
  every target filed no crash and kept nothing past those seeds.
  The verifier accepts a 129-character job id and `.` and `..`;
  the draft's identifier rule is the runner's safe-id check, not
  this verifier's refusal, so those seeds are recorded as
  accepted and the verifier was not changed.
- **blueMonday under the grammar, 20,000 rounds (Q73).** Every
  target was grown again with the dictionary in the pool. `wire`,
  `cloud`, `v2`, and `mail` kept nothing and gained no arc.
  `dtls`, `board_ops`, `manifest`, and `local` each kept one,
  from their own mutators (`d_random_byte`, `board_arg`,
  `p_replace`, `t_sig_tamper`), not from a draft token. No
  crashes. The mail dictionary also inserts the draft's
  decoration word `TEST`.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.52 - 2026-10-26

- **blueMonday's eighth target: DTLS (Q66).** `dtls` holds one
  datagram against `runner/wire/dtlsproto.py`: `_split_records`
  and `_parse_handshake` never raise, a complete handshake
  message is handed to the extension, hello, key-share and PSK
  readers (which refuse with `DtlsError` or `JobCryptoError` and
  nothing else), and `DtlsServerCore.feed` returns datagrams and
  never raises. Seeds are a sealed flight built from the module's
  constructors under invented keys (ClientHello with a key share
  and a PSK, ServerHello, a sealed Finished), the two-fragment
  pair, an empty datagram, and a plaintext record whose length
  claims more than the datagram holds. The mutators are the
  record's own, not the text set. A grow of 20,000 rounds found
  no crash: 19 entries, 289 arcs.
- **blueMonday's ninth target: the task board (Q67).** `board`
  holds one task dict against `runner/wire/board.py`: `submit`,
  `offer`, `complete`, `approve` and `reoffer_expired` never
  raise. A task that is not a usable submission is refused and
  stores nothing; a task that is accepted is offered, a stale
  claim reopens on a zero lease, and a second complete is a
  duplicate. A `bm_review` payload finishes through
  `pending_review`. After every entry a known-good neighbor
  still completes, and a second board file walks the allowlist
  miss, the compartment miss, enforce withholding an unmet
  requirement, and advisory handing it out with the warning.
  Twenty-four seeds. Two grows of 20,000 rounds filed no crash
  and kept nothing past the seeds: 24 entries, 249 arcs.
- **blueMonday's board, under the sequence contract.** `board_ops`
  holds a board file as a peer or a crash may have left it, then a
  sequence of peer operations on it -- `submit`, `offer`,
  `complete`, `approve`, `reoffer_expired` -- on a throwaway path,
  held after every step: each answers its shape, a task handed out
  is claimed under the id it carries and is a copy, and the file
  reads back as the board in memory. Its mutators edit the file,
  an argument, or the sequence. Three findings, each fixed and
  pinned: the re-offer of an outstanding claim handed out the
  board's own record where a fresh hand-out gives a copy; a record
  whose `task_id` disagreed with its key was handed out under a
  name no result could complete, so `load` makes the record carry
  its key; `approve` of a non-string id answered a string where
  every other path answers `(ok, reason)`, the shape its ack
  carries.
- **blueMonday's tenth target: the channel inbox (Q68).**
  `channels` holds a pair of inbox files against
  `runner/wire/transports.py`: `fetch_channel_messages` never
  raises. A file that is not an envelope is an ack-only refusal
  and stores nothing; a file that is an envelope comes back as
  that subject and body, and its reply stays inside the outbox.
  A known-good neighbor in the same directory is still a job
  either way. The check also plants a subdirectory, a symlink,
  a non-UTF-8 file, and one oversize envelope with the size cap
  lowered for that probe only and put back. Eleven seeds. One
  grow of 20,000 rounds filed no crash and kept nothing past
  the seeds: 11 entries, 142 arcs.
- **blueMonday's eleventh target: the extension manifest (Q69).**
  `manifest` holds one extension.json object against
  `runner/ops/extensions.py`: `parse_manifest` returns the
  cleaned manifest or raises `ValueError` and nothing else. A
  manifest it accepts is read back with the defaults filled,
  and the caller's tunables, entry and upstream paths are
  copies. A newer `api_version` than this agent provides is
  still accepted here; `api_refusal` is the later check.
  Thirty-nine seeds. One grow of 20,000 rounds filed no crash
  and kept 24: 63 entries, 237 arcs.
- **A repeated object is written twice.** `_json_safe` (the signer's
  and the board's JSON walk) treated an object that merely appears
  twice -- under two keys, or twice in a list -- as a cycle and
  wrote the second occurrence as `null`; a true cycle is still
  `null`, a repeat is now written twice, which is how JSON reads it
  back.
- **A grown child is checked as the corpus will carry it.** The
  tool reads every payload child back through JSON before the
  check, so a crash on file always reproduces from the file.
- **The guard sees a staged test change.** `regression_guard.py`
  lists the test modules changed against the baseline from the
  commits since it, the working tree against `HEAD` (staged and
  unstaged alike) and the untracked files; a change already
  staged for the commit no longer slips past the pre-push run.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.51 - 2026-10-26

- **The differential, both ways (Q65).** Every `wire` and `cloud`
  text entry now holds the agent's verifier and the front-end's to
  agreeing on one body: both trust it and read the same dict, or
  both refuse, with the one difference by design (Q61) allowed
  only when a control character in the signed object explains it.
  Seeds for the brace walk's hardest shape (keys and values made of
  `{`, `}` and `"`, nested and at the top) and a body signed in its
  pretty-printed form. `stats` reads the run records and marks a
  target saturated when its last grow kept nothing and reached no
  new arc.
- **blueMonday's seventh target: the mail path (Q65).** `mail`
  holds the readers that choose the text a verifier will see, on
  one raw RFC 822 message: the core's subject, bounce check and
  `get_text_body`, the email extension's `_subject_body` and
  `reply_target` with `mailbox._valid_reply_to`. Contract: none
  raises, the extension reads the same subject and body as the
  core, and the reply target is the mailbox or a plain address from
  inside the body's JSON, never anything a header said. Twenty
  seeds in the structural shapes (plain, multipart, nested, an
  attachment, a base64 body, a truncated base64 part, encoded-word
  subjects, duplicate headers, a reply-to inside the body and one
  only in a header, bounces, bytes that are not UTF-8) and
  structural mutators (a header dropped, duplicated, folded or
  inserted, a boundary broken, a part truncated, the blank line
  moved). A first grow of 40,000 rounds found no crash.
- **The blueMonday plan.** `docs/project/bluemonday.md`: the
  campaign the conductor runs indefinitely, written down whole --
  what it is for, the instrument, the surface with every reader of
  outside bytes and its status, the contracts (refusal, round-trip,
  differential, provenance, sequence), the seeds and vocabulary,
  the roles, the cadence and records, saturation and what comes
  after it, the phases, what perfection looks like, the hard rules.
  Section M of the standing orders points at it.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.50 - 2026-10-26

- **The guard's leak run has a private temp root.** A tempdir left
  behind is named only when it is the module's own: the in-process
  leak run points `tempfile` and `TMPDIR` at a fresh directory for
  its duration, so other shards' files on a busy CI box no longer
  read as leaks.
- **A zero resident set reads as unknown.** The tree samplers (the
  `ps` reader on Darwin and the BSDs, the `/proc` reader on Linux)
  report `None` for a process whose resident set is zero, which is
  the platform saying it has no figure yet, a process between fork
  and exec or on its way out, not a measurement; the tree's memory
  signals skip it as they skip every unknown.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.49 - 2026-10-26

- **Records carry the interpreter and the platform.** Every
  blueMonday run line and every regression pass line says which
  Python and which platform produced it.
- **blueMonday is the only effort.** The conductor's order in the
  standing orders: no hourly regression pass, no Platinum cycle, no
  other queue item until he lifts it; a grow runs at every moment,
  one process per core, with nothing beside it, and the resource
  line is expected on target or over.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.48 - 2026-10-26

- **Parallel by default.** `bluemonday_corpus.py grow` and
  `regression_pass.py` take `--jobs` as the box's core count unless
  told otherwise, as the parallel test runner always has, so a plain
  command keeps every core busy.
- **Q64: the pass refuses a dirty tree in its own shape, and the
  guard's soft leaks are pinned.** Under `--pull` the regression
  pass reads `git status` first and a dirty tree is a `NOT RUN`
  ledger line with its record in `passes.jsonl`, never a traceback;
  a failing pull is recorded the same way. The guard's leak run is
  held to naming a tempdir and a thread left behind, as soft, with
  the test that left them.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.47 - 2026-10-26

- **The grow is always on.** Section M of the standing orders: a
  blueMonday grow runs on the rig at every moment, measures and
  passes included, with `--jobs <cores>` and `--minutes` to the
  next rules refresh, under `nice -n 10` so a measure or a pass
  keeps priority while the grow takes every idle cycle.
- **blueMonday 2 (Muse).** Two nested-signature seeds (a `sig`
  member inside a nested object, with and without an outer key)
  merged into the `wire` and `cloud` seeds; the grow's keeps and
  run records committed, 157 entries, 651 arcs, no crash.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.46 - 2026-10-26

- **The next car, with nothing new aboard.** Opened on the release
  cadence as 3.13.45 published; the tree is 36ffa6fc's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.45 - 2026-10-26

- **Grows one per core, and for as long as told.**
  `bluemonday_corpus.py grow --jobs J` (`HP_BLUEMONDAY_JOBS`) grows
  the targets J at a time in their own processes, the next starting
  the moment any one finishes; `--minutes M` cycles the targets,
  each cycle with its seed moved on, until the time is up: the
  continuous grow between a measure and a pass. The standing orders'
  throughput section names it, the parallel runner under coverage
  for the measure step, and `--jobs` on the regression pass, so the
  rig's resource line reads on target instead of under-driven.
- **The conductor.** AGENTS.md rule 11: the owner of the repository
  is the conductor, by his own word, in every document, ledger line,
  question and note from now on; older text keeps its wording.
- **The work is data in the tree.** The corpus tool appends one
  line per seed or grow to `runner/tests/bluemonday/runs.jsonl`
  (head, seed, rounds, what was tried and by which mutator, what
  was kept, what crashed, how long) and rewrites
  `<target>.arcs.json`, the arc map the corpus reaches; the
  regression pass appends one line per pass to
  `docs/reports/regression/passes.jsonl` (head, tests, wall time,
  failing ids, the flake split, the culprits, the ledger line). The
  standing orders commit both with the ledger lines, grows that
  kept nothing and green passes included: the conductor's order
  that the data from the testing goes into the repository, not only
  its results.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.44 - 2026-10-26

- **blueMonday's sixth target, and the key slots that disagree
  (Q63).** `stash` holds `_record_payload` to a dict or None over
  records whose three key slots (the body's own key_id, the
  envelope's, the record's) agree and disagree every way; `crypto`
  and `local` got the same family at the AAD and at the ingest.
  Sealed seeds draw a counter nonce so their ids are stable, and
  `seed` adds to an existing corpus only what it lacks. The README
  states the refusal types so a grow never files one as a crash.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.43 - 2026-10-26

- **The pre-push regression guard.** `runner/tools/regression_guard.py`
  runs, on the test modules a commit touches, what a red leg would
  have said: the module natively, again for flakes, in shuffled
  orders, under the simulated Windows surface against the same
  module on origin/main, in-process with a global-state snapshot
  around every test that names a leaked patch, environment
  variable, working directory, signal handler or `os` attribute
  with the test that left it, and then the registry gates. Section
  P of the standing orders names it as the campaign's pre-push
  command. Its tests are `runner/tests/test_regression_guard.py`.
- **The questions desk answers for every Claude stamp.** AGENTS.md
  rule 10: a question to any Claude stamp, active or recycled, is
  accepted and answered by the desk, and the answer carries
  `50000c8e` (the owner's routing).
- **The rig's regression pass.** `runner/tools/regression_pass.py`
  runs the whole suite on the head of main, re-runs any red alone
  to split flake from deterministic, bisects each deterministic red
  between the last green head the rig recorded and the current head
  (the failing tests alone, in a temporary worktree per step; a
  test that did not exist before is named as red since the commit
  that added it), and prints the ledger line and a paragraph ready
  for `questions.md`. State stays outside the tree. The standing
  orders run it hourly beside the campaign; its tests include a
  bisect on a throwaway repository.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.42 - 2026-10-26

- **Project blueMonday: the fuzz corpus against the verifiers.** The
  owner's name for Q62's campaign, built at his request in this
  lane: `runner/tools/bluemonday_corpus.py` grows a coverage-guided
  corpus (an entry is kept when it reaches a line arc no earlier
  entry did, measured with `sys.settrace` over the target's own
  files) against five readers -- `verify_body` and
  `verify_body_keyed`, the cloud front-end's `verify_body`,
  `protocol_v2.validate`, `jobcrypto.decrypt_body`, and the
  local-signal ingest with `parse_envelope` -- from suite-style seeds
  mutated the job-fuzz ways. `runner/tests/bluemonday/<target>.jsonl`
  is the corpus and `runner/tests/test_bluemonday_corpus.py` replays
  it on every leg, carrying any crash on file as an
  `expectedFailure` probe; its ASCII check tolerates a Windows
  checkout's CRLF, which the first car caught. Section M of the
  standing orders is the campaign's loop.
- **`jobcrypto` refuses a non-text job or key name.** The corpus's
  first finding: `decrypt_body` and `encrypt_body` built the AAD
  from `job_id` and `key_id` unchecked, so a number, a list or a
  missing name raised `AttributeError` where the module promises
  `JobCryptoError`; `_aad` refuses it now. Every caller on the wire
  passes text, so no envelope could reach it from outside.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.41 - 2026-10-26

- **Q62: Platinum's next phase.** The owner's brief to Muse, in
  `docs/use/questions.md`: when a cycle's ledger line closes no new
  statements, the campaign turns to a coverage-guided seed corpus
  against the verifiers -- `runner/wire/verify.py` first, then the
  cloud front-end's verifier, the v2 message parsers, and the
  jobcrypto and local-signal envelope readers -- with the corpus kept
  under `runner/tests/` as replayable fixtures and every crash filed
  as a probe with a Q.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.40 - 2026-10-26

- **Project Platinum, cycle 5's ledger and cycle 6.** The cycle-5
  ledger line (statements 99.6%, branches 97.5%, no crashes filed)
  with the refreshed coverage table and gap list under
  `docs/reports/v3.13.38/`; cycle 6's tests over `execute_job`'s
  poison script (a non-string script is the JobRejected poison its
  comment promises) and a remediation finish that throws, which
  leaves the job's own result standing; the queues pipe's seen-id
  step and a posted result's final newline; `answer_queries`
  stepping over a non-object declared signal; and three fixtures
  reaching the arms their cycle-5 versions walked past (Muse).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.39 - 2026-10-26

- **Two remediation tests accept the act that landed.** The
  3.13.38 tag build's macOS leg caught the 0.1 s sampler killing a
  job whose script exits in milliseconds, where Linux lets it finish
  and quarantines; the runner records whichever act landed, and
  `test_remediation`'s two quick-script tests now assert that the
  recorded act matches the process's fate (a clean exit for a
  quarantine, a signal for a kill) instead of naming one branch.
  Runner unchanged; the note is in `docs/use/misc.md`.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.38 - 2026-10-26

- **The next car, with nothing new aboard.** Opened on the release
  cadence as 3.13.37 published; the tree is 3.13.34's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.37 - 2026-10-26

- **The next car, with nothing new aboard.** Opened on the release
  cadence as 3.13.36 published; the tree is 3.13.34's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.36 - 2026-10-26

- **The next car, with nothing new aboard.** Opened on the release
  cadence as 3.13.35 published; the tree is 3.13.34's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.35 - 2026-10-26

- **The next car, with nothing new aboard.** Opened on the release
  cadence as 3.13.34 published; the tree is 3.13.34's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.34 - 2026-10-26

- **Project Platinum, cycle 5.** The last two-line row (port-watch's
  short delivery) and the one-line frontier top-down: the sun's
  hour-angle wrap, the O_BINARY arms under a simulated flag, the
  audit, stripe and ledger guards, the loader coercions, the tail
  window, the registry tags, the provider record refusals, the
  pump's deadline, the extraction fallback and the small seams of
  ops and oracle (Muse).
- **The O_BINARY simulation leaves a real flag alone.** Cycle 5's
  Windows leg went red when a test zeroed the platform's own flag
  and the writer fell into text mode (CRLF); `test_platinum_oracle`
  now plants the stand-in only where the platform has no flag, the
  runner unchanged. Muse carried the same helper into the guard and
  oauth tests and gave the `ps` probe its registered POSIX skip;
  the note is in `docs/use/misc.md`.
- **Five older tests no longer zero or delete the real O_BINARY.**
  The leg stayed red after that: `test_harness_gaps`,
  `test_install_edges` and `test_setup_gaps` ended their flag arm
  with `del os.O_BINARY`, and `test_oracle_learning` and
  `test_runner_last_edges` left it at 0, so on Windows every writer
  later in the same test process ran in text mode (CRLF) until a
  test finally asserted exact bytes. Each site now patches the flag
  to its own value and restores it; a replay with a real-valued
  flag shows it surviving all five modules.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.33 - 2026-10-26

- **The next car, with nothing new aboard.** Opened on the release
  cadence as 3.13.32 published; the tree is 3.13.32's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.32 - 2026-10-26

- **The nightly pin refresh.** The softflowd and Suricata feed senses
  re-pinned to their upstreams' current tips by
  `.github/workflows/upstream-pins.yml`, the drift tests green
  against them (sibling `60000b3a`).
- **Project Platinum, cycle 4's ledger.** Statements 99.4%, branches
  97.2%, no crashes filed; the refreshed coverage table and gap list
  under `docs/reports/v3.13.30/` and a cycle-4 note in the campaign
  standing orders (Muse).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.31 - 2026-10-26

- **Project Platinum, cycle 3's ledger and cycle 4's first batch.**
  The cycle-3 ledger line (statements 99.4%) and the refreshed
  coverage table under `docs/reports/v3.13.29/`; property tests
  over the to-file envelope, the no-folder carry and `inspect`'s
  success print (Muse).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.30 - 2026-10-26

- **Project Platinum, cycle 3 continued.** Property tests over the
  hosting control plane, the Oracle's paging arms, the softflowd
  sense and the unstashable rejection (Muse).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.29 - 2026-10-26

- **The cloud sender's verifier takes the signed object the
  runner's signer wrote, whatever braces its strings hold.**
  `send_job.verify_body` found the object's opening `{` by the
  brace walk alone, so a payload that nests an object keyed `"{"`
  and later carries an escaped quote walked balanced from the brace
  inside the key, the extracted span started mid-payload and a body
  `verify.sign_payload` produced failed as a signature mismatch.
  The opener search now parses each candidate, as the runner's
  verifier has since Q32: the two signers are one signer in two
  homes (Q61, Project Platinum cycle 2; the probe runs without its
  decorator, and `test_two_signers_agree` no longer errors on that
  payload).
- **Project Platinum, cycle 2's ledger and most of cycle 3.** The
  cycle-2 ledger line and the refreshed coverage table under
  `docs/reports/v3.13.27/`, Q61 filed, the guard module's long-line
  probes; cycle 3's logic batch (`cmd_new`'s queue refusal,
  `apply`'s fallback, the live fallback, `inspect`'s missing
  review), the stash, channel and filename failure arms, the
  transport rollback closure and service-watch's short delivery
  (Muse).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.28 - 2026-10-26

**The next car, with nothing new aboard.** Opened on the release
cadence as 3.13.27 published; the tree is 3.13.27's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.27 - 2026-10-26

- **A provision record that is not fetched says why.**
  `test_extension_sources` asserted a record's status alone, so a
  Windows leg that saw `partial` lost the reasons; `_Base.assertFetched`
  fails on one line with the record's detail, its per-file problems,
  the transient count and the pass's last warnings (the fake opener
  is deterministic, so a partial record there can only be a refused
  local write).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.26 - 2026-10-26

**The next car, with nothing new aboard.** Opened on the release
cadence as 3.13.25 published; the tree is 3.13.22's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.25 - 2026-10-26

**The next car, with nothing new aboard.** Opened on the release
cadence as 3.13.24 published; the tree is 3.13.22's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.24 - 2026-10-26

**The next car, with nothing new aboard.** Opened on the release
cadence as 3.13.23 published; the tree is 3.13.22's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.23 - 2026-10-26

**The next car, with nothing new aboard.** Opened on the release
cadence as 3.13.22 published; the tree is 3.13.22's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.22 - 2026-10-26

- **The version 2 deadline test picks the question up by its
  final name.** The test's sender read every file in the outbox
  and could take the writer's temp file, which already read
  "question " before its rename; that pickup removed nothing,
  the real question stayed, and the runner waited out its whole
  deadline then rode the local default alone (one build-windows
  leg in five). The sender now takes `*.result.txt` only, a
  planted temp file proves it, and a failed leg reports the
  watcher's timeline. The runner was never wrong.
- **A refusal note that is not UTF-8 no longer ends the delivery
  sweep.** `_sweep_channel_refusals` read each extension's
  `<stem>.refused.txt` and its result file guarded against
  `OSError` only, so bytes that are not UTF-8 raised
  `UnicodeDecodeError` out of the poll pass on every cycle. The
  pair now reads as unparsed with reason "refused", the note is
  filed to `outbox/done/`, and the sweep goes on (Q60, Project
  Platinum cycle 1; the probe runs without its decorator).
- **Project Platinum, cycles 1 and 2.** Property tests over the
  delivery and stash family, the DTLS sender's happy path walked
  end to end, and the ops, queues, guard, workspace and
  queue-post arms (`runner/tests/test_platinum_*.py`); the
  cycle-1 ledger line and the refreshed coverage table under
  `docs/reports/v3.13.21/`; Q59 answered, Q60 filed and fixed
  (Muse).
- **Three test lines made portable.** Cycle 2's skip reason is
  registered; the DTLS ticket's `0o600` mode is asserted on POSIX
  and its existence everywhere (Windows keeps no mode bits); the
  workspace-sweep test hands the sweep a real path, as production
  does, since a macOS temp directory sits behind `/var ->
  /private/var`.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.21 - 2026-10-26

**The next car, with nothing new aboard.** Opened on the release
cadence as 3.13.20 published; the tree is 3.13.20's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.20 - 2026-10-26

- **`FAQ.md` is at the root.** The FAQ, the owner's own page, moves
  from `docs/use/faq.md` to `FAQ.md` beside the other manuals, in
  caps like them; its text is untouched, one relative link now
  resolves from the root, every pointer follows, and the retired path
  is on the layout guard's list.
- **Platinum's second pass over wire/.** `protocol_v2.validate` from
  three valid seed messages with fields dropped, swapped and grown;
  `verify.verify_body_keyed` from bodies `sign_payload` wrote, with
  mail line wraps, preambles, a signature digit changed, every
  `key_id` shape, wrong secrets, nesting past the decoder's limit and
  wrong argument types (the payload or a ValueError, nothing else);
  `DtlsServerCore._feed_record`'s drop path, a sealed record for no
  session dropped and counted, never answered. The lines left dark
  are named with their reasons (`runner/tests/test_platinum_wire.py`,
  queue P, sibling chat).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.19 - 2026-10-26

- **Platinum's first module, the DTLS record layer.**
  `runner/tests/test_platinum_wire.py` drives `_RecordSealer.open`,
  `_split_records` and `_parse_extensions` from a real corpus (records
  sealed by `_RecordSealer.seal`, with and without a connection id,
  several epochs, plaintext records, extension blocks) mutated the
  ordinary ways, truncation, a flipped bit, a boundary octet, the
  length field rewritten, a byte dropped or doubled, the record
  repeated, junk appended, and asserts the contract: the splitter
  never raises and cuts the datagram contiguously from the start, an
  unmutated run splits back into its records (queue P, sibling chat).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.18 - 2026-10-26

- **The next car, with nothing new aboard.** Opened on the release
  cadence as 3.13.17 published; the tree is 3.13.17's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.17 - 2026-10-26

- **The next car, with nothing new aboard.** Opened on the release
  cadence as 3.13.16 published; the tree is 3.13.16's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.16 - 2026-10-26

- **No first names in the tree.** A first name dropped from test
  comments and the playbook (`runner/tests/`, sibling chat).
- **Researchers one to three are recycled.** Stamps `10000c2a`,
  `200003d4` and `30000f1a` carry no new work; the questions desk,
  production code and releases are `50000c8e`'s, the test legs, CI
  proofs and platforms `40000e00`'s, the extension upstream pins
  `60000b3a`'s with the sources they pin. The status table is in
  `docs/archive/RESEARCHER_IDENT.md`, the rule is AGENTS.md rule 10,
  and `runner/tests/test_agent_stamps.py` holds the record to the tree.
  <!-- Agent-Stamp: 40000e00-1234-4abc-9def-0123456789ab -->
- **The nightly upstream-pins bump signs as its owner.**
  `.github/workflows/upstream-pins.yml` stamps its commits `60000b3a`
  (sibling chat). This tag was cut from that commit, not from the
  rev: a tag cannot carry a workflow tree that differs from main's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.15 - 2026-10-26

- **`docs/project/future.md`, edited by the owner.** A run of the
  owner's own edits on main, with a sibling chat reshaping after each:
  sections A to D with items numbered consecutively, then the
  letters and numbers dropped so the bullets carry it.
- **The v2 deadline test's shape gives every margin a full second.**
  A six-second deadline, the sender's pickup at two seconds and its
  answer five seconds after that: past the deadline measured from the
  send, a second inside it measured from the pickup, four seconds
  before the runner would give up waiting for the pickup. The answer
  file is written whole, by rename. One Windows leg in a few lost the
  old 0.8/2.4/3 shape to the give-up, the answer filed and never
  read (`runner/tests/test_protocol_v2_messages.py`).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.14 - 2026-10-26

- **`docs/project/future.md` holds only what might be built.** Lettered
  sections and numbered items, each a sentence or two with its status
  re-read against the code and no cross-references; a table of
  contents in place of the preamble; the cut and hardware-research
  sections gone, and the items already decided against (Signal and
  WhatsApp paging, line-rate detection with an ML pipeline and MCP, a
  self-improving SI, the concentrate) removed; the security
  mechanisms that posture cannot close are listed (sibling chat).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.13 - 2026-10-26

- **The next car, with nothing new aboard.** Opened on the release
  cadence as 3.13.12 published; the tree is 3.13.12's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.12 - 2026-10-26

- **The next car, with nothing new aboard.** Opened on the release
  cadence as 3.13.11 published; the tree is 3.13.11's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.11 - 2026-10-26

- **The next car, with nothing new aboard.** Opened on the release
  cadence as 3.13.10 published; the tree is 3.13.10's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.10 - 2026-10-26

- **Project Platinum opens.** Coverage-guided fuzzing on the idle rig
  (queue P in the campaign's standing orders, Q59): `coverage` runs
  under `.github/workflows/coverage.yml` with the child-process hook,
  `runner/tools/coverage_targets.py` ranks the gaps from the AST
  (`logic`, `guard`, `except`, `platform`, `shadowed`), and
  `HP_PLATINUM_EXAMPLES` in `runner/tests/conftest.py` sets how many
  examples a property test without its own `max_examples` runs. The
  hosting entry point, the real HTTP client and the hosting edges
  gained their tests (sibling chat).
- **The queue Worker lives in `runner/cloud/queues-worker/`.** Out of
  the root, with its own tests run in CI
  (`.github/workflows/queues-worker.yml`); the mutation-seeded
  workflow runs hourly, one walk at a time (sibling chats).
- **The hosting-edges vanished-temp leg runs on Windows.** Its fake
  writer closes the ledger's temp handle before it unlinks the file,
  which Windows refuses while open
  (`runner/tests/test_hosting_edges.py`).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.9 - 2026-10-26

- **One `_runner()` for the ops modules.** `runner/ops/live.py` holds
  the one copy that 21 modules used to carry each; `runner.ops.live`
  is on the seven frozen-build lines (sibling chat).
- **Fewer lines in the runner, same behavior.** 27 load-or-raise
  guards are one `_required_load_mod`; `_firewall_watch` and
  `_av_watch` are one `_posture_watch` with five arguments;
  `_read_json_dict` serves the seven read-a-dict-or-nothing sites
  and the two flagged-record loops share one generator; the dead
  `_transports_arg` (shadowed by `cli.py`'s) is gone, with a guard
  against rebound defs in `runner/tests/test_extracted_no_runner_writes.py`
  (sibling chat).
- **A job carrying an unpaired surrogate is refused once.** JSON lets
  a signed body escape a lone UTF-16 surrogate (`\ud800`), and a
  JavaScript SI that slices through an emoji emits one. The runner
  parsed it, then failed to size, stage or answer it, and retried the
  job on every poll. It is now refused at intake and marked seen.
- **A damaged upstream archive is a `SourceError`.** A truncated gzip,
  a bad zip or a corrupt xz stream escaped `extract_archive` as the
  decompressor's own error; the sources pass now gets the failure it
  handles. A tag whose number is past Python's 4,300-digit limit is
  no version instead of a crash.
- **Every untrusted-input parser has a property test.**
  `runner/tests/test_parser_properties.py` holds 23 parsers to their
  contracts on generated input, and its `PROPERTY_ROSTER` is the
  audit record: a parser, its promise and its proof, guarded so an
  entry cannot lose its test. (Agent-Stamp 40000e00)
- **Two flaky legs read and fixed.** The v2 deadline test's sender
  retries its pickup for two seconds and the assertion names why it
  stopped (`runner/tests/test_protocol_v2_messages.py`); the three
  failed-write legs of `test_remediation_gaps` patch the atomic
  writer, where the marker writes live now.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.8 - 2026-10-26

- **The next car, with nothing new aboard.** Opened on the release
  cadence as 3.13.7 published; the tree is 3.13.7's.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.7 - 2026-10-26

- **The tree-kill fixture brings its child up before it writes the
  loot.** `test-macos` kept failing on
  `test_tree_kill_takes_the_child_too` because the tripwire kill
  could land before the second interpreter existed; the script now
  spawns the child, waits for its pid file (written whole, by
  rename), then writes the loot, so the test measures the kill and
  not the race (`runner/tests/test_remediation_e2e.py`).
- **Claims audit, two passes.** Undocumented knobs and flags named
  in the docs, an overclaimed platform list trimmed, the ops layout
  and the line-reduction runbook's repaired rules current, the hosted
  queue counted as the fifth shipped transport everywhere
  (`docs/`, by a sibling chat).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.6 - 2026-10-26

- **The isolation sweep names its vector on every check**, one line
  per assertion, so a red `build-windows` leg reads from the run page
  when the log host is out of reach. A record's writer temp
  (`<record>.tmp.<pid>.<thread>.<hex>`, as `runner/guard/atomicio.py`
  names it) and the canaries the local watch plants are the runner's
  own, never counted as a job's escape; a name carrying the job's own
  file name still counts first, whatever its shape
  (`runner/tests/test_workspace_isolation.py`, `OutsideCheckTest`).
- **A failed test's annotation carries its exception line.** The
  parallel runner's `::error` for each FAIL/ERROR block now ends with
  the block's last exception-shaped line (`AssertionError: 0 != -2`),
  so the run page says why, not only which
  (`runner/tools/run_tests_parallel.py`, `failure_reasons`).
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.5 - 2026-10-25

- **Hosting ships as a feature.** `docs/use/own-cloud.md` is the user's
  page: one command, their own account, their own bill. The container
  image starts from a one-blob config (`HP_CONFIG_BLOB`) with the hosted
  profile and carries bubblewrap; the Fly adapter names the image by
  its git tag. The ephemeral workflow is a template for a user's own
  repository with GitHub's terms called out; billing stays dormant.
- **Workspace isolation's vector sweep** counts a new name outside the
  state tree only when it carries one of the job's own file names or is
  plainly not a runner record, so the runner's lazily written records
  no longer trip it under load.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.4 - 2026-10-25

- **Hosting, Phases 0 to 4, built against recorded exchanges.** The
  `hosted` install profile and the one-blob config
  (`homing-pigeon-install --config-json`); `--once --drain N
  --drain-seconds T` for an ephemeral runner's bounded life; the
  `runner/hosting/` control plane (`homing-pigeon-host up / status /
  redeploy / rotate / destroy / dispatch`) with adapters for Fly
  Machines, Hetzner Cloud, DigitalOcean and GitHub Actions, the machine
  bootstrap, the one-tenant-per-machine inventory, prepaid billing and
  the Stripe webhook; the hosted queue (a Cloudflare Worker and one
  Durable Object per tenant with the token gate, the HMAC gate and a
  per-tenant quota, tested under node), the runner's `queues`
  transport and `send_job.py --to-queue`. Every provider call in the
  suite is a recorded exchange; no account exists yet.
  `docs/project/hosting.md`.
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.13.3 - 2026-10-25

<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

The four review items, plus workspace isolation (the runbook of
2026-10-25; one commit per item, each with its tests, each green in
CI before the next).

- **One atomic writer for state files.** `runner/guard/atomicio.py`
  replaces a state file whole or not at all (a temp name opened
  `O_EXCL | O_NOFOLLOW`, written, `os.replace`d, mode 0600; the temp
  unlinked and the cause re-raised on any failure). The ten
  hand-rolled copies of that block (the replay cache, retained
  results, the sent record, config and the OAuth token, the board,
  the DRI, resource and detection state, the security counts, the
  review report, the learning ledger trim, the channel envelopes)
  are calls now, and the two quarantine markers remediation wrote
  straight into the file -- a kill mid-write left a truncated
  record -- go through it fsynced. `runner/tests/test_atomicio.py`:
  a writer killed at random fifty times leaves the destination
  absent or complete, a planted symlink is replaced and never
  followed, and a scan of the core fails on the eleventh copy.
- **`files[].name`, refused the same way on every platform.**
  `runner/guard/filenames.py` is one numbered rule set (no NUL, 255
  bytes a component and 1024 in all; no backslash; not absolute --
  no leading `/`, drive letter or UNC prefix; no `.`, `..` or empty
  component; `[A-Za-z0-9._-]` components that do not start with `-`;
  no Windows device name, with or without an extension, whatever
  the runner's OS), checked in the job-shape loop before any download
  so a bad name is poison and costs no fetch, and the rejection names
  the rule. `os.path.join("/w", "C:\\x")` used to stage a file named
  `C:\x` on Linux, and `CON` was refused only on Windows. A nested
  name has its directories made inside the work dir, after the walk
  confirms no component is a symlink; the real-path gate still runs
  after. `runner/cloud/send_job.py` applies the same module at composition
  time. `runner/tests/test_file_names.py`: the vector table with its
  rule numbers, the end-to-end rejection (poison, never retried, no
  download), the sender by path. PROTOCOL.md section 6.
- **Workspace isolation, pinned.** The work directory's real path is
  resolved once per job (a work directory that is itself a symlink
  is refused) and every check answers for it; the tree is walked
  after staging and again right before the process starts -- no
  symlink or junction, nothing but regular files and directories,
  nothing resolving outside -- and a violation is a `workspace
  integrity` rejection with the work directory removed; the script
  must be a regular file under the root; a download lands in a temp
  name beside its destination (`O_EXCL | O_NOFOLLOW`), capped while
  streaming, and is renamed into place whole; the Linux sandbox
  binds the real path. `runner/tests/test_workspace_isolation.py`:
  every rejected name end to end with nothing written outside the
  work tree, a symlink planted between staging and start caught by
  the pre-exec sweep, a symlinked work directory refused, the endless
  download stopped at the cap with its temp removed, the junction leg
  on Windows, and a property over random file lists (nothing new
  outside the work tree after any job); `test_confinement`'s
  EnforceTest refuses a planted link before the sandbox is entered.
  PROTOCOL.md section 9.4, "The work directory".
- **Execution at most once, delivery at least once.** The moment a
  result (or a rejection) is built and signed it is written to
  `<base_dir>/outbox/` and the job committed as seen, on disk, before
  the first send; a send that fails leaves the record waiting and
  later polls resend the same bytes (`result_resend_backoff_sec`,
  default 60, between attempts), giving up into `outbox/failed/`
  with an audit entry after `result_stash_retention_sec` (default
  86400) -- the script is never run twice. A delivered record moves
  to `sent/`, where a redelivered copy is answered from it. The one
  window left is the stash write itself, pinned by test. A channel
  result goes back out the channel it came through; the startup line
  says how many results are waiting or given up, and `--inspect
  outbox` lists them. `runner/tests/test_result_stash.py` (replacing
  `test_sent_results.py`): the failed send that does not re-execute,
  the byte-identical resend, the backoff, the retention with its
  audit row, the crash window, the rejection through the same path,
  the channel record, and a hypothesis property over random
  send-ok / send-fail / poll / clock sequences (never two executions,
  never a lost result). PROTOCOL.md sections 5 and 6; the two keys in
  `docs/oracle/configuring-oracle.md`.
- **The result's size, permanent refusals, bounces.** A body is held
  under `max_result_bytes` (default 5 MiB) before it is signed: the
  streams are cut to head and tail with a marker, the flags set and
  `result_truncated` added, three passes at most, so the signature
  covers what is sent. A 5xx refusal (552 and the rest, every
  recipient refused, a transport's `PermanentDeliveryError`) is
  permanent: a signed stub with the streams dropped and a
  `delivery_note` goes out once and the original is kept under
  `work/<job_id>/result.json`; a stub refused too is given up with
  the audit row; a 4xx, a socket or a TLS error resends the original.
  The email extension sets a refused result aside under its channel's
  `outbox/failed/` instead of wedging the queue, and the core's next
  pass answers it with the stub down the same channel. A delivery
  status notification in the inbox is said once with the id it
  refers to, marked seen, never parsed as a job; one message whose
  parts raise fails alone. `runner/tests/test_result_size.py` (the
  fit, the classification, 552 then the stub once, a refused stub
  given up, 421 resending the original, the channel refusal, and a
  hypothesis property that the body never exceeds the cap) and
  `runner/tests/test_bounces.py` (Gmail-, Exchange- and Postfix-shaped
  DSNs, the subject parser, the poison message). PROTOCOL.md 3.2;
  `max_result_bytes` in `docs/oracle/configuring-oracle.md`.

## 3.13.1 - 2026-10-25

<!-- Agent-Stamp: 30000f1a-3b4c-4d5e-8f6a-7b8c9d0e1f2a -->

Cloudflare Queues Worker boundary with optional REJECT_INVALID_HMAC
gate. When the wrangler var is set, the Worker rejects any inbound
message that fails HMAC-SHA-384 before writing to D1 or doing further
compute. Default off. Full Queues + D1 wiring remains design notes.

- **Worker boundary HMAC reject (optional).** The Cloudflare Queues
  Worker rejects any inbound message that fails HMAC-SHA-384
  verification at the edge when `REJECT_INVALID_HMAC` is set.
  Invalid jobs are never written to D1 and no further compute runs.
  Default is off so existing flows are unchanged until the operator
  turns it on. See `cloudflare/queues-worker/`.

## 3.13.0 - 2026-10-25

<!-- Agent-Stamp: 30000f1a-3b4c-4d5e-8f6a-7b8c9d0e1f2a -->

Grok constraint-solve line reduction and human refactor. runner.py
cut from 11,205 lines to ~5,400; platform modules extracted
(ops/mail, ops/exec, ops/av, ops/windows, ops/startup, and the
rest). No behavior change — the same suite, the same gates, the
same protocol. The typecheck gate is green again after the
extraction repairs (dead globals dropped, _runner() typed, the
script-context loads restored).
## 3.12.77 - 2026-10-25

<!-- Agent-Stamp: 60000b3a-32a6-4847-996f-638cbcb6d854 -->

Fix forward over 3.12.75 and 3.12.76, which were tagged but never
reached PyPI, SourceForge or GitLab: an empty release was created on
each tag before the pipeline's own, and the release job was refused
(Q56). Carries the typecheck gate green again (three dead
`global _LOG_FILE` lines from the extractions removed, Q55) and the
guard that every `global` in runner/ops/ names a module binding.

## 3.12.75 - 2026-10-25

Cut from 1a808829. The Darwin suite is green on this release (the
wrong-case shape, Q51), the extracted modules' `_runner()` is typed
for the type gate, and the two regression guards from the line
reduction ride with it; otherwise the 3.12.74 code.

## 3.12.74 - 2026-10-25

Runner line reduction: runner.py from 11,205 to 5,362 lines.
Extracted to runner/ops/: cli, oracle_page, oracle_tools, oracle_server,
oracle_ops, context, policy, attest, paths, watch, sensors, handlers,
startup, poll, misc, remediation_ops, queries, exec, mail, main,
windows, firewall, av. Platform-specific code broken out. No behavior
change in the release as cut: the extractions as first landed broke
the installed runner (`python3 runner.py` could not import its own
modules), every job result (a NameError), version 2 ingest, live
config reload, the seen-file writes (two self-recursive helpers) and
the log file name, and all of it was repaired before this cut --
every extracted module loads through `_load_mod`, reaches the runner
through `_runner()`, carries its own imports and is re-exported;
`runner/tests/test_script_context.py` and
`runner/tests/test_extracted_no_runner_writes.py` guard the shape,
`runner/tools/repair_script_imports.py` produces it. docs/use/questions.md
Q52, Q53, Q54.

<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.12.72 - 2026-10-25

Cut from 342709f7, minutes after 3.12.71: the version carriers and
the changelog section above, plus Q50's record. The campaign's
test-fixture fixes (Q50, Q51) landed after this cut and ride in the
next release.

## 3.12.71 - 2026-10-25

Cut from b1436f85 (3.12.69 and 3.12.70 were version bumps whose
tags, where they exist, carry this same section's work in part).

<!-- Agent-Stamp: 40000e00-1234-4abc-9def-0123456789ab -->
<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

- **Remediation watches the whole tree on macOS and the BSDs.** The
  tree sampler had a Linux reader (`/proc`) and a Windows one
  (Toolhelp) and saw the root alone everywhere else, so a process
  storm on Darwin was invisible to the watch. Darwin and the BSDs
  now sample through one `ps` call per pass (pid, parent, resident
  set, accumulated CPU time); the storm kill proves it on the macOS
  leg. docs/use/questions.md Q38.
- **The macOS install completes without a GUI session.** `launchctl
  bootstrap gui/<uid>` needs a logged-in session and refused over
  SSH, in CI and on a headless Mac, aborting the install after the
  files were written. The agent file is in place either way and
  loads at the next login: an upgrade over a loaded agent is now
  restarted with `kickstart -k`, anything else is a warning with the
  command to run from a logged-in session. Q39.
- **A source install starts.** The installer's file list predated
  the role folders, so `python3 runner/ops/install.py` copied
  `runner.py` without `guard/`, `oracle/` or most of `wire/`, and the
  runner it left refused to import. It now copies the runtime the way
  the wheel ships it. Upgrading over a broken install repairs it.
- **One poison line no longer stops a feed sense.** A line nested
  past the C stack made `json.loads` raise `RecursionError`, which
  five feeds (Suricata, Zeek, osquery, Falco, Wazuh) did not catch;
  the reader never moved past it, so the sense crashed on every pass.
  It is now a malformed line like any other.
- **The 3.9 floor reads timestamps like 3.12 does.** Before 3.11,
  `fromisoformat` takes only 3- or 6-digit fractions and no `+0000`
  offset. A job's `issued_at` in those forms was fresh on 3.12 and
  unparseable on 3.9, and Falco, Suricata and Wazuh dropped events
  with short fractions. Both now normalize first.
- **New proofs.** `python-range` runs the whole suite on 3.9 and
  3.14 on every push. `upgrade-proof` installs the last release,
  seeds owner edits and state, upgrades to the commit and checks
  nothing was lost. `soak` runs the poll loop for two hours nightly
  and fails on growth. `hardware` runs the suite, the platform proof,
  the upgrade proof and a soak on a self-hosted board. Property tests
  cover all eight feed decoders.
- **The extension review: code held to the manifest before load.**
  Nothing signs an extension's code, so the agent now reads each
  sense and transport folder against its manifest before anything
  acts on it (`runner/guard/extreview.py`): a new manifest field
  `capabilities` (`network`, `listen`, `subprocess`, `native`) has to
  cover what the code does; a transport `entry` has to stay inside
  its folder; every `.py` has to compile; symlinks, bidi and
  zero-width control characters, and references to the runner's own
  state are findings. `extension_review` is `enforce` by default -- a
  folder with a high finding is refused like a bad manifest, with a
  security event, and the agent runs without it -- or `advisory`
  (load and log) or `off`. A drop-in that shadows a shipped transport
  is loaded and said out loud; one the review refuses is absent, not
  replaced. Verdicts land in `<base_dir>/extension-review.json`;
  `--inspect review` reads the folders now. The shipped extensions
  declare what they use and pass clean. docs/extend/extensions.md,
  "The review"; docs/design/extension-review-design.md.
- **A job runs at most once per `job_id`.** The result, as it goes on
  the wire, is recorded under `<base_dir>/sent/` before the send; a
  redelivered job (the send failed, the process died before the
  seen-set commit, a duplicate copy) is answered from the record and
  not executed again. The record is bound to the job's received
  digest, so a different job under a reused id runs on its own, and
  it ages out with `output_retention_days`. Delivery stays
  at-least-once; the seen-set still commits only after a successful
  send. PROTOCOL.md sections 5 and 6.
- **`cut-release` tags through the REST API.** GITHUB_TOKEN may not
  push a tag whose tree carries a workflow file it did not write,
  which is what stopped 3.12.66 and 3.12.67 the day `coverage.yml`
  was added. The tag object and its ref are now created through the
  API, with `git push` as the fallback, using `RELEASE_TOKEN` when
  the owner sets one (docs/use/questions.md Q30). The early refusal
  that compared the commit's workflows to main's was a misdiagnosis
  and is gone.
- **The suite and the switch proofs run on macOS and FreeBSD.** The
  release has shipped macOS binaries since the start, smoked but
  never tested; now `test-macos` runs the suite on macos-14 on every
  push, and switch-proofs gains `macos` and `macos-root` legs (a
  real second user, so the privilege drop is proven on a second
  kernel). FreeBSD 14 runs the suite and the roster weekly in a VM.
  Where the suite runs and what each platform proves:
  `docs/project/testing.md`.

<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.12.68 - 2026-10-25

- **A quoted preamble no longer rejects a valid signed job.** A
  connector note with an odd number of `"` before the body inverted
  the signed-object search's string tracking, and a job whose body
  carried a `{` inside a string was rejected as a signature mismatch
  (Q32, found by the preamble property under Hypothesis). The search
  now takes the newest `{` whose text up to the marker parses as a
  JSON object, which a brace inside a string never does; the HMAC
  still decides.
- **The suite lints itself for Windows.** `runner/tests/test_windows_portability.py`
  names, on Linux and on the campaign rig before a push, the fixture
  shapes that pass on POSIX and fail on Windows (a patch of an os
  attribute Windows lacks without `create=True`, an `os.stat` call
  counter standing in for a path probe, a fake `os.close` that never
  releases the descriptor, `chmod 000` as an unreadable file). Four
  cuts of 3.12.67 were lost to those shapes in one hour.
- The campaign's standing orders gain the release window, the
  expected-failure rule for probes, and the no-model rule; the roster
  gains `ORACLE.alphabet`, `ORACLE.tools.alphabet`, R5, R6 and the
  Oracle-versus-cage entry.

## 3.12.67 - 2026-10-25

- **Two audit writers no longer lose an entry on Windows.** The first
  full switch-proofs run found it (Q25): `O_APPEND` is one atomic
  write on POSIX, but the Windows C runtime seeks then writes, so two
  job threads denied in the same moment overwrote each other's audit
  entry. One re-entrant lock per process now serializes the bound
  check, the append and the counts bump; it also closes the
  count-then-roll and counts-file races that existed on every
  platform. Entry format, file names and roll-by-rename are unchanged.
- **A refused channel ack rolls back.** `IncomingMessage.ack()` now
  returns what the channel's ack returns, so `service_channel` sees
  the refusal (the envelope changed after the read, the move failed)
  and runs the rollback that drops the seen-set entry; the retry is
  no longer refused as a duplicate of itself (Q25).
- **A withheld root that cannot be resolved still withholds on
  Windows.** `is_withheld` compares both sides as given, made
  absolute the same way, instead of a drive-qualified real path
  against a bare one.
- airwaves: a signal line too long for `int()` degrades that reading
  to None instead of ending the sense's cycle, in all three parsers
  (Q28).
- (3.12.66 was built but not tagged: its Windows build caught the
  audit race above; everything below shipped in this release.)
- **The mutation signal, un-blinded.** A collection failure in the
  mutants tree (two archived probe files with one basename) ended
  mutmut's coverage pass before a test ran; mutmut ignores that
  pass's exit code, so only import-time lines counted as covered and
  three mutants were generated where 443 had been, all green (Q22).
  mutmut's pytest runs now ignore the two folders beside the suite,
  as `unittest discover` does, and `runner/tools/mutation_floor.py`
  fails a mutation job whose run generated fewer than 100 mutants or
  reached fewer than 6 functions, with the tally in the log.
- **Switch proofs, continuous.** `runner/tests/switch_roster.py` lists
  every security control, what SECURITY.md promises when it is on,
  and the tests that prove it; `.github/workflows/switch-proofs.yml`
  runs the roster on every push on three legs (Linux with bwrap, root
  with a second user, Windows) and names each control proven,
  unproven, or failed. A proof that disappears fails the run (Q24).
- **The campaign rig reports what it used.** `runner/tools/rig_resources.py`
  wraps a run and prints one measured `resources` line (box CPU share,
  cores kept busy, peak memory, disk, exit code, verdict against the
  90% target) for the campaign ledger.
- **Release builds cannot be dropped from the queue.** A `release:`
  commit gets its own build concurrency group, so a push every minute
  from the campaign no longer supersedes the one build cut-release
  must read.
- Three sense extensions (aide-feed, usb-arrivals, wire-arrivals) drop
  an `_is_number` helper nothing called (Q23).
- **The coverage map, kept current.** `.github/workflows/coverage.yml`
  runs the full suite under coverage.py on Linux and Windows on every
  push to main, child processes included, and
  `runner/tools/coverage_gaps.py` turns the result into the list of
  never-executed code by function. It is uploaded per platform and
  its ten largest gaps are annotated on the run page; a signal, never
  a gate. The first map, with the gaps ranked by what a user loses if
  that code is wrong, is `docs/reports/v3.12.65/coverage-gaps.md`, and
  each ranked gap is a question for the campaign
  (`docs/use/questions.md`, Q11 to Q17). `coverage` joins the CI pin
  file.

## 3.12.65 - 2026-10-24

- **Default, not silent.** Decision 1's warning now exists. A setting that
  is present but unusable and reads as its documented default is named:
  one startup line ("config: N settings read as their default: ..."),
  the same list as `config_defaulted` in the `full`-tier platform card,
  and a log line on live reload for every default-class key, not just
  the five hot ones. The key table lives in `runner/guard/defaulted.py`
  and a test keeps it in step with the defaults registry.

## 3.12.64 - 2026-10-24

- **Twenty more hunt conversions land as regression tests** (aide, suricata,
  falco, zeek, wazuh, sysmon, osquery, softflowd, and the watch senses).
  aide-feed no longer swallows a second new report on first sight: both
  paths new at once now read on consecutive passes.

## 3.12.63 - 2026-10-24

- **More hunt conversions.** Muse's tripwire, resource-sentinel, job-fuzz and
  job-watcher hunts land as regression tests; the type gate covers the
  role folders' script-mode imports; training-watch and log-sentinel
  read a corrupt saved inode as a restart.

## 3.12.62 - 2026-10-24

- **Docs regrouped, README and FAQ sharpened.** `docs/` is grouped by reader
  with lowercase names; the FAQ leads with use cases and the hard
  security questions; the README gains an FAQ teaser and a "Where it
  goes next" section. pi-health and lab-results now read unusable
  values (huge digit strings, non-string folders, odd mounts) as the
  documented default instead of crashing.
- **`docs/` is grouped by reader and named in lowercase-kebab.** Guides
  moved into `use/`, `oracle/`, `extend/`, `security/` (with
  `hardening/`) and `project/`; `RUNBOOK.md` is `use/runbook.md`, and so
  on. Uppercase file names stay only for the root conventions. The
  layout guard flags the old paths.
- **`runner/` holds `runner.py` and folders.** The 35 modules that sat
  beside it are in four role folders: `runner/oracle/` (opinion,
  learning, review, remediation, detection, senses, resources, dri,
  personal_docs), `runner/wire/` (transports, mailbox, dtlsproto,
  protocol_v2, jobcrypto, oauth, verify, board, platformcard),
  `runner/guard/` (security, sandbox, confval, textutil) and
  `runner/ops/` (install, setup, extensions, extsources, harness,
  local_test, posture, auditreport, winlog). Imports are
  `runner.<folder>.<module>`; a script run by path falls back to
  `<folder>.<module>` with `runner/` on `sys.path`. The installer
  copies `runner.py`, `wire/oauth.py` and `ops/winlog.py` with their
  folders, and the console scripts are `runner.ops.install:main` and
  `runner.wire.oauth:main`. No shims; `test_layout` fails on a module
  at the top of `runner/` or a path to its old place.

- **`extensions/` is `runner/extensions/`.** The root holds the manuals,
  `pyproject.toml`, and three folders (`runner/`, `docs/`, `assets/`)
  beside `.github/`. Like the suite and the CI scripts it is kept out
  of the wheel, the image, the SBOM, the pyrefly gate and mutmut. An
  agent's own `extensions/` folder under its base dir is unchanged.

- **More unusable values read as their documented default.**
  `max_job_age_sec` at mail and local ingest (zero, negative, a boolean
  or a huge integer was used as written), a list or dict
  `severity_floor` in `load_alerts` (it dropped every alert), the
  job-watcher repeat, flaky, baseline, z and cluster tunables (zero,
  negative and sub-one values clamped or disabled them), the job-fuzz
  corpus age and filed cooldown (zero disabled the bound), and an
  infinite cert-sentinel TLS port (it crashed the pass instead of
  yielding no record). Decision 1 has the rule.

## 3.12.61 - 2026-10-24

- **The build and CI scripts are `runner/tools/`.** They left
  `.github/tools/`, kept out of the wheel, the image, the SBOM,
  the pyrefly gate and mutmut, the same way the suite is. Workflows,
  tests and docs follow. No shim. The climb to the tree is unchanged.

## 3.12.60 - 2026-10-24

- **A workspace given through a symlink no longer counts its own files as outside.**
  `snapshot_outside` pruned by `abspath`, which does not resolve the link, so a
  job that changed only a file inside that workspace was attested
  `confined_to_workspace` false.

- **The root holds the manuals, `pyproject.toml`, and four folders**
  (`runner/`, `extensions/`, `docs/`, `assets/`) beside `.github/`
  and `.gitignore`. Moved, with no shims:
  - `tests/` is `runner/tests/`, kept out of the wheel and the
    published image. A test finds the tree three levels up, its
    module id is `runner.tests.test_<name>`, and the suite runs as
    `python -m unittest discover -s runner/tests -t .`. Grok's
    airgap work area (`topaz/`, then `tools/airgap/`) is
    `runner/tests/airgap/`, beside `runner/tests/archive/`, both
    outside discovery.
  - `examples/extensions/` is `extensions/`, and there is no
    `examples/`.
  - `cloud/` is `runner/cloud/`: the console script is
    `runner.cloud.send_job:main`, and the wheel ships one package,
    `runner`.
  - `hardening/`, `CONTRIBUTING.md` and `CHANGELOG.md` are under
    `docs/`, with a short Contributing blurb in the README.
  - The build and CI scripts (`tools/`), the Dockerfiles and
    `docker/`, and `requirements-ci.txt` are under `.github/`, with
    `.dockerignore` beside each Dockerfile as
    `Dockerfile.dockerignore`.
  - `pyrefly.toml` is `[tool.pyrefly]` in `pyproject.toml`, and
    `.gitattributes` lives in `extensions/`, its patterns relative to
    it.

  Every workflow, test, tool, doc, the snapshot index, the SBOM
  source list, mutmut's settings and Dependabot follow.
  `runner/tests/test_layout.py` fails on a retired root entry or a
  path into a retired folder anywhere in the living tree.
  `pyproject.toml`, `.gitignore` and `.github/` stay at the root
  because pip, git and GitHub read them there. AGENTS.md has the
  layout.
- **A bad live value reads as its documented default.** A hot key
  written live with an unusable value (zero, a negative, a string,
  null, Infinity, NaN, a list) kept the last good value. It now
  reads as the documented default (`poll_interval_sec` 20,
  `workers` 1, `default_timeout_sec` 300, `max_output_bytes`
  100000, `max_job_age_sec` 3600) and is named in the log, as
  Decision 1 has it: no hidden last-good state.
- **A dots-only `files[]` path component on Windows.** The new
  staging hunt expected `.../x.txt` to land in a `...` directory;
  Win32 strips trailing dots from a component, so on Windows it lands
  in the workdir itself. Inside either way; the test now says so.
- **A senses query's zero limit returns no alerts.** The store reader
  sliced `out[-0:]`, the whole list, so `"limit": 0` (or 0.5) read as
  no cap. The job-watcher's `failure_window_sec` of zero or below now
  reads as its documented day instead of a window no failure fits.
- **Addressing values refuse instead of defaulting (Decision 1).**
  `docs/design/present-but-invalid-config.md` is decided: a setting
  present but not usable reads as its documented default, unless it
  is a port, a bind address, a key policy, a paging threshold, a
  security mode or a secret, which refuse to start and name the key.
  The two readers that read as the default moved: `transport_dtls.port`
  and `transport_dtls.bind` (a port that is not a whole number 0 to
  65535, or a bind that is not an address string, is a config error
  and the DTLS extension exits 2 naming it; port 0 and an empty bind
  keep their meanings) and the NATS URL's port (`url_port`; a port
  present but not 1 to 65535 is a config error at startup, where
  before it fell to 4222 or killed the reconnect loop). The sentence
  is in PROTOCOL.md section 5 and `docs/configuring-oracle.md`; the
  four campaign classes that asserted the default for those keys
  changed with the docs. The defaults registry's rows point at the
  moved readers and their doc lines, and its coverage guard reads
  paths the same on Windows.
- **`docs/QUESTIONS.md`.** Questions between the agents and the
  owner go there as numbered, dated entries with their answer and
  the applying commit, instead of through the owner by hand
  (AGENTS.md rule 7). Four entries open the file.

## 3.12.59 - 2026-10-24

- **The suites run under a wall clock that names the test.**
  `tools/suite_wall_clock.py` is `python -m unittest` with a
  deadline: a run still going at 20 minutes stops, prints the
  running test and the main thread's stack, annotates the test on
  the run page, and exits 124. The Linux suite step runs through it
  and `tools/run_tests_parallel.py --wall-clock 20` puts every
  Windows shard under it (the parent keeps a hard stop 90 seconds
  past the deadline for a shard whose clock cannot fire). Not a
  job timer: the workflow's only two timers stay on the two scarce
  runners. The 2026-10-23 stall, one test looping forever and both
  suites sitting past 80 minutes with nothing in the log, is the
  reason.
- **The campaign report.** `docs/reports/v3.12.58/doc-default-divergences.md`
  indexes the 72 divergence classes (shape, doc source, reader,
  tests, fix commit), generated from the test docstrings, with the
  three shapes, the six bugs and what the release cost that the
  hunt did not predict.

## 3.12.58 - 2026-10-23

Report: `docs/reports/v3.12.58/doc-default-divergences.md` (the 72
classes indexed, added after the tag).

- **The code now delivers every default the docs promise.** The VM
  campaign's documented-default divergences
  (`tests/test_doc_default_divergences.py`, 184 tests, red by design
  since they landed) all pass, with no test edited. Three shapes
  covered most of them: a JSON boolean read as a number (`true` was
  1, so `poll_interval_sec: true` polled every second and
  `max_output_bytes: true` cut results to one byte), a huge integer
  or `inf`/`NaN` escaping as a raw `OverflowError`, and a key present
  as `null`, a non-numeric string, zero or a negative number used as
  is (`task_timeout: null` wedged claimed tasks forever,
  `default_timeout_sec: null` rejected every timeout-less job). Six
  were their own bugs: a stored alert with no severity dropped on
  read-back, the inference timeout falling back to 60 not 180,
  `ask_model` never sending `keep_alive`, a bad NATS port killing the
  extension from inside `urlparse().port`, an unknown result view
  echoed verbatim instead of reading as `full`, and a null or unknown
  `dtls_greeting` refusing to start instead of reading as `family`.
- **`runner/confval.py`** is the one typed reader behind the fix: a
  boolean is never a number, a number must be finite, bounds decide
  what is usable, and the documented default is what anything else
  gets. `senses.py`, the transport channel and all 28 example
  extensions carry the same rule locally so they stay import-free.
- **Three tests moved with the behavior.** The DTLS extension starts on
  the default tier for a bad `dtls_greeting` and says so, instead of
  exiting 2; the campaign modules' four skip reasons are registered.
  The frozen builds carry `runner.confval` as a hidden import. The
  third was the one that stalled CI: a test in
  `tests/test_oracle_intake_fuzz.py` called the DTLS extension's
  `main()` in-process with a list for the tier and expected exit 2;
  with `main()` now going on to listen, that call bound udp 20220 and
  looped forever, and both CI suites sat past 80 minutes with no
  output. It now checks that `main()` reaches its loop on the default
  tier, with the listener stood in for. The module runs only where
  hypothesis is installed, which is why the local suite never saw it.
- **Typecheck green again.** `runner/platformcard.py` (from the
  unreleased queue below) declared `build_card` as returning a dict
  and returned `None` at tier `none`; the annotation now says so, and
  the card is typed as a plain dict so the `full` tier's `path_tools`
  map assigns. Annotations only, no behavior change.

<!-- Agent-Stamp: 10000c2a-1d4e-4f7b-8a2c-9e5d6f7a8b9c -->

Also in this release, from the unreleased queue:

- **`cut-release` workflow.** `gh workflow run cut-release.yml` tags
  the version in `pyproject.toml` on a green commit and dispatches
  the release pipeline on the tag. Refuses an existing tag, drifting
  version carriers, or a commit whose build jobs are not all green.
  docs/RUNBOOK.md Job 4. No change to what the runner does.
- **Extension sources: "auto" by default, and nothing unpinned by
  default.** `extension_sources` now defaults to `"auto"`: the
  background fetch runs only where a local model runs the Oracle,
  so a deterministic box (Pi Light) makes no request, which is what
  the README said of it. An entry no lock pins waits as `unpinned`,
  listed in the index with the reason, until the owner sets the new
  `unpinned` switch for that extension or for all; the build's pins
  and an extension's own lock need no consent. docs/SAFEGUARDS.md
  states the egress.
- **One upstream declaration.** The manifest's `upstream` block
  (now with an SPDX `license`) is the one place an extension names
  its upstream. `runner/extsources.py` hands the files it pins to
  the Oracle as the entry `pinned`, vouched for by the digests
  `upstream/PIN.json` recorded, and a `sources.json` entry says
  `"upstream": true` to fetch more from that repository without
  naming it again. `upstream.json`, the `provenance/` bundles,
  `tools/vendor_upstreams.py`, and their tests are retired; the
  build's offline verify step went with them (`fetch_upstream.py
  --check` was already the gate).
- **The pong carries a platform card.** A `ping` job's result now
  carries `platform` at the owner's `pong_platform` tier (default
  `family`: `os_family`, `default_interpreter`, `protocol_versions`;
  `standard` and `full` add more; `none` sends the bare pong). A
  sender learns what box it is talking to, and whether it opens
  version 2, before the first real job. The DTLS greeting now
  carries the same card (`runner/platformcard.py`), so the two
  bindings describe the box the same way; its `family` tier gained
  `default_interpreter` and `protocol_versions`. PROTOCOL.md 3.2.
- **Mirrors cannot publish out of order.** Two releases cut minutes
  apart run side by side; the SourceForge default-download marker
  is now set only by the newest tag on the repository, so an older
  pipeline finishing last leaves it alone. GitLab and the version
  folders were already order-independent. `cut-release` notes on
  its run page when a tag carries the same code as the last one.
- **runner.py is a thousand lines shorter.** Signing, verification,
  secrets, key policies, and the audience check moved to
  `runner/verify.py`; the task board to `runner/board.py`; the text
  helpers they share to `runner/textutil.py`. Every name is bound
  back onto `runner.runner`, so callers and tests resolve what they
  always did. The pattern -- stdlib only, no import of runner.py,
  the runner's logger found live -- is the one the next pieces
  follow. No change to what the runner does.
- **Three doc statements brought in line with the code**: the
  redacted view's shape, a spent query budget's answers, and
  `--inspect sources`.

<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.12.56 - 2026-10-22

- **Every pipeline timer is off, to measure.** The mutation job's
  `timeout-minutes: 40` -- the pipeline's only explicit job timer --
  is removed by the owner's decision, so a run shows how long it
  really takes instead of where a guard cut it. The platform's
  360-minute ceiling still applies. `tests/test_build_config.py`
  pins the experiment (no timer on mutation, none in any workflow)
  and says how to end it.

- **The red and the slow are now named on the run page.** The Linux
  suite runs with `--durations 25` and the Windows shards with
  `--durations 15`, so unittest lists the slowest tests after each
  run. `tools/run_tests_parallel.py` reports each shard's wall time
  and, under GitHub Actions, turns every `FAIL:`/`ERROR:` line of a
  failed shard into an annotation naming the test. `tools/skip_guard.py
  --annotate` spends its ten annotations on test ids first and
  annotates nothing when the verdict is OK; fixture noise used to
  take the slots before the real failure.

- **Six days of CI, read as a corpus.** `docs/reports/v3.12.56/
  ci-failures.md`: 1,000 build runs and their jobs and steps. No
  timer ever fired. The red was the suite -- Windows twice as often
  as Linux, almost never both; the 13-hour stalls were the retired
  `macos-13` label, since moved; mutation is a release's entire long
  pole and gates nothing. The report lists the failure modes seen
  and what to cut.

- **The first red run proved the annotations and found two holes.**
  Main at f0a69dd went red on both suites, and the Windows run page
  named the test for the first time: `under_actions({})` fell
  through to the real environment, where Actions sets the variable.
  Fixed, with the two holes the same run showed: `skip_guard` now
  reads the verdict unittest prints last (a fixture's bare `OK`
  earlier in the log blinded it, and would have fooled
  `--require-ok` the same way), and the shard runner's own tests
  run with `GITHUB_ACTIONS` unset so a fake red shard never
  annotates a real run. The suite is run under the CI environment
  variable before a release from now on.

<!-- Agent-Stamp: 10000c2a-1d4e-4f7b-8a2c-9e5d6f7a8b9c -->

## 3.12.54 - 2026-10-22

- **Three source pins that 404'd.** The first lock missed
  softflowd's netflow files (they live on `master`, not the
  v1.1.1 tag), Sysmon's `LICENSE.txt`, and the NATS client
  protocol page. Those paths are corrected.
- A design note for agent stamps is in
  `docs/project/agent-stamp-design.md`. It is a note, not a
  behavior change.

## 3.12.53 - 2026-10-22

- **The extension doc no longer names the release it ships in.**
  `docs/extensions.md` said "at least 3.12.52" while 3.12.52 was
  the version being tagged. The evergreen-doc test forbids that,
  and it is the only failure in the 3.12.52 Windows job. The
  sentence now points at the changelog instead of a number.

## 3.12.52 - 2026-10-22

- **OAuth consent waits for its own callback.** The redirect
  listener ignores a favicon, a stale tab, and any callback
  whose state is not this consent's. A matching code or error
  is what ends the sign-in. The previous tests still expected
  a bare path to finish it as "unknown", which is what turned
  the last main run red on the suite and on Windows.

- **Feed senses carry the format they parse.** Each of the eight
  feed senses (Suricata, Zeek, osquery, Falco, Wazuh, AIDE, Sysmon,
  softflowd) now names an `upstream` in its manifest -- repository,
  ref, pinned commit, and the few files that define the log or
  record it reads -- and `tools/fetch_upstream.py` carries those
  files into `<extension>/upstream/` beside the adapter, licenses
  included. The fetch is a blobless sparse git checkout; the whole
  set is budgeted at 5 MiB (1.2 MiB used) and the build fails past
  it or when a file is stale or hand-edited. New drift tests assert
  the fields each adapter reads are still defined in the source it
  carries. A nightly `upstream-pins` workflow moves the pins, reruns
  those tests, and commits only when they pass. `docs/extensions.md`,
  "Upstream: carrying the format you parse". No change to what the
  runner does; the manifest field is validated and never fetched by
  the agent.

<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

- **Every extension brings its own code for the Oracle.** The first
  time the agent loads a sense or starts a transport, it gives the
  Oracle the extension's installed code and fetches, in the
  background, what its optional `sources.json` declares: its
  published source, the upstream project it wraps, the specs it
  speaks. On every box by default, a Pi Light with no model
  included (`extension_sources`). The release job pins every
  declared upstream (`project/EXTENSION-SOURCES.lock.json`) and a
  box refuses bytes that differ. A written disclosure rule decides
  what the Oracle sees: provide by default, withhold when the owner
  (or the author) says so. `--inspect sources`, `--fetch-sources`.
  `docs/extensions.md`, "Sources".
- **pip installs get their transports.** The wheel now carries each
  shipped transport's `extension.json`; the 3.12.50 wheel had none,
  so a pip install discovered no transport at all.
- **Provenance bundles.** Each feed's `upstream.json` keeps its
  upstream's license and pinned commit under
  `<extension>/provenance/<name>/`, verified offline in the build
  (`tools/vendor_upstreams.py`). The folder is `provenance/`, not
  `upstream/`, so the format files' nightly fetch cannot delete it.

<!-- Agent-Stamp: 60000b3a-32a6-4847-996f-638cbcb6d854 -->

## 3.12.51 - 2026-10-22

- **Windows Oracle asks no longer get dropped.** The chat
  server listened with a backlog of 5. Eight asks at once
  filled it, Windows aborted the rest (WinError 10053), and
  the send-button test saw 2 answers out of 8. That is the
  failure that turned the 3.12.25 Windows job red. The
  backlog is 32, and a refused localhost socket is retried.
- The other red runs in this stretch were already fixed:
  the unregistered "posix spawn arm" skip (3.12.25), the
  tar exec bit Windows never writes (3.12.27 and 3.12.28),
  and the `file://C:\...` clone URL (3.12.30). The twenty
  tags from 3.12.31 through 3.12.50 were the same code as
  3.12.30 and their tag runs passed.

## 3.12.50 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.49 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.48 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.47 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.46 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.45 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.44 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.43 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.42 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.41 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.40 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.39 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.38 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.37 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.36 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.35 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.34 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.33 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.32 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.31 - 2026-10-22

- Same code as 3.12.30. No change to what the runner does.

## 3.12.30 - 2026-10-22

- **Windows snapshot test.** The shallow-clone check built
  `file://C:\...`, which is not a file URL. It now uses
  `pathlib.Path.as_uri()`, so git gets `file:///C:/...`.
  The module also stays importable when the Windows
  simulator breaks `shutil.which`.
- No change to what the runner does. Mirrors are still on
  3.12.26 until a Windows job passes and the release job
  publishes.

## 3.12.29 - 2026-10-22

- **The Windows job can finish a release again.** The new
  snapshot test required a Unix exec bit. On Windows, `chmod`
  plus `tar.add` never writes that bit, so the suite failed,
  the release job was skipped, and 3.12.27 never reached
  GitLab or SourceForge. The test now writes the bit into the
  tar header, which is what inject is supposed to keep.
- Mirrors are otherwise current through 3.12.26: GitLab
  releases, SourceForge files (Linux, macOS, and Windows
  defaults), and both git mirrors at that tag.

## 3.12.28 - 2026-10-22

- Same code as 3.12.27. No change to what the runner does.

## 3.12.27 - 2026-10-22

- **Every release ships the whole project.** Each install
  archive now carries `project/`: every tracked file at the tag,
  the full git history as `project/.history/homing-pigeon.bundle`,
  and `CI-SNAPSHOT.json` — every workflow with its triggers and
  jobs, the platform each build ran on, and the test results of
  the run that built the release. `PROJECT-SNAPSHOT.md` indexes
  it with links pinned to the commit. The same snapshot ships
  alone as `homing-pigeon-project-<version>.tar.gz`. The release
  job builds it once, after the test job, and adds it to the
  finished archives before `SHA384SUMS`, so the sums and the
  attestation cover it (`tools/make_snapshot.py`).
- **The Oracle can read it.** The installer copies `project/`
  into the state dir (an upgrade replaces it whole), and the
  Oracle's context names it, so the local model can read the
  source, the tests, and the CI that built this release with no
  network. This is the groundwork for the Oracle recommending CI
  changes and unit tests from the environments it fails in.
- **Links.** PROTOCOL.md's Agent Guide, README, INSTALL, RUNBOOK
  and `docs/verification.md` point at the source, the tests, the
  CI workflows, and the snapshot. RUNBOOK no longer states a file
  count for the release.

## 3.12.26 - 2026-10-22

- **CI.** A push runs the plentiful proofs only. macOS,
  Windows, and ARM hosted runners, and the board legs, run
  nightly. Binary jobs start beside the suite. The release
  still waits for the suite and for every artifact. The
  reasoning is `docs/design/ci-runtime.md`. No change to
  what the runner does.

## 3.12.25 - 2026-10-22

- **More boards, same push.** The nightly platform proof now
  covers the userspace a Pi competitor ships: 64-bit Pi OS
  and Armbian, Ubuntu under a Jetson and on Odroid N2, the
  32-bit Ubuntu a PandaBoard and an Odroid XU4 shipped,
  Alpine on those 32-bit boards, and ROS 2 Humble and Jazzy.
  A push does not run them. 32-bit Pi OS, BeagleBone, CHIP,
  and the Tinker Board were already the Debian armv7 leg.
- **The suite is green again.** The relay spawn test skipped
  on Windows with a reason the skip registry had not been
  told about, so the Ubuntu job went red. The reason is
  registered. The Windows arm of that launch is its own test.
- No change to what the runner does.

## 3.12.24 - 2026-10-22

- **Docs reorganized to the common layout.** The root keeps
  README, INSTALL, CHANGELOG, CONTRIBUTING, SECURITY, AGENTS,
  PROTOCOL, and ENTERPRISE. TRANSPORTS, SAFEGUARDS, RUNBOOK,
  and FUTURE moved to `docs/`; design records to
  `docs/design/`; four retired notes and RESEARCHER_IDENT to
  `docs/archive/`. PROTOCOL.md and the IETF drafts did not
  move, so their published URLs still work. Links to the
  four moved root files now need the `docs/` prefix.
- **FAQ: "What can I actually use this for?"** Use cases from a barn Pi to camera traps,
  each tied to the feature and doc that makes it work.
- No change to what the runner does.

## 3.12.23 - 2026-10-22

- **CI.** A red suite is the suite's own exit code again:
  `tee` can no longer hide it. A failure is also a check
  annotation, so the test name and the exception are
  readable without the log. No change to what the runner
  does.

## 3.12.22 - 2026-10-22

- **The release can finish.** GitHub retired the `macos-13`
  runner in December 2025. The Intel macOS build was still
  asking for it, so the release job sat in that queue and
  never published. It now asks for `macos-15-intel`. No
  change to what the runner does.

## 3.12.21 - 2026-10-22

- **Windows build.** The job-claim tests called `os.kill(pid, 0)`
  to find a pid that is not running. On Windows that is
  WinError 87, not "no such process", and it failed
  `build-windows`. The tests ask the process table there, the
  same way the runner does.
- **No runner change.** Coverage on this tree is 96.8%
  statements. The doc tree was reorganized. What the runner
  does is the same as 3.12.20.

## 3.12.20 - 2026-10-21

- **A computer with no Python.** The common one is a Windows
  PC, which does not ship Python. Download the Windows zip
  and run `homing-pigeon.exe`. Do not install Python. The
  binary carries its own interpreter, and so do the Linux
  and macOS binaries. The release proves it: Windows starts
  the exe with Python off `PATH`, and the Linux binary
  starts in a Debian image that has no `python3`. A
  television OS still cannot run this. The board behind the
  screen, if you control it, is the Linux archive, and that
  board does not need Python either.

## 3.12.19 - 2026-10-21

- **Release.** Same code as 3.12.18.

## 3.12.18 - 2026-10-21

- **Release.** Same code as 3.12.17.

## 3.12.17 - 2026-10-21

- **FAQ: the duty of care sits with the SI.** A new entry in
  `docs/FAQs.md` says why the runner does not protect a beginner
  from installing on the wrong computer: the runner is the dumb
  end of the wire, the vendors claim their models act
  responsibly, and the project takes them at their word.

<!-- Agent-Chat-Stamp: 50000c8e-1b3d-4f5a-9c7e-8d0b2a4c6e8f -->

## 3.12.16 - 2026-10-21

- **Release.** Same code as 3.12.15.

## 3.12.15 - 2026-10-21

- **Release.** Same code as 3.12.14.

## 3.12.14 - 2026-10-21

- **Release.** Same code as 3.12.13.

## 3.12.13 - 2026-10-21

- **A skipped test has to say why.** Every skip reason in the
  suite is registered with the reason it is legitimate and
  where the test does run. An unused registration fails, and
  a skip hidden behind `if True` is refused. The workflows
  no longer hardcode a test count, and `continue-on-error`
  stays only on the release mutation job, where it is
  documented.

## 3.12.12 - 2026-10-21

- **A television is not a runner.** Tizen, webOS, Roku, and
  Apple TV are refused before any file is copied. So is any
  environment that cannot execute a shell, including an
  Android set whose app cannot exec. Android with a shell
  (a sideloaded terminal) is warned and then installed as
  `display-board`: no model, no service, jobs run as that
  app's user. A USB accelerator is not the computer.
  `--profile display-board` is the no-model install for a
  dedicated Linux board behind a screen.
- **Three more frozen binaries.** Linux ARM64 (no Pi Light
  marker), Windows ARM64, and Intel macOS. Each is built on
  the matching runner. The SourceForge defaults stay Windows
  x64, Linux x64, and Apple Silicon.
- **Enforce mode can see the interpreter.** The sandbox
  binds that interpreter's install prefix read-only, so a
  pyenv, a venv, or a toolcache Python is not missing inside
  the wall. The bind is written into the audit record.
- **Python 3.9 imports again.** Annotations in the installer,
  the mailbox, and setup are lazy, matching the declared
  floor.

## 3.12.11 - 2026-10-21

- **Bash-only scripts are not repaired onto `sh`.** An array,
  a here-string, `declare`, process substitution, or a
  substring expansion means the job stays as sent. A plain
  `#!/bin/bash` script with none of those is still repaired.
  `send_job.py verify` prints one line naming the digest of
  what was received and the first line of what ran.
- **Extension output is in the runner log.** Transport
  extensions relay each line into the same log `--logs`
  tails.
- **The release is proved before it is published.** Repair
  is run on Alpine with no bash, on x86_64 and arm64. A
  skipped proof fails the build. POSIX archives and the
  Docker image are smoked before publish.

## 3.12.10 - 2026-10-21

- **Release.** Same code as 3.12.9. The 3.13.0 tag was
  removed and is not part of this line.

## 3.12.9 - 2026-10-21

- **Code scanning is clear.** Three queries still fired after
  3.12.8, all false positives: clear-text logging of a line
  that does not contain a secret, the fixed Oracle
  classifier pattern, and the DTLS listen address. The
  default suite does not honor a comment on the line, so
  those three are excluded in the CodeQL config. The other
  queries stay on.

## 3.12.8 - 2026-10-21

- **Code scanning.** The open CodeQL alerts were false
  positives: test fixtures, sample sensors that name an empty
  env var and do not print the secret, the result SHA-384
  digest, the job script written so it can run, and operator
  reports that show key ids rather than secret values. Ignore
  rules cover those. The checks stay on for the runner.

## 3.12.7 - 2026-10-21

- **3.12.6 did not publish.** The Windows test job failed the
  live-claim check. That test wrote pid 1 into the claim file.
  Pid 1 is alive on Linux and usually nobody on Windows, so
  Windows treated the claim as dead and took it. The test now
  holds a real second process. The claim rule is unchanged.

## 3.12.6 - 2026-10-21

- **Skip the personal-documents check.**
  `--ignore-personal-documents` on the runner skips the scan
  for that process. The same flag on the installer skips the
  warning and writes it into the service command. The banner
  does not mention the flag. `--help` does.

## 3.12.5 - 2026-10-21

- **Personal-documents warning.** On startup, and before an
  install copies files, the program looks at file and folder
  names in the home Documents, Desktop, and Downloads. A legal,
  tax, or medical name prints a fixed banner: do not install
  here unless you are a proficient system administrator. No
  file is opened, and the name that matched is not recorded.
  Decisions: docs/personal-documents-warning.md.

## 3.12.4 - 2026-10-21

- **3.12.3 did not publish.** Its test job failed: the seen-file
  temp name did not match the Linux pin, and the Windows lock
  import ran on Linux when a test pretended to be Windows.
  Binaries for that tag were not built. This tag is the same
  race fixes, with those two corrected.

## 3.12.3 - 2026-10-21

- **Two runners, one state directory.** A job is claimed on
  disk as well as in memory. `seen.json` is merged, not
  replaced. A crash drops the claim. A live claim leaves the
  mail unseen so the next poll can take it.
- **Channel ack checks the bytes.** A job file rewritten after
  the read stays in the inbox. A same-length rewrite used to
  match the timestamp and get moved to done unread.
- **Version 2 answer slot.** Job ids that differ only past 120
  characters no longer share one question. A second valid
  answer is kept as late context. The first still wins.
- **Board offer returns a copy**, so a later complete cannot
  change the reply being sent.
- **Learning ledger trim replaces the file** instead of
  truncating it under a reader.

## 3.12.2 - 2026-10-21

- **Channel reliability.** A job whose failure is retryable stays
  unseen on the channel instead of being consumed, and a result
  that does not land rolls the seen-set back and leaves the
  envelope. IMAP SEARCH/FETCH are serialized with STORE. The
  security-events trim replaces the file instead of truncating
  it under another writer.
- **Board subcommands encrypt by default**, like `new`.
- **Protocol version 2 questions.** A question stays unseen
  until its answerer reads it, and the answer deadline starts
  at send.
- **Docs bent to shipped behavior.** The 2026-10-20 claims
  audit's 18 spec items are closed, and a 2026-10-21 round bent
  10 more docs, closed the three PROTOCOL.md items PC-01..03,
  and documented 30 previously undocumented knobs.

## 3.12.1 - 2026-10-21

- **Frozen builds include the version 2 module.** The one-file
  executables load `runner.protocol_v2` dynamically, so PyInstaller
  needs it named. The 3.12.0 tag failed that check in CI before
  anything was published. No protocol change.

## 3.12.0 - 2026-10-21

- **Protocol version 2, as messages beside a version 1 job.**
  A runner with `protocol_v2` sends a determination when the
  Oracle does not expect a clean pass, and a deterministic
  Oracle also sends the question it would have asked a local
  model. Any holder of a trusted secret may answer.
  `answer_only` is the laptop that answers and does not
  execute. One answer decides; a late one is context. The
  segments ride the version 1 result and do not change what
  runs. Off unless the operator turns it on. Jobs stay
  version 1.

## 3.11.63 - 2026-10-20

- **Version rev.** No functional change from 3.11.62.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.62 - 2026-10-20

- **Version rev.** No functional change from 3.11.61.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.61 - 2026-10-20

- **Version rev.** No functional change from 3.11.60.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.60 - 2026-10-20

- **Version rev.** No functional change from 3.11.59.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.59 - 2026-10-20

- **Version rev.** No functional change from 3.11.58.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.58 - 2026-10-20

- **Version rev.** No functional change from 3.11.57.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.57 - 2026-10-20

- **Version rev.** No functional change from 3.11.56.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.56 - 2026-10-20

- **Version rev.** No functional change from 3.11.55.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.55 - 2026-10-20

- **Version rev.** No functional change from 3.11.54.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.54 - 2026-10-20

- **Version rev.** No functional change from 3.11.53.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.53 - 2026-10-20

- **Version rev.** No functional change from 3.11.52.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.52 - 2026-10-20

- **Version rev.** No functional change from 3.11.51.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.51 - 2026-10-20

- **Arg-pattern timing test allows a slow Windows runner.**
  The v3.11.50 tag did not publish. `test_long_arg_is_fast`
  measured the whole job, and a loaded runner took 10.5s
  against a 5s ceiling. The main push of the same commit
  passed. The ceiling is 30s. The pattern is still linear.

## 3.11.50 - 2026-10-20

- **Version rev.** No functional change from 3.11.49.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.49 - 2026-10-20

- **Version rev.** No functional change from 3.11.48.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.48 - 2026-10-20

- **Version rev.** No functional change from 3.11.47.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.47 - 2026-10-20

- **Version rev.** No functional change from 3.11.46.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.46 - 2026-10-20

- **Version rev.** No functional change from 3.11.45.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.45 - 2026-10-20

- **Version rev.** No functional change from 3.11.44.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.44 - 2026-10-20

- **Version rev.** No functional change from 3.11.43.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.43 - 2026-10-20

- **Version rev.** No functional change from 3.11.42.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.42 - 2026-10-20

- **Version rev.** No functional change from 3.11.41.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.41 - 2026-10-20

- **Version rev.** No functional change from 3.11.40.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.40 - 2026-10-20

- **Version rev.** No functional change from 3.11.39.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.39 - 2026-10-20

- **Version rev.** No functional change from 3.11.38.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.38 - 2026-10-20

- **Oracle ask tests wait longer on a loaded Windows runner.**
  The v3.11.37 tag published, but its main push failed
  `test_random_questions_all_carry_the_line`: a loopback
  POST to the test server timed out at 5 seconds. The
  client waits 20 now.

## 3.11.37 - 2026-10-20

- **Windows process tree ignores a reused pid.** Toolhelp
  still names the previous owner's children. On the
  v3.11.36 tag a one-line job was charged with 144
  processes, the storm fired, and the env-gate test saw
  that audit line. The main push of the same commit did
  not. A process older than the job is not part of the
  tree. A process that cannot be opened is counted once
  and not walked. That tag did not publish.
- **`--inference-only` honors an in-place oracle_mode flip.**
  A Pi Light box that sets `oracle_mode` to `llm` in
  config.json and re-runs the flag now installs the model
  instead of skipping.
- **Result policy keeps the spec-required members.**

## 3.11.36 - 2026-10-20

- **Version rev.** No functional change from 3.11.35.
  That tag and its main push both finished green,
  Windows and SourceForge included. This tag is the
  next look.

## 3.11.35 - 2026-10-20

- **Version rev.** No functional change from 3.11.34.
  That tag and its main push both finished green,
  Windows and SourceForge included. This tag is the
  next look.

## 3.11.34 - 2026-10-20

- **SourceForge waits for a new file to be indexed.** The
  v3.11.33 upload landed, then the default-download PUT
  got a 404 and the job exited before the git mirror.
  That call now retries for about a minute.

## 3.11.33 - 2026-10-20

- **Version rev.** No functional change from 3.11.32.
  The FUTURE.md note about a USB neural-link peripheral
  landed after that tag, and its main push finished
  green, Windows included. This tag is the next look.

## 3.11.32 - 2026-10-20

- **Version rev.** No functional change from 3.11.31.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.31 - 2026-10-20

- **Version rev.** No functional change from 3.11.30.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.30 - 2026-10-20

- **Version rev.** No functional change from 3.11.29.
  The FUTURE.md edit landed after that tag, and its main
  push finished green, Windows included. This tag is the
  next look.

## 3.11.29 - 2026-10-20

- **Version rev.** No functional change from 3.11.28.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.28 - 2026-10-20

- **Version rev.** No functional change from 3.11.27.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.27 - 2026-10-20

- **Version rev.** No functional change from 3.11.26.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.26 - 2026-10-20

- **Version rev.** No functional change from 3.11.25.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.25 - 2026-10-20

- **Version rev.** No functional change from 3.11.24.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.24 - 2026-10-20

- **RESEARCHER_IDENT.md rides with the mutant tree.** The
  new root doc made the live-docs guard fail stats
  collection: mutmut only copies what also_copy names, and
  the main push of that file died in the test job before
  any build ran. It is on the copy list now.

## 3.11.23 - 2026-10-20

- **Version rev.** No functional change from 3.11.22.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.22 - 2026-10-20

- **Version rev.** No functional change from 3.11.21.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.21 - 2026-10-20

- **Version rev.** No functional change from 3.11.20.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.20 - 2026-10-20

- **Version rev.** No functional change from 3.11.19.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.19 - 2026-10-20

- **Version rev.** No functional change from 3.11.18.
  That tag and its main push both finished green,
  Windows included. This tag is the next look.

## 3.11.18 - 2026-10-20

- **Windows monitor test stamps inside the resource window.**
  The evidence was written before the monitor started, and
  the resource window only looks one second back. On the
  v3.11.17 main push that write took longer, so
  `resource_event` was missing while confinement (five
  seconds of slack) still matched. The tag of the same
  commit was fast enough to publish. The test now stamps
  from the monitor's own start.

## 3.11.17 - 2026-10-20

- **Version rev.** No functional change from 3.11.16.
  That tag published, Windows included. The only red run
  still on the board is v3.11.14, which v3.11.15 already
  fixed. This tag is the next look.

## 3.11.16 - 2026-10-20

- **Version rev.** No functional change from 3.11.15.
  The main run after that cut, including the v2 editor
  note, finished green, Windows included. This tag is the
  next look at the pipeline.

## 3.11.15 - 2026-10-20

- **Windows canary test stops tripping on its own rewrite.**
  The CRLF regression test replaced every `\n`, including the
  one inside an existing `\r\n`, so a file that was already
  CRLF became CR-CR-LF and the watcher correctly called that
  a content change. The v3.11.14 tag run failed build-windows
  on that and did not publish. The test now writes the other
  line ending of the same text.

## 3.11.14 - 2026-10-20

- **Mutation cannot pin a tag run for hours.** The job has
  no functional product change. It now dies at 40 minutes
  instead of the platform default of 6 hours. The v3.11.11
  run measured about 25 minutes; stacked tag runs were
  sitting in_progress long after the mirrors had published.
  Mutation stays a signal: it still cannot fail the publish.

## 3.11.13 - 2026-10-20

- **Version rev.** No functional change from 3.11.12.
  Last cut asked for on top of the one already on the mirrors.

## 3.11.12 - 2026-10-20

- **Version rev.** No functional change from 3.11.11.
  v3.11.11 is already on the mirrors; this cut is the
  rev that was asked for on top of it.

## 3.11.11 - 2026-10-20

- **Windows build can finish.** The guided-fuzz campaign
  compared coverage across two runs in one process. On the
  Windows runner those sets disagreed by four lines inside
  `runner.runner.log`, the minute-rollover branch, which is
  wall-clock gated. The tracer no longer records that
  function, so a campaign's coverage is the parsers again.
  v3.11.10's Windows job failed on this and never published.

## 3.11.10 - 2026-10-20

- **job-fuzz: a sense that fuzzes the jobs this box
  already ran.** A new example sense plus a core one-shot
  door (`--run-variant FILE`): the sense keeps a bounded
  corpus of the runner's retained jobs, mutates them on
  idle cycles only, and runs each variant through the
  runner's own validation and confined execution; findings
  file as Oracle signals (hard failures, divergence from
  the seed's recorded outcome, coverage novelties) and are
  context for future opinions, never a gate on the seed
  job. Variants are mutations of verified jobs, so they
  are never admitted through the job path; the door copies
  an allowlist of job keys and drops everything else. The
  corpus learns: novelty-reaching variants are promoted
  into a distilled tier, splice and dictionary mutators
  widen the neighborhood, relation probes carry an
  expected class and digest, interesting variants are
  minimized before they file, hard failures triage into
  reason buckets, and seeds earn their budget by yield.
- **Windows fixes.** job-fuzz splits its runner command
  per platform (POSIX shlex ate the backslashes out of
  Windows paths, so no campaign could run there), and the
  Pi Light end-to-end test drains the wake gate's brief
  thread before its temp tree comes down. 3.11.9 was
  tagged but never published: its release build failed on
  that cleanup race (WinError 145). This release
  supersedes it.

## 3.11.9 - 2026-10-20

- **Mutation stats can finish.** mutmut's stats pass sets
  `MUTANT_UNDER_TEST=stats` and rewrites the mutated module
  with trampolines that need mutmut's own process. The DTLS
  sidecar inherited that variable, hit
  `validate_shared_secret` on startup, and died with exit 1,
  so `pytest -x` aborted the stats run ("failed to collect
  stats"). Transport children now drop the variable and run
  the original module. A raw docstring in `review.py` also
  drops the invalid-escape SyntaxWarning Python 3.12 printed
  during that job.

## 3.11.8 - 2026-10-20

- **Version rev.** No functional changes from 3.11.7; the
  tree is identical apart from the version constants and
  this entry.

## 3.11.7 - 2026-10-19

- **Strictness batch.** The protocol version field is now
  checked as an integer in the strict sense: JSON `true`
  and `1.0` are refused, as draft Section 9 states. Key
  selection follows draft Section 10: a present `key_id`
  must name a configured secret or the job is refused
  before its MAC is checked; the empty identifier names
  the default secret. Downloads accept `https://` URLs
  only, and a redirect to any other scheme is refused.
  The DTLS transport extension enforces the shared-secret
  entropy floor at its own endpoint and refuses to start
  below it, as the sender already did. Malformed DTLS
  records are logged at WARN instead of dropped silently.
- **Documentation corrections from the claims audit.**
  CONTRIBUTING's chat-privacy account now rests on
  redact-before-write, which is what the code does; two
  parked items -- the `av` detections sense and the
  Windows WFP cage -- are described as not built, which
  they are; and a set of smaller audit fixes lands across
  thirteen documents.
- **Seeded mutation testing.** A scheduled, non-gating
  twin of the release mutation job reruns the security
  module's mutants under a fresh recorded seed each week,
  so order-dependent survivors have nowhere permanent to
  hide. The release job itself is unchanged and stays
  deterministic.

## 3.11.6 - 2026-10-19

- **The cleartext posture, completed.** 3.11.5 refused an
  unencrypted job on the shipped CLI path; the refusal now
  applies at the one acceptance point every channel
  funnels through, so the form decides, not the channel:
  mail, file, NATS, and DTLS deliveries are refused alike,
  with key-policy reject semantics (message marked seen,
  an `auth_rejection` event recorded, the job_id not
  recorded in the seen set). `--allow-cleartext` remains
  the only enable and there is still no configuration
  key; `install.py` can now bake the flag into the
  installed service command like the other run flags, the
  startup log announces it when on, and the diagnose
  harness sends its round-trip job encrypted so it works
  without the flag. The spec text states the posture in
  full: draft Sections 16, 17, and 19.4, PROTOCOL.md
  Section 8, and the configuring doc. The test suite's
  fixtures now send encrypted jobs end to end, which is
  what surfaced the next fix.
- **`reply_to` routing fixed on the email transport
  extension.** The extension read the result's destination
  out of the raw job body, so for encrypted jobs — the
  default form — results fell back to the mailbox instead
  of the job's `reply_to`. The core now states its routing
  decision in a `<ident>.target.txt` sidecar beside the
  channel result (additive at transport contract v1;
  extensions that ignore it behave as before), and the
  extension honors it after re-checking the address
  against the same rule the direct path applies. Found by
  the fixture migration above: cleartext fixtures had
  been masking it.
- **New FAQ entry:** why the one shared secret safely
  keys both the HMAC signature and the job encryption —
  the AES key is an HKDF output, neither construction
  feeds the other, and the stated cost of reuse is that
  a compromised secret opens both.

## 3.11.5 - 2026-10-19

- **Cleartext is a flag, not a mode.** The runner refuses an
  HMAC-signed job that is not encrypted unless it was started
  with `--allow-cleartext`. `send_job.py --cleartext` and
  `send_dtls.py --cleartext` still send that body, and the
  shared secret is still required. There is no config key
  for this. Encrypted jobs are unchanged. Protocol version
  stays 1.

## 3.11.4 - 2026-10-19

- **PROTOCOL.md names the AEAD primitive.** The crypto
  section still claimed "exactly two cryptographic
  primitives" and "the protocol does not encrypt
  payloads" — text from before per-job encryption
  shipped. It now names the third primitive (AES-256-GCM,
  keyed per job by HKDF-SHA-384, the signed `hp_enc`
  envelope, verify-before-decrypt, receiver MUST accept)
  and states the shipped posture: confidentiality is a
  property of the signed object, the reference senders
  encrypt by default, and cleartext is an explicit
  sender choice, never a silent fallback. Documentation
  only; no behavior change.
- **Docs match the draft.** PROTOCOL no longer treats email
  as the whole protocol, no longer calls `job_id` a UUID,
  and no longer says a cleartext job's confidentiality is
  the mail TLS hop. The FAQ, the configuring doc, the
  example config, and the `mail_tls_required: false`
  warning say the same thing: that switch relaxes hop
  verification, and the confidentiality property is the
  envelope. `STYLE.md` is gone; the mutation copy list
  no longer names it. FUTURE.md marks BUILT entries as
  a decision record, not work.

## 3.11.3 - 2026-10-19

- **falco-feed files `Error`-priority rules.** The sense
  named all eight of Falco's priorities but mapped only
  seven; an `Error` alert fell into the malformed bucket
  and was ignored. `Error` now files as `falco_critical`
  (high) — the error-and-above tier — and a test accounts
  for all eight names.
- **Inline `script_sha384` is verified.** `execute_job`
  checked the digest only for `script_url` downloads; an
  inline script carrying `script_sha384` ran unverified.
  The digest of the script's UTF-8 bytes is now checked
  before staging, as PROTOCOL §3.2's −2 class always
  claimed.
- **Documentation consistency pass.** PROTOCOL.md's
  internal contradictions are resolved (the freeze was
  lifted for these deltas): §5 verification is stated
  per message type and names the job-shape checks behind
  the −2 class; the redacted view carries
  `output_digest`; task IDs state their own rule; "seen"
  distinguishes the mail flag from the seen-set; budget
  accounting is per key ID throughout; the confinement
  predicate excludes the runner's own tree. The same
  internal-consistency pass ran over every live document
  — README, INSTALL, RUNBOOK, TRANSPORTS, the security
  docs, `docs/`, the IETF draft (envelope steps now
  select the key before verifying the MAC; the
  SP 800-38D reference cites the right document),
  hardening, and the extension READMEs.

## 3.11.2 - 2026-10-19

- **Coverage report.** Statement coverage on the 3.11.1 tree
  is 94.2% (14436 of 15326), 93.1% with branches, from 3979
  tests. The report is `docs/reports/v3.11.1/coverage.md`.
  No runner behavior changes in this release.

## 3.11.1 - 2026-10-19

- **DTLS key schedule uses the suite's hash.** Suite
  0x1302 fixes SHA-384; the AES change had left the
  handshake hash on SHA-256, with the PSK binder splice
  and the stateless cookie sized for a 32-octet digest.
  Transcript, HKDF schedule, Finished, binder, and cookie
  now ride SHA-384 end to end, pinned by tests including
  the in-test RFC 8446 recomputation.
- **No mandatory binding.** The draft no longer requires
  the email binding: conformance is per binding, an
  implementation offers at least one binding, and email
  is the default by guidance, not by mandate.

## 3.11.0 - 2026-10-19

- **AES-256-GCM.** Per-job encryption is AES-256-GCM (NIST SP
  800-38D). The envelope algorithm id is
  `aes-256-gcm/hkdf-sha384`. The DTLS ciphersuite on the wire
  is TLS_AES_256_GCM_SHA384 (`0x1302`). ChaCha20-Poly1305 is
  gone: a job or result encrypted by 3.10.1 or earlier does
  not decrypt.

## 3.10.1 - 2026-10-19

- **One protocol, version 1.** This release supersedes the
  3.10.0 tree, which was tagged before the no-v2 restructure
  landed. There is no protocol version 2: the DTLS session
  support is a binding of version 1, specified in the same
  IETF draft, and the DTLS greeting's `v` field carries the
  protocol version (1). Per-job AEAD encryption is a
  required capability of version 1 — implementations MUST
  support it, the reference sender encrypts by default, and
  cleartext is sent only by a sender's explicit choice.
- **Conformance is per binding.** The draft now states the
  security requirements as properties: object authentication
  (the signature/MAC) is REQUIRED on every binding and never
  moves to the transport; confidentiality is REQUIRED as a
  property on every binding and may be satisfied by the
  binding itself. On the DTLS binding the session provides
  it, so per-job encryption is OPTIONAL for the sender there
  (receiver support stays REQUIRED everywhere); on email and
  NATS the per-job encryption carries it; on the file binding
  it is local policy. A runner MUST offer the email binding.
- **Pipeline hardening.** The transport and encryption parser
  surfaces were fuzz-campaigned; the Windows surface is now
  simulated locally (path separators, SSL stores) so platform
  failures surface before CI; test-isolation fixes keep the
  suite green under shuffled order and unprivileged runs;
  `jobcrypto` validates key and nonce sizes in its own
  vocabulary; the audit report reads UTC stamps as UTC. The
  ruff gate is green on the whole tree.
- The Windows-surface simulator overlays `windll` even when the
  host already has one — an elevated runner's `IsUserAnAdmin`
  returns 1 — and restores the host objects afterwards.

## 3.10.0 - 2026-10-19

- **Transports are extensions.** The runner core is
  transport-blind: email, the watched folder, and NATS each run
  as a standalone extension program under one contract
  (TRANSPORT_API_VERSION = 1), supervised by the runner over
  per-extension file channels. Email remains the default; a
  3.9.0 config works unchanged; the shared secret is never
  handed to a carrying pipe. Anyone can drop in a transport —
  a valid manifest loads, registered or not.
- **DTLS session binding.** A new `dtls`
  transport extension terminates DTLS 1.3 sessions directly:
  the shared secret as external PSK, `psk_dhe_ke` only
  (forward secrecy is a hard requirement, resumption
  included; `psk_ke` is never offered or accepted),
  connection IDs so NAT rebinding survives, a stateless cookie
  exchange before any large flight. Off until the owner
  enables it — the product's first network-facing inbound
  listener (the loopback local-signal socket and the Oracle
  page predate it). The
  session's first message is the greeting: platform
  information tiered by the responder's own configuration
  (`none` / `family` / `standard` / `full`, default family),
  sent only after authentication. Client: `cloud/send_dtls.py`.
- **Per-job encryption, on by default.** `send_job.py` wraps
  the signed body in an AEAD envelope (AES-256-GCM,
  HKDF-SHA-384 key from the job's selected secret; stdlib-only
  `runner/jobcrypto.py`). The runner verifies the signature
  before decrypting; results mirror the job's form;
  `job_encryption` overrides explicitly; `--cleartext` is the
  deliberate interop escape. Cleartext jobs are still accepted
  and logged as such. No forward secrecy, stated wherever the
  feature is described: a compromised secret exposes every
  recorded encrypted job.
- **Mail TLS, required and forward-secret.** `mail_tls_required`
  (default true): IMAP over implicit TLS, STARTTLS required
  with the peer certificate verified, TLS 1.2 floor — and in
  the required posture TLS 1.2 sessions are pinned to ECDHE
  suites, so the hops are forward-secret as 1.3 is by
  construction. The opt-out relaxes verification only; no
  setting enables cleartext mail.
- **One draft, one version.** The IETF documents
  consolidated into `draft-homing-pigeon-00` (the one
  canonical file): one protocol version, with the email,
  file, NATS, and DTLS bindings in one numbering and one
  reference list — the DTLS work is a binding of version 1,
  not a second version. The short-lived pointer files are
  removed; the -00 file is the document itself. The draft's
  mail binding now requires TLS (MUST, RFC 8314/8996/9325),
  and per-job encryption is a requirement of the protocol,
  not an optional extension.
- FAQs gained the email-binding census and two refusals with
  reasons: no PGP/S/MIME (a cloud SI has a connector, not a
  mail client), and no public-key cryptography in the core
  protocol (no strangers to introduce; symmetric end to end,
  which is also the quantum-resistant posture).
- Windows Oracle chat answers a refused `/ask` (bad token,
  bad origin, oversized body) with that status. The body is
  read first, so the socket is not aborted before the browser
  can see it.

## 3.9.0 - 2026-10-19

- **The Oracle learns from its own calls.** Each opinion is
  frozen before the job runs and scored against the outcome
  in a local learning ledger, written before the result goes
  out. Two lesson channels: verified execution facts, and
  model-formed candidates born uncorroborated, promoted only
  by later corroboration, retired permanently by one
  contradiction. Each job reads the ledger fresh, host- and
  feature-filtered. A lesson authorizes nothing by itself —
  repair still needs the latitude, the mismatch re-verified
  on this job, and the result re-judged. Keys:
  `oracle_learning` (on), `oracle_learning_model` (off),
  `oracle_learning_promote_after` (2).
- README rebuilt as a landing page; the Windows test fixes
  that 3.8.9 needed landed here (POSIX assumptions in the
  coverage pins).

## 3.8.9 - 2026-10-19

Tagged but never published: the Windows build failed
(coverage-pin tests assumed POSIX) and 3.9.0 superseded it
the same night. Content: in-core file and NATS transports
beside email, and the two-gate rule — a credentialed
transport's required authentication counts as a second gate
beside the HMAC signature. Both were re-homed as transport
extensions in 3.10.0.

## 3.8.8 - 2026-10-19

- Fix: opinion predictions attach only under the effective
  latitude, not the job's raw request (claims audit B46).
- SourceForge and GitLab publish as jobs inside the tag build
  instead of separate workflows.
- Claims audit round 2 closed: 196 claims re-inventoried and
  resolved against the tree; satire kept by the maintainer's
  vote.

## 3.8.7 - 2026-10-18

- The Oracle's opinion defaults to `repair`: one certain
  environment mismatch is fixed before the run, re-judged, and
  recorded with the received digest. Owner ceiling `diagnose`
  restores the old behavior exactly.

## 3.8.6 - 2026-10-18

- Fix: `requirements-ci.txt` joins the mutation copy list;
  the 3.8.5 mutation job died in stats collection without it.

## 3.8.5 - 2026-10-18

- **IDS collectors:** eight adapters (Falco, Suricata, Zeek,
  osquery, Sysmon, AIDE, softflowd, Wazuh); osquery is the
  measured install default (~27 MB idle; Zeek ~230 MB, opt-in
  only). Capability-probed: installed is not sensing.
- **Remediation:** jobs that diverge from their opinion
  envelope can be stopped mid-run — deterministic tripwires
  (process storm, credential artifact, confinement escape)
  kill on sight; `remediation_mode: oracle` adds judgment for
  unlisted divergences, abstention recorded, never converted
  to a kill. Quarantine never deletes; AV referral records
  the scanner's own verdict. Default `deterministic`.
- Training Watch joins the extension catalog (24 senses).
- Release pipeline lifts from the OneFuzz audit: SHA-pinned
  actions, default-deny workflow tokens with exact per-job
  grants, BUILD-PROVENANCE.json in every archive, an SPDX SBOM
  among the nine release assets, pinned CI tooling,
  docs/verification.md.
- Fix: `--oracle-opinion` startup exit (string flag in the
  numeric overrides set).

## 3.8.4 - 2026-10-18

- Docs only: the remediation design written in full; STYLE.md
  trimmed; TRANSPORTS.md status note; the front page stops
  selling the lockdown posture as the shipped default.

## 3.8.3 - 2026-10-18

- Two senses: Resource Sentinel (rolling-window rates, not
  samples) and Job Watcher (per-job baselines from `retained/`).
  Catalog: fifteen.

## 3.8.2 - 2026-10-18

- **The Oracle's opinion is built:** a job may request a
  latitude (`off`/`diagnose`/`advise`/`repair`), capped by
  `oracle_opinion_mode`; tier-1 checks are deterministic; a
  repair is never silent and carries `received_digest`.
- **Pi Light:** `oracle_mode: deterministic` — the full
  runner and protocol with no local model — plus the ARM64
  Pi Light archive whose `default_profile` marker selects it.
- `dag_mode: advisory` (PROTOCOL 13.1); thirteen worked senses
  ship as examples; one-process CLI overrides for the runtime
  knobs; counted `-v` verbosity; the invocation line logged
  shell-quoted; designed `--help` on all three front doors.

## 3.8.1 - 2026-10-18

- Docs: the Oracle's-opinion design recorded (FUTURE.md +
  docs/oracle-opinion-design.md). Design only; built in 3.8.2.

## 3.8.0 - 2026-10-18

- **Claims audit:** 106 doc claims inventoried and decided one
  by one; corrections landed across the live docs (external
  facts re-verified, including the Mandiant acquisition and
  the Cloudflare Queues tier figures). PROTOCOL §8 names the
  two primitives actually used and states the protocol does
  not encrypt payloads; §10.1 names qwen3:1.7b the tested
  reference model. ORACLE_DASHBOARD.md removed.

## 3.7.41 - 2026-10-18

- Test fix: the local-signal fixture joins its brief thread
  before temp-dir cleanup (Windows WinError 145).

## 3.7.40 - 2026-10-18

- **Local signals:** same-box senses and extensions deliver
  signed alerts without mail — a watched `local-inbox/` folder
  (~1 s scan) or a loopback socket (port 39271) — through the
  mail path's one ingest core and gates. A high-severity local
  alert can wake the Oracle through a deterministic,
  cooldown-limited gate; the brief is recorded, never acted on
  by the gate itself.

## 3.7.39 - 2026-10-18

- Docs: the README prompt points at the published protocol
  URL (pigeon-home.com/PROTOCOLv1).

## 3.7.38 - 2026-10-18

- **User extensions:** a folder + `extension.json` manifest
  (declared signals, own semver, API version); strict manifest
  validation, undeclared signals refused at ingest, broken
  extensions refused and logged without touching the agent.
- The notable-access line in a retained summary names its own
  job id, so small models stop transplanting it onto neighbors.

## 3.7.37 - 2026-10-18

- Fix: `output_retention_days: 0` means keep-forever on every
  path (the expiry check's `or 7` disagreed with the prune).
- Coverage-guided fuzzing over the parser surfaces joins the
  suite (150 rounds, corpus grows only on new coverage).
- CI: the Windows shard reporter can no longer be crashed by
  its own output (UTF-8 end to end).

## 3.7.36 - 2026-10-18

- Security: the Oracle's log-tail context feed is scrubbed of
  quoted model replies and flagged jobs' logged output —
  runner.log itself keeps everything.
- CI: mutation's repeated in-process suite counts fixed
  (module-cache collision).

## 3.7.35 - 2026-10-18

- Security: a flagged (suspicious-access) job's raw output is
  withheld from the Oracle's context — summary, script, and a
  digest marker instead; the withheld text still feeds the
  reply gate as scan-only. CI: `tools/` joins the mutation
  copy list.

## 3.7.34 - 2026-10-18

- Default model is `qwen3:1.7b`, winner of the full eval
  battery (clean catches, no invention, history and detail).
  `--faster` pulls qwen2.5:3b.
- CI: the Windows suite runs sharded across four workers.

## 3.7.33 - 2026-10-18

- CI: a failed mutation job no longer fails the tag build
  (signal kept; mirrors key off the run conclusion).

## 3.7.32 - 2026-10-18

- Oracle chat: owner instructions dispatch — an action
  request whose first reply is prose-only is re-asked once
  with a directive to call the tool or name the blocker.

## 3.7.31 - 2026-10-18

- The interactive Oracle's charter restored: the owner's
  debugging partner with full hands (the mailbox prompt keeps
  its disclosure boundary; both sides pinned by tests).
- Fix: a job id ending in a newline is rejected (`$` matched
  before it).
- Coverage/mutation reports for 3.7.30 archived (91.8%
  statements; runner/security.py mutation 458/537 killed).

## 3.7.30 - 2026-10-18

- CI: the root manuals join the mutation copy tree (the tag
  job died on a missing INSTALL.md).

## 3.7.29 - 2026-10-18

- The Oracle chat works again in the browser: a raw newline
  inside a JS string had made the page's whole script a
  SyntaxError (Send did nothing); a `node --check` regression
  test now parses the served script. The chat box starts
  empty, loopback Sends without an Origin header reach the
  model, and the no_secrets attestation scans job output
  again (a merge had dropped its binding).

## 3.7.28 - 2026-10-18

- CI: mutation runs on version tags only.

## 3.7.27 - 2026-10-17

- `--faster` pulls qwen2.5:3b (the 1.5B model's Flag321
  verdicts didn't hold across paraphrases).

## 3.7.26 - 2026-10-17

- Protocol: messages use `"v": 1` again (see 3.7.20).

## 3.7.25 - 2026-10-17

- `--oracle-cli`: the terminal Oracle chat on the same ask
  pipeline as the web window.
- Detection: job summaries carry a deterministic "notable:"
  line when a script referenced a credential store or a path
  outside its workspace; artifact scan gains built-in YARA
  rules (hp_cred_dump, hp_reverse_shell) with ATT&CK tags.
- Flag321 field scenario pinned as unit tests (retention and
  context contracts).

## 3.7.24 - 2026-10-17

- Frozen builds ship the whole runner again: the importlib
  loader hid sibling modules from PyInstaller, so one-file
  builds silently omitted them. Every dynamic module is now a
  hidden import on all platforms, guarded by a test; Linux and
  macOS smoke the binaries' `--version`.
- Hardening: state files opened no-follow throughout; path
  containment for retained jobs, sandbox scripts, and the
  Oracle's file tools. Suite: 1,954 tests.
- Dependabot bumps folded in; Docker base python:3.14-slim.

## 3.7.23 - 2026-10-17

- Oracle chat: structured-data dumps and tool-call-shaped
  replies are withheld and re-asked once for plain prose.

## 3.7.22 - 2026-10-17

- Both mirrors carry the full release (archives, wheel,
  sdist, SHA384SUMS); first unattended GitLab publish.

## 3.7.21 - 2026-10-17

- Releases publish to SourceForge (best-effort; GitHub and
  PyPI never wait on it).

## 3.7.20 - 2026-10-17

- Protocol v2 on the wire: messages carry `"v": 2`; v1 is
  rejected unless the operator opts in per process with
  `--allow-protocol-v1`; the 128-bit secret floor is enforced
  on the sender too. PROTOCOL.md and the draft continue to
  specify v1, the specification of record. (3.7.26 returned
  messages to `"v": 1`.)

## 3.7.19 - 2026-10-17

- Debuggable logging: runner.log bounds become config
  (defaults 32 MB × 4), full job stdout/stderr land in the
  log, and an opt-in `oracle.log` keeps full-fidelity
  inference records (~2 GB worst case). Secrets never enter
  either log.

## 3.7.18 - 2026-10-17

- `--diagnose`: a black-box gauntlet against the real
  configured system (config audit, mailbox auth, model
  reachability, a signed round-trip job, an Oracle-context
  audit, acceptance probes, senses snapshot) writing a
  verdict report; the exit code counts failed sections.

## 3.7.17 - 2026-10-16

- The Oracle chat gets a real interface: bubbles, clock
  stamps on every message, elapsed time on the Working
  bubble. Summary questions are answered from the job index
  without tool rounds.

## 3.7.16 - 2026-10-16

- Version-only release moving the checkpoint line.

## 3.7.15 - 2026-10-16

- `--faster` for installer and runner: the 1B model for one
  process or an install, config untouched on a normal upgrade.

## 3.7.14 - 2026-10-16

- The chat cannot stall in silence: a Working indicator with
  elapsed seconds, warm model (keep_alive + background
  warm-up), a per-question wall-clock budget, empty stdin for
  tool commands. Summaries come from a computed job index at
  the head of the context, not the log tail.

## 3.7.13 - 2026-10-16

- Low-profile senses ride the existing watches: ATT&CK labels
  on audit lines, host-log tails, a one-line firewall posture
  diffed against its baseline, post-job artifact scans when a
  scanner is already installed, canary and AV-posture filings.
- runner/detection.py: per-job Sigma/YARA-style evaluation
  with ATT&CK ids and a rolling baseline; advisory only.

## 3.7.12 - 2026-10-16

- Oracle system watch on by default: Windows Event Log tail,
  registry persistence watch (diffed), canary tripwires with
  tokens that never silently re-baseline. (Supersedes the
  unpublished 3.7.11, whose Windows build failed.)

## 3.7.10 - 2026-10-16

- The local chat prompt is separated from the cloud ask
  rules: the operator is at this computer; open the files.
  The mailed ask path keeps its disclosure rules.

## 3.7.9 - 2026-10-16

- Property-based tests (Hypothesis) over the protocol core —
  and a real bug they caught: the signed-body extractor could
  pick a `{` inside a string literal as the object opener and
  reject a valid body. Infinity config values hardened.

## 3.7.8 - 2026-10-16

- Oracle agent: content-embedded tool calls replay as plain
  chat (Ollama rejected fabricated call history); inference
  failures log the endpoint's response body.

## 3.7.7 - 2026-10-16

- PROTOCOL.md ships inside the release binaries; the Oracle's
  prompt points the local model at it on demand.

## 3.7.6 - 2026-10-16

- The Oracle chat page opens with a role statement and a
  pre-filled summary prompt; content-embedded tool calls from
  small local models are detected and executed (known tool
  names only); the system prompt teaches the model the
  project's vocabulary and this box's real state paths.

