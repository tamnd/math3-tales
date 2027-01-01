"""The numbers of N2 2.2: the rings of the goat's bell, the game with the circles, and the bell that goes to and fro."""
from fractions import Fraction as F
from math import ceil, hypot

HOME, BUSH = (60, 80), (66, 88)
EVENING = 6  # the rings in the table


def ring(k):
    return F(60) - F(60, k), F(80) - F(80, 2 ** k)


def undecided(k):
    return F(60, k), F(30 if k % 2 == 0 else -30)


def squared(p, q):
    return sum((F(a) - F(b)) ** 2 for a, b in zip(p, q, strict=True))


def far(p, q):
    return hypot(float(p[0] - q[0]), float(p[1] - q[1]))


def answer(radius):
    """The number of the first ring from which on all rings are in the open disc round the post of the goat.

    The distance falls from ring to ring, because both misses fall, so the first ring in the disc is the answer."""
    k = 1
    while squared(ring(k), HOME) >= F(radius) ** 2:
        k += 1
    return k


def harmonic(n):
    return sum(F(1, k) for k in range(1, n + 1))


GAME = {r: answer(r) for r in (20, 10, 1)}

if __name__ == '__main__':
    assert [ring(k) for k in range(1, 7)] == [(0, 40), (30, 60), (40, 70), (45, 75), (48, F('77.5')), (50, F('78.75'))]
    assert [round(far(ring(k), HOME), 1) for k in range(1, 7)] == [72.1, 36.1, 22.4, 15.8, 12.3, 10.1]
    # the game, and a second way: look at many rings
    assert GAME == {20: 4, 10: 7, 1: 61}
    for r, n in GAME.items():
        late = [k for k in range(1, 3000) if far(ring(k), HOME) >= r]
        assert max(late) == n - 1 or r == 1 and max(late) in (n - 1, n - 2)
    assert squared(ring(60), HOME) > 1 > squared(ring(61), HOME) and ring(60)[0] == 59 and 120 / 10 == 12
    # the general answer: both misses are at most 60/k, so the distance is at most 120/k
    assert all(F(80, 2 ** k) <= F(60, k) for k in range(1, 200))
    assert all(squared(ring(k), HOME) < F(120, k) ** 2 for k in range(1, 200))
    # the hazel bush: nearer each time, and never as near as 10
    bush = [squared(ring(k), BUSH) for k in range(1, 200)]
    assert all(a > b > 100 for a, b in zip(bush, bush[1:], strict=False)) and squared(HOME, BUSH) == 100
    assert [round(far(ring(k), BUSH), 1) for k in (1, 2, 6)] == [81.6, 45.6, 18.5]
    # ring 10: Oliver's number has nearly arrived, Alice's has not
    assert ring(10)[0] == 54 and round(float(ring(10)[1]), 2) == 79.92
    # the distance lies between the larger miss and the sum of the two misses
    for k in range(1, 50):
        e, n = (abs(a - b) for a, b in zip(ring(k), HOME, strict=True))
        assert max(e, n) ** 2 <= squared(ring(k), HOME) <= (e + n) ** 2
    # every ring is inside the round meadow, and the limit is on its fence
    assert all(squared(ring(k), (0, 0)) < 100 ** 2 for k in range(1, 300)) and squared(HOME, (0, 0)) == 100 ** 2
    # the bell that goes to and fro: neighbours are at least 60 apart, two places in a circle of radius 10 less than 20
    assert [undecided(k) for k in range(1, 7)] == [(60, -30), (30, 30), (20, -30), (15, 30), (12, -30), (10, 30)]
    assert all(squared(undecided(k), undecided(k + 1)) >= 3600 for k in range(1, 100))
    # steps 1, 1/2, 1/3 ... pass every mark: each bundle of 2, 4, 8 ... steps is more than 1/2
    for m in range(1, 9):
        assert sum(F(1, k) for k in range(2 ** m + 1, 2 ** (m + 1) + 1)) > F(1, 2)
    assert harmonic(4) > 2 > harmonic(3) and next(n for n in range(1, 99) if harmonic(n) > 4) == 31
    # think about it: a spiral that comes to the middle post, and the answer for the circle 1/10
    spiral = [(F(c, k), F(s, k)) for k in range(1, 30) for c, s in [((1, 0), (0, 1), (-1, 0), (0, -1))[k % 4]]]
    assert all(squared(p, (0, 0)) == F(1, k * k) for k, p in enumerate(spiral, 1)) and ceil(1 / .1) + 1 == 11
    print('ok')
