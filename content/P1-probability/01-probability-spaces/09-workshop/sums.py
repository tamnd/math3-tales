"""The numbers of the workshop of P1 1: six slips for the tin, two glasses, a needle and nine puzzles."""
from fractions import Fraction as F
from itertools import product
from math import comb, pi, sin
from random import Random

TRIALS, SEED, THROWS = 1000, 9, 100
# The true chances of the six slips, in the order of the play.
SLIPS = [F(3, 4), F(1, 2), 1 - F(5, 6) ** 6, F(1, 5), 1 - F(6 * 5 * 4 * 3, 6 ** 4), F(0)]
JUG = F(12)  # centimetres of water in the glass that is halved
NEEDLE = 2 / pi  # the needle is as long as the lines are apart


def pours(n):
    """The first n pours, and what the left glass, the right glass and the jug hold then."""
    each = [JUG / 2 ** k for k in range(1, n + 1)]
    return each, sum(each[::2]), sum(each[1::2]), JUG / 2 ** n


def round_of_head(r):
    """The round in which two coins thrown together first show a head."""
    n = 1
    while r.random() < 1 / 4:
        n += 1
    return n


def trial(k, r):
    if k == 0:
        return r.random() < .5 or r.random() < .5
    if k == 1:
        cut = r.random()
        return max(cut, 1 - cut) >= 3 * min(cut, 1 - cut)
    if k == 2:
        return 6 in [r.randint(1, 6) for _ in range(6)]
    if k == 3:
        return round_of_head(r) % 2 == 0
    return len({r.randint(1, 6) for _ in range(4)}) < 4


def crossings(r, throws=THROWS):
    return sum(r.random() / 2 <= sin(r.random() * pi) / 2 for _ in range(throws))


def count(k):
    r = Random(SEED)
    return sum(trial(k, r) for _ in range(TRIALS))


def thousands():
    """The count of slip 2, a thousand times."""
    r = Random(SEED)
    return sorted(sum(trial(1, r) for _ in range(TRIALS)) for _ in range(TRIALS))


def hundreds():
    r = Random(SEED)
    return sorted(crossings(r) for _ in range(TRIALS))

if __name__ == '__main__':
    counts, runs = [count(k) for k in range(5)], hundreds()
    coins, dice = list(product('HT', repeat=2)), range(1, 7)
    assert SLIPS[0] == F(sum('H' in c for c in coins), 4)
    assert SLIPS[1] == F(1, 4) + (1 - F(3, 4))
    assert SLIPS[2] == F(sum(6 in d for d in product(dice, repeat=6)), 6 ** 6) and round(SLIPS[2], 3) == F(665, 1000)
    even = F(1, 4) * F(3, 4) / (1 - F(1, 16))
    assert SLIPS[3] == even and F(1, 4) * F(4, 5) == even  # in each pair of rounds the parts are as 4 to 1
    assert SLIPS[4] == F(sum(len(set(d)) < 4 for d in product(dice, repeat=4)), 6 ** 4) == F(13, 18)
    assert all(abs(c / TRIALS - p) < .04 for c, p in zip(counts, SLIPS, strict=False))
    many = thousands()
    assert (many[25], many[-26]) == (469, 531), (many[25], many[-26])
    assert float(F(5, 6) ** 60) < 2e-5
    each, left, right, rest = pours(6)
    assert [float(x) for x in each] == [6, 3, 1.5, .75, .375, .1875] and (float(left), float(right), float(rest)) == (7.875, 3.9375, .1875)
    assert left == 2 * right and left + right + rest == JUG and JUG * F(2, 3) == 8 and JUG * F(1, 3) == 4
    # Puzzles.
    pairs = list(product(dice, repeat=2))
    assert F(sum(a * b % 2 == 0 for a, b in pairs), 36) == F(3, 4) and F(sum((a + b) % 2 == 0 for a, b in pairs), 36) == F(1, 2)
    assert F(7, 10) + F(6, 10) - F(2, 10) == F(11, 10)
    assert sum(comb(3, k) for k in range(4)) == 8
    squares, cubes = {n * n for n in range(1, 11)}, {n ** 3 for n in range(1, 5)}
    assert squares & cubes == {1, 64} and 100 - len(squares | cubes) == 88
    assert F(1, 6) / (1 - F(25, 36)) == F(6, 11)
    for n in range(1, 200):
        assert F(2, n * (n + 1) * (n + 2)) == F(1, n * (n + 1)) - F(1, (n + 1) * (n + 2))
        assert sum(F(4, k * (k + 1) * (k + 2)) for k in range(1, n + 1)) == 1 - F(2, (n + 1) * (n + 2))
    assert 1 - F(3, 4) ** 2 == F(7, 16)
    # A second way for the meeting: a fine grid of moments.
    m = 400
    assert abs(sum(abs(a - b) <= m // 4 for a in range(m) for b in range(m)) / m ** 2 - 7 / 16) < .003
    assert F(3, 6) > F(1, 6) and F(1, 3) == F(1, 6) / F(3, 6)
    print('counts', counts, 'needle', round(NEEDLE, 3), 'of 100:', runs[25], runs[-26], 'mean', sum(runs) / TRIALS)
    print('ok')
