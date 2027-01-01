"""The numbers of N2 14.4: the water in a three-cornered sail, and the balance points of a round cover and of a pudding."""
from fractions import Fraction as F
from math import cos, isclose, pi, radians, sin, sqrt

CORNERS = ((1, 0, 0), (0, 1, 0), (0, 0, 1))
AREA = sqrt(3) / 2           # square metres of sail
WATER = sqrt(3) / 6          # kilograms, wetness z kg for each square metre
BALL = 20                    # cm, the radius of the cover and of the pudding
LEVELS = (0, 5, 10, 15, 20)
TILTS = (0, 22.5, 45, 67.5, 90)


def half(p, q):
    return tuple(F(a + b, 2) for a, b in zip(p, q, strict=True))


def cut(t):
    """Four triangles from one, along the middles of its sides."""
    a, b, c = t
    ab, bc, ca = half(a, b), half(b, c), half(c, a)
    return [(a, ab, ca), (ab, b, bc), (ca, bc, c), (ab, bc, ca)]


def height(t):
    """The height of the middle of a triangle."""
    return F(sum(p[2] for p in t), 3)


def water(k):
    """Cut the sail k times and add wetness in the middle times area."""
    parts = [CORNERS]
    for _ in range(k):
        parts = [s for t in parts for s in cut(t)]
    return float(sum(height(t) for t in parts)) * AREA / len(parts)


def shell(a, b):
    """The metal of the thin cover between two heights, in cm²."""
    return 2 * pi * BALL * (b - a)


def solid(a, b):
    """The pudding between two heights, in cm³."""
    return pi * (BALL ** 2 * (b - a) - (b ** 3 - a ** 3) / 3)


def balance(part):
    """Middle height times amount, added over the four slices and divided by the whole."""
    cuts = list(zip(LEVELS, LEVELS[1:], strict=False))
    return sum((a + b) / 2 * part(a, b) for a, b in cuts) / sum(part(a, b) for a, b in cuts)


WRONG = BALL * 2 / pi        # the average of the height over equal steps of the tilt


if __name__ == '__main__':
    assert [height(t) for t in cut(CORNERS)] == [F(1, 6), F(1, 6), F(2, 3), F(1, 3)] and height(CORNERS) == F(1, 3)
    assert all(isclose(water(k), WATER) for k in range(5)) and round(WATER, 3) == .289 and round(AREA, 3) == .866
    assert round(AREA / 4, 4) == .2165
    assert [round(AREA / 4 * float(h), 3) for h in (F(2, 3), F(1, 6), F(1, 3))] == [.144, .036, .072]
    assert round(.144 + .036 + .036 + .072, 3) == .288 and round(.2165 * 4 / 3, 4) == .2887
    assert round(AREA / 2, 3) == .433
    # by the ground: z = 1 - x - y over the triangle, pole (1, 1, 1)
    n = 600
    ground = sum(1 - (i + 1 / 3) / n - (j + 1 / 3) / n for i in range(n) for j in range(n - i)) / n ** 2 / 2
    ground += sum(1 - (i + 2 / 3) / n - (j + 2 / 3) / n for i in range(n) for j in range(n - i - 1)) / n ** 2 / 2
    assert abs(ground - 1 / 6) < 1e-6 and isclose(sqrt(3) * ground, WATER, rel_tol=1e-5)
    # dew on the round tent: (1 + s²)/10 kg for each square metre, pole s √(1 + s²)
    ds = [(i + .5) * 3 / 20000 for i in range(20000)]
    dew = 2 * pi * sum((1 + s * s) / 10 * s * sqrt(1 + s * s) for s in ds) * 3 / 20000
    assert isclose(dew, 2 * pi / 10 * (10 ** 2.5 - 1) / 5, rel_tol=1e-6) and round(dew, 1) == 39.6
    assert round(2 * pi * sum((1 + s * s) / 10 * s for s in ds) * 3 / 20000, 1) == 15.6
    # the middle of the top piece: two thirds of the way from 1 down to 1/2
    assert F(1) - F(2, 3) * F(1, 2) == F(2, 3)
    # the cover: slices of equal height
    assert [round(shell(a, a + 5)) for a in LEVELS[:-1]] == [628] * 4 and balance(shell) == 10
    m = 20000
    tilts = [(i + .5) * pi / 2 / m for i in range(m)]
    assert isclose(sum(BALL * cos(t) * sin(t) for t in tilts) / sum(sin(t) for t in tilts), 10, rel_tol=1e-6)
    # the pudding
    assert [round(solid(a, a + 5)) for a in LEVELS[:-1]] == [6152, 5367, 3796, 1440] and round(solid(0, 20)) == 16755
    assert round(balance(solid), 1) == 7.7 and round((2.5 * 6152 + 7.5 * 5367 + 12.5 * 3796 + 17.5 * 1440) / 16755, 1) == 7.7
    hs = [(i + .5) * 20 / m for i in range(m)]
    assert isclose(sum(h * (400 - h * h) for h in hs) / sum(400 - h * h for h in hs), 7.5, rel_tol=1e-6) and 3 * BALL / 8 == 7.5
    assert 200 * 400 - 20 ** 4 / 4 == 40000 and isclose(40000 / (16000 / 3), 7.5)
    # Oliver's equal steps of the tilt
    assert round(WRONG, 1) == 12.7 and isclose(sum(BALL * cos(t) for t in tilts) / m, WRONG, rel_tol=1e-6)
    tops = [BALL * cos(radians(t)) for t in TILTS]
    assert [round(x, 1) for x in tops] == [20, 18.5, 14.1, 7.7, 0]
    assert [round(100 * (a - b) / BALL) for a, b in zip(tops, tops[1:], strict=False)] == [8, 22, 32, 38]
    mids = [BALL * cos(radians(t)) for t in (11.25, 33.75, 56.25, 78.75)]
    assert [round(x, 1) for x in mids] == [19.6, 16.6, 11.1, 3.9] and round(sum(mids) / 4, 1) == 12.8
    assert round((19.6 * 8 + 16.6 * 22 + 11.1 * 32 + 3.9 * 38) / 100, 1) == 10.3
    # questions: can with lid and bottom, radius 1, height 2; a roof of slope 1 with snow
    assert isclose(2 * pi * 2 + 2 * pi, 6 * pi)
    print('ok')
