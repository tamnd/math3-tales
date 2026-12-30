"""The numbers of T1 3.1: the echoes in the hall of 13, the pairs of callers, the hall of 15 and the products of gates."""
from math import gcd

HALL = 13
ECHO = {x: x*x % HALL for x in range(1, HALL)}
OPEN = sorted(set(ECHO.values()))
SHUT = [a for a in range(1, HALL) if a not in OPEN]
TWICE = {a: 2*a % HALL for a in range(1, HALL)}
ROUND = [pow(2, k, HALL) for k in range(12)]
UNITS15 = [x for x in range(1, 15) if gcd(x, 15) == 1]
OPEN15 = sorted({x*x % 15 for x in UNITS15})


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5)+1))


def gates(p):
    """The numbers of the open gates in the hall of p."""
    return sorted({x*x % p for x in range(1, p)} - {0})


if __name__ == '__main__':
    assert list(ECHO.values()) == [1, 4, 9, 3, 12, 10, 10, 12, 3, 9, 4, 1]
    assert OPEN == [1, 3, 4, 9, 10, 12] and SHUT == [2, 5, 6, 7, 8, 11]
    assert 8*8-5*5 == 39 == 3*13 == (8-5)*(8+5)
    for p in filter(is_prime, range(3, 200)):
        half = (p-1)//2
        assert len(gates(p)) == half
        assert gates(p) == sorted(x*x % p for x in range(1, half+1))
        assert all([y for y in range(1, p) if y*y % p == x*x % p] == sorted({x, p-x}) for x in range(1, p))
        r = set(gates(p))
        for a in range(1, p):
            for b in range(1, p):
                assert (a*b % p in r) == ((a in r) == (b in r))
    assert UNITS15 == [1, 2, 4, 7, 8, 11, 13, 14] and OPEN15 == [1, 4]
    assert [x for x in range(1, 15) if x*x % 15 == 4] == [2, 7, 8, 13] and [x for x in range(1, 15) if x*x % 15 == 1] == [1, 4, 11, 14]
    assert {x: x*x % 15 for x in range(1, 15) if x not in UNITS15} == {3: 9, 5: 10, 6: 6, 9: 6, 10: 10, 12: 9}
    assert (7-2)*(7+2) == 45 == 3*15 and 2*7 == 14 and 14 not in OPEN15
    assert 4*4 % 13 == 3 and 2*2 == 4 and 8*8 % 13 == 12 == 3*4 and 4*10 % 13 == 1
    assert [TWICE[a] for a in OPEN] == [2, 6, 8, 5, 7, 11] and sorted(TWICE[a] for a in OPEN) == SHUT
    assert [TWICE[a] for a in SHUT] == [4, 10, 12, 1, 3, 9] and sorted(TWICE[a] for a in SHUT) == OPEN
    assert ROUND == [1, 2, 4, 8, 3, 6, 12, 11, 9, 5, 10, 7] and pow(2, 12, 13) == 1
    assert all((a in OPEN) == (k % 2 == 0) for k, a in enumerate(ROUND))
    assert gates(7) == [1, 2, 4] and gates(17) == [1, 2, 4, 8, 9, 13, 15, 16] and gates(5) == [1, 4] and gates(3) == [1]
    assert 6*6 % 17 == 2 == 11*11 % 17 and 7 in SHUT and 5 in SHUT
    assert [n*n % 7 for n in range(7)] == [0, 1, 4, 2, 2, 4, 1]
    print('ok')
