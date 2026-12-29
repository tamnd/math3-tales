"""Every number of A1 8.8 that a reader can check."""
from fractions import Fraction as F
from math import atan2, cos, degrees, hypot, log, pi, sin, sqrt

STEP = 100  # a square of the chart is a hundred steps wide


def gate(p):
    """One evening: the ebb runs through the old gate and moves a boat."""
    x, y = p
    return F(5*x+2*y, 6), F(x+4*y, 6)


def evenings(p, n):
    out = [(F(p[0]), F(p[1]))]
    for _ in range(n):
        out.append(gate(out[-1]))
    return out


def shares(p):
    """p = a (2, 1) + b (-1, 1)"""
    a = (F(p[0])+F(p[1]))/3
    return a, F(p[1])-a


# the red boat, Monday to Saturday, and the place on Sunday morning
red = evenings((6, 0), 6)
assert red[:6] == [(6, 0), (5, 1), (F(9, 2), F(3, 2)), (F(17, 4), F(7, 4)), (F(33, 8), F(15, 8)), (F(65, 16), F(31, 16))]
assert red[6] == (4+F(1, 32), 2-F(1, 32))
assert [round(degrees(atan2(y, x)), 1) for x, y in red[:6]] == [0, 11.3, 18.4, 22.4, 24.4, 25.5]
assert round(degrees(atan2(1, 2)), 1) == 26.6
moves = [(b[0]-a[0], b[1]-a[1]) for a, b in zip(red, red[1:], strict=False)]
assert moves == [(-F(1, 2**k), F(1, 2**k)) for k in range(6)]
# what is still to come after Saturday: 1/32 + 1/64 + ... = 1/16
assert red[5][0]-F(1, 16) == 4 and red[5][1]+F(1, 16) == 2
assert gate((2, 1)) == (2, 1) and gate((-1, 1)) == (-F(1, 2), F(1, 2))
assert shares((6, 0)) == (2, -2)
assert all(p == (4+F(2, 2**k), 2-F(2, 2**k)) for k, p in enumerate(red))

# the game of Monday morning, tale 8.1
v, game = (1, 0), []
for _ in range(6):
    game.append(round(degrees(atan2(v[1], v[0])), 1)); v = (2*v[0]+v[1], v[0]+2*v[1])
assert game == [0, 26.6, 38.7, 42.9, 44.3, 44.8]

# the twelve boats on Monday evening, as shares of the strong road and the weak road
BOATS = [(.8, .6), (1.2, -.6), (1.6, .8), (2, -2), (2.3, .3), (2.6, -.7), (2.9, .9), (3.2, -.4), (3.5, .6), (3.8, -.8), (4.1, .2)]
beside = [abs(b)/64*STEP*3/sqrt(5) for _, b in BOATS]
assert len(BOATS) == 11 and max(beside) < 5              # five steps is as far as they can see
along = [a*sqrt(5)*STEP for a, _ in BOATS]
assert round(along[0]) == 179 and 900 < along[-1] < 925 and BOATS[3] == (2, -2)
assert 3 < 200/64 < 3.2                                  # two squares on Monday are three steps on Sunday

# the Button: White Rock is four squares west and four north
button = evenings((-4, 4), 6)
assert shares((-4, 4)) == (0, 4) and [y for _, y in button] == [4, 2, 1, F(1, 2), F(1, 4), F(1, 8), F(1, 16)]
assert all(x == -y for x, y in button) and 6 < STEP/16 < 6.5 and 8.8 < hypot(100/16, 100/16) < 8.9

# the Rayleigh quotient on the rubber sheet
v, q = (1, 0), []
for _ in range(6):
    w = (2*v[0]+v[1], v[0]+2*v[1]); q.append(round((v[0]*w[0]+v[1]*w[1])/(v[0]**2+v[1]**2), 5)); v = w
assert q == [2, 2.8, 2.97561, 2.99726, 2.9997, 2.99997]

# what is left of the rest after five turns, in percent
phi, psi = (1+sqrt(5))/2, (1-sqrt(5))/2
left = [100*abs(b/a)**5 for a, b in ((3, 1), (5, 2), (phi, psi), (1, .5), (1.01, .99), (1j, -1j))]
assert [round(x, 1) for x in left] == [.4, 1.0, .8, 3.1, 90.5, 100]

# puzzle 1
assert shares((1, 5)) == (2, 3) and evenings((1, 5), 30)[-1][0] < 4 and round(float(evenings((1, 5), 30)[-1][0]), 6) == 4
# puzzle 2: the four numbers from the first three evenings
a, c = F(5, 6), F(1, 6)
b, d = red[2][0]-5*a, red[2][1]-5*c
assert (a, b, c, d) == (F(5, 6), F(1, 3), F(1, 6), F(2, 3)) and a+d == F(3, 2) and a*d-b*c == F(1, 2)
# puzzle 3
assert [k for k in range(10) if degrees(atan2(1, 2**k)) < 1][0] == 6
# puzzle 4: the table of the watchmaker
t, seen = (F(1), F(1), F(1)), []
for _ in range(4):
    p = t[0]+t[1]+t[2]/2; r = p+t[1]+t[2]/2; t = (p, r, r+t[2]/2); seen.append(t)
assert seen[0] == (F(5, 2), 4, F(9, 2)) and seen[1] == (F(35, 4), 15, F(69, 4))
assert [(round(float(x/z), 3), round(float(y/z), 3)) for x, y, z in seen[:3]] == [(.556, .889), (.507, .87), (.501, .867)]
assert abs(sin(pi/6)-.5) < 1e-12 and round(cos(pi/6), 3) == .866 and round(float(seen[3][1]/seen[3][2]), 3) == .866
# the example of Bürgi with nine numbers, from the paper
t = [2, 4, 6, 7, 8, 9, 10, 11, 12]
for _ in range(4):
    aux = [t[-1]/2]
    for x in reversed(t[:-1]): aux.append(aux[-1]+x)
    new, s = [], 0
    for x in reversed(aux): s += x; new.append(s)
    t = new
assert (t[0], t[-1]) == (2235060, 12871192) and abs(t[0]/t[-1]-sin(pi/18)) < 1e-6
assert 65 < log(1000)/log(10/9) < 66
