"""The numbers of A2 9.6: the roots of 5 4 / 4 5, readings of the gauge, mirrors, and four grains."""
from fractions import Fraction as F
from itertools import product

P = [[5, 4], [4, 5]]
ALICE, OLIVER = [[2, 1], [1, 2]], [[1, 2], [2, 1]]
HALF = [[F(5, 2), 2], [2, F(5, 2)]]
RODS = [(1, 1), (1, -1)]
GRAINS = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
MIRROR = [[F(3, 5), F(4, 5)], [F(4, 5), F(-3, 5)]]


def times(a, b):
    return [[sum(x * y for x, y in zip(row, column, strict=True)) for column in zip(*b, strict=True)] for row in a]


def flip(m):
    return [list(c) for c in zip(*m, strict=True)]


def run(m, v):
    return tuple(sum(x * y for x, y in zip(row, v, strict=True)) for row in m)


def dot(u, v):
    return sum(x * y for x, y in zip(u, v, strict=True))


def reading(m, v):
    """The gauge: v with the answer of m."""
    return dot(v, run(m, v))


def with_numbers(a, b):
    """The plate with the number a on (1, 1) and b on (1, -1)."""
    return [[F(a + b, 2), F(a - b, 2)], [F(a - b, 2), F(a + b, 2)]]


def averages(points):
    n = len(points)
    return [[F(sum(p[i] * p[j] for p in points), n) for j in range(2)] for i in range(2)]


ROOTS = {(a, b): with_numbers(a, b) for a, b in product((3, -3), (1, -1))}

if __name__ == '__main__':
    one = [[1, 0], [0, 1]]
    assert [run(P, v) for v in RODS] == [(9, 9), (1, -1)]
    assert times(HALF, HALF) == [[F(41, 4), 10], [10, F(41, 4)]] and F(9, 2) ** 2 == F(81, 4) and run(HALF, (1, 1)) == (F(9, 2), F(9, 2))
    assert run(HALF, (1, -1)) == (F(1, 2), F(-1, 2)) and averages([run(OLIVER, g) for g in GRAINS]) == P
    assert all(averages([run(m, g) for g in GRAINS]) == P for m in ROOTS.values())
    assert times(ALICE, ALICE) == times(OLIVER, OLIVER) == P
    assert run(ALICE, (1, 0)) == (2, 1) and run(OLIVER, (1, 0)) == (1, 2) and run(ALICE, (2, 1)) == run(OLIVER, (1, 2)) == (5, 4)
    assert ROOTS[3, 1] == ALICE and ROOTS[3, -1] == OLIVER and ROOTS[-3, 1] == [[-1, -2], [-2, -1]] and ROOTS[-3, -1] == [[-2, -1], [-1, -2]]
    assert all(times(m, m) == P for m in ROOTS.values())
    # among whole and half numbers from -5 to 5 there are no roots but these four
    found = [m for m in ([[F(a, 2), F(b, 2)], [F(c, 2), F(d, 2)]] for a, b, c, d in product(range(-10, 11), repeat=4)) if times(m, m) == P]
    assert len(found) == 4 and all(m in ROOTS.values() for m in found)
    # the gauge
    assert [reading(ALICE, v) for v in (*RODS, (1, 0), (2, -1))] == [6, 2, 2, 6]
    assert [reading(OLIVER, v) for v in (*RODS, (1, 0), (2, -1))] == [6, -2, 1, -3]
    for x, y in product(range(-5, 6), repeat=2):
        p, q = F(x + y, 2), F(x - y, 2)                       # pieces p (1, 1) and q (1, -1), squared lengths 2 p^2 and 2 q^2
        assert reading(ALICE, (x, y)) == 3 * 2 * p ** 2 + 1 * 2 * q ** 2 and reading(OLIVER, (x, y)) == 3 * 2 * p ** 2 - 2 * q ** 2
        assert reading([[0, -1], [1, 0]], (x, y)) == 0
    # the machine that does nothing has a root in each mirror
    assert times(MIRROR, MIRROR) == one and run(MIRROR, (2, 1)) == (2, 1) and run(MIRROR, (1, -2)) == (-1, 2)
    # four grains
    assert averages(GRAINS) == one
    assert [run(ALICE, g) for g in GRAINS] == [(3, 3), (1, -1), (-1, 1), (-3, -3)]
    assert [run(OLIVER, g) for g in GRAINS] == [(3, 3), (-1, 1), (1, -1), (-3, -3)]
    assert averages([run(ALICE, g) for g in GRAINS]) == P
    # think about it
    assert times([[3, 1], [1, 3]], [[3, 1], [1, 3]]) == [[10, 6], [6, 10]]
    assert reading([[2, -1], [-1, 2]], (1, 1)) == 2 and run([[2, -1], [-1, 2]], (1, -1)) == (3, -3)
    r = [[1, 1], [0, 1]]
    assert times(flip(r), r) == [[1, 1], [1, 2]] and all(reading(times(flip(r), r), v) == dot(run(r, v), run(r, v)) for v in GRAINS)
    print('ok')
