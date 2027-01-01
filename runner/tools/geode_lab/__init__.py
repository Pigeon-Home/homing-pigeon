"""The GEODE successor laboratory.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

A second laboratory for the successor-architecture questions in
claybabe's GEODE work (docs/infrastructure-documents/project/
clayton-geode-game-plan-2027-01-01.md and its companion high level
test plan). The technique pattern is claybabe's, from
claybabe/neuralcube: exact ground truth wherever the object itself
supplies it, a learned judge graded against that ground truth and
never only against itself, and exact machinery verifying every
counted solve. His cube, his weights and his code stayed in his
repository; what stands here is the shape, rebuilt in the project's
own stack: pure Python, no ML framework, no imports beyond the
standard library, because the tree carries no ML imports and this
laboratory adds none.

The modules:

- cube: the cube group itself, derived from a coordinate model of
  the 54 stickers, so the moves, the rotations and the superflip
  are computed rather than transcribed.
- features: the 1,431 pairwise same-colour indicators claybabe's
  representation uses, as sparse active-index lists.
- suites: the frozen suite definitions, their seeds and their
  path-level splits.
- ground_truth: exact distances from breadth-first search over the
  group, and the reducing-move sets those distances define.
- judges: the judge interface the search consumes, an exact judge
  backed by the ground truth, a student judge, and the GEODE
  teacher judge, which is written against claybabe's published
  evaluator shape and stands not-yet-runnable in this tree.
- search: a weighted A* in the shape of claybabe's published
  benchmark solver, counting positions examined and neural
  evaluations separately, verifying every solution it counts.
- student: a small multilayer perceptron over the pair features,
  trained by hand-written backpropagation.
- distill: the student training loop, with the error-shape loss
  terms the test plan's seventh claim names, each behind a toggle
  so the student form of the pillar claim can be read.
- measure: the claim registry and the reading assembly.
"""
