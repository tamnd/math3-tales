"""Numbers of G1 12.5: the two rules, the doubling waves, the zigzags on squared paper and the milk. The general theorem is thm:fsp-ascoli of the handbook."""
from itertools import product
from math import exp, floor, pi, sin
from random import Random


def wave(n, x):
    """Machine n of the doubling waves."""
    return sin(2**n * pi * x)


INPUTS = [1 / 4, 1 / 8, 1 / 16, 1 / 32]
WAVES = [[round(wave(n, x), 2) + 0.0 for x in INPUTS] for n in (1, 2, 3, 4)]
FIRST_HALF = [1 / (6 * 2**n) for n in (1, 2, 3)]  # Here wave n says 1/2 for the first time.


def zigzags(m):
    """All zigzags with m pieces that go one square up, stay, or go one square down, as heights in squares."""
    out = []
    for steps in product((-1, 0, 1), repeat=m):
        h = [0]
        for s in steps:
            h.append(h[-1] + s)
        out.append(tuple(h))
    return out


def nearest(f, m):
    """The zigzag of f on paper with squares of side 1/m: at each line the nearest corner."""
    return tuple(floor(f(k / m) * m + .5) for k in range(m + 1))


def broken(ys, x):
    """The machine with straight pieces between the equally spaced heights ys."""
    m = len(ys) - 1
    k = min(int(x * m), m - 1)
    return ys[k] + (ys[k + 1] - ys[k]) * (x * m - k)


def tame(x):
    """The machine in the picture of the squared paper: it starts at 0 and has no slope above 1."""
    return .42 * sin(2.35 * x)


def second(x):
    """The second machine in the picture of the six posts."""
    return .34 * sin(2.3 * x)


# Machines a sin(b x) of the family. The first 4 share a zigzag on all three papers, the first 6 on the first two, all 8 on the first.
CROWD = [(.48, 1.83), (.5, 1.76), (.52, 1.68), (.55, 1.59), (.44, 2.05), (.62, 1.61), (.33, 2.28), (.78, 1.28)]
STAY = {2: 8, 4: 6, 10: 4}


def member(k):
    a, b = CROWD[k]
    return lambda x: a * sin(b * x)


def milk(n):
    """Temperatures of the milk at the ends of n equal steps up to the time 1. The room has the temperature 1."""
    t = [0.0]
    for _ in range(n):
        t.append(t[-1] + (1 - t[-1]) / n)
    return t


MILK = {n: round(milk(n)[-1], 3) for n in (1, 2, 5, 10, 100)}
LIMIT = 1 - exp(-1)

if __name__ == '__main__':
    assert WAVES == [[1, .71, .38, .2], [0, 1, .71, .38], [0, 0, 1, .71], [0, 0, 0, 1]]
    for n in range(1, 12):
        assert abs(wave(n, 1 / 2**(n + 1)) - 1) < 1e-9
        for later in range(n + 1, 12):
            assert abs(wave(later, 1 / 2**(n + 1))) < 1e-9  # So two waves are at least 1 apart.
    assert [round(1 / x) for x in FIRST_HALF] == [12, 24, 48]
    for n, x in zip((1, 2, 3), FIRST_HALF, strict=True):
        assert abs(wave(n, x) - .5) < 1e-12 and all(wave(n, x * k / 50) < .5 for k in range(50))
    assert all(abs(a / 10 * y) < .5 for a in range(-20, 21) for y in (-.2499, .1, .2499))  # One stretch of 1/4 for all a x.
    assert [len(zigzags(m)) for m in (2, 4)] == [9, 81] and 3**10 == 59049
    grid = [i / 400 for i in range(401)]
    rng = Random(1)
    for m in (2, 4, 10):
        rows = set(zigzags(m)) if m < 10 else None
        for _ in range(300):
            ys = [0.0]
            for _ in range(40):
                ys.append(ys[-1] + rng.choice((-1, 1, rng.uniform(-1, 1))) / 40)
            z = nearest(lambda x, ys=ys: broken(ys, x), m)
            assert all(abs(a - b) <= 1 for a, b in zip(z, z[1:], strict=False)) and (rows is None or z in rows)
            assert max(abs(broken(ys, x) - broken([v / m for v in z], x)) for x in grid) <= 1 / m + 1e-9
    assert all(abs(tame(b) - tame(a)) <= b - a for a, b in zip(grid, grid[1:], strict=False)) and tame(0) == 0
    assert nearest(tame, 4) == (0, 1, 2, 2, 1)
    assert all(a * b <= 1 for a, b in CROWD)
    for m, k in STAY.items():
        assert len({nearest(member(i), m) for i in range(k)}) == 1
    assert max(min(abs(x - k / 5) for k in range(6)) for x in grid) <= .1 + 1e-12  # Six posts: 1/10 + 1/10 + 1/10.
    assert max(abs(tame(k / 5) - second(k / 5)) for k in range(6)) <= .1 and second(0) == 0 and .34 * 2.3 <= 1
    # Where the zigzag climbs or falls the gap is at most half a square. Halves go up, so a step of at most one square stays one.
    assert nearest(lambda x: x / 2, 4) == (0, 1, 1, 2, 2) and nearest(lambda x: -x / 2, 4) == (0, 0, -1, -1, -2)
    assert MILK == {1: 1, 2: .75, 5: .672, 10: .651, 100: .634} and round(LIMIT, 3) == .632
    for n in (1, 2, 5, 10, 100):
        t = milk(n)
        assert all(0 <= (b - a) * n <= 1 + 1e-12 for a, b in zip(t, t[1:], strict=False))
    # Think about it: x^n at 1 breaks Rule 2, because 0.99^n is small for a late n.
    assert .99**459 < .01 and max((x / 2)**n for x in grid for n in (1, 2, 3)) <= .5
    print('ok')
