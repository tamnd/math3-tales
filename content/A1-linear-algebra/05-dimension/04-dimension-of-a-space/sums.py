"""The numbers of A1 5.4: the price list, the roof, the curves with three handles and the shortcut."""
from fractions import Fraction as F

ROOF = ((2, 0, 1), (0, 2, 1))   # two arrows on the roof: east, north, up
LONG = (17, -4)                  # the clever key of the rival
HANDLES = (1, F(-1), F(1, 2))    # a, b, c of the first curve in the picture


def rank(rows):
    rows, r = [[F(x) for x in row] for row in rows], 0
    for j in range(len(rows[0]) if rows else 0):
        p = next((i for i in range(r, len(rows)) if rows[i][j]), None)
        if p is None:
            continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r + 1, len(rows)):
            k = rows[i][j] / rows[r][j]
            rows[i] = [x - k * y for x, y in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def roof(x, y):
    """The height of the roof above the point (x, y)."""
    return F(x + y, 2)


def curve(x, a, b, c):
    return a + b * x + c * x * x


if __name__ == '__main__':
    assert rank([LONG]) == 1 and rank([LONG, (1, 0)]) == 2 and rank([LONG, (1, 0), (0, 1)]) == 2
    # the roof z = (x + y)/2: the height has no choice, and the two arrows reach each point of it
    p, q = ROOF
    assert all(p[2] * F(x, 2) + q[2] * F(y, 2) == roof(x, y) for x in range(-6, 7) for y in range(-6, 7))
    assert rank(ROOF) == 2 and roof(3, 1) == 2
    # polynomials: a + bx + cx^2 with p(1) = 0 is b(x - 1) + c(x^2 - 1)
    assert all(curve(x, -b - c, b, c) == b * (x - 1) + c * (x * x - 1) for x in range(-3, 4) for b in range(-3, 4) for c in range(-3, 4))
    # 1, x - 1, (x - 1)^2 as lists of three numbers
    assert rank([(1, 0, 0), (-1, 1, 0), (1, -2, 1)]) == 3
    # symmetric matrices of size 3: the places on and above the diagonal
    assert sum(1 for i in range(3) for j in range(3) if i <= j) == 6
    assert len(range(0, 11)) == 11 and 10 * 10 == 100 and 1920 * 1080 * 3 == 6_220_800
    print('ok')
