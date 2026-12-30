"""The numbers of T1 3.2: half of the round of Fermat, the criterion of Euler, the squarings in the hall of 101 and the hall of 15."""
from math import gcd

HALF11 = {a: pow(a, 5, 11) for a in range(1, 11)}


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5)+1))


def symbol(a, p):
    """The Legendre symbol, by counting the callers."""
    return 0 if a % p == 0 else 1 if any(x*x % p == a % p for x in range(1, p)) else -1


def chain(a, p):
    """a, a squared, a to the power 4 and so on, up to the last power that (p-1)/2 needs, and the exponents that are used."""
    h, e, y, row = (p-1)//2, 1, a % p, []
    while e <= h:
        row.append((e, y, bool(h & e)))
        e, y = 2*e, y*y % p
    return row


CHAIN = chain(5, 101)

if __name__ == '__main__':
    assert list(HALF11.values()) == [1, 10, 1, 1, 1, 10, 10, 10, 1, 10]
    assert [a for a in range(1, 11) if symbol(a, 11) == 1] == [1, 3, 4, 5, 9]
    assert 3**5 == 243 == 22*11+1 and 2**5 == 32 == 2*11+10
    assert [pow(2, k, 11) for k in range(11)] == [1, 2, 4, 8, 5, 10, 9, 7, 3, 6, 1] and [pow(3, k, 11) for k in range(11)] == [1, 3, 9, 5, 4, 1, 3, 9, 5, 4, 1]
    for p in filter(is_prime, range(3, 120)):
        h = (p-1)//2
        s = {a: symbol(a, p) for a in range(p)}
        assert all(pow(a, h, p) == s[a] % p for a in range(p)) and sum(s.values()) == 0
        assert all(s[a*b % p] == s[a]*s[b] for a in range(p) for b in range(p))
        assert all(sum(x*x % p == a for x in range(p)) == 1+s[a] for a in range(p))
        assert [y for y in range(p) if y*y % p == 1] == [1, p-1]
    assert [(e, y) for e, y, _ in CHAIN] == [(1, 5), (2, 25), (4, 19), (8, 58), (16, 31), (32, 52)] and [e for e, _, u in CHAIN if u] == [2, 16, 32]
    assert 25*25 == 625 == 6*101+19 and 19*19 == 361 == 3*101+58 and 58*58 == 3364 == 33*101+31 and 31*31 == 961 == 9*101+52
    assert 50-32 == 18 and 18-16 == 2 and pow(2, 6, 13) == 12
    assert 52*31 == 1612 == 15*101+97 and 97*25 == 2425 == 24*101+1 and pow(5, 50, 101) == 1 and symbol(5, 101) == 1
    assert [x for x in range(101) if x*x % 101 == 5] == [45, 56] and 45*45 == 2025 == 20*101+5
    assert symbol(12, 13) == symbol(3, 13) == 1 and symbol(2, 13) == -1 and 3**6 == 729 == 56*13+1 and 4*4 == 13+3
    assert symbol(18, 11) == symbol(7, 11) == -1
    for p, by_calls, pencil in ((11, 2, 1), (101, 5, 2), (1000003, 18, bin(500001).count('1')-1)):
        h = (p-1)//2
        assert is_prime(p) and h.bit_length()-1 == by_calls and bin(h).count('1')-1 == pencil
    assert bin(500001).count('1')-1 == 7
    assert max((10**100-1)//2, 1).bit_length()-1 == 331 and -(-331//10) == 34
    assert 2**7 == 128 == 8*15+8 and not is_prime(15) and gcd(2, 15) == 1
    assert 341 == 11*31 and 170 == 17*10 and 2**10 == 1024 == 3*341+1 and pow(2, 170, 341) == 1
    assert 3*3 == 9 and pow(3, 8, 17) == 16 and 3**4 == 81 == 4*17+13 and 13*13 == 169 == 9*17+16 and symbol(3, 17) == -1
    assert [pow(a, 3, 7) for a in range(1, 7)] == [1, 1, 6, 1, 6, 6] and pow(6, 2, 7) == 1
    assert symbol(6, 19) == symbol(2, 19)*symbol(3, 19) == 1 and symbol(2, 19) == symbol(3, 19) == -1 and 5*5 == 19+6
    print('ok')
