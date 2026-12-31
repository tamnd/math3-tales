"""The numbers of tale 9.3: 360 in two ways, products of primes that nearly meet, the even houses, and the divisors that one reads from the stamps."""
from collections import Counter
from math import gcd, prod


def recipe(n):
    """The primes whose product is n, in order, each as often as it occurs."""
    out, p = [], 2
    while p * p <= n:
        while n % p == 0:
            out.append(p)
            n //= p
        p += 1
    return out + [n] * (n > 1)


def all_recipes(n, least=2):
    """All lists of primes in rising order with the product n, found by trying each prime that goes into n."""
    if n == 1:
        return [[]]
    return [[p, *rest] for p in range(least, n + 1) if n % p == 0 and all(p % d for d in range(2, p)) for rest in all_recipes(n // p, p)]


def even_recipes(n, least=2):
    """The same in Even Street: only even houses, and a stamp is an even number that is no product of two even numbers."""
    if n == 1:
        return [[]]
    return [[p, *rest] for p in range(least, n + 1, 2) if p % 4 and n % p == 0 and (n == p or n // p % 2 == 0) for rest in even_recipes(n // p, p)]


def divisors(n):
    return [d for d in range(1, n + 1) if n % d == 0]


if __name__ == '__main__':
    assert recipe(360) == [2, 2, 2, 3, 3, 5] and 36 * 10 == 8 * 45 == 360 and recipe(12) == [2, 2, 3]
    assert all(len(all_recipes(n)) == 1 and all_recipes(n)[0] == recipe(n) for n in range(2, 1500))
    assert 19 * 29 == 551 and 2 * 5 * 5 * 11 == 550 and recipe(1001) == [7, 11, 13] and 17 * 59 == 1003
    assert even_recipes(60) == [[2, 30], [6, 10]] and even_recipes(20) == [[2, 10]] and all(len(even_recipes(n)) == 1 for n in range(2, 36, 2))
    assert len(even_recipes(36)) == 2 and even_recipes(36) == [[2, 18], [6, 6]]
    assert len(divisors(360)) == 24 == 4 * 3 * 2 and len(divisors(12)) == 6 == 3 * 2
    for n in range(1, 2000):
        assert len(divisors(n)) == prod(k + 1 for k in Counter(recipe(n)).values())
    a, b = Counter(recipe(360)), Counter(recipe(84))
    assert recipe(84) == [2, 2, 3, 7] and prod((a & b).elements()) == 12 == gcd(360, 84) and prod((a | b).elements()) == 2520 == 360 * 84 // 12
    assert recipe(2024) == [2, 2, 2, 11, 23] and len(divisors(2024)) == 16
    for n in range(1, 500):  # the square of a number has each prime an even number of times, and twice a square has the 2 an odd number of times
        assert all(k % 2 == 0 for k in Counter(recipe(n * n)).values()) and Counter(recipe(2 * n * n))[2] % 2 == 1
    assert gcd(24, 36) == 12 == 2 ** 2 * 3 and 24 * 36 // 12 == 72 == 2 ** 3 * 3 ** 2 and 4 * 9 == 36 and recipe(24) == [2, 2, 2, 3]
    print('ok')
