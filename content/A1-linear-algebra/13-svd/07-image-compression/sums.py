"""The numbers of A1 13.7: the times of Saturday, the picture of the garden, its heaviest pieces, straight and slanted lines."""
from operator import mul

M, N = 120, 160                                           # rows and columns of our picture of the garden
SQUARE = (24, 60, 92, 128)                                # first and last row, first and last column of the small square


def dice(i, j):
    h = (i*374761393+j*668265263) & 0xffffffff
    return ((((h ^ h >> 13)*1274126177) & 0xffffffff) >> 16) % 97


def garden(i, j):
    """The brightness of row i and column j, from 0 for black to 255 for white. The play has the same rules."""
    v = 208-i//2                                                                            # sky
    if any((i-a)**2+(j-b)**2 < r*r for a, b, r in ((20, 24, 17), (22, 50, 12), (21, 142, 18), (23, 118, 9))): v = 66+dice(i, j)*70//96   # trees
    if i >= 20: v = 118 if i < 22 else 174                                                  # the wall at the back
    if i >= 46: v = 132 if (i-46)//5 % 2 else 106                                           # the mown lawn
    if 80 <= i < 90 and 6 <= j < 154: v = 40+dice(i, j)*110//96                              # the long bed
    if i >= 100: v = 236 if i < 102 else 62 if 75 <= j < 85 else 192                        # the wall at the river and its old gate
    if i >= 109: v = 98 if i % 4 == 1 else 74                                               # the river
    x, y = abs(j-118), abs(i-36)
    if 28 <= i < 46 and x <= 8 and (i >= 36 or x*x+y*y <= 70): v = 118 if x == y else 62    # the arch and its two lines
    if 56 <= i < 76 and 78 <= j < 82 or i in (54, 55) and 75 <= j < 85 or 57 <= i < 70 and 0 <= j-82-(i-57)//2 < 2: v = 48   # the pump
    if i == 38 and 98 <= j < 106 or i in (36, 37) and 100 <= j < 104: v = 214               # a hat
    if 39 <= i < 42 and 100 <= j < 104: v = 196                                             # a face
    if 42 <= i < 54 and abs(2*j-203) <= 3+(i-42)//2 or i in (44, 45) and 103 <= j < 107: v = 62   # a coat and an arm
    if 45 <= i < 50 and 106 <= j < 110 or 43 <= i < 48 and j == 157-i: v = 180              # a watering can
    return v


def dot(a, b):
    return sum(map(mul, a, b))


def heaviest(a, k, extra=12, rounds=14):
    """The k heaviest pieces of the table a, by the recipe of the tale: there and back, there and back. A piece is (weight, column, row)."""
    square = [[dot(r, s) for s in a] for r in a]                                             # there and back in one step
    b = [[1.0 if i == 0 else dice(i, j)-48.0 for j in range(len(a))] for i in range(k+extra)]
    for _ in range(rounds):
        for p in range(len(b)):
            for q in range(p):
                d = dot(b[p], b[q]); b[p] = [x-d*y for x, y in zip(b[p], b[q], strict=True)]
            d = dot(b[p], b[p])**.5; b[p] = [x/d for x in b[p]]
        last, b = b, [[dot(r, v) for r in square] for v in b]
    rows, cols = [[dot(c, v) for c in zip(*a, strict=True)] for v in last], last
    for _ in range(12):                                                                      # turn the rows until they are square to each other
        for p in range(len(rows)):
            for q in range(p+1, len(rows)):
                g, x, y = dot(rows[p], rows[q]), dot(rows[p], rows[p]), dot(rows[q], rows[q])
                if g*g <= 1e-20*x*y: continue
                z = (y-x)/(2*g); t = (1 if z >= 0 else -1)/(abs(z)+(1+z*z)**.5); c = 1/(1+t*t)**.5; s = t*c
                for w in (rows, cols):
                    w[p], w[q] = [c*e-s*f for e, f in zip(w[p], w[q], strict=True)], [s*e+c*f for e, f in zip(w[p], w[q], strict=True)]
    all_ = sorted(((dot(r, r)**.5, c, r) for r, c in zip(rows, cols, strict=True)), key=lambda t: -t[0])
    return [(w, c, [x/w for x in r]) for w, c, r in all_[:k]]


def built(pieces, k):
    """The sum of the first k pieces."""
    return [[sum(w*c[i]*r[j] for w, c, r in pieces[:k]) for j in range(len(pieces[0][2]))] for i in range(len(pieces[0][1]))]


PICTURE = [[float(garden(i, j)) for j in range(N)] for i in range(M)]
PIECES = heaviest(PICTURE, 20)


def clock(seconds):
    return seconds//3600, seconds % 3600//60, seconds % 60


def rank(rows):
    """The number of pieces that a table of whole numbers needs, without rounding."""
    from fractions import Fraction
    rows, r = [[Fraction(x) for x in row] for row in rows], 0
    for c in range(len(rows[0])):
        p = next((i for i in range(r, len(rows)) if rows[i][c]), None)
        if p is None: continue
        rows[r], rows[p] = rows[p], rows[r]
        for i in range(r+1, len(rows)):
            f = rows[i][c]/rows[r][c]
            if f: rows[i] = [x-f*y for x, y in zip(rows[i], rows[r], strict=True)]
        r += 1
    return r


def cost(m, n, k):
    return k*(m+n+1)


if __name__ == '__main__':
    # Saturday. The wire carries two numbers in a second, and it starts at eleven.
    def after(k): return clock(11*3600+int(1000.5*k))
    assert divmod(cost(1000, 1000, 1)//2, 60) == (16, 40)
    assert [after(k)[:2] for k in (1, 2, 5, 10, 20)] == [(11, 16), (11, 33), (12, 23), (13, 46), (16, 33)] and after(20) == (16, 33, 30)
    assert clock(cost(1000, 1000, 10)//2) == (2, 46, 45) and clock(16*3600+33*60+30+cost(1000, 1000, 10)//2) == (19, 20, 15)
    assert 40*40 == 1600 < cost(1000, 1000, 1) == 2001 and divmod(1600//2, 60) == (13, 20)
    assert clock(17*3600+31*60+30+800) == (17, 44, 50)                          # the square is complete at a quarter to six, less a few seconds
    assert 8*8 == 64 < cost(8, 8, 5) == 85                                       # the card of Friday
    # The table in the secret.
    assert [cost(1000, 1000, k) for k in (1, 5, 20, 499, 500)] == [2001, 10005, 40020, 998499, 1000500]
    # Lines that lie, stand and slant, a chessboard and a frame.
    n = 8
    lie, stand = [[int(i == 3) for _ in range(n)] for i in range(n)], [[int(j == 3) for j in range(n)] for _ in range(n)]
    slant = [[int(i == j) for j in range(n)] for i in range(n)]
    board, frame = [[(i+j) % 2 for j in range(n)] for i in range(n)], [[int(i in (0, n-1) or j in (0, n-1)) for j in range(n)] for i in range(n)]
    assert [rank(t) for t in (lie, stand, slant, board, frame)] == [1, 1, 8, 2, 2]
    assert rank([[(i+j) % 2 for j in range(40)] for i in range(40)]) == 2
    assert cost(300, 400, 1) == 701 and cost(300, 400, 171) == 119871 < 300*400 < cost(300, 400, 172) == 120572
    # The picture of the garden: the heaviest pieces, what is still missing, and the small square.
    weights = [w for w, _, _ in PIECES]
    all_ = sum(x*x for r in PICTURE for x in r)
    assert all(a > b for a, b in zip(weights, weights[1:], strict=False)) and weights[0]**2 > .96*all_
    for k in (1, 5, 20):
        b = built(PIECES, k)
        missing = sum((x-y)**2 for r, s in zip(PICTURE, b, strict=True) for x, y in zip(r, s, strict=True))
        assert abs(missing-(all_-sum(w*w for w in weights[:k]))) < 1e-6*all_     # what is missing is the sum of the squares of the wheels left out
        print(k, 'pieces: a dot is wrong by', round((missing/M/N)**.5, 1), 'in the root of the mean square')
    r0, r1, c0, c1 = SQUARE
    assert (r1-r0, c1-c0) == (36, 36)
    print('all numbers of 13.7 agree')
