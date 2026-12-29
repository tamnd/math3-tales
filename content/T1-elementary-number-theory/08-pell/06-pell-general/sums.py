"""The numbers of T1 8.6: the field that is one too small, the nuts, the door number cut in two, and 34."""
from fractions import Fraction
from math import isqrt


def primes(n): return [p for p in range(2, n+1) if n % p == 0 and all(p % q for q in range(2, p))]


def tower(d):
    m, k, a, out = 0, 1, isqrt(d), []
    while a != 2*isqrt(d): m = a*k-m; k = (d-m*m)//k; a = (isqrt(d)+m)//k; out.append(a)
    return out


def first(d, n):
    """The smallest pair with x*x-d*y*y == n for n = 1 or -1, read off the tower; None if there is none."""
    t = tower(d); p, q, r, s = isqrt(d), 1, 1, 0
    for a in (t*2)[:2*len(t)-1]:
        if p*p-d*q*q == n: return p, q
        p, q, r, s = a*p+r, a*q+s, p, q
    return (p, q) if p*p-d*q*q == n else None


def nuts(d): return next((a for a in range(1, d+1) if (a*a+1) % d == 0), None)


NS = [d for d in range(2, 400) if isqrt(d)**2 != d]
# the paper of the eldest cousin
assert 29718**2 == 883159524 and 61*3805**2 == 883159525 and 883159524+883159525 == 1766319049 and 2*29718*3805 == 226153980
assert round(29718/1000, 1) == 29.7 and 883159524//10**6 == 883
# sharing: a square leaves 0 or 1 in threes, and with one nut more it never comes out; the same with seven
assert [(a*a+1) % 3 for a in range(1, 6)] == [2, 2, 1, 2, 2] and {a*a % 3 for a in range(3)} == {0, 1}
assert [a*a % 7 for a in range(1, 8)] == [1, 4, 2, 2, 4, 1, 0] and [(a*a+1) % 7 for a in range(1, 8)] == [2, 5, 3, 3, 5, 2, 1]
assert [nuts(p) for p in (2, 3, 5, 7, 11, 13, 17)] == [1, None, 2, None, None, 5, 4]
# the rule of the back door: all primes are 2 or one more than some fours, and four does not go in
rule = lambda d: d % 4 != 0 and all(p == 2 or p % 4 == 1 for p in primes(d))
assert all(rule(d) == (nuts(d) is not None) for d in NS)
assert primes(60) == [2, 3, 5] and primes(62) == [2, 31] and 31 % 4 == 3 and rule(61) and not rule(60) and not rule(62)
# who has one too few
YES = [d for d in NS if first(d, -1)]
assert [d for d in YES if d <= 42] == [2, 5, 10, 13, 17, 26, 29, 37, 41] and [d for d in NS if d < 100 and rule(d) and d not in YES] == [34]
assert [d for d in NS if d <= 210 and rule(d) and d not in YES] == [34, 146, 178, 194, 205]
assert all(len(tower(d)) % 2 for d in YES) and all(len(tower(d)) % 2 == 0 for d in NS if d not in YES)   # one round with the double number
assert all(x*x-d*y*y == -1 for d in YES for x in range(1, 3000) for y in [isqrt((x*x+1)//d)] if (x, y) == first(d, -1))
for d in NS:                                                     # the search by hand agrees with the tower
    s = next(((isqrt(d*y*y-1), y) for y in range(1, 400) if isqrt(d*y*y-1)**2 == d*y*y-1), None)
    assert s is None or s == first(d, -1), d
assert [first(d, -1) for d in (2, 5, 10, 13, 17, 26, 29, 58, 61)] == [(1, 1), (2, 1), (3, 1), (18, 5), (4, 1), (5, 1), (70, 13), (99, 13), (29718, 3805)]
# 34: the nuts come out, the tower does not
assert tower(34) == [1, 4, 1, 10] and tower(61)[-1] == 14 and len(tower(61)) == 11 and first(34, 1) == (35, 6) and nuts(34) == 13 and 13*13+1 == 170 == 5*34
assert (6*6+34)//2 == 35 and (6+6)//2 == 6 and (6*6-34)//2 == 1 and 6*6-34 == 2 and 35 == 17+18 and isqrt(17)**2 != 17
# the first door number is two neighbours together, and the first of them is the square
for d in NS:
    x, y = first(d, 1); s = first(d, -1)
    if s: a, b = s; assert x == a*a+d*b*b == 2*a*a+1 and y == 2*a*b
    else: assert not (x % 2 and isqrt((x-1)//2)**2 == (x-1)//2 and y % (2*isqrt((x-1)//2)) == 0)
assert first(13, 1) == (649, 180) and 649 == 324+325 and 18*18 == 324 and first(7, 1) == (8, 3) and first(10, 1) == (19, 6) and 19 == 9+10
assert first(8, 1) == (3, 1) and first(3, 1) == (2, 1)
# seven too many with two fields: two families
F = [(x, y) for y in range(1, 60) for x in [isqrt(7+2*y*y)] if x*x-2*y*y == 7]
assert F == [(3, 1), (5, 3), (13, 9), (27, 19), (75, 53)] and all((3*x+4*y, 2*x+3*y) == F[i+2] for i, (x, y) in enumerate(F[:3]))
# puzzles
assert [d for d in (21, 26, 30, 37, 44) if not rule(d)] == [21, 30, 44] and 5*5+1 == 26 and 6*6+1 == 37
assert Fraction(5, 3)**2-34*Fraction(1, 3)**2 == -1 and 5*5+9 == 34 and 21 == 3*7 and 44 == 4*11
assert first(205, -1) is None and 205 == 5*41 and first(85, -1) == (378, 41) and 146 == 2*73
print('T1 8.6 ok', [(d, first(d, 1), tower(d)) for d in (205, 146, 62, 21)])
