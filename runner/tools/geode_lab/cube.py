"""The cube group, derived from a coordinate model of the stickers.

Agent-Stamp: 00000000-muse-7e57-d0c5-58316a922026

Every sticker is a (position, normal) pair on the integer lattice:
the position is a cubie centre with coordinates in {-1, 0, 1}, the
normal is the unit vector the sticker faces. A face turn is a
rotation of one layer about that face's axis; a whole-cube rotation
is a signed permutation matrix of determinant one. The 18 half-turn
metric moves, the 24 rotations and the superflip are all computed
from that model here, never transcribed from a table, so the group
the rest of the laboratory uses is the group the geometry defines.
The unit tests hold the derivation to the group's own axioms.

A state is a bytes object of length 54: state[i] is the colour at
slot i, colours numbered by the face the sticker belongs to when
solved (U=0, R=1, F=2, D=3, L=4, B=5). Slots are ordered face by
face in the order above, row major as seen looking at the face from
outside with U held up, the same viewing convention claybabe's
repository describes for its own sticker order; the pair features
in features.py depend only on which stickers share a colour, so
nothing in the laboratory's readings turns on the slot order.
"""

# Face order and the geometry of each face: its outward normal, and
# the (right, down) directions of the view from outside that face,
# with U held up. A slot's position is centre + right * (col - 1)
# - down * (row - 1) taken componentwise on the face plane.
FACES = ("U", "R", "F", "D", "L", "B")

_FACE_GEOMETRY = {
    # face: (normal, right, down)
    "U": ((0, 1, 0), (1, 0, 0), (0, 0, 1)),
    "R": ((1, 0, 0), (0, 0, -1), (0, -1, 0)),
    "F": ((0, 0, 1), (1, 0, 0), (0, -1, 0)),
    "D": ((0, -1, 0), (1, 0, 0), (0, 0, -1)),
    "L": ((-1, 0, 0), (0, 0, 1), (0, -1, 0)),
    "B": ((0, 0, -1), (-1, 0, 0), (0, -1, 0)),
}


def _add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def _scale(a, k):
    return (a[0] * k, a[1] * k, a[2] * k)


def _slots():
    """The 54 (position, normal) pairs, in slot order."""
    slots = []
    for face in FACES:
        normal, right, down = _FACE_GEOMETRY[face]
        centre = normal
        for row in range(3):
            for col in range(3):
                pos = _add(centre, _add(_scale(right, col - 1),
                                        _scale(down, row - 1)))
                slots.append((pos, normal))
    return slots


SLOTS = _slots()
_SLOT_INDEX = {slot: i for i, slot in enumerate(SLOTS)}

# The colour of the sticker that belongs at each slot when solved:
# the face its normal names.
def _solved():
    face_of_normal = {(0, 1, 0): 0, (1, 0, 0): 1, (0, 0, 1): 2,
                      (0, -1, 0): 3, (-1, 0, 0): 4, (0, 0, -1): 5}
    return bytes(face_of_normal[normal] for _, normal in SLOTS)


SOLVED = _solved()


def _rotate(vec, axis, quarter_turns):
    """Rotate vec by quarter_turns * 90 degrees about a unit axis.

    Positive angles follow the right-hand rule about the axis.
    """
    x, y, z = vec
    ax, ay, az = axis
    for _ in range(quarter_turns % 4):
        # One positive quarter turn: v' = a x v + a (a . v) for a unit
        # axis a (the component along a is unchanged, the rest turns).
        cx = ay * z - az * y
        cy = az * x - ax * z
        cz = ax * y - ay * x
        d = ax * x + ay * y + az * z
        x, y, z = cx + ax * d, cy + ay * d, cz + az * d
    return (x, y, z)


def _gather(transform):
    """The gather tuple of a sticker transform.

    transform maps (position, normal) to (position, normal). The
    sticker at slot i moves to the slot whose geometry is
    transform(geometry of i); the gather for slot k is the slot
    whose sticker lands at k, so new_state[k] = old[gather[k]].
    """
    dest = [0] * 54
    for i, slot in enumerate(SLOTS):
        dest[i] = _SLOT_INDEX[transform(slot)]
    gather = [0] * 54
    for src, dst in enumerate(dest):
        gather[dst] = src
    return tuple(gather)


def _face_turn_gather(face, quarter_turns):
    """Clockwise quarter turns of one face, seen from outside it.

    A clockwise turn seen from outside is a negative (right-hand
    rule) quarter turn about the outward normal, applied to the
    layer whose position coordinate along the normal is 1.
    """
    normal = _FACE_GEOMETRY[face][0]

    def transform(slot):
        pos, nrm = slot
        layer = pos[0] * normal[0] + pos[1] * normal[1] + pos[2] * normal[2]
        if layer != 1:
            return slot
        return (_rotate(pos, normal, -quarter_turns),
                _rotate(nrm, normal, -quarter_turns))

    return _gather(transform)


# The 18 moves: for each face, quarter, half, counter-quarter.
MOVE_NAMES = []
_GATHERS = []
for _face in FACES:
    for _kind, _turns, _suffix in ((0, 1, ""), (1, 2, "2"), (2, 3, "'")):
        MOVE_NAMES.append(_face + _suffix)
        _GATHERS.append(_face_turn_gather(_face, _turns))
MOVE_GATHERS = tuple(_GATHERS)
MOVE_INDEX = {name: i for i, name in enumerate(MOVE_NAMES)}


def inverse_move(move):
    face, kind = divmod(move, 3)
    return face * 3 + (2 - kind)


def apply_move(state, move):
    gather = MOVE_GATHERS[move]
    return bytes(state[g] for g in gather)


def apply_sequence(state, moves):
    for move in moves:
        state = apply_move(state, move)
    return state


def inverse_sequence(moves):
    return [inverse_move(m) for m in reversed(moves)]


def is_solved(state):
    return state == SOLVED


def _rotation_gathers():
    """The 24 whole-cube rotations, as gather tuples."""
    import itertools
    gathers = []
    for perm in itertools.permutations(range(3)):
        for signs in itertools.product((1, -1), repeat=3):
            # Matrix rows: image of each basis vector.
            rows = []
            for i in range(3):
                row = [0, 0, 0]
                row[perm[i]] = signs[i]
                rows.append(tuple(row))
            det = (rows[0][0] * (rows[1][1] * rows[2][2] - rows[1][2] * rows[2][1])
                   - rows[0][1] * (rows[1][0] * rows[2][2] - rows[1][2] * rows[2][0])
                   + rows[0][2] * (rows[1][0] * rows[2][1] - rows[1][1] * rows[2][0]))
            if det != 1:
                continue

            def transform(slot, rows=rows):
                pos, nrm = slot

                def apply(v):
                    return tuple(sum(rows[i][j] * v[j] for j in range(3))
                                 for i in range(3))
                return (apply(pos), apply(nrm))

            gathers.append(_gather(transform))
    return tuple(gathers)


ROTATION_GATHERS = _rotation_gathers()


def apply_gather(state, gather):
    return bytes(state[g] for g in gather)


def _edge_mate():
    """mate[i] is the slot of the other sticker on slot i's cubie.

    Defined for edge slots (positions with exactly two nonzero
    coordinates); corner and centre slots map to themselves.
    """
    by_position = {}
    for i, (pos, _nrm) in enumerate(SLOTS):
        by_position.setdefault(pos, []).append(i)
    mate = list(range(54))
    for pos, idxs in by_position.items():
        nonzero = sum(1 for c in pos if c != 0)
        if nonzero == 2:
            i, j = idxs
            mate[i], mate[j] = j, i
    return mate


_EDGE_MATE = _edge_mate()


def _superflip():
    """The superflip: every edge cubie flipped in place.

    The superflip exchanges the two stickers at every edge
    position. It is the best known distance-20 position in the
    half-turn metric and the seed of this laboratory's antipode
    suite.
    """
    return bytes(SOLVED[_EDGE_MATE[i]] for i in range(54))


SUPERFLIP = _superflip()

# The superflip as a gather, so it can be applied to any state and
# conjugated: the sticker at slot i moves to its edge mate's slot.
def _superflip_gather():
    dest = list(range(54))
    for i in range(54):
        dest[i] = _EDGE_MATE[i]
    gather = [0] * 54
    for src, dst in enumerate(dest):
        gather[dst] = src
    return tuple(gather)


SUPERFLIP_GATHER = _superflip_gather()


def invert_gather(gather):
    inv = [0] * 54
    for dst, src in enumerate(gather):
        inv[src] = dst
    return tuple(inv)
