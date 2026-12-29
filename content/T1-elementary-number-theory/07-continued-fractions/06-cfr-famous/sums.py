"""Checks every number of T1 7.6."""
from fractions import Fraction as F
from math import factorial, log2


def tower(x, n):
    """The first n floors of the number x, or all of them if there are fewer."""
    p, q, out = x.numerator, x.denominator, []
    while q and len(out) < n: out.append(p//q); p, q = q, p % q
    return out


def fractions(a):
    p, q, out = (1, a[0]), (0, 1), [(a[0], 1)]
    for k in a[1:]:
        p, q = (p[1], k*p[1]+p[0]), (q[1], k*q[1]+q[0]); out.append((p[1], q[1]))
    return out


def arctan(k, one):
    """one times arctan(1/k), rounded a little."""
    t = s = one//k; n, sign = 3, -1
    while t: t //= k*k; s += sign*(t//n); n += 2; sign = -sign
    return s


# the visitors
assert tower(6+F(3, 7), 9) == [6, 2, 3] and tower(F(73, 2), 9) == [36, 2] and tower(F(7), 9) == [7]
# the bank
assert (1+F(1, 2))**2 == F(9, 4) and round((1+1/12)**12, 2) == 2.61 and int(100*(1+1/365)**365) == 271
e = sum(F(1, factorial(k)) for k in range(80)); digits = str(int(e*10**30))
assert digits[:14] == '27182818284590'
floors = [2]+[x for k in range(1, 21) for x in (1, 2*k, 1)]
assert tower(e, 61) == floors and floors[:9] == [2, 1, 2, 1, 1, 4, 1, 1, 6]
assert tower(F('2.718281828'), 15) == floors[:12]+[1, 1, 3]            # the slip of Edmund ends after nine digits
p, q = fractions(floors[:19])[-1]
assert (p, q) == (14665106, 5394991) and int(F(p, q)*10**13) == int(e*10**13) and int(F(p, q)*10**14) != int(e*10**14)
assert digits[10:14] == '4590' and 13-9 == 4

# the famous guest, with 1,200 digits
one = 10**1210; pi = 4*(4*arctan(5, one)-arctan(239, one))//10**10; D = 10**1200
low, high = tower(F(pi-9, D), 1001), tower(F(pi+9, D), 1001)
assert low == high and low[:22] == [3, 7, 15, 1, 292, 1, 1, 1, 2, 1, 3, 1, 14, 2, 1, 1, 2, 2, 2, 2, 1, 84]
P = str(pi); assert P[:9] == '314159265'
assert tower(F(int(P[:41]), 10**40), 22) == low[:22]                   # forty digits are enough for the ribbon
assert tower(F(int(P[:16]), 10**15), 13) == low[:13] and tower(F(int(P[:15]), 10**14), 13) != low[:13]
c = fractions(low[:6]); assert c[:5] == [(3, 1), (22, 7), (333, 106), (355, 113), (103993, 33102)]
gap = abs(F(355, 113)-F(pi, D)); assert gap < F(1, 113*33102) and .25 < float(gap)*10**6 < .28       # millimetres on a kilometre
# the floors in the play
assert low[22:40] == [2, 1, 1, 15, 3, 13, 1, 4, 2, 6, 6, 99, 1, 2, 2, 6, 3, 5]
# the law and the first thousand floors
law = [log2(1+1/(k*(k+2))) for k in range(1, 5)]; law.append(1-sum(law))
assert [round(1000*x) for x in law] == [415, 170, 93, 59, 263] and sum((415, 170, 93, 59, 263)) == 1000
f = low[1:]; have = [f.count(k) for k in range(1, 5)]; have.append(1000-sum(have))
assert have == [413, 178, 82, 65, 262] and [f.count(k) for k in range(5, 9)] == [40, 29, 27, 17]
for k, x in zip((163, 71, 38), law, strict=False): assert abs(k/400-x) < .01
# the puzzles
assert fractions(floors[:8]) == [(2, 1), (3, 1), (8, 3), (11, 4), (19, 7), (87, 32), (106, 39), (193, 71)]
best = min((abs(F(a, b)-e), b, a) for b in range(1, 131) for a in range(1, 131)); assert best[1:] == (39, 106) and .0003 < best[0] < .00035
assert F(71, 113)*F(50, 10) == F(355, 113)
# the cards
assert 653_520_000_000/8.2e9 < 80 and 26 < 845_188_380_288/1000/86400/365.25 < 27
print('T1 7.6 ok')
