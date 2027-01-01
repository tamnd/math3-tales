"""The numbers of the workshop of N2 Chapter 6: the card on the towers, the piece of a plate, the quiet pond, and the puzzles."""
from fractions import Fraction as F
from math import log, sqrt

TOWERS = dict(SW=3, SE=5, NW=4, NE=8)
R = 12


def wobble(sw, se, nw, ne):
    return ne + sw - se - nw


def gap(t, r=R):
    """How far the edge of a round plate lies from the ruler, t centimetres from the place where they touch."""
    return r - sqrt(r * r - t * t)


def pond(n, south=16.0, start=0.0, rounds=0):
    """The n times n inner poles. The south edge has the number south, the other edges 0. One round visits each pole once, row by row from the south."""
    t = {(x, y): start for y in range(n) for x in range(n)}

    def at(x, y):
        return south if y < 0 else t.get((x, y), 0.0)
    for _ in range(rounds):
        for x, y in t:
            t[x, y] = (at(x + 1, y) + at(x - 1, y) + at(x, y + 1) + at(x, y - 1)) / 4
    return t


def paper(n, start):
    """The pond on paper: whole tenths, each mean rounded, a half upwards, until nothing changes."""
    t = {(x, y): 10 * start for y in range(n) for x in range(n)}

    def new(x, y):
        four = sum(160 if b < 0 else t.get((a, b), 0) for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)))
        return (four + 2) // 4
    while any(new(*p) != t[p] for p in t):
        for p in t:
            t[p] = new(*p)
    return tuple(t.values())


if __name__ == '__main__':
    # 1 the card
    assert wobble(3, 5, 4, 8) == 2 and 3 + 8 - 5 == 6 and 6 - 4 == 2
    for change in ((3, 5, 4, 6), (1, 5, 4, 8), (3, 7, 4, 8), (3, 5, 6, 8), (2, 5, 4, 7)):
        assert wobble(*change) == 0
    assert all(wobble(x * y, (x + 1) * y, x * (y + 1), (x + 1) * (y + 1)) == 1 for x in (1, 2) for y in (1, 2))
    assert wobble(1, 3, 3, 9) == 4 and sum(x * y for x in (1, 2, 3) for y in (1, 2, 3)) == 36
    # 2 the plate
    assert [round(10 * gap(t), 1) for t in (2, 4, 6, 8)] == [1.7, 6.9, 16.1, 30.6]
    assert [round(t * t / 2 / gap(t), 1) for t in (2, 4, 6, 8)] == [11.9, 11.7, 11.2, 10.5]
    assert [round(t * t / 2 / (gap(t) + .05), 1) for t in (2, 4, 6, 8)] == [9.2, 10.9, 10.9, 10.3]
    assert all(abs(t * t / 2 / gap(t) + gap(t) / 2 - R) < 1e-9 for t in (2, 4, 6, 8))
    # 3 the pond
    small, large = pond(2, rounds=200), pond(3, rounds=400)
    assert [round(v, 6) for v in small.values()] == [6, 6, 2, 2]
    assert [round(v, 1) for v in large.values()] == [6.9, 8.4, 6.9, 3.0, 4.0, 3.0, 1.1, 1.6, 1.1]
    assert all(abs(a - b) < 1e-9 for a, b in zip(large.values(), pond(3, start=16.0, rounds=400).values(), strict=True))
    assert [round(v, 2) for v in pond(2, rounds=1).values()] == [4, 5, 1, 1.5]
    # on paper, rounded to tenths, a half upwards: the order does not matter, the last digit may
    for n, start, ends in ((2, 0, (60, 60, 20, 20)), (2, 16, (61, 61, 21, 21)),
                           (3, 0, (69, 85, 69, 30, 40, 30, 12, 16, 12)), (3, 16, (69, 85, 69, 31, 41, 31, 12, 16, 12))):
        assert paper(n, start) == ends
    assert all(wobble(*c) == 0 for c in ((3, 6, 4, 7), (2, 6, 4, 8), (3, 5, 5, 7), (2, 5, 5, 8)))
    for n in range(1, 9):
        print(n, [round(v, 2) for v in pond(2, rounds=n).values()], [round(v, 2) for v in pond(2, start=16, rounds=n).values()])
    # puzzles
    assert (2 * F(21, 10), F(21, 10)**2) == (F(42, 10), F(441, 100))
    assert 58 + 5 + 2 == 65 and 50 - (3 - 2) == 49
    t2 = 1 + F(2, 10) + F(3, 10) + F(1, 2) * (2 + 2 * 6 + 6) * F(1, 100)
    assert t2 == F(16, 10) and F(11, 10)**5 == F(161051, 100000)
    assert 3**4 == 81 and (4 + 1) * (4 + 2) // 2 == 15
    assert abs(10 * log(2) / log(4) - 5) < 1e-12
    print('ok')
