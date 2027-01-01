"""The numbers of A2 3.5: a machine with two handles and three pointers, a gauge at its exit, and what this gauge is at the entrance."""
from fractions import Fraction as Q

PLATE = ((1, 1), (0, 2), (1, 0))                 # p = x + y, q = 2y, r = x
NEXT = ((1, 1, 1), (0, 1, 0))                    # the second machine: s = p + q + r, t = q
EXIT = (1, 0, -1)                                # p - r
LAST = (1, -1)                                   # s - t
BLIND = (2, -1, -2)                              # 2p - q - 2r
PUSHES = [(1, 1), (3, 0), (2, -1), (3, 1)]
MISSED = (0, 0, 1)                               # a place that no push reaches
HILL = (0, 3, 1)                                 # 0 + 3t + t^2
MINUTES = (15, 4)                                # Oliver on foot, the cap on the belt


def read(gauge, place):
    return sum(a * x for a, x in zip(gauge, place, strict=True))


def run(plate, v):
    return tuple(read(row, v) for row in plate)


def back(gauge, plate):
    """The row of the gauge times the plate: the same gauge, read at the entrance."""
    return tuple(sum(g * row[j] for g, row in zip(gauge, plate, strict=True)) for j in range(len(plate[0])))


def turned(plate):
    return tuple(zip(*plate, strict=True))


def product(b, a):
    return tuple(back(row, a) for row in b)


def slope(h):
    return tuple(k * c for k, c in enumerate(h))[1:]


def value(h, t):
    return sum(c * t ** k for k, c in enumerate(h))


def area(h):
    """The area under h from 0 to 1."""
    return sum(Q(c, k + 1) for k, c in enumerate(h))


if __name__ == '__main__':
    assert [run(PLATE, v) for v in PUSHES] == [(2, 2, 1), (3, 0, 3), (1, -2, 2), (4, 2, 3)]
    assert [read(EXIT, run(PLATE, v)) for v in PUSHES] == [1, 0, -1, 1] == [v[1] for v in PUSHES]
    assert back(EXIT, PLATE) == (0, 1) == run(turned(PLATE), EXIT)
    assert [back(g, PLATE) for g in ((1, 0, 0), (0, 1, 0), (0, 0, 1))] == list(PLATE) and back(BLIND, PLATE) == (0, 0)
    assert read(BLIND, MISSED) == -2
    grid = [(x, y) for x in range(-4, 5) for y in range(-4, 5)]
    for g in (EXIT, BLIND, (3, -2, 5)):
        assert all(read(back(g, PLATE), v) == read(g, run(PLATE, v)) for v in grid)
    # only the multiples of BLIND come back as 0
    span = range(-6, 7)
    lost = [(a, b, c) for a in span for b in span for c in span if back((a, b, c), PLATE) == (0, 0)]
    assert lost == [(2 * k, -k, -2 * k) for k in range(-3, 4)]
    # two machines, by two ways
    assert back(LAST, NEXT) == (1, 0, 1) and back((1, 0, 1), PLATE) == (2, 1)
    both = product(NEXT, PLATE)
    assert both == ((2, 3), (0, 2)) and back(LAST, both) == (2, 1)
    assert turned(both) == product(turned(PLATE), turned(NEXT))
    # the hill and its steepness
    assert slope(HILL) == (3, 2) and area(slope(HILL)) == 4 == value(HILL, 1) - value(HILL, 0) == Q(3 + 5, 2)
    for c in range(-3, 4):
        for b in range(-3, 4):
            for a in range(-3, 4):
                h = (c, b, a)
                assert area(slope(h)) == a + b == value(h, 1) - value(h, 0) and value(slope(h), 0) == b
    # a thousand handles
    n = 1000
    assert (n * n + n * n, n ** 3 + n * n) == (2_000_000, 1_001_000_000)
    assert MINUTES[0] - MINUTES[1] == 11
    # the questions
    two = ((2, -1), (1, 3))
    assert back((1, 1), two) == (3, 2) and run(two, (1, 1)) == (1, 4)
    flat = ((1, 1), (2, 2))
    assert back((2, -1), flat) == (0, 0)
    print('ok')
