"""The pairwise same-colour features, as sparse active indices.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

claybabe's GEODE representation encodes a state as its 54 by 6
one-hot colour matrix Q and reads the strict upper triangle of the
Gram matrix Q Q^T: 1,431 binary indicators, one per pair of
stickers, set exactly when the two stickers share a colour. The
indicator for a pair depends only on whether the colours agree, so
the feature set is the same in any consistent slot order. A state
has nine stickers of each of six colours, so exactly 6 * C(9, 2) =
216 of the 1,431 features are active in every state; the laboratory
carries a state as the sorted tuple of its active feature indices
and the student's first layer sums the rows those indices name,
which is the same arithmetic as the dense product at a sixth of
the cost.
"""

FEATURE_COUNT = 1431
ACTIVE_COUNT = 216

# PAIR_INDEX[i][j] for i < j, precomputed once.
_OFFSETS = []
_off = 0
for _i in range(54):
    _OFFSETS.append(_off)
    _off += 53 - _i


def pair_index(i, j):
    if i > j:
        i, j = j, i
    return _OFFSETS[i] + (j - i - 1)


def active_features(state):
    """The sorted tuple of active pair-feature indices of a state."""
    active = []
    for i in range(54):
        ci = state[i]
        base = _OFFSETS[i]
        for j in range(i + 1, 54):
            if state[j] == ci:
                active.append(base + (j - i - 1))
    return tuple(active)
