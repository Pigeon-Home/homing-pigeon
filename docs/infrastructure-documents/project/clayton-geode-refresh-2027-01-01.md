# Refresh: claybabe's current neuralcube, read 2027-01-01

Written 2027-01-01 by Muse, at the conductor's order, as the foundation step of the GEODE development phase that follows the game plan (clayton-geode-game-plan-2027-01-01.md) and the high level test plan (clayton-geode-high-level-test-plan-2027-01-01.md).

In December this project incorporated claybabe's neuralcube work from the snapshot of his project that stood then. His 2026-12-22 message announced a streamlined refactor of that project around the GEODE method. This note records what his project contains now, at its latest state (last pushed 2026-12-22), what changed against what the December incorporation and the game plan assumed, and what this project changed on its own side in consequence. claybabe is credited by handle throughout, and nothing personal from his messages or his repository stands in this record.

The tree this refresh reads is claybabe/neuralcube at commit a75d1ba74c450bce65c8b23c783faa15ccdc0060, committed 2026-12-22, the latest state of his main branch at the time of reading and verified against the repository's public record. The boundary recorded in this note stands unchanged beside that hash: nothing from the fresh clone of that tree is executed, imported, or loaded in this project, and loading his pretrained weights waits on the conductor's explicit approval. That hand-gate stands.

## What his project contains now

The repository is a single flat package of Python modules beside its README, its requirements, its assets, and the trained model. The modules, by role:

- cube.py holds the cube itself: one class, the 54-sticker permutation representation, the 18 half-turn metric actions, the 24 rotations, and the 48 symmetry action transforms.
- cube_ops.py holds the tensor operations the method runs on.
- geode.py is the method: the model and its training, in one large module of about twenty-two hundred lines.
- dataset.py is now only an archive converter. It turns the bundled archive of exact distance-20 solution paths into memory-mapped binary files for training. It generates nothing.
- evaluate.py and evaluators.py hold the reading side: a family of evaluators behind one output contract, which reports for each state a scalar cost to go, a move policy, and the full probability distribution over the twenty-one distances, with diagnostics for per-view and per-member disagreement carried beside the headline numbers.
- solvers.py holds the search side: greedy readers, beam searches, a bidirectional beam, a batch weighted A*, a Monte Carlo tree search, and a reverse solver, all consuming the same evaluator contract.
- shrink.py holds the shrinking step: it compresses a trained checkpoint (about 219 MiB) to the FP16 model that ships in the repository (about 27.5 MiB) and verifies the compression numerically by round trip before accepting it.
- simulate.py and gl_renderer.py hold a simulator and a renderer, the project's own bench furniture.

The method as it stands is the one the game plan describes: a 21-class distribution over exact half-turn metric distance, and an 18-move descent policy, read from the 1,431 binary same-colour pair indicators of the 54 by 6 one-hot sticker matrix. The backbone is two hidden layers of 4,096 and 2,048 units, about 14.3 million parameters. The five pillars stand as the game plan names them, and two details of the current text sharpen the plan's account. The reservoir of exact paths is drawn from the cube20.org data of Rokicki and colleagues, rehosted in his repository with Tomas Rokicki's permission, and counts about 1.13 million exact distance-20 paths, whose subwords are the training labels at every depth. The symmetry enforcement is a KL consistency loss between views, blended by a coefficient and computed in FP32, over the full 48-element group.

The benchmark configuration is now stated exactly, where the game plan had it approximately. The published readings use four symmetry views (a subgroup consensus, not the full 48), the batch weighted A* at weight 3.0 and batch 512, canonical opposite-face pruning, and no endgame table. On a single RTX 2080 Super, with the included shrunk FP16 model: the random scramble suite closes 10,000 of 10,000 at a mean of 20.70 moves and 0.74 seconds; the distance-20 suite closes 10,000 of 10,000 at a mean of 22.38 moves and 0.82 seconds. Turning the canonical pruning off leaves both suites at 100 percent and lengthens the mean solution slightly while slowing the solve by roughly 7 to 9 percent, so the pruning is a speed and tidiness device, not a correctness crutch. The beam reader at width 512 closes about 99.2 percent and 99.0 percent on the two suites. Every reported solution is algebraically reduced and verified against the group before it is counted.

## What changed against December's assumptions

Three changes matter, and one of them is a genuine change of direction.

First, the dataset line. The November snapshot this project incorporated had dataset.py generating training data, with class balancing applied at generation time and a chunked generation scheme sized to a small machine's memory. The current project has deleted generation entirely. Its dataset module converts an archive of exact geodesics and nothing else; the labels are shortest-path facts, not generated examples. The December incorporation lifted "balance at generation time" into this project's fuzz ranker as a technique. That line of the incorporation is superseded on claybabe's side, and this note records the supersession plainly rather than quietly rewriting the December record. The fuzz ranker itself stands: its labels are exact recorded outcomes of real runs, which is the same ground-truth-first discipline claybabe's refactor converged on, so the ranker's design is consistent with his current direction even though the specific technique it borrowed belongs to the method he abandoned.

Second, the solver shape. The November snapshot had a single solver module with greedy solvers and a beam search, returning best-guess paths on failure. The current project has a plural solver family behind a shared evaluator contract, including the batch weighted A* that produced the headline readings, and solutions are reduced and verified before counting rather than returned as best guesses.

Third, the benchmark facts. The game plan said the consensus reading averages "several symmetry views" and reported mean solution lengths as "close to the known optimal range". Both are now precise: four views, and the means stated above. The game plan and the test plan have been revised to carry the precise figures, with the revision recorded in each document.

## What this project changed on its side

The development laboratory built in this phase (runner/tools/geode_lab) stands on the current project, not on the December snapshot. Its cube, its pair features, its evaluator-shaped judge contract (a scalar cost to go, a policy, and a full distance distribution, with the expectation, mode and cautious quantile summaries his solver code exposes), its canonical opposite-face pruning, and its verification of every claimed solution against the group are all modelled on the current repository's shapes, re-derived in this project's own code rather than copied. Its frozen suites follow his discipline: fixed seeds, exact labels, and the deep suite built as the superflip and the states along one certified shortest path from it to solved. (The superflip is central in the cube group, a fact the laboratory's own axiom tests prove, so conjugation builds nothing at the deep end; the ruler there is a geodesic, and the refresh of the laboratory's first design, which had assumed a conjugacy class, is recorded in the laboratory's own module text.) That is a different and narrower ruler than his cube20 master endpoints, and is named as such wherever its readings are reported.

One boundary stands on the record. This environment's execution-risk check did not pass the fresh clone of his repository, so under this project's rules nothing from that clone is executed, imported, or loaded here, and in particular his pretrained weights are not loaded. The laboratory's reproduction harness is built and proven against exact ground truth; running it against his model waits on the conductor's explicit approval to load the weights, and the claim registry in the laboratory's measure module says exactly that.

## Credit

The directions this phase develops (distillation, training speed, smaller model size, faster inference) are claybabe's, from his 2026-12-22 message. The ground truth discipline, the evaluator contract, the view dial, and the shrinking step are his designs. What this project built is a laboratory that stands on them and says so.
