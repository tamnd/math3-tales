"""The sums of A2 2.6: three halls, three spare machines, sizes, two ways back, a clock, and Number Eight."""
from fractions import Fraction as Q
from itertools import product

SENT = (3, 4, 10, 99)                                       # what Oliver sets in the first hall
BY_HAND = ((3, 3), (4, 4), (5, 2), (3, 0), (0, -3))         # what Alice sets in the middle hall
LONG = (1, 3, 4, 2)                                         # a longer exact row
EIGHT = [[0, 1, 0, 0, 0, 0, 0, 0], [0, 0, 1, 0, 0, 0, 0, 0], [0] * 8, [0] * 8, [0, 0, 0, 0, 0, -1, 0, 0],
         [0, 0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 0, 0, -1], [0, 0, 0, 0, 0, 0, 1, -1]]


def f(x):
    return (x, x)


def g(v):
    return v[0] - v[1]


def rank(rows):
    m, r = [[Q(x) for x in row] for row in rows], 0
    for c in range(len(m[0])):
        k = next((i for i in range(r, len(m)) if m[i][c]), None)
        if k is None:
            continue
        m[r], m[k] = m[k], m[r]
        for i in range(len(m)):
            if i != r and m[i][c]:
                q = m[i][c] / m[r][c]
                m[i] = [a - q * b for a, b in zip(m[i], m[r], strict=True)]
        r += 1
    return r


def passes(row):
    """What goes through each door of an exact row, from left to right; None if no exact row has these sizes."""
    come, out = 0, []
    for n in row:
        come = n - come
        if come < 0:
            return None
        out.append(come)
    return out if out[-1] == 0 else None


def split(v, back):
    """The twin and the part on the way back."""
    b = back(g(v))
    return tuple(p - q for p, q in zip(v, b, strict=True)), b


def oliver(t):
    return (t, 0)


def alice(t):
    return (0, -t)


if __name__ == '__main__':
    assert [g(f(x)) for x in SENT] == [0, 0, 0, 0] and [g(v) for v in BY_HAND] == [0, 0, 3, 3, 3]
    box = list(product(range(-5, 6), repeat=2))
    twins = {f(x) for x in range(-5, 6)}
    assert {v for v in box if g(v) == 0} == twins
    assert {v for v in box if 0 == 0} > twins                                   # the machine that sends all to 0
    assert {v for v in box if v[0] == 0} & twins == {(0, 0)}                    # the machine that reads x
    # sizes
    assert passes((2, 5, 3)) == [2, 3, 0] and passes((1, 2, 1)) == [1, 1, 0]
    assert passes((1, 3, 2)) == [1, 2, 0] and passes((2, 8, 6)) == [2, 6, 0]
    assert passes(LONG) == [1, 2, 2, 0] and 1 - 3 + 4 - 2 == 0
    A, B = [[1, 0], [0, 1], [1, 1], [0, 0], [0, 0]], [[1, 1, -1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]]
    assert rank(A) == 2 and rank(B) == 3                                        # such a row 2, 5, 3 exists
    assert all(sum(B[i][k] * A[k][j] for k in range(5)) == 0 for i in range(3) for j in range(2))
    # the slope: b + 2cx of a + bx + cx^2; each b + cx is the slope of bx + cx^2/2
    for b, c in product(range(-4, 5), repeat=2):
        p = (0, Q(b), Q(c, 2))
        assert (p[1], 2 * p[2]) == (b, c)
    # Number Eight: one beat, and the sizes of the images
    assert rank(EIGHT) == 6 and all(row[0] == row[3] == 0 for row in EIGHT)
    m, sizes = EIGHT, [8, 6]
    for _ in range(3):
        m = [[sum(a * b for a, b in zip(row, col, strict=True)) for col in zip(*EIGHT, strict=True)] for row in m]
        sizes.append(rank(m))
    assert sizes == [8, 6, 5, 4, 4]
    # two ways back
    assert split((5, 2), oliver) == ((2, 2), (3, 0)) and split((5, 2), alice) == ((5, 5), (0, -3))
    for t, u in product(range(-4, 5), repeat=2):
        for back in (oliver, alice):
            assert g(back(t)) == t and back(t + u) == tuple(a + b for a, b in zip(back(t), back(u), strict=True))
    for v in box:
        for back in (oliver, alice):
            # exactly one twin and one vector on the way back have the sum v
            assert sum(tuple(a + b for a, b in zip(f(x), back(t), strict=True)) == v for x in range(-20, 21) for t in range(-20, 21)) == 1
    # slope 2x: the curves x^2 and x^2 - 1 are 0 at 0 and at 1
    assert 0 ** 2 == 0 and 1 ** 2 - 1 == 0
    # the clocks with 2, 4 and 2 hours
    assert {2 * h % 4 for h in range(2)} == {h for h in range(4) if h % 2 == 0} == {0, 2} and {h % 2 for h in range(4)} == {0, 1}
    assert [h for h in range(4) if h % 2 == 1] == [1, 3] and [2 * h % 4 for h in (1, 3)] == [2, 2]
    assert all(2 * h % 4 != 1 for h in range(4))                                # 2 has no reciprocal there
    # questions
    assert all(2 * x - 2 * x == 0 for x in range(9)) and 1 - 2 == -1
    assert [n for n in range(20) if passes((2, 5, n, 1))] == [4] and passes((2, 5, 4, 1)) == [2, 3, 1, 0]
    way = (Q(5, 3), Q(2, 3))
    assert g(way) == 1 and tuple(3 * w for w in way) == (5, 2)
    print('ok')
