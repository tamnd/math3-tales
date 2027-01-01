"""The numbers of A2 3.3: the page of the book, read by rows and by columns, two clerks, and an inspector without a push."""
from fractions import Fraction as Q

GAUGES = [(1, 2), (1, -1), (1, 0)]               # x + 2y, x - y, x
PUSHES = [(1, 1), (3, 1), (2, -1)]
PAGE = [[3, 5, 0], [0, 2, 3], [1, 3, 2]]         # one row for each gauge
V = (3, 1)
RODS = ((2, 1), (1, 1))                          # the rods of the second clerk
DUAL = ((1, -1), (-1, 2))                        # their gauges
VIEWER, FILM = (2, 1), (3, 1)                    # points for a joke and for a chase; jokes and chases


def read(gauge, push):
    return sum(a * x for a, x in zip(gauge, push, strict=True))


def mix(a, u, b, v):
    return tuple(a * x + b * y for x, y in zip(u, v, strict=True))


def clerk(rods, push):
    """The gauge that a clerk with these rods writes for a push: the same amounts, with the dual basis in the place of the rods."""
    (p, r), (q, s) = rods
    d = p * s - q * r
    first, second = (Q(s, d), Q(-q, d)), (Q(-r, d), Q(p, d))
    return mix(read(first, push), first, read(second, push), second)


if __name__ == '__main__':
    assert [[read(g, v) for v in PUSHES] for g in GAUGES] == PAGE
    # the inspector with the push (3, 1) is fair: x + 2y and x - y together are 2x + y
    assert mix(1, GAUGES[0], 1, GAUGES[1]) == (2, 1) and read((2, 1), V) == 7 == 5 + 2 and read(mix(3, GAUGES[1], 0, (0, 0)), V) == 6
    small = range(-3, 4)
    for a in small:
        for b in small:
            g = (a, b)
            assert read(g, V) == 3 * a + b                                                      # the lines 3a + b = k in the plane of the gauges
            assert read(g, mix(1, PUSHES[0], 1, PUSHES[2])) == read(g, PUSHES[0]) + read(g, PUSHES[2])
            assert read(g, (5, 1)) == 5 * a + b                                                 # the inspector with the answers 5 and 1
    # different pushes are told apart by x or by y
    assert all(any(read(g, (x, y)) != 0 for g in ((1, 0), (0, 1))) for x in small for y in small if (x, y) != (0, 0))
    # two clerks and the push (1, 0)
    assert mix(1, RODS[0], -1, RODS[1]) == (1, 0) and mix(1, DUAL[0], -1, DUAL[1]) == (2, -3)
    assert clerk(((1, 0), (0, 1)), (1, 0)) == (1, 0) and clerk(RODS, (1, 0)) == (2, -3)
    # twice the clerk: pushes to gauges to inspectors, the same for both; the inspector of (1, 0) answers a for ax + by
    for rods in (((1, 0), (0, 1)), RODS):
        (p, r), (q, s) = rods
        d = p * s - q * r
        gauges = ((Q(s, d), Q(-q, d)), (Q(-r, d), Q(p, d)))
        for push in PUSHES + [(1, 0)]:
            c = [read(g, push) for g in gauges]
            for g in GAUGES:                     # a gauge is known by its readings on the rods, and an inspector i answers with the i-th one
                assert sum(k * read(g, rod) for k, rod in zip(c, rods, strict=True)) == read(g, push)
    # the upper road with two different bases: the gauge x is 2 and 1 in the dual basis of the second clerk, and that leads to (5, 3)
    assert mix(2, DUAL[0], 1, DUAL[1]) == (1, 0) and mix(2, RODS[0], 1, RODS[1]) == (5, 3)
    assert read(VIEWER, FILM) == 7 and read((0, 5), FILM) == 5
    # the endless shelf: if all coefficients of a recipe are 0, its sum is 0 and not 1
    assert sum([0] * 50) == 0
    assert [read((3, -1), v) for v in ((1, 2),)] == [1]
    print('ok')
