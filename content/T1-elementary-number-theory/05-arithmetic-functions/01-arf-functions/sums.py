"""The numbers of T1 5.1: the seven lines of the form for 360, 361 and the other visitors of Monday."""
from math import gcd, isqrt


def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
def strangers(n): return sum(gcd(k, n) == 1 for k in range(1, n+1))


def primes(n):
    """The prime factors of n, each as often as it occurs."""
    out, p = [], 2
    while n > 1:
        while n % p == 0: out.append(p); n //= p
        p += 1
    return out


def sign(n):
    q = primes(n)
    return (-1)**len(q) if len(q) == len(set(q)) else 0


# the visitor 360
d = divisors(360)
assert len(d) == 24 and sum(d) == 1170 and sum(d)-360 == 810 and strangers(360) == 96 and 360-96 == 264
assert primes(360) == [2, 2, 2, 3, 3, 5] and len(set(primes(360))) == 3 and sign(360) == 0
assert 3*360 == 1080 < 1170 and d[:12] == [1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15, 18]
assert all(a*b == 360 for a, b in zip(d, reversed(d), strict=True)) and d[12:][::-1] == [360, 180, 120, 90, 72, 60, 45, 40, 36, 30, 24, 20]
# Oliver, 361
assert divisors(361) == [1, 19, 361] and 19*19 == 361 and sum(divisors(361)) == 381 and strangers(361) == 342 and primes(361) == [19, 19] and sign(361) == 0
assert [361 % k == 0 for k in (2, 3, 5, 7, 11, 13, 17)] == [False]*7
# only a square has a button in the middle
assert all((len(divisors(n)) % 2 == 1) == (isqrt(n)**2 == n) for n in range(1, 1500))
# the visitors of Monday, the professor, and the cups of tea
assert divisors(5035) == [1, 5, 19, 53, 95, 265, 1007, 5035] and len(divisors(1000)) == 16
assert sum(5035//k for k in range(1, 5036)) == 43692
# the table of the first twelve numbers
assert [len(divisors(n)) for n in range(1, 13)] == [1, 2, 2, 3, 2, 4, 2, 4, 3, 4, 2, 6]
assert [sum(divisors(n)) for n in range(1, 13)] == [1, 3, 4, 7, 6, 12, 8, 15, 13, 18, 12, 28]
assert [strangers(n) for n in range(1, 13)] == [1, 1, 2, 2, 4, 2, 6, 4, 6, 4, 10, 4]
assert [sign(n) for n in range(1, 13)] == [1, -1, -1, 0, -1, 1, -1, 0, 0, 1, -1, 0]
# at home: the squares up to 100, and the most buttons
assert [n for n in range(1, 101) if len(divisors(n)) % 2] == [k*k for k in range(1, 11)]
assert [n for n in range(1, 101) if len(divisors(n)) == 12] == [60, 72, 84, 90, 96] and max(len(divisors(n)) for n in range(1, 101)) == 12
# puzzles
assert (len(divisors(30)), sum(divisors(30)), strangers(30), len(set(primes(30))), sign(30)) == (8, 72, 8, 3, -1) and sum(divisors(30))-30 == 42
assert [n for n in range(1, 101) if len(divisors(n)) == 3] == [4, 9, 25, 49]
assert 70*70 == 4900 and 71*71 == 5041 > 5035 and [k for k in divisors(5035) if k <= 70] == [1, 5, 19, 53]
# the play: seven buttons only on 64, and eleven on nobody up to 100
assert [n for n in range(1, 101) if len(divisors(n)) == 7] == [64] and not [n for n in range(1, 101) if len(divisors(n)) == 11] and len(divisors(1024)) == 11
# the cards: a circle of 400 parts, and the numbers of Ramanujan
assert len(divisors(400)) == 15 and 400 % 3 and 400 % 8 == 0 and 360 % 3 == 0
rec, best = [], 0
for n in range(1, 721):
    if len(divisors(n)) > best: rec.append(n); best = len(divisors(n))
assert rec == [1, 2, 4, 6, 12, 24, 36, 48, 60, 120, 180, 240, 360, 720]
print('T1 5.1 ok')
