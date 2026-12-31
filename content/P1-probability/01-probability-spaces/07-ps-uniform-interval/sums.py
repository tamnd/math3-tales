"""P1 1.7: a kettle that sings at some moment of an hour, and a needle on the floor."""
import random
from fractions import Fraction as F
from math import asin, gcd, pi, sin

VISITS = ((F(1, 10), F(3, 10)), (F(11, 20), F(3, 5)), (F(4, 5), F(19, 20)))   # Oliver in the kitchen
ZOOM = ((180, F(1, 10)), (18, F(1, 100)), (F(18, 10), F(1, 1000)))        # seconds more or less, and the chance
NEEDLE, BOARD = 1, 2
THROWS, SEED = 10_000, 7


def clock(part):
    """Minutes after eight for a part of the hour."""
    return 60 * part


def fractions(top):
    """The parts of the hour from 0 to 1 in the order of the list, without a repetition."""
    return [F(p, q) for q in range(1, top + 1) for p in range(q + 1) if gcd(p, q) == 1]


def crossed(x, across):
    """The needle meets the crack if its middle is no further away than half the width that it covers."""
    return x <= across / 2


def throw(angle, throws=THROWS, seed=SEED):
    """Crossings when all angles are alike (angle=True), or when all covered widths are alike."""
    rng = random.Random(seed)
    return sum(crossed(rng.random(), sin(rng.random() * pi / 2) if angle else rng.random()) for _ in range(throws))


def area(f, a, b, n=100_000):
    h = (b - a) / n
    return h * sum(f(a + (i + .5) * h) for i in range(n))


if __name__ == '__main__':
    assert [tuple(map(clock, v)) for v in VISITS] == [(6, 18), (33, 36), (48, 57)]
    assert sum(b - a for a, b in VISITS) == F(2, 5) == F(24, 60)
    rng = random.Random(1)                                          # a second way for the 0.4
    assert abs(sum(any(a <= u < b for a, b in VISITS) for u in (rng.random() for _ in range(10**5))) / 10**5 - .4) < .01
    # a length that is no fraction is squeezed between thousandths
    assert 707 / 1000 < .5 ** .5 < 708 / 1000
    assert all(2 * off / F(3600) == chance for off, chance in ZOOM) and 180 < 30 * 365 / 60 < 183
    first = fractions(4)
    assert first == [0, 1, F(1, 2), F(1, 3), F(2, 3), F(1, 4), F(3, 4)]
    assert [clock(f) for f in first] == [0, 60, 30, 20, 40, 15, 45]
    assert len(fractions(12)) == 47 and len(set(fractions(12))) == 47
    # between any two moments lies a fraction: a tenth of a second is longer than 1/36001 of the hour
    assert F(1, 36001) < F(1, 36000)
    # the needle
    share = area(lambda t: sin(t) / 2, 0, pi / 2) / (pi / 2)
    assert abs(share - 1 / pi) < 1e-9 and round(share, 3) == .318
    assert abs(area(lambda w: w / 2, 0, 1) - .25) < 1e-9
    assert (throw(True), throw(False)) == (3220, 2505)
    # a quarter of a rim: its pieces cover 1 across the planks, and it is pi/2 long
    n = 1000
    assert abs(sum(pi / 2 / n * sin(pi / 2 * (i + .5) / n) for i in range(n)) - 1) < 1e-5
    # nearly along the planks: below 30 degrees
    assert abs(asin(.5) / (pi / 2) - 1 / 3) < 1e-12
    # puzzles
    assert F(9, 10) ** 3 == F(729, 1000) and F(9, 10) ** 44 < F(1, 100) < F(9, 10) ** 43
    assert (F(20) - 5) / 60 == F(1, 4)
    assert F(2 * 25 * 3408, 30 * 1808) == F(355, 113) and round(355 / 113, 6) == 3.141593 and round(pi, 6) == 3.141593
    off = sorted(2 * 2.5 * 3408 / (3 * h) for h in (1807, 1809))
    assert 3.1398 < off[0] < 3.1399 and 3.1433 < off[1] < 3.1434
    print('ok')
