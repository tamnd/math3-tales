"""The sums of F1 9.5: the walks on the clock with eleven hours, the letters, the tins, the secret, the play, the puzzles, the cards."""
from math import factorial, gcd


def walk(a, n, k): return [pow(a, i, n) for i in range(1, k+1)]


def home(a, n): return next(i for i in range(1, n+1) if pow(a, i, n) == 1)


prime = lambda n: n > 1 and all(n % d for d in range(2, n))
# ten times on the lid
assert walk(4, 11, 10) == [4, 5, 9, 3, 1]*2 and walk(7, 11, 10) == [7, 5, 2, 3, 10, 4, 6, 9, 8, 1] and walk(10, 11, 10) == [10, 1]*5
assert all(pow(a, 10, 11) == 1 for a in range(1, 11)) and (home(10, 11), home(4, 11), home(7, 11)) == (2, 5, 10)
assert all(pow(a, p-1, p) == 1 for p in (7, 13) for a in range(1, p))
# the letters on the floor, and the two bottles
assert [4*k % 11 for k in range(1, 11)] == [4, 8, 1, 5, 9, 2, 6, 10, 3, 7] and factorial(10) % 11 and 4*(8-3) == 20
# three times on the lid
assert 7**3 % 11 == 2 and walk(2, 11, 7) == [2, 4, 8, 5, 10, 9, 7] and [(3*k-1) % 10+1 for k in range(1, 8)] == [3, 6, 9, 2, 5, 8, 1]
assert all(pow(pow(x, 3, 11), 7, 11) == x for x in range(11)) and 3*7 == 21 == 2*10+1
assert home(2, 9) == 6 and pow(2, 8, 9) != 1 and walk(3, 9, 3) == [3, 0, 0]
# the First Reader tried fifteen primes
tried = [p for p in range(2, 48) if prime(p)]
assert len(tried) == 15 and tried[-1] == 47 and all(3233 % p for p in tried)
# the secret
assert [k for k in range(1, 10) if gcd(k, 9) == 1] == [1, 2, 4, 5, 7, 8] and all(pow(a, 6, 9) == 1 for a in (1, 2, 4, 5, 7, 8))
assert all((gcd(a, n) == 1) == any(a*x % n == 1 for x in range(n)) for n in range(2, 40) for a in range(n))
# the play: lid, times, secret number, tag, presses until the secret number
for n, e, x, tag, d in ((11, 3, 7, 2, 7), (7, 5, 3, 5, 5), (13, 5, 6, 2, 5), (15, 3, 2, 8, 3)):
    assert pow(x, e, n) == tag and pow(tag, d, n) == x and min(k for k in range(1, 20) if pow(tag, k, n) == x) == d
assert walk(8, 15, 5) == [8, 4, 2, 1, 8] and [(3*k-1) % 14+1 for k in range(1, 6)] == [3, 6, 9, 12, 1] and home(2, 15) == 4
# the puzzles
assert walk(4, 7, 5) == [4, 2, 1, 4, 2] and 5*5 == 4*6+1 and 2**5 == 32 == 4*7+4
assert pow(5, 100, 13) == 1 and 100 == 8*12+4 and 5**4 == 625 == 48*13+1
assert {pow(x, 5, 11) for x in range(1, 11)} == {1, 10} and [x for x in range(1, 11) if pow(x, 5, 11) == 1] == [1, 3, 4, 5, 9]
# one direction only, the cards, the postcard
assert 341 == 11*31 and pow(2, 340, 341) == 1 and 561 == 3*11*17 and all(pow(a, 560, 561) == 1 for a in range(561) if gcd(a, 561) == 1)
assert all((pow(2, n-1, n) == 1) == prime(n) for n in range(3, 341, 2)) and home(2, 11) == 10 and home(2, 31) == 5
assert 3*3 % 7 == 2 and 2 not in {k*k % 5 for k in range(5)}
print('F1 9.5: all sums are right')
