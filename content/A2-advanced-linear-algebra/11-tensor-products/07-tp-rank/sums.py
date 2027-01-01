"""Sums for A2 11.7: three products in place of four, the seven products of Strassen, blocks, counts, exponents.

The entries of a plate of size 2 are numbered 0 to 3: first row, then second row."""
import math
import random

LEFT, RIGHT = (1, 2, 3, 4), (5, 6, 7, 8)
TABLE = tuple(tuple(a * b for b in RIGHT) for a in LEFT)
# which squares (row, column) of the table of sixteen belong to which entry of the answer
WANTED = (((0, 0), (1, 2)), ((0, 1), (1, 3)), ((2, 0), (3, 2)), ((2, 1), (3, 3)))
ANSWER = tuple(sum(TABLE[i][j] for i, j in squares) for squares in WANTED)
# the seven products: signs on the left plate, signs on the right plate, signs in the answer
SEVEN = (((1, 0, 0, 1), (1, 0, 0, 1), (1, 0, 0, 1)),
         ((0, 0, 1, 1), (1, 0, 0, 0), (0, 0, 1, -1)),
         ((1, 0, 0, 0), (0, 1, 0, -1), (0, 1, 0, 1)),
         ((0, 0, 0, 1), (-1, 0, 1, 0), (1, 0, 1, 0)),
         ((1, 1, 0, 0), (0, 0, 0, 1), (-1, 1, 0, 0)),
         ((-1, 0, 1, 0), (1, 1, 0, 0), (0, 0, 0, 1)),
         ((0, 1, 0, -1), (0, 0, 1, 1), (1, 0, 0, 0)))


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def outer(u, v):
    return tuple(tuple(a * b for b in v) for a in u)


VALUES = tuple(dot(u, LEFT) * dot(v, RIGHT) for u, v, _ in SEVEN)
SIGNS = tuple(outer(u, v) for u, v, _ in SEVEN)


def pattern(k):
    """The 4 by 4 table of signs that the seven products make for entry k of the answer."""
    return tuple(tuple(sum(w[k] * s[i][j] for (_, _, w), s in zip(SEVEN, SIGNS, strict=True)) for j in range(4)) for i in range(4))


def school(a, b):
    n = len(a)
    return [[sum(a[i][k] * b[k][j] for k in range(n)) for j in range(n)] for i in range(n)]


def sign_sum(signs, blocks):
    """Sum of blocks with signs, and the number of additions of blocks."""
    used = [(s, x) for s, x in zip(signs, blocks, strict=True) if s]
    n = len(blocks[0])
    return [[sum(s * x[i][j] for s, x in used) for j in range(n)] for i in range(n)], len(used) - 1


def strassen(a, b, count):
    """Product of two plates of size 2^k. count = [products, additions] of numbers."""
    n = len(a)
    if n == 1:
        count[0] += 1
        return [[a[0][0] * b[0][0]]]
    h = n // 2

    def cut(m):
        return [[line[y:y + h] for line in m[x:x + h]] for x in (0, h) for y in (0, h)]
    a4, b4, parts = cut(a), cut(b), []
    for u, v, _ in SEVEN:
        (x, p), (y, q) = sign_sum(u, a4), sign_sum(v, b4)
        count[1] += (p + q) * h * h
        parts.append(strassen(x, y, count))
    out = []
    for k in range(4):
        x, p = sign_sum([w[k] for _, _, w in SEVEN], parts)
        count[1] += p * h * h
        out.append(x)
    return [out[0][i] + out[1][i] for i in range(h)] + [out[2][i] + out[3][i] for i in range(h)]


def plain(n):
    return 2 * n ** 3 - n ** 2


def one_step(n):
    return 7 * plain(n // 2) + 18 * (n // 2) ** 2


SIZES = ((2, 1), (4, 2), (8, 3), (1024, 10))

if __name__ == '__main__':
    # three products in place of four: (2 + 3t)(4 + 5t) = 8 + 22t + 15t^2
    assert 2 * 4 == 8 and 3 * 5 == 15 and 2 * 5 + 3 * 4 == 22 == (2 + 3) * (4 + 5) - 8 - 15 and (2 + 3) * (4 + 5) == 45 == 8 + 10 + 12 + 15
    assert all((2 + 3 * t) * (4 + 5 * t) == 8 + 22 * t + 15 * t * t for t in range(-5, 6))
    # the sixteen products and the four answers
    assert TABLE == ((5, 6, 7, 8), (10, 12, 14, 16), (15, 18, 21, 24), (20, 24, 28, 32))
    assert ANSWER == (19, 22, 43, 50) and school([[1, 2], [3, 4]], [[5, 6], [7, 8]]) == [[19, 22], [43, 50]]
    # the seven products
    assert VALUES == (65, 35, -2, 8, 24, 22, -30)
    assert (65 + 8 - 24 - 30, -2 + 24, 35 + 8, 65 - 35 - 2 + 22) == ANSWER
    assert tuple(sum(w[k] * m for (_, _, w), m in zip(SEVEN, VALUES, strict=True)) for k in range(4)) == ANSWER
    # the check square by square: this is the proof
    for k in range(4):
        assert pattern(k) == tuple(tuple(int((i, j) in WANTED[k]) for j in range(4)) for i in range(4))
    assert sum(len([x for x in u if x]) - 1 + len([x for x in v if x]) - 1 for u, v, _ in SEVEN) == 10
    assert sum(len([1 for _, _, w in SEVEN if w[k]]) - 1 for k in range(4)) == 8
    # entries that do not commute: blocks, with a real recursion and real counts
    rng = random.Random(11)
    for n, k in SIZES[:3]:
        a, b = ([[rng.randint(-9, 9) for _ in range(n)] for _ in range(n)] for _ in 'ab')
        count = [0, 0]
        assert strassen(a, b, count) == school(a, b) and count[0] == 7 ** k
        assert sum(count) == 7 * 7 ** k - 6 * n * n
    assert [(n ** 3, 7 ** k) for n, k in SIZES] == [(8, 7), (64, 49), (512, 343), (1073741824, 282475249)]
    assert round(1073741824 / 282475249, 1) == 3.8
    # one step pays from size 16 on
    assert 8 * 64 == 512 and 7 * 64 == 448 and 512 + 448 == 960 and 7 * 960 + 18 * 64 == 7872 and 16 * 256 + 15 * 256 == 4096 + 3840 == 7936
    assert SEVEN[2] == ((1, 0, 0, 0), (0, 1, 0, -1), (0, 1, 0, 1)) and sum(len(w) for w in WANTED) == 8
    assert plain(2) == 12 and one_step(2) == 25
    assert all((one_step(n) < plain(n)) == (n > 15) for n in range(2, 400, 2)) and (one_step(16), plain(16)) == (7872, 7936)
    assert all(7 * 7 ** k - 6 * 4 ** k >= plain(2 ** k) for k in range(1, 10)) and 7 * 7 ** 10 - 6 * 4 ** 10 < plain(1024)
    # exponents
    assert round(math.log2(7), 3) == 2.807 and abs(2 ** math.log2(7) - 7) < 1e-12
    assert math.log(23, 3) > math.log(22, 3) > math.log2(7) > math.log(21, 3) and 3 ** 3 == 27 and round(math.log(23, 3), 3) == 2.854
    # think about it: (1 + 2t)(3 + t); size 16; the plates 1 1 / 0 1 and 1 0 / 1 1
    assert (1 * 3, 2 * 1, 3 * 4) == (3, 2, 12) and 12 - 3 - 2 == 7 == 1 * 1 + 2 * 3
    assert (16 ** 3, 7 ** 4) == (4096, 2401)
    A, B = (1, 1, 0, 1), (1, 0, 1, 1)
    assert tuple(dot(u, A) * dot(v, B) for u, v, _ in SEVEN) == (4, 1, -1, 0, 2, -1, 0)
    assert (4 + 0 - 2 + 0, -1 + 2, 1 + 0, 4 - 1 - 1 - 1) == (2, 1, 1, 1)
    assert school([[1, 1], [0, 1]], [[1, 0], [1, 1]]) == [[2, 1], [1, 1]]
    print('ok')
