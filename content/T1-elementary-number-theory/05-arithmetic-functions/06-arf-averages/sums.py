"""The numbers of T1 5.6: stamps counted by pages and by divisors, the folded sheet, the mean and the logarithm."""
from math import isqrt, log

LIMIT = 100000


def sieve(limit):
    """How many divisors each number has: divisor d leaves one stamp on each of its multiples."""
    tau = [0] * (limit + 1)
    for d in range(1, limit + 1):
        for n in range(d, limit + 1, d):
            tau[n] += 1
    return tau


def columns(x):
    """All stamps up to page x, asked of the divisors one by one."""
    return sum(x // d for d in range(1, x + 1))


def folded(x):
    """The same count with the sheet folded: only the columns up to the root of x."""
    s = isqrt(x)
    return 2 * sum(x // d for d in range(1, s + 1)) - s * s


TAU = sieve(LIMIT)
PAGES = {x: folded(x) for x in (10, 100, 1000, 10000, 100000, 1000000)}

if __name__ == '__main__':
    assert TAU[1:18] == [1, 2, 2, 3, 2, 4, 2, 4, 3, 4, 2, 6, 2, 4, 4, 5, 2] and sum(TAU[1:18]) == 52
    assert [10 // d for d in range(1, 11)] == [10, 5, 3, 2, 2, 1, 1, 1, 1, 1] and sum(TAU[1:11]) == columns(10) == 27
    assert [100 // d for d in range(1, 11)] == [100, 50, 33, 25, 20, 16, 14, 12, 11, 10]
    assert sum(100 // d for d in range(1, 11)) == 291 and 2 * 291 - 100 == 482 == PAGES[100] == columns(100) and 500 - 482 == 18
    assert 2 * (10 + 5 + 3) - 9 == 27 and all(100 // d == 1 for d in range(51, 101)) and 100 // 50 == 2 and 11 * 11 == 121
    run = 0
    harmonic = 0
    for x in range(1, LIMIT + 1):
        run += TAU[x]
        harmonic += 1 / x
        assert log(x) < harmonic <= 1 + log(x) and x * log(x) - x < run <= x * log(x) + x and x * harmonic - x < run <= x * harmonic + 1e-6
        if x <= 3000:
            assert run == columns(x) == folded(x)
        if x in PAGES:
            assert run == PAGES[x]
    assert PAGES == {10: 27, 100: 482, 1000: 7069, 10000: 93668, 100000: 1166750, 1000000: 13970034}
    assert [max(TAU[1:x + 1]) for x in (10, 100, 1000, 10000, 100000)] == [4, 12, 32, 64, 128] and max(sieve(1000000)) == 240
    assert [round(PAGES[x] / x, 2) for x in PAGES] == [2.7, 4.82, 7.07, 9.37, 11.67, 13.97]
    assert [round(log(x), 2) for x in PAGES] == [2.3, 4.61, 6.91, 9.21, 11.51, 13.82] and round(log(2), 2) == .69
    assert round(sum(1 / d for d in range(1, 101)), 2) == 5.19
    assert PAGES[1000000] == 2 * sum(1000000 // d for d in range(1, 1001)) - 1000 ** 2 and 180 // 7 == 25
    assert columns(20) == 66 and 2 * (20 + 10 + 6 + 5) - 16 == 66 and round(log(1000) + log(1000), 2) == 13.82
    assert TAU[1:101].count(2) == 25 and [n for n in range(1, 101) if TAU[n] % 2] == [k * k for k in range(1, 11)]
