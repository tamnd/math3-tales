"""The numbers of tale 9.2: the product of an album plus one, and the stamps that a letter to that house would need."""
from itertools import combinations
from math import factorial, prod


def recipe(n):
    """The primes whose product is n, in order, each as often as it occurs."""
    out, p = [], 2
    while p * p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out + [n] * (n > 1)


def is_prime(n):
    return n >= 2 and recipe(n) == [n]


def house(album):
    """The number of the house in the letter: the product of all stamps of the album, plus one."""
    return prod(album) + 1


PRIMES = [n for n in range(98) if is_prime(n)]
SMALL = [[2, 3], [2, 3, 5], [2, 3, 5, 7], [2, 3, 5, 7, 11]]

if __name__ == '__main__':
    assert recipe(12) == [2, 2, 3] and recipe(35) == [5, 7] and recipe(1) == []
    assert [30 % p for p in (2, 3, 5)] == [0, 0, 0] and [31 % p for p in (2, 3, 5)] == [1, 1, 1]
    assert [house(a) for a in SMALL] == [7, 31, 211, 2311] and all(is_prime(house(a)) for a in SMALL)
    assert house([2, 3, 5, 7, 11, 13]) == 30031 == 59 * 509 and recipe(30031) == [59, 509]
    assert [p for p in PRIMES if 13 < p <= 59] == [17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59]  # the eleventh trial
    assert 19 * 19 < 509 < 23 * 23
    assert house([2, 7]) == 15 and recipe(15) == [3, 5]
    assert len(PRIMES) == 25 and len(str(prod(PRIMES))) == 37 and len(str(house(PRIMES))) == 37
    for k in range(5):  # each album of at most four of the first twelve primes, also the empty one
        for album in combinations(PRIMES[:12], k):
            n = house(album)
            assert all(n % p == 1 for p in album) and n >= 2 and recipe(n) and not set(recipe(n)) & set(album)
    assert house([2, 3, 7]) == 43 and house([3, 5]) == 16 and house([]) == 2 and house([2, 3, 7, 43]) == 1807 == 13 * 139
    assert is_prime(139) and house([2, 3, 5, 31]) == 931 and recipe(931) == [7, 7, 19]
    assert [recipe(factorial(5) + k)[0] for k in (2, 3, 4, 5)] == [2, 3, 2, 5] and factorial(5) == 120
    print('ok')
