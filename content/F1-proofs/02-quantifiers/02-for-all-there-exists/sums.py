"""The bells, the cat flaps, the forty primes and the doors without colour of F1 tale 2.2."""
from fractions import Fraction as F

DOORS = list(range(1, 13))
FLAPS = [3, 7, 9, 10]
BLUE = [3, 9]
YELLOW = []
TEA = 40                                                   # minutes at one door
START = 10 * 60


def clock(k):
    """The time at which bell k rings. Bell 13 would be the end of the last visit."""
    m = START + (k - 1) * TEA
    return f'{m // 60}:{m % 60:02d}'


def euler(n):
    return n * n + n + 41


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n ** 0.5) + 1))


if __name__ == '__main__':
    assert 12 * TEA == 480 == 8 * 60 and clock(13) == '18:00'
    assert [clock(k) for k in (1, 2, 11, 12)] == ['10:00', '10:40', '16:40', '17:20']
    # forty primes in a row, and then not one
    assert [euler(n) for n in (0, 1, 2, 3, 39, 40)] == [41, 43, 47, 53, 1601, 1681]
    assert all(prime(euler(n)) for n in range(40)) and not prime(euler(40)) and 41 * 41 == 1681 == 40 * 41 + 41
    # the square is not smaller than the number: tested here, proved in the tale
    assert all(n * n >= n for n in range(2000)) and F(1, 2) ** 2 == F(1, 4) < F(1, 2)
    # "if" goes with "for all", "and" goes with "there is"
    assert all(d not in BLUE or d in FLAPS for d in DOORS) and not all(d in BLUE and d in FLAPS for d in DOORS)
    assert all(d not in YELLOW or d in FLAPS for d in DOORS) and all(d not in YELLOW or d not in FLAPS for d in DOORS)
    assert not any(d in YELLOW and d in FLAPS for d in DOORS) and any(d not in YELLOW or d in FLAPS for d in DOORS)
    # the questions
    assert all(n + 1 > n for n in range(100)) and not any(x * x == 2 for x in range(-9, 10))
    assert F(1, 2) ** 3 < F(1, 2) and [x for x in (1, 2, 3, 4) if x * x == x + 2] == [2]
    assert not all(d in FLAPS for d in DOORS) and any(d in FLAPS for d in DOORS)
    # History: the two factors of Cole
    assert 2 ** 67 - 1 == 147573952589676412927 == 193707721 * 761838257287
    print('ok')
