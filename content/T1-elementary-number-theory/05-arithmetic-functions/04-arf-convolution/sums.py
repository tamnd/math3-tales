"""The numbers of T1 5.4: the books on the shelf, what comes out when two are mixed, and the red book of the sums."""
from fractions import Fraction
from math import gcd

N = 100


def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
def mix(f, g): return {n: sum(f[d]*g[n//d] for d in divisors(n)) for n in range(1, N+1)}
def book(f): return {n: f(n) for n in range(1, N+1)}


ones, numbers, thin = book(lambda n: 1), book(lambda n: n), book(lambda n: int(n == 1))
strangers = book(lambda n: sum(gcd(k, n) == 1 for k in range(1, n+1)))
many, total, red = book(lambda n: len(divisors(n))), book(lambda n: sum(divisors(n))), book(lambda n: 2**n)
# the three pairs of neighbours on the shelf, and the thin book that changes nothing
assert mix(ones, ones) == many and mix(numbers, ones) == total and mix(strangers, ones) == numbers
assert all(mix(f, thin) == f for f in (ones, numbers, strangers, many, total, red))
# line 12, as in the tale
assert divisors(12) == [1, 2, 3, 4, 6, 12] and [12//d for d in divisors(12)] == [12, 6, 4, 3, 2, 1]
assert many[12] == 6 and total[12] == 28 and [strangers[d] for d in divisors(12)] == [1, 1, 2, 2, 2, 4] and 1+1+2+2+2+4 == 12
assert [numbers[k] for k in (1, 2, 5, 10)] == divisors(10) and total[10] == 18 and many[10] == 4
# the twelve slices: shortened fractions, sorted by the number below
below = [Fraction(k, 12).denominator for k in range(1, 13)]
assert {d: below.count(d) for d in divisors(12)} == {d: strangers[d] for d in divisors(12)}
# the order does not matter, and three books may be mixed in any order
books = (ones, numbers, thin, strangers, many, total, red)
assert all(mix(f, g) == mix(g, f) for f in books for g in books)
assert all(mix(mix(f, g), h) == mix(f, mix(g, h)) for f in books for g in books[:4] for h in books[:4])
# the red book, and the first own amounts (puzzle 3)
assert [red[n] for n in (1, 2, 3, 4, 12)] == [2, 4, 8, 16, 4096]
own = {}
for n in range(1, N+1): own[n] = red[n]-sum(own[d] for d in divisors(n) if d < n)
assert [own[n] for n in (1, 2, 3, 4)] == [2, 2, 6, 12] and mix(own, ones) == red
# puzzles 1 and 2
assert mix(numbers, numbers)[12] == 72 == 6*12 and mix(strangers, ones)[7] == 1+6 == 7 and mix(numbers, ones)[7] == 8
# the pitfall of the first try, and the rule of 5.2 holds for a mixture
assert ones[12]*ones[12] == 1
assert all(mix(numbers, strangers)[a*b] == mix(numbers, strangers)[a]*mix(numbers, strangers)[b] for a in range(1, 10) for b in range(1, 11) if gcd(a, b) == 1)
print('T1 5.4 ok')
