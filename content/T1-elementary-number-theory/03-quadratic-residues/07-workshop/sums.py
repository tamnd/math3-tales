"""The numbers of the workshop of T1 Chapter 3: the halls of the play, the beans on the strip, the three rows and the puzzles."""
from math import gcd, isqrt
from random import Random


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, isqrt(n)+1))


def callers(a, n):
    return [x for x in range(n) if (x*x-a) % n == 0]


def is_open(a, p):
    return bool(callers(a % p, p)) and a % p != 0


def most(n):
    """The largest number of callers of one gate, and the first gate that has them. The number 0 has no gate."""
    return max((len(callers(a, n)), -a) for a in range(1, n))


def beans(a, p=13):
    """The fields of the strip on which the first half of the multiples of a falls."""
    return [k*a % p for k in range(1, (p+1)//2)]


def row(p):
    return [is_open(a, p) for a in range(1, p)]


_r = Random(11)
COIN = [_r.random() < .5 for _ in range(28)]
RIDDLE = {'A': row(29), 'B': COIN, 'C': row(31)}

if __name__ == '__main__':
    assert callers(12, 13) == [5, 8] and sum(row(13)) == 6
    for n in range(5, 31):
        print(n, most(n), sum(bool(callers(a, n)) for a in range(1, n)), end='; ')
    print()
    print([n for n in range(5, 31) if most(n)[0] >= 4])
    assert [n for n in range(5, 31) if most(n)[0] >= 4] == [8, 12, 15, 16, 20, 21, 24, 27, 28, 30]
    assert callers(1, 24) == [1, 5, 7, 11, 13, 17, 19, 23] and most(24) == (8, -1) and callers(4, 15) == [2, 7, 8, 13]
    assert callers(9, 18) == [3, 9, 15] and most(18) == (3, -9) and callers(0, 9) == [0, 3, 6] and callers(1, 2) == [1]
    assert [n for n in range(5, 31) if most(n)[0] == 8] == [24]
    assert [(10+k) % 13 for k in range(1, 6)] == [11, 12, 0, 1, 2] and [len(v) for v in RIDDLE.values()] == [28, 28, 30]
    assert all(most(p)[0] == 2 for p in range(5, 31) if is_prime(p))
    assert {a: beans(a) for a in (2, 3, 4, 5)} == {2: [2, 4, 6, 8, 10, 12], 3: [3, 6, 9, 12, 2, 5], 4: [4, 8, 12, 3, 7, 11], 5: [5, 10, 2, 7, 12, 4]}
    for a in range(1, 13):
        b = beans(a)
        assert sorted(min(x, 13-x) for x in b) == [1, 2, 3, 4, 5, 6]
        assert is_open(a, 13) == (sum(x > 6 for x in b) % 2 == 0)
    assert {a: sum(x > 6 for x in beans(a)) for a in (2, 3, 4, 5)} == {2: 3, 3: 2, 4: 4, 5: 3}
    a, b, c = RIDDLE.values()
    print(''.join('|' if v else '.' for v in b), sum(b))
    assert a == a[::-1] and all(x != y for x, y in zip(c, c[::-1], strict=True))
    assert b != b[::-1] and any(x == y for x, y in zip(b, b[::-1], strict=True))
    # the puzzles
    assert callers(10, 13) == [6, 7]
    assert [pow(5, k, 17) for k in (2, 4, 8)] == [8, 13, 16] and not is_open(5, 17)
    assert 29 % 8 == 5 and is_open(-1, 29) and not is_open(2, 29) and not is_open(-2, 29) and callers(28, 29) == [12, 17]
    assert pow(3, 3, 11) == 5 and callers(3, 11) == [5, 6]
    assert len(callers(1, 105)) == 8 and 34*34 == 11*105+1 and gcd(33, 105) == 3 and gcd(35, 105) == 35
    assert [x for x in range(13) if (x*x+4*x+1) % 13 == 0] == [2, 7]
    assert [is_open(a, 29) for a in (2, 3, 6, 12, 18)] == [False, False, True, False, False]
    assert 10*9 == 90 < 97 < 11*10 and not is_open(5, 97) and all(is_open(a, 97) for a in (2, 3, 4))
    assert callers(9, 27) == [3, 6, 12, 15, 21, 24] and most(27) == (6, -9)
    assert next(p for p in range(5, 200) if is_prime(p) and all(is_open(a, p) for a in (-1, 2, 3))) == 73
    assert callers(2, 73) == [32, 41] and callers(3, 73) == [21, 52] and callers(72, 73) == [27, 46]
    assert 32*32 == 1024 == 14*73+2 and 21*21 == 441 == 6*73+3 and 27*27 == 729 == 10*73-1
    # the door
    assert 13*13 == 169 == 4*41+5 and 41 % 5 == 1
    assert [(is_open(q, p), is_open(p, q)) for p, q in ((41, 5), (13, 3), (13, 5), (7, 3), (11, 3))] == [
        (True, True), (True, True), (False, False), (False, True), (True, False)]
    print('ok')
