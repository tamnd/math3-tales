"""Every number of N1 6.5 that a reader can check: the upper part of the path of 6.1, the lost bridge, the mirror, roots."""
import runpy
from fractions import Fraction as F
from pathlib import Path

path = runpy.run_path(str(Path(__file__).parent.parent / '01-int-ivt' / 'sums.py'))
H, height, places = path['H'], path['height'], path['places']
HOLLOW = 1800                                                                    # metres from the bridge; from here on the path only rises


def back(h):
    """The place of the height h on the path above the hollow."""
    found = [p for p in places(h) if p >= HOLLOW]
    assert len(found) == 1
    return found[0]


def gorge(x):
    """The second path, in metres at x kilometres. The piece from 1 to 2 with the footbridge is gone, and 1 with it."""
    assert 0 <= x < 1 or 2 <= x <= 3
    return 900 + 100 * x if x < 1 else 800 + 100 * x


def cross(h):
    """Its inverse, in kilometres."""
    return F(h - 900) / 100 if h < 1000 else F(h - 800) / 100


def solve(f, y, a, b):
    """Halving, for a strictly increasing f."""
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if f(m) < y else (a, m)
    return a


def q(x):
    return x**3 + x


if __name__ == '__main__':
    # the soup
    assert places(1000) == [F('1056.25'), 1550, 2120]
    # from the hollow on, the path rises on each piece
    assert all(a < b for a, b in zip(H[36:], H[37:], strict=False)) and height(HOLLOW) == 974 and height(3200) == 1300
    assert [round(float(back(h))) for h in (980, 1000, 1100, 1200, 1300)] == [1925, 2120, 2543, 2859, 3200]
    # flat and steep: metres of path for one metre of height
    assert back(975) - back(974) == 50 and back(1181) - back(1180) == F(50, 16) == F('3.125') and F('3.125') / 2 < 1.6
    # how exact must the glass be
    assert (height(2070), height(2170)) == (993, F('1009.2')) and min(1000 - height(2070), height(2170) - 1000) == 7
    # the trap: one divided by the height
    assert height(1000) == 990 and round(1000 / 990, 2) == 1.01
    # the bridge
    assert (gorge(0), gorge(F(999, 1000)), gorge(2), gorge(3)) == (900, F('999.9'), 1000, 1100)
    assert all(gorge(cross(h)) == h for h in range(900, 1101)) and (cross(F('999.9')), cross(1000)) == (F(999, 1000), 2)
    # a jump that never repeats a value: x up to 1, then 5 - x
    first, second = [F(k, 50) for k in range(51)], [5 - F(k, 50) for k in range(51, 101)]
    assert len(set(first + second)) == 101 and min(second) == 3 and max(second) < 4
    # the mirror
    assert round(1.2**2, 2) == 1.44 and 1.5**2 == 2.25
    # roots
    assert round(solve(lambda x: x**3, 10, 0, 10), 3) == 2.154 and (-2)**3 == -8 and F(1, 8**3) == F(1, 512)
    assert [q(x) for x in (1, 2, 3)] == [2, 10, 30] and round(solve(q, 5, 0, 10), 3) == 1.516 and round(q(1.516), 2) == 5
    print('ok')
