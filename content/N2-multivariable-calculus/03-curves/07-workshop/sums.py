"""The numbers of the workshop of N2 Chapter 3: the arch of a rolling lid, the ring that becomes stairs, the roads home from equal pieces, and the puzzles."""
from fractions import Fraction as F
from itertools import product
from math import cos, hypot, isclose, pi, sin, sqrt


MEADOW = (30, 40)  # metres up in 100 metres to the east, and to the north


def arch(t):
    """The place of the chalk on a lid of width 1, after it has turned by the angle t."""
    return (t - sin(t)) / 2, (1 - cos(t)) / 2


def string(n):
    """A string over n equal pieces of the turning, for a lid of width 1."""
    places = [arch(2 * pi * k / n) for k in range(n + 1)]
    return sum(hypot(c - a, d - b) for (a, b), (c, d) in zip(places, places[1:], strict=False))


def home(road):
    """Does the road of pieces L, S, R end where it began, and in the same direction? Counted in whole numbers: a bent piece moves by corners, a straight one by itself."""
    corner, straight, way = [0, 0], [0, 0], 0
    ahead = ((1, 0), (0, 1), (-1, 0), (0, -1))
    for piece in road:
        a = ahead[way]
        if piece == 'S':
            straight[0], straight[1] = straight[0] + a[0], straight[1] + a[1]
            continue
        way = (way + (1 if piece == 'L' else 3)) % 4
        corner[0], corner[1] = corner[0] + a[0] + ahead[way][0], corner[1] + a[1] + ahead[way][1]
    return corner == [0, 0] and straight == [0, 0] and way == 0


def walked(road, steps=40):
    """The same road, walked in little steps with the bend numbers 1, 0 and -1. All places, and the angle turned in all."""
    x = y = a = 0.0
    places, h = [(x, y)], pi / 2 / steps
    for piece in road:
        for _ in range(steps):
            half = a + h / 2 * dict(L=1, S=0, R=-1)[piece]
            long = h if piece == 'S' else 2 * sin(h / 2)
            x, y, a = x + long * cos(half), y + long * sin(half), a + h * dict(L=1, S=0, R=-1)[piece]
            places.append((x, y))
    return places, a


def roads(n):
    return [''.join(r) for r in product('LSR', repeat=n) if home(r)]


if __name__ == '__main__':
    # the lid: the string over the arch comes to four widths, and once round is pi widths on the floor
    print([round(10 * string(n), 1) for n in (2, 4, 8, 1000)])
    assert [round(10 * string(n), 1) for n in (2, 4, 8)] == [37.2, 39.1, 39.8] and isclose(string(1000), 4, abs_tol=1e-4)
    assert [(round(pi * d, 1), 4 * d) for d in (8, 10, 12)] == [(25.1, 32), (31.4, 40), (37.7, 48)]
    # the ring: inner radius 1/kappa = 6.25 for a bottle of radius 4 and a rise of 3 for the angle 1
    assert F(4, 25) == 1 / F(25, 4) and isclose(10 * pi / (2 * pi * 6.25), .8) and .8 * 360 == 288
    assert [round(v, 1) for v in (8 * pi, 6 * pi, 10 * pi, 12.5 * pi)] == [25.1, 18.8, 31.4, 39.3]
    # other stairs on the same bottle: turn, c, hole, degrees of the ring
    assert [(round(2 * pi * c, 1), (16 + c * c) / 4, round(360 * 4 / hypot(4, c))) for c in (0, 2, 3, 4)] == [(0, 4, 360), (12.6, 5, 322), (18.8, 6.25, 288), (25.1, 8, 255)]
    assert 0 < 2 * pi * hypot(5, 3) - .8 * 2 * pi * 7.25 < .2 and F(3, 25) == F('0.12')
    # the roads home
    counts = [len(roads(n)) for n in range(1, 9)]
    assert counts == [0, 0, 0, 2, 0, 6, 0, 30]
    for n in range(4, 9):
        for road in roads(n):
            places, a = walked(road)
            assert hypot(*places[-1]) < 1e-9 and isclose(cos(a), 1)
    assert sorted(roads(4)) == ['LLLL', 'RRRR']
    assert sorted(roads(6)) == ['LLSLLS', 'LSLLSL', 'RRSRRS', 'RSRRSR', 'SLLSLL', 'SRRSRR']
    eight = {r for r in roads(8) if r.count('L') == r.count('R')}
    assert eight == {'LLLLRRRR'[k:] + 'LLLLRRRR'[:k] for k in range(8)}
    shapes = {min(r[k:] + r[:k] for k in range(8)) for r in roads(8) if r.count('L') > r.count('R')}
    assert shapes == {'LLLLLLLL', 'LLLRLLLR', 'LLSSLLSS', 'LSLSLSLS'}
    assert [tuple(round(v, 2) for v in walked('LSLR'[:n])[0][-1]) for n in range(1, 5)] == [(1, 1), (1, 2.57), (0, 3.57), (-1, 4.57)]
    # the meadow
    assert [round(MEADOW[0] * cos(k * pi / 4) + MEADOW[1] * sin(k * pi / 4)) for k in range(8)] == [30, 49, 40, 7, -30, -49, -40, -7]
    # puzzles
    assert hypot(3, 4) * 2 == 10 and hypot(3, 4) + 4 + 3 == 12
    assert round(20 + 10 * pi / 2 + 20, 1) == 55.7
    assert round(2 * pi * 1.2, 2) == 7.54
    assert [F(c) / (1 + F(c) ** 2) for c in (F(1, 2), 1, 2)] == [F(2, 5), F(1, 2), F(2, 5)]
    assert 1 / F(20) == F(1, 20)
    assert round(sqrt(2) * 2, 2) == 2.83
    print('ok')
