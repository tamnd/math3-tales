"""The numbers of T1 2.4: the dials from 2 to 20, one foot on each dial, the two towers, and dancer 7 on twenty-five."""
import runpy
from math import comb, gcd, lcm
from pathlib import Path

HERE = Path(__file__).parent
ONE = runpy.run_path(str(HERE.with_name('01-ord-order') / 'sums.py'))
TWO = runpy.run_path(str(HERE.with_name('02-ord-counting') / 'sums.py'))
order, units, way, phi, prime = ONE['order'], ONE['units'], ONE['way'], TWO['phi'], TWO['prime']


def longest(n):
    return max(order(a, n) for a in units(n))


LONGEST = {n: longest(n) for n in range(2, 21)}
TURNS = [n for n in LONGEST if LONGEST[n] == phi(n)]


def named(n):
    """Is n one of 2, 4, p^k and 2p^k with an odd prime p?"""
    if n in (2, 4):
        return True
    m = n // 2 if n % 2 == 0 else n
    p = next((q for q in range(2, m + 1) if m % q == 0), 2)
    while m % p == 0:
        m //= p
    return m == 1 and p > 2


if __name__ == '__main__':
    assert TURNS == [2, 3, 4, 5, 6, 7, 9, 10, 11, 13, 14, 17, 18, 19]
    assert [n for n in LONGEST if n not in TURNS] == [8, 12, 15, 16, 20]
    assert all((longest(n) == phi(n)) == named(n) for n in range(2, 200))
    assert units(8) == [1, 3, 5, 7] and way(3, 8) == [1, 3] and LONGEST[8] == 2
    assert way(2, 3) == [1, 2] and way(2, 5) == [1, 2, 4, 3] and way(2, 15) == [1, 2, 4, 8]
    for n, a, b, late, need in ((12, 3, 4, 2, 4), (15, 3, 5, 4, 8), (20, 4, 5, 4, 8), (18, 2, 9, 6, 6)):
        assert a * b == n and lcm(phi(a), phi(b)) == late == LONGEST[n] and phi(n) == need
    assert all(phi(m) % 2 == 0 for m in range(3, 300)) and phi(2) == 1
    for a in range(3, 40):
        for b in range(3, 40):
            if gcd(a, b) == 1:
                assert longest(a * b) <= lcm(phi(a), phi(b)) <= phi(a * b) // 2
    assert 2 ** 2 == 1 + 3 and 2 ** 6 == 1 + 9 * 7 and 2 ** 18 == 262144 == 1 + 27 * 9709 and 9709 % 3
    assert [order(2, 3 ** k) for k in (1, 2, 3, 4)] == [2, 6, 18, 54] == [phi(3 ** k) for k in (1, 2, 3, 4)]
    assert all((1 + 3 * u) ** 3 == 1 + 9 * u + 27 * u * u + 27 * u ** 3 for u in range(20))
    assert 4 ** 3 == 64 and 7 ** 3 == 343 == 1 + 9 * 38 and 38 % 3 and phi(9) == 6 and phi(27) == 18
    assert all(1 + 25 * u + 250 * u ** 2 + 1250 * u ** 3 + 3125 * u ** 4 + 3125 * u ** 5 == (1 + 5 * u) ** 5 for u in range(20))
    assert 250 % 125 == 1250 % 125 == 3125 % 125 == 0
    assert [sum(n % d == 0 for d in range(1, n + 1)) for n in (18, 12, 8)] == [6, 6, 4]
    assert all((n - a) * (n - b) % n == 1 and a != n - a for n in range(3, 60) for a in units(n) for b in units(n) if a * b % n == 1)
    assert all((pow(g + p, p - 1, p * p) - pow(g, p - 1, p * p) - (p - 1) * g ** (p - 2) * p) % (p * p) == 0 for p in (3, 5, 7, 11) for g in range(1, p))
    assert all((1 + 2 * u) ** 2 == 1 + 4 * u * (u + 1) and u * (u + 1) % 2 == 0 for u in range(50))
    assert all(comb(p, i) % p == 0 for p in (3, 5, 7, 11, 13) for i in range(1, p)) and [comb(5, i) for i in range(1, 5)] == [5, 10, 10, 5]
    assert [longest(2 ** k) for k in range(1, 8)] == [1, 2, 2, 4, 8, 16, 32] and [phi(2 ** k) for k in range(1, 8)] == [1, 2, 4, 8, 16, 32, 64]
    assert way(5, 16) == [1, 5, 9, 13] and [16 - x for x in way(5, 16)] == [15, 11, 7, 3]
    for k in range(3, 11):
        five = way(5, 2 ** k)
        assert len(five) == 2 ** (k - 2) and sorted(five + [2 ** k - x for x in five]) == units(2 ** k)
    assert way(7, 5) == [1, 2, 4, 3] and 7 ** 4 == 2401 == 96 * 25 + 1 and way(7, 25) == [1, 7, 24, 18] and phi(25) == 20
    assert 12 ** 4 == 20736 == 829 * 25 + 11 and all(order(12, 5 ** k) == phi(5 ** k) for k in (1, 2, 3, 4, 5))
    for p in filter(prime, range(3, 40)):
        for g in range(2, p):
            if order(g, p) == p - 1:
                h = g if pow(g, p - 1, p * p) != 1 else g + p
                assert pow(h, p - 1, p * p) != 1 and order(h, p * p) == phi(p * p)
    assert order(2, 9) == 6 and order(11, 18) == 6 == phi(18) and gcd(2, 18) == 2
    assert pow(10, 486, 487 ** 2) == 1 and order(10, 487) == 486
    assert [n for n in (25, 28, 50, 54, 100) if named(n)] == [25, 50, 54]
    assert pow(65539, 1 << 29, 1 << 31) == 1 != pow(65539, 1 << 28, 1 << 31)
    assert all(8 * (u * (u + 1) // 2) + 1 == (2 * u + 1) ** 2 for u in range(50)) and lcm(phi(5), phi(7)) == 12 and phi(35) == 24
    assert [5 * x % 16 for x in (1, 5, 9, 13)] == [5, 9, 13, 1] and -7 % 16 == 9
    print('ok')
