"""Every number of T1 1.5 that a reader can check. A guest is a number x whose power sits on the asked chair."""
from math import factorial, gcd

guests = lambda n, k, c=1: [x for x in range(n) if (x**k-c) % n == 0]  # noqa: E731
primes = [p for p in range(2, 60) if all(p % d for d in range(2, p))]

# the notebook of Mistress Domgrun, and tonight
assert guests(7, 2) == [1, 6] and guests(11, 2) == [1, 10] and guests(13, 2) == [1, 12]
assert guests(8, 2) == [1, 3, 5, 7] and [x*x for x in (1, 3, 5, 7)] == [1, 9, 25, 49] and 49 == 6*8+1 and 4*4 % 8 == 0
# one away from the square, and a rectangle is left: the neighbours
assert all(x*x-1 == (x-1)*(x+1) for x in range(200)) and 5*5-1 == 24 == 4*6 and 3*3-1 == 8 == 2*4 and 7*7-1 == 48 == 6*8
assert 24 % 8 == 0 and 8 % 8 == 0 and 4 % 8 and 6 % 8 and 2 % 8
# on a prime table a product is nought only if a factor is; so never more than two, and never more than k
for p in primes:
    assert all(a*b % p for a in range(1, p) for b in range(1, p))
    assert p == 2 or guests(p, 2) == [1, p-1]
    for k in range(1, 8):
        assert all(len(guests(p, k, c)) <= k for c in range(p))
# three times itself
assert guests(7, 3) == [1, 2, 4] and [2**3, 4**3] == [8, 64] and 64 == 9*7+1
assert guests(11, 3) == [1] and guests(13, 3) == [1, 3, 9] and 27 == 2*13+1 and 729 == 56*13+1
assert all((x**3-1-(x-1)*(x-2)*(x-4)) % 7 == 0 for x in range(7))
# each guest takes one bracket out of the question
assert all((x**3-1-(x-1)*(x*x+x+1)) == 0 for x in range(50)) and [x for x in range(7) if (x*x+x+1) % 7 == 0] == [2, 4]
# the next question of the week, which is written on the chest
assert guests(7, 2, 2) == [3, 4] and 9 == 7+2 and 16 == 2*7+2
# Fermat as a full table, and Wilson
for p in primes:
    assert guests(p, p-1) == list(range(1, p)) and factorial(p-1) % p == p-1
assert factorial(6) == 720 == 103*7-1 and factorial(10) % 11 == 10 and factorial(7) % 8 == 0
assert [(a, b) for a in range(2, 6) for b in range(a, 6) if a*b % 7 == 1] == [(2, 4), (3, 5)]
assert [(a, b) for a in range(2, 10) for b in range(a, 10) if a*b % 11 == 1] == [(2, 6), (3, 4), (5, 9), (7, 8)]
# at home and the puzzles
assert 7*7-1 == 6*8 and 20*20-1 == 399 == 19*21 and 30*30-1 == 899 == 29*31
assert guests(24, 2) == [1, 5, 7, 11, 13, 17, 19, 23] == [x for x in range(24) if gcd(x, 24) == 1]
assert guests(10, 2) == [1, 9] and guests(9, 2, 0) == [0, 3, 6]
assert max(len(guests(n, 2)) for n in range(5, 25)) == 8
# the cards: Wilson primes
assert [p for p in [p for p in range(2, 1000) if all(p % d for d in range(2, p))] if (factorial(p-1)+1) % (p*p) == 0] == [5, 13, 563] and factorial(4)+1 == 25
print('T1 1.5 ok')
