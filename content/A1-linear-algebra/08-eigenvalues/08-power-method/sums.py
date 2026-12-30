"""Numbers of A1 8.8: slips that go round through a sealed crate, the Rayleigh quotient, the race of two parts and the crates that spoil it."""
A = ((2, 1), (1, 2))
SWAP, TURN = ((0, 1), (1, 0)), ((0, -1), (1, 0))


def go(m, v):
    return tuple(sum(a * b for a, b in zip(r, v, strict=True)) for r in m)


def slips(m, v, n):
    """The slip v and the n slips that come out after it."""
    out = [v]
    for _ in range(n):
        out.append(go(m, out[-1]))
    return out


def rayleigh(m, v):
    return sum(a * b for a, b in zip(v, go(m, v), strict=True)) / sum(a * a for a in v)


def left(small, large, k):
    """The size of the small part, compared with the large one, after k passes from equal parts."""
    return abs(small / large) ** k


def wait(small, large, share=.01):
    """The first pass after which less than this share is left."""
    k = 0
    while left(small, large, k) >= share:
        k += 1
    return k


if __name__ == '__main__':
    x = slips(A, (1, 0), 6)
    assert x == [(1, 0), (2, 1), (5, 4), (14, 13), (41, 40), (122, 121), (365, 364)]
    assert all(v == ((3 ** k + 1) // 2, (3 ** k - 1) // 2) for k, v in enumerate(x))
    assert [round(b / a, 3) for a, b in x[:6]] == [0, .5, .8, .929, .976, .992]
    assert [round(rayleigh(A, v), 6) for v in x] == [2, 2.8, 2.97561, 2.99726, 2.999695, 2.999966, 2.999996]
    assert 14 / 5 == 2.8 and 13 / 4 == 3.25 and 5 * 14 + 4 * 13 == 122 and 5 * 5 + 4 * 4 == 41
    # the foot of the perpendicular: x = (2, 1), Ax = (5, 4), R x = (5.6, 2.8)
    r = rayleigh(A, (2, 1))
    assert abs((5 - 2 * r) * 2 + (4 - r) * 1) < 1e-12 and round(2 * r, 1) == 5.6 and round(r, 1) == 2.8
    assert len(str((3 ** 40 + 1) // 2)) == 19
    assert [round(100 * left(a, b, 5), 1) for a, b in ((1, 3), (4, 5), (.99, 1.01))] == [.4, 32.8, 90.5]
    assert [wait(a, b) for a, b in ((1, 3), (4, 5), (.99, 1.01))] == [5, 21, 231]
    assert slips(A, (1, -1), 3) == [(1, -1)] * 4 and rayleigh(A, (1, -1)) == 1
    assert slips(SWAP, (1, 0), 3) == [(1, 0), (0, 1), (1, 0), (0, 1)] and slips(TURN, (1, 0), 4)[-1] == (1, 0)
    # a crumb: (1.001, -0.999) has 0.001 along (1, 1)
    v = slips(A, (1.001, -.999), 12)[-1]
    assert round(.001 * 3 ** 7, 1) == 2.2 and round(v[1] / v[0], 3) == .996
    # A - 3I has the eigenvalues 0 and -2
    b = ((-1, 1), (1, -1))
    assert go(b, (1, 0)) == (-1, 1) and go(b, (-1, 1)) == (2, -2) and rayleigh(b, (-1, 1)) == -2
    # inverse of A - 0.9 I: 10 and 0.476
    assert round(1 / (1 - .9), 6) == 10 and round(1 / (3 - .9), 3) == .476
    e = ((1.1 / .21, -1 / .21), (-1 / .21, 1.1 / .21))
    assert [round(q, 3) for q in (*e[0], *e[1])] == [5.238, -4.762, -4.762, 5.238]
    y = go(e, (1, 0))
    y = (1, y[1] / y[0])
    z = go(e, y)
    assert round(y[1], 3) == -.909 and round(z[1] / z[0], 3) == -.995
    # a negative number that is the largest in size: -3 and 1
    n = ((-1, -2), (-2, -1))
    assert go(n, (1, 1)) == (-3, -3) and go(n, (1, -1)) == (1, -1) and slips(n, (1, 0), 3)[1:] == [(-1, -2), (5, 4), (-13, -14)]
    # questions
    c = ((4, 1), (2, 3))
    assert slips(c, (1, 0), 3) == [(1, 0), (4, 2), (18, 14), (86, 78)] and go(c, (1, 1)) == (5, 5) and go(c, (1, -2)) == (2, -4)
    d = ((2, 0), (0, 1))
    assert slips(d, (1, 1), 6)[-1] == (64, 1) and slips(d, (0, 1), 3)[-1] == (0, 1)
    assert [left(1, 2, k) < .01 for k in (6, 7)] == [False, True]
    print('ok')
