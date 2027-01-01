"""The numbers of A2 7.2: the beats of one knock, and the plate that they give."""
from fractions import Fraction
from itertools import product

SPREAD = ((2, 0), (0, 3))  # dial 1 times 2, dial 2 times 3
READ = ((0, -6), (1, 5))  # the same machine, read by the beats of (1, 1)
THREE = ((2, 1, 0), (0, 2, 0), (0, 0, 3))
TWICE = ((2, 0), (0, 2))
RABBIT = ((0, 1), (1, 1))  # the recipe x^2 - x - 1


def use(m, v):
    return tuple(sum(a * b for a, b in zip(row, v, strict=True)) for row in m)


def mul(m, n):
    return tuple(zip(*(use(m, c) for c in zip(*n, strict=True)), strict=True))


def beats(m, v, n):
    """The knock and its next n beats."""
    out = [tuple(v)]
    for _ in range(n):
        out.append(use(m, out[-1]))
    return out


def rank(rows):
    rows, r = [[Fraction(x) for x in row] for row in rows], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r + 1, len(rows)):
            f = rows[i][c] / rows[r][c]
            rows[i] = [a - f * b for a, b in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def reach(m, v):
    """How many dimensions one knock reaches."""
    return rank(beats(m, v, len(m) - 1))


def mix(numbers, vectors):
    return tuple(sum(c * v[i] for c, v in zip(numbers, vectors, strict=True)) for i in range(len(vectors[0])))


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det([row[:j] + row[j + 1:] for row in m[1:]]) for j in range(len(m)))


if __name__ == '__main__':
    assert beats(SPREAD, (1, 0), 2) == [(1, 0), (2, 0), (4, 0)] and reach(SPREAD, (1, 0)) == 1
    b = beats(SPREAD, (1, 1), 10)
    assert b[:4] == [(1, 1), (2, 3), (4, 9), (8, 27)] and b[10] == (1024, 59049)
    assert mix((-6, 5), b[:2]) == b[2]
    box = list(product(range(-3, 4), repeat=2))
    assert all(mix((3 * p - 2 * q, q - p), b[:2]) == (p, q) for p, q in box)
    # the new plate: SPREAD S = S READ, where the columns of S are the first two beats
    s = tuple(zip(*b[:2], strict=True))
    assert mul(SPREAD, s) == mul(s, READ)
    # det(xI - READ) = x^2 - 5x + 6, tested at more points than its degree
    assert all((x - 0) * (x - 5) - 6 * -1 == x * x - 5 * x + 6 == (x - 2) * (x - 3) for x in range(-5, 6))
    # three dials
    b = beats(THREE, (1, 1, 0), 2)
    assert b == [(1, 1, 0), (3, 2, 0), (8, 4, 0)] and mix((-4, 4), b[:2]) == b[2] and rank(b) == 2
    b = beats(THREE, (1, 1, 1), 3)
    assert b == [(1, 1, 1), (3, 2, 3), (8, 4, 9), (20, 8, 27)] and det(b[:3]) == -1 and rank(b[:3]) == 3
    assert mix((12, -16, 7), b[:3]) == b[3]
    s, c = tuple(zip(*b[:3], strict=True)), ((0, 0, 12), (1, 0, -16), (0, 1, 7))
    assert mul(THREE, s) == mul(s, c)
    assert all(x**3 - 7 * x**2 + 16 * x - 12 == (x - 2) ** 2 * (x - 3) for x in range(-5, 6))
    assert beats(THREE, (0, 1, 1), 1)[1] == (1, 2, 3) and reach(THREE, (0, 1, 1)) == 3
    # which knocks wake it: the second and the third number must both differ from 0
    assert all((reach(THREE, v) == 3) == (v[1] != 0 and v[2] != 0) for v in product(range(-2, 3), repeat=3) if any(v))
    # 2 and 2: each knock reaches a line
    assert all(reach(TWICE, v) == 1 for v in box if any(v))
    # a plate for the recipe x^2 - x - 1
    assert beats(RABBIT, (1, 0), 6) == [(1, 0), (0, 1), (1, 1), (1, 2), (2, 3), (3, 5), (5, 8)]
    sq = mul(RABBIT, RABBIT)
    assert sq == ((1, 1), (1, 2)) == tuple(tuple(RABBIT[i][j] + (i == j) for j in range(2)) for i in range(2))
    # think about it
    assert beats(SPREAD, (1, 2), 2) == [(1, 2), (2, 6), (4, 18)] and mix((-6, 5), [(1, 2), (2, 6)]) == (4, 18)
    cube = ((0, 0, -5), (1, 0, 2), (0, 1, 0))
    assert beats(cube, (1, 0, 0), 3)[3] == (-5, 2, 0)
    assert all(reach(((2, 0, 0), (0, 2, 0), (0, 0, 3)), v) <= 2 for v in product(range(-2, 3), repeat=3) if any(v))
    print('ok')
