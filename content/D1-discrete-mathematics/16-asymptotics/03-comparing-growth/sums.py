"""The numbers of D1 16.3: the boats of the race, the factors of one more minute, and the kinds of growth."""
from fractions import Fraction as F
from math import factorial, log, log2, log10

NOON = 240  # minutes after the start at 8 o'clock
YEAR = 365.25 * 86400


def steady(n):
    return 240 * n


def square(n):
    return n * n


def doubler(n):
    """The metres of the boat that doubles its distance in each quarter of an hour."""
    return 2 ** (n / 15)


def snail(n):
    return log2(n)


def tired(n):
    """1 + 1/2 + ... + 1/n as a fraction."""
    return sum(F(1, k) for k in range(1, n + 1))


HOURS = [60 * h for h in range(7)]
KINDS = [('log₂ n', 7), ('n', 100), ('n log₂ n', 664), ('n²', 100**2), ('n³', 100**3), ('2ⁿ', 2**100), ('3ⁿ', 3**100), ('n!', factorial(100)), ('nⁿ', 100**100)]


def digits(v):
    return len(str(v))


def fall(n):
    """The factor by which n * n * n grows in the step from n to n + 1."""
    return ((n + 1) / n) ** 3


if __name__ == '__main__':
    assert [steady(n) for n in HOURS] == [0, 14400, 28800, 43200, 57600, 72000, 86400]
    assert [square(n) for n in HOURS] == [0, 3600, 14400, 32400, 57600, 90000, 129600]
    assert [doubler(n) for n in HOURS] == [1, 16, 256, 4096, 65536, 1048576, 16777216]
    first = [min(n for n in range(1, 400) if doubler(n) > f(n)) for f in (steady, lambda n: max(steady(n), square(n)))]
    assert first == [237, 237] and all(steady(n) > max(square(n), doubler(n)) for n in range(1, 237))
    assert doubler(435) == 2**29 == 536870912 > 384_400_000 and 435 == 7 * 60 + 15 and doubler(420) == 2**28 < 384_400_000
    assert 7.9 < snail(240) < 7.91 and snail(256) == 8 and round(snail(360), 1) == 8.5
    assert round(float(tired(240)), 2) == 6.06 and tired(4) == F(25, 12)
    # one more minute
    assert [n**3 for n in (2, 9, 10)] == [8, 729, 1000] and [2**n for n in (2, 9, 10)] == [4, 512, 1024]
    assert all((2**n < n**3) == (2 <= n <= 9) for n in range(1, 300)) and round(fall(10), 3) == 1.331 and fall(3) > 2 > fall(4)
    assert fall(10) < 4 / 3 and all(fall(n) > fall(n + 1) for n in range(1, 200)) and 2 / (4 / 3) == 1.5
    assert min(n for n in range(2, 200) if 2**n > n**10) == 59 and all(2**n > n**10 for n in range(59, 400)) and 2**58 < 58**10
    # the ladder at n = 100
    assert [digits(v) for _, v in KINDS] == [1, 3, 3, 5, 7, 31, 48, 158, 201]
    assert round(100 * log2(100)) == 664 and round(log2(100)) == 7
    # one billion steps in a second
    assert round(10**12 / 1e9 / 60) == 17 and round(10**18 / 1e9 / YEAR) == 32 and 3.9e13 < 2**100 / 1e9 / YEAR < 4.1e13
    assert round(1000 * log2(1000)) == 9966 and round(10**6 * log2(10**6) / 1e6) == 20 and round(10 * log2(10)) == 33
    assert 2**10 == 1024
    # logarithms with another base
    assert round(log2(10), 2) == 3.32 and all(abs(log2(n) / log10(n) - log2(10)) < 1e-9 for n in range(2, 99))
    # the tired boat
    for k in range(0, 12):
        assert 1 + F(k, 2) <= tired(2**k) and tired(2**(k + 1) - 1) <= k + 1
    assert F(1, 3) + F(1, 4) == F(7, 12) > F(1, 2) and all(log(n + 1) <= tired(n) <= 1 + log(n) for n in range(1, 400))
    assert tired(1000) > 1 + F(9, 2) and round(float(tired(1000)), 2) == 7.49
    assert all(tired(n) < snail(n) for n in range(5, 400)) and tired(4) > snail(4)  # the prize goes to Tired
    assert [2**m for m in (3, 4, 8, 20)] == [8, 16, 256, 1048576] and 20**3 == 8000
    assert round(float(sum(F(1, k) for k in range(5, 9))), 3) == .635 and 3 <= tired(16) <= 5 and fall(1) == 8
    assert all(snail(n) / 2 <= tired(n) <= snail(n) + 1 for n in range(1, 2000))
    assert 1000 / 100001 < .01 <= 1000 / 100000
    # factorials
    for n in range(2, 200):
        assert (F(n, 2)) ** (n // 2 + n % 2) <= factorial(n) <= n**n and F(factorial(n), n**n) <= F(1, n)
    assert all(n / 2 * log2(n / 2) <= log2(factorial(n)) <= n * log2(n) for n in range(2, 150))
    assert 1.5**100 > 10**17
    print('16.3: all sums agree')
