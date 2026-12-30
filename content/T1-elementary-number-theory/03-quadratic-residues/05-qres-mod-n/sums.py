"""The numbers of T1 3.5: the four callers in the hall of 77, the powers of an odd prime, the powers of 2, the whole equation and the factor."""
from math import gcd

PAIRS = {(r, s): next(x for x in range(77) if x % 7 == r and x % 11 == s) for r in (1, 6) for s in (2, 9)}


def callers(a, n):
    return [x for x in range(n) if (x*x-a) % n == 0]


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5)+1))


def factors(n):
    """The prime powers of n as a list of (p, k)."""
    out, p = [], 2
    while n > 1:
        k = 0
        while n % p == 0:
            n, k = n//p, k+1
        if k:
            out.append((p, k))
        p += 1
    return out


def count(d, n):
    """The number of roots of d modulo n, for gcd(d, n) = 1, by the rules of the tale."""
    c = 1
    for p, k in factors(n):
        if p > 2:
            c *= 2 if pow(d, (p-1)//2, p) == 1 else 0
        elif k == 2:
            c *= 2 if d % 4 == 1 else 0
        elif k > 2:
            c *= 4 if d % 8 == 1 else 0
    return c


if __name__ == '__main__':
    assert callers(15, 77) == [13, 20, 57, 64] and 15 % 7 == 1 and 15 % 11 == 4
    assert PAIRS == {(1, 2): 57, (1, 9): 64, (6, 2): 13, (6, 9): 20}
    assert 13*13 == 169 == 2*77+15 and 57*57 == 3249 == 42*77+15
    assert 5 % 7 == 5 and callers(5, 7) == [] and callers(5, 11) == [4, 7] and callers(5, 77) == []
    assert callers(4, 15) == [2, 7, 8, 13] and callers(37, 77) == [24, 31, 46, 53]
    units = [a for a in range(77) if gcd(a, 77) == 1]
    assert len(units) == 60 and sum(bool(callers(a, 77)) for a in units) == 15
    opened = {a: callers(a, 77) for a in range(1, 77) if callers(a, 77)}
    assert sorted(map(len, opened.values())) == [2]*8+[4]*15 and sum(map(len, opened.values())) == 76 == 15*4+8*2 == 60+16
    assert callers(42, 77) == [14, 63] and 14 % 7 == 0 and 14 % 11 == 3 and callers(0, 7) == [0] and sum(gcd(x, 77) > 1 for x in range(1, 77)) == 16
    assert len({(x % 7, x % 11) for x in range(77)}) == 77
    for n in range(1, 200):
        assert all(len(callers(d, n)) == count(d, n) for d in range(n) if gcd(d, n) == 1)
    assert callers(4, 5) == [2, 3] and callers(24, 25) == [7, 18] and (2+5)**2 == 49 == 50-1
    assert [(2+5*t)**2 % 25 for t in range(5)] == [4, 24, 19, 14, 9] and callers(124, 125) == [57, 68] and 57 % 25 == 7
    assert 2*7*25 == 350 and 350 % 125 == 100 and len({(7+25*t)**2 % 125 for t in range(5)}) == 5 and (7+25*2)**2 % 125 == 124
    assert callers(1, 4) == [1, 3] and 5*5 % 8 == 1 and callers(5, 8) == [] and callers(1, 2) == [1]
    assert callers(5, 25) == [] and callers(0, 25) == [0, 5, 10, 15, 20]
    assert [x*x % 8 for x in (1, 3, 5, 7)] == [1, 1, 1, 1] and callers(1, 8) == [1, 3, 5, 7]
    assert callers(1, 4) == [1, 3] and callers(1, 16) == [1, 7, 9, 15] and callers(1, 32) == [1, 15, 17, 31]
    assert callers(17, 32) == [7, 9, 23, 25] and sorted({x*x % 32 for x in range(1, 32, 2)}) == [1, 9, 17, 25]
    assert len(callers(1, 120)) == 16 == 4*2*2
    assert [x for x in range(11) if (x*x+3*x+1) % 11 == 0] == [2, 6] and 3*3-4 == 5 and callers(5, 11) == [4, 7]
    assert 2*6 == 12 == 11+1 and all(4*a*(a*x*x+b*x+c) == (2*a*x+b)**2-(b*b-4*a*c)
                                    for a in range(1, 4) for b in range(4) for c in range(4) for x in range(-3, 4))
    assert 36+18+1 == 55 == 5*11 and 4+6+1 == 11 and (2*2+3) == 7 and (2*6+3) % 11 == 4
    assert [x for x in range(7) if (3*x*x+5*x+1) % 7 == 0] == [] and 25-12 == 13 and 13 % 7 == 6 and callers(6, 7) == []
    assert all(sum((a*x*x+b*x+c) % p == 0 for x in range(p)) == 1+(0 if (D := (b*b-4*a*c) % p) == 0 else 1 if pow(D, (p-1)//2, p) == 1 else -1)
               for p in (3, 5, 7, 11, 13) for a in range(1, p) for b in range(p) for c in range(p))
    assert 57-13 == 44 and gcd(44, 77) == 11 and 57+13 == 70 and gcd(70, 77) == 7 and 44*70 == 3080 == 40*77
    assert gcd(64-13, 77) == 1 and 64+13 == 77
    assert [x for x in range(7) if (x*x+x+1) % 7 == 0] == [2, 4] and callers(4, 7) == [2, 5]
    assert callers(1, 35) == [1, 6, 29, 34] and gcd(6-1, 35) == 5 and callers(1, 21) == [1, 8, 13, 20]
    assert callers(2, 49) == [10, 39] and 3*3 == 9 and (3+7)**2 == 100 == 2*49+2
    print('ok')
