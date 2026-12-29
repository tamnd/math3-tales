"""The sums of N1 9.5: rust against splinters, the bet with the judge, the snow of a hole, two centimetres, and the puzzles."""
from fractions import Fraction as F
from math import sin, sqrt


def rust(x):
    return F(1, 1000)*x**2


def splinters(x):
    return 1000*x**3


def times(p, q, n=2):                           # two copies multiplied, and only the lines up to n are kept
    return [sum(p[j]*q[k-j] for j in range(k+1) if j < len(p) and k-j < len(q)) for k in range(n+1)]


# the table: each step ten times nearer, two noughts and three noughts
places = [F(1, 10**k) for k in range(4)]
assert [rust(x) for x in places] == [F(1, 10**k) for k in (3, 5, 7, 9)]
assert [splinters(x) for x in places] == [1000, 1, F(1, 1000), F(1, 10**6)]
assert all(splinters(x) > rust(x) for x in places)
tiny = F(1, 10**6)
assert rust(tiny) == splinters(tiny) and all(rust(tiny/k) > splinters(tiny/k) for k in (2, 10, 10**9))
assert 40*1000/10**6 == .04                     # a millionth of a rope of forty metres, in millimetres

# the bet: stay nearer than a thousandth of the number of the judge
for eps in (F(1, 100), F(1, 10**6), F(3, 7), F(1, 10**30)):
    delta = eps/1000
    assert all(splinters(delta*t)/(delta*t)**2 < eps for t in (F(999, 1000), F(1, 2), F(1, 10**9)))
assert F(1, 100)/1000 == F(1, 10**5) and F(1, 10**6)/1000 == F(1, 10**9)
assert all(rust(F(1, 10**k))/F(1, 10**k)**2 > F(1, 2000) for k in range(40))
assert float(rust(F(1, 10))*1000) == .01        # the rust of the first pole, in grams

# the snow: depth times heaviness, in hundreds of kilos
depth, heavy = [F(3, 2), -1, 0], [1, 1, 1]
snow = times(depth, heavy)
assert snow == [F(3, 2), F(1, 2), F(1, 2)] and 2*snow[2] == 1
assert 100*snow[0] == 150 and float(100*sum(c*F(1, 10)**k for k, c in enumerate(snow))) == 155.5
for x in (1e-2, 1e-3, 1e-4):                    # with one heaviness that has the corner 1, 1, 2
    assert abs((1.5-sin(x))/(1-x)-(1.5+x/2+x*x/2))/x**2 < 2*x

# two centimetres at the fifth pole, a sixth of a millimetre at the first one
assert round(100*(.5-sin(.5))) == 2 and round(100*(1.5-sin(.5))) == 102
assert abs(1000*(.1-sin(.1))-1/6) < 1e-3
assert [round((x-sin(x))/x**3, d) for x, d in ((1, 4), (.5, 4), (.1, 5))] == [.1585, .1646, .16658]

# the secret and the puzzles
assert times([1, F(1, 2), F(-1, 8)], [1, 1, 1]) == [1, F(3, 2), F(11, 8)]
assert abs((sqrt(1.001)-1-.0005)/1e-6+1/8) < 1e-3
assert times([1, 2, 1], [1, 1, 1]) == [1, 3, 4]
assert F(1, 10)**3*10 == F(1, 10)**2            # one over x pieces of the cube are the square

# post and poles
assert 47+13 == 60 and 27.7 < 24+12-8.25 < 28
print('sums ok')
