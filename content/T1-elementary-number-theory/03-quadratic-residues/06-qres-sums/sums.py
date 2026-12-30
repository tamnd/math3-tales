"""The numbers of T1 3.6: the row of the hall of 101 beside a coin, two callers together, the first silent gate and the jumps."""
from math import isqrt, log
from random import Random


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))


def sign(a, p):
    """The Legendre symbol: 1 for an open gate, -1 for a shut one, 0 for a multiple of p."""
    return 0 if a % p == 0 else 1 if pow(a, (p-1)//2, p) == 1 else -1


def silent(p):
    """The first gate of the hall of p that stays shut."""
    return next(a for a in range(2, p) if sign(a, p) < 0)


def circle(a, p):
    return [(x, y) for x in range(p) for y in range(p) if (x*x+y*y-a) % p == 0]


def longest(row):
    best = run = 0
    for v in row:
        run = run+1 if v else 0
        best = max(best, run)
    return best


def pairs(row):
    return sum(a and b for a, b in zip(row, row[1:], strict=False))


ROW = [sign(a, 101) == 1 for a in range(1, 101)]
_r = Random(7)
COIN = [_r.random() < .5 for _ in range(100)]


if __name__ == '__main__':
    print('coin', sum(COIN), pairs(COIN), longest(COIN))
    assert sum(ROW) == 50 and pairs(ROW) == 24 == (101-4-1)//4 and longest(ROW) == 7 and all(ROW[18:25]) and not ROW[17] and not ROW[25]
    assert [i+1 for i in range(94) if all(ROW[i:i+7])] == [19, 76]
    signs = [sign(a, 101) for a in range(102)]
    assert [sum(signs[1:101]), sum(signs[1:100]), sum(signs[2:101]), sum(sign(a*(a+1), 101) for a in range(1, 100))] == [0, -1, -1, -1]
    assert sum((1+signs[a])*(1+signs[a+1]) for a in range(1, 100)) == 99-1-1-1 == 96 == 4*24 and all(4*a*(a+1) == (2*a+1)**2-1 for a in range(101))
    assert pairs([_r.random() < .5 for _ in range(100)]) == 39
    assert len(str(isqrt(10**99*5))) == 50 and int(99.5*.152)+1 == 16 and round(log(10), 1) == 2.3
    small = [p for p in range(3, 1000) if is_prime(p)]
    assert all(pairs([sign(a, p) == 1 for a in range(1, p)]) == (p-4-sign(-1, p))//4 for p in small[:60])
    assert [x*x % 7 for x in range(7)] == [0, 1, 4, 2, 2, 4, 1]
    assert circle(1, 7) == [(0, 1), (0, 6), (1, 0), (2, 2), (2, 5), (5, 2), (5, 5), (6, 0)] and len(circle(1, 13)) == 12 and len(circle(3, 11)) == 12
    assert all(len(circle(a, p)) == p-sign(-1, p) for p in small[:15] for a in range(1, p))
    assert all(sum(sign(x*x+a, p) for x in range(p)) == -1 for p in small[:15] for a in range(1, p))
    assert [u*v % 7 for u, v in ((1, 1), (2, 4), (3, 5), (4, 2), (5, 3), (6, 6))] == [1]*6
    assert [(x, y) for x in range(7) for y in range(7) if (y*y-x*x) % 7 == 1] == [(0, 1), (0, 6), (1, 3), (1, 4), (6, 3), (6, 4)]
    assert [sign(x*x+1, 7) for x in range(7)] == [1, 1, -1, -1, -1, -1, 1]
    assert [(p, silent(p)) for p in (3, 7, 11, 23, 41, 71, 101, 311, 479)] == [
        (3, 2), (7, 3), (11, 2), (23, 5), (41, 3), (71, 7), (101, 2), (311, 11), (479, 13)]
    first = {}
    for p in range(3, 32000):
        if is_prime(p):
            n = silent(p)
            assert is_prime(n) and (n-1)*n < p and n-1 < p**.5
            first.setdefault(n, p)
    print(first)
    assert [first[q] for q in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31)] == [3, 7, 23, 71, 311, 479, 1559, 5711, 10559, 18191, 31391]
    assert max(silent(p) for p in small) == 13 and max(silent(p) for p in small if p < 200) == 7 and is_prime(1009) and silent(1009) == 11
    assert [silent(p) for p in small if silent(p) == 13] == [13]
    assert 31*30 == 930 < 1009 < 37*36 and 5*5 == 23+2 and 4*5 == 20 < 23
    assert all((silent(p) == 2) == (p % 8 in (3, 5)) for p in small)
    print(2*log(10**100)**2, sum(silent(p) == 2 for p in small)/len(small))
    print('ok')
