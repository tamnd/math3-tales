"""The numbers of the workshop of N2 Chapter 14: a window in the wind, peel in circles, a paper band, and the puzzles."""
import sys
from math import cos, hypot, isclose, pi, radians, sin, sqrt
from pathlib import Path

WIND = 2
ANGLES = (0, 30, 45, 60, 90, 120, 180)
HAT = (3, 4, 5)      # radius, height, slanted edge
TYRE = (1, 3)        # radius of the tube, distance of its middle line from the mast


def through(angle):
    """Cubic metres per second through one square metre whose pole makes this angle with the wind."""
    return WIND * cos(radians(angle))


def total(rule, a, b, n=20000):
    """The integral from a to b, by middle points."""
    h = (b - a) / n
    return sum(rule(a + (i + .5) * h) for i in range(n)) * h


def band(half, laps, n=720):
    """Walk on the middle line of a band with `half` half twists, carrying the pole along. True if it comes back on the same side after `laps` rounds."""
    way = (0.0, 1.0)
    for i in range(1, laps * n + 1):
        a = half * pi * i / n
        new = (-sin(a), cos(a))
        if new[0] * way[0] + new[1] * way[1] < 0:
            new = (-new[0], -new[1])
        way = new
    return way[1] > 0


if __name__ == '__main__':
    sys.path.append(str(Path(__file__).resolve().parents[1] / '03-surf-area'))
    # the window
    assert [round(through(a), 2) for a in ANGLES] == [2, 1.73, 1.41, 1, 0, -1, -2] and round(through(15), 2) == 1.93
    for a in ANGLES:
        pole = (cos(radians(a)), sin(radians(a)))
        assert isclose(WIND * pole[0], through(a), abs_tol=1e-12)
        edge = (-sin(radians(a)) / 2, cos(radians(a)) / 2)
        assert isclose(abs(2 * edge[1]) * WIND, abs(through(a)), abs_tol=1e-12)
    assert round(100 * through(45) / 2) == 71
    # the peel: a slice of height H has 2πaH, and a cap of a quarter of the height fills one circle
    a = 4
    cap = total(lambda p: 2 * pi * a * a * sin(p), 0, pi / 3)       # cos 60° = 1/2, so the cap is a/2 high
    assert isclose(cap, pi * a * a, rel_tol=1e-7) and isclose(total(lambda p: 2 * pi * a * a * sin(p), 0, pi), 4 * pi * a * a, rel_tol=1e-7)
    # the band
    assert not band(1, 1) and band(1, 2)
    assert [band(h, 1) for h in range(1, 6)] == [False, True, False, True, False]
    # puzzle 1: the slanted lawn
    assert hypot(-2, -2, 1) == 3
    # puzzle 3: the hat, by poles and unrolled
    r, h, edge = HAT
    assert hypot(r, h) == edge and isclose(sqrt(1 + (h / r) ** 2), edge / r)
    assert isclose(pi * r * r * edge / r, 15 * pi) and isclose(pi * edge ** 2 * (2 * pi * r) / (2 * pi * edge), 15 * pi) and round(15 * pi, 1) == 47.1
    # puzzle 5: the can, radius 1 and height 2 as an example of 3πa²h
    a, h = 1, 2
    assert isclose(a * 2 * pi * a * h + h * pi * a * a, 3 * pi * a * a * h)
    # puzzle 6: the tyre
    a, d = TYRE
    half = [total(lambda p: a * (d + a * cos(p)) * 2 * pi, *ends) for ends in ((-pi / 2, pi / 2), (pi / 2, 3 * pi / 2))]
    assert [round(x, 1) for x in half] == [71.8, 46.7] and isclose(sum(half), 4 * pi * pi * a * d) and round(sum(half), 1) == 118.4
    assert isclose(half[0], 2 * pi * a * (pi * d + 2 * a), rel_tol=1e-7) and isclose(half[1], 2 * pi * a * (pi * d - 2 * a), rel_tol=1e-7)
    # puzzle 8: z² over the ball of radius a
    a = 2
    assert isclose(total(lambda p: (a * cos(p)) ** 2 * 2 * pi * a * a * sin(p), 0, pi), 4 * pi * a ** 4 / 3, rel_tol=1e-7)
    # puzzle 9: the balance point of the hat without a bottom
    r, h, edge = HAT
    skin = total(lambda s: 2 * pi * s * edge / r, 0, r)
    assert isclose(total(lambda s: h * (1 - s / r) * 2 * pi * s * edge / r, 0, r) / skin, h / 3, rel_tol=1e-7) and round(h / 3, 2) == 1.33
    # puzzle 10: the lantern with three layers
    wall = 2 * pi

    def lantern(m, n):
        return 2 * m * n * sin(pi / m) * hypot(1 / n, 1 - cos(pi / m))
    assert [round(lantern(8, n), 3) for n in (1, 2, 3, 4)] == [6.141, 6.193, 6.281, 6.400] and round(wall, 3) == 6.283
    print('ok')
