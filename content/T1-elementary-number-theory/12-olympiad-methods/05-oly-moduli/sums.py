"""The numbers of T1 12.5: the places of cubes and squares on small wheels, the gaps, and the numbers that pass every wheel we tried."""
from itertools import product

TRAY = 1732
CRATE = 7 * 10**31 + 3


def places(k, m):
    """The places of the k-th powers on the wheel of m."""
    return sorted({pow(x, k, m) for x in range(m)})


def reach(k, count, m):
    """The places on the wheel of m that a sum of count k-th powers can reach."""
    return sorted({sum(t) % m for t in product(places(k, m), repeat=count)})


CUBES7 = [x**3 % 7 for x in range(7)]
WHEELS = {m: places(3, m) for m in (5, 7, 9, 10, 11, 13)}
DARK9 = [r for r in range(9) if r not in reach(3, 3, 9)]
TWOS = [2**k for k in range(1, 8)]


def two_cubes(n):
    """All pairs a >= b >= 0 with a³ + b³ = n."""
    return [(a, b) for a in range(1, round(n**(1 / 3)) + 2) for b in range(a + 1) if a**3 + b**3 == n]


if __name__ == '__main__':
    assert 1732 == 7 * 247 + 3 and CRATE % 7 == 3 and len(str(CRATE)) == 32
    assert 12**3 + 1 == 1729 == 10**3 + 9**3 and 1728 + 4 == 1732 and 11**3 + 7**3 == 1674 and 1732 - 1674 == 58
    assert two_cubes(1732) == [] and two_cubes(1729) == [(10, 9), (12, 1)]
    assert [x**3 for x in range(7)] == [0, 1, 8, 27, 64, 125, 216] and CUBES7 == [0, 1, 1, 6, 1, 6, 6]
    assert reach(3, 2, 7) == [0, 1, 2, 5, 6] and reach(3, 3, 7) == list(range(7))
    assert [y for y in range(7) if y * y % 7 == 1] == [1, 6]
    assert {m: len(p) for m, p in WHEELS.items()} == {5: 5, 7: 3, 9: 3, 10: 10, 11: 11, 13: 5} and WHEELS[9] == [0, 1, 8] and WHEELS[13] == [0, 1, 5, 8, 12]
    assert 64 == 27 + 27 + 9 + 1 == 9 * 7 + 1 and 125 == 27 + 3 * 18 + 3 * 12 + 8 and 27 + 54 + 36 == 117 == 9 * 13
    assert reach(3, 3, 9) == [0, 1, 2, 3, 6, 7, 8] and DARK9 == [4, 5] and 1003 == 9 * 111 + 4 == 10**3 + 3
    # 1730 passes the wheels of 7 and 9 and is no sum of two cubes
    assert 1730 % 7 == 1 and 1730 % 9 == 2 and 1 in reach(3, 2, 7) and 2 in reach(3, 2, 9) and two_cubes(1730) == []
    assert 33 % 9 == 6 and 42 % 9 == 6 and 114 % 9 == 6
    assert 8866128975287528**3 + (-8778405442862239)**3 + (-2736111468807040)**3 == 33 and len('8866128975287528') == 16
    assert (-80538738812075974)**3 + 80435758145817515**3 + 12602123297335631**3 == 42
    # squares and fourth powers
    assert places(2, 4) == [0, 1] and places(2, 8) == [0, 1, 4] and places(2, 16) == [0, 1, 4, 9] and places(4, 16) == [0, 1] and places(5, 11) == [0, 1, 10]
    assert 3 not in reach(2, 2, 4) and 7 not in reach(2, 3, 8)
    # 3^x - 2^y = 1
    assert [3**x % 4 for x in range(1, 5)] == [3, 1, 3, 1] and [(x, y) for x in range(1, 40) for y in range(1, 64) if 3**x - 2**y == 1] == [(1, 1), (2, 3)]
    assert [(a, b) for a in TWOS for b in TWOS if b - a == 2] == [(2, 4)]
    # neighbours with no prime factors but 2 and 3
    smooth = {2**a * 3**b for a in range(40) for b in range(26)}
    assert sorted(n for n in smooth if n + 1 in smooth) == [1, 2, 3, 8]
    # questions: two squares and 2,027; x^3 + y^3 = 7z + 4; 2^x - 3^y = 1
    assert 2027 % 4 == 3 and [(x, y) for x in range(1, 40) for y in range(40) if 2**x - 3**y == 1] == [(1, 0), (2, 1)]
    assert [3**y % 8 for y in range(4)] == [1, 3, 1, 3]
    print('ok')
