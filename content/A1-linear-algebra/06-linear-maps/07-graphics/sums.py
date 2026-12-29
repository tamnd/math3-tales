"""The numbers of A1 6.7: a village of corners goes through small matrices."""
from math import cos, isclose, radians, sin

TOWER = [(2, 0), (3, 0), (3, 4), (2.5, 5), (2, 4)]  # the corners of the bell tower, seen from the lamp post
HOUSE = [(0, 0), (2, 0), (2, 2), (1, 3), (0, 2)]  # the small house for the table of gates
FOOT = (2, 0)  # the lower left corner of the tower, about which it falls
TURN = [[0, -1], [1, 0]]  # a quarter turn against the clock
WIDE = [[2, 0], [0, 1]]  # twice as wide
LEAN = [[1, 1], [0, 1]]  # each point goes to the right by its own height
MIRROR = [[-1, 0], [0, 1]]
FLAT = [[1, 0], [0, 0]]
GATES = [TURN, WIDE, LEAN, MIRROR, FLAT]
SHIFT = (3, 1)  # the village moves three steps to the right and one up
SEE = [[2, 0, 0, 0], [0, 2, 0, 0], [0, 0, 1, 0]]  # the eye at the origin, the pane at the depth 2
POSTS = (4, 8)  # the depths of two lamp posts, both 2 steps high


def use(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def times(a, b):
    """The product a b: the gate b comes first."""
    return [[sum(x * y for x, y in zip(row, column, strict=True)) for column in zip(*b, strict=True)] for row in a]


def card(m, t):
    """First the gate m, then the shift by t, as one matrix for the card with the number 1."""
    return [[*m[0], t[0]], [*m[1], t[1]], [0, 0, 1]]


def divide(v):
    return tuple(x / v[-1] for x in v[:-1])


ONE = [[1, 0], [0, 1]]
AWAY = card(ONE, (-FOOT[0], -FOOT[1]))
BACK = card(ONE, FOOT)
FALL = times(BACK, times(card(TURN, (0, 0)), AWAY))
FALLEN = [use(TURN, p) for p in TOWER]  # Oliver's tower, that hangs in the air
LYING = [use(FALL, (*p, 1))[:2] for p in TOWER]  # the tower that falls about its own foot

if __name__ == '__main__':
    assert FALLEN == [(0, 2), (0, 3), (-4, 3), (-5, 2.5), (-4, 2)]
    assert use(TURN, (3, 4)) == tuple(3 * a + 4 * b for a, b in ((0, -1), (1, 0)))
    r = radians(30)
    assert isclose(cos(r + radians(90)), -sin(r)) and isclose(sin(r + radians(90)), cos(r))
    # the order
    assert times(TURN, WIDE) == [[0, -1], [2, 0]] and use(times(TURN, WIDE), (3, 4)) == (-4, 6)
    assert times(WIDE, TURN) == [[0, -2], [1, 0]] and use(times(WIDE, TURN), (3, 4)) == (-8, 3)
    assert use(WIDE, (3, 4)) == (6, 4) and use(WIDE, (-4, 3)) == (-8, 3)
    assert use(FLAT, (3, 4)) == use(FLAT, (3, 0)) == (3, 0) and use(FLAT, (0, 1)) == (0, 0)
    assert all(use(g, (0, 0)) == (0, 0) for g in GATES)
    # the pack of cards
    s = card(ONE, SHIFT)
    assert s == [[1, 0, 3], [0, 1, 1], [0, 0, 1]]
    assert use(s, (0, 0, 1)) == (3, 1, 1) and use(s, (2, 0, 1)) == (5, 1, 1) and use(s, (1, 0, 0)) == (1, 0, 0) and use(s, (0, 0, 2)) == (6, 2, 2)
    # the tower falls about its own foot
    assert FALL == [[0, -1, 2], [1, 0, -2], [0, 0, 1]]
    assert LYING == [(2, 0), (2, 1), (-2, 1), (-3, .5), (-2, 0)]
    assert use(TURN, FOOT) == (0, 2) and use(FALL, (*FOOT, 1)) == (*FOOT, 1)
    # perspective
    assert use(SEE, (1, 2, 4, 1)) == (2, 4, 4) and divide((2, 4, 4)) == (.5, 1)
    assert use(SEE, (1, 2, 8, 1)) == (2, 4, 8) and divide((2, 4, 8)) == (.25, .5)
    assert divide(use(SEE, (2, 4, 8, 1))) == (.5, 1)  # everything doubled: the same dot on the pane, so not linear
    assert use(SEE, (0, 0, 1, 0)) == (0, 0, 1) and divide((0, 0, 1)) == (0, 0)
    assert [divide(use(SEE, (1, 0, z, 1)))[0] for z in (4, 8, 100)] == [.5, .25, .02]
    # think about it
    assert times(LEAN, LEAN) == [[1, 2], [0, 1]] and use(times(LEAN, LEAN), (3, 4)) == (11, 4)
    half = [[-1, 0], [0, -1]]
    assert times(TURN, TURN) == half
    m = times(card(ONE, (1, 2)), times(card(half, (0, 0)), card(ONE, (-1, -2))))
    assert m == [[-1, 0, 2], [0, -1, 4], [0, 0, 1]] and use(m, (1, 2, 1)) == (1, 2, 1)
    assert use(m, (3, 2, 1)) == (-1, 2, 1)
    assert divide((6, 9, 3)) == (2, 3)
    print('A1 6.7: all sums are right')
