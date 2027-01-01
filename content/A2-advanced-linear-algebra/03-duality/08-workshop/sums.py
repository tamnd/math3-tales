"""The numbers of the workshop of A2 3: three pairs of rods, seven coins, an orange, nine puzzles and the dials of Number Eight."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import pi

PAIRS = [((1, 2), (1, 1)), ((1, 2), (2, 0)), ((1, 2), (2, 4))]
GROUPS = ((4, 5, 6, 7), (2, 3, 6, 7), (1, 3, 5, 7))             # the places that each of the three gauges looks at
ROW = (0, 1, 1, 0, 0, 1, 1)
ASKS = {1: {2: 1}, 2: {3: 1}, 3: {}, 4: {}, 5: {6: -1}, 6: {5: 1}, 7: {8: -1}, 8: {7: 1, 8: -1}}   # new dial: old dials with their amounts


def read(row, push):
    return sum(a * x for a, x in zip(row, push, strict=True))


def gauge(rod, other):
    """The row that shows 1 for the rod and 0 for the other one, or None."""
    (a, c), (b, d) = rod, other
    det = a * d - b * c
    return (Q(d, det), Q(-b, det)) if det else None


def called(row):
    return tuple(sum(row[k - 1] for k in g) % 2 for g in GROUPS)


def place(row):
    a, b, c = called(row)
    return 4 * a + 2 * b + c


def flip(row, *places):
    return tuple(1 - x if k in places else x for k, x in enumerate(row, 1))


def three_cuts(height, first, middle, last):
    return height / 6 * (first + 4 * middle + last)


def beat(d):
    return tuple(sum(c * d[k - 1] for k, c in ASKS[n].items()) for n in range(1, 9))


if __name__ == '__main__':
    # the play
    assert [gauge(*p) for p in PAIRS] == [(-1, 1), (0, Q(1, 2)), None] and read((-1, 1), (2, 0)) == -2
    assert gauge((0, 1), (2, 1)) == (Q(-1, 2), 1)
    steps = [Q(k, 2) for k in range(-4, 5)]
    for (r, s), many in zip(PAIRS, (1, 1, 0), strict=True):
        assert sum(read(g, r) == 1 and read(g, s) == 0 for g in product(steps, steps)) == many
    assert all(read(g, (2, 4)) == 2 * read(g, (1, 2)) for g in product(steps, steps))
    # the seven coins
    room = [r for r in product((0, 1), repeat=7) if called(r) == (0, 0, 0)]
    assert len(room) == 16 == 2 ** (7 - 3) and ROW in room
    assert len({tuple(r[k - 1] for k in (3, 5, 6, 7)) for r in room}) == 16
    assert all(place(flip(r, k)) == k for r in room for k in range(1, 8))
    assert flip(ROW, 5) == (0, 1, 1, 0, 1, 1, 1) and called(flip(ROW, 5)) == (1, 0, 1)
    assert place(flip(ROW, 5, 6)) == 3 and all(place(flip(ROW, j, k)) not in (0, j, k) for j, k in combinations(range(1, 8), 2))
    # the orange, the glass and the bottle
    assert round(pi * 16, 1) == 50.3 and round(three_cuts(8, 0, pi * 16, 0)) == 268 == round(4 / 3 * pi * 64)
    assert [round(pi * r * r, 1) for r in (3, 3.5, 4)] == [28.3, 38.5, 50.3]
    assert round(three_cuts(12, pi * 9, pi * 3.5 ** 2, pi * 16)) == 465 == round(pi * 12 / 3 * (9 + 12 + 16))
    assert three_cuts(30, 40, 40, 5) == 1025 and 20 * 40 + 10 * 5 == 850
    assert round(25.1 ** 2 / (4 * pi), 1) == 50.1
    # puzzles 2 and 3
    assert read((2, -1), (2, 1)) == 3 and read((2, -1), (1, 1)) == 1 and read((2, -1), (5, 3)) == 7
    assert gauge((2, 1), (1, 2)) == (Q(2, 3), Q(-1, 3)) and gauge((1, 2), (2, 1)) == (Q(-1, 3), Q(2, 3))
    # puzzle 4
    found = [g for g in product(range(-3, 4), repeat=3) if read(g, (1, 1, 0)) == 0 == read(g, (0, 1, 1))]
    assert all(g == (g[0], -g[0], g[0]) for g in found) and len(found) == 7
    # puzzle 6: p = x + y, q = x - y; on the clock with two hours both are x + y
    home = {(a, b): (a + b, a - b) for a in steps for b in steps}
    assert [g for g, h in home.items() if h == (1, 0)] == [(Q(1, 2), Q(1, 2))]
    assert {((a + b) % 2, (a - b) % 2) for a in (0, 1) for b in (0, 1)} == {(0, 0), (1, 1)}
    # puzzle 8
    assert [3 * x * x - 5 * x + 2 for x in (0, 1, 2)] == [2, 0, 4] and Q(2 + 0 + 4, 3) == 2 == Q(8) - 10 + 4
    assert 3 * Q(2, 3) ** 2 - 5 * Q(2, 3) + 2 == 0 and 3 * Q(5, 6) ** 2 - 5 * Q(5, 6) + 2 == Q(-1, 12)
    # Number Eight
    assert beat((1,) * 8) == (1, 1, 0, 0, -1, 1, -1, 0)
    for d in product((0, 1), repeat=8):
        assert beat(d)[4:6] == beat((0, 0, 0, 0, d[4], d[5], 0, 0))[4:6]
    print('ok')
