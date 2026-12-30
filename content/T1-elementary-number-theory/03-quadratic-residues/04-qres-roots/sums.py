"""The numbers of T1 3.4: the caller of gate 2 in the hall of 23, the dial of eight in the hall of 41 and the rounds of Tonelli and Shanks."""
from math import gcd

DIAL = [pow(38, k, 41) for k in range(8)]
SMALL = [pow(32, k, 41) for k in range(4)]


def is_prime(n):
    return n > 1 and all(n % d for d in range(2, int(n**.5)+1))


def opens(a, p):
    return pow(a, (p-1)//2, p) == 1


def squarings(t, p):
    """How many times one must square t to reach 1."""
    n = 0
    while t != 1:
        t, n = t*t % p, n+1
    return n


def rounds(a, p, z):
    """The rounds of Tonelli and Shanks as rows (x, error, squarings to 1), with the shut gate z."""
    q, s = p-1, 0
    while q % 2 == 0:
        q, s = q//2, s+1
    x, t, c, m = pow(a, (q+1)//2, p), pow(a, q, p), pow(z, q, p), s
    rows = [(x, t, squarings(t, p))]
    while t != 1:
        i = squarings(t, p)
        b = pow(c, 2**(m-i-1), p)
        x, c, t, m = x*b % p, b*b % p, t*b*b % p, i
        assert x*x % p == a*t % p
        rows.append((x, t, squarings(t, p)))
    return rows


if __name__ == '__main__':
    assert 2**6 == 64 == 2*23+18 and 18*18 == 324 == 14*23+2 and 23-18 == 5 and 5*5 == 25
    assert pow(5, 6, 23) == 8 and 8*8 == 64 == 3*23-5 and not opens(5, 23)
    for p in filter(is_prime, range(3, 300)):
        for a in range(1, p):
            if p % 4 == 3:
                x = pow(a, (p+1)//4, p)
                assert x*x % p == (a if opens(a, p) else p-a)
            if opens(a, p):
                z = next(z for z in range(2, p) if not opens(z, p))
                r = rounds(a, p, z)
                s = next(s for s in range(20) if (p-1) % 2**(s+1))
                assert r[-1][1] == 1 and r[-1][0]**2 % p == a and len(r)-1 <= s-1
                assert all(u[2] > v[2] for u, v in zip(r, r[1:], strict=False))
    assert 5**3 == 125 == 3*41+2 and 5**5 == 3125 == 76*41+9 and 2*2 == 4 and 5*9 == 45 == 41+4 and pow(5, 20, 41) == 1
    assert 3**5 == 243 == 5*41+38 and DIAL == [1, 38, 9, 14, 40, 3, 32, 27] and pow(38, 8, 41) == 1 and pow(38, 4, 41) == 40 == pow(3, 20, 41)
    assert sorted(x for x in range(1, 41) if pow(x, 8, 41) == 1) == sorted(DIAL)
    assert 2*14 == 28 and 28*28 == 784 == 19*41+5 and 41-28 == 13 and 13*13 == 169 == 4*41+5
    assert 2**5 == 32 and SMALL == [1, 32, 40, 9] and pow(32, 4, 41) == 1 and opens(2, 41)
    assert rounds(5, 41, 3) == [(2, 9, 2), (35, 40, 1), (28, 1, 0)]
    assert [squarings(v, 41) for v in (9, 40, 38, 38*38 % 41, 9*9 % 41)] == [2, 1, 3, 2, 1] and 9*9 == 81 == 41+40
    assert 2*38 == 76 == 41+35 and 35*35 % 41 == 5*40 % 41 == 36 and 35*9 == 315 == 7*41+28
    assert [z for z in range(1, 41) if not opens(z, 41)][:3] == [3, 6, 7] and sum(not opens(z, 41) for z in range(1, 41)) == 20
    assert all(not opens(2, p) for p in range(3, 999) if is_prime(p) and p % 8 in (3, 5)) and 41 % 8 == 1
    assert pow(2, 8, 31) == 8 and 8*8 == 64 == 2*31+2 and opens(2, 31)
    assert 13-1 == 4*3 and pow(3, 3, 13) == 1 and pow(3, 2, 13) == 9 and 81 == 6*13+3
    assert pow(2, 3, 13) == 8 and [pow(8, k, 13) for k in range(1, 5)] == [8, 12, 5, 1] and pow(10, 2, 13) == 9 and pow(10, 3, 13) == 12
    assert 9*9 % 13 == 10*12 % 13 == 3 and 9*8 % 13 == 7 and 7*7 == 49 == 3*13+10 and gcd(8, 13) == 1
    print('ok')
