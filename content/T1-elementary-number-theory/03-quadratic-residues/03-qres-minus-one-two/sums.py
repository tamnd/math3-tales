"""The numbers of T1 3.3: the last gate, the half factorial, the lemma of Gauss for 2, the rule modulo 8 and the prime 23."""
from math import factorial, prod

ROUND23 = [pow(2, k, 23) for k in range(12)]


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5)+1))


def opens(a, p):
    return pow(a, (p-1)//2, p) == 1


def upper(p, a=2):
    """The multiples a, 2a, ... of the lower half that leave a remainder above p/2."""
    return [k*a % p for k in range(1, (p+1)//2) if k*a % p > p/2]


PRIMES = [p for p in range(3, 500) if is_prime(p)]

if __name__ == '__main__':
    small = [p for p in PRIMES if p < 32]
    assert [p for p in small if opens(-1, p)] == [5, 13, 17, 29] and [p for p in small if opens(2, p)] == [7, 17, 23, 31]
    assert [(p, x) for p in (5, 13, 17, 29) for x in range(1, p) if x*x % p == p-1] == [(5, 2), (5, 3), (13, 5), (13, 8), (17, 4), (17, 13), (29, 12), (29, 17)]
    for p in PRIMES:
        h = (p-1)//2
        assert opens(-1, p) == (p % 4 == 1) and opens(2, p) == (p % 8 in (1, 7)) and opens(-2, p) == (p % 8 in (1, 3))
        assert factorial(p-1) % p == p-1
        if p % 4 == 1:
            assert factorial(h)**2 % p == p-1
        for a in range(1, min(p, 30)):
            assert opens(a, p) == (len(upper(p, a)) % 2 == 0)
            assert sorted(min(k*a % p, p-k*a % p) for k in range(1, h+1)) == list(range(1, h+1))
        assert len(upper(p)) == h-p//4
    assert factorial(6) == 720 == 55*13+5 and 5*5 == 26-1
    assert prod(range(7, 13)) % 13 == 720 % 13
    assert sorted(2*k % 13 for k in range(1, 13)) == list(range(1, 13)) and 2*7 % 13 == 1 and [k for k in range(4, 13, 4)] == [4, 8, 12]
    assert all(len([k for k in range(1, p) if 4*k < p]) == (p-1)//2-len(upper(p)) for p in PRIMES)
    assert 16901 % 5 == 1 == 16901 % 13
    assert upper(13) == [8, 10, 12] and [13-x for x in upper(13)] == [5, 3, 1]
    assert upper(3) == [2] and upper(5) == [4] and upper(7) == [4, 6] and upper(17) == [10, 12, 14, 16]
    assert upper(11) == [6, 8, 10] and upper(19) == [10, 12, 14, 16, 18]
    assert all((p+8-1)//2-(p+8)//4 == (p-1)//2-p//4+2 for p in range(3, 999, 2))
    assert (2*5)**2+1 == 101 and is_prime(101) and (2*5*13)**2+1 == 16901 and is_prime(16901) and 101 % 4 == 1 == 16901 % 4
    assert 2**11-1 == 2047 == 23*89 and 23 % 8 == 7 and ROUND23 == [1, 2, 4, 8, 16, 9, 18, 13, 3, 6, 12, 1]
    assert 47 % 8 == 7 and (2**23-1) % 47 == 0 and is_prime(47)
    assert 3*3 == 7+2 and 6*6 == 2*17+2 and 1 == -2 % 3 and 3*3 == 9 == 11-2
    assert 61 % 4 == 1 and 61 % 8 == 5 and 73 % 8 == 1 and 71 % 8 == 7 and 71 % 4 == 3
    assert 21 % 4 == 1 and not any(x*x % 21 == 20 for x in range(21)) and 15 % 8 == 7 and not any(x*x % 15 == 2 for x in range(15))
    assert upper(7, 3) == [6] and [k*3 % 7 for k in (1, 2, 3)] == [3, 6, 2] and not opens(3, 7)
    print('ok')
