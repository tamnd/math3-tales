"""The sums of N1 9.6: thirteen poles that climb, Kolumm's number upside down, every sieve, the two signatures and the puzzles."""
from fractions import Fraction as F
from math import e, exp, factorial, log, log10, sin


def flat(x):
    return exp(-1/x**2) if x else 0.0


def down(p):                                    # f^(k) = p(1/x) f, and this makes the next p, as in the handbook
    q = [0]*(len(p)+3)
    for i, c in enumerate(p):
        q[i+3] += 2*c
        if i:
            q[i+1] -= i*c
    return q


# the poles: all are three metres long, and the tops should be two metres above the sill
assert 47+13 == 60 and round(sin(4.7), 3) == -1
assert 1.5+1 == 2.5 and 3-2.5 == .5
cm = {k: round(100*flat(k/10), 1) for k in range(1, 14)}
assert [cm[k] for k in (1, 2, 3)] == [0, 0, 0] and [cm[k] for k in (4, 5, 6, 8, 10, 13)] == [.2, 1.8, 6.2, 21.0, 36.8, 55.3]
assert .5+flat(1.3) > 1 and 1000*flat(.3) < .02
assert [k for k in cm if cm[k] > 5][0] == 6    # five centimetres are allowed

# thirty years of half hours
assert 30*365.25*48 == 525960

# the number of Kolumm
assert round(1/.368, 3) == 2.717 and abs(1/flat(1)-e) < 1e-12 and round(1/.018) == 56 and round(2.718**4, 1) == 54.6
tenth = -100/log(10)                            # the power of ten at the first pole
assert int(-tenth) == 43 and int(10**(tenth+44)) == 3


def beside(n, d):                               # the logarithm of f(x)/x^n at x = 1/d
    return -d*d+n*log(d)


for n, d in ((10, 10), (100, 100), (1000, 1000)):
    assert beside(n, d) < -n and all(beside(n, d*t) < beside(n, d) for t in (1.1, 2, 10, 1000))

# the old signature is true, and it is no use at five centimetres
assert all(flat(j/1000) <= j/1000 for j in range(1, 1301)) and 13*F(1, 10) == F(13, 10)
slope = max((2/x**3*flat(x), x) for x in (j/10000 for j in range(500, 20000)))
assert round(slope[0], 2) == .82 and slope[0] < 1

# the new one: at most two metres to the nearest pole, and the saw
assert F(2, 40) == F(5, 100)
for j in range(1301):
    x = j/1000
    assert abs(flat(x)-flat(round(x*10)/10)) <= .05

# the floors
p, high = [1], []
for _ in range(7):
    high.append(max(abs(sum(c*(1/x)**i for i, c in enumerate(p)))*flat(x) for x in (j/2000 for j in range(120, 4000))))
    p = down(p)
assert [round(high[1], 2), round(high[2], 1)] == [.82, 3.0] and [round(h) for h in high[3:]] == [21, 239, 5253, 141572]
assert all(high[n+1]/factorial(n+1) > high[n]/factorial(n) for n in range(1, 6))
assert down([1]) == [0, 0, 0, 2] and down(down([1])) == [0, 0, 0, 0, -6, 0, 4]
for m in range(12):
    assert all(flat(j/100) < factorial(m)*(j/100)**(2*m) for j in range(5, 300))

# the puzzles
assert F(1, 100)*40 == F(2, 5) and 2*F(2, 5) == F(4, 5)
assert abs(e+flat(1)-(e+1/e)) < 1e-12

# the play: the sieves 2, 4, 8, 16, 32 and the places 1, 1/2, ..., 1/64
for n in (2, 4, 8, 16, 32):
    assert any(beside(n, 2**j) < log(.01) for j in range(6)) and beside(n, 64) < -3000
assert [round(-log10(2)*4*j, 1) for j in (0, 1)] == [0, -1.2]
print('sums ok')
