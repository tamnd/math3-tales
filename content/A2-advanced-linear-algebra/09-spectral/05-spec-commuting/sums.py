"""The numbers of A2 9.5: three plates with one set-up, a fourth that does not fit, a plane with free choice, and four stools in a ring."""
from fractions import Fraction as F
from itertools import combinations

A, B, C, D = [[2, 1], [1, 2]], [[0, 1], [1, 0]], [[5, 3], [3, 5]], [[1, 0], [0, 3]]
RODS = [(1, 1), (1, -1)]
E, G = [[3, 0, 0], [0, 3, 0], [0, 0, 1]], [[0, 1, 0], [1, 0, 0], [0, 0, 5]]     # G is called F in the tale
COMMON = [(1, 1, 0), (1, -1, 0), (0, 0, 1)]
RING = [[1, 2, 0, 0], [0, 1, 2, 0], [0, 0, 1, 2], [2, 0, 0, 1]]
STEP = [[0, 1, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1], [1, 0, 0, 0]]
WAVES = [(1, 1, 1, 1), (1, -1, 1, -1), (1, 1j, -1, -1j), (1, -1j, -1, 1j)]


def times(a, b):
    return [[sum(x * y for x, y in zip(row, column, strict=True)) for column in zip(*b, strict=True)] for row in a]


def run(m, v):
    return tuple(sum(x * y for x, y in zip(row, v, strict=True)) for row in m)


def mix(a, b, c):
    """The machine a + c b."""
    return [[x + c * y for x, y in zip(p, q, strict=True)] for p, q in zip(a, b, strict=True)]


def number(m, v):
    """The number with which m keeps the line of v, or None."""
    w = run(m, v)
    at = next(k for k, x in enumerate(v) if x)
    n = w[at] / v[at] if isinstance(w[at] / v[at], complex) else F(w[at], v[at])
    return n if all(abs(p - n * q) < 1e-12 for p, q in zip(w, v, strict=True)) else None


def lines(c):
    """The three numbers of E + c F on the common rods."""
    return [number(E, v) + c * number(G, v) for v in COMMON]


if __name__ == '__main__':
    assert [[number(m, v) for v in RODS] for m in (A, B, C)] == [[3, 1], [1, -1], [8, 2]]
    assert all(times(p, q) == times(q, p) for p, q in combinations((A, B, C), 2)) and times(A, B) == [[1, 2], [2, 1]]
    # the table with the push (1, 0)
    e = (1, 0)
    assert run(B, run(A, e)) == run(A, run(B, e)) == (1, 2)
    assert run(C, run(A, e)) == run(A, run(C, e)) == (13, 11)
    assert run(C, run(B, e)) == run(B, run(C, e)) == (3, 5)
    assert run(D, run(B, e)) == (0, 3) and run(B, run(D, e)) == (0, 1)
    assert run(D, (1, 1)) == (1, 3) and number(D, (1, 1)) is None
    # the plane in which E accepts all rods
    assert times(E, G) == times(G, E) and run(G, (1, 0, 0)) == (0, 1, 0)
    assert [[number(m, v) for v in COMMON] for m in (E, G)] == [[3, 3, 1], [1, -1, 5]]
    assert all(run(E, run(G, (a, b, 0))) == tuple(3 * k for k in run(G, (a, b, 0))) for a in range(-3, 4) for b in range(-3, 4))
    # mixtures
    assert mix(A, B, -1) == [[2, 0], [0, 2]] and [number(mix(A, B, 1), v) for v in RODS] == [4, 0]
    assert mix(E, G, 1) == [[3, 1, 0], [1, 3, 0], [0, 0, 6]] and lines(1) == [4, 2, 6] == [number(mix(E, G, 1), v) for v in COMMON]
    bad = {F(p, q) for q in range(1, 13) for p in range(-60, 61) if len(set(lines(F(p, q)))) < 3}
    assert bad == {0, F(1, 3), F(1, 2)}
    # four stools in a ring
    assert mix([[int(i == j) for j in range(4)] for i in range(4)], STEP, 2) == RING
    assert [number(STEP, v) for v in WAVES] == [1, -1, 1j, -1j] and [number(RING, v) for v in WAVES] == [3, -1, 1 + 2j, 1 - 2j]
    assert all(sum(complex(p).conjugate() * q for p, q in zip(u, v, strict=True)) == 0 for u, v in combinations(WAVES, 2))
    # think about it
    ones = [[1, 1], [1, 1]]
    assert times(ones, A) == times(A, ones) == [[3, 3], [3, 3]] and [number(ones, v) for v in RODS] == [2, 0]
    neigh = [[0, 1, 0, 1], [1, 0, 1, 0], [0, 1, 0, 1], [1, 0, 1, 0]]
    assert [number(neigh, v) for v in WAVES] == [2, -2, 0, 0]
    print('ok')
