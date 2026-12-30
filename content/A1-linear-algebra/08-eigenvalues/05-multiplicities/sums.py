"""Numbers of A1 8.5: two crates with one label, chairs and guests, two arrows that close."""
from fractions import Fraction

TWICE = ((2, 0), (0, 2))
SLANT = ((2, 1), (0, 2))
HIDDEN = ((3, 1), (-1, 1))


def go(m, v):
    return tuple(sum(a * b for a, b in zip(r, v, strict=True)) for r in m)


def mul(m, n):
    return tuple(zip(*(go(m, c) for c in zip(*n, strict=True)), strict=True))


def label(m):
    """Trace and determinant of a machine with two rows: together they are its polynomial."""
    return m[0][0] + m[1][1], m[0][0] * m[1][1] - m[0][1] * m[1][0]


def rank(m):
    m, r = [[Fraction(x) for x in row] for row in m], 0
    for c in range(len(m[0])):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(r + 1, len(m)):
            f = m[i][c] / m[r][c]
            m[i] = [a - f * b for a, b in zip(m[i], m[r], strict=True)]
        r += 1
    return r


def guests(m, x):
    """Geometric multiplicity of the number x."""
    n = len(m)
    return n - rank([[m[i][j] - x * (i == j) for j in range(n)] for i in range(n)])


def path(k):
    """(0, 1) after k passes through the slanting machine."""
    v = (0, 1)
    for _ in range(k):
        v = go(SLANT, v)
    return v


if __name__ == '__main__':
    assert label(TWICE) == label(SLANT) == label(HIDDEN) == (4, 4)
    assert go(TWICE, (1, 0)) == go(SLANT, (1, 0)) == (2, 0)
    assert go(TWICE, (0, 1)) == (0, 2) and go(SLANT, (0, 1)) == (1, 2)
    assert [guests(m, 2) for m in (TWICE, SLANT, HIDDEN)] == [2, 1, 1] and go(HIDDEN, (1, -1)) == (2, -2)
    # the machines with three rows of the table
    three = [((3, 0, 0), (0, 3, 0), (0, 0, 3)), ((3, 1, 0), (0, 3, 0), (0, 0, 3)), ((3, 1, 0), (0, 3, 1), (0, 0, 3))]
    assert [guests(m, 3) for m in three] == [3, 2, 1]
    purses = ((2, 1, 1), (1, 2, 1), (1, 1, 2))
    assert guests(purses, 1) == 2 and guests(purses, 4) == 1 and sum(purses[i][i] for i in range(3)) == 1 + 1 + 4
    # two arrows that close
    for e in (1, Fraction(1, 2), Fraction(1, 10), Fraction(1, 100)):
        near = ((2, 1), (0, 2 + e))
        assert go(near, (1, 0)) == (2, 0) and go(near, (1, e)) == (2 + e, (2 + e) * e)
    # the hidden machine is the slanting one, seen from (1, -1) and (1, 0)
    p, back = ((1, 1), (-1, 0)), ((0, -1), (1, 1))
    assert mul(p, back) == ((1, 0), (0, 1)) and mul(mul(back, HIDDEN), p) == SLANT
    assert [path(k) for k in range(6)] == [(0, 1), (1, 2), (4, 4), (12, 8), (32, 16), (80, 32)]
    assert all(path(k) == (Fraction(k * 2 ** k, 2), 2 ** k) for k in range(30)) and path(20)[0] / path(20)[1] == 10
    # long parts that nearly cancel
    assert [1000 * a - 1000 * b for a, b in ((1, 1), (Fraction(1, 1000), 0))] == [0, 1] and go(HIDDEN, (1, 0)) == (3, -1)
    # questions
    assert guests(((3, 1, 0), (0, 3, 0), (0, 0, 3)), 3) == 2 and guests(((1, 7), (0, 4)), 1) == guests(((1, 7), (0, 4)), 4) == 1
    print('ok')
