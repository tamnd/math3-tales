"""The numbers of tale 7.2. The outlines are drawn with a free hand: they are nested curves round the black island, and no distance is used."""
from fractions import Fraction as F
from itertools import chain, combinations
from math import cos, exp, pi, sin

W, H = 20, 14  # the map
MID = (9.6, 7)


def shore(a):
    """How far the black island reaches from MID in the direction a."""
    return 2.1 * (1 + .16 * sin(2 * a + .6) + .1 * sin(3 * a + 2))


def coast(a):
    """How far it is from MID to the white land in the direction a."""
    return 1 / ((cos(a) / 9.1) ** 2 + (sin(a) / 6.2) ** 2) ** .5 * (1 + .05 * sin(3 * a) + .03 * sin(5 * a + 1))


def line(r, a):
    """How far outline number r is from MID in the direction a. It is 0 on the island only for r = 0."""
    hand = exp(.42 * sin(2 * a - 1) + .22 * sin(5 * a))
    return shore(a) + (coast(a) - shore(a)) * float(r) ** hand


def curve(r, n=144):
    return [(MID[0] + line(r, a) * cos(a), MID[1] + line(r, a) * sin(a)) for a in (2 * pi * k / n for k in range(n))]


def rounds(n):
    """The new numbers of round n, and all numbers after it."""
    if n == 0:
        return [F(1)], [F(1)]
    new = [F(k, 2 ** n) for k in range(1, 2 ** n, 2)]
    return new, [F(k, 2 ** n) for k in range(1, 2 ** n + 1)]


def halving(shade, n):
    """The numbers of the outlines that are asked, the answer, and what is then known about the shade."""
    lo, hi, rows = F(0), F(1), []
    for _ in range(n):
        m = (lo + hi) / 2
        inside = shade < m
        lo, hi = (lo, m) if inside else (m, hi)
        rows.append((m, inside, lo, hi))
    return rows


LADY = F(1, 3)
ASK = halving(LADY, 6)

# squared paper: 100 squares from black to white, so 99 lines on which an outline can run
SQUARES = 100


def squared(gap, n):
    """Can each gap be halved n times, with whole squares only?"""
    if n == 0:
        return gap >= 1
    return gap >= 2 and squared(gap // 2, n - 1) and squared(gap - gap // 2, n - 1)


HOUSES = ('Ann', 'Ben', 'Cora')
OPEN = [frozenset(), frozenset({'Ben'}), frozenset({'Ann', 'Ben'}), frozenset({'Ben', 'Cora'}), frozenset(HOUSES)]


def f(x):
    """Handbook, 02-ury-lemma: X = [0, 3], A = [0, 1], B = [2, 3], U_r = [0, 5/4 + 3r/4)."""
    return min(F(1), max(F(0), (4 * x - 5) / 3))


if __name__ == '__main__':
    # the table of the rounds: new sheets, all sheets, the difference of two neighbours
    for n in range(1, 11):
        new, every = rounds(n)
        assert len(new) == 2 ** (n - 1) and len(every) == 2 ** n and every[1] - every[0] == F(1, 2 ** n)
        assert set(new) | set(rounds(n - 1)[1]) == set(every)
    assert rounds(3)[0] == [F(1, 8), F(3, 8), F(5, 8), F(7, 8)]
    assert rounds(8)[1][0] == F(1, 256) and len(rounds(10)[1]) == 1024
    # the ladybird with the shade 1/3
    assert [r[:2] for r in ASK[:5]] == [(F(1, 2), True), (F(1, 4), False), (F(3, 8), True), (F(5, 16), False), (F(11, 32), True)]
    assert [r[2:] for r in ASK[:5]] == [(0, F(1, 2)), (F(1, 4), F(1, 2)), (F(1, 4), F(3, 8)), (F(5, 16), F(3, 8)), (F(5, 16), F(11, 32))]
    assert all(r[2] < LADY < r[3] and r[3] - r[2] == F(1, 2 ** (i + 1)) for i, r in enumerate(ASK))
    assert frozenset({'Ann', 'Cora'}) not in OPEN
    assert all(3 * k != 2 ** n for n in range(40) for k in (2 ** n // 3, 2 ** n // 3 + 1))  # no outline has the number 1/3
    # the window round the ladybird: 1/4 < 5/16 < 1/3 < 3/8, and it is 1/8 wide
    assert F(1, 4) < F(5, 16) < LADY < F(3, 8) and F(3, 8) - F(1, 4) == F(1, 8)
    # the outlines of the pictures are nested, with room between them, from the black shore to the white one
    for a in (2 * pi * k / 90 for k in range(90)):
        cuts = [line(F(k, 32), a) for k in range(33)]
        assert all(q > p for p, q in zip(cuts, cuts[1:], strict=False))
        assert cuts[0] == shore(a) and abs(cuts[-1] - coast(a)) < 1e-9
    assert all(0 < x < W and 0 < y < H for x, y in curve(1))
    # the bet: six rounds need 63 lines, seven rounds need 127, and there are 99
    assert SQUARES - 1 == 99 and 2 ** 6 - 1 == 63 and 2 ** 7 - 1 == 127
    assert squared(SQUARES, 6) and not squared(SQUARES, 7)
    # three houses: the list is a topology, {Ann} and {Cora} are closed, and no two open sets separate them
    every = [frozenset(c) for c in chain.from_iterable(combinations(HOUSES, k) for k in range(4))]
    assert all(p | q in OPEN and p & q in OPEN for p in OPEN for q in OPEN)
    closed = [s for s in every if frozenset(HOUSES) - s in OPEN]
    assert frozenset({'Ann'}) in closed and frozenset({'Cora'}) in closed and frozenset({'Ben'}) not in closed
    assert not [1 for p in OPEN for q in OPEN if 'Ann' in p and 'Cora' in q and not p & q]
    assert all('Ben' in p for p in OPEN if p)  # so each painting of the three houses is one grey
    # question 1
    assert f(F(3, 2)) == F(1, 3) and f(F(5, 4)) == 0 and f(F(2)) == 1
    for k in range(1, 65):
        r = F(k, 64)
        for x in (F(j, 16) for j in range(49)):
            assert (x < F(5, 4) + 3 * r / 4) == (f(x) < r) or x >= 2
    print('ok')
