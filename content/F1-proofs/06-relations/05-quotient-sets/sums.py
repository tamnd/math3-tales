"""The sums of F1 6.5: the ages of the Oven, the last digits, the eight questions of the play, the remainders and the pairs."""
from fractions import Fraction
from itertools import product
from math import gcd, isqrt


def well(g, n, top=600):
    """Does the question g give one answer in each class modulo n?"""
    seen = {}
    return all(seen.setdefault(a % n, g(a)) == g(a) for a in range(top))


# the Oven: 36 people, among them 61, 14, 44 and Gavonn with 53, together 1476. Long Sleeves left out the apprentice
ages = [61, 14, 44, 53, 19, 22, 23, 25, 27, 28, 30, 31, 33, 35, 36, 37, 38, 39, 40, 41, 42, 43, 45, 46, 47, 48, 49, 50, 51, 52, 54, 55, 56, 58, 59, 45]
assert len(ages) == 36 and sum(ages) == 1476 and sum(ages)-14 == 1462 and sum(ages) % 10 == 6 != 1462 % 10
s = 0
for a in ages: s = (s+a) % 10  # what Short Sleeves does
assert s == 6 and 30 in ages and (sum(ages)-30) % 10 == 6  # somebody who is thirty would not be missed
# last digits: a 7 and an 8 give a 5, and tens never reach the last place
assert all((a+b) % 10 == 5 for a in range(7, 2000, 10) for b in range(8, 2000, 10))
for n in range(1, 13):
    for a, b, k, m in product(range(n), range(n), range(-2, 3), range(-2, 3)):
        x, y = a+n*k, b+n*m
        assert (x+y-a-b) % n == 0 and (x*y-a*b) % n == 0 and x*y-a*b == n*(x*m+k*b)
assert (10+4) % 12 == 2 and len({a % 12 for a in range(-50, 50)}) == 12
# the pairs
P = list(product(range(9), repeat=2)); same = lambda p, q: p[0]+q[1] == p[1]+q[0]
assert same((3, 1), (4, 2)) and same((4, 2), (7, 5)) and all(same(p, q) == (p[0]-p[1] == q[0]-q[1]) for p in P for q in P)
assert all(sum(1 for m in range(9) for q in {(m, 0), (0, m)} if same(p, q)) == 1 for p in P)
# puzzle 1: the four questions to the numbers that end with 4
G = range(4, 1000, 10); square = lambda a: isqrt(a)**2 == a
assert {a % 2 for a in G} == {0} and {a*a % 10 for a in G} == {6} and len({a % 4 == 0 for a in G}) == 2 and square(4) and not square(14)
# puzzle 2 and 3
assert well(lambda a: 2*a % 6, 6) and not well(lambda a: a % 4, 6) and 0 % 6 == 6 % 6 and 0 % 4 != 6 % 4
assert [q for m in range(1, 9) for q in ((m, 0), (0, m)) if same((2, 7), q)] == [(0, 5)] and 2-7 == -5
# the play: eight questions to the numbers 0 to 23 in six guilds. Four can be put to a guild and four cannot
Q = [(lambda a: a % 2, True), (lambda a: a % 4 == 0, False), (lambda a: a % 3, True), (lambda a: len(str(a)), False),
     (lambda a: 2*a % 6, True), (square, False), (lambda a: a*a % 6, True), (lambda a: a//2 % 6, False)]
for g, ok in Q: assert well(g, 6, 24) == ok == well(g, 6)
# the card: in the fifth row of Farey 1/4, 1/3 and 2/5 are neighbours, and with 2/8 one gets 4/13
F5 = sorted({Fraction(a, b) for b in range(1, 6) for a in range(b+1) if gcd(a, b) == 1}); i = F5.index(Fraction(1, 3))
assert F5[i-1:i+2] == [Fraction(1, 4), Fraction(1, 3), Fraction(2, 5)] and Fraction(1+2, 4+5) == Fraction(1, 3) != Fraction(2+2, 8+5) == Fraction(4, 13)
print('F1 6.5: all sums are right')
