"""The numbers of tale 7.1. The map is 28 cm wide and 12 cm high. An island is a union of discs, so each distance is exact."""
from fractions import Fraction as F
from math import hypot

W, H = 28, 12
A = [(5, 6, 2), (3.7, 7.6, 1.4)]  # the black island: x, y, radius
B = [(22, 6, 3), (24.3, 4.2, 2)]  # the white island
GAP = 12  # between the two shores
CAT = 16  # the paw of the cat loses 1/16 of its black for each centimetre
BOATS = [(5, 11), (11, 6), (14, 10), (17, 6)]


def to(island, x, y):
    return max(0, min(hypot(x - a, y - b) - r for a, b, r in island))


def shade(x, y):
    a, b = to(A, x, y), to(B, x, y)
    return a / (a + b)


def cat(x, y):
    return min(1, to(A, x, y) / CAT)


def share(a, b):
    return F(a, a + b)


ROWS = [(round(to(A, *p), 1), round(to(B, *p), 1), round(shade(*p), 2)) for p in BOATS]
LEVELS = (.25, .5, .75)
WARM = (10, 22)  # the degrees of the two weather stations

if __name__ == '__main__':
    assert ROWS == [(2.2, 14.7, .13), (4, 8, .33), (7.8, 5.9, .57), (10, 2, .83)], ROWS
    assert share(4, 8) == F(1, 3) and share(10, 2) == F(5, 6)
    # the nearest points of the shores are (7, 6) and (19, 6)
    assert to(A, 7, 6) == 0 and to(B, 19, 6) == 0 and to(B, 7, 6) == to(A, 19, 6) == GAP
    # the trail of the cat along the shortest way
    assert [cat(7 + s, 6) for s in (0, 4, 8, 12)] == [0, .25, .5, .75]
    # the north point of the white shore: the trail would arrive there with another shade
    assert round(cat(22, 9), 2) == .95 and to(B, 22, 9) == 0
    # Oliver's stripes: ten greys between black and white make eleven edges
    assert 10 + 1 == 11
    # a ship far away: 1000 cm and 1010 cm
    assert round(1000 / 2010, 3) == .498
    # the worst step: t away from black and t towards white leaves the sum as it is
    assert share(4 + 1, 8 - 1) - share(4, 8) == F(1, 12)
    pts = [(x / 2, y / 2) for x in range(2 * W + 1) for y in range(2 * H + 1)]
    for p in pts:
        s = to(A, *p) + to(B, *p)
        assert s >= GAP - 1e-9  # so a step of t changes the shade by at most t/12
        for q in ((p[0] + .1, p[1]), (p[0], p[1] + .1), (p[0] + .06, p[1] - .08)):
            assert abs(shade(*p) - shade(*q)) <= .1 / GAP + 1e-9
            assert abs(to(A, *p) - to(A, *q)) <= .1 + 1e-9 and abs(to(B, *p) - to(B, *q)) <= .1 + 1e-9
    # the road y = 0 and the coast y = 1/x: at x = 10 the coast is not farther than 0.1, at x = 1000 not farther than 0.001
    assert 1 / 10 == .1 and 1 / 1000 == .001
    # the table of the outlines
    inside = [[shade(*p) < r for r in LEVELS] for p in BOATS]
    assert inside == [[True] * 3, [False, True, True], [False, False, True], [False] * 3]
    # the weather between two stations, at boat 2
    assert WARM[0] + (WARM[1] - WARM[0]) * share(4, 8) == 14
    # the questions at the end
    assert share(6, 18) == F(1, 4) and share(0, 5) == 0 and share(5, 0) == 1
    assert share(5, 5) == F(1, 2)
    # closed interval example: A = {0}, B = {1}: on [0, 1] the shade is x itself, and at -1 it is 1/3
    assert share(1, 2) == F(1, 3)
    print('ok')
