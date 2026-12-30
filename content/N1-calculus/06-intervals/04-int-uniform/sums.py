"""Every number of N1 6.4 that a reader can check: the ropes on the path of 6.1, the wall 100/x, and four slopes."""
import runpy
from fractions import Fraction as F
from math import isqrt, sqrt
from pathlib import Path

path = runpy.run_path(str(Path(__file__).parent.parent / '01-int-ivt' / 'sums.py'))
H, height, places = path['H'], path['height'], path['places']
ROPE, SIGN = 30, F(3, 10)                                                        # metres: the rope that was meant, and the rope and the board that came


def good(a, e=10):
    """The longest rope at the place a of the path: nearer than this, each height differs from the height at a by less than e."""
    return min(abs(p - a) for h in (height(a) - e, height(a) + e) for p in places(h))


def wall(x):
    """The height in metres at x kilometres from the missing end."""
    return 100 / x


def near(a, e=10):
    """The longest rope on the wall, in kilometres. The side toward the missing end decides, because the wall is steeper there."""
    return e * a * a / (100 + e * a)


if __name__ == '__main__':
    # the path: 16 metres on 50 is the steepest, so 10 metres need 31.25
    assert [round(float(good(a)), 2) for a in (1300, 1600, 2200, 2800)] == [133.33, 71.43, 45.45, 31.25]
    assert max(abs(b - a) for a, b in zip(H, H[1:], strict=False)) == 16 and F(10, 16) * 50 == F('31.25')
    assert min(good(a) for a in range(0, 3201, 10)) == F('31.25') and ROPE < 31.25
    assert all(abs(height(x + ROPE) - height(x)) <= F(96, 10) for x in range(0, 3171, 5))
    signs = len(range(0, 3201, ROPE))
    assert signs == 107
    # the fence
    assert [SIGN * k for k in (0, 106)] == [0, F('31.8')] and signs * SIGN == F('32.1') and height(F('31.8')) == F('803.18')
    assert sum(height(SIGN * k) < F('800.5') for k in range(signs)) == 17 and SIGN * 100 == ROPE
    # the wall
    for a, metres in ((F(1), 90.9), (F(1, 2), 23.8), (F(3, 10), 8.74), (F(1, 10), .99), (F(1, 100), .01)):
        d = near(a)
        assert wall(a - d) - wall(a) == 10 and wall(a) - wall(a + d) < 10 and abs(float(d) * 1000 - metres) < .05
    assert [round(float(wall(a))) for a in (F(1), F(1, 2), F(3, 10), F(1, 10), F(1, 100))] == [100, 200, 333, 1000, 10000]
    assert [round(1000 * float(F(1, n) - F(1, n + 1)), 2) for n in (1, 10, 32, 100)] == [500, 9.09, .95, .1]
    # two walkers at 1/n and 1/(n+1) kilometres
    for n in (1, 10, 32, 100):
        a, b = F(1, n), F(1, n + 1)
        assert wall(b) - wall(a) == 100
    assert F(1000, 32 * 33) < 1 < F(1000, 31 * 32) and F(1000, 316 * 317) < F(1, 100) < F(1000, 315 * 316)
    # the root: one rope e * e
    grid = [k / 400 for k in range(401)]
    assert all((sqrt(x) - sqrt(y))**2 <= abs(x - y) + 1e-12 for x in grid[::4] for y in grid)
    assert sqrt(.01) == .1 and round(sqrt(.26) - .5, 4) == .0099 and isqrt(10**4) == 100
    # the endless square
    assert all((n + F(1, n))**2 - n**2 == 2 + F(1, n * n) for n in range(1, 50)) and F('100.01')**2 - 100**2 == F('2.0001')
    assert F('1000.001')**2 - 1000**2 > 2 and F(100, 10) == 10                    # the even slope: 100 metres of path, 10 metres up
    # x squared on [0, 1]: the table with the step 0.01, so that the nearest entry is at most 0.005 away
    assert all(abs(x * x - y * y) <= 2 * abs(x - y) + 1e-12 for x in grid[::4] for y in grid) and F(1) / F(1, 100) + 1 == 101
    assert all(abs(F(k, 5000)**2 - F(round(F(k, 50)), 100)**2) < F(1, 100) for k in range(5001))
    # the questions: x cubed on [-1, 1], the wall from 0.01 km on
    assert all(abs(x**3 - y**3) <= 3 * abs(x - y) + 1e-12 for x in [k / 50 for k in range(-50, 51)] for y in [k / 50 for k in range(-50, 51)])
    assert near(F(1, 100)) * 1000 == F(10, 1001) and F(10, 1001) > F(9, 1000) and F(990) / F(9, 1000) > 100_000
    print('ok')
