"""The numbers of F1 3.6: the values of n*n + n + 41, the four numbers at the door, the primes below 41, and the broken claims."""
from fractions import Fraction


def prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5)+1))


def value(n):
    return n*n+n+41


SMALL = [p for p in range(2, 41) if prime(p)]
AT_DOOR = [(n, n % 2 == 1, prime(n)) for n in (7, 4, 2, 9)]


if __name__ == '__main__':
    assert [value(n) for n in (0, 1, 2, 3, 10, 20, 39, 40, 41, 42)] == [41, 43, 47, 53, 151, 461, 1601, 1681, 1763, 1847]
    assert all(prime(value(n)) for n in range(40)) and not prime(value(40)) and not prime(value(41)) and prime(value(42))
    assert value(40) == 40*41+41 == 41*41 and value(41) == 41*43
    assert AT_DOOR == [(7, True, True), (4, False, False), (2, False, True), (9, True, False)]
    # no prime below 41 divides a value: 197 remainders
    assert SMALL == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37] and sum(SMALL) == 197
    assert all(value(r) % p for p in SMALL for r in range(p))
    assert [value(r) % 3 for r in range(3)] == [2, 1, 2] and 41 % 3 == 2
    assert all(value(n) < 41*41 for n in range(40))
    assert 4*5 % 3 == 2 and value(4) == 61 and 61 % 3 == 1 and value(43) == 1933 and prime(1933)
    # the broken claims
    half = Fraction(1, 2)
    assert half*half == Fraction(1, 4) < half
    assert 2*0 == 0 and 5+(-3) == 2 and 2*3 % 2 == 0 and 3**2+4**2 == 5**2 and 3+4 == 7
    # think about it
    assert not prime(2**11-1) and 2047 == 23*89 and [2**p-1 for p in (2, 3, 5, 7)] == [3, 7, 31, 127] and all(prime(2**p-1) for p in (2, 3, 5, 7))
    assert Fraction(1, -2) < 1 and -2 < 1 and 4*9 == 36 and 36 % 12 == 0
    assert 4 % 4 == 0 and 6 % 4 and 2*6 % 4 == 0 and 2 % 4
    assert 2**32+1 == 4294967297 == 641*6700417 and all(prime(2**n+1) for n in (1, 2, 4, 8, 16))
    print('ok')
