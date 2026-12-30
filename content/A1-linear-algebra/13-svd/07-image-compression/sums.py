"""The numbers of A1 13.7: a photograph of the town with 120 rows and 160 columns, its pieces, a page of sand, lines that lie, stand and slant, and the bill."""
from functools import cache
from math import sin, sqrt
from operator import mul

M, N = 120, 160
KITE, HAND = (15, 46), (97, 104)                            # row and column of the kite, and of the hand that holds the cord


def dice(i, j):
    """A whole number from 0 to 255 that looks like chance, but is the same on each computer."""
    h = (i * 374761393 + j * 668265263) & 0xffffffff
    return ((((h ^ h >> 13) * 1274126177) & 0xffffffff) >> 16) % 256


def town(i, j):
    """The colour of the dot in row i and column j: red, green and blue, each from 0 to 255."""
    c = (214 - i // 2, 226 - i // 3, 240 - i // 5)                                                            # sky
    if i >= 44:
        c = (112, 146, 176)                                                                                   # sea
    if i >= 52:
        c = (134, 156, 104)                                                                                   # meadow
    if abs(i - 90 - 3 * sin(j / 22)) < 5:
        c = (98, 134, 168)                                                                                    # river
    if i >= 78 and abs(j - 74) < 5 + (i - 78) / 9:
        c = (178, 170, 156) if (i // 3 + (j + i // 3 * 2) // 4) % 2 else (150, 142, 130)                      # the stone road
    for left, top, wide, high in ((8, 62, 22, 12), (36, 60, 26, 14), (90, 62, 22, 12), (116, 64, 24, 12), (6, 102, 34, 18), (124, 100, 30, 20)):
        mid, roof = left + wide / 2, high * .75
        if top <= i < top + high and left <= j < left + wide:
            c = (226, 214, 190)
            if top + 3 <= i < top + 8 and (j - left) % 8 in (3, 4, 5):
                c = (70, 72, 84)
        if top - roof <= i < top and abs(j - mid) <= (wide / 2 + 2) * (.35 + .65 * (i - top + roof) / roof):
            c = (176, 62, 46)
    if 14 <= i < 62 and abs(j - 146) <= 3 + (i - 14) / 16:
        c = (250, 248, 244)                                                                                   # the lighthouse
    if 8 <= i < 14 and abs(j - 146) <= 4 - (14 - i) / 3 or i == 18 and abs(j - 146) <= 5:
        c = (120, 50, 44)
    t = (i - KITE[0]) / (HAND[0] - KITE[0])
    if 0 <= t <= 1 and abs(j - KITE[1] - t * (HAND[1] - KITE[1])) < .9:
        c = (74, 70, 76)                                                                                      # the cord
    if abs(i - KITE[0]) / 8 + abs(j - KITE[1]) / 6 <= 1:
        c = (196, 74, 52) if (i < KITE[0]) == (j < KITE[1]) else (240, 206, 110)
    if (i - 98) ** 2 + (j - 110) ** 2 <= 6:
        c = (222, 184, 150)                                                                                   # Oliver, who holds it
    if 101 <= i < 109 and abs(j - 110) <= 2 or 98 <= i < 103 and 103 <= j < 110 and abs((i - 97) - (j - 104) * .8) <= 1:
        c = (52, 84, 120)
    if 109 <= i < 115 and j in (108, 109, 111, 112):
        c = (60, 60, 70)
    return tuple(max(0, min(255, v + dice(i, j) // 52 - 2)) for v in c)


def grey(c):
    return round(.3 * c[0] + .59 * c[1] + .11 * c[2])


def dot(a, b):
    return sum(map(mul, a, b))


@cache
def pieces(table):
    """All pieces of a table: the weight, the left strip and the upper strip, heaviest first. The rows are turned in pairs until they are at right angles."""
    rows = [list(map(float, r)) for r in table]
    left = [[float(i == j) for j in range(len(rows))] for i in range(len(rows))]
    for _ in range(30):
        still = True
        for p in range(len(rows)):
            for q in range(p + 1, len(rows)):
                g, x, y = dot(rows[p], rows[q]), dot(rows[p], rows[p]), dot(rows[q], rows[q])
                if g * g <= 1e-18 * x * y:
                    continue
                still = False
                z = (y - x) / (2 * g)
                t = (1 if z >= 0 else -1) / (abs(z) + sqrt(1 + z * z))
                c = 1 / sqrt(1 + t * t)
                s = t * c
                for w in (rows, left):
                    w[p], w[q] = [c * e - s * f for e, f in zip(w[p], w[q], strict=True)], [s * e + c * f for e, f in zip(w[p], w[q], strict=True)]
        if still:
            break
    out = [(sqrt(dot(r, r)), u, r) for r, u in zip(rows, left, strict=True)]
    return tuple(sorted(((w, tuple(u), tuple(v / w for v in r) if w > 1e-9 else r) for w, u, r in out), key=lambda p: -p[0]))


def built(table, k, start=0):
    """The sum of the pieces from start to k."""
    some = pieces(table)[start:k]
    return [[sum(w * u[i] * v[j] for w, u, v in some) for j in range(len(table[0]))] for i in range(len(table))]


def typical(table, k):
    """The typical miss of a dot after k pieces. It comes from the weights that are left."""
    return sqrt(sum(w * w for w, _, _ in pieces(table)[k:]) / (len(table) * len(table[0])))


def share(table, k):
    all_ = [w * w for w, _, _ in pieces(table)]
    return sum(all_[:k]) / sum(all_)


COLOUR = tuple(tuple(town(i, j) for j in range(N)) for i in range(M))
PHOTO = tuple(tuple(grey(c) for c in row) for row in COLOUR)
SANDY = tuple(tuple(dice(i + 500, j + 900) for j in range(N)) for i in range(M))


def cost(m, n, k):
    return k * (m + n + 1)


def clock(numbers):
    """The time for so many numbers, two in a second, as hours, minutes and seconds."""
    s = numbers / 2
    return int(s // 3600), int(s % 3600 // 60), s % 60


BILL = {k: (cost(M, N, k), round(100 * cost(M, N, k) / (M * N), 1), clock(cost(M, N, k))) for k in (1, 5, 10, 20)}
WAVES = ((0, 1), (2, 0), (2, 1), (7, 7))                    # four of the 64 waves of a small square: how often it changes, downwards and to the right

if __name__ == '__main__':
    # the photograph as it is
    dots = [v for r in PHOTO for v in r]
    assert M * N == len(dots) == 19200 and clock(19200) == (2, 40, 0) and 0 <= min(dots) and max(dots) <= 255
    # the bill
    assert BILL == {1: (281, 1.5, (0, 2, 20.5)), 5: (1405, 7.3, (0, 11, 42.5)), 10: (2810, 14.6, (0, 23, 25)), 20: (5620, 29.3, (0, 46, 50))}
    assert cost(M, N, 68) == 19108 < M * N < cost(M, N, 69)
    # what is wrong after 1, 5, 10 and 20 pieces, counted dot by dot, and from the weights that are left
    for k, miss in ((1, 29.4), (5, 17.9), (10, 11.6), (20, 7.8)):
        b = built(PHOTO, k)
        d = [x - y for r, s in zip(PHOTO, b, strict=True) for x, y in zip(r, s, strict=True)]
        assert abs(sqrt(sum(v * v for v in d) / 19200) - typical(PHOTO, k)) < 1e-6
        assert round(typical(PHOTO, k), 1) == miss
    high = max((v, i, j) for i, r in enumerate(built(PHOTO, 10)) for j, v in enumerate(r))
    assert round(high[0]) == 264 and high[1:] == (15, 148) and round(100 * share(PHOTO, 1)) == 97       # this dot is in the lighthouse
    # the same ten pieces with four decimals in the strips, and the bill in digits
    some = [(round(w), [round(x, 4) for x in u], [round(x, 4) for x in v]) for w, u, v in pieces(PHOTO)[:10]]
    d = [PHOTO[i][j] - sum(w * u[i] * v[j] for w, u, v in some) for i in range(M) for j in range(N)]
    assert round(sqrt(sum(v * v for v in d) / 19200), 1) == 11.6
    digits = 4 * 10 * (M + N) + sum(len(str(w)) for w, _, _ in some)
    assert 11200 <= digits < 11250 and 3 * M * N == 57600 and round(57600 / digits) == 5 and round(19200 / 2810) == 7
    slope = (HAND[1] - KITE[1]) / (HAND[0] - KITE[0])
    cord = sum(KITE[0] <= i <= HAND[0] and abs(j - KITE[1] - (i - KITE[0]) * slope) < .9 for i in range(M) for j in range(N))
    assert cord == 147 and 100 * cord < M * N
    assert [round(p[0]) for p in pieces(PHOTO)[:3]] == [24439, 2076, 1707] and round(pieces(PHOTO)[9][0]) == 605
    # the message: twenty pieces and four numbers for the cord
    assert cost(M, N, 20) + 4 == 5624 and cost(M, N, 120) == 33720 and round(100 * 33720 / 19200, 1) == 175.6 and clock(33720) == (4, 41, 0)
    # sand
    assert [round(typical(SANDY, k), 1) for k in (1, 10, 20)] == [73.4, 64.8, 56.3]
    assert [round(p[0]) for p in pieces(SANDY)[:3]] == [17652, 1714, 1666] and round(pieces(SANDY)[9][0]) == 1483
    # lines in a square of eight times eight dots
    square = [(i, j) for i in range(8) for j in range(8)]
    lie, stand, slant = (tuple(tuple(int(dark(i, j)) for _, j in square[8 * i:8 * i + 8]) for i in range(8)) for dark in
                         (lambda i, j: i == 3, lambda i, j: j == 3, lambda i, j: i == j))
    assert [sum(w > 1e-9 for w, _, _ in pieces(m)) for m in (lie, stand, slant)] == [1, 1, 8]
    assert all(abs(w - 1) < 1e-12 for w, _, _ in pieces(slant))
    white = tuple(tuple(255 - 255 * v for v in r) for r in slant)
    assert [round(w, 6) for w, _, _ in pieces(white)] == [1785] + [255] * 7
    # a million
    assert [cost(1000, 1000, k) for k in (1, 10)] == [2001, 20010]
    assert divmod(500000, 86400) == (5, 68000)
    assert 3 * 2810 == 8430 and 3 * 19200 == 57600
    # think about it
    assert cost(200, 300, 10) == 5010 and round(100 * 5010 / 60000, 2) == 8.35 and cost(8, 8, 3) == 51 < 64 < cost(8, 8, 4)
