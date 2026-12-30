"""The numbers of the workshop of A1 13: the turned cross, the pulled shirt, letters made of beans, and the puzzles."""
from fractions import Fraction as F
from itertools import product
from math import atan2, cos, degrees, hypot, pi, sin, sqrt

SHED = ((3, 0), (4, 5))                                     # the running example of the chapter
MACHINES = (SHED, ((1, 1), (0, 1)), ((0, -2), (2, 0)), ((1, 2), (3, 1)))
GLASS, LONG, SHORT = 6, 9, 5                                # the clerk's shirt: the glass and the two diameters, in centimetres
LETTERS = {
    'L': ('10000', '10000', '10000', '10000', '11111'),
    'H': ('10001', '10001', '11111', '10001', '10001'),
    'X': ('10001', '01010', '00100', '01010', '10001'),
    'N': ('10001', '11001', '10101', '10011', '10001'),
    'E': ('11111', '10000', '11111', '10000', '11111'),
    'Z': ('11111', '00010', '00100', '01000', '11111')}
PIECES = {                                                  # the left strip and the upper strip of each piece
    'L': (('11111', '10000'), ('00001', '01111')),
    'H': (('11111', '10001'), ('00100', '01110')),
    'X': (('10001', '10001'), ('01010', '01010'), ('00100', '00100')),
    'N': (('11111', '10001'), ('01000', '01000'), ('00100', '00100'), ('00010', '00010')),
    'E': (('11111', '10000'), ('10101', '01111')),
    'Z': (('10001', '11111'), ('01000', '00010'), ('00100', '00100'), ('00010', '01000'))}


def go(m, p):
    return tuple(a * p[0] + b * p[1] for a, b in m)


def dot(p, q):
    return sum(a * b for a, b in zip(p, q, strict=True))


def singular(m):
    """The two singular values of a table with four numbers."""
    s, d = sum(v * v for r in m for v in r), m[0][0] * m[1][1] - m[0][1] * m[1][0]
    root = sqrt(max(0, s * s - 4 * d * d))
    return sqrt((s + root) / 2), sqrt(max(0, s - root) / 2)


def square_turn(m):
    """How far the cross must be turned until it comes out at right angles, from 0 to 90 degrees."""
    a, b = go(m, (1, 0)), go(m, (0, 1))
    return degrees(atan2(2 * dot(a, b), dot(a, a) - dot(b, b)) / 2) % 90


def rank(rows):
    m, r = [[F(int(v)) for v in row] for row in rows], 0
    for c in range(len(m[0])):
        p = next((i for i in range(r, len(m)) if m[i][c]), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        for i in range(len(m)):
            if i != r and m[i][c]:
                f = m[i][c] / m[r][c]
                m[i] = [x - f * y for x, y in zip(m[i], m[r], strict=True)]
        r += 1
    return r


def together(pieces):
    """The beans of all pieces, laid on one another."""
    return tuple(''.join(str(sum(int(a[i]) * int(b[j]) for a, b in pieces)) for j in range(5)) for i in range(5))


if __name__ == '__main__':
    # the cross on paper: three crosses, multiplied and added
    crosses = (((1, 0), (0, 1)), ((F(4, 5), F(3, 5)), (F(-3, 5), F(4, 5))), ((F(3, 5), F(4, 5)), (F(-4, 5), F(3, 5))))
    assert [float(dot(go(SHED, p), go(SHED, q))) for p, q in crosses] == [20, 5.6, -5.6]
    assert dot(go(SHED, (0, 1)), go(SHED, (-1, 0))) == -20
    assert go(SHED, (1, 1)) == (3, 9) and go(SHED, (-1, 1)) == (-3, 1) and dot((3, 9), (-3, 1)) == 0
    assert [round(square_turn(m), 1) for m in (*MACHINES[:2], MACHINES[3])] == [45, 58.3, 31.7]
    assert [tuple(round(s, 2) for s in singular(m)) for m in MACHINES] == [(6.71, 2.24), (1.62, .62), (2, 2), (3.62, 1.38)]
    for t in range(90):                                     # the third machine is right in each place
        c, s = cos(t * pi / 180), sin(t * pi / 180)
        assert abs(dot(go(MACHINES[2], (c, s)), go(MACHINES[2], (-s, c)))) < 1e-12
    # the shirt
    assert LONG / GLASS == 1.5 and round(SHORT / GLASS, 2) == .83
    # the letters
    for k, rows in LETTERS.items():
        assert together(PIECES[k]) == rows and rank(rows) == len(PIECES[k]) == len(set(rows))
    assert [rank(LETTERS[k]) for k in 'LHXNEZ'] == [2, 2, 3, 4, 2, 4]
    # four rows of rank 3 that need four bean pieces, because no piece can lay more than two of the eight beans
    ring = ('1100', '0011', '1010', '0101')
    most = max(sum(a[i] * b[j] for i in range(4) for j in range(4)) for a in product((0, 1), repeat=4) for b in product((0, 1), repeat=4)
               if all(a[i] * b[j] <= int(ring[i][j]) for i in range(4) for j in range(4)))
    assert rank(ring) == 3 and most == 2 and sum(r.count('1') for r in ring) == 8
    # the slanted pull is the turn, the pull to the sides and the turn back
    h, (a, b) = sqrt(.5), (LONG / GLASS, SHORT / GLASS)
    for p in ((1, 0), (0, 1), (.6, .8)):
        q = go(((h, -h), (h, h)), go(((a, 0), (0, b)), go(((h, h), (-h, h)), p)))
        assert hypot(*(x - y for x, y in zip(q, go((((a + b) / 2, (a - b) / 2), ((a - b) / 2, (a + b) / 2)), p), strict=True))) < 1e-12
    # the puzzles
    assert singular(((2, 0), (0, 5))) == (5, 2) and singular(((0, -3), (3, 0))) == (3, 3)
    assert singular(((1, 1), (1, 1))) == (2, 0) and go(((1, 1), (1, 1)), (1, -1)) == (0, 0) and hypot(2, 2) == 2 * hypot(1, 1)
    assert round(hypot(6, 2), 2) == 6.32 and 6 + 2 == 8 and 6 * 2 == 12 and 6 / 2 == 3
    assert go(((4, 0), (0, 0)), (2, 0)) == (8, 0) and hypot(8 - 8, 3 - 0) == 3
    assert round(hypot(3, 1), 2) == 3.16
    assert 16 * (30 + 40 + 1) == 1136 < 30 * 40 < 17 * 71 == 1207
    first, second = ((3, 0), (0, 1)), ((1, 0), (0, 4))
    assert singular(first)[0] == 3 and singular(second)[0] == 4 and go(second, go(first, (1, 0))) == (3, 0) and go(second, go(first, (0, 1))) == (0, 4)
