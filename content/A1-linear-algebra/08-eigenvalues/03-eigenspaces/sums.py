"""The numbers of A1 8.3: three doors, a dough machine, a shared purse, and bodies that turn."""
A = ((2, 1), (1, 2))
DOUGH = ((2, 0, 0), (0, 2, 0), (0, 0, 5))
PURSE = ((2, 1, 1), (1, 2, 1), (1, 1, 2))
PLATE, BRICK = (1, 1, 2), (10, 13, 5)  # the inertia of a thin round plate (mass 4, radius 1) and of a brick 1 by 2 by 3 (mass 12, along the edges)


def go(m, v):
    return tuple(sum(a * x for a, x in zip(row, v, strict=True)) for row in m)


def rank(m):
    m, r = [[float(x) for x in row] for row in m], 0
    for c in range(len(m[0])):
        k = max(range(r, len(m)), key=lambda i: abs(m[i][c]), default=None)
        if k is None or abs(m[k][c]) < 1e-9:
            continue
        m[r], m[k] = m[k], m[r]
        for i in range(r + 1, len(m)):
            q = m[i][c] / m[r][c]
            m[i] = [a - q * b for a, b in zip(m[i], m[r], strict=True)]
        r += 1
    return r


def family(m, lam):
    """The dimension of the eigenspace of lambda, and 0 when lambda is not an eigenvalue."""
    return len(m) - rank([[x - lam * (i == j) for j, x in enumerate(row)] for i, row in enumerate(m)])


def add(u, v):
    return tuple(a + b for a, b in zip(u, v, strict=True))


if __name__ == '__main__':
    assert [family(A, k) for k in (3, 1, 2)] == [1, 1, 0]
    assert all(go(A, (c, c)) == (3 * c, 3 * c) for c in (1, 2, -6, .5, 10)) and go(A, (4, -4)) == (4, -4)
    assert add((1, 1), (1, -1)) == (2, 0) and go(A, (2, 0)) == (4, 2)
    # the dough: twice as wide in all floor directions, five times as high
    assert go(DOUGH, (1, 0, 0)) == (2, 0, 0) and go(DOUGH, (0, 1, 0)) == (0, 2, 0) and go(DOUGH, (1, 1, 0)) == (2, 2, 0) and go(DOUGH, (3, -2, 0)) == (6, -4, 0)
    assert (family(DOUGH, 2), family(DOUGH, 5)) == (2, 1) and go(DOUGH, (1, 0, 1)) == (2, 0, 5)
    # the purse: everybody keeps what they have and gets the sum of all three
    for v in ((3, 1, 2), (1, -1, 0), (1, 0, -1), (5, -2, -3)):
        assert go(PURSE, v) == tuple(x + sum(v) for x in v)
    assert go(PURSE, (1, 1, 1)) == (4, 4, 4) and (family(PURSE, 1), family(PURSE, 4)) == (2, 1) and go(PURSE, (1, 2, 3)) == (7, 8, 9)
    # one pass and one subtraction: a at 2, b at 3, c at 5
    assert (2 - 5, 3 - 5) == (-3, -2) and (-3) * (2 - 3) == 3
    # turning bodies: thin plate r^2/4, r^2/4, r^2/2 times the mass; brick (b^2 + c^2)/12 times the mass
    assert PLATE == (4 / 4, 4 / 4, 4 / 2) and BRICK == (1 + 9, 4 + 9, 1 + 4) or BRICK == (9 + 1, 9 + 4, 1 + 4)
    assert PLATE[0] == PLATE[1] != PLATE[2] and len(set(BRICK)) == 3
    # think about it
    assert family(((3, 0), (0, 3)), 3) == 2 and family(((1, 0, 0), (0, 1, 0), (0, 0, 0)), 1) == 2 and family(((1, 0, 0), (0, 1, 0), (0, 0, 0)), 0) == 1
    print('ok')
