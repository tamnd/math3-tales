"""The numbers of T1 11.1: what a sum, a product, a power and a search for divisors cost, counted in small steps."""
from math import ceil, isqrt, log2

DOOR = 2021027
ROOT = isqrt(DOOR)
ODD = len(range(3, ROOT + 1, 2))          # the odd numbers that Oliver must try for the door
EVENING = 3600                            # steps in one evening: three hours, three seconds for each step


def product(k):
    """Small steps for one product modulo a number with k digits: k * k tiles, and as many again for the remainder."""
    return 2 * k * k


def ladder(a, e, n):
    """The squares a, a^2, a^4, ... modulo n, the used exponents, the remainder of a^e and the number of products."""
    rungs, used, r, count, x, k = [], [], 1, 0, a % n, 1
    while k <= e:
        rungs.append((k, x))
        if e & k:
            count += bool(used)
            r = r * x % n
            used.append(k)
        k, x = 2 * k, x * x % n
    return rungs, used, r, count + len(rungs) - 1


def binary(d):
    """The most binary digits that a number with d decimal digits can have."""
    return ceil(d * log2(10))


def power_steps(d):
    return 2 * binary(d) * product(d)


RUNGS, USED, LAST, PRODUCTS = ladder(3, 13, 101)
DOOR_PRODUCTS = ladder(2, DOOR - 1, DOOR)[3]
DOOR_STEPS = DOOR_PRODUCTS * product(7)
TRIAL_STEPS = ODD * 16
YEAR = 365.25 * 24 * 3600
SPEED = 10**9
LENGTHS = (20, 30, 40, 50, 600)


def trials(d):
    """The odd numbers below the square root of 10^d, for an even d."""
    return 10**(d // 2) // 2


if __name__ == '__main__':
    assert ROOT == 1421 and ROOT**2 < DOOR < (ROOT + 1)**2 and ODD == 710
    assert product(7) == 98 and 7 * 7 == 49 and 14 * 14 == 196
    assert RUNGS == [(1, 3), (2, 9), (4, 81), (8, 97)] and USED == [1, 4, 8] and LAST == 38 and PRODUCTS == 5
    assert 3**13 == 1594323 and 3**13 % 101 == 38 and 97 * 81 == 7857 and 7857 % 101 == 80 and 80 * 3 == 240 and 240 % 101 == 38
    assert 81 * 81 == 6561 and 6561 % 101 == 97 and 13 == 8 + 4 + 1
    assert 2**20 < DOOR - 1 < 2**21 and bin(DOOR - 1).count('1') == 12 and DOOR_PRODUCTS == 31 and DOOR_STEPS == 3038 < EVENING
    assert TRIAL_STEPS == 11360 and 3 < TRIAL_STEPS / EVENING < 3.2
    # a division of the door by a divisor with k digits costs at most (digits of the quotient) * k tiles
    assert max(len(str(DOOR // d)) * len(str(d)) for d in range(3, ROOT + 1, 2)) == 16
    assert {len(str(DOOR // d)) for d in range(1001, ROOT + 1, 2)} == {4} and max(len(str(DOOR // d)) * len(str(d)) for d in range(3, 1000)) <= 16
    assert 48 * 98 == 4704 and 2**23 < 10**7 - 2 < 2**24
    assert (binary(7), binary(14)) == (24, 47) and power_steps(7) == 4704 and power_steps(14) == 36848
    assert round(power_steps(14) / power_steps(7), 1) == 7.8
    assert len(range(3, isqrt(10**7 - 1) + 1, 2)) == 1580 and trials(14) == 5000000 and round(trials(14) / 1580) == 3165
    # Oliver: 30 digits, one division in three seconds
    assert trials(30) == 5 * 10**14 and 47.5e6 < 3 * trials(30) / YEAR < 47.6e6
    # the machine with a thousand million steps in a second
    assert trials(20) / SPEED == 5 and 5.7 < trials(30) / SPEED / 86400 < 5.8
    assert 1580 < trials(40) / SPEED / YEAR < 1590 and 158e6 < trials(50) / SPEED / YEAR < 159e6
    assert [round(power_steps(d) / SPEED, 4) for d in LENGTHS] == [0.0001, 0.0004, 0.0009, 0.0017, 2.8714]
    assert 2 * binary(600) == 3988
    assert len(str(trials(600) // SPEED // 31557600)) == 284
    # a machine that is 1000 times as fast gains 6 digits in the search and 10 times the digits in the power
    assert trials(36) == 1000 * trials(30) and 990 < power_steps(600) / power_steps(60) <= 1010
    assert [ladder(3, e, 101)[3] for e in (16, 15)] == [4, 6]
    assert trials(42) == 10**6 * trials(30) and trials(34) == 100 * trials(30)
    # Karatsuba: 23 * 14
    assert 2 * 1 == 2 and 3 * 4 == 12 and (2 + 3) * (1 + 4) - 2 - 12 == 11 == 2 * 4 + 3 * 1 and 200 + 110 + 12 == 322 == 23 * 14
    assert (4**10, 3**10) == (1048576, 59049) and round(log2(3), 3) == 1.585 and 2**10 == 1024
    for n in range(2, 3000):              # a composite number has a divisor that is not above its square root
        composite = any(n % d == 0 for d in range(2, n))
        assert composite == any(n % d == 0 for d in range(2, isqrt(n) + 1))
    print('T1 11.1: all numbers are right')
