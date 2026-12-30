"""The numbers of N1 1.2: the bill, the switch, the detours and the window."""
from fractions import Fraction as F

START, GOAL = F(0), F(14, 10)
MONDAY = [F(0), F(3, 2), F(7, 5)]
STOPS = [F(7, 10), F(1), F(3, 2), F(-1, 5)]
PENNIES = 10  # for one length


def way(points):
    return sum(abs(b - a) for a, b in zip(points, points[1:], strict=False))


def detour(z):
    return abs(z - START), abs(GOAL - z), way([START, z, GOAL])


if __name__ == '__main__':
    assert way([F(7, 5), F(17, 12), F(41, 29)]) < F(1, 50)  # the two free pulls, less than two metres together
    assert way(MONDAY) == F(16, 10) and way([START, GOAL]) == F(14, 10)
    assert sum(b - a for a, b in zip(MONDAY, MONDAY[1:], strict=False)) == F(14, 10)
    assert [detour(z) for z in STOPS] == [(F(7, 10), F(7, 10), F(14, 10)), (1, F(4, 10), F(14, 10)),
                                          (F(3, 2), F(1, 10), F(16, 10)), (F(1, 5), F(16, 10), F(18, 10))]
    assert sum(detour(z)[2] for z in STOPS) * PENNIES == 62 and 62 + way(MONDAY) * PENNIES == 78
    some = [F(a, b) for a in range(-7, 8) for b in (1, 2, 3, 5)]
    for x in some:
        assert -abs(x) <= x <= abs(x) and x * x >= 0
        for y in some:
            assert abs(x + y) <= abs(x) + abs(y)
            assert (abs(x + y) == abs(x) + abs(y)) == (x * y >= 0)
            assert not x < y or -y < -x
            assert not 0 < x < y or 0 < 1 / y < 1 / x
            assert (abs(x - y) < F(3, 2)) == (y - F(3, 2) < x < y + F(3, 2))
    # the light switch: numbers 0 and 1 with 1 + 1 = 0 obey the seven rules of adding and multiplying
    two = (0, 1)
    add, mul = (lambda a, b: (a + b) % 2), (lambda a, b: a * b % 2)
    for a in two:
        assert add(a, 0) == a and mul(a, 1) == a and any(add(a, b) == 0 for b in two) and (a == 0 or any(mul(a, b) == 1 for b in two))
        for b in two:
            assert add(a, b) == add(b, a) and mul(a, b) == mul(b, a)
            for c in two:
                assert add(add(a, b), c) == add(a, add(b, c)) and mul(mul(a, b), c) == mul(a, mul(b, c)) and mul(a, add(b, c)) == add(mul(a, b), mul(a, c))
    assert add(1, 1) == 0
    assert abs(-2 - 3) == 5 and abs(3 + 2) == 5 and abs(5 - 2) == 3
    assert all((abs(2 * x - 5) < 3) == (1 < x < 4) for x in some)
    # questions: a table of 90 cm and 60 cm boards, each wrong by at most 1 mm; -4 x < 12; from -3 to 4 by way of 6
    assert abs(-3 - 4) == 7 and abs(-3 - 6) + abs(6 - 4) == 11
    assert all((-4 * x < 12) == (x > -3) for x in some)
    print('ok')
