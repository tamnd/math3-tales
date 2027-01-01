"""Numbers of N2 8.5: a ring on a ball, its guides, and the piston of a locomotive."""
from fractions import Fraction as Q
from math import cos, isclose, pi, sin, sqrt

FLY = (1, 2, 1)
SIX = [((1, 2, 1), 'y'), ((Q(2, 3), Q(5, 3), Q(5, 3)), 'x'), ((1, 1, 2), 'z'),
       ((Q(5, 3), Q(2, 3), Q(5, 3)), 'y'), ((2, 1, 1), 'x'), ((Q(5, 3), Q(5, 3), Q(2, 3)), 'z')]
ROD = 3


def readings(x, y, z):
    """The square of the distance from the middle of the ball, and the sum that the board fixes."""
    return x * x + y * y + z * z, x + y + z


def others(t):
    """If one of the three numbers is t: the two others, the larger first, or None."""
    s, q = 4 - t, 6 - t * t
    d = 2 * q - s * s
    return None if d < 0 else ((s + sqrt(d)) / 2, (s - sqrt(d)) / 2)


def table(x, y, z):
    return [[2 * x, 2 * y, 2 * z], [1, 1, 1]]


def block(rows, i, j):
    return rows[0][i] * rows[1][j] - rows[0][j] * rows[1][i]


def solve(rows, guide, step):
    """The two other steps, if the guide goes by this step (Cramer's rule)."""
    i, j = [k for k in range(3) if k != guide]
    d = block(rows, i, j)
    r = [-rows[0][guide] * step, -rows[1][guide] * step]
    return (r[0] * rows[1][j] - rows[0][j] * r[1]) / d, (rows[0][i] * r[1] - r[0] * rows[1][i]) / d


def ring(t):
    """Places on the ring, t an angle. The fly is at t = 0."""
    m, r = 4 / 3, sqrt(2 / 3)
    a = (-1 / sqrt(6), 2 / sqrt(6), -1 / sqrt(6))
    b = (1 / sqrt(2), 0, -1 / sqrt(2))
    return tuple(m + r * (cos(t) * a[i] + sin(t) * b[i]) for i in range(3))


def piston(t):
    """Place of the piston if the crank stands at the angle t."""
    return cos(t) + sqrt(ROD ** 2 - sin(t) ** 2)


if __name__ == '__main__':
    assert readings(*FLY) == (6, 4)
    for p, _ in SIX:
        assert readings(*p) == (6, 4)
    for t, y, z in ((.9, 1.989, 1.111), (1, 2, 1), (1.1, 1.991, .909), (1.2, 1.966, .834)):
        a = others(t)
        assert round(a[0], 3) == y and round(a[1], 3) == z, a
        assert all(isclose(u, v) for u, v in zip(readings(t, *a), (6, 4), strict=True))
    assert [round(v, 3) for v in others(1.9)] == [1.354, .746] and others(2.1) is None
    assert others(1) == (2, 1)
    assert all(isclose(u, v, abs_tol=1e-12) for u, v in zip(ring(0), FLY, strict=True))
    for i in range(6):
        for u, v in zip(ring(i * pi / 3), SIX[-i][0], strict=True):
            assert isclose(u, v)
    ts = [ring(k * pi / 5000) for k in range(10000)]
    assert all(isclose(readings(*p)[0], 6) and isclose(readings(*p)[1], 4) for p in ts)
    assert isclose(max(p[1] for p in ts), 2) and isclose(min(p[1] for p in ts), 2 / 3, rel_tol=1e-6)
    # the table at the fly, its three blocks and the steps
    t = table(*FLY)
    assert t == [[2, 4, 2], [1, 1, 1]]
    assert (block(t, 1, 2), block(t, 0, 2), block(t, 0, 1)) == (2, 0, -2)
    assert solve(t, 0, Q(1, 10)) == (0, Q(-1, 10)) and solve(t, 2, Q(1, 10)) == (Q(-1, 10), 0)
    # at most one block is 0 on the ring, and it is 0 at the six places
    for p, name in SIX:
        d = [block(table(*p), *ij) for ij in ((1, 2), (0, 2), (0, 1))]
        assert [v == 0 for v in d] == [c == name for c in 'xyz'], d
    # the three readings of Alice: the determinant is the block
    g = [[1, 0, 0], *t]
    det = sum(g[0][i] * (g[1][(i + 1) % 3] * g[2][(i + 2) % 3] - g[1][(i + 2) % 3] * g[2][(i + 1) % 3]) for i in range(3))
    assert det == 2
    # the ball that only touches the board
    assert 3 * Q(4, 3) ** 2 == Q(16, 3) and sum([Q(4, 3)] * 3) == 4
    # piston: conditions, block 4 y w, ends of its way
    assert isclose(piston(0), 4) and isclose(piston(pi), 2)
    for k in range(1, 12):
        a = k * .5
        x, y, w = cos(a), sin(a), piston(a)
        assert isclose((w - x) ** 2 + y * y, 9)
        assert isclose(2 * x * 2 * y - 2 * y * (-2 * (w - x)), 4 * y * w, abs_tol=1e-12)
    a = pi / 2
    h = 1e-5
    assert isclose((piston(a + h) - piston(a - h)) / (2 * h), -1, rel_tol=1e-6)
    assert abs(piston(h) - piston(-h)) < 1e-12 and round(piston(pi / 18), 3) == 3.980
    assert round(piston(pi / 2), 3) == 2.828
    # questions
    assert readings(2, 1, 1) == (6, 4) and [block(table(2, 1, 1), *ij) for ij in ((1, 2), (0, 2), (0, 1))] == [0, 2, 2]
    assert [round(v, 3) for v in others(1.1)] == [1.991, .909] and solve(table(2, 1, 1), 1, Q(1, 10)) == (0, Q(-1, 10))

    def two(x, y, u, v):
        return x * x - y * y + u * v, 2 * x * y + u - v
    assert two(1, 0, 0, 0) == (1, 0)
    e = Q(1, 10 ** 6)
    at = [1, 0, 0, 0]
    cols = []
    for i in range(4):
        hi, lo = at.copy(), at.copy()
        hi[i] += e
        lo[i] -= e
        cols.append([(a - b) / (2 * e) for a, b in zip(two(*hi), two(*lo), strict=True)])
    assert cols == [[2, 0], [0, 2], [0, 1], [0, -1]]
    print('sums of N2 8.5 are right')
