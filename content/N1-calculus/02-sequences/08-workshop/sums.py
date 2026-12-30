"""The numbers of the workshop of N1 Chapter 2: the bet of the play, the two jugs, the square cake, the postcards and the puzzles."""
from fractions import Fraction as F
from math import factorial, sqrt

NEAR = (F(10), F(1), F(1, 10))


def lamps(n):
    return 20 + F(20, n)


def swings(n):
    return 14 + F(12 * (-1) ** n, n)


def jumps(n):
    return F(20 + 8 * (-1) ** n)


def early(row, place, near, far=2000):
    """The first day from which all terms up to `far` are nearer than `near`, or None. The reasons for all days are in the text."""
    late = [n for n in range(1, far) if abs(row(n) - place) >= near]
    day = late[-1] + 1 if late else 1
    return day if day < far else None


def jug(start, steps):
    """Pour half away, then add 100 ml."""
    out = [F(start)]
    for _ in range(steps):
        out.append(out[-1] / 2 + 100)
    return out


def rash(start, steps):
    """Double it, then take 200 ml out."""
    out = [F(start)]
    for _ in range(steps):
        out.append(out[-1] * 2 - 200)
    return out


def side(n):
    """The side of a square with the area n(n + 1), less n."""
    return sqrt(n * n + n) - n


def card(k):
    """How far from the door postcard k was posted, in metres."""
    return F(64000, 2 ** (k - 1))


def golden(steps):
    out = [F(1)]
    for _ in range(steps - 1):
        out.append(1 + 1 / out[-1])
    return out


if __name__ == '__main__':
    assert [early(lamps, 20, e) for e in NEAR] == [3, 21, 201]
    assert [early(swings, 14, e) for e in NEAR] == [2, 13, 121]
    assert [early(jumps, 20, e) for e in NEAR] == [1, None, None]
    # the jugs
    assert jug(360, 5) == [360, 280, 240, 220, 210, 205]
    assert jug(0, 5) == [0, 100, 150, 175, F(375, 2), F(775, 4)]
    assert all(abs(x - 200) == F(160, 2 ** k) for k, x in enumerate(jug(360, 20)))
    assert rash(210, 5) == [210, 220, 240, 280, 360, 520] and rash(190, 4) == [190, 180, 160, 120, 40] and rash(200, 9)[-1] == 200
    # the square cake
    assert all((n + F(1, 2)) ** 2 - n * (n + 1) == F(1, 4) for n in range(1, 99))
    assert [round(side(n), 4) for n in (1, 10, 100)] == [0.4142, 0.4881, 0.4988]
    assert all(0.5 - 1 / (8 * n) < side(n) < 0.5 for n in range(1, 2000))
    assert [side(10.0 ** k) for k in (8, 16, 17)] == [0.5, 2.0, 0.0]
    # why the computer says 2 and 0: n * n + n is rounded before the root is taken
    big, true = 10 ** 16, 10 ** 32 + 10 ** 16
    kept = int(1e16 * 1e16 + 1e16)
    assert len(str(true)) == 33 and 1.3e16 < kept - true < 1.4e16
    assert (big * 100 + 116) ** 2 < kept * 10 ** 4 < (big * 100 + 117) ** 2 and float(big + 1) == big and float(big + 2) == big + 2
    assert (big * 100 + 49) ** 2 < true * 10 ** 4 < (big * 100 + 50) ** 2 and 1e17 * 1e17 + 1e17 == 1e17 * 1e17
    # the postcards
    assert [float(card(k)) for k in (1, 8, 15)] == [64000, 500, 3.90625] and round(float(card(22)), 3) == 0.031
    # puzzles
    assert all(F(2 * n + 3, n) - 2 == F(3, n) for n in range(1, 99)) and F(3, 300) == F(1, 100)
    means = [sum(jumps(k) for k in range(1, n + 1)) / n for n in range(1, 60)]
    assert all(m == (20 if n % 2 == 0 else 20 - F(8, n)) for n, m in enumerate(means, 1))
    top = [F(10 ** n, factorial(n)) for n in range(1, 60)]
    assert max(top) == top[8] == top[9] and round(float(max(top))) == 2756 and top[24] < 1 < top[23]
    assert [round((2 ** n + 3 ** n) ** (1 / n), 2) for n in (1, 2, 5, 10)] == [5, 3.61, 3.08, 3.01]
    assert all(3 ** n < 2 ** n + 3 ** n < 2 * 3 ** n for n in range(1, 99))
    best = max(range(1, 5000), key=lambda n: n ** 5 * 0.99 ** n)
    assert best == 497 and 2.0e11 < 497 ** 5 * 0.99 ** 497 < 2.1e11
    assert golden(6) == [1, 2, F(3, 2), F(5, 3), F(8, 5), F(13, 8)]
    phi = (1 + sqrt(5)) / 2
    g = golden(30)
    assert [round(abs(float(a) - phi), 3) for a in g[1:3]] == [0.382, 0.118]
    assert all(abs(abs(b - phi) - abs(a - phi) / (a * phi)) < 1e-12 for a, b in zip(g, g[1:], strict=False))
    print('ok')
