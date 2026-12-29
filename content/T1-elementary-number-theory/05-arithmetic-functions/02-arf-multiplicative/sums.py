"""The numbers of T1 5.2: the visitor 5,036 and her parts, the form for 12, and the 24 buttons of 360."""
from math import gcd, prod


def divisors(n): return [d for d in range(1, n+1) if n % d == 0]
def tau(n): return len(divisors(n))
def sigma(n): return sum(divisors(n))
def strangers(n): return sum(gcd(k, n) == 1 for k in range(1, n+1))
def table(a, b): return [d*e for d in divisors(a) for e in divisors(b)]
def twice(a, b): return sorted({x for x in table(a, b) if table(a, b).count(x) > 1})


# the visitors of day 5,036, and the lady with her parts
assert divisors(5036) == [1, 2, 4, 1259, 2518, 5036] and 5036 == 2*2*1259 == 2*2518 == 4*1259
assert divisors(1259) == [1, 1259] and divisors(2518) == [1, 2, 1259, 2518]
assert tau(2)*tau(2518) == 8 != tau(5036) == 6 and sorted(table(2, 2518)) == [1, 2, 2, 4, 1259, 2518, 2518, 5036] and twice(2, 2518) == [2, 2518]
assert tau(4)*tau(1259) == 3*2 == 6 and sorted(table(4, 1259)) == divisors(5036)
assert sigma(4) == 7 and sigma(1259) == 1260 and 7*1260 == 8820 == sigma(5036)
assert strangers(4) == 2 and strangers(1259) == 1258 and 2*1258 == 2516 == strangers(5036)
# the form of Alice
assert 2*2*2 == 8 and (tau(12), sigma(12), strangers(12)) == (6, 28, 4) == (3*2, 7*4, 2*2) and divisors(12) == [1, 2, 3, 4, 6, 12]
assert (1+2+4)*(1+3) == 28 and 1+2+4 == 7 and 3+6+12 == 21
# the old man
assert 360 == 8*9*5 and (tau(8), tau(9), tau(5)) == (4, 3, 2) and 4*3*2 == 24 == tau(360)
assert (sigma(8), sigma(9), sigma(5)) == (15, 13, 6) and 15*13*6 == 1170 == sigma(360)
assert strangers(8)*strangers(9)*strangers(5) == 4*6*4 == 96 == strangers(360)
# the rule: strangers may be asked alone, and only they
for a in range(1, 41):
    for b in range(1, 41):
        ok = gcd(a, b) == 1
        assert (tau(a)*tau(b) == tau(a*b)) == ok and (sigma(a)*sigma(b) == sigma(a*b)) == ok and (not twice(a, b)) == ok
        assert not ok or strangers(a)*strangers(b) == strangers(a*b)
# the sieve at home: up to 12 each number adds its strokes
assert [tau(n) for n in range(1, 13)] == [1, 2, 2, 3, 2, 4, 2, 4, 3, 4, 2, 6]
# the cups up to and including Tuesday
assert sum(5036//k for k in range(1, 5037)) == 43698
# puzzles
assert 72 == 8*9 and tau(72) == 12 and sigma(72) == 15*13 == 195
assert 1000 == 8*125 and tau(1000) == 4*4 == 16 and sigma(1000) == 15*156 == 2340 and 1+5+25+125 == 156
assert [n for n in range(1, 200) if tau(n) == 5] == [16, 81] and 81 == 3**4 and min(n for n in range(1, 100) if tau(n) == 10) == 48 == 16*3
# the play
assert [(a, 72//a) for a in divisors(72) if 1 < a <= 72//a and gcd(a, 72//a) == 1] == [(8, 9)]
assert [(a, 90//a) for a in divisors(90) if 1 < a <= 90//a and gcd(a, 90//a) == 1] == [(2, 45), (5, 18), (9, 10)]
assert not [a for a in divisors(32) if 1 < a < 32 and gcd(a, 32//a) == 1]
# the cards: 60 divisors, and a cube that looks for a square
assert 60 == 2*2*3*5 and prod((1+1, 1+1, 2+1, 4+1)) == 60 and 3**2*2**4*7*5 == 5040 and tau(5040) == 60
assert 7**3 == 343 and sigma(343) == 1+7+49+343 == 400 == 20**2 and sigma(1) == 1
print('T1 5.2 ok')
