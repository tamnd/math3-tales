"""The numbers of N1 4.4: the masons, the volcano, the bill that limps, and the number e."""
from fractions import Fraction as F
from math import e, exp, factorial


def day(n):
    return F(n, 2 ** n)


def volcano(n):
    return F(10 ** n, factorial(n))


def limp(n):
    return F(1, 2 ** (n - (-1) ** n))


def part(item, n):
    """What part item n + 1 is of item n."""
    return item(n + 1) / item(n)


def root(item, n):
    return float(item(n)) ** (1 / n)


def e_total(items):
    return sum((F(1, factorial(k)) for k in range(items)), F(0))


def e_rest(items):
    """The bound for what is left after so many items: the next item, divided by 1 - ratio."""
    return F(1, factorial(items)) / (1 - F(1, items + 1))


DAYS = [day(n) for n in range(1, 11)]
PARTS = [part(day, n) for n in range(1, 13)]
VOLCANO = [float(volcano(n)) for n in range(1, 31)]
LIMP = [limp(n) for n in range(1, 9)]

if __name__ == '__main__':
    assert [str(v) for v in DAYS[:5]] == ['1/2', '1/2', '3/8', '1/4', '5/32']
    assert [str(v) for v in PARTS[:5]] == ['1', '3/4', '2/3', '5/8', '3/5']
    assert all(part(day, n) == F(n + 1, 2 * n) for n in range(1, 60)) and all(part(day, n) <= F(2, 3) for n in range(3, 200))
    assert F(3, 8) / (1 - F(2, 3)) == F(9, 8) and F(1, 2) + F(1, 2) + F(9, 8) == F(17, 8) == F(2125, 1000)
    assert all(day(3 + j) <= F(3, 8) * F(2, 3) ** j for j in range(60))
    assert all(sum(day(k) for k in range(1, n + 1)) == 2 - F(n + 2, 2 ** n) for n in range(1, 40))
    assert all(day(n) == F(n + 1, 2 ** (n - 1)) - F(n + 2, 2 ** n) for n in range(1, 60)) and F(99, 100) ** 2 == F(9801, 10000)
    # the volcano
    assert [round(float(volcano(n)), 1) for n in (1, 2, 3, 5, 9, 10, 15, 20)] == [10.0, 50.0, 166.7, 833.3, 2755.7, 2755.7, 764.7, 41.1]
    assert part(volcano, 9) == 1 and part(volcano, 19) == F(1, 2) and all(part(volcano, n) < F(1, 2) for n in range(20, 80))
    assert 82 < 2 * float(volcano(20)) < 82.3 and 22025 < exp(10) - 1 < 22026
    assert round(float(volcano(6)), 1) == 1388.9 and [n for n in range(1, 40) if volcano(n) > 1000] == list(range(6, 15))
    # a ratio with a limit above 1; two bills with the limit 1
    assert all(part(lambda n: F(2 ** n, n), n) == F(2 * n, n + 1) for n in range(1, 40))
    assert F(999, 1000) < F(1000, 1001) and all(F(n, n + 1) > F(99, 100) for n in range(100, 300))
    # the bill that limps
    assert [str(v) for v in LIMP] == ['1/4', '1/2', '1/16', '1/8', '1/64', '1/32', '1/256', '1/128']
    assert [str(part(limp, n)) for n in range(1, 5)] == ['2', '1/8', '2', '1/8']
    assert [f'{root(limp, n):.3f}' for n in (1, 2, 3, 4, 9, 10)] == ['0.250', '0.707', '0.397', '0.595', '0.463', '0.536']
    assert abs(root(limp, 100) - .5) < .004 and all(sum(LIMP[:2 * m]) == 1 - F(1, 4 ** m) for m in range(1, 5))
    # the number e
    assert [f'{float(e_total(n)):.12f}' for n in (6, 8, 10, 14)] == ['2.716666666667', '2.718253968254', '2.718281525573', '2.718281828447']
    assert [f'{float(e_rest(n)):.2g}' for n in (6, 8, 10, 14)] == ['0.0016', '2.8e-05', '3e-07', '1.2e-11']
    assert all(0 < e - float(e_total(n)) <= float(e_rest(n)) for n in (4, 6, 8, 10))
    # answers
    assert [str(part(lambda n: F(n ** 3, 3 ** n), n)) for n in (1, 2)] == ['8/3', '9/8']
    assert day(11) == F(11, 2048) and part(day, 11) == F(6, 11) and day(11) / (1 - F(6, 11)) == F(121, 10240)
    assert 2 - sum(DAYS) == F(12, 1024) and round(121 / 10240, 4) == 0.0118 and round(12 / 1024, 4) == 0.0117
    print('ok')
