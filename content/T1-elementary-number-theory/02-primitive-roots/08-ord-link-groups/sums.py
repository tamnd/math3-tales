"""The numbers of T1 2.8: the clock with twelve hours and the dial of thirteen, the dials of 5, 8 and 10, and the rings in a clock."""
import runpy
from collections import Counter
from math import gcd
from pathlib import Path

HERE = Path(__file__).parent
ONE = runpy.run_path(str(HERE.with_name('01-ord-order') / 'sums.py'))
TWO = runpy.run_path(str(HERE.with_name('02-ord-counting') / 'sums.py'))
order, units, way, phi = ONE['order'], ONE['units'], ONE['way'], TWO['phi']

STONES = way(2, 13)                       # hour -> stone, the plates in the right position


def hour_order(k, m):
    """How many times hour k must be added on a clock with m hours until 0 is reached."""
    return next(j for j in range(1, m + 1) if j * k % m == 0)


def fits(plate, m, n):
    """Do the plates turn together: hour i + j on the stone of i times the stone of j?"""
    return all(plate[(i + j) % m] == plate[i] * plate[j] % n for i in range(m) for j in range(m))


RINGS = {d: [k for k in range(12) if hour_order(k, 12) == d] for d in (1, 2, 3, 4, 6, 12)}

FIFTEEN = {(u % 3, u % 5): u for u in units(15)}      # where the two feet are -> the unit


if __name__ == '__main__':
    assert STONES == [1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7] and fits(STONES, 12, 13)
    assert not fits([12, *range(1, 12)], 12, 13)         # equal numbers side by side
    assert (3 + 4, STONES[3], STONES[4], 8 * 3, STONES[7]) == (7, 8, 3, 24, 11) and 24 - 13 == 11
    assert (5 + 7) % 12 == 0 and 5 * 8 % 13 == 1
    turning = [g for g in units(13) if len(way(g, 13)) == 12]
    assert turning == [2, 6, 7, 11] and all(fits(way(g, 13), 12, 13) for g in turning) and phi(12) == 4
    assert way(2, 5) == [1, 2, 4, 3] and way(3, 10) == [1, 3, 9, 7] and fits(way(2, 5), 4, 5) and fits(way(3, 10), 4, 10)
    kinds = {n: Counter(order(a, n) for a in units(n)) for n in (5, 10, 8, 12)}
    assert kinds[5] == kinds[10] == Counter(hour_order(k, 4) for k in range(4)) == {1: 1, 2: 1, 4: 2} and kinds[8] == kinds[12] == {1: 1, 2: 3}
    assert 3 * 5 % 8 == 7 and 3 * 7 % 8 == 5 and 5 * 7 % 8 == 3 and all(a * a % 8 == 1 for a in units(8))
    assert way(5, 16) == [1, 5, 9, 13] and sorted(way(5, 16) + [-x % 16 for x in way(5, 16)]) == units(16)
    # one ring for each divisor
    assert RINGS == {1: [0], 2: [6], 3: [4, 8], 4: [3, 9], 6: [2, 10], 12: [1, 5, 7, 11]}
    for m in range(1, 60):
        many = Counter(hour_order(k, m) for k in range(m))
        assert many == {d: phi(d) if d > 1 else 1 for d in range(1, m + 1) if m % d == 0}
        assert all(hour_order(k, m) == m // gcd(k, m) for k in range(m))
    assert [STONES[k] for k in (0, 3, 6, 9)] == [1, 8, 12, 5] and [x for x in range(1, 13) if x ** 4 % 13 == 1] == [1, 5, 8, 12]
    assert [x for x in range(8) if x * x % 8 == 1] == [1, 3, 5, 7]
    assert (3 + 4 + 10) % 12 == 5 == 3 + (4 + 10) % 12 and 3 * 4 * 10 % 13 == 3 == 3 * (4 * 10 % 13)
    assert len(units(15)) == 8 and max(order(a, 15) for a in units(15)) == 4 == len(way(2, 15)) and way(2, 15) == [1, 2, 4, 8]
    assert len(FIFTEEN) == 8 and [FIFTEEN[a, b] for a in (1, 2) for b in (1, 2, 4, 3)] == [1, 7, 4, 13, 11, 2, 14, 8]
    # the questions
    assert way(3, 14) == [1, 3, 9, 13, 11, 5] and way(3, 7) == [1, 3, 2, 6, 4, 5] and units(12) == [1, 5, 7, 11] and 5 * 7 % 12 == 11
    print('ok')
